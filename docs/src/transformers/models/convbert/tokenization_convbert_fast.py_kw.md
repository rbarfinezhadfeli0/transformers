# Keywords: tokenization_convbert_fast.py

**File**: `src/transformers/models/convbert/tokenization_convbert_fast.py`
**Keywords extracted**: 48

---

## Keyword Index

### `BertTokenizerFast`

Occurrences: 1

Context: ...m transformers.models.bert.tokenization_bert_fast.BertTokenizerFast with bert-base-cased->YituTech/conv-bert-base, Be...

[View in documentation](tokenization_convbert_fast.py_docs.md)

### `ConvBert`

Occurrences: 1

Context: ...h bert-base-cased->YituTech/conv-bert-base, Bert->ConvBert, BERT->ConvBERT class ConvBertTokenizerFast(PreTr...

[View in documentation](tokenization_convbert_fast.py_docs.md)

### `ConvBertTokenizer`

Occurrences: 2

Context: ...import logging from .tokenization_convbert import ConvBertTokenizer   logger = logging.get_logger(__name__)  VOCAB_FI...

[View in documentation](tokenization_convbert_fast.py_docs.md)

### `ConvBertTokenizerFast`

Occurrences: 2

Context: ...v-bert-base, Bert->ConvBert, BERT->ConvBERT class ConvBertTokenizerFast(PreTrainedTokenizerFast):     r"""     Construct ...

[View in documentation](tokenization_convbert_fast.py_docs.md)

### `HuggingFace`

Occurrences: 2

Context: ...# coding=utf-8 # Copyright The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](tokenization_convbert_fast.py_docs.md)

### `Optional`

Occurrences: 3

Context: ... for ConvBERT."""  import json from typing import Optional  from tokenizers import normalizers  from ...toke...

[View in documentation](tokenization_convbert_fast.py_docs.md)

### `PreTrainedTokenizerFast`

Occurrences: 3

Context: ...rmalizers  from ...tokenization_utils_fast import PreTrainedTokenizerFast from ...utils import logging from .tokenization_c...

[View in documentation](tokenization_convbert_fast.py_docs.md)

### `WordPiece`

Occurrences: 1

Context: ... by HuggingFace's *tokenizers* library). Based on WordPiece.      This tokenizer inherits from [`PreTrainedTo...

[View in documentation](tokenization_convbert_fast.py_docs.md)

### `YituTech`

Occurrences: 1

Context: ...bert_fast.BertTokenizerFast with bert-base-cased->YituTech/conv-bert-base, Bert->ConvBert, BERT->ConvBERT cl...

[View in documentation](tokenization_convbert_fast.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...slow_tokenizer_class = ConvBertTokenizer      def __init__(         self,         vocab_file=None,         t...

[View in documentation](tokenization_convbert_fast.py_docs.md)

### `backend_tokenizer`

Occurrences: 2

Context: ...    )          normalizer_state = json.loads(self.backend_tokenizer.normalizer.__getstate__())         if (          ...

[View in documentation](tokenization_convbert_fast.py_docs.md)

### `build_inputs_with_special_tokens`

Occurrences: 1

Context: ...      self.do_lower_case = do_lower_case      def build_inputs_with_special_tokens(self, token_ids_0, token_ids_1=None):         """...

[View in documentation](tokenization_convbert_fast.py_docs.md)

### `clean_text`

Occurrences: 1

Context: ...oken which the model will try to predict.         clean_text (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](tokenization_convbert_fast.py_docs.md)

### `cls_token`

Occurrences: 4

Context: ... batching sequences of different lengths.         cls_token (`str`, *optional*, defaults to `"[CLS]"`):      ...

[View in documentation](tokenization_convbert_fast.py_docs.md)

### `cls_token_id`

Occurrences: 1

Context: ...pecial tokens.         """         output = [self.cls_token_id] + token_ids_0 + [self.sep_token_id]          if ...

[View in documentation](tokenization_convbert_fast.py_docs.md)

### `do_lower_case`

Occurrences: 9

Context: ...          File containing the vocabulary.         do_lower_case (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](tokenization_convbert_fast.py_docs.md)

### `filename_prefix`

Occurrences: 2

Context: ...   def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> tuple[str]:         fil...

[View in documentation](tokenization_convbert_fast.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...vbert import ConvBertTokenizer   logger = logging.get_logger(__name__)  VOCAB_FILES_NAMES = {"vocab_file": "vo...

[View in documentation](tokenization_convbert_fast.py_docs.md)

### `handle_chinese_chars`

Occurrences: 2

Context: ...trip_accents             or normalizer_state.get("handle_chinese_chars", tokenize_chinese_chars) != tokenize_chinese_cha...

[View in documentation](tokenization_convbert_fast.py_docs.md)

### `json`

Occurrences: 2

Context: ... """Tokenization classes for ConvBERT."""  import json from typing import Optional  from tokenizers impo...

[View in documentation](tokenization_convbert_fast.py_docs.md)

### `logging`

Occurrences: 2

Context: ...port PreTrainedTokenizerFast from ...utils import logging from .tokenization_convbert import ConvBertTokeni...

[View in documentation](tokenization_convbert_fast.py_docs.md)

### `mask_token`

Occurrences: 4

Context: ... sequence when built with special tokens.         mask_token (`str`, *optional*, defaults to `"[MASK]"`):     ...

[View in documentation](tokenization_convbert_fast.py_docs.md)

### `multiple`

Occurrences: 1

Context: ...oken, which is used when building a sequence from multiple sequences, e.g. two sequences for             seq...

[View in documentation](tokenization_convbert_fast.py_docs.md)

### `normalizer_class`

Occurrences: 2

Context: ... != tokenize_chinese_chars         ):             normalizer_class = getattr(normalizers, normalizer_state.pop("type...

[View in documentation](tokenization_convbert_fast.py_docs.md)

### `normalizer_state`

Occurrences: 9

Context: ...accents,             **kwargs,         )          normalizer_state = json.loads(self.backend_tokenizer.normalizer.__...

[View in documentation](tokenization_convbert_fast.py_docs.md)

### `normalizers`

Occurrences: 2

Context: ...om typing import Optional  from tokenizers import normalizers  from ...tokenization_utils_fast import PreTraine...

[View in documentation](tokenization_convbert_fast.py_docs.md)

### `pad_token`

Occurrences: 4

Context: ... of a sequence built with special tokens.         pad_token (`str`, *optional*, defaults to `"[PAD]"`):      ...

[View in documentation](tokenization_convbert_fast.py_docs.md)

### `save_directory`

Occurrences: 2

Context: ...     return output      def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> t...

[View in documentation](tokenization_convbert_fast.py_docs.md)

### `save_vocabulary`

Occurrences: 1

Context: ...elf.sep_token_id]          return output      def save_vocabulary(self, save_directory: str, filename_prefix: Optio...

[View in documentation](tokenization_convbert_fast.py_docs.md)

### `sep_token`

Occurrences: 4

Context: ...set to be this             token instead.         sep_token (`str`, *optional*, defaults to `"[SEP]"`):      ...

[View in documentation](tokenization_convbert_fast.py_docs.md)

### `sep_token_id`

Occurrences: 2

Context: ...utput = [self.cls_token_id] + token_ids_0 + [self.sep_token_id]          if token_ids_1 is not None:            ...

[View in documentation](tokenization_convbert_fast.py_docs.md)

### `slow_tokenizer_class`

Occurrences: 1

Context: ...""      vocab_files_names = VOCAB_FILES_NAMES     slow_tokenizer_class = ConvBertTokenizer      def __init__(         se...

[View in documentation](tokenization_convbert_fast.py_docs.md)

### `strip_accents`

Occurrences: 9

Context: ...om/huggingface/transformers/issues/328)).         strip_accents (`bool`, *optional*):             Whether or not ...

[View in documentation](tokenization_convbert_fast.py_docs.md)

### `tokenization_bert_fast`

Occurrences: 1

Context: ...ab.txt"}   # Copied from transformers.models.bert.tokenization_bert_fast.BertTokenizerFast with bert-base-cased->YituTech/...

[View in documentation](tokenization_convbert_fast.py_docs.md)

### `tokenization_convbert`

Occurrences: 1

Context: ...dTokenizerFast from ...utils import logging from .tokenization_convbert import ConvBertTokenizer   logger = logging.get_l...

[View in documentation](tokenization_convbert_fast.py_docs.md)

### `tokenization_utils_fast`

Occurrences: 1

Context: ...onal  from tokenizers import normalizers  from ...tokenization_utils_fast import PreTrainedTokenizerFast from ...utils impo...

[View in documentation](tokenization_convbert_fast.py_docs.md)

### `tokenize_chinese_chars`

Occurrences: 7

Context: ...          whitespaces by the classic one.         tokenize_chinese_chars (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](tokenization_convbert_fast.py_docs.md)

### `tokenizer_file`

Occurrences: 3

Context: ..._(         self,         vocab_file=None,         tokenizer_file=None,         do_lower_case=True,         unk_tok...

[View in documentation](tokenization_convbert_fast.py_docs.md)

### `tokenizers`

Occurrences: 2

Context: ...""  import json from typing import Optional  from tokenizers import normalizers  from ...tokenization_utils_fa...

[View in documentation](tokenization_convbert_fast.py_docs.md)

### `transformers.models.bert.tokenization_bert_fast.BertTokenizerFast`

Occurrences: 1

Context: ...MES = {"vocab_file": "vocab.txt"}   # Copied from transformers.models.bert.tokenization_bert_fast.BertTokenizerFast with bert-base-cased->YituTech/conv-bert-base, Be...

[View in documentation](tokenization_convbert_fast.py_docs.md)

### `typing`

Occurrences: 1

Context: ...zation classes for ConvBERT."""  import json from typing import Optional  from tokenizers import normalize...

[View in documentation](tokenization_convbert_fast.py_docs.md)

### `unk_token`

Occurrences: 4

Context: ...t to lowercase the input when tokenizing.         unk_token (`str`, *optional*, defaults to `"[UNK]"`):      ...

[View in documentation](tokenization_convbert_fast.py_docs.md)

### `vocab_file`

Occurrences: 4

Context: ...gging.get_logger(__name__)  VOCAB_FILES_NAMES = {"vocab_file": "vocab.txt"}   # Copied from transformers.model...

[View in documentation](tokenization_convbert_fast.py_docs.md)

### `vocab_files_names`

Occurrences: 1

Context: ...            The prefix for subwords.     """      vocab_files_names = VOCAB_FILES_NAMES     slow_tokenizer_class = Co...

[View in documentation](tokenization_convbert_fast.py_docs.md)

### `wordpieces_prefix`

Occurrences: 1

Context: ...lowercase` (as in the original ConvBERT).         wordpieces_prefix (`str`, *optional*, defaults to `"##"`):         ...

[View in documentation](tokenization_convbert_fast.py_docs.md)

