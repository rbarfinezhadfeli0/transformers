# Keywords: tokenization_herbert_fast.py

**File**: `src/transformers/models/herbert/tokenization_herbert_fast.py`
**Keywords extracted**: 35

---

## Keyword Index

### `BertPreTokenizer`

Occurrences: 1

Context: ... Peculiarities:      - uses BERT's pre-tokenizer: BertPreTokenizer splits tokens on spaces, and also on punctuation....

[View in documentation](tokenization_herbert_fast.py_docs.md)

### `HerbertTokenizer`

Occurrences: 2

Context: ... import logging from .tokenization_herbert import HerbertTokenizer   logger = logging.get_logger(__name__)  VOCAB_FI...

[View in documentation](tokenization_herbert_fast.py_docs.md)

### `HerbertTokenizerFast`

Occurrences: 2

Context: ...txt", "tokenizer_file": "tokenizer.json"}   class HerbertTokenizerFast(PreTrainedTokenizerFast):     """     Construct a...

[View in documentation](tokenization_herbert_fast.py_docs.md)

### `HuggingFace`

Occurrences: 2

Context: ...e Team Authors, Allegro.pl, Facebook Inc. and the HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](tokenization_herbert_fast.py_docs.md)

### `Optional`

Occurrences: 6

Context: ...imitations under the License.  from typing import Optional  from ...tokenization_utils_fast import PreTraine...

