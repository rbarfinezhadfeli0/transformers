# Keywords: tokenization_llama_fast.py

**File**: `src/transformers/models/llama/tokenization_llama_fast.py`
**Keywords extracted**: 55

---

## Keyword Index

### `.tokenization_llama`

Occurrences: 1

Context: ...nizers     # Copied from transformers.models.llama.tokenization_llama.LlamaTokenizer.build_inputs_with_special_tokens  ...

[View in documentation](tokenization_llama_fast.py_docs.md)

### `AddedToken`

Occurrences: 3

Context: ...a spaces.         unk_token (`str` or `tokenizers.AddedToken`, *optional*, defaults to `"<unk>"`):            ...

[View in documentation](tokenization_llama_fast.py_docs.md)

### `ByteFallback`

Occurrences: 1

Context: ...-level Byte-Pair-Encoding.      This uses notably ByteFallback and no normalization.      ```python     >>> from...

[View in documentation](tokenization_llama_fast.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2020 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](tokenization_llama_fast.py_docs.md)

### `LlamaTokenizer`

Occurrences: 4

Context: ..._available():     from .tokenization_llama import LlamaTokenizer else:     LlamaTokenizer = None  logger = logging...

[View in documentation](tokenization_llama_fast.py_docs.md)

### `LlamaTokenizerFast`

Occurrences: 8

Context: ...n't share false information.""" # fmt: on   class LlamaTokenizerFast(PreTrainedTokenizerFast):     """     Construct a...

[View in documentation](tokenization_llama_fast.py_docs.md)

### `Optional`

Occurrences: 2

Context: ...os from shutil import copyfile from typing import Optional  from tokenizers import processors  from ...token...

[View in documentation](tokenization_llama_fast.py_docs.md)

### `PreTrainedTokenizerFast`

Occurrences: 3

Context: ...rocessors  from ...tokenization_utils_fast import PreTrainedTokenizerFast from ...utils import is_sentencepiece_available, ...

[View in documentation](tokenization_llama_fast.py_docs.md)

### `SentencePiece`

Occurrences: 1

Context: ...     vocab_file (`str`, *optional*):             [SentencePiece](https://github.com/google/sentencepiece) file (g...

[View in documentation](tokenization_llama_fast.py_docs.md)

### `TemplateProcessing`

Occurrences: 1

Context: ...      self._tokenizer.post_processor = processors.TemplateProcessing(             single=single, pair=pair, special_to...

[View in documentation](tokenization_llama_fast.py_docs.md)

### `ValueError`

Occurrences: 3

Context: ...is None and self.add_bos_token:             raise ValueError("add_bos_token = True but bos_token = None")     ...

[View in documentation](tokenization_llama_fast.py_docs.md)

### `__init__`

Occurrences: 2

Context: ..._names = ["input_ids", "attention_mask"]      def __init__(         self,         vocab_file=None,         t...

[View in documentation](tokenization_llama_fast.py_docs.md)

### `add_bos_token`

Occurrences: 14

Context: ...):             The end of sequence token.         add_bos_token (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](tokenization_llama_fast.py_docs.md)

### `add_eos_token`

Occurrences: 14

Context: ...an `bos_token` at the start of sequences.         add_eos_token (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](tokenization_llama_fast.py_docs.md)

### `add_prefix_space`

Occurrences: 5

Context: ...ransformers/pull/24565) for more details.         add_prefix_space (`bool`, *optional*):             Whether or not ...

[View in documentation](tokenization_llama_fast.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ...e = "left"     model_input_names = ["input_ids", "attention_mask"]      def __init__(         self,         vocab_...

[View in documentation](tokenization_llama_fast.py_docs.md)

### `bos_token`

Occurrences: 9

Context: ...63, 1243]     ```      If you want to change the `bos_token` or the `eos_token`, make sure to specify them wh...

[View in documentation](tokenization_llama_fast.py_docs.md)

### `bos_token_id`

Occurrences: 7

