# Keywords: tokenization_retribert_fast.py

**File**: `src/transformers/models/deprecated/retribert/tokenization_retribert_fast.py`
**Keywords extracted**: 46

---

## Keyword Index

### `BertTokenizerFast`

Occurrences: 1

Context: ...     [`RetriBertTokenizerFast`] is identical to [`BertTokenizerFast`] and runs end-to-end tokenization: punctuation  ...

[View in documentation](tokenization_retribert_fast.py_docs.md)

### `HuggingFace`

Occurrences: 2

Context: ...# coding=utf-8 # Copyright 2018 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](tokenization_retribert_fast.py_docs.md)

### `Optional`

Occurrences: 3

Context: ...for RetriBERT."""  import json from typing import Optional  from tokenizers import normalizers  from ....tok...

[View in documentation](tokenization_retribert_fast.py_docs.md)

### `PreTrainedTokenizerFast`

Occurrences: 3

Context: ...malizers  from ....tokenization_utils_fast import PreTrainedTokenizerFast from ....utils import logging from .tokenization_...

[View in documentation](tokenization_retribert_fast.py_docs.md)

### `RetriBertTokenizer`

Occurrences: 2

Context: ...mport logging from .tokenization_retribert import RetriBertTokenizer   logger = logging.get_logger(__name__)  VOCAB_FI...

[View in documentation](tokenization_retribert_fast.py_docs.md)

### `RetriBertTokenizerFast`

Occurrences: 3

Context: ...txt", "tokenizer_file": "tokenizer.json"}   class RetriBertTokenizerFast(PreTrainedTokenizerFast):     r"""     Construct ...

[View in documentation](tokenization_retribert_fast.py_docs.md)

### `__init__`

Occurrences: 2

