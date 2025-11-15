# Keywords: tokenization_gpt_neox_fast.py

**File**: `src/transformers/models/gpt_neox/tokenization_gpt_neox_fast.py`
**Keywords extracted**: 52

---

## Keyword Index

### `GPTNeoXTokenizerFast`

Occurrences: 4

Context: ...txt", "tokenizer_file": "tokenizer.json"}   class GPTNeoXTokenizerFast(PreTrainedTokenizerFast):     """     Construct a...

[View in documentation](tokenization_gpt_neox_fast.py_docs.md)

### `HuggingFace`

Occurrences: 2

Context: ... coding=utf-8 # Copyright 2022 EleutherAI and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](tokenization_gpt_neox_fast.py_docs.md)

### `LlamaTokenizer`

Occurrences: 1

Context: ...from transformers.models.llama.tokenization_llama.LlamaTokenizer.get_special_tokens_mask     def get_special_token...

[View in documentation](tokenization_gpt_neox_fast.py_docs.md)

### `LlamaTokenizerFast`

Occurrences: 2

Context: ...transformers.models.llama.tokenization_llama_fast.LlamaTokenizerFast.update_post_processor     def update_post_process...

[View in documentation](tokenization_gpt_neox_fast.py_docs.md)

### `Optional`

Occurrences: 4

Context: ...ation classes for GPTNeoX."""  from typing import Optional  from tokenizers import processors  from ...token...

[View in documentation](tokenization_gpt_neox_fast.py_docs.md)

### `PreTrainedTokenizerFast`

Occurrences: 3

Context: ...rocessors  from ...tokenization_utils_fast import PreTrainedTokenizerFast from ...utils import logging   logger = logging.g...

[View in documentation](tokenization_gpt_neox_fast.py_docs.md)

### `TemplateProcessing`

Occurrences: 1

Context: ...      self._tokenizer.post_processor = processors.TemplateProcessing(             single=single, pair=pair, special_to...

[View in documentation](tokenization_gpt_neox_fast.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...is None and self.add_bos_token:             raise ValueError("add_bos_token = True but bos_token = None")     ...

[View in documentation](tokenization_gpt_neox_fast.py_docs.md)

### `__init__`

Occurrences: 2

Context: ..._names = ["input_ids", "attention_mask"]      def __init__(         self,         vocab_file=None,         m...

[View in documentation](tokenization_gpt_neox_fast.py_docs.md)

### `add_bos_token`

Occurrences: 15

Context: ...ginning of words by the preceding space).         add_bos_token (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](tokenization_gpt_neox_fast.py_docs.md)

### `add_eos_token`

Occurrences: 15

Context: ... a `bos_token` at the start of sequences.         add_eos_token (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](tokenization_gpt_neox_fast.py_docs.md)

### `add_prefix_space`

Occurrences: 6

Context: ...     You can get around that behavior by passing `add_prefix_space=True` when instantiating this tokenizer, but sinc...

[View in documentation](tokenization_gpt_neox_fast.py_docs.md)

### `already_has_special_tokens`

Occurrences: 4

Context: ...st[int], token_ids_1: Optional[list[int]] = None, already_has_special_tokens: bool = False     ) -> list[int]:         """    ...

