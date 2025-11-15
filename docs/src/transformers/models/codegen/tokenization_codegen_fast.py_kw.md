# Keywords: tokenization_codegen_fast.py

**File**: `src/transformers/models/codegen/tokenization_codegen_fast.py`
**Keywords extracted**: 61

---

## Keyword Index

### `AutoTokenizer`

Occurrences: 1

Context: ...etrained('{model_id}')`\nor\n"                 f"`AutoTokenizer.from_pretrained('{model_id}', use_fast=False)`\n"...

[View in documentation](tokenization_codegen_fast.py_docs.md)

### `BatchEncoding`

Occurrences: 3

Context: ...rt torch   from ...tokenization_utils_base import BatchEncoding from ...tokenization_utils_fast import PreTrained...

[View in documentation](tokenization_codegen_fast.py_docs.md)

### `CodeGen`

Occurrences: 2

Context: ...nedTokenizerFast):     """     Construct a "fast" CodeGen tokenizer (backed by HuggingFace's *tokenizers* l...

[View in documentation](tokenization_codegen_fast.py_docs.md)

### `CodeGenTokenizer`

Occurrences: 4

Context: ...edTokenizerFast from .tokenization_codegen import CodeGenTokenizer   logger = logging.get_logger(__name__)  VOCAB_FI...

[View in documentation](tokenization_codegen_fast.py_docs.md)

### `CodeGenTokenizerFast`

Occurrences: 4

Context: ...txt", "tokenizer_file": "tokenizer.json"}   class CodeGenTokenizerFast(PreTrainedTokenizerFast):     """     Construct a...

[View in documentation](tokenization_codegen_fast.py_docs.md)

### `HuggingFace`

Occurrences: 2

Context: ...esforce authors, The Open AI Team Authors and The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](tokenization_codegen_fast.py_docs.md)

### `PreTrainedTokenizerFast`

Occurrences: 3

Context: ...chEncoding from ...tokenization_utils_fast import PreTrainedTokenizerFast from .tokenization_codegen import CodeGenTokenize...

[View in documentation](tokenization_codegen_fast.py_docs.md)

### `TYPE_CHECKING`

Occurrences: 2

Context: ... for OpenAI GPT."""  import re from typing import TYPE_CHECKING, Optional, Union  import numpy as np  from ...uti...

[View in documentation](tokenization_codegen_fast.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ... kwargs.pop("name_or_path", "")             raise ValueError(                 "Currently GPT2's fast tokenizer...

[View in documentation](tokenization_codegen_fast.py_docs.md)

### `__init__`

Occurrences: 2

Context: ... slow_tokenizer_class = CodeGenTokenizer      def __init__(         self,         vocab_file=None,         m...

[View in documentation](tokenization_codegen_fast.py_docs.md)

### `_batch_encode_plus`

Occurrences: 2

Context: ...okenizer works correctly."             )      def _batch_encode_plus(self, *args, **kwargs) -> BatchEncoding:         ...

[View in documentation](tokenization_codegen_fast.py_docs.md)

### `_encode_plus`

Occurrences: 2

Context: ...er()._batch_encode_plus(*args, **kwargs)      def _encode_plus(self, *args, **kwargs) -> BatchEncoding:         ...

[View in documentation](tokenization_codegen_fast.py_docs.md)

### `add_bos_token`

Occurrences: 1

Context: ...      **kwargs,         )          if kwargs.pop("add_bos_token", False):             model_id = kwargs.pop("name...

[View in documentation](tokenization_codegen_fast.py_docs.md)

### `add_prefix_space`

Occurrences: 10

Context: ...     You can get around that behavior by passing `add_prefix_space=True` when instantiating this tokenizer, but sinc...

[View in documentation](tokenization_codegen_fast.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ...ILES_NAMES     model_input_names = ["input_ids", "attention_mask"]     slow_tokenizer_class = CodeGenTokenizer    ...

[View in documentation](tokenization_codegen_fast.py_docs.md)

### `bos_token`

Occurrences: 4

Context: ...set to be this             token instead.         bos_token (`str`, *optional*, defaults to `"<|endoftext|>"`...

[View in documentation](tokenization_codegen_fast.py_docs.md)

### `clean_up_tokenization_spaces`

Occurrences: 5

Context: ...       skip_special_tokens: bool = False,         clean_up_tokenization_spaces: Optional[bool] = None,         truncate_before_p...

[View in documentation](tokenization_codegen_fast.py_docs.md)

### `convert_ids_to_tokens`

Occurrences: 1

Context: ...ilar to doing `self.convert_tokens_to_string(self.convert_ids_to_tokens(token_ids))`.          Args:             token_id...

[View in documentation](tokenization_codegen_fast.py_docs.md)

### `convert_tokens_to_string`

Occurrences: 1

Context: ...enization spaces.          Similar to doing `self.convert_tokens_to_string(self.convert_ids_to_tokens(token_ids))`.         ...

[View in documentation](tokenization_codegen_fast.py_docs.md)

### `decode`

Occurrences: 3

Context: ...name_prefix)         return tuple(files)      def decode(         self,         token_ids: Union[int, list...

[View in documentation](tokenization_codegen_fast.py_docs.md)

### `decoded_text`

Occurrences: 4

Context: ...`str`: The decoded sentence.         """          decoded_text = super().decode(             token_ids=token_ids...

[View in documentation](tokenization_codegen_fast.py_docs.md)

### `eos_token`

Occurrences: 4

Context: ...         The beginning of sequence token.         eos_token (`str`, *optional*, defaults to `"<|endoftext|>"`...

[View in documentation](tokenization_codegen_fast.py_docs.md)

### `filename_prefix`

Occurrences: 2

Context: ...   def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> tuple[str]:         fil...

[View in documentation](tokenization_codegen_fast.py_docs.md)

### `find_re`

Occurrences: 2

Context: ...completion, truncate_before_pattern):         def find_re(string, pattern, start_pos):             m = patt...

[View in documentation](tokenization_codegen_fast.py_docs.md)

### `from_pretrained`

Occurrences: 3

Context: ...zerFast      >>> tokenizer = CodeGenTokenizerFast.from_pretrained("Salesforce/codegen-350M-mono")     >>> tokenizer...

[View in documentation](tokenization_codegen_fast.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...odegen import CodeGenTokenizer   logger = logging.get_logger(__name__)  VOCAB_FILES_NAMES = {"vocab_file": "vo...

[View in documentation](tokenization_codegen_fast.py_docs.md)

### `input_ids`

Occurrences: 3

Context: ...gen-350M-mono")     >>> tokenizer("Hello world")["input_ids"]     [15496, 995]      >>> tokenizer(" Hello wor...

[View in documentation](tokenization_codegen_fast.py_docs.md)

### `is_split_into_words`

Occurrences: 7

Context: ...e in performance.      <Tip>      When used with `is_split_into_words=True`, this tokenizer needs to be instantiated wi...

[View in documentation](tokenization_codegen_fast.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ..., Union  import numpy as np  from ...utils import is_torch_available, logging   if TYPE_CHECKING:     if is_torch_avai...

[View in documentation](tokenization_codegen_fast.py_docs.md)

### `merges_file`

Occurrences: 4

Context: ...VOCAB_FILES_NAMES = {"vocab_file": "vocab.json", "merges_file": "merges.txt", "tokenizer_file": "tokenizer.json...

[View in documentation](tokenization_codegen_fast.py_docs.md)

### `model_id`

Occurrences: 3

Context: ...f kwargs.pop("add_bos_token", False):             model_id = kwargs.pop("name_or_path", "")             rais...

[View in documentation](tokenization_codegen_fast.py_docs.md)

### `model_input_names`

Occurrences: 2

Context: ...""      vocab_files_names = VOCAB_FILES_NAMES     model_input_names = ["input_ids", "attention_mask"]     slow_tokeni...

[View in documentation](tokenization_codegen_fast.py_docs.md)

### `name_or_path`

Occurrences: 1

Context: ...oken", False):             model_id = kwargs.pop("name_or_path", "")             raise ValueError(              ...

[View in documentation](tokenization_codegen_fast.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...ing import TYPE_CHECKING, Optional, Union  import numpy as np  from ...utils import is_torch_available, l...

[View in documentation](tokenization_codegen_fast.py_docs.md)

### `return_token_type_ids`

Occurrences: 7

Context: ...ginning of words by the preceding space).         return_token_type_ids (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](tokenization_codegen_fast.py_docs.md)

### `save_directory`

Occurrences: 2

Context: ...s(*args, **kwargs)      def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> t...

[View in documentation](tokenization_codegen_fast.py_docs.md)

### `save_vocabulary`

Occurrences: 1

Context: ...rn super()._encode_plus(*args, **kwargs)      def save_vocabulary(self, save_directory: str, filename_prefix: Optio...

[View in documentation](tokenization_codegen_fast.py_docs.md)

### `skip_special_tokens`

Occurrences: 4

Context: ..., list[int], np.ndarray, "torch.Tensor"],         skip_special_tokens: bool = False,         clean_up_tokenization_spac...

[View in documentation](tokenization_codegen_fast.py_docs.md)

### `slow_tokenizer_class`

Occurrences: 1

Context: ...input_names = ["input_ids", "attention_mask"]     slow_tokenizer_class = CodeGenTokenizer      def __init__(         sel...

[View in documentation](tokenization_codegen_fast.py_docs.md)

### `start_pos`

Occurrences: 4

Context: ...re_pattern):         def find_re(string, pattern, start_pos):             m = pattern.search(string, start_po...

[View in documentation](tokenization_codegen_fast.py_docs.md)

### `terminals_pos`

Occurrences: 3

Context: ... defs[1].start()]          start_pos = 0          terminals_pos = [             pos for pos in [find_re(completio...

[View in documentation](tokenization_codegen_fast.py_docs.md)

### `token_ids`

Occurrences: 5

Context: ...ple(files)      def decode(         self,         token_ids: Union[int, list[int], np.ndarray, "torch.Tensor"...

[View in documentation](tokenization_codegen_fast.py_docs.md)

### `token_type_ids`

Occurrences: 1

Context: ...e_ids:             self.model_input_names.append("token_type_ids")          super().__init__(             vocab_fi...

[View in documentation](tokenization_codegen_fast.py_docs.md)

### `tokenization_codegen`

Occurrences: 1

Context: ...n_utils_fast import PreTrainedTokenizerFast from .tokenization_codegen import CodeGenTokenizer   logger = logging.get_lo...

[View in documentation](tokenization_codegen_fast.py_docs.md)

### `tokenization_utils_base`

Occurrences: 1

Context: ...torch_available():         import torch   from ...tokenization_utils_base import BatchEncoding from ...tokenization_utils_f...

[View in documentation](tokenization_codegen_fast.py_docs.md)

### `tokenization_utils_fast`

Occurrences: 1

Context: ...enization_utils_base import BatchEncoding from ...tokenization_utils_fast import PreTrainedTokenizerFast from .tokenization...

[View in documentation](tokenization_codegen_fast.py_docs.md)

### `tokenizer_config`

Occurrences: 1

Context: ....clean_up_tokenization_spaces` (available in the `tokenizer_config`).             truncate_before_pattern (`List[str...

[View in documentation](tokenization_codegen_fast.py_docs.md)

### `tokenizer_file`

Occurrences: 5

Context: ...ile": "vocab.json", "merges_file": "merges.txt", "tokenizer_file": "tokenizer.json"}   class CodeGenTokenizerFast(...

[View in documentation](tokenization_codegen_fast.py_docs.md)

### `torch`

Occurrences: 3

Context: ...KING:     if is_torch_available():         import torch   from ...tokenization_utils_base import BatchEnc...

[View in documentation](tokenization_codegen_fast.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...ithout space) or not:      ```python     >>> from transformers import CodeGenTokenizerFast      >>> tokenizer = ...

[View in documentation](tokenization_codegen_fast.py_docs.md)

### `truncate`

Occurrences: 4

Context: ...f regular expression strings that will be used to truncate the returned string. This can be                 ...

[View in documentation](tokenization_codegen_fast.py_docs.md)

### `truncate_before_pattern`

Occurrences: 7

Context: ...kenization_spaces: Optional[bool] = None,         truncate_before_pattern: Optional[list[str]] = None,         **kwargs,   ...

[View in documentation](tokenization_codegen_fast.py_docs.md)

### `typing`

Occurrences: 1

Context: ...zation classes for OpenAI GPT."""  import re from typing import TYPE_CHECKING, Optional, Union  import num...

[View in documentation](tokenization_codegen_fast.py_docs.md)

### `unk_token`

Occurrences: 4

Context: ... everything needed to load the tokenizer.         unk_token (`str`, *optional*, defaults to `"<|endoftext|>"`...

[View in documentation](tokenization_codegen_fast.py_docs.md)

### `use_fast`

Occurrences: 1

Context: ...   f"`AutoTokenizer.from_pretrained('{model_id}', use_fast=False)`\n"                 "This issue will be fi...

[View in documentation](tokenization_codegen_fast.py_docs.md)

### `vocab_file`

Occurrences: 4

Context: ...gging.get_logger(__name__)  VOCAB_FILES_NAMES = {"vocab_file": "vocab.json", "merges_file": "merges.txt", "tok...

[View in documentation](tokenization_codegen_fast.py_docs.md)

### `vocab_files_names`

Occurrences: 1

Context: ...   Whether to return token type IDs.     """      vocab_files_names = VOCAB_FILES_NAMES     model_input_names = ["inp...

[View in documentation](tokenization_codegen_fast.py_docs.md)

