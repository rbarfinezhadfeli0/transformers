# Keywords: tokenization_blenderbot_small.py

**File**: `src/transformers/models/blenderbot_small/tokenization_blenderbot_small.py`
**Keywords extracted**: 50

---

## Keyword Index

### `BlenderbotSmall`

Occurrences: 1

Context: ...ions under the License. """Tokenization class for BlenderbotSmall."""  import json import os from typing import Opt...

[View in documentation](tokenization_blenderbot_small.py_docs.md)

### `BlenderbotSmallTokenizer`

Occurrences: 2

Context: ...      pairs = set(pairs)     return pairs   class BlenderbotSmallTokenizer(PreTrainedTokenizer):     """     Constructs a Bl...

[View in documentation](tokenization_blenderbot_small.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...=utf-8 # Copyright 2021 The Facebook Inc. and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](tokenization_blenderbot_small.py_docs.md)

### `Optional`

Occurrences: 2

Context: ...all."""  import json import os from typing import Optional  import regex as re  from ...tokenization_utils i...

[View in documentation](tokenization_blenderbot_small.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 4

Context: ...rt regex as re  from ...tokenization_utils import PreTrainedTokenizer from ...utils import logging   logger = logging.g...

[View in documentation](tokenization_blenderbot_small.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...                 i = j                     except ValueError:                         new_word.extend(word[i:]...

[View in documentation](tokenization_blenderbot_small.py_docs.md)

### `__init__`

Occurrences: 2

Context: ..._names = ["input_ids", "attention_mask"]      def __init__(         self,         vocab_file,         merges...

[View in documentation](tokenization_blenderbot_small.py_docs.md)

### `_convert_id_to_token`

Occurrences: 1

Context: ...token, self.encoder.get(self.unk_token))      def _convert_id_to_token(self, index: int) -> str:         """Converts an ...

[View in documentation](tokenization_blenderbot_small.py_docs.md)

### `_convert_token_to_id`

Occurrences: 1

Context: ...split(" ")))         return split_tokens      def _convert_token_to_id(self, token: str) -> int:         """Converts a t...

[View in documentation](tokenization_blenderbot_small.py_docs.md)

### `_tokenize`

Occurrences: 1

Context: ...end(word)         return " ".join(words)      def _tokenize(self, text: str) -> list[str]:         """Split a...

[View in documentation](tokenization_blenderbot_small.py_docs.md)

### `added_tokens_encoder`

Occurrences: 1

Context: ...-> dict:         return dict(self.encoder, **self.added_tokens_encoder)      def bpe(self, token: str) -> str:         i...

[View in documentation](tokenization_blenderbot_small.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ...ILES_NAMES     model_input_names = ["input_ids", "attention_mask"]      def __init__(         self,         vocab_...

[View in documentation](tokenization_blenderbot_small.py_docs.md)

### `bos_token`

Occurrences: 4

Context: ...r`):             Path to the merges file.         bos_token (`str`, *optional*, defaults to `"__start__"`):  ...

[View in documentation](tokenization_blenderbot_small.py_docs.md)

### `bpe_ranks`

Occurrences: 4

Context: ...(merge.split()) for merge in merges]         self.bpe_ranks = dict(zip(merges, range(len(merges))))         s...

[View in documentation](tokenization_blenderbot_small.py_docs.md)

### `bpe_tokens`

Occurrences: 2

Context: ...  writer.write("#version: 0.2\n")             for bpe_tokens, token_index in sorted(self.bpe_ranks.items(), ke...

[View in documentation](tokenization_blenderbot_small.py_docs.md)

### `convert_tokens_to_string`

Occurrences: 1

Context: ... self.decoder.get(index, self.unk_token)      def convert_tokens_to_string(self, tokens: list[str]) -> str:         """Conve...

[View in documentation](tokenization_blenderbot_small.py_docs.md)

### `ensure_ascii`

Occurrences: 1

Context: ...son.dumps(self.encoder, indent=2, sort_keys=True, ensure_ascii=False) + "\n")          index = 0         with op...

[View in documentation](tokenization_blenderbot_small.py_docs.md)

### `eos_token`

Occurrences: 4

Context: ...         The beginning of sentence token.         eos_token (`str`, *optional*, defaults to `"__end__"`):    ...

[View in documentation](tokenization_blenderbot_small.py_docs.md)

### `filename_prefix`

Occurrences: 5

Context: ...   def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> tuple[str]:         if ...

[View in documentation](tokenization_blenderbot_small.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...r from ...utils import logging   logger = logging.get_logger(__name__)   VOCAB_FILES_NAMES = {     "vocab_file...

[View in documentation](tokenization_blenderbot_small.py_docs.md)

### `get_pairs`

Occurrences: 3

Context: ...er_config_file": "tokenizer_config.json", }   def get_pairs(word):     """     Return set of symbol pairs in ...

[View in documentation](tokenization_blenderbot_small.py_docs.md)

### `get_vocab`

Occurrences: 1

Context: ...-> int:         return len(self.encoder)      def get_vocab(self) -> dict:         return dict(self.encoder, ...

[View in documentation](tokenization_blenderbot_small.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ...mes = VOCAB_FILES_NAMES     model_input_names = ["input_ids", "attention_mask"]      def __init__(         se...

[View in documentation](tokenization_blenderbot_small.py_docs.md)

### `json`

Occurrences: 5

Context: ...okenization class for BlenderbotSmall."""  import json import os from typing import Optional  import reg...

[View in documentation](tokenization_blenderbot_small.py_docs.md)

### `logging`

Occurrences: 2

Context: ...s import PreTrainedTokenizer from ...utils import logging   logger = logging.get_logger(__name__)   VOCAB_F...

[View in documentation](tokenization_blenderbot_small.py_docs.md)

### `merge_file`

Occurrences: 4

Context: ...VOCAB_FILES_NAMES["vocab_file"]         )         merge_file = os.path.join(             save_directory, (file...

[View in documentation](tokenization_blenderbot_small.py_docs.md)

### `merges_file`

Occurrences: 5

Context: ...ES_NAMES = {     "vocab_file": "vocab.json",     "merges_file": "merges.txt",     "tokenizer_config_file": "tok...

[View in documentation](tokenization_blenderbot_small.py_docs.md)

### `merges_handle`

Occurrences: 2

Context: ...      with open(merges_file, encoding="utf-8") as merges_handle:             merges = merges_handle.read().split(...

[View in documentation](tokenization_blenderbot_small.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...""      vocab_files_names = VOCAB_FILES_NAMES     model_input_names = ["input_ids", "attention_mask"]      def __init...

[View in documentation](tokenization_blenderbot_small.py_docs.md)

### `new_word`

Occurrences: 8

Context: ...           first, second = bigram                 new_word = []                 i = 0                  while...

[View in documentation](tokenization_blenderbot_small.py_docs.md)

### `out_string`

Occurrences: 2

Context: ...sequence of tokens in a single string."""         out_string = " ".join(tokens).replace("@@ ", "").strip()    ...

[View in documentation](tokenization_blenderbot_small.py_docs.md)

### `pad_token`

Occurrences: 4

Context: ...set to be this             token instead.         pad_token (`str`, *optional*, defaults to `"__null__"`):   ...

[View in documentation](tokenization_blenderbot_small.py_docs.md)

### `prev_char`

Occurrences: 3

Context: ...le-length strings).     """     pairs = set()     prev_char = word[0]     for char in word[1:]:         pairs...

[View in documentation](tokenization_blenderbot_small.py_docs.md)

### `regex`

Occurrences: 1

Context: ...son import os from typing import Optional  import regex as re  from ...tokenization_utils import PreTrain...

[View in documentation](tokenization_blenderbot_small.py_docs.md)

### `save_directory`

Occurrences: 5

Context: ... return out_string      def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> t...

[View in documentation](tokenization_blenderbot_small.py_docs.md)

### `save_vocabulary`

Occurrences: 1

Context: ...", "").strip()         return out_string      def save_vocabulary(self, save_directory: str, filename_prefix: Optio...

[View in documentation](tokenization_blenderbot_small.py_docs.md)

### `sort_keys`

Occurrences: 1

Context: ...       f.write(json.dumps(self.encoder, indent=2, sort_keys=True, ensure_ascii=False) + "\n")          index ...

[View in documentation](tokenization_blenderbot_small.py_docs.md)

### `split_tokens`

Occurrences: 3

Context: ..."Split a string into tokens using BPE."""         split_tokens = []          words = re.findall(r"\S+\n?", text)...

[View in documentation](tokenization_blenderbot_small.py_docs.md)

### `token_index`

Occurrences: 3

Context: ...te("#version: 0.2\n")             for bpe_tokens, token_index in sorted(self.bpe_ranks.items(), key=lambda kv: ...

[View in documentation](tokenization_blenderbot_small.py_docs.md)

### `tokenization_utils`

Occurrences: 1

Context: ...ping import Optional  import regex as re  from ...tokenization_utils import PreTrainedTokenizer from ...utils import l...

[View in documentation](tokenization_blenderbot_small.py_docs.md)

### `tokenizer_config`

Occurrences: 1

Context: ...ile": "merges.txt",     "tokenizer_config_file": "tokenizer_config.json", }   def get_pairs(word):     """     Retur...

[View in documentation](tokenization_blenderbot_small.py_docs.md)

### `tokenizer_config_file`

Occurrences: 1

Context: ...ocab.json",     "merges_file": "merges.txt",     "tokenizer_config_file": "tokenizer_config.json", }   def get_pairs(word...

[View in documentation](tokenization_blenderbot_small.py_docs.md)

### `typing`

Occurrences: 1

Context: ...r BlenderbotSmall."""  import json import os from typing import Optional  import regex as re  from ...toke...

[View in documentation](tokenization_blenderbot_small.py_docs.md)

### `unk_token`

Occurrences: 6

Context: ...):             The end of sentence token.         unk_token (`str`, *optional*, defaults to `"__unk__"`):    ...

[View in documentation](tokenization_blenderbot_small.py_docs.md)

### `vocab_file`

Occurrences: 8

Context: ...get_logger(__name__)   VOCAB_FILES_NAMES = {     "vocab_file": "vocab.json",     "merges_file": "merges.txt", ...

[View in documentation](tokenization_blenderbot_small.py_docs.md)

### `vocab_files_names`

Occurrences: 1

Context: ...sed along to [`PreTrainedTokenizer`]     """      vocab_files_names = VOCAB_FILES_NAMES     model_input_names = ["inp...

[View in documentation](tokenization_blenderbot_small.py_docs.md)

### `vocab_handle`

Occurrences: 2

Context: ...       with open(vocab_file, encoding="utf-8") as vocab_handle:             self.encoder = json.load(vocab_handl...

[View in documentation](tokenization_blenderbot_small.py_docs.md)

### `vocab_size`

Occurrences: 1

Context: ...token=pad_token, **kwargs)      @property     def vocab_size(self) -> int:         return len(self.encoder)   ...

[View in documentation](tokenization_blenderbot_small.py_docs.md)

