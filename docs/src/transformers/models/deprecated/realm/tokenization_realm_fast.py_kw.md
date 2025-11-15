# Keywords: tokenization_realm_fast.py

**File**: `src/transformers/models/deprecated/realm/tokenization_realm_fast.py`
**Keywords extracted**: 70

---

## Keyword Index

### `BatchEncoding`

Occurrences: 3

Context: ...malizers  from ....tokenization_utils_base import BatchEncoding from ....tokenization_utils_fast import PreTraine...

[View in documentation](tokenization_realm_fast.py_docs.md)

### `BertTokenizerFast`

Occurrences: 1

Context: ...ce.      [`RealmTokenizerFast`] is identical to [`BertTokenizerFast`] and runs end-to-end tokenization: punctuation  ...

[View in documentation](tokenization_realm_fast.py_docs.md)

### `HuggingFace`

Occurrences: 2

Context: ...=utf-8 # Copyright 2022 The REALM authors and The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](tokenization_realm_fast.py_docs.md)

### `Optional`

Occurrences: 3

Context: ...ses for REALM."""  import json from typing import Optional  from tokenizers import normalizers  from ....tok...

[View in documentation](tokenization_realm_fast.py_docs.md)

### `PaddingStrategy`

Occurrences: 2

Context: ...ort PreTrainedTokenizerFast from ....utils import PaddingStrategy, logging from .tokenization_realm import RealmTok...

[View in documentation](tokenization_realm_fast.py_docs.md)

### `PreTrainedTokenizerFast`

Occurrences: 3

Context: ...hEncoding from ....tokenization_utils_fast import PreTrainedTokenizerFast from ....utils import PaddingStrategy, logging fr...

[View in documentation](tokenization_realm_fast.py_docs.md)

### `RealmTokenizer`

Occurrences: 2

Context: ...Strategy, logging from .tokenization_realm import RealmTokenizer   logger = logging.get_logger(__name__)  VOCAB_FI...

[View in documentation](tokenization_realm_fast.py_docs.md)

### `RealmTokenizerFast`

Occurrences: 5

Context: ...txt", "tokenizer_file": "tokenizer.json"}   class RealmTokenizerFast(PreTrainedTokenizerFast):     r"""     Construct ...

[View in documentation](tokenization_realm_fast.py_docs.md)

### `WordPiece`

Occurrences: 1

Context: ... by HuggingFace's *tokenizers* library). Based on WordPiece.      [`RealmTokenizerFast`] is identical to [`Be...

