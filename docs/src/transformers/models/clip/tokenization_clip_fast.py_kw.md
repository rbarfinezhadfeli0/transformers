# Keywords: tokenization_clip_fast.py

**File**: `src/transformers/models/clip/tokenization_clip_fast.py`
**Keywords extracted**: 46

---

## Keyword Index

### `CLIPTokenizer`

Occurrences: 2

Context: ...ils import logging from .tokenization_clip import CLIPTokenizer   logger = logging.get_logger(__name__)  VOCAB_FI...

[View in documentation](tokenization_clip_fast.py_docs.md)

### `CLIPTokenizerFast`

Occurrences: 3

Context: ...txt", "tokenizer_file": "tokenizer.json"}   class CLIPTokenizerFast(PreTrainedTokenizerFast):     """     Construct a...

[View in documentation](tokenization_clip_fast.py_docs.md)

### `HuggingFace`

Occurrences: 2

Context: ...# Copyright 2021 The Open AI Team Authors and The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](tokenization_clip_fast.py_docs.md)

### `Optional`

Occurrences: 6

Context: ...on classes for OpenAI GPT."""  from typing import Optional  from tokenizers import pre_tokenizers  from ...t...

[View in documentation](tokenization_clip_fast.py_docs.md)

### `PreTrainedTokenizerFast`

Occurrences: 3

Context: ...okenizers  from ...tokenization_utils_fast import PreTrainedTokenizerFast from ...utils import logging from .tokenization_c...

[View in documentation](tokenization_clip_fast.py_docs.md)

### `TypeError`

Occurrences: 1

Context: ...izer, pre_tokenizers.Sequence):             raise TypeError(                 "The `backend_tokenizer` provide...

[View in documentation](tokenization_clip_fast.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...    slow_tokenizer_class = CLIPTokenizer      def __init__(         self,         vocab_file=None,         m...

[View in documentation](tokenization_clip_fast.py_docs.md)

### `_wrap_decode_method_backend_tokenizer`

Occurrences: 2

Context: ...      " transformers."             )         self._wrap_decode_method_backend_tokenizer()      # Very ugly hack to enable padding to have...

[View in documentation](tokenization_clip_fast.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ...ILES_NAMES     model_input_names = ["input_ids", "attention_mask"]     slow_tokenizer_class = CLIPTokenizer      d...

[View in documentation](tokenization_clip_fast.py_docs.md)

### `backend_tokenizer`

Occurrences: 5

Context: ...kwargs,         )          if not isinstance(self.backend_tokenizer.pre_tokenizer, pre_tokenizers.Sequence):         ...

[View in documentation](tokenization_clip_fast.py_docs.md)

### `bos_token`

Occurrences: 10

Context: ...set to be this             token instead.         bos_token (`str`, *optional*, defaults to `"<|startoftext|>...

[View in documentation](tokenization_clip_fast.py_docs.md)

### `bos_token_id`

Occurrences: 2

Context: ...ial tokens.         """         bos_token = [self.bos_token_id]         eos_token = [self.eos_token_id]         ...

[View in documentation](tokenization_clip_fast.py_docs.md)

### `build_inputs_with_special_tokens`

Occurrences: 1

