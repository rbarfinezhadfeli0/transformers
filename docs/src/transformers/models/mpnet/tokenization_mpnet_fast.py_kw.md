# Keywords: tokenization_mpnet_fast.py

**File**: `src/transformers/models/mpnet/tokenization_mpnet_fast.py`
**Keywords extracted**: 51

---

## Keyword Index

### `AddedToken`

Occurrences: 9

Context: ...rt normalizers  from ...tokenization_utils import AddedToken from ...tokenization_utils_fast import PreTrained...

[View in documentation](tokenization_mpnet_fast.py_docs.md)

### `HuggingFace`

Occurrences: 2

Context: ...# coding=utf-8 # Copyright 2018 The HuggingFace Inc. team, Microsoft Corporation. # Copyright (c)...

[View in documentation](tokenization_mpnet_fast.py_docs.md)

### `MPNetTokenizer`

Occurrences: 2

Context: ...ls import logging from .tokenization_mpnet import MPNetTokenizer   logger = logging.get_logger(__name__)  VOCAB_FI...

[View in documentation](tokenization_mpnet_fast.py_docs.md)

### `MPNetTokenizerFast`

Occurrences: 2

Context: ...txt", "tokenizer_file": "tokenizer.json"}   class MPNetTokenizerFast(PreTrainedTokenizerFast):     r"""     Construct ...

[View in documentation](tokenization_mpnet_fast.py_docs.md)

### `Optional`

Occurrences: 4

Context: ...ses for MPNet."""  import json from typing import Optional  from tokenizers import normalizers  from ...toke...

[View in documentation](tokenization_mpnet_fast.py_docs.md)

### `PreTrainedTokenizerFast`

Occurrences: 3

Context: ...AddedToken from ...tokenization_utils_fast import PreTrainedTokenizerFast from ...utils import logging from .tokenization_m...

[View in documentation](tokenization_mpnet_fast.py_docs.md)

### `WordPiece`

Occurrences: 1

Context: ... by HuggingFace's *tokenizers* library). Based on WordPiece.      This tokenizer inherits from [`PreTrainedTo...

[View in documentation](tokenization_mpnet_fast.py_docs.md)

### `__init__`

Occurrences: 2

Context: ..._names = ["input_ids", "attention_mask"]      def __init__(         self,         vocab_file=None,         t...

[View in documentation](tokenization_mpnet_fast.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ...tTokenizer     model_input_names = ["input_ids", "attention_mask"]      def __init__(         self,         vocab_...

[View in documentation](tokenization_mpnet_fast.py_docs.md)

### `backend_tokenizer`

Occurrences: 2

Context: ...       )          pre_tok_state = json.loads(self.backend_tokenizer.normalizer.__getstate__())         if (          ...

[View in documentation](tokenization_mpnet_fast.py_docs.md)

### `bos_token`

Occurrences: 8

Context: ...t to lowercase the input when tokenizing.         bos_token (`str`, *optional*, defaults to `"<s>"`):        ...

[View in documentation](tokenization_mpnet_fast.py_docs.md)

### `bos_token_id`

Occurrences: 1

Context: ..._ids_0, token_ids_1=None):         output = [self.bos_token_id] + token_ids_0 + [self.eos_token_id]         if t...

[View in documentation](tokenization_mpnet_fast.py_docs.md)

### `build_inputs_with_special_tokens`

Occurrences: 1

Context: ...e value         self._mask_token = value      def build_inputs_with_special_tokens(self, token_ids_0, token_ids_1=None):         out...

[View in documentation](tokenization_mpnet_fast.py_docs.md)

### `cls_token`

Occurrences: 9

Context: ...g of             sequence. The token used is the `cls_token`.              </Tip>          eos_token (`str`, ...

[View in documentation](tokenization_mpnet_fast.py_docs.md)

### `cls_token_id`

Occurrences: 1

Context: ...    sep = [self.sep_token_id]         cls = [self.cls_token_id]          if token_ids_1 is None:             ret...

[View in documentation](tokenization_mpnet_fast.py_docs.md)

### `create_token_type_ids_from_sequences`

Occurrences: 1

Context: ..._id] + token_ids_1 + [self.eos_token_id]      def create_token_type_ids_from_sequences(         self, token_ids_0: list[int], token_ids_...

[View in documentation](tokenization_mpnet_fast.py_docs.md)

### `do_lower_case`

Occurrences: 9

Context: ...          File containing the vocabulary.         do_lower_case (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](tokenization_mpnet_fast.py_docs.md)

### `eos_token`

Occurrences: 8

Context: ... is the `cls_token`.              </Tip>          eos_token (`str`, *optional*, defaults to `"</s>"`):       ...

[View in documentation](tokenization_mpnet_fast.py_docs.md)

### `eos_token_id`

Occurrences: 3

Context: ...utput = [self.bos_token_id] + token_ids_0 + [self.eos_token_id]         if token_ids_1 is None:             retu...

[View in documentation](tokenization_mpnet_fast.py_docs.md)

### `filename_prefix`

Occurrences: 2

Context: ...   def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> tuple[str]:         fil...

[View in documentation](tokenization_mpnet_fast.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...on_mpnet import MPNetTokenizer   logger = logging.get_logger(__name__)  VOCAB_FILES_NAMES = {"vocab_file": "vo...

[View in documentation](tokenization_mpnet_fast.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ..._class = MPNetTokenizer     model_input_names = ["input_ids", "attention_mask"]      def __init__(         se...

[View in documentation](tokenization_mpnet_fast.py_docs.md)

### `json`

Occurrences: 3

Context: ...""Fast Tokenization classes for MPNet."""  import json from typing import Optional  from tokenizers impo...

[View in documentation](tokenization_mpnet_fast.py_docs.md)