[View in documentation](tokenization_realm_fast.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...   slow_tokenizer_class = RealmTokenizer      def __init__(         self,         vocab_file=None,         t...

[View in documentation](tokenization_realm_fast.py_docs.md)

### `attention_mask`

Occurrences: 3

Context: ...ata = {             "input_ids": [],             "attention_mask": [],             "token_type_ids": [],         }...

[View in documentation](tokenization_realm_fast.py_docs.md)

### `backend_tokenizer`

Occurrences: 2

Context: ...    )          normalizer_state = json.loads(self.backend_tokenizer.normalizer.__getstate__())         if (          ...

[View in documentation](tokenization_realm_fast.py_docs.md)

### `batch_encode_candidates`

Occurrences: 2

Context: ...      self.do_lower_case = do_lower_case      def batch_encode_candidates(self, text, **kwargs):         r"""         Encod...

[View in documentation](tokenization_realm_fast.py_docs.md)

### `batch_size`

Occurrences: 4

Context: ...        1. Handle additional num_candidate axis. (batch_size, num_candidates, text)             2. Always pad ...

[View in documentation](tokenization_realm_fast.py_docs.md)

### `batch_text`

Occurrences: 2

Context: ...["padding"] = PaddingStrategy.MAX_LENGTH          batch_text = text         batch_text_pair = kwargs.pop("text...

[View in documentation](tokenization_realm_fast.py_docs.md)

### `batch_text_pair`

Occurrences: 3

Context: ...egy.MAX_LENGTH          batch_text = text         batch_text_pair = kwargs.pop("text_pair", None)         return_te...

[View in documentation](tokenization_realm_fast.py_docs.md)

### `build_inputs_with_special_tokens`

Occurrences: 1

Context: ...output_data, tensor_type=return_tensors)      def build_inputs_with_special_tokens(self, token_ids_0, token_ids_1=None):         """...

[View in documentation](tokenization_realm_fast.py_docs.md)

### `candidate_text`

Occurrences: 2

Context: ..."token_type_ids": [],         }          for idx, candidate_text in enumerate(batch_text):             if batch_te...

[View in documentation](tokenization_realm_fast.py_docs.md)

### `candidate_text_pair`

Occurrences: 3

Context: ...  if batch_text_pair is not None:                 candidate_text_pair = batch_text_pair[idx]             else:         ...

[View in documentation](tokenization_realm_fast.py_docs.md)

### `clean_text`

Occurrences: 1

Context: ...oken which the model will try to predict.         clean_text (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](tokenization_realm_fast.py_docs.md)

### `cls_token`

Occurrences: 4

Context: ... batching sequences of different lengths.         cls_token (`str`, *optional*, defaults to `"[CLS]"`):      ...

[View in documentation](tokenization_realm_fast.py_docs.md)

### `cls_token_id`

Occurrences: 1

Context: ...pecial tokens.         """         output = [self.cls_token_id] + token_ids_0 + [self.sep_token_id]          if ...

[View in documentation](tokenization_realm_fast.py_docs.md)

### `do_lower_case`

Occurrences: 9

Context: ...          File containing the vocabulary.         do_lower_case (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](tokenization_realm_fast.py_docs.md)

### `encoded_attention_mask`

Occurrences: 3

Context: ...= encoded_candidates.get("input_ids")             encoded_attention_mask = encoded_candidates.get("attention_mask")       ...

[View in documentation](tokenization_realm_fast.py_docs.md)

### `encoded_candidates`

Occurrences: 4

Context: ...          candidate_text_pair = None              encoded_candidates = super().__call__(candidate_text, candidate_text...

[View in documentation](tokenization_realm_fast.py_docs.md)

### `encoded_input_ids`

Occurrences: 3

Context: ...pair, return_tensors=None, **kwargs)              encoded_input_ids = encoded_candidates.get("input_ids")            ...

[View in documentation](tokenization_realm_fast.py_docs.md)

### `encoded_token_type_ids`

Occurrences: 3

Context: ...oded_candidates.get("attention_mask")             encoded_token_type_ids = encoded_candidates.get("token_type_ids")       ...

[View in documentation](tokenization_realm_fast.py_docs.md)

### `filename_prefix`

Occurrences: 2

Context: ...   def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> tuple[str]:         fil...

[View in documentation](tokenization_realm_fast.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ...g."]]          >>> tokenizer = RealmTokenizerFast.from_pretrained("google/realm-cc-news-pretrained-encoder")       ...

[View in documentation](tokenization_realm_fast.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...on_realm import RealmTokenizer   logger = logging.get_logger(__name__)  VOCAB_FILES_NAMES = {"vocab_file": "vo...

[View in documentation](tokenization_realm_fast.py_docs.md)

### `handle_chinese_chars`

Occurrences: 2

Context: ...trip_accents             or normalizer_state.get("handle_chinese_chars", tokenize_chinese_chars) != tokenize_chinese_cha...

[View in documentation](tokenization_realm_fast.py_docs.md)

### `input_ids`

Occurrences: 3

Context: ...ors", None)          output_data = {             "input_ids": [],             "attention_mask": [],          ...

[View in documentation](tokenization_realm_fast.py_docs.md)

### `json`

Occurrences: 3

Context: ...""Fast Tokenization classes for REALM."""  import json from typing import Optional  from tokenizers impo...

[View in documentation](tokenization_realm_fast.py_docs.md)

### `mask_token`

Occurrences: 4

Context: ... sequence when built with special tokens.         mask_token (`str`, *optional*, defaults to `"[MASK]"`):     ...

[View in documentation](tokenization_realm_fast.py_docs.md)

### `max_length`

Occurrences: 3

Context: ...text)             2. Always pad the sequences to *max_length*.             3. Must specify *max_length* in ord...

