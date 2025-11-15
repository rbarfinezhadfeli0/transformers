# Keywords: tokenization_roformer_fast.py

**File**: `src/transformers/models/roformer/tokenization_roformer_fast.py`
**Keywords extracted**: 57

---

## Keyword Index

### `BertPreTokenizer`

Occurrences: 3

Context: ...normalizers from tokenizers.pre_tokenizers import BertPreTokenizer, PreTokenizer  from ...tokenization_utils_fast im...

[View in documentation](tokenization_roformer_fast.py_docs.md)

### `BertTokenizerFast`

Occurrences: 1

Context: ...`RoFormerTokenizerFast`] is almost identical to [`BertTokenizerFast`] and runs end-to-end tokenization:     punctuati...

[View in documentation](tokenization_roformer_fast.py_docs.md)

### `HuggingFace`

Occurrences: 2

Context: ...# coding=utf-8 # Copyright 2021 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](tokenization_roformer_fast.py_docs.md)

### `JiebaPreTokenizer`

Occurrences: 3

Context: ...RoFormerTokenizer from .tokenization_utils import JiebaPreTokenizer   logger = logging.get_logger(__name__)  VOCAB_FI...

[View in documentation](tokenization_roformer_fast.py_docs.md)

### `Optional`

Occurrences: 3

Context: ... for RoFormer."""  import json from typing import Optional  from tokenizers import normalizers from tokenize...

[View in documentation](tokenization_roformer_fast.py_docs.md)

### `PreTokenizer`

Occurrences: 4

Context: ...okenizers.pre_tokenizers import BertPreTokenizer, PreTokenizer  from ...tokenization_utils_fast import PreTraine...

[View in documentation](tokenization_roformer_fast.py_docs.md)

### `PreTrainedTokenizerFast`

Occurrences: 3

Context: ...Tokenizer  from ...tokenization_utils_fast import PreTrainedTokenizerFast from ...utils import logging from .tokenization_r...

[View in documentation](tokenization_roformer_fast.py_docs.md)

### `RoFormer`

Occurrences: 3

Context: ...ns under the License. """Tokenization classes for RoFormer."""  import json from typing import Optional  fro...

[View in documentation](tokenization_roformer_fast.py_docs.md)

### `RoFormerTokenizer`

Occurrences: 2

Context: ...import logging from .tokenization_roformer import RoFormerTokenizer from .tokenization_utils import JiebaPreTokenizer...

[View in documentation](tokenization_roformer_fast.py_docs.md)

### `RoFormerTokenizerFast`

Occurrences: 5

Context: ...txt", "tokenizer_file": "tokenizer.json"}   class RoFormerTokenizerFast(PreTrainedTokenizerFast):     r"""     Construct ...

[View in documentation](tokenization_roformer_fast.py_docs.md)

### `__getstate__`

Occurrences: 2