[View in documentation](tokenization_herbert_fast.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 1

Context: ...d separately.      This tokenizer inherits from [`PreTrainedTokenizer`] which contains most of the methods. Users shoul...

[View in documentation](tokenization_herbert_fast.py_docs.md)

### `PreTrainedTokenizerFast`

Occurrences: 2

Context: ... Optional  from ...tokenization_utils_fast import PreTrainedTokenizerFast from ...utils import logging from .tokenization_h...

[View in documentation](tokenization_herbert_fast.py_docs.md)

### `__init__`

Occurrences: 2

Context: ... slow_tokenizer_class = HerbertTokenizer      def __init__(         self,         vocab_file=None,         m...

[View in documentation](tokenization_herbert_fast.py_docs.md)

### `already_has_special_tokens`

Occurrences: 4

Context: ...st[int], token_ids_1: Optional[list[int]] = None, already_has_special_tokens: bool = False     ) -> list[int]:         """    ...

[View in documentation](tokenization_herbert_fast.py_docs.md)

### `build_inputs_with_special_tokens`

Occurrences: 1

Context: ...p_token,             **kwargs,         )      def build_inputs_with_special_tokens(         self, token_ids_0: list[int], token_ids_...

[View in documentation](tokenization_herbert_fast.py_docs.md)

### `cls_token`

Occurrences: 3

Context: ...s_file=None,         tokenizer_file=None,         cls_token="<s>",         unk_token="<unk>",         pad_tok...

[View in documentation](tokenization_herbert_fast.py_docs.md)

### `cls_token_id`

Occurrences: 1

Context: ... special tokens.         """          cls = [self.cls_token_id]         sep = [self.sep_token_id]         if tok...

[View in documentation](tokenization_herbert_fast.py_docs.md)

### `filename_prefix`

Occurrences: 2

Context: ...   def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> tuple[str]:         fil...

[View in documentation](tokenization_herbert_fast.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...erbert import HerbertTokenizer   logger = logging.get_logger(__name__)  VOCAB_FILES_NAMES = {"vocab_file": "vo...

[View in documentation](tokenization_herbert_fast.py_docs.md)

### `get_special_tokens_mask`

Occurrences: 2

Context: ... + token_ids_0 + sep + token_ids_1 + sep      def get_special_tokens_mask(         self, token_ids_0: list[int], token_ids_...

[View in documentation](tokenization_herbert_fast.py_docs.md)

### `logging`

Occurrences: 2

Context: ...port PreTrainedTokenizerFast from ...utils import logging from .tokenization_herbert import HerbertTokenize...

[View in documentation](tokenization_herbert_fast.py_docs.md)

### `mask_token`

Occurrences: 3

Context: ...token="<unk>",         pad_token="<pad>",         mask_token="<mask>",         sep_token="</s>",         **kwa...

[View in documentation](tokenization_herbert_fast.py_docs.md)

### `merges_file`

Occurrences: 4

Context: ...VOCAB_FILES_NAMES = {"vocab_file": "vocab.json", "merges_file": "merges.txt", "tokenizer_file": "tokenizer.json...

[View in documentation](tokenization_herbert_fast.py_docs.md)

### `pad_token`

Occurrences: 3

Context: ...s_token="<s>",         unk_token="<unk>",         pad_token="<pad>",         mask_token="<mask>",         sep...

[View in documentation](tokenization_herbert_fast.py_docs.md)

### `prepare_for_model`

Occurrences: 1

Context: ...dding         special tokens using the tokenizer `prepare_for_model` method.          Args:             token_ids_0 (...

[View in documentation](tokenization_herbert_fast.py_docs.md)

### `save_directory`

Occurrences: 2

Context: ...oken_ids_1)) + [1]      def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> t...

[View in documentation](tokenization_herbert_fast.py_docs.md)

### `save_vocabulary`

Occurrences: 1

Context: ...) + [1] + ([0] * len(token_ids_1)) + [1]      def save_vocabulary(self, save_directory: str, filename_prefix: Optio...

[View in documentation](tokenization_herbert_fast.py_docs.md)

### `sep_token`

Occurrences: 3

Context: ...ken="<pad>",         mask_token="<mask>",         sep_token="</s>",         **kwargs,     ):         super()....

[View in documentation](tokenization_herbert_fast.py_docs.md)

### `sep_token_id`

Occurrences: 1

Context: ...    cls = [self.cls_token_id]         sep = [self.sep_token_id]         if token_ids_1 is None:             retu...

[View in documentation](tokenization_herbert_fast.py_docs.md)

### `slow_tokenizer_class`

Occurrences: 1

Context: ...""      vocab_files_names = VOCAB_FILES_NAMES     slow_tokenizer_class = HerbertTokenizer      def __init__(         sel...

[View in documentation](tokenization_herbert_fast.py_docs.md)

### `tokenization_herbert`

Occurrences: 1

Context: ...dTokenizerFast from ...utils import logging from .tokenization_herbert import HerbertTokenizer   logger = logging.get_lo...

[View in documentation](tokenization_herbert_fast.py_docs.md)

### `tokenization_utils_fast`

Occurrences: 1

Context: ...he License.  from typing import Optional  from ...tokenization_utils_fast import PreTrainedTokenizerFast from ...utils impo...

[View in documentation](tokenization_herbert_fast.py_docs.md)

### `tokenizer_file`

Occurrences: 4

Context: ...ile": "vocab.json", "merges_file": "merges.txt", "tokenizer_file": "tokenizer.json"}   class HerbertTokenizerFast(...

[View in documentation](tokenization_herbert_fast.py_docs.md)

### `typing`

Occurrences: 1

Context: ...ssions and # limitations under the License.  from typing import Optional  from ...tokenization_utils_fast ...

[View in documentation](tokenization_herbert_fast.py_docs.md)

### `unk_token`

Occurrences: 3

Context: ...nizer_file=None,         cls_token="<s>",         unk_token="<unk>",         pad_token="<pad>",         mask_...

[View in documentation](tokenization_herbert_fast.py_docs.md)

### `vocab_file`

Occurrences: 4

Context: ...gging.get_logger(__name__)  VOCAB_FILES_NAMES = {"vocab_file": "vocab.json", "merges_file": "merges.txt", "tok...

[View in documentation](tokenization_herbert_fast.py_docs.md)

### `vocab_files_names`

Occurrences: 1

Context: ...            Path to the merges file.     """      vocab_files_names = VOCAB_FILES_NAMES     slow_tokenizer_class = He...

[View in documentation](tokenization_herbert_fast.py_docs.md)

