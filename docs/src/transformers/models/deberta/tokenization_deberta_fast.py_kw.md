# Keywords: tokenization_deberta_fast.py

**File**: `src/transformers/models/deberta/tokenization_deberta_fast.py`
**Keywords extracted**: 51

---

## Keyword Index

### `AddedToken`

Occurrences: 2

Context: ... Optional  from ...tokenization_utils_base import AddedToken, BatchEncoding from ...tokenization_utils_fast im...

[View in documentation](tokenization_deberta_fast.py_docs.md)

### `BatchEncoding`

Occurrences: 3

Context: ...rom ...tokenization_utils_base import AddedToken, BatchEncoding from ...tokenization_utils_fast import PreTrained...

[View in documentation](tokenization_deberta_fast.py_docs.md)

### `DebertaTokenizer`

Occurrences: 2

Context: ... import logging from .tokenization_deberta import DebertaTokenizer   logger = logging.get_logger(__name__)  VOCAB_FI...

[View in documentation](tokenization_deberta_fast.py_docs.md)

### `DebertaTokenizerFast`

Occurrences: 4

Context: ...txt", "tokenizer_file": "tokenizer.json"}   class DebertaTokenizerFast(PreTrainedTokenizerFast):     """     Construct a...

[View in documentation](tokenization_deberta_fast.py_docs.md)

### `HuggingFace`

Occurrences: 2

Context: ...# coding=utf-8 # Copyright 2020 Microsoft and the HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](tokenization_deberta_fast.py_docs.md)

### `Optional`

Occurrences: 4

