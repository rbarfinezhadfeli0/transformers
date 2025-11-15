# Keywords: tokenization_mgp_str.py

**File**: `src/transformers/models/mgp_str/tokenization_mgp_str.py`
**Keywords extracted**: 32

---

## Keyword Index

### `AddedToken`

Occurrences: 1

Context: ...ce token.         pad_token (`str` or `tokenizers.AddedToken`, *optional*, defaults to `"[GO]"`):             ...

[View in documentation](tokenization_mgp_str.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2023 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](tokenization_mgp_str.py_docs.md)

### `MgpstrTokenizer`

Occurrences: 2

Context: ...ILES_NAMES = {"vocab_file": "vocab.json"}   class MgpstrTokenizer(PreTrainedTokenizer):     """     Construct a MGP...

[View in documentation](tokenization_mgp_str.py_docs.md)

### `Optional`

Occurrences: 2

Context: ...HAR."""  import json import os from typing import Optional  from ...tokenization_utils import PreTrainedToke...

[View in documentation](tokenization_mgp_str.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 3

Context: ...mport Optional  from ...tokenization_utils import PreTrainedTokenizer from ...utils import logging   logger = logging.g...

[View in documentation](tokenization_mgp_str.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...   vocab_files_names = VOCAB_FILES_NAMES      def __init__(self, vocab_file, unk_token="[GO]", bos_token="[G...

[View in documentation](tokenization_mgp_str.py_docs.md)

### `_convert_id_to_token`

Occurrences: 1

Context: ...t(token, self.vocab.get(self.unk_token))      def _convert_id_to_token(self, index):         """Converts an index (integ...

[View in documentation](tokenization_mgp_str.py_docs.md)

### `_convert_token_to_id`

Occurrences: 1

Context: ...ens.extend(s)         return char_tokens      def _convert_token_to_id(self, token):         """Converts a token (str) i...

[View in documentation](tokenization_mgp_str.py_docs.md)

### `_tokenize`

Occurrences: 1

Context: ...ded_tokens_encoder)         return vocab      def _tokenize(self, text):         """Tokenize a string."""    ...

[View in documentation](tokenization_mgp_str.py_docs.md)

### `added_tokens_encoder`

Occurrences: 1

Context: ...dict(self.vocab).copy()         vocab.update(self.added_tokens_encoder)         return vocab      def _tokenize(self, te...

[View in documentation](tokenization_mgp_str.py_docs.md)

### `bos_token`

Occurrences: 4

Context: ...set to be this             token instead.         bos_token (`str`, *optional*, defaults to `"[GO]"`):       ...

[View in documentation](tokenization_mgp_str.py_docs.md)

### `char_tokens`

Occurrences: 3

Context: ..., text):         """Tokenize a string."""         char_tokens = []         for s in text:             char_toke...

[View in documentation](tokenization_mgp_str.py_docs.md)

### `ensure_ascii`

Occurrences: 1

Context: ...(json.dumps(self.vocab, indent=2, sort_keys=True, ensure_ascii=False) + "\n")          return (vocab_file,)   __...

[View in documentation](tokenization_mgp_str.py_docs.md)

### `eos_token`

Occurrences: 4

Context: ...         The beginning of sequence token.         eos_token (`str`, *optional*, defaults to `"[s]"`):        ...

[View in documentation](tokenization_mgp_str.py_docs.md)

### `filename_prefix`

Occurrences: 3

Context: ...   def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> tuple[str]:         if ...

[View in documentation](tokenization_mgp_str.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...r from ...utils import logging   logger = logging.get_logger(__name__)  VOCAB_FILES_NAMES = {"vocab_file": "vo...

[View in documentation](tokenization_mgp_str.py_docs.md)

### `get_vocab`

Occurrences: 1

Context: ...ze(self):         return len(self.vocab)      def get_vocab(self):         vocab = dict(self.vocab).copy()   ...

[View in documentation](tokenization_mgp_str.py_docs.md)

### `json`

Occurrences: 4

Context: ...Tokenization classes for MGT-STR CHAR."""  import json import os from typing import Optional  from ...to...

[View in documentation](tokenization_mgp_str.py_docs.md)

### `logging`

Occurrences: 2

Context: ...s import PreTrainedTokenizer from ...utils import logging   logger = logging.get_logger(__name__)  VOCAB_FI...

[View in documentation](tokenization_mgp_str.py_docs.md)

### `pad_token`

Occurrences: 4

Context: ...):             The end of sequence token.         pad_token (`str` or `tokenizers.AddedToken`, *optional*, de...

[View in documentation](tokenization_mgp_str.py_docs.md)

### `save_directory`

Occurrences: 4

Context: ...decoder.get(index)      def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> t...

[View in documentation](tokenization_mgp_str.py_docs.md)

### `save_vocabulary`

Occurrences: 1

Context: ..."         return self.decoder.get(index)      def save_vocabulary(self, save_directory: str, filename_prefix: Optio...

[View in documentation](tokenization_mgp_str.py_docs.md)

### `sort_keys`

Occurrences: 1

Context: ...         f.write(json.dumps(self.vocab, indent=2, sort_keys=True, ensure_ascii=False) + "\n")          return...

[View in documentation](tokenization_mgp_str.py_docs.md)

### `tokenization_utils`

Occurrences: 1

Context: ...on import os from typing import Optional  from ...tokenization_utils import PreTrainedTokenizer from ...utils import l...

[View in documentation](tokenization_mgp_str.py_docs.md)

### `typing`

Occurrences: 1

Context: ... for MGT-STR CHAR."""  import json import os from typing import Optional  from ...tokenization_utils impor...

[View in documentation](tokenization_mgp_str.py_docs.md)

### `unk_token`

Occurrences: 5

Context: ...             Path to the vocabulary file.         unk_token (`str`, *optional*, defaults to `"[GO]"`):       ...

[View in documentation](tokenization_mgp_str.py_docs.md)

### `vocab_file`

Occurrences: 8

Context: ...gging.get_logger(__name__)  VOCAB_FILES_NAMES = {"vocab_file": "vocab.json"}   class MgpstrTokenizer(PreTraine...

[View in documentation](tokenization_mgp_str.py_docs.md)

### `vocab_files_names`

Occurrences: 1

Context: ...tion mechanisms or loss computation.     """      vocab_files_names = VOCAB_FILES_NAMES      def __init__(self, vocab...

[View in documentation](tokenization_mgp_str.py_docs.md)

### `vocab_handle`

Occurrences: 2

Context: ...       with open(vocab_file, encoding="utf-8") as vocab_handle:             self.vocab = json.load(vocab_handle)...

[View in documentation](tokenization_mgp_str.py_docs.md)

### `vocab_size`

Occurrences: 1

Context: ...       **kwargs,         )      @property     def vocab_size(self):         return len(self.vocab)      def ge...

[View in documentation](tokenization_mgp_str.py_docs.md)