Context: ...         """         bos = self.bos_token         bos_token_id = self.bos_token_id         if bos is None and se...

[View in documentation](tokenization_llama_fast.py_docs.md)

### `build_inputs_with_special_tokens`

Occurrences: 2

Context: ...rs.models.llama.tokenization_llama.LlamaTokenizer.build_inputs_with_special_tokens     def build_inputs_with_special_tokens(self, to...

[View in documentation](tokenization_llama_fast.py_docs.md)

### `can_save_slow_tokenizer`

Occurrences: 1

Context: ...l[str] = None) -> tuple[str]:         if not self.can_save_slow_tokenizer:             raise ValueError(                 "Y...

[View in documentation](tokenization_llama_fast.py_docs.md)

### `clean_up_tokenization_spaces`

Occurrences: 4

Context: ... everything needed to load the tokenizer.         clean_up_tokenization_spaces (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](tokenization_llama_fast.py_docs.md)

### `copyfile`

Occurrences: 2

Context: ...s under the License. import os from shutil import copyfile from typing import Optional  from tokenizers impo...

[View in documentation](tokenization_llama_fast.py_docs.md)

### `eos_token`

Occurrences: 9

Context: ...    If you want to change the `bos_token` or the `eos_token`, make sure to specify them when initializing the...

[View in documentation](tokenization_llama_fast.py_docs.md)

### `eos_token_id`

Occurrences: 7

Context: ...en = None")          eos = self.eos_token         eos_token_id = self.eos_token_id         if eos is None and se...

[View in documentation](tokenization_llama_fast.py_docs.md)

### `filename_prefix`

Occurrences: 3

Context: ...   def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> tuple[str]:         if ...

[View in documentation](tokenization_llama_fast.py_docs.md)

### `from_pretrained`

Occurrences: 3

Context: ...nizerFast      >>> tokenizer = LlamaTokenizerFast.from_pretrained("hf-internal-testing/llama-tokenizer")     >>> to...

[View in documentation](tokenization_llama_fast.py_docs.md)

### `from_slow`

Occurrences: 4

Context: ...pecial tokens.             Make sure to also set `from_slow` to `True`.             A simple example:        ...

[View in documentation](tokenization_llama_fast.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...else:     LlamaTokenizer = None  logger = logging.get_logger(__name__) VOCAB_FILES_NAMES = {"vocab_file": "tok...

[View in documentation](tokenization_llama_fast.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ...  padding_side = "left"     model_input_names = ["input_ids", "attention_mask"]      def __init__(         se...

[View in documentation](tokenization_llama_fast.py_docs.md)

### `is_sentencepiece_available`

Occurrences: 2

Context: ...port PreTrainedTokenizerFast from ...utils import is_sentencepiece_available, logging   if is_sentencepiece_available():     f...

[View in documentation](tokenization_llama_fast.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...ss = LlamaTokenizer     padding_side = "left"     model_input_names = ["input_ids", "attention_mask"]      def __init...

[View in documentation](tokenization_llama_fast.py_docs.md)

### `out_vocab_file`

Occurrences: 4

Context: ...hould be a directory")             return         out_vocab_file = os.path.join(             save_directory, (file...

[View in documentation](tokenization_llama_fast.py_docs.md)

### `padding_side`

Occurrences: 1

Context: ...MES     slow_tokenizer_class = LlamaTokenizer     padding_side = "left"     model_input_names = ["input_ids", "a...

[View in documentation](tokenization_llama_fast.py_docs.md)

### `post_processor`

Occurrences: 1

Context: ...pend((eos, eos_token_id))         self._tokenizer.post_processor = processors.TemplateProcessing(             sing...

[View in documentation](tokenization_llama_fast.py_docs.md)

### `processors`

Occurrences: 4

Context: ...om typing import Optional  from tokenizers import processors  from ...tokenization_utils_fast import PreTraine...

[View in documentation](tokenization_llama_fast.py_docs.md)

### `save_directory`

Occurrences: 4

Context: ...e_post_processor()      def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> t...

[View in documentation](tokenization_llama_fast.py_docs.md)

### `save_vocabulary`

Occurrences: 1

Context: ...lue         self.update_post_processor()      def save_vocabulary(self, save_directory: str, filename_prefix: Optio...

[View in documentation](tokenization_llama_fast.py_docs.md)

### `shutil`

Occurrences: 1

Context: ...d # limitations under the License. import os from shutil import copyfile from typing import Optional  from...

[View in documentation](tokenization_llama_fast.py_docs.md)

### `slow_tokenizer_class`

Occurrences: 1

Context: ...""      vocab_files_names = VOCAB_FILES_NAMES     slow_tokenizer_class = LlamaTokenizer     padding_side = "left"     mo...

[View in documentation](tokenization_llama_fast.py_docs.md)

### `special_tokens`

Occurrences: 5

Context: ... + ':1') if self.add_eos_token else ''}"          special_tokens = []         if self.add_bos_token:             s...

[View in documentation](tokenization_llama_fast.py_docs.md)

### `tokenization_llama`

Occurrences: 2

Context: ...ging   if is_sentencepiece_available():     from .tokenization_llama import LlamaTokenizer else:     LlamaTokenizer = ...

[View in documentation](tokenization_llama_fast.py_docs.md)

### `tokenization_utils_fast`

Occurrences: 1

Context: ...ional  from tokenizers import processors  from ...tokenization_utils_fast import PreTrainedTokenizerFast from ...utils impo...

[View in documentation](tokenization_llama_fast.py_docs.md)

### `tokenizer_file`

Occurrences: 5

Context: ..._FILES_NAMES = {"vocab_file": "tokenizer.model", "tokenizer_file": "tokenizer.json"}  B_INST, E_INST = "[INST]", "...

[View in documentation](tokenization_llama_fast.py_docs.md)

### `tokenizers`

Occurrences: 8

Context: ...import copyfile from typing import Optional  from tokenizers import processors  from ...tokenization_utils_fas...

[View in documentation](tokenization_llama_fast.py_docs.md)

### `transformers`

Occurrences: 6

Context: ...and no normalization.      ```python     >>> from transformers import LlamaTokenizerFast      >>> tokenizer = Ll...

[View in documentation](tokenization_llama_fast.py_docs.md)

### `transformers.models.llama.tokenization_llama.LlamaTokenizer.build_inputs_with_special_tokens`

Occurrences: 1

Context: ...d, refactor all fast tokenizers     # Copied from transformers.models.llama.tokenization_llama.LlamaTokenizer.build_inputs_with_special_tokens     def build_inputs_with_special_tokens(self, to...

[View in documentation](tokenization_llama_fast.py_docs.md)

### `typing`

Occurrences: 1

Context: ...cense. import os from shutil import copyfile from typing import Optional  from tokenizers import processor...

[View in documentation](tokenization_llama_fast.py_docs.md)

### `unk_token`

Occurrences: 4

Context: ... artifacts like             extra spaces.         unk_token (`str` or `tokenizers.AddedToken`, *optional*, de...

[View in documentation](tokenization_llama_fast.py_docs.md)

### `update_post_processor`

Occurrences: 5

Context: ...en initializing the model, or     call `tokenizer.update_post_processor()` to make sure that the post-processing is corre...

[View in documentation](tokenization_llama_fast.py_docs.md)

### `use_default_system_prompt`

Occurrences: 6

Context: ...d an `eos_token` at the end of sequences.         use_default_system_prompt (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](tokenization_llama_fast.py_docs.md)

### `vocab_file`

Occurrences: 10

Context: ...ogging.get_logger(__name__) VOCAB_FILES_NAMES = {"vocab_file": "tokenizer.model", "tokenizer_file": "tokenizer...

[View in documentation](tokenization_llama_fast.py_docs.md)

### `vocab_files_names`

Occurrences: 1

Context: ...uld automatically add a prefix space     """      vocab_files_names = VOCAB_FILES_NAMES     slow_tokenizer_class = Ll...

[View in documentation](tokenization_llama_fast.py_docs.md)

### `warning_once`

Occurrences: 1

Context: ... ):         if legacy is None:             logger.warning_once(                 f"You are using the default lega...

[View in documentation](tokenization_llama_fast.py_docs.md)

