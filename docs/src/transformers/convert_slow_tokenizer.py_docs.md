# Documentation for `src/transformers/convert_slow_tokenizer.py`

## File Metadata

- **Full Path**: `src/transformers/convert_slow_tokenizer.py`
- **File Size**: 65,070 bytes
- **File Type**: .py
- **Purpose**: Source file in the Hugging Face Transformers repository

## Original Source

```py
# Copyright 2018 The HuggingFace Inc. team.
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.
"""
Utilities to convert slow tokenizers in their fast tokenizers counterparts.

All the conversions are grouped here to gather SentencePiece dependencies outside of the fast tokenizers files and
allow to make our dependency on SentencePiece optional.
"""

import warnings
from typing import Optional

from packaging import version
from tokenizers import AddedToken, Regex, Tokenizer, decoders, normalizers, pre_tokenizers, processors
from tokenizers.models import BPE, Unigram, WordPiece

from .utils import is_protobuf_available, is_sentencepiece_available, logging, requires_backends
from .utils.import_utils import PROTOBUF_IMPORT_ERROR


logger = logging.get_logger(__name__)


def import_protobuf(error_message=""):
    if is_sentencepiece_available():
        from sentencepiece import sentencepiece_model_pb2

        return sentencepiece_model_pb2
    if is_protobuf_available():
        import google.protobuf

        if version.parse(google.protobuf.__version__) < version.parse("4.0.0"):
            from transformers.utils import sentencepiece_model_pb2
        else:
            from transformers.utils import sentencepiece_model_pb2_new as sentencepiece_model_pb2
        return sentencepiece_model_pb2
    else:
        raise ImportError(PROTOBUF_IMPORT_ERROR.format(error_message))


def _get_prepend_scheme(add_prefix_space: bool, original_tokenizer) -> str:
    if add_prefix_space:
        prepend_scheme = "always"
        if not getattr(original_tokenizer, "legacy", True):
            prepend_scheme = "first"
    else:
        prepend_scheme = "never"
    return prepend_scheme


def generate_merges(vocab, vocab_scores):
    reverse = vocab_scores is not None
    vocab_scores = dict(vocab_scores) if reverse else vocab

    merges = []
    for merge, piece_score in vocab_scores.items():
        local = []
        for index in range(1, len(merge)):
            piece_l, piece_r = merge[:index], merge[index:]
            if piece_l in vocab and piece_r in vocab:
                local.append((piece_l, piece_r, piece_score))
        local = sorted(local, key=lambda x: (vocab[x[0]], vocab[x[1]]))
        merges.extend(local)

    merges = sorted(merges, key=lambda val: (val[2], len(val[0]), len(val[1])), reverse=reverse)
    merges = [(val[0], val[1]) for val in merges]
    return merges


class SentencePieceExtractor:
    """
    Extractor implementation for SentencePiece trained models. https://github.com/google/sentencepiece
    """

    def __init__(self, model: str):
        requires_backends(self, "sentencepiece")
        from sentencepiece import SentencePieceProcessor

        self.sp = SentencePieceProcessor()
        self.sp.Load(model)

    def extract(self, vocab_scores=None) -> tuple[dict[str, int], list[tuple]]:
        """
        By default will return vocab and merges with respect to their order, by sending `vocab_scores` we're going to
        order the merges with respect to the piece scores instead.
        """
        sp = self.sp
        vocab = {sp.id_to_piece(index): index for index in range(sp.GetPieceSize())}

        merges = generate_merges(vocab, vocab_scores)

        return vocab, merges


class GemmaSentencePieceExtractor(SentencePieceExtractor):
    def extract(self, vocab_scores=None) -> tuple[dict[str, int], list[tuple]]:
        """
        By default will return vocab and merges with respect to their order, by sending `vocab_scores` we're going to
        order the merges with respect to the piece scores instead.
        """
        sp = self.sp
        vocab = {sp.id_to_piece(index): index for index in range(sp.GetPieceSize())}

        # If "\t" is missing in the vocab, we have to do this to support merges
        # "<0x09>" is the bytefallback for `\t`
        if "\t" not in vocab:
            vocab["\t"] = vocab.get("<0x09>")
        merges = generate_merges(vocab, vocab_scores)
        return vocab, merges


def check_number_comma(piece: str) -> bool:
    return len(piece) < 2 or piece[-1] != "," or not piece[-2].isdigit()


class Converter:
    def __init__(self, original_tokenizer):
        self.original_tokenizer = original_tokenizer

    def converted(self) -> Tokenizer:
        raise NotImplementedError()


class BertConverter(Converter):
    def converted(self) -> Tokenizer:
        vocab = self.original_tokenizer.vocab
        tokenizer = Tokenizer(WordPiece(vocab, unk_token=str(self.original_tokenizer.unk_token)))

        tokenize_chinese_chars = False
        strip_accents = False
        do_lower_case = False
        if hasattr(self.original_tokenizer, "basic_tokenizer"):
            tokenize_chinese_chars = self.original_tokenizer.basic_tokenizer.tokenize_chinese_chars
            strip_accents = self.original_tokenizer.basic_tokenizer.strip_accents
            do_lower_case = self.original_tokenizer.basic_tokenizer.do_lower_case

        tokenizer.normalizer = normalizers.BertNormalizer(
            clean_text=True,
            handle_chinese_chars=tokenize_chinese_chars,
            strip_accents=strip_accents,
            lowercase=do_lower_case,
        )
        tokenizer.pre_tokenizer = pre_tokenizers.BertPreTokenizer()

        cls = str(self.original_tokenizer.cls_token)
        sep = str(self.original_tokenizer.sep_token)
        cls_token_id = self.original_tokenizer.cls_token_id
        sep_token_id = self.original_tokenizer.sep_token_id

        tokenizer.post_processor = processors.TemplateProcessing(
            single=f"{cls}:0 $A:0 {sep}:0",
            pair=f"{cls}:0 $A:0 {sep}:0 $B:1 {sep}:1",
            special_tokens=[
                (cls, cls_token_id),
                (sep, sep_token_id),
            ],
        )
        tokenizer.decoder = decoders.WordPiece(prefix="##")

        return tokenizer


class SplinterConverter(Converter):
    def converted(self) -> Tokenizer:
        vocab = self.original_tokenizer.vocab
        tokenizer = Tokenizer(WordPiece(vocab, unk_token=str(self.original_tokenizer.unk_token)))

        tokenize_chinese_chars = False
        strip_accents = False
        do_lower_case = False
        if hasattr(self.original_tokenizer, "basic_tokenizer"):
            tokenize_chinese_chars = self.original_tokenizer.basic_tokenizer.tokenize_chinese_chars
            strip_accents = self.original_tokenizer.basic_tokenizer.strip_accents
            do_lower_case = self.original_tokenizer.basic_tokenizer.do_lower_case

        tokenizer.normalizer = normalizers.BertNormalizer(
            clean_text=True,
            handle_chinese_chars=tokenize_chinese_chars,
            strip_accents=strip_accents,
            lowercase=do_lower_case,
        )
        tokenizer.pre_tokenizer = pre_tokenizers.BertPreTokenizer()

        cls = str(self.original_tokenizer.cls_token)
        sep = str(self.original_tokenizer.sep_token)
        question = str(self.original_tokenizer.question_token)
        dot = "."
        cls_token_id = self.original_tokenizer.cls_token_id
        sep_token_id = self.original_tokenizer.sep_token_id
```

