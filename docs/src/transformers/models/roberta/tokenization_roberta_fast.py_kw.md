# Keywords: tokenization_roberta_fast.py

**File**: `src/transformers/models/roberta/tokenization_roberta_fast.py`
**Keywords extracted**: 61

---

## Keyword Index

### `AddedToken`

Occurrences: 3

Context: ...rocessors  from ...tokenization_utils_base import AddedToken, BatchEncoding from ...tokenization_utils_fast im...

[View in documentation](tokenization_roberta_fast.py_docs.md)

### `BatchEncoding`

Occurrences: 3

Context: ...rom ...tokenization_utils_base import AddedToken, BatchEncoding from ...tokenization_utils_fast import PreTrained...

[View in documentation](tokenization_roberta_fast.py_docs.md)

### `HuggingFace`

Occurrences: 2

Context: ...# Copyright 2018 The Open AI Team Authors and The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](tokenization_roberta_fast.py_docs.md)

### `Optional`

Occurrences: 4

Context: ...s for RoBERTa."""  import json from typing import Optional  from tokenizers import processors  from ...token...

[View in documentation](tokenization_roberta_fast.py_docs.md)

### `PreTrainedTokenizerFast`

Occurrences: 3

Context: ...chEncoding from ...tokenization_utils_fast import PreTrainedTokenizerFast from ...utils import logging from .tokenization_r...

[View in documentation](tokenization_roberta_fast.py_docs.md)

### `RobertaTokenizer`

Occurrences: 2

Context: ... import logging from .tokenization_roberta import RobertaTokenizer   logger = logging.get_logger(__name__)  VOCAB_FI...

[View in documentation](tokenization_roberta_fast.py_docs.md)

### `RobertaTokenizerFast`

Occurrences: 4

Context: ...txt", "tokenizer_file": "tokenizer.json"}   class RobertaTokenizerFast(PreTrainedTokenizerFast):     """     Construct a...

[View in documentation](tokenization_roberta_fast.py_docs.md)

### `__init__`

Occurrences: 2

Context: ... slow_tokenizer_class = RobertaTokenizer      def __init__(         self,         vocab_file=None,         m...

[View in documentation](tokenization_roberta_fast.py_docs.md)

### `_batch_encode_plus`

Occurrences: 2

Context: ...e value         self._mask_token = value      def _batch_encode_plus(self, *args, **kwargs) -> BatchEncoding:         ...

[View in documentation](tokenization_roberta_fast.py_docs.md)

### `_encode_plus`

Occurrences: 2

Context: ...er()._batch_encode_plus(*args, **kwargs)      def _encode_plus(self, *args, **kwargs) -> BatchEncoding:         ...

[View in documentation](tokenization_roberta_fast.py_docs.md)

### `add_prefix_space`

Occurrences: 15

Context: ...     You can get around that behavior by passing `add_prefix_space=True` when instantiating this tokenizer or when y...

[View in documentation](tokenization_roberta_fast.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ...ILES_NAMES     model_input_names = ["input_ids", "attention_mask"]     slow_tokenizer_class = RobertaTokenizer    ...

[View in documentation](tokenization_roberta_fast.py_docs.md)

### `backend_tokenizer`

Occurrences: 2

Context: ...      tokenizer_component_instance = getattr(self.backend_tokenizer, tokenizer_component, None)         if tokenizer_...

[View in documentation](tokenization_roberta_fast.py_docs.md)

### `bos_token`

Occurrences: 4

Context: ....html#bytes.decode) for more information.         bos_token (`str`, *optional*, defaults to `"<s>"`):        ...

[View in documentation](tokenization_roberta_fast.py_docs.md)

### `bos_token_id`

Occurrences: 1

Context: ..._ids_0, token_ids_1=None):         output = [self.bos_token_id] + token_ids_0 + [self.eos_token_id]         if t...

[View in documentation](tokenization_roberta_fast.py_docs.md)

### `build_inputs_with_special_tokens`

Occurrences: 1

Context: ...name_prefix)         return tuple(files)      def build_inputs_with_special_tokens(self, token_ids_0, token_ids_1=None):         out...

[View in documentation](tokenization_roberta_fast.py_docs.md)

### `changes_to_apply`

Occurrences: 4

