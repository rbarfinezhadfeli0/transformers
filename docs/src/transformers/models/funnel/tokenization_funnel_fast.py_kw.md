# Keywords: tokenization_funnel_fast.py

**File**: `src/transformers/models/funnel/tokenization_funnel_fast.py`
**Keywords extracted**: 51

---

## Keyword Index

### `BertTokenizerFast`

Occurrences: 2

Context: ...m transformers.models.bert.tokenization_bert_fast.BertTokenizerFast.build_inputs_with_special_tokens with BERT->Funne...

[View in documentation](tokenization_funnel_fast.py_docs.md)

### `FunnelTokenizer`

Occurrences: 2

Context: ...s import logging from .tokenization_funnel import FunnelTokenizer   logger = logging.get_logger(__name__)  VOCAB_FI...

[View in documentation](tokenization_funnel_fast.py_docs.md)

### `FunnelTokenizerFast`

Occurrences: 2

Context: ...base",     "xlarge",     "xlarge-base", ]   class FunnelTokenizerFast(PreTrainedTokenizerFast):     r"""     Construct ...

[View in documentation](tokenization_funnel_fast.py_docs.md)

### `HuggingFace`

Occurrences: 2

Context: ...# coding=utf-8 # Copyright 2020 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](tokenization_funnel_fast.py_docs.md)

### `Optional`

Occurrences: 5

Context: ...l Transformer."""  import json from typing import Optional  from tokenizers import normalizers  from ...toke...

[View in documentation](tokenization_funnel_fast.py_docs.md)

### `PreTrainedTokenizerFast`

Occurrences: 3

Context: ...rmalizers  from ...tokenization_utils_fast import PreTrainedTokenizerFast from ...utils import logging from .tokenization_f...

[View in documentation](tokenization_funnel_fast.py_docs.md)

### `WordPiece`

Occurrences: 1

Context: ... by HuggingFace's *tokenizers* library). Based on WordPiece.      This tokenizer inherits from [`PreTrainedTo...

[View in documentation](tokenization_funnel_fast.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...Tokenizer     cls_token_type_id: int = 2      def __init__(         self,         vocab_file=None,         t...

[View in documentation](tokenization_funnel_fast.py_docs.md)

### `backend_tokenizer`

Occurrences: 2

Context: ...    )          normalizer_state = json.loads(self.backend_tokenizer.normalizer.__getstate__())         if (          ...

[View in documentation](tokenization_funnel_fast.py_docs.md)

### `bos_token`

Occurrences: 4

Context: ...om/huggingface/transformers/issues/328)).         bos_token (`str`, `optional`, defaults to `"<s>"`):        ...

[View in documentation](tokenization_funnel_fast.py_docs.md)

### `build_inputs_with_special_tokens`

Occurrences: 2

Context: ...els.bert.tokenization_bert_fast.BertTokenizerFast.build_inputs_with_special_tokens with BERT->Funnel     def build_inputs_with_speci...

[View in documentation](tokenization_funnel_fast.py_docs.md)

### `clean_text`

Occurrences: 4

Context: ...oken which the model will try to predict.         clean_text (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](tokenization_funnel_fast.py_docs.md)

### `cls_token`

Occurrences: 4

Context: ... batching sequences of different lengths.         cls_token (`str`, *optional*, defaults to `"<cls>"`):      ...

[View in documentation](tokenization_funnel_fast.py_docs.md)

### `cls_token_id`

Occurrences: 2

Context: ...pecial tokens.         """         output = [self.cls_token_id] + token_ids_0 + [self.sep_token_id]          if ...

[View in documentation](tokenization_funnel_fast.py_docs.md)

### `cls_token_type_id`

Occurrences: 3