Context: ...end_tokenizer.decode = new_decode_method      def build_inputs_with_special_tokens(         self, token_ids_0: list[int], token_ids_...

[View in documentation](tokenization_clip_fast.py_docs.md)

### `create_token_type_ids_from_sequences`

Occurrences: 1

Context: ...en + eos_token + token_ids_1 + eos_token      def create_token_type_ids_from_sequences(         self, token_ids_0: list[int], token_ids_...

[View in documentation](tokenization_clip_fast.py_docs.md)

### `end_of_word_suffix`

Occurrences: 3

Context: ...com/huggingface/transformers/issues/30930         end_of_word_suffix = self.backend_tokenizer.model.end_of_word_suffix...

[View in documentation](tokenization_clip_fast.py_docs.md)

### `eos_token`

Occurrences: 14

Context: ...         The beginning of sequence token.         eos_token (`str`, *optional*, defaults to `"<|endoftext|>"`...

[View in documentation](tokenization_clip_fast.py_docs.md)

### `eos_token_id`

Occurrences: 2

Context: ...n = [self.bos_token_id]         eos_token = [self.eos_token_id]          if token_ids_1 is None:             ret...

[View in documentation](tokenization_clip_fast.py_docs.md)

### `filename_prefix`

Occurrences: 2

Context: ...   def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> tuple[str]:         fil...

[View in documentation](tokenization_clip_fast.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ...to do so is"                 ' `CLIPTokenizerFast.from_pretrained("path_to_local_folder_or_hub_repo, from_slow=True...

[View in documentation](tokenization_clip_fast.py_docs.md)

### `from_slow`

Occurrences: 1

Context: ...rom_pretrained("path_to_local_folder_or_hub_repo, from_slow=True)`. If you want'                 " to use you...

[View in documentation](tokenization_clip_fast.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...tion_clip import CLIPTokenizer   logger = logging.get_logger(__name__)  VOCAB_FILES_NAMES = {"vocab_file": "vo...

[View in documentation](tokenization_clip_fast.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ...mes = VOCAB_FILES_NAMES     model_input_names = ["input_ids", "attention_mask"]     slow_tokenizer_class = CL...

[View in documentation](tokenization_clip_fast.py_docs.md)

### `logging`

Occurrences: 2

Context: ...port PreTrainedTokenizerFast from ...utils import logging from .tokenization_clip import CLIPTokenizer   lo...

[View in documentation](tokenization_clip_fast.py_docs.md)

### `merges_file`

Occurrences: 4

Context: ...VOCAB_FILES_NAMES = {"vocab_file": "vocab.json", "merges_file": "merges.txt", "tokenizer_file": "tokenizer.json...

[View in documentation](tokenization_clip_fast.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...""      vocab_files_names = VOCAB_FILES_NAMES     model_input_names = ["input_ids", "attention_mask"]     slow_tokeni...

[View in documentation](tokenization_clip_fast.py_docs.md)

### `new_decode_method`

Occurrences: 2

Context: ...d_tokenizer.model.end_of_word_suffix          def new_decode_method(*args, **kwargs):             text = orig_decode_...

[View in documentation](tokenization_clip_fast.py_docs.md)

### `orig_decode_method`

Occurrences: 2

Context: ...ap_decode_method_backend_tokenizer(self):         orig_decode_method = self.backend_tokenizer.decode          ## defin...

[View in documentation](tokenization_clip_fast.py_docs.md)

### `pad_token`

Occurrences: 4

Context: ...):             The end of sequence token.         pad_token (`str`, *optional*, defaults to `"<|endoftext|>"`...

[View in documentation](tokenization_clip_fast.py_docs.md)

### `path_to_local_folder_or_hub_repo`

Occurrences: 1

Context: ...            ' `CLIPTokenizerFast.from_pretrained("path_to_local_folder_or_hub_repo, from_slow=True)`. If you want'                 "...

[View in documentation](tokenization_clip_fast.py_docs.md)

### `pre_tokenizer`

Occurrences: 1

Context: ...         if not isinstance(self.backend_tokenizer.pre_tokenizer, pre_tokenizers.Sequence):             raise Type...

[View in documentation](tokenization_clip_fast.py_docs.md)

### `pre_tokenizers`

Occurrences: 2

Context: ...om typing import Optional  from tokenizers import pre_tokenizers  from ...tokenization_utils_fast import PreTraine...

[View in documentation](tokenization_clip_fast.py_docs.md)

### `save_directory`

Occurrences: 2

Context: ...+ eos_token) * [0]      def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> t...

[View in documentation](tokenization_clip_fast.py_docs.md)

### `save_vocabulary`

Occurrences: 1

Context: ...s_token + token_ids_1 + eos_token) * [0]      def save_vocabulary(self, save_directory: str, filename_prefix: Optio...

[View in documentation](tokenization_clip_fast.py_docs.md)

### `slow_tokenizer_class`

Occurrences: 1

Context: ...input_names = ["input_ids", "attention_mask"]     slow_tokenizer_class = CLIPTokenizer      def __init__(         self, ...

[View in documentation](tokenization_clip_fast.py_docs.md)

### `tokenization_clip`

Occurrences: 1

Context: ...dTokenizerFast from ...utils import logging from .tokenization_clip import CLIPTokenizer   logger = logging.get_logge...

[View in documentation](tokenization_clip_fast.py_docs.md)

### `tokenization_utils_fast`

Occurrences: 1

Context: ...l  from tokenizers import pre_tokenizers  from ...tokenization_utils_fast import PreTrainedTokenizerFast from ...utils impo...

[View in documentation](tokenization_clip_fast.py_docs.md)

### `tokenizer_file`

Occurrences: 5

Context: ...ile": "vocab.json", "merges_file": "merges.txt", "tokenizer_file": "tokenizer.json"}   class CLIPTokenizerFast(Pre...

[View in documentation](tokenization_clip_fast.py_docs.md)

### `tokenizers`

Occurrences: 3

Context: ...OpenAI GPT."""  from typing import Optional  from tokenizers import pre_tokenizers  from ...tokenization_utils...

[View in documentation](tokenization_clip_fast.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...has been"                 " heavily modified from transformers version 4.17.0. You need to convert the tokenizer...

[View in documentation](tokenization_clip_fast.py_docs.md)

### `typing`

Occurrences: 1

Context: ... """Tokenization classes for OpenAI GPT."""  from typing import Optional  from tokenizers import pre_token...

[View in documentation](tokenization_clip_fast.py_docs.md)

### `unk_token`

Occurrences: 4

Context: ...er file to use instead of the vocab file.         unk_token (`str`, *optional*, defaults to `"<|endoftext|>"`...

[View in documentation](tokenization_clip_fast.py_docs.md)

### `vocab_file`

Occurrences: 4

Context: ...gging.get_logger(__name__)  VOCAB_FILES_NAMES = {"vocab_file": "vocab.json", "merges_file": "merges.txt", "tok...

[View in documentation](tokenization_clip_fast.py_docs.md)

### `vocab_files_names`

Occurrences: 1

Context: ...hing sequences of different lengths.     """      vocab_files_names = VOCAB_FILES_NAMES     model_input_names = ["inp...

[View in documentation](tokenization_clip_fast.py_docs.md)