[View in documentation](tokenization_realm_fast.py_docs.md)

### `multiple`

Occurrences: 1

Context: ...oken, which is used when building a sequence from multiple sequences, e.g. two sequences for             seq...

[View in documentation](tokenization_realm_fast.py_docs.md)

### `normalizer_class`

Occurrences: 2

Context: ... != tokenize_chinese_chars         ):             normalizer_class = getattr(normalizers, normalizer_state.pop("type...

[View in documentation](tokenization_realm_fast.py_docs.md)

### `normalizer_state`

Occurrences: 9

Context: ...accents,             **kwargs,         )          normalizer_state = json.loads(self.backend_tokenizer.normalizer.__...

[View in documentation](tokenization_realm_fast.py_docs.md)

### `normalizers`

Occurrences: 2

Context: ...om typing import Optional  from tokenizers import normalizers  from ....tokenization_utils_base import BatchEnc...

[View in documentation](tokenization_realm_fast.py_docs.md)

### `num_candidate`

Occurrences: 1

Context: ...   differences:              1. Handle additional num_candidate axis. (batch_size, num_candidates, text)         ...

[View in documentation](tokenization_realm_fast.py_docs.md)

### `num_candidates`

Occurrences: 4

Context: ...andle additional num_candidate axis. (batch_size, num_candidates, text)             2. Always pad the sequences to...

[View in documentation](tokenization_realm_fast.py_docs.md)

### `output_data`

Occurrences: 7

Context: ...ors = kwargs.pop("return_tensors", None)          output_data = {             "input_ids": [],             "att...

[View in documentation](tokenization_realm_fast.py_docs.md)

### `pad_token`

Occurrences: 4

Context: ... of a sequence built with special tokens.         pad_token (`str`, *optional*, defaults to `"[PAD]"`):      ...

[View in documentation](tokenization_realm_fast.py_docs.md)

### `return_tensors`

Occurrences: 5

Context: ...izer.batch_encode_candidates(text, max_length=10, return_tensors="pt")         ```"""          # Always using a fi...

[View in documentation](tokenization_realm_fast.py_docs.md)

### `save_directory`

Occurrences: 2

Context: ...     return output      def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> t...

[View in documentation](tokenization_realm_fast.py_docs.md)

### `save_vocabulary`

Occurrences: 1

Context: ...elf.sep_token_id]          return output      def save_vocabulary(self, save_directory: str, filename_prefix: Optio...

[View in documentation](tokenization_realm_fast.py_docs.md)

### `sep_token`

Occurrences: 4

Context: ...set to be this             token instead.         sep_token (`str`, *optional*, defaults to `"[SEP]"`):      ...

[View in documentation](tokenization_realm_fast.py_docs.md)

### `sep_token_id`

Occurrences: 2

Context: ...utput = [self.cls_token_id] + token_ids_0 + [self.sep_token_id]          if token_ids_1 is not None:            ...

[View in documentation](tokenization_realm_fast.py_docs.md)

### `slow_tokenizer_class`

Occurrences: 1

Context: ...""      vocab_files_names = VOCAB_FILES_NAMES     slow_tokenizer_class = RealmTokenizer      def __init__(         self,...

[View in documentation](tokenization_realm_fast.py_docs.md)

### `strip_accents`

Occurrences: 9

Context: ...om/huggingface/transformers/issues/328)).         strip_accents (`bool`, *optional*):             Whether or not ...

[View in documentation](tokenization_realm_fast.py_docs.md)

### `tensor_type`

Occurrences: 1

Context: ... != 0}          return BatchEncoding(output_data, tensor_type=return_tensors)      def build_inputs_with_specia...

[View in documentation](tokenization_realm_fast.py_docs.md)

### `text_pair`

Occurrences: 2

Context: ...               num_candidates, text).             text_pair (`List[List[str]]`, *optional*):                 ...

[View in documentation](tokenization_realm_fast.py_docs.md)

### `token_type_ids`

Occurrences: 3

Context: ...],             "attention_mask": [],             "token_type_ids": [],         }          for idx, candidate_text ...

[View in documentation](tokenization_realm_fast.py_docs.md)

### `tokenization_realm`

Occurrences: 1

Context: ...m ....utils import PaddingStrategy, logging from .tokenization_realm import RealmTokenizer   logger = logging.get_logg...

[View in documentation](tokenization_realm_fast.py_docs.md)

### `tokenization_utils_base`

Occurrences: 1

Context: ...nal  from tokenizers import normalizers  from ....tokenization_utils_base import BatchEncoding from ....tokenization_utils_...

[View in documentation](tokenization_realm_fast.py_docs.md)

### `tokenization_utils_fast`

Occurrences: 1

Context: ...nization_utils_base import BatchEncoding from ....tokenization_utils_fast import PreTrainedTokenizerFast from ....utils imp...

[View in documentation](tokenization_realm_fast.py_docs.md)

### `tokenize_chinese_chars`

Occurrences: 7

Context: ...          whitespaces by the classic one.         tokenize_chinese_chars (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](tokenization_realm_fast.py_docs.md)

### `tokenized_text`

Occurrences: 1

Context: ...le/realm-cc-news-pretrained-encoder")         >>> tokenized_text = tokenizer.batch_encode_candidates(text, max_len...

[View in documentation](tokenization_realm_fast.py_docs.md)

### `tokenizer_file`

Occurrences: 4

Context: ... VOCAB_FILES_NAMES = {"vocab_file": "vocab.txt", "tokenizer_file": "tokenizer.json"}   class RealmTokenizerFast(Pr...

[View in documentation](tokenization_realm_fast.py_docs.md)

### `tokenizers`

Occurrences: 2

Context: ...""  import json from typing import Optional  from tokenizers import normalizers  from ....tokenization_utils_b...

[View in documentation](tokenization_realm_fast.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...            issue](https://github.com/huggingface/transformers/issues/328)).         strip_accents (`bool`, *opt...

[View in documentation](tokenization_realm_fast.py_docs.md)

### `typing`

Occurrences: 1

Context: ...enization classes for REALM."""  import json from typing import Optional  from tokenizers import normalize...

[View in documentation](tokenization_realm_fast.py_docs.md)

### `unk_token`

Occurrences: 4

Context: ...t to lowercase the input when tokenizing.         unk_token (`str`, *optional*, defaults to `"[UNK]"`):      ...

[View in documentation](tokenization_realm_fast.py_docs.md)

### `vocab_file`

Occurrences: 4

Context: ...gging.get_logger(__name__)  VOCAB_FILES_NAMES = {"vocab_file": "vocab.txt", "tokenizer_file": "tokenizer.json"...

[View in documentation](tokenization_realm_fast.py_docs.md)

### `vocab_files_names`

Occurrences: 1

Context: ...            The prefix for subwords.     """      vocab_files_names = VOCAB_FILES_NAMES     slow_tokenizer_class = Re...

[View in documentation](tokenization_realm_fast.py_docs.md)

### `wordpieces_prefix`

Occurrences: 1

Context: ...or `lowercase` (as in the original BERT).         wordpieces_prefix (`str`, *optional*, defaults to `"##"`):         ...

[View in documentation](tokenization_realm_fast.py_docs.md)