Context: ...ES     slow_tokenizer_class = FunnelTokenizer     cls_token_type_id: int = 2      def __init__(         self,        ...

[View in documentation](tokenization_funnel_fast.py_docs.md)

### `create_token_type_ids_from_sequences`

Occurrences: 1

Context: ...elf.sep_token_id]          return output      def create_token_type_ids_from_sequences(         self, token_ids_0: list[int], token_ids_...

[View in documentation](tokenization_funnel_fast.py_docs.md)

### `do_lower_case`

Occurrences: 9

Context: ...          File containing the vocabulary.         do_lower_case (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](tokenization_funnel_fast.py_docs.md)

### `eos_token`

Occurrences: 4

Context: ...         The beginning of sentence token.         eos_token (`str`, `optional`, defaults to `"</s>"`):       ...

[View in documentation](tokenization_funnel_fast.py_docs.md)

### `filename_prefix`

Occurrences: 2

Context: ...   def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> tuple[str]:         fil...

[View in documentation](tokenization_funnel_fast.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ..._funnel import FunnelTokenizer   logger = logging.get_logger(__name__)  VOCAB_FILES_NAMES = {"vocab_file": "vo...

[View in documentation](tokenization_funnel_fast.py_docs.md)

### `handle_chinese_chars`

Occurrences: 2

Context: ...trip_accents             or normalizer_state.get("handle_chinese_chars", tokenize_chinese_chars) != tokenize_chinese_cha...

[View in documentation](tokenization_funnel_fast.py_docs.md)

### `json`

Occurrences: 3

Context: ...nization class for Funnel Transformer."""  import json from typing import Optional  from tokenizers impo...

[View in documentation](tokenization_funnel_fast.py_docs.md)

### `logging`

Occurrences: 2

Context: ...port PreTrainedTokenizerFast from ...utils import logging from .tokenization_funnel import FunnelTokenizer ...

[View in documentation](tokenization_funnel_fast.py_docs.md)

### `mask_token`

Occurrences: 4

Context: ... sequence when built with special tokens.         mask_token (`str`, *optional*, defaults to `"<mask>"`):     ...

[View in documentation](tokenization_funnel_fast.py_docs.md)

### `multiple`

Occurrences: 1

Context: ...oken, which is used when building a sequence from multiple sequences, e.g. two sequences for             seq...

[View in documentation](tokenization_funnel_fast.py_docs.md)

### `normalizer_class`

Occurrences: 2

Context: ... != tokenize_chinese_chars         ):             normalizer_class = getattr(normalizers, normalizer_state.pop("type...

[View in documentation](tokenization_funnel_fast.py_docs.md)

### `normalizer_state`

Occurrences: 9

Context: ..._prefix,             **kwargs,         )          normalizer_state = json.loads(self.backend_tokenizer.normalizer.__...

[View in documentation](tokenization_funnel_fast.py_docs.md)

### `normalizers`

Occurrences: 2

Context: ...om typing import Optional  from tokenizers import normalizers  from ...tokenization_utils_fast import PreTraine...

[View in documentation](tokenization_funnel_fast.py_docs.md)

### `pad_token`

Occurrences: 4

Context: ... of a sequence built with special tokens.         pad_token (`str`, *optional*, defaults to `"<pad>"`):      ...

[View in documentation](tokenization_funnel_fast.py_docs.md)

### `save_directory`

Occurrences: 2

Context: ...ast.save_vocabulary     def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> t...

[View in documentation](tokenization_funnel_fast.py_docs.md)

### `save_vocabulary`

Occurrences: 2

Context: ...els.bert.tokenization_bert_fast.BertTokenizerFast.save_vocabulary     def save_vocabulary(self, save_directory: str...

[View in documentation](tokenization_funnel_fast.py_docs.md)

### `sep_token`

Occurrences: 4

Context: ...set to be this             token instead.         sep_token (`str`, *optional*, defaults to `"<sep>"`):      ...

[View in documentation](tokenization_funnel_fast.py_docs.md)

### `sep_token_id`

Occurrences: 3

Context: ...utput = [self.cls_token_id] + token_ids_0 + [self.sep_token_id]          if token_ids_1 is not None:            ...

[View in documentation](tokenization_funnel_fast.py_docs.md)

### `slow_tokenizer_class`

Occurrences: 1

Context: ...""      vocab_files_names = VOCAB_FILES_NAMES     slow_tokenizer_class = FunnelTokenizer     cls_token_type_id: int = 2 ...

[View in documentation](tokenization_funnel_fast.py_docs.md)

### `strip_accents`

Occurrences: 9

Context: ...):             The end of sentence token.         strip_accents (`bool`, *optional*):             Whether or not ...

[View in documentation](tokenization_funnel_fast.py_docs.md)

### `tokenization_bert_fast`

Occurrences: 2

Context: ..._case      # Copied from transformers.models.bert.tokenization_bert_fast.BertTokenizerFast.build_inputs_with_special_token...

[View in documentation](tokenization_funnel_fast.py_docs.md)

### `tokenization_funnel`

Occurrences: 1

Context: ...dTokenizerFast from ...utils import logging from .tokenization_funnel import FunnelTokenizer   logger = logging.get_log...

[View in documentation](tokenization_funnel_fast.py_docs.md)

### `tokenization_utils_fast`

Occurrences: 1

Context: ...onal  from tokenizers import normalizers  from ...tokenization_utils_fast import PreTrainedTokenizerFast from ...utils impo...

[View in documentation](tokenization_funnel_fast.py_docs.md)

### `tokenize_chinese_chars`

Occurrences: 7

Context: ...          whitespaces by the classic one.         tokenize_chinese_chars (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](tokenization_funnel_fast.py_docs.md)

### `tokenizer_file`

Occurrences: 4

Context: ... VOCAB_FILES_NAMES = {"vocab_file": "vocab.txt", "tokenizer_file": "tokenizer.json"}  _model_names = [     "small"...

[View in documentation](tokenization_funnel_fast.py_docs.md)

### `tokenizers`

Occurrences: 2

Context: ...""  import json from typing import Optional  from tokenizers import normalizers  from ...tokenization_utils_fa...

[View in documentation](tokenization_funnel_fast.py_docs.md)

### `transformers.models.bert.tokenization_bert_fast.BertTokenizerFast.build_inputs_with_special_tokens`

Occurrences: 1

Context: ....do_lower_case = do_lower_case      # Copied from transformers.models.bert.tokenization_bert_fast.BertTokenizerFast.build_inputs_with_special_tokens with BERT->Funnel     def build_inputs_with_speci...

[View in documentation](tokenization_funnel_fast.py_docs.md)

### `transformers.models.bert.tokenization_bert_fast.BertTokenizerFast.save_vocabulary`

Occurrences: 1

Context: ...+ len(token_ids_1 + sep) * [1]      # Copied from transformers.models.bert.tokenization_bert_fast.BertTokenizerFast.save_vocabulary     def save_vocabulary(self, save_directory: str...

[View in documentation](tokenization_funnel_fast.py_docs.md)

### `typing`

Occurrences: 1

Context: ...lass for Funnel Transformer."""  import json from typing import Optional  from tokenizers import normalize...

[View in documentation](tokenization_funnel_fast.py_docs.md)

### `unk_token`

Occurrences: 4

Context: ...t to lowercase the input when tokenizing.         unk_token (`str`, *optional*, defaults to `"<unk>"`):      ...

[View in documentation](tokenization_funnel_fast.py_docs.md)

### `vocab_file`

Occurrences: 4

Context: ...gging.get_logger(__name__)  VOCAB_FILES_NAMES = {"vocab_file": "vocab.txt", "tokenizer_file": "tokenizer.json"...

[View in documentation](tokenization_funnel_fast.py_docs.md)

### `vocab_files_names`

Occurrences: 1

Context: ...            The prefix for subwords.     """      vocab_files_names = VOCAB_FILES_NAMES     slow_tokenizer_class = Fu...

[View in documentation](tokenization_funnel_fast.py_docs.md)

### `wordpieces_prefix`

Occurrences: 4

Context: ...or `lowercase` (as in the original BERT).         wordpieces_prefix (`str`, *optional*, defaults to `"##"`):         ...

[View in documentation](tokenization_funnel_fast.py_docs.md)