Context: ...  state["cls"] = tuple(state["cls"])              changes_to_apply = False              if state.get("add_prefix_spa...

[View in documentation](tokenization_roberta_fast.py_docs.md)

### `cls_token`

Occurrences: 5

Context: ...g of             sequence. The token used is the `cls_token`.              </Tip>          eos_token (`str`, ...

[View in documentation](tokenization_roberta_fast.py_docs.md)

### `cls_token_id`

Occurrences: 1

Context: ...    sep = [self.sep_token_id]         cls = [self.cls_token_id]          if token_ids_1 is None:             ret...

[View in documentation](tokenization_roberta_fast.py_docs.md)

### `component_class`

Occurrences: 2

Context: ...             if changes_to_apply:                 component_class = getattr(processors, state.pop("type"))         ...

[View in documentation](tokenization_roberta_fast.py_docs.md)

### `create_token_type_ids_from_sequences`

Occurrences: 1

Context: ..._id] + token_ids_1 + [self.eos_token_id]      def create_token_type_ids_from_sequences(         self, token_ids_0: list[int], token_ids_...

[View in documentation](tokenization_roberta_fast.py_docs.md)

### `eos_token`

Occurrences: 4

Context: ... is the `cls_token`.              </Tip>          eos_token (`str`, *optional*, defaults to `"</s>"`):       ...

[View in documentation](tokenization_roberta_fast.py_docs.md)

### `eos_token_id`

Occurrences: 3

Context: ...utput = [self.bos_token_id] + token_ids_0 + [self.eos_token_id]         if token_ids_1 is None:             retu...

[View in documentation](tokenization_roberta_fast.py_docs.md)

### `filename_prefix`

Occurrences: 2

Context: ...   def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> tuple[str]:         fil...

[View in documentation](tokenization_roberta_fast.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ...zerFast      >>> tokenizer = RobertaTokenizerFast.from_pretrained("FacebookAI/roberta-base")     >>> tokenizer("Hel...

[View in documentation](tokenization_roberta_fast.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...oberta import RobertaTokenizer   logger = logging.get_logger(__name__)  VOCAB_FILES_NAMES = {"vocab_file": "vo...

[View in documentation](tokenization_roberta_fast.py_docs.md)

### `input_ids`

Occurrences: 3

Context: .../roberta-base")     >>> tokenizer("Hello world")["input_ids"]     [0, 31414, 232, 2]      >>> tokenizer(" Hel...

[View in documentation](tokenization_roberta_fast.py_docs.md)

### `is_split_into_words`

Occurrences: 7

Context: ...e in performance.      <Tip>      When used with `is_split_into_words=True`, this tokenizer needs to be instantiated wi...

[View in documentation](tokenization_roberta_fast.py_docs.md)

### `json`

Occurrences: 4

Context: ...Fast Tokenization classes for RoBERTa."""  import json from typing import Optional  from tokenizers impo...

[View in documentation](tokenization_roberta_fast.py_docs.md)

### `logging`

Occurrences: 2

Context: ...port PreTrainedTokenizerFast from ...utils import logging from .tokenization_roberta import RobertaTokenize...

[View in documentation](tokenization_roberta_fast.py_docs.md)

### `mask_token`

Occurrences: 12

Context: ... batching sequences of different lengths.         mask_token (`str`, *optional*, defaults to `"<mask>"`):     ...

[View in documentation](tokenization_roberta_fast.py_docs.md)

### `merges_file`

Occurrences: 4

Context: ...VOCAB_FILES_NAMES = {"vocab_file": "vocab.json", "merges_file": "merges.txt", "tokenizer_file": "tokenizer.json...

[View in documentation](tokenization_roberta_fast.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...""      vocab_files_names = VOCAB_FILES_NAMES     model_input_names = ["input_ids", "attention_mask"]     slow_tokeni...

[View in documentation](tokenization_roberta_fast.py_docs.md)

### `multiple`

Occurrences: 1

Context: ...oken, which is used when building a sequence from multiple sequences, e.g. two sequences for             seq...

[View in documentation](tokenization_roberta_fast.py_docs.md)

### `new_value`

Occurrences: 2

Context: ...tr(processors, state.pop("type"))                 new_value = component_class(**state)                 setatt...

[View in documentation](tokenization_roberta_fast.py_docs.md)

### `pad_token`

Occurrences: 4

Context: ...set to be this             token instead.         pad_token (`str`, *optional*, defaults to `"<pad>"`):      ...

[View in documentation](tokenization_roberta_fast.py_docs.md)

### `post_processor`

Occurrences: 1

Context: ...kwargs,         )          tokenizer_component = "post_processor"         tokenizer_component_instance = getattr(s...

[View in documentation](tokenization_roberta_fast.py_docs.md)

### `post_processor_class`

Occurrences: 1

Context: ...and 'cls' must be cased in tuples for the object `post_processor_class`             if "sep" in state:                 s...

[View in documentation](tokenization_roberta_fast.py_docs.md)

### `processors`

Occurrences: 2

Context: ...om typing import Optional  from tokenizers import processors  from ...tokenization_utils_base import AddedToke...

[View in documentation](tokenization_roberta_fast.py_docs.md)

### `save_directory`

Occurrences: 2

Context: ...s(*args, **kwargs)      def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> t...

[View in documentation](tokenization_roberta_fast.py_docs.md)

### `save_vocabulary`

Occurrences: 1

Context: ...rn super()._encode_plus(*args, **kwargs)      def save_vocabulary(self, save_directory: str, filename_prefix: Optio...

[View in documentation](tokenization_roberta_fast.py_docs.md)

### `sep_token`

Occurrences: 5

Context: ...d of sequence.             The token used is the `sep_token`.              </Tip>          sep_token (`str`, ...

[View in documentation](tokenization_roberta_fast.py_docs.md)

### `sep_token_id`

Occurrences: 1

Context: ...`: List of zeros.         """         sep = [self.sep_token_id]         cls = [self.cls_token_id]          if to...

[View in documentation](tokenization_roberta_fast.py_docs.md)

### `slow_tokenizer_class`

Occurrences: 1

Context: ...input_names = ["input_ids", "attention_mask"]     slow_tokenizer_class = RobertaTokenizer      def __init__(         sel...

[View in documentation](tokenization_roberta_fast.py_docs.md)

### `tokenization_roberta`

Occurrences: 1

Context: ...dTokenizerFast from ...utils import logging from .tokenization_roberta import RobertaTokenizer   logger = logging.get_lo...

[View in documentation](tokenization_roberta_fast.py_docs.md)

### `tokenization_utils_base`

Occurrences: 1

Context: ...ional  from tokenizers import processors  from ...tokenization_utils_base import AddedToken, BatchEncoding from ...tokeniza...

[View in documentation](tokenization_roberta_fast.py_docs.md)

### `tokenization_utils_fast`

Occurrences: 1

Context: ...ils_base import AddedToken, BatchEncoding from ...tokenization_utils_fast import PreTrainedTokenizerFast from ...utils impo...

[View in documentation](tokenization_roberta_fast.py_docs.md)

### `tokenizer_component`

Occurrences: 3

Context: ...offsets,             **kwargs,         )          tokenizer_component = "post_processor"         tokenizer_component_in...

[View in documentation](tokenization_roberta_fast.py_docs.md)

### `tokenizer_component_instance`

Occurrences: 3

Context: ...   tokenizer_component = "post_processor"         tokenizer_component_instance = getattr(self.backend_tokenizer, tokenizer_compo...

[View in documentation](tokenization_roberta_fast.py_docs.md)

### `tokenizer_file`

Occurrences: 4

Context: ...ile": "vocab.json", "merges_file": "merges.txt", "tokenizer_file": "tokenizer.json"}   class RobertaTokenizerFast(...

[View in documentation](tokenization_roberta_fast.py_docs.md)

### `tokenizers`

Occurrences: 2

Context: ...""  import json from typing import Optional  from tokenizers import processors  from ...tokenization_utils_bas...

[View in documentation](tokenization_roberta_fast.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...ithout space) or not:      ```python     >>> from transformers import RobertaTokenizerFast      >>> tokenizer = ...

[View in documentation](tokenization_roberta_fast.py_docs.md)

### `trim_offsets`

Occurrences: 9

Context: ...ginning of words by the preceding space).         trim_offsets (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](tokenization_roberta_fast.py_docs.md)

### `typing`

Occurrences: 1

Context: ...ization classes for RoBERTa."""  import json from typing import Optional  from tokenizers import processor...

[View in documentation](tokenization_roberta_fast.py_docs.md)

### `unk_token`

Occurrences: 4

Context: ... sequence when built with special tokens.         unk_token (`str`, *optional*, defaults to `"<unk>"`):      ...

[View in documentation](tokenization_roberta_fast.py_docs.md)

### `vocab_file`

Occurrences: 4

Context: ...gging.get_logger(__name__)  VOCAB_FILES_NAMES = {"vocab_file": "vocab.json", "merges_file": "merges.txt", "tok...

[View in documentation](tokenization_roberta_fast.py_docs.md)

### `vocab_files_names`

Occurrences: 1

Context: ...sets to avoid including whitespaces.     """      vocab_files_names = VOCAB_FILES_NAMES     model_input_names = ["inp...

[View in documentation](tokenization_roberta_fast.py_docs.md)

