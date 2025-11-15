# Keywords: tokenization_ctrl.py

**File**: `src/transformers/models/ctrl/tokenization_ctrl.py`
**Keywords extracted**: 49

---

## Keyword Index

### `CTRLTokenizer`

Occurrences: 2

Context: ...      pairs = set(pairs)     return pairs   class CTRLTokenizer(PreTrainedTokenizer):     """     Construct a CTR...

[View in documentation](tokenization_ctrl.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ... coding=utf-8 # Copyright 2018 Salesforce and The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](tokenization_ctrl.py_docs.md)

### `Optional`

Occurrences: 2

Context: ...TRL."""  import json import os from typing import Optional  import regex as re  from ...tokenization_utils i...

[View in documentation](tokenization_ctrl.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 3

Context: ...rt regex as re  from ...tokenization_utils import PreTrainedTokenizer from ...utils import logging   logger = logging.g...

[View in documentation](tokenization_ctrl.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...  j = word.index(first, i)                 except ValueError:                     new_word.extend(word[i:])   ...

[View in documentation](tokenization_ctrl.py_docs.md)

### `__init__`

Occurrences: 2

Context: ..._NAMES     control_codes = CONTROL_CODES      def __init__(self, vocab_file, merges_file, unk_token="<unk>",...

[View in documentation](tokenization_ctrl.py_docs.md)

### `_convert_id_to_token`

Occurrences: 1

Context: ...token, self.encoder.get(self.unk_token))      def _convert_id_to_token(self, index):         """Converts an index (integ...

[View in documentation](tokenization_ctrl.py_docs.md)

### `_convert_token_to_id`

Occurrences: 1

Context: ...split(" ")))         return split_tokens      def _convert_token_to_id(self, token):         """Converts a token (str) i...

[View in documentation](tokenization_ctrl.py_docs.md)

### `_tokenize`

Occurrences: 1

Context: ....cache[token] = word         return word      def _tokenize(self, text):         """Tokenize a string."""    ...

[View in documentation](tokenization_ctrl.py_docs.md)

### `added_tokens_encoder`

Occurrences: 1

Context: ...b(self):         return dict(self.encoder, **self.added_tokens_encoder)      def bpe(self, token):         if token in s...

[View in documentation](tokenization_ctrl.py_docs.md)

### `bpe_ranks`

Occurrences: 4

Context: ...(merge.split()) for merge in merges]         self.bpe_ranks = dict(zip(merges, range(len(merges))))         s...

[View in documentation](tokenization_ctrl.py_docs.md)

### `bpe_tokens`

Occurrences: 2

Context: ...  writer.write("#version: 0.2\n")             for bpe_tokens, token_index in sorted(self.bpe_ranks.items(), ke...

[View in documentation](tokenization_ctrl.py_docs.md)

### `clean_up_tokenization_spaces`

Occurrences: 1

Context: ...ecode(self, token_ids, skip_special_tokens=False, clean_up_tokenization_spaces=True):     #     filtered_tokens = ' '.join(self....

[View in documentation](tokenization_ctrl.py_docs.md)

### `control_codes`

Occurrences: 1

Context: ...""      vocab_files_names = VOCAB_FILES_NAMES     control_codes = CONTROL_CODES      def __init__(self, vocab_fil...

[View in documentation](tokenization_ctrl.py_docs.md)

### `convert_ids_to_tokens`

Occurrences: 1

Context: ...=True):     #     filtered_tokens = ' '.join(self.convert_ids_to_tokens(token_ids, skip_special_tokens=skip_special_token...

[View in documentation](tokenization_ctrl.py_docs.md)

### `convert_tokens_to_string`

Occurrences: 1

Context: ... self.decoder.get(index, self.unk_token)      def convert_tokens_to_string(self, tokens):         """Converts a sequence of ...

[View in documentation](tokenization_ctrl.py_docs.md)

### `decode`

Occurrences: 1

Context: ...         return vocab_file, merge_file      # def decode(self, token_ids, skip_special_tokens=False, clean...

[View in documentation](tokenization_ctrl.py_docs.md)

### `ensure_ascii`

Occurrences: 1

Context: ...son.dumps(self.encoder, indent=2, sort_keys=True, ensure_ascii=False) + "\n")          index = 0         with op...

[View in documentation](tokenization_ctrl.py_docs.md)

### `filename_prefix`

Occurrences: 5

Context: ...   def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> tuple[str]:         if ...

[View in documentation](tokenization_ctrl.py_docs.md)

### `filtered_tokens`

Occurrences: 2

Context: ...se, clean_up_tokenization_spaces=True):     #     filtered_tokens = ' '.join(self.convert_ids_to_tokens(token_ids, ...

[View in documentation](tokenization_ctrl.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...r from ...utils import logging   logger = logging.get_logger(__name__)  VOCAB_FILES_NAMES = {     "vocab_file"...

[View in documentation](tokenization_ctrl.py_docs.md)

### `get_pairs`

Occurrences: 3

Context: ...tion": 26820,     "multilingual": 128406, }   def get_pairs(word):     """     Return set of symbol pairs in ...

[View in documentation](tokenization_ctrl.py_docs.md)

### `get_vocab`

Occurrences: 1

Context: ...(self):         return len(self.encoder)      def get_vocab(self):         return dict(self.encoder, **self.a...

[View in documentation](tokenization_ctrl.py_docs.md)

### `json`

Occurrences: 4

Context: ...enization classes for Salesforce CTRL."""  import json import os from typing import Optional  import reg...

[View in documentation](tokenization_ctrl.py_docs.md)

### `logging`

Occurrences: 2

Context: ...s import PreTrainedTokenizer from ...utils import logging   logger = logging.get_logger(__name__)  VOCAB_FI...

[View in documentation](tokenization_ctrl.py_docs.md)

### `merge_file`

Occurrences: 4

Context: ...VOCAB_FILES_NAMES["vocab_file"]         )         merge_file = os.path.join(             save_directory, (file...

[View in documentation](tokenization_ctrl.py_docs.md)

### `merges_file`

Occurrences: 5

Context: ...ES_NAMES = {     "vocab_file": "vocab.json",     "merges_file": "merges.txt", }   CONTROL_CODES = {     "Pregna...

[View in documentation](tokenization_ctrl.py_docs.md)

### `merges_handle`

Occurrences: 2

Context: ...      with open(merges_file, encoding="utf-8") as merges_handle:             merges = merges_handle.read().split(...

[View in documentation](tokenization_ctrl.py_docs.md)

### `new_word`

Occurrences: 8

Context: ...ak             first, second = bigram             new_word = []             i = 0             while i < len(...

[View in documentation](tokenization_ctrl.py_docs.md)

### `out_string`

Occurrences: 2

Context: ...of tokens (string) in a single string."""         out_string = " ".join(tokens).replace("@@ ", "").strip()    ...

[View in documentation](tokenization_ctrl.py_docs.md)

### `prev_char`

Occurrences: 3

Context: ...le-length strings).     """     pairs = set()     prev_char = word[0]     for char in word[1:]:         pairs...

[View in documentation](tokenization_ctrl.py_docs.md)

### `regex`

Occurrences: 1

Context: ...son import os from typing import Optional  import regex as re  from ...tokenization_utils import PreTrain...

[View in documentation](tokenization_ctrl.py_docs.md)

### `save_directory`

Occurrences: 5

Context: ... return out_string      def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> t...

[View in documentation](tokenization_ctrl.py_docs.md)

### `save_vocabulary`

Occurrences: 1

Context: ...", "").strip()         return out_string      def save_vocabulary(self, save_directory: str, filename_prefix: Optio...

[View in documentation](tokenization_ctrl.py_docs.md)

### `skip_special_tokens`

Occurrences: 3

Context: ...le, merge_file      # def decode(self, token_ids, skip_special_tokens=False, clean_up_tokenization_spaces=True):     # ...

[View in documentation](tokenization_ctrl.py_docs.md)

### `sort_keys`

Occurrences: 1

Context: ...       f.write(json.dumps(self.encoder, indent=2, sort_keys=True, ensure_ascii=False) + "\n")          index ...

[View in documentation](tokenization_ctrl.py_docs.md)

### `split_tokens`

Occurrences: 3

Context: ..., text):         """Tokenize a string."""         split_tokens = []          words = re.findall(r"\S+\n?", text)...

[View in documentation](tokenization_ctrl.py_docs.md)

### `token_ids`

Occurrences: 2

Context: ...rn vocab_file, merge_file      # def decode(self, token_ids, skip_special_tokens=False, clean_up_tokenization...

[View in documentation](tokenization_ctrl.py_docs.md)

### `token_index`

Occurrences: 3

Context: ...te("#version: 0.2\n")             for bpe_tokens, token_index in sorted(self.bpe_ranks.items(), key=lambda kv: ...

[View in documentation](tokenization_ctrl.py_docs.md)

### `tokenization_utils`

Occurrences: 1

Context: ...ping import Optional  import regex as re  from ...tokenization_utils import PreTrainedTokenizer from ...utils import l...

[View in documentation](tokenization_ctrl.py_docs.md)

### `tokens_generated_so_far`

Occurrences: 4

Context: ...ip_special_tokens=skip_special_tokens))     #     tokens_generated_so_far = re.sub('(@@ )', '', string=filtered_tokens)    ...

[View in documentation](tokenization_ctrl.py_docs.md)

### `typing`

Occurrences: 1

Context: ...r Salesforce CTRL."""  import json import os from typing import Optional  import regex as re  from ...toke...

[View in documentation](tokenization_ctrl.py_docs.md)

### `unk_token`

Occurrences: 6

Context: ...r`):             Path to the merges file.         unk_token (`str`, *optional*, defaults to `"<unk>"`):      ...

[View in documentation](tokenization_ctrl.py_docs.md)

### `vocab_file`

Occurrences: 8

Context: ....get_logger(__name__)  VOCAB_FILES_NAMES = {     "vocab_file": "vocab.json",     "merges_file": "merges.txt", ...

[View in documentation](tokenization_ctrl.py_docs.md)

### `vocab_files_names`

Occurrences: 1

Context: ...o be this             token instead.     """      vocab_files_names = VOCAB_FILES_NAMES     control_codes = CONTROL_C...

[View in documentation](tokenization_ctrl.py_docs.md)

### `vocab_handle`

Occurrences: 2

Context: ...       with open(vocab_file, encoding="utf-8") as vocab_handle:             self.encoder = json.load(vocab_handl...

[View in documentation](tokenization_ctrl.py_docs.md)

### `vocab_size`

Occurrences: 1

Context: ...token=unk_token, **kwargs)      @property     def vocab_size(self):         return len(self.encoder)      def ...

[View in documentation](tokenization_ctrl.py_docs.md)

