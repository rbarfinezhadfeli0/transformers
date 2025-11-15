# Keywords: tokenization_reformer_fast.py

**File**: `src/transformers/models/reformer/tokenization_reformer_fast.py`
**Keywords extracted**: 35

---

## Keyword Index

### `HuggingFace`

Occurrences: 2

Context: ...g=utf-8 # Copyright 2020 The Trax Authors and The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](tokenization_reformer_fast.py_docs.md)

### `Optional`

Occurrences: 2

Context: ...os from shutil import copyfile from typing import Optional  from ...tokenization_utils_fast import PreTraine...

[View in documentation](tokenization_reformer_fast.py_docs.md)

### `PreTrainedTokenizerFast`

Occurrences: 3

Context: ... Optional  from ...tokenization_utils_fast import PreTrainedTokenizerFast from ...utils import is_sentencepiece_available, ...

[View in documentation](tokenization_reformer_fast.py_docs.md)

### `ReformerTokenizer`

Occurrences: 3

Context: ...ailable():     from .tokenization_reformer import ReformerTokenizer else:     ReformerTokenizer = None   logger = log...

[View in documentation](tokenization_reformer_fast.py_docs.md)

### `ReformerTokenizerFast`

Occurrences: 2

Context: ...del", "tokenizer_file": "tokenizer.json"}   class ReformerTokenizerFast(PreTrainedTokenizerFast):     """     Construct a...

[View in documentation](tokenization_reformer_fast.py_docs.md)

### `SentencePiece`

Occurrences: 1

Context: ...   Args:         vocab_file (`str`):             [SentencePiece](https://github.com/google/sentencepiece) file (g...

[View in documentation](tokenization_reformer_fast.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...t self.can_save_slow_tokenizer:             raise ValueError(                 "Your fast tokenizer does not ha...

[View in documentation](tokenization_reformer_fast.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...slow_tokenizer_class = ReformerTokenizer      def __init__(         self,         vocab_file=None,         t...

[View in documentation](tokenization_reformer_fast.py_docs.md)

### `additional_special_tokens`

Occurrences: 4

Context: ... batching sequences of different lengths.         additional_special_tokens (`list[str]`, *optional*):             Additional...

[View in documentation](tokenization_reformer_fast.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ...ILES_NAMES     model_input_names = ["input_ids", "attention_mask"]     slow_tokenizer_class = ReformerTokenizer   ...

[View in documentation](tokenization_reformer_fast.py_docs.md)

### `can_save_slow_tokenizer`

Occurrences: 1

Context: ...l[str] = None) -> tuple[str]:         if not self.can_save_slow_tokenizer:             raise ValueError(                 "Y...

[View in documentation](tokenization_reformer_fast.py_docs.md)

### `copyfile`

Occurrences: 2

Context: ... model Reformer."""  import os from shutil import copyfile from typing import Optional  from ...tokenization...

[View in documentation](tokenization_reformer_fast.py_docs.md)

### `eos_token`

Occurrences: 4

Context: ...ary necessary to instantiate a tokenizer.         eos_token (`str`, *optional*, defaults to `"</s>"`):       ...

[View in documentation](tokenization_reformer_fast.py_docs.md)

### `filename_prefix`

Occurrences: 3

Context: ...   def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> tuple[str]:         if ...

[View in documentation](tokenization_reformer_fast.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...:     ReformerTokenizer = None   logger = logging.get_logger(__name__)   SPIECE_UNDERLINE = "▁"  VOCAB_FILES_N...

[View in documentation](tokenization_reformer_fast.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ...mes = VOCAB_FILES_NAMES     model_input_names = ["input_ids", "attention_mask"]     slow_tokenizer_class = Re...

[View in documentation](tokenization_reformer_fast.py_docs.md)

### `is_sentencepiece_available`

Occurrences: 2

Context: ...port PreTrainedTokenizerFast from ...utils import is_sentencepiece_available, logging   if is_sentencepiece_available():     f...

[View in documentation](tokenization_reformer_fast.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...""      vocab_files_names = VOCAB_FILES_NAMES     model_input_names = ["input_ids", "attention_mask"]     slow_tokeni...

[View in documentation](tokenization_reformer_fast.py_docs.md)

### `out_vocab_file`

Occurrences: 4

Context: ...hould be a directory")             return         out_vocab_file = os.path.join(             save_directory, (file...

[View in documentation](tokenization_reformer_fast.py_docs.md)

### `pad_token`

Occurrences: 1

Context: ...set to be this             token instead.         pad_token (`str`, *optional*, defaults to `"<pad>"`):      ...

[View in documentation](tokenization_reformer_fast.py_docs.md)

### `save_directory`

Occurrences: 4

Context: ..._file = vocab_file      def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> t...

[View in documentation](tokenization_reformer_fast.py_docs.md)

### `save_vocabulary`

Occurrences: 1

Context: ... )          self.vocab_file = vocab_file      def save_vocabulary(self, save_directory: str, filename_prefix: Optio...

[View in documentation](tokenization_reformer_fast.py_docs.md)

### `sep_token`

Occurrences: 1

Context: ...d of sequence.             The token used is the `sep_token`.              </Tip>          unk_token (`str`, ...

[View in documentation](tokenization_reformer_fast.py_docs.md)

### `shutil`

Occurrences: 1

Context: ...tion class for model Reformer."""  import os from shutil import copyfile from typing import Optional  from...

[View in documentation](tokenization_reformer_fast.py_docs.md)

### `slow_tokenizer_class`

Occurrences: 1

Context: ...input_names = ["input_ids", "attention_mask"]     slow_tokenizer_class = ReformerTokenizer      def __init__(         se...

[View in documentation](tokenization_reformer_fast.py_docs.md)

### `tokenization_reformer`

Occurrences: 1

Context: ...ging   if is_sentencepiece_available():     from .tokenization_reformer import ReformerTokenizer else:     ReformerTokeni...

[View in documentation](tokenization_reformer_fast.py_docs.md)

### `tokenization_utils_fast`

Occurrences: 1

Context: ...ort copyfile from typing import Optional  from ...tokenization_utils_fast import PreTrainedTokenizerFast from ...utils impo...

[View in documentation](tokenization_reformer_fast.py_docs.md)

### `tokenizer_file`

Occurrences: 4

Context: ...CAB_FILES_NAMES = {"vocab_file": "spiece.model", "tokenizer_file": "tokenizer.json"}   class ReformerTokenizerFast...

[View in documentation](tokenization_reformer_fast.py_docs.md)

### `typing`

Occurrences: 1

Context: ...r."""  import os from shutil import copyfile from typing import Optional  from ...tokenization_utils_fast ...

[View in documentation](tokenization_reformer_fast.py_docs.md)

### `unk_token`

Occurrences: 4

Context: ... is the `sep_token`.              </Tip>          unk_token (`str`, *optional*, defaults to `"<unk>"`):      ...

[View in documentation](tokenization_reformer_fast.py_docs.md)

### `vocab_file`

Occurrences: 9

Context: ...)   SPIECE_UNDERLINE = "▁"  VOCAB_FILES_NAMES = {"vocab_file": "spiece.model", "tokenizer_file": "tokenizer.js...

[View in documentation](tokenization_reformer_fast.py_docs.md)

### `vocab_files_names`

Occurrences: 1

Context: ...pecial tokens used by the tokenizer.     """      vocab_files_names = VOCAB_FILES_NAMES     model_input_names = ["inp...

[View in documentation](tokenization_reformer_fast.py_docs.md)