Context: ...n class for model DeBERTa."""  from typing import Optional  from ...tokenization_utils_base import AddedToke...

[View in documentation](tokenization_deberta_fast.py_docs.md)

### `PreTrainedTokenizerFast`

Occurrences: 3

Context: ...chEncoding from ...tokenization_utils_fast import PreTrainedTokenizerFast from ...utils import logging from .tokenization_d...

[View in documentation](tokenization_deberta_fast.py_docs.md)

### `__init__`

Occurrences: 2

Context: ... slow_tokenizer_class = DebertaTokenizer      def __init__(         self,         vocab_file=None,         m...

[View in documentation](tokenization_deberta_fast.py_docs.md)

### `_batch_encode_plus`

Occurrences: 3

Context: ...els.gpt2.tokenization_gpt2_fast.GPT2TokenizerFast._batch_encode_plus     def _batch_encode_plus(self, *args, **kwargs)...

[View in documentation](tokenization_deberta_fast.py_docs.md)

### `_encode_plus`

Occurrences: 3

Context: ...els.gpt2.tokenization_gpt2_fast.GPT2TokenizerFast._encode_plus     def _encode_plus(self, *args, **kwargs) -> Ba...

[View in documentation](tokenization_deberta_fast.py_docs.md)

### `add_bos_token`

Occurrences: 2

Context: ...ace,             **kwargs,         )         self.add_bos_token = kwargs.pop("add_bos_token", False)      @proper...

[View in documentation](tokenization_deberta_fast.py_docs.md)

### `add_prefix_space`

Occurrences: 10

Context: ...     You can get around that behavior by passing `add_prefix_space=True` when instantiating this tokenizer, but sinc...

[View in documentation](tokenization_deberta_fast.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ...ILES_NAMES     model_input_names = ["input_ids", "attention_mask", "token_type_ids"]     slow_tokenizer_class = De...

[View in documentation](tokenization_deberta_fast.py_docs.md)

### `bos_token`

Occurrences: 4

Context: ....html#bytes.decode) for more information.         bos_token (`str`, *optional*, defaults to `"[CLS]"`):      ...

[View in documentation](tokenization_deberta_fast.py_docs.md)

### `build_inputs_with_special_tokens`

Occurrences: 1

Context: ...e value         self._mask_token = value      def build_inputs_with_special_tokens(         self, token_ids_0: list[int], token_ids_...

[View in documentation](tokenization_deberta_fast.py_docs.md)

### `cls_token`

Occurrences: 4

Context: ... of a sequence built with special tokens.         cls_token (`str`, *optional*, defaults to `"[CLS]"`):      ...

[View in documentation](tokenization_deberta_fast.py_docs.md)

### `cls_token_id`

Occurrences: 2

Context: ... if token_ids_1 is None:             return [self.cls_token_id] + token_ids_0 + [self.sep_token_id]         cls ...

[View in documentation](tokenization_deberta_fast.py_docs.md)

### `eos_token`

Occurrences: 4

Context: ...         The beginning of sequence token.         eos_token (`str`, *optional*, defaults to `"[SEP]"`):      ...

[View in documentation](tokenization_deberta_fast.py_docs.md)

### `filename_prefix`

Occurrences: 2

Context: ...   def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> tuple[str]:         fil...

[View in documentation](tokenization_deberta_fast.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ...zerFast      >>> tokenizer = DebertaTokenizerFast.from_pretrained("microsoft/deberta-base")     >>> tokenizer("Hell...

[View in documentation](tokenization_deberta_fast.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...eberta import DebertaTokenizer   logger = logging.get_logger(__name__)  VOCAB_FILES_NAMES = {"vocab_file": "vo...

[View in documentation](tokenization_deberta_fast.py_docs.md)

### `input_ids`

Occurrences: 3

Context: .../deberta-base")     >>> tokenizer("Hello world")["input_ids"]     [1, 31414, 232, 2]      >>> tokenizer(" Hel...

[View in documentation](tokenization_deberta_fast.py_docs.md)

### `is_split_into_words`

Occurrences: 7

Context: ...e in performance.      <Tip>      When used with `is_split_into_words=True`, this tokenizer needs to be instantiated wi...

[View in documentation](tokenization_deberta_fast.py_docs.md)

### `logging`

Occurrences: 2

Context: ...port PreTrainedTokenizerFast from ...utils import logging from .tokenization_deberta import DebertaTokenize...

[View in documentation](tokenization_deberta_fast.py_docs.md)

### `mask_token`

Occurrences: 8

Context: ... batching sequences of different lengths.         mask_token (`str`, *optional*, defaults to `"[MASK]"`):     ...

[View in documentation](tokenization_deberta_fast.py_docs.md)

### `merges_file`

Occurrences: 4

Context: ...VOCAB_FILES_NAMES = {"vocab_file": "vocab.json", "merges_file": "merges.txt", "tokenizer_file": "tokenizer.json...

[View in documentation](tokenization_deberta_fast.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...""      vocab_files_names = VOCAB_FILES_NAMES     model_input_names = ["input_ids", "attention_mask", "token_type_ids...

[View in documentation](tokenization_deberta_fast.py_docs.md)

### `multiple`

Occurrences: 1

Context: ...oken, which is used when building a sequence from multiple sequences, e.g. two sequences for             seq...

[View in documentation](tokenization_deberta_fast.py_docs.md)

### `pad_token`

Occurrences: 4

Context: ...set to be this             token instead.         pad_token (`str`, *optional*, defaults to `"[PAD]"`):      ...

[View in documentation](tokenization_deberta_fast.py_docs.md)

### `save_directory`

Occurrences: 2

Context: ...ast.save_vocabulary     def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> t...

[View in documentation](tokenization_deberta_fast.py_docs.md)

### `save_vocabulary`

Occurrences: 2

Context: ...els.gpt2.tokenization_gpt2_fast.GPT2TokenizerFast.save_vocabulary     def save_vocabulary(self, save_directory: str...

[View in documentation](tokenization_deberta_fast.py_docs.md)

### `sep_token`

Occurrences: 4

Context: ...):             The end of sequence token.         sep_token (`str`, *optional*, defaults to `"[SEP]"`):      ...

[View in documentation](tokenization_deberta_fast.py_docs.md)

### `sep_token_id`

Occurrences: 2

Context: ... return [self.cls_token_id] + token_ids_0 + [self.sep_token_id]         cls = [self.cls_token_id]         sep = ...

[View in documentation](tokenization_deberta_fast.py_docs.md)

### `slow_tokenizer_class`

Occurrences: 1

Context: ...put_ids", "attention_mask", "token_type_ids"]     slow_tokenizer_class = DebertaTokenizer      def __init__(         sel...

[View in documentation](tokenization_deberta_fast.py_docs.md)

### `token_type_ids`

Occurrences: 1

Context: ...el_input_names = ["input_ids", "attention_mask", "token_type_ids"]     slow_tokenizer_class = DebertaTokenizer    ...

[View in documentation](tokenization_deberta_fast.py_docs.md)

### `tokenization_deberta`

Occurrences: 1

Context: ...dTokenizerFast from ...utils import logging from .tokenization_deberta import DebertaTokenizer   logger = logging.get_lo...

[View in documentation](tokenization_deberta_fast.py_docs.md)

### `tokenization_utils_base`

Occurrences: 1

Context: ...DeBERTa."""  from typing import Optional  from ...tokenization_utils_base import AddedToken, BatchEncoding from ...tokeniza...