Context: ..._names = ["input_ids", "attention_mask"]      def __init__(         self,         vocab_file=None,         t...

[View in documentation](tokenization_retribert_fast.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ...tTokenizer     model_input_names = ["input_ids", "attention_mask"]      def __init__(         self,         vocab_...

[View in documentation](tokenization_retribert_fast.py_docs.md)

### `backend_tokenizer`

Occurrences: 2

Context: ...    )          normalizer_state = json.loads(self.backend_tokenizer.normalizer.__getstate__())         if (          ...

[View in documentation](tokenization_retribert_fast.py_docs.md)

### `build_inputs_with_special_tokens`

Occurrences: 1

Context: ...      self.do_lower_case = do_lower_case      def build_inputs_with_special_tokens(self, token_ids_0, token_ids_1=None):         """...

[View in documentation](tokenization_retribert_fast.py_docs.md)

### `clean_text`

Occurrences: 1

Context: ...oken which the model will try to predict.         clean_text (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](tokenization_retribert_fast.py_docs.md)

### `cls_token`

Occurrences: 4

Context: ... batching sequences of different lengths.         cls_token (`str`, *optional*, defaults to `"[CLS]"`):      ...

[View in documentation](tokenization_retribert_fast.py_docs.md)

### `cls_token_id`

Occurrences: 1

Context: ...pecial tokens.         """         output = [self.cls_token_id] + token_ids_0 + [self.sep_token_id]          if ...

[View in documentation](tokenization_retribert_fast.py_docs.md)

### `do_lower_case`

Occurrences: 9

Context: ...          File containing the vocabulary.         do_lower_case (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](tokenization_retribert_fast.py_docs.md)

### `filename_prefix`

Occurrences: 2

Context: ...   def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> tuple[str]:         fil...

[View in documentation](tokenization_retribert_fast.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...bert import RetriBertTokenizer   logger = logging.get_logger(__name__)  VOCAB_FILES_NAMES = {"vocab_file": "vo...

[View in documentation](tokenization_retribert_fast.py_docs.md)

### `handle_chinese_chars`

Occurrences: 2

Context: ...trip_accents             or normalizer_state.get("handle_chinese_chars", tokenize_chinese_chars) != tokenize_chinese_cha...

[View in documentation](tokenization_retribert_fast.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ...ss = RetriBertTokenizer     model_input_names = ["input_ids", "attention_mask"]      def __init__(         se...

[View in documentation](tokenization_retribert_fast.py_docs.md)

### `json`

Occurrences: 3

Context: ..."""Tokenization classes for RetriBERT."""  import json from typing import Optional  from tokenizers impo...

[View in documentation](tokenization_retribert_fast.py_docs.md)

### `logging`

Occurrences: 2

Context: ...ort PreTrainedTokenizerFast from ....utils import logging from .tokenization_retribert import RetriBertToke...

[View in documentation](tokenization_retribert_fast.py_docs.md)

### `mask_token`

Occurrences: 4

Context: ... sequence when built with special tokens.         mask_token (`str`, *optional*, defaults to `"[MASK]"`):     ...

[View in documentation](tokenization_retribert_fast.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...    slow_tokenizer_class = RetriBertTokenizer     model_input_names = ["input_ids", "attention_mask"]      def __init...

[View in documentation](tokenization_retribert_fast.py_docs.md)

### `multiple`

Occurrences: 1

Context: ...oken, which is used when building a sequence from multiple sequences, e.g. two sequences for             seq...

[View in documentation](tokenization_retribert_fast.py_docs.md)

### `normalizer_class`

Occurrences: 2

Context: ... != tokenize_chinese_chars         ):             normalizer_class = getattr(normalizers, normalizer_state.pop("type...

[View in documentation](tokenization_retribert_fast.py_docs.md)

### `normalizer_state`

Occurrences: 9

Context: ...accents,             **kwargs,         )          normalizer_state = json.loads(self.backend_tokenizer.normalizer.__...

[View in documentation](tokenization_retribert_fast.py_docs.md)

### `normalizers`

Occurrences: 2

Context: ...om typing import Optional  from tokenizers import normalizers  from ....tokenization_utils_fast import PreTrain...

[View in documentation](tokenization_retribert_fast.py_docs.md)

### `pad_token`

Occurrences: 4

Context: ... of a sequence built with special tokens.         pad_token (`str`, *optional*, defaults to `"[PAD]"`):      ...

[View in documentation](tokenization_retribert_fast.py_docs.md)

### `save_directory`

Occurrences: 2

Context: ...     return output      def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> t...

[View in documentation](tokenization_retribert_fast.py_docs.md)

### `save_vocabulary`

Occurrences: 1

Context: ...elf.sep_token_id]          return output      def save_vocabulary(self, save_directory: str, filename_prefix: Optio...

[View in documentation](tokenization_retribert_fast.py_docs.md)

### `sep_token`

Occurrences: 4

Context: ...set to be this             token instead.         sep_token (`str`, *optional*, defaults to `"[SEP]"`):      ...

[View in documentation](tokenization_retribert_fast.py_docs.md)

### `sep_token_id`

Occurrences: 2

Context: ...utput = [self.cls_token_id] + token_ids_0 + [self.sep_token_id]          if token_ids_1 is not None:            ...

[View in documentation](tokenization_retribert_fast.py_docs.md)

### `slow_tokenizer_class`

Occurrences: 1

Context: ...""      vocab_files_names = VOCAB_FILES_NAMES     slow_tokenizer_class = RetriBertTokenizer     model_input_names = ["in...

[View in documentation](tokenization_retribert_fast.py_docs.md)

### `strip_accents`

Occurrences: 9

Context: ...om/huggingface/transformers/issues/328)).         strip_accents (`bool`, *optional*):             Whether or not ...

[View in documentation](tokenization_retribert_fast.py_docs.md)

### `tokenization_retribert`

Occurrences: 1

Context: ...TokenizerFast from ....utils import logging from .tokenization_retribert import RetriBertTokenizer   logger = logging.get_...

[View in documentation](tokenization_retribert_fast.py_docs.md)

### `tokenization_utils_fast`

Occurrences: 1

Context: ...nal  from tokenizers import normalizers  from ....tokenization_utils_fast import PreTrainedTokenizerFast from ....utils imp...

[View in documentation](tokenization_retribert_fast.py_docs.md)

### `tokenize_chinese_chars`

Occurrences: 7

Context: ...          whitespaces by the classic one.         tokenize_chinese_chars (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](tokenization_retribert_fast.py_docs.md)

### `tokenizer_file`

Occurrences: 4

Context: ... VOCAB_FILES_NAMES = {"vocab_file": "vocab.txt", "tokenizer_file": "tokenizer.json"}   class RetriBertTokenizerFas...

[View in documentation](tokenization_retribert_fast.py_docs.md)

### `tokenizers`

Occurrences: 2

Context: ...""  import json from typing import Optional  from tokenizers import normalizers  from ....tokenization_utils_f...

[View in documentation](tokenization_retribert_fast.py_docs.md)

### `typing`

Occurrences: 1

Context: ...ation classes for RetriBERT."""  import json from typing import Optional  from tokenizers import normalize...

[View in documentation](tokenization_retribert_fast.py_docs.md)

### `unk_token`

Occurrences: 4

Context: ...t to lowercase the input when tokenizing.         unk_token (`str`, *optional*, defaults to `"[UNK]"`):      ...

[View in documentation](tokenization_retribert_fast.py_docs.md)

### `vocab_file`

Occurrences: 4

Context: ...gging.get_logger(__name__)  VOCAB_FILES_NAMES = {"vocab_file": "vocab.txt", "tokenizer_file": "tokenizer.json"...

[View in documentation](tokenization_retribert_fast.py_docs.md)

### `vocab_files_names`

Occurrences: 1

Context: ...            The prefix for subwords.     """      vocab_files_names = VOCAB_FILES_NAMES     slow_tokenizer_class = Re...

[View in documentation](tokenization_retribert_fast.py_docs.md)

### `wordpieces_prefix`

Occurrences: 1

Context: ...or `lowercase` (as in the original BERT).         wordpieces_prefix (`str`, *optional*, defaults to `"##"`):         ...

[View in documentation](tokenization_retribert_fast.py_docs.md)