*Note: Showing first 200 lines of 1790 total lines. See original file for complete content.*

## High-Level Overview

This file `convert_slow_tokenizer.py` is located at `src/transformers` in the Hugging Face Transformers repository.

**File Type**: Python source code

This Python module is part of the Transformers library, which provides state-of-the-art machine learning models
for natural language processing, computer vision, audio processing, and multimodal tasks.

## Detailed Walkthrough

### Imports and Dependencies

The file imports the following modules:

- `import warnings`
- `from typing import Optional`
- `from packaging import version`
- `from tokenizers import AddedToken, Regex, Tokenizer, decoders, normalizers, pre_tokenizers, processors`
- `from tokenizers.models import BPE, Unigram, WordPiece`
- `from .utils import is_protobuf_available, is_sentencepiece_available, logging, requires_backends`
- `from .utils.import_utils import PROTOBUF_IMPORT_ERROR`

These imports indicate dependencies on other modules and libraries.

### Classes Defined

This file defines the following classes:

- **`SentencePieceExtractor`**: A class implementing specific functionality
- **`GemmaSentencePieceExtractor`**: A class implementing specific functionality
- **`Converter`**: A class implementing specific functionality
- **`BertConverter`**: A class implementing specific functionality
- **`SplinterConverter`**: A class implementing specific functionality
- **`FunnelConverter`**: A class implementing specific functionality
- **`MPNetConverter`**: A class implementing specific functionality
- **`OpenAIGPTConverter`**: A class implementing specific functionality
- **`GPT2Converter`**: A class implementing specific functionality
- **`HerbertConverter`**: A class implementing specific functionality
- **`Qwen2Converter`**: A class implementing specific functionality
- **`RobertaConverter`**: A class implementing specific functionality
- **`RoFormerConverter`**: A class implementing specific functionality
- **`DebertaConverter`**: A class implementing specific functionality
- **`SpmConverter`**: A class implementing specific functionality
- **`AlbertConverter`**: A class implementing specific functionality
- **`BarthezConverter`**: A class implementing specific functionality
- **`CamembertConverter`**: A class implementing specific functionality
- **`DebertaV2Converter`**: A class implementing specific functionality
- **`MBartConverter`**: A class implementing specific functionality
- **`MBart50Converter`**: A class implementing specific functionality
- **`NllbConverter`**: A class implementing specific functionality
- **`SeamlessM4TConverter`**: A class implementing specific functionality
- **`XLMRobertaConverter`**: A class implementing specific functionality
- **`XLNetConverter`**: A class implementing specific functionality
- **`ReformerConverter`**: A class implementing specific functionality
- **`RemBertConverter`**: A class implementing specific functionality
- **`BertGenerationConverter`**: A class implementing specific functionality
- **`PegasusConverter`**: A class implementing specific functionality
- **`T5Converter`**: A class implementing specific functionality
- **`UdopConverter`**: A class implementing specific functionality
- **`WhisperConverter`**: A class implementing specific functionality
- **`BigBirdConverter`**: A class implementing specific functionality
- **`CLIPConverter`**: A class implementing specific functionality
- **`LayoutLMv2Converter`**: A class implementing specific functionality
- **`BlenderbotConverter`**: A class implementing specific functionality
- **`XGLMConverter`**: A class implementing specific functionality
- **`GemmaConverter`**: A class implementing specific functionality
- **`LlamaConverter`**: A class implementing specific functionality
- **`MarkupLMConverter`**: A class implementing specific functionality
- **`MoshiConverter`**: A class implementing specific functionality
- **`HeliumConverter`**: A class implementing specific functionality
- **`ParakeetConverter`**: A class implementing specific functionality
- **`TikTokenConverter`**: A class implementing specific functionality