Context: ...te = json.loads(self.backend_tokenizer.normalizer.__getstate__())         if (             normalizer_state.get(...

[View in documentation](tokenization_roformer_fast.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...slow_tokenizer_class = RoFormerTokenizer      def __init__(         self,         vocab_file=None,         t...

[View in documentation](tokenization_roformer_fast.py_docs.md)

### `__setstate__`

Occurrences: 1

Context: ... BertPreTokenizer()         return state      def __setstate__(self, d):         self.__dict__ = d         vocab...

[View in documentation](tokenization_roformer_fast.py_docs.md)

### `backend_tokenizer`

Occurrences: 5

Context: ...    )          normalizer_state = json.loads(self.backend_tokenizer.normalizer.__getstate__())         if (          ...

[View in documentation](tokenization_roformer_fast.py_docs.md)

### `build_inputs_with_special_tokens`

Occurrences: 1

Context: ...kenizer.custom(JiebaPreTokenizer(vocab))      def build_inputs_with_special_tokens(self, token_ids_0, token_ids_1=None):         """...

[View in documentation](tokenization_roformer_fast.py_docs.md)

### `cls_token`

Occurrences: 3

Context: ...token="[SEP]",         pad_token="[PAD]",         cls_token="[CLS]",         mask_token="[MASK]",         tok...

[View in documentation](tokenization_roformer_fast.py_docs.md)

### `cls_token_id`

Occurrences: 1

Context: ...pecial tokens.         """         output = [self.cls_token_id] + token_ids_0 + [self.sep_token_id]          if ...

[View in documentation](tokenization_roformer_fast.py_docs.md)

### `do_lower_case`

Occurrences: 8

Context: ...b_file=None,         tokenizer_file=None,         do_lower_case=True,         unk_token="[UNK]",         sep_toke...

[View in documentation](tokenization_roformer_fast.py_docs.md)

### `filename_prefix`

Occurrences: 4

Context: ...   def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> tuple[str]:         fil...

[View in documentation](tokenization_roformer_fast.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ...erFast      >>> tokenizer = RoFormerTokenizerFast.from_pretrained("junnyu/roformer_chinese_base")     >>> tokenizer...

[View in documentation](tokenization_roformer_fast.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...utils import JiebaPreTokenizer   logger = logging.get_logger(__name__)  VOCAB_FILES_NAMES = {"vocab_file": "vo...

[View in documentation](tokenization_roformer_fast.py_docs.md)

### `get_vocab`

Occurrences: 2

Context: ...eTokenizer         vocab = self.backend_tokenizer.get_vocab()         self.backend_tokenizer.pre_tokenizer = ...

[View in documentation](tokenization_roformer_fast.py_docs.md)

### `json`

Occurrences: 3

Context: ... """Tokenization classes for RoFormer."""  import json from typing import Optional  from tokenizers impo...

[View in documentation](tokenization_roformer_fast.py_docs.md)

### `legacy_format`

Occurrences: 2

Context: ...ed(         self,         save_directory,         legacy_format=None,         filename_prefix=None,         push_...

[View in documentation](tokenization_roformer_fast.py_docs.md)

### `logging`

Occurrences: 2

Context: ...port PreTrainedTokenizerFast from ...utils import logging from .tokenization_roformer import RoFormerTokeni...

[View in documentation](tokenization_roformer_fast.py_docs.md)

### `mask_token`

Occurrences: 3

Context: ...token="[PAD]",         cls_token="[CLS]",         mask_token="[MASK]",         tokenize_chinese_chars=True,   ...

[View in documentation](tokenization_roformer_fast.py_docs.md)

### `normalizer_class`

Occurrences: 2

Context: ..._accents) != strip_accents         ):             normalizer_class = getattr(normalizers, normalizer_state.pop("type...

[View in documentation](tokenization_roformer_fast.py_docs.md)

### `normalizer_state`

Occurrences: 7

Context: ...accents,             **kwargs,         )          normalizer_state = json.loads(self.backend_tokenizer.normalizer.__...

[View in documentation](tokenization_roformer_fast.py_docs.md)

### `normalizers`

Occurrences: 2

Context: ...om typing import Optional  from tokenizers import normalizers from tokenizers.pre_tokenizers import BertPreToke...

[View in documentation](tokenization_roformer_fast.py_docs.md)

### `pad_token`

Occurrences: 3

Context: ...token="[UNK]",         sep_token="[SEP]",         pad_token="[PAD]",         cls_token="[CLS]",         mask_...

[View in documentation](tokenization_roformer_fast.py_docs.md)

### `pre_tokenizer`

Occurrences: 4

Context: ...enizer.get_vocab()         self.backend_tokenizer.pre_tokenizer = PreTokenizer.custom(JiebaPreTokenizer(vocab))  ...

[View in documentation](tokenization_roformer_fast.py_docs.md)

### `pre_tokenizers`

Occurrences: 1

Context: ...rom tokenizers import normalizers from tokenizers.pre_tokenizers import BertPreTokenizer, PreTokenizer  from ...to...

[View in documentation](tokenization_roformer_fast.py_docs.md)

### `push_to_hub`

Occurrences: 2

Context: ...ormat=None,         filename_prefix=None,         push_to_hub=False,         **kwargs,     ):         self.back...

[View in documentation](tokenization_roformer_fast.py_docs.md)

### `roformer_chinese_base`

Occurrences: 1

Context: ...r = RoFormerTokenizerFast.from_pretrained("junnyu/roformer_chinese_base")     >>> tokenizer.tokenize("今天天气非常好。")     ['今'...

[View in documentation](tokenization_roformer_fast.py_docs.md)

### `save_directory`

Occurrences: 4

Context: ...     return output      def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> t...

[View in documentation](tokenization_roformer_fast.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...name_prefix)         return tuple(files)      def save_pretrained(         self,         save_directory,         le...

[View in documentation](tokenization_roformer_fast.py_docs.md)

### `save_vocabulary`

Occurrences: 1

Context: ...elf.sep_token_id]          return output      def save_vocabulary(self, save_directory: str, filename_prefix: Optio...

[View in documentation](tokenization_roformer_fast.py_docs.md)

### `sep_token`

Occurrences: 3

Context: ...wer_case=True,         unk_token="[UNK]",         sep_token="[SEP]",         pad_token="[PAD]",         cls_t...

[View in documentation](tokenization_roformer_fast.py_docs.md)

### `sep_token_id`

Occurrences: 2

Context: ...utput = [self.cls_token_id] + token_ids_0 + [self.sep_token_id]          if token_ids_1 is not None:            ...

[View in documentation](tokenization_roformer_fast.py_docs.md)

### `slow_tokenizer_class`

Occurrences: 1

Context: ...""      vocab_files_names = VOCAB_FILES_NAMES     slow_tokenizer_class = RoFormerTokenizer      def __init__(         se...

[View in documentation](tokenization_roformer_fast.py_docs.md)

### `strip_accents`

Occurrences: 8

Context: ...K]",         tokenize_chinese_chars=True,         strip_accents=None,         **kwargs,     ):         super().__...

[View in documentation](tokenization_roformer_fast.py_docs.md)

### `tokenization_roformer`

Occurrences: 1

Context: ...dTokenizerFast from ...utils import logging from .tokenization_roformer import RoFormerTokenizer from .tokenization_utils...

[View in documentation](tokenization_roformer_fast.py_docs.md)

### `tokenization_utils`

Occurrences: 1

Context: ...enization_roformer import RoFormerTokenizer from .tokenization_utils import JiebaPreTokenizer   logger = logging.get_l...

[View in documentation](tokenization_roformer_fast.py_docs.md)

### `tokenization_utils_fast`

Occurrences: 1

Context: ...rs import BertPreTokenizer, PreTokenizer  from ...tokenization_utils_fast import PreTrainedTokenizerFast from ...utils impo...

[View in documentation](tokenization_roformer_fast.py_docs.md)

### `tokenize_chinese_chars`

Occurrences: 3

Context: ...ken="[CLS]",         mask_token="[MASK]",         tokenize_chinese_chars=True,         strip_accents=None,         **kwarg...

[View in documentation](tokenization_roformer_fast.py_docs.md)

### `tokenizer_file`

Occurrences: 4

Context: ... VOCAB_FILES_NAMES = {"vocab_file": "vocab.txt", "tokenizer_file": "tokenizer.json"}   class RoFormerTokenizerFast...

[View in documentation](tokenization_roformer_fast.py_docs.md)

### `tokenizers`

Occurrences: 3

Context: ...""  import json from typing import Optional  from tokenizers import normalizers from tokenizers.pre_tokenizers...

[View in documentation](tokenization_roformer_fast.py_docs.md)

### `tokenizers.pre_tokenizers`

Occurrences: 1

Context: ...Optional  from tokenizers import normalizers from tokenizers.pre_tokenizers import BertPreTokenizer, PreTokenizer  from ...to...

[View in documentation](tokenization_roformer_fast.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...ethods.      Example:      ```python     >>> from transformers import RoFormerTokenizerFast      >>> tokenizer =...

[View in documentation](tokenization_roformer_fast.py_docs.md)

### `typing`

Occurrences: 1

Context: ...zation classes for RoFormer."""  import json from typing import Optional  from tokenizers import normalize...

[View in documentation](tokenization_roformer_fast.py_docs.md)

### `unk_token`

Occurrences: 3

Context: ...er_file=None,         do_lower_case=True,         unk_token="[UNK]",         sep_token="[SEP]",         pad_t...

[View in documentation](tokenization_roformer_fast.py_docs.md)

### `vocab_file`

Occurrences: 3

Context: ...gging.get_logger(__name__)  VOCAB_FILES_NAMES = {"vocab_file": "vocab.txt", "tokenizer_file": "tokenizer.json"...

[View in documentation](tokenization_roformer_fast.py_docs.md)

### `vocab_files_names`

Occurrences: 1

Context: ...', '天', '天', '气', '非常', '好', '。']     ```"""      vocab_files_names = VOCAB_FILES_NAMES     slow_tokenizer_class = Ro...

[View in documentation](tokenization_roformer_fast.py_docs.md)

