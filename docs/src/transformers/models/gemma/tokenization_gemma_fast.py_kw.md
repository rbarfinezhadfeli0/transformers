# Keywords: tokenization_gemma_fast.py

**File**: `src/transformers/models/gemma/tokenization_gemma_fast.py`
**Keywords extracted**: 56

---

## Keyword Index

### `AddedToken`

Occurrences: 3

Context: ...a spaces.         unk_token (`str` or `tokenizers.AddedToken`, *optional*, defaults to `"<unk>"`):            ...

[View in documentation](tokenization_gemma_fast.py_docs.md)

### `ByteFallback`

Occurrences: 1

Context: ...-level Byte-Pair-Encoding.      This uses notably ByteFallback and no prefix space. Normalization is applied to ...

[View in documentation](tokenization_gemma_fast.py_docs.md)

### `GemmaTokenizer`

Occurrences: 3

Context: ..._available():     from .tokenization_gemma import GemmaTokenizer else:     GemmaTokenizer = None  logger = logging...

[View in documentation](tokenization_gemma_fast.py_docs.md)

### `GemmaTokenizerFast`

Occurrences: 4

Context: ...del", "tokenizer_file": "tokenizer.json"}   class GemmaTokenizerFast(PreTrainedTokenizerFast):     """     Construct a...

[View in documentation](tokenization_gemma_fast.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2024 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](tokenization_gemma_fast.py_docs.md)

### `LlamaTokenizerFast`

Occurrences: 3

Context: ...transformers.models.llama.tokenization_llama_fast.LlamaTokenizerFast.update_post_processor     def update_post_process...

[View in documentation](tokenization_gemma_fast.py_docs.md)

### `Optional`

Occurrences: 2

Context: ...os from shutil import copyfile from typing import Optional  from tokenizers import processors  from ...token...

[View in documentation](tokenization_gemma_fast.py_docs.md)

### `PreTrainedTokenizerFast`

Occurrences: 3

Context: ...rocessors  from ...tokenization_utils_fast import PreTrainedTokenizerFast from ...utils import is_sentencepiece_available, ...

[View in documentation](tokenization_gemma_fast.py_docs.md)

### `SentencePiece`

Occurrences: 1

