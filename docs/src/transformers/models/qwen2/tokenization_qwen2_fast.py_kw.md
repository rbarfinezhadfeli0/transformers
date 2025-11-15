# Keywords: tokenization_qwen2_fast.py

**File**: `src/transformers/models/qwen2/tokenization_qwen2_fast.py`
**Keywords extracted**: 34

---

## Keyword Index

### `AddedToken`

Occurrences: 5

Context: ...mport Optional  from ...tokenization_utils import AddedToken from ...tokenization_utils_fast import PreTrained...

[View in documentation](tokenization_qwen2_fast.py_docs.md)

### `HuggingFace`

Occurrences: 2

Context: ...pyright 2024 The Qwen team, Alibaba Group and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](tokenization_qwen2_fast.py_docs.md)

### `Optional`

Occurrences: 2

Context: ...ization classes for Qwen2."""  from typing import Optional  from ...tokenization_utils import AddedToken fro...

[View in documentation](tokenization_qwen2_fast.py_docs.md)

### `PreTrainedTokenizerFast`

Occurrences: 3

Context: ...AddedToken from ...tokenization_utils_fast import PreTrainedTokenizerFast from ...utils import logging from .tokenization_q...

[View in documentation](tokenization_qwen2_fast.py_docs.md)

### `Qwen2Tokenizer`

Occurrences: 2

Context: ...ls import logging from .tokenization_qwen2 import Qwen2Tokenizer   logger = logging.get_logger(__name__)  VOCAB_FI...

[View in documentation](tokenization_qwen2_fast.py_docs.md)

### `Qwen2TokenizerFast`

Occurrences: 4

Context: ...UT_SIZES = {"qwen/qwen-tokenizer": 32768}   class Qwen2TokenizerFast(PreTrainedTokenizerFast):     """     Construct a...

[View in documentation](tokenization_qwen2_fast.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...   slow_tokenizer_class = Qwen2Tokenizer      def __init__(         self,         vocab_file=None,         m...

[View in documentation](tokenization_qwen2_fast.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ...ILES_NAMES     model_input_names = ["input_ids", "attention_mask"]     slow_tokenizer_class = Qwen2Tokenizer      ...

[View in documentation](tokenization_qwen2_fast.py_docs.md)

### `bos_token`

Occurrences: 9

Context: ...nstead. Not applicable to this tokenizer.         bos_token (`str`, *optional*):             The beginning of...

[View in documentation](tokenization_qwen2_fast.py_docs.md)

### `eos_token`

Occurrences: 9

Context: ...token. Not applicable for this tokenizer.         eos_token (`str`, *optional*, defaults to `"<|endoftext|>"`...

[View in documentation](tokenization_qwen2_fast.py_docs.md)

### `filename_prefix`

Occurrences: 2

Context: ...   def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> tuple[str]:         fil...

[View in documentation](tokenization_qwen2_fast.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ...nizerFast      >>> tokenizer = Qwen2TokenizerFast.from_pretrained("Qwen/Qwen-tokenizer")     >>> tokenizer("Hello w...

[View in documentation](tokenization_qwen2_fast.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...on_qwen2 import Qwen2Tokenizer   logger = logging.get_logger(__name__)  VOCAB_FILES_NAMES = {     "vocab_file"...

[View in documentation](tokenization_qwen2_fast.py_docs.md)

### `input_ids`

Occurrences: 3

Context: ...wen-tokenizer")     >>> tokenizer("Hello world")["input_ids"]     [9707, 1879]      >>> tokenizer(" Hello wor...

[View in documentation](tokenization_qwen2_fast.py_docs.md)

### `logging`

Occurrences: 2

Context: ...port PreTrainedTokenizerFast from ...utils import logging from .tokenization_qwen2 import Qwen2Tokenizer   ...

[View in documentation](tokenization_qwen2_fast.py_docs.md)

### `merges_file`

Occurrences: 6

Context: ...ES_NAMES = {     "vocab_file": "vocab.json",     "merges_file": "merges.txt",     "tokenizer_file": "tokenizer....

[View in documentation](tokenization_qwen2_fast.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...""      vocab_files_names = VOCAB_FILES_NAMES     model_input_names = ["input_ids", "attention_mask"]     slow_tokeni...

[View in documentation](tokenization_qwen2_fast.py_docs.md)

### `pad_token`

Occurrences: 8

Context: ...):             The end of sequence token.         pad_token (`str`, *optional*, defaults to `"<|endoftext|>"`...

[View in documentation](tokenization_qwen2_fast.py_docs.md)

### `save_directory`

Occurrences: 2

Context: ...ast.save_vocabulary     def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> t...

[View in documentation](tokenization_qwen2_fast.py_docs.md)

### `save_vocabulary`

Occurrences: 2

Context: ...els.gpt2.tokenization_gpt2_fast.GPT2TokenizerFast.save_vocabulary     def save_vocabulary(self, save_directory: str...

[View in documentation](tokenization_qwen2_fast.py_docs.md)

### `slow_tokenizer_class`

Occurrences: 1

Context: ...input_names = ["input_ids", "attention_mask"]     slow_tokenizer_class = Qwen2Tokenizer      def __init__(         self,...

[View in documentation](tokenization_qwen2_fast.py_docs.md)

### `tokenization_utils`

Occurrences: 1

Context: ...r Qwen2."""  from typing import Optional  from ...tokenization_utils import AddedToken from ...tokenization_utils_fast...

[View in documentation](tokenization_qwen2_fast.py_docs.md)

### `tokenization_utils_fast`

Occurrences: 1

Context: ...m ...tokenization_utils import AddedToken from ...tokenization_utils_fast import PreTrainedTokenizerFast from ...utils impo...

[View in documentation](tokenization_qwen2_fast.py_docs.md)

### `tokenizer_file`

Occurrences: 5

Context: ...ocab.json",     "merges_file": "merges.txt",     "tokenizer_file": "tokenizer.json", }   MAX_MODEL_INPUT_SIZES = {...

[View in documentation](tokenization_qwen2_fast.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...ithout space) or not:      ```python     >>> from transformers import Qwen2TokenizerFast      >>> tokenizer = Qw...

[View in documentation](tokenization_qwen2_fast.py_docs.md)

### `transformers.models.gpt2.tokenization_gpt2_fast.GPT2TokenizerFast.save_vocabulary`

Occurrences: 1

Context: ...           **kwargs,         )      # Copied from transformers.models.gpt2.tokenization_gpt2_fast.GPT2TokenizerFast.save_vocabulary     def save_vocabulary(self, save_directory: str...

[View in documentation](tokenization_qwen2_fast.py_docs.md)

### `typing`

Occurrences: 1

Context: ...ense. """Tokenization classes for Qwen2."""  from typing import Optional  from ...tokenization_utils impor...

[View in documentation](tokenization_qwen2_fast.py_docs.md)

### `unk_token`

Occurrences: 9

Context: ... everything needed to load the tokenizer.         unk_token (`str`, *optional*, defaults to `"<|endoftext|>"`...

[View in documentation](tokenization_qwen2_fast.py_docs.md)

### `vocab_file`

Occurrences: 6

Context: ....get_logger(__name__)  VOCAB_FILES_NAMES = {     "vocab_file": "vocab.json",     "merges_file": "merges.txt", ...

[View in documentation](tokenization_qwen2_fast.py_docs.md)

### `vocab_files_names`

Occurrences: 1

Context: ...hing sequences of different lengths.     """      vocab_files_names = VOCAB_FILES_NAMES     model_input_names = ["inp...

[View in documentation](tokenization_qwen2_fast.py_docs.md)