### Functions Defined

This file defines the following functions:

- **`import_protobuf()`**: Function providing specific functionality
- **`_get_prepend_scheme()`**: Function providing specific functionality
- **`generate_merges()`**: Function providing specific functionality
- **`check_number_comma()`**: Function providing specific functionality
- **`bytes_to_unicode()`**: Function providing specific functionality
- **`convert_slow_tokenizer()`**: Function providing specific functionality

## Inline Code Examples

### Example Usage

To use components from this file in Python:

```python
# Import from this module
from src.transformers.convert_slow_tokenizer import *

# Use the imported functions/classes as needed
# (Specific usage depends on the exported interfaces)
```

## Design & Architecture

### Location in Project Structure

This file is located in: `src/transformers/`

This location suggests it is part of the core library source code.

## Performance & Complexity

- **Lines of Code**: 1,790
- **File Size**: 65,070 bytes

For Python files, performance characteristics depend on:
- Algorithm complexity in functions
- Data structure choices
- External library dependencies
- I/O operations

Review specific functions for detailed complexity analysis.

## Security & Safety Considerations

**Potential security considerations found:**

- Potential sensitive data handling

*Note: These are potential concerns that should be reviewed in context.*

## Alternatives & Variants

This Python implementation could potentially be rewritten using:
- Different algorithmic approaches for better performance
- Alternative libraries or frameworks
- Different design patterns (OOP, functional, etc.)
- Type hints and modern Python features for better maintainability

## Testing & Usage Notes

To test this module:

1. Write unit tests covering all functions and classes
2. Use pytest or unittest framework
3. Run tests with: `pytest tests/` (if test files exist)
4. Verify code coverage with: `pytest --cov=convert_slow_tokenizer`

## Related Files

- See `src/transformers/index.md` for an index of related files in this folder
- See `src/transformers/doc.md` for folder-level documentation
- See `src/transformers/sub.md` for keyword index of this folder

## Links

- **This file's keyword index**: [`convert_slow_tokenizer.py_kw.md`](./convert_slow_tokenizer.py_kw.md)
- **Original source**: `../../src/transformers/convert_slow_tokenizer.py`
- **Parent folder documentation**: [`../doc.md`](../doc.md)

---

*This documentation was automatically generated as part of a comprehensive repository documentation system.*