[View in documentation](tokenization_gpt_neox_fast.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ...ILES_NAMES     model_input_names = ["input_ids", "attention_mask"]      def __init__(         self,         vocab_...

[View in documentation](tokenization_gpt_neox_fast.py_docs.md)

### `bos_token`

Occurrences: 8

Context: ...set to be this             token instead.         bos_token (`str`, *optional*, defaults to `<|endoftext|>`):...

[View in documentation](tokenization_gpt_neox_fast.py_docs.md)

### `bos_token_id`

Occurrences: 11

Context: ...         """         bos = self.bos_token         bos_token_id = self.bos_token_id         if bos is None and se...

[View in documentation](tokenization_gpt_neox_fast.py_docs.md)

### `build_inputs_with_special_tokens`

Occurrences: 2

Context: ....llama.tokenization_llama_fast.LlamaTokenizerFast.build_inputs_with_special_tokens     def build_inputs_with_special_tokens(self, to...

[View in documentation](tokenization_gpt_neox_fast.py_docs.md)

### `eos_token`

Occurrences: 8

Context: ...         The beginning of sequence token.         eos_token (`str`, *optional*, defaults to `<|endoftext|>`):...

[View in documentation](tokenization_gpt_neox_fast.py_docs.md)

### `eos_token_id`

Occurrences: 11

Context: ...en = None")          eos = self.eos_token         eos_token_id = self.eos_token_id         if eos is None and se...

[View in documentation](tokenization_gpt_neox_fast.py_docs.md)

### `filename_prefix`

Occurrences: 2

Context: ...   def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> tuple[str]:         fil...

[View in documentation](tokenization_gpt_neox_fast.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ...zerFast      >>> tokenizer = GPTNeoXTokenizerFast.from_pretrained("openai-community/gpt2")     >>> tokenizer("Hello...

[View in documentation](tokenization_gpt_neox_fast.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...t from ...utils import logging   logger = logging.get_logger(__name__)  VOCAB_FILES_NAMES = {"vocab_file": "vo...

[View in documentation](tokenization_gpt_neox_fast.py_docs.md)

### `get_special_tokens_mask`

Occurrences: 3

Context: ...rs.models.llama.tokenization_llama.LlamaTokenizer.get_special_tokens_mask     def get_special_tokens_mask(         self, to...

[View in documentation](tokenization_gpt_neox_fast.py_docs.md)

### `input_ids`

Occurrences: 3

Context: ...ommunity/gpt2")     >>> tokenizer("Hello world")["input_ids"]     [15496, 995]      >>> tokenizer(" Hello wor...

[View in documentation](tokenization_gpt_neox_fast.py_docs.md)

### `is_split_into_words`

Occurrences: 1

Context: ...e in performance.      <Tip>      When used with `is_split_into_words=True`, this tokenizer needs to be instantiated wi...

[View in documentation](tokenization_gpt_neox_fast.py_docs.md)

### `logging`

Occurrences: 2

Context: ...port PreTrainedTokenizerFast from ...utils import logging   logger = logging.get_logger(__name__)  VOCAB_FI...

[View in documentation](tokenization_gpt_neox_fast.py_docs.md)

### `merges_file`

Occurrences: 5

Context: ...VOCAB_FILES_NAMES = {"vocab_file": "vocab.json", "merges_file": "merges.txt", "tokenizer_file": "tokenizer.json...

[View in documentation](tokenization_gpt_neox_fast.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...""      vocab_files_names = VOCAB_FILES_NAMES     model_input_names = ["input_ids", "attention_mask"]      def __init...

[View in documentation](tokenization_gpt_neox_fast.py_docs.md)

### `pad_token`

Occurrences: 4

Context: ...):             The end of sequence token.         pad_token (`str`, *optional*):             Token for paddin...

[View in documentation](tokenization_gpt_neox_fast.py_docs.md)

### `post_processor`

Occurrences: 1

Context: ...pend((eos, eos_token_id))         self._tokenizer.post_processor = processors.TemplateProcessing(             sing...

[View in documentation](tokenization_gpt_neox_fast.py_docs.md)

### `prepare_for_model`

Occurrences: 1

Context: ...dding         special tokens using the tokenizer `prepare_for_model` method.          Args:             token_ids_0 (...

[View in documentation](tokenization_gpt_neox_fast.py_docs.md)

### `processors`

Occurrences: 2

Context: ...om typing import Optional  from tokenizers import processors  from ...tokenization_utils_fast import PreTraine...

[View in documentation](tokenization_gpt_neox_fast.py_docs.md)

### `save_directory`

Occurrences: 2

Context: ...     return output      def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> t...

[View in documentation](tokenization_gpt_neox_fast.py_docs.md)

### `save_vocabulary`

Occurrences: 1

Context: ..._1 + eos_token_id          return output      def save_vocabulary(self, save_directory: str, filename_prefix: Optio...

[View in documentation](tokenization_gpt_neox_fast.py_docs.md)

### `special_tokens`

Occurrences: 5

Context: ... + ':1') if self.add_eos_token else ''}"          special_tokens = []         if self.add_bos_token:             s...

[View in documentation](tokenization_gpt_neox_fast.py_docs.md)

### `tokenization_llama`

Occurrences: 1

Context: ...   )      # Copied from transformers.models.llama.tokenization_llama.LlamaTokenizer.get_special_tokens_mask     def ge...

[View in documentation](tokenization_gpt_neox_fast.py_docs.md)

### `tokenization_llama_fast`

Occurrences: 2

Context: ...or()      # Copied from transformers.models.llama.tokenization_llama_fast.LlamaTokenizerFast.update_post_processor     def ...

[View in documentation](tokenization_gpt_neox_fast.py_docs.md)

### `tokenization_utils_fast`

Occurrences: 1

Context: ...ional  from tokenizers import processors  from ...tokenization_utils_fast import PreTrainedTokenizerFast from ...utils impo...

[View in documentation](tokenization_gpt_neox_fast.py_docs.md)

### `tokenizer_file`

Occurrences: 4

Context: ...ile": "vocab.json", "merges_file": "merges.txt", "tokenizer_file": "tokenizer.json"}   class GPTNeoXTokenizerFast(...

[View in documentation](tokenization_gpt_neox_fast.py_docs.md)

### `tokenizers`

Occurrences: 2

Context: ...or GPTNeoX."""  from typing import Optional  from tokenizers import processors  from ...tokenization_utils_fas...

[View in documentation](tokenization_gpt_neox_fast.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...ithout space) or not:      ```python     >>> from transformers import GPTNeoXTokenizerFast      >>> tokenizer = ...

[View in documentation](tokenization_gpt_neox_fast.py_docs.md)

### `transformers.models.llama.tokenization_llama.LlamaTokenizer.get_special_tokens_mask`

Occurrences: 1

Context: ...okens=special_tokens         )      # Copied from transformers.models.llama.tokenization_llama.LlamaTokenizer.get_special_tokens_mask     def get_special_tokens_mask(         self, to...

[View in documentation](tokenization_gpt_neox_fast.py_docs.md)

### `transformers.models.llama.tokenization_llama_fast.LlamaTokenizerFast.build_inputs_with_special_tokens`

Occurrences: 1

Context: ...      + eos_token_id         )      # Copied from transformers.models.llama.tokenization_llama_fast.LlamaTokenizerFast.build_inputs_with_special_tokens     def build_inputs_with_special_tokens(self, to...

[View in documentation](tokenization_gpt_neox_fast.py_docs.md)

### `transformers.models.llama.tokenization_llama_fast.LlamaTokenizerFast.update_post_processor`

Occurrences: 1

Context: ...  self.update_post_processor()      # Copied from transformers.models.llama.tokenization_llama_fast.LlamaTokenizerFast.update_post_processor     def update_post_processor(self):         """ ...

[View in documentation](tokenization_gpt_neox_fast.py_docs.md)

### `trim_offsets`

Occurrences: 1

Context: ...d an `eos_token` at the end of sequences.         trim_offsets (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](tokenization_gpt_neox_fast.py_docs.md)

### `typing`

Occurrences: 1

Context: ...se. """Tokenization classes for GPTNeoX."""  from typing import Optional  from tokenizers import processor...

[View in documentation](tokenization_gpt_neox_fast.py_docs.md)

### `unk_token`

Occurrences: 4

Context: ....html#bytes.decode) for more information.         unk_token (`str`, *optional*, defaults to `<|endoftext|>`):...

[View in documentation](tokenization_gpt_neox_fast.py_docs.md)

### `update_post_processor`

Occurrences: 5

Context: ... self._add_eos_token = add_eos_token         self.update_post_processor()      @property     def add_eos_token(self):    ...

[View in documentation](tokenization_gpt_neox_fast.py_docs.md)

### `vocab_file`

Occurrences: 5

Context: ...gging.get_logger(__name__)  VOCAB_FILES_NAMES = {"vocab_file": "vocab.json", "merges_file": "merges.txt", "tok...

[View in documentation](tokenization_gpt_neox_fast.py_docs.md)

### `vocab_files_names`

Occurrences: 1

Context: ...sets to avoid including whitespaces.     """      vocab_files_names = VOCAB_FILES_NAMES     model_input_names = ["inp...

[View in documentation](tokenization_gpt_neox_fast.py_docs.md)