[View in documentation](tokenization_deberta_fast.py_docs.md)

### `tokenization_utils_fast`

Occurrences: 1

Context: ...ils_base import AddedToken, BatchEncoding from ...tokenization_utils_fast import PreTrainedTokenizerFast from ...utils impo...

[View in documentation](tokenization_deberta_fast.py_docs.md)

### `tokenizer_file`

Occurrences: 5

Context: ...ile": "vocab.json", "merges_file": "merges.txt", "tokenizer_file": "tokenizer.json"}   class DebertaTokenizerFast(...

[View in documentation](tokenization_deberta_fast.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...ithout space) or not:      ```python     >>> from transformers import DebertaTokenizerFast      >>> tokenizer = ...

[View in documentation](tokenization_deberta_fast.py_docs.md)

### `transformers.models.gpt2.tokenization_gpt2_fast.GPT2TokenizerFast._batch_encode_plus`

Occurrences: 1

Context: ...ds_0 + sep + token_ids_1 + sep      # Copied from transformers.models.gpt2.tokenization_gpt2_fast.GPT2TokenizerFast._batch_encode_plus     def _batch_encode_plus(self, *args, **kwargs)...

[View in documentation](tokenization_deberta_fast.py_docs.md)

### `transformers.models.gpt2.tokenization_gpt2_fast.GPT2TokenizerFast._encode_plus`

Occurrences: 1

Context: ...h_encode_plus(*args, **kwargs)      # Copied from transformers.models.gpt2.tokenization_gpt2_fast.GPT2TokenizerFast._encode_plus     def _encode_plus(self, *args, **kwargs) -> Ba...

[View in documentation](tokenization_deberta_fast.py_docs.md)

### `transformers.models.gpt2.tokenization_gpt2_fast.GPT2TokenizerFast.save_vocabulary`

Occurrences: 1

Context: ...._encode_plus(*args, **kwargs)      # Copied from transformers.models.gpt2.tokenization_gpt2_fast.GPT2TokenizerFast.save_vocabulary     def save_vocabulary(self, save_directory: str...

[View in documentation](tokenization_deberta_fast.py_docs.md)

### `typing`

Occurrences: 1

Context: ...st Tokenization class for model DeBERTa."""  from typing import Optional  from ...tokenization_utils_base ...

[View in documentation](tokenization_deberta_fast.py_docs.md)

### `unk_token`

Occurrences: 4

Context: ... sequence when built with special tokens.         unk_token (`str`, *optional*, defaults to `"[UNK]"`):      ...

[View in documentation](tokenization_deberta_fast.py_docs.md)

### `vocab_file`

Occurrences: 4

Context: ...gging.get_logger(__name__)  VOCAB_FILES_NAMES = {"vocab_file": "vocab.json", "merges_file": "merges.txt", "tok...

[View in documentation](tokenization_deberta_fast.py_docs.md)

### `vocab_files_names`

Occurrences: 1

Context: ...ng of words by the preceding space).     """      vocab_files_names = VOCAB_FILES_NAMES     model_input_names = ["inp...

[View in documentation](tokenization_deberta_fast.py_docs.md)