### `logging`

Occurrences: 2

Context: ...port PreTrainedTokenizerFast from ...utils import logging from .tokenization_mpnet import MPNetTokenizer   ...

[View in documentation](tokenization_mpnet_fast.py_docs.md)

### `mask_token`

Occurrences: 12

Context: ... batching sequences of different lengths.         mask_token (`str`, *optional*, defaults to `"<mask>"`):     ...

[View in documentation](tokenization_mpnet_fast.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...MES     slow_tokenizer_class = MPNetTokenizer     model_input_names = ["input_ids", "attention_mask"]      def __init...

[View in documentation](tokenization_mpnet_fast.py_docs.md)

### `multiple`

Occurrences: 1

Context: ...oken, which is used when building a sequence from multiple sequences, e.g. two sequences for             seq...

[View in documentation](tokenization_mpnet_fast.py_docs.md)

### `normalizers`

Occurrences: 2

Context: ...om typing import Optional  from tokenizers import normalizers  from ...tokenization_utils import AddedToken fro...

[View in documentation](tokenization_mpnet_fast.py_docs.md)

### `pad_token`

Occurrences: 8

Context: ...set to be this             token instead.         pad_token (`str`, *optional*, defaults to `"<pad>"`):      ...

[View in documentation](tokenization_mpnet_fast.py_docs.md)

### `pre_tok_class`

Occurrences: 2

Context: ..._accents) != strip_accents         ):             pre_tok_class = getattr(normalizers, pre_tok_state.pop("type"))...

[View in documentation](tokenization_mpnet_fast.py_docs.md)

### `pre_tok_state`

Occurrences: 7

Context: ...accents,             **kwargs,         )          pre_tok_state = json.loads(self.backend_tokenizer.normalizer.__...

[View in documentation](tokenization_mpnet_fast.py_docs.md)

### `save_directory`

Occurrences: 2

Context: ...ids_1 + sep) * [0]      def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> t...

[View in documentation](tokenization_mpnet_fast.py_docs.md)

### `save_vocabulary`

Occurrences: 1

Context: ...0 + sep + sep + token_ids_1 + sep) * [0]      def save_vocabulary(self, save_directory: str, filename_prefix: Optio...

[View in documentation](tokenization_mpnet_fast.py_docs.md)

### `sep_token`

Occurrences: 9

Context: ...d of sequence.             The token used is the `sep_token`.              </Tip>          sep_token (`str`, ...

[View in documentation](tokenization_mpnet_fast.py_docs.md)

### `sep_token_id`

Occurrences: 1

Context: ...`: List of zeros.         """         sep = [self.sep_token_id]         cls = [self.cls_token_id]          if to...

[View in documentation](tokenization_mpnet_fast.py_docs.md)

### `slow_tokenizer_class`

Occurrences: 1

Context: ...""      vocab_files_names = VOCAB_FILES_NAMES     slow_tokenizer_class = MPNetTokenizer     model_input_names = ["input_...

[View in documentation](tokenization_mpnet_fast.py_docs.md)

### `strip_accents`

Occurrences: 9

Context: ...om/huggingface/transformers/issues/328)).         strip_accents (`bool`, *optional*):             Whether or not ...

[View in documentation](tokenization_mpnet_fast.py_docs.md)

### `tokenization_mpnet`

Occurrences: 1

Context: ...dTokenizerFast from ...utils import logging from .tokenization_mpnet import MPNetTokenizer   logger = logging.get_logg...

[View in documentation](tokenization_mpnet_fast.py_docs.md)

### `tokenization_utils`

Occurrences: 1

Context: ...onal  from tokenizers import normalizers  from ...tokenization_utils import AddedToken from ...tokenization_utils_fast...

[View in documentation](tokenization_mpnet_fast.py_docs.md)

### `tokenization_utils_fast`

Occurrences: 1

Context: ...m ...tokenization_utils import AddedToken from ...tokenization_utils_fast import PreTrainedTokenizerFast from ...utils impo...

[View in documentation](tokenization_mpnet_fast.py_docs.md)

### `tokenize_chinese_chars`

Occurrences: 4

Context: ...oken which the model will try to predict.         tokenize_chinese_chars (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](tokenization_mpnet_fast.py_docs.md)

### `tokenizer_file`

Occurrences: 4

Context: ... VOCAB_FILES_NAMES = {"vocab_file": "vocab.txt", "tokenizer_file": "tokenizer.json"}   class MPNetTokenizerFast(Pr...

[View in documentation](tokenization_mpnet_fast.py_docs.md)

### `tokenizers`

Occurrences: 2

Context: ...""  import json from typing import Optional  from tokenizers import normalizers  from ...tokenization_utils im...

[View in documentation](tokenization_mpnet_fast.py_docs.md)

### `typing`

Occurrences: 1

Context: ...enization classes for MPNet."""  import json from typing import Optional  from tokenizers import normalize...

[View in documentation](tokenization_mpnet_fast.py_docs.md)

### `unk_token`

Occurrences: 8

Context: ... sequence when built with special tokens.         unk_token (`str`, *optional*, defaults to `"[UNK]"`):      ...

[View in documentation](tokenization_mpnet_fast.py_docs.md)

### `vocab_file`

Occurrences: 4

Context: ...gging.get_logger(__name__)  VOCAB_FILES_NAMES = {"vocab_file": "vocab.txt", "tokenizer_file": "tokenizer.json"...

[View in documentation](tokenization_mpnet_fast.py_docs.md)

### `vocab_files_names`

Occurrences: 1

Context: ...owercase` (as in the original BERT).     """      vocab_files_names = VOCAB_FILES_NAMES     slow_tokenizer_class = MP...

[View in documentation](tokenization_mpnet_fast.py_docs.md)