Context: ...     vocab_file (`str`, *optional*):             [SentencePiece](https://github.com/google/sentencepiece) file (g...

[View in documentation](tokenization_gemma_fast.py_docs.md)

### `TemplateProcessing`

Occurrences: 1

Context: ...      self._tokenizer.post_processor = processors.TemplateProcessing(             single=single, pair=pair, special_to...

[View in documentation](tokenization_gemma_fast.py_docs.md)

### `ValueError`

Occurrences: 3

Context: ...is None and self.add_bos_token:             raise ValueError("add_bos_token = True but bos_token = None")     ...

[View in documentation](tokenization_gemma_fast.py_docs.md)

### `__init__`

Occurrences: 2

Context: ..._names = ["input_ids", "attention_mask"]      def __init__(         self,         vocab_file=None,         t...

[View in documentation](tokenization_gemma_fast.py_docs.md)

### `add_bos_token`

Occurrences: 14

Context: ...`"<pad>"`):             The padding token         add_bos_token (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](tokenization_gemma_fast.py_docs.md)

### `add_eos_token`

Occurrences: 14

Context: ...an `bos_token` at the start of sequences.         add_eos_token (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](tokenization_gemma_fast.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ...e = "left"     model_input_names = ["input_ids", "attention_mask"]      def __init__(         self,         vocab_...

[View in documentation](tokenization_gemma_fast.py_docs.md)

### `bos_token`

Occurrences: 9

Context: ...76, 2121]     ```      If you want to change the `bos_token` or the `eos_token`, make sure to specify them wh...

[View in documentation](tokenization_gemma_fast.py_docs.md)

### `bos_token_id`

Occurrences: 7

Context: ...         """         bos = self.bos_token         bos_token_id = self.bos_token_id         if bos is None and se...

[View in documentation](tokenization_gemma_fast.py_docs.md)

### `build_inputs_with_special_tokens`

Occurrences: 2

Context: ....llama.tokenization_llama_fast.LlamaTokenizerFast.build_inputs_with_special_tokens     def build_inputs_with_special_tokens(self, to...

[View in documentation](tokenization_gemma_fast.py_docs.md)

### `can_save_slow_tokenizer`

Occurrences: 1

Context: ...l[str] = None) -> tuple[str]:         if not self.can_save_slow_tokenizer:             raise ValueError(                 "Y...

[View in documentation](tokenization_gemma_fast.py_docs.md)

### `clean_up_tokenization_spaces`

Occurrences: 4

Context: ... everything needed to load the tokenizer.         clean_up_tokenization_spaces (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](tokenization_gemma_fast.py_docs.md)

### `copyfile`

Occurrences: 2

Context: ...s under the License. import os from shutil import copyfile from typing import Optional  from tokenizers impo...

[View in documentation](tokenization_gemma_fast.py_docs.md)

### `eos_token`

Occurrences: 9

Context: ...    If you want to change the `bos_token` or the `eos_token`, make sure to specify them when initializing the...

[View in documentation](tokenization_gemma_fast.py_docs.md)

### `eos_token_id`

Occurrences: 7

Context: ...en = None")          eos = self.eos_token         eos_token_id = self.eos_token_id         if eos is None and se...

[View in documentation](tokenization_gemma_fast.py_docs.md)

### `filename_prefix`

Occurrences: 3

Context: ...   def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> tuple[str]:         if ...

[View in documentation](tokenization_gemma_fast.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ...nizerFast      >>> tokenizer = GemmaTokenizerFast.from_pretrained("hf-internal-testing/dummy-gemma")     >>> tokeni...

[View in documentation](tokenization_gemma_fast.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...else:     GemmaTokenizer = None  logger = logging.get_logger(__name__) VOCAB_FILES_NAMES = {"vocab_file": "tok...

[View in documentation](tokenization_gemma_fast.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ...  padding_side = "left"     model_input_names = ["input_ids", "attention_mask"]      def __init__(         se...

[View in documentation](tokenization_gemma_fast.py_docs.md)

### `is_sentencepiece_available`

Occurrences: 2

Context: ...port PreTrainedTokenizerFast from ...utils import is_sentencepiece_available, logging   if is_sentencepiece_available():     f...

[View in documentation](tokenization_gemma_fast.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...ss = GemmaTokenizer     padding_side = "left"     model_input_names = ["input_ids", "attention_mask"]      def __init...

[View in documentation](tokenization_gemma_fast.py_docs.md)

### `out_vocab_file`

Occurrences: 4

Context: ...hould be a directory")             return         out_vocab_file = os.path.join(             save_directory, (file...

[View in documentation](tokenization_gemma_fast.py_docs.md)

### `pad_token`

Occurrences: 4

Context: ...):             The end of sequence token.         pad_token (`str`, *optional*, defaults to `"<pad>"`):      ...

[View in documentation](tokenization_gemma_fast.py_docs.md)

### `padding_side`

Occurrences: 1

Context: ...MES     slow_tokenizer_class = GemmaTokenizer     padding_side = "left"     model_input_names = ["input_ids", "a...

[View in documentation](tokenization_gemma_fast.py_docs.md)

### `post_processor`

Occurrences: 1

Context: ...pend((eos, eos_token_id))         self._tokenizer.post_processor = processors.TemplateProcessing(             sing...

[View in documentation](tokenization_gemma_fast.py_docs.md)

### `processors`

Occurrences: 4

Context: ...om typing import Optional  from tokenizers import processors  from ...tokenization_utils_fast import PreTraine...

[View in documentation](tokenization_gemma_fast.py_docs.md)

### `save_directory`

Occurrences: 4

Context: ...ast.save_vocabulary     def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> t...

[View in documentation](tokenization_gemma_fast.py_docs.md)

### `save_vocabulary`

Occurrences: 2

Context: ....llama.tokenization_llama_fast.LlamaTokenizerFast.save_vocabulary     def save_vocabulary(self, save_directory: str...

[View in documentation](tokenization_gemma_fast.py_docs.md)

### `shutil`

Occurrences: 1

Context: ...d # limitations under the License. import os from shutil import copyfile from typing import Optional  from...

[View in documentation](tokenization_gemma_fast.py_docs.md)

### `slow_tokenizer_class`

Occurrences: 1

Context: ...""      vocab_files_names = VOCAB_FILES_NAMES     slow_tokenizer_class = GemmaTokenizer     padding_side = "left"     mo...

[View in documentation](tokenization_gemma_fast.py_docs.md)

### `special_tokens`

Occurrences: 5

Context: ... + ':1') if self.add_eos_token else ''}"          special_tokens = []         if self.add_bos_token:             s...

[View in documentation](tokenization_gemma_fast.py_docs.md)

### `tokenization_gemma`

Occurrences: 1

Context: ...ging   if is_sentencepiece_available():     from .tokenization_gemma import GemmaTokenizer else:     GemmaTokenizer = ...

[View in documentation](tokenization_gemma_fast.py_docs.md)

### `tokenization_llama_fast`

Occurrences: 3

Context: ...file      # Copied from transformers.models.llama.tokenization_llama_fast.LlamaTokenizerFast.update_post_processor     def ...

[View in documentation](tokenization_gemma_fast.py_docs.md)

### `tokenization_utils_fast`

Occurrences: 1

Context: ...ional  from tokenizers import processors  from ...tokenization_utils_fast import PreTrainedTokenizerFast from ...utils impo...

[View in documentation](tokenization_gemma_fast.py_docs.md)

### `tokenizer_file`

Occurrences: 5

Context: ..._FILES_NAMES = {"vocab_file": "tokenizer.model", "tokenizer_file": "tokenizer.json"}   class GemmaTokenizerFast(Pr...

[View in documentation](tokenization_gemma_fast.py_docs.md)

### `tokenizers`

Occurrences: 7

Context: ...import copyfile from typing import Optional  from tokenizers import processors  from ...tokenization_utils_fas...

[View in documentation](tokenization_gemma_fast.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...ace  `" "` with `"▁"`      ```python     >>> from transformers import GemmaTokenizerFast      >>> tokenizer = Ge...

[View in documentation](tokenization_gemma_fast.py_docs.md)

### `transformers.models.llama.tokenization_llama_fast.LlamaTokenizerFast.build_inputs_with_special_tokens`

Occurrences: 1

Context: ...      return (out_vocab_file,)      # Copied from transformers.models.llama.tokenization_llama_fast.LlamaTokenizerFast.build_inputs_with_special_tokens     def build_inputs_with_special_tokens(self, to...

[View in documentation](tokenization_gemma_fast.py_docs.md)

### `transformers.models.llama.tokenization_llama_fast.LlamaTokenizerFast.save_vocabulary`

Occurrences: 1

Context: ...  self.update_post_processor()      # Copied from transformers.models.llama.tokenization_llama_fast.LlamaTokenizerFast.save_vocabulary     def save_vocabulary(self, save_directory: str...

[View in documentation](tokenization_gemma_fast.py_docs.md)

### `transformers.models.llama.tokenization_llama_fast.LlamaTokenizerFast.update_post_processor`

Occurrences: 1

Context: ...  self.vocab_file = vocab_file      # Copied from transformers.models.llama.tokenization_llama_fast.LlamaTokenizerFast.update_post_processor     def update_post_processor(self):         """ ...

[View in documentation](tokenization_gemma_fast.py_docs.md)

### `typing`

Occurrences: 1

Context: ...cense. import os from shutil import copyfile from typing import Optional  from tokenizers import processor...

[View in documentation](tokenization_gemma_fast.py_docs.md)

### `unk_token`

Occurrences: 4

Context: ... artifacts like             extra spaces.         unk_token (`str` or `tokenizers.AddedToken`, *optional*, de...

[View in documentation](tokenization_gemma_fast.py_docs.md)

### `update_post_processor`

Occurrences: 6

Context: ...en initializing the model, or     call `tokenizer.update_post_processor()` to make sure that the post-processing is corre...

[View in documentation](tokenization_gemma_fast.py_docs.md)

### `vocab_file`

Occurrences: 10

Context: ...ogging.get_logger(__name__) VOCAB_FILES_NAMES = {"vocab_file": "tokenizer.model", "tokenizer_file": "tokenizer...

[View in documentation](tokenization_gemma_fast.py_docs.md)

### `vocab_files_names`

Occurrences: 1

Context: ...`eos_token` at the end of sequences.     """      vocab_files_names = VOCAB_FILES_NAMES     slow_tokenizer_class = Ge...

[View in documentation](tokenization_gemma_fast.py_docs.md)

