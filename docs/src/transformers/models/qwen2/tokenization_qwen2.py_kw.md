# Keywords: tokenization_qwen2.py

**File**: `src/transformers/models/qwen2/tokenization_qwen2.py`
**Keywords extracted**: 74

---

## Keyword Index

### `AddedToken`

Occurrences: 5

Context: ...rt regex as re  from ...tokenization_utils import AddedToken, PreTrainedTokenizer from ...utils import logging...

[View in documentation](tokenization_qwen2.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...pyright 2024 The Qwen team, Alibaba Group and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](tokenization_qwen2.py_docs.md)

### `Optional`

Occurrences: 3

Context: ...rom functools import lru_cache from typing import Optional  import regex as re  from ...tokenization_utils i...

[View in documentation](tokenization_qwen2.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 3

Context: ...re  from ...tokenization_utils import AddedToken, PreTrainedTokenizer from ...utils import logging   logger = logging.g...

[View in documentation](tokenization_qwen2.py_docs.md)

### `Qwen2Tokenizer`

Occurrences: 5

Context: ...        prev_char = char     return pairs   class Qwen2Tokenizer(PreTrainedTokenizer):     """     Construct a Qwe...

[View in documentation](tokenization_qwen2.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...  j = word.index(first, i)                 except ValueError:                     new_word.extend(word[i:])   ...

[View in documentation](tokenization_qwen2.py_docs.md)

### `__init__`

Occurrences: 2

Context: ..._names = ["input_ids", "attention_mask"]      def __init__(         self,         vocab_file,         merges...

[View in documentation](tokenization_qwen2.py_docs.md)

### `_convert_id_to_token`

Occurrences: 2

Context: ...rmers.models.gpt2.tokenization_gpt2.GPT2Tokenizer._convert_id_to_token     def _convert_id_to_token(self, index):       ...

[View in documentation](tokenization_qwen2.py_docs.md)

### `_convert_token_to_id`

Occurrences: 2

Context: ...rmers.models.gpt2.tokenization_gpt2.GPT2Tokenizer._convert_token_to_id     def _convert_token_to_id(self, token):       ...

[View in documentation](tokenization_qwen2.py_docs.md)

### `_tokenize`

Occurrences: 2

Context: ...rmers.models.gpt2.tokenization_gpt2.GPT2Tokenizer._tokenize     def _tokenize(self, text):         """Tokeniz...

[View in documentation](tokenization_qwen2.py_docs.md)

### `add_prefix_space`

Occurrences: 2

Context: ...ompile(PRETOKENIZE_REGEX)          if kwargs.get("add_prefix_space", False):             logger.warning_once(       ...

[View in documentation](tokenization_qwen2.py_docs.md)

### `added_tokens_encoder`

Occurrences: 1

Context: ...b(self):         return dict(self.encoder, **self.added_tokens_encoder)      # Copied from transformers.models.gpt2.toke...

[View in documentation](tokenization_qwen2.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ...ILES_NAMES     model_input_names = ["input_ids", "attention_mask"]      def __init__(         self,         vocab_...

[View in documentation](tokenization_qwen2.py_docs.md)

### `bos_token`

Occurrences: 8

Context: ...set to be this             token instead.         bos_token (`str`, *optional*):             The beginning of...

[View in documentation](tokenization_qwen2.py_docs.md)

### `bpe_merges`

Occurrences: 4

Context: ... k for k, v in self.byte_encoder.items()}         bpe_merges = []         with open(merges_file, encoding="utf...

[View in documentation](tokenization_qwen2.py_docs.md)

### `bpe_ranks`

Occurrences: 4

Context: ...e_merges.append(tuple(line.split()))         self.bpe_ranks = dict(zip(bpe_merges, range(len(bpe_merges))))  ...

[View in documentation](tokenization_qwen2.py_docs.md)

### `bpe_token`

Occurrences: 2

Context: ...spaces in our case)             bpe_tokens.extend(bpe_token for bpe_token in self.bpe(token).split(" "))     ...

[View in documentation](tokenization_qwen2.py_docs.md)

### `bpe_tokens`

Occurrences: 5

Context: ..., text):         """Tokenize a string."""         bpe_tokens = []         for token in re.findall(self.pat, te...

[View in documentation](tokenization_qwen2.py_docs.md)

### `byte_decoder`

Occurrences: 2

Context: ...lf.byte_encoder = bytes_to_unicode()         self.byte_decoder = {v: k for k, v in self.byte_encoder.items()}   ...

[View in documentation](tokenization_qwen2.py_docs.md)

### `byte_encoder`

Occurrences: 3

Context: ...  # how to handle errors in decoding         self.byte_encoder = bytes_to_unicode()         self.byte_decoder = ...

[View in documentation](tokenization_qwen2.py_docs.md)

### `bytes_to_unicode`

Occurrences: 3

Context: ...d from transformers.models.gpt2.tokenization_gpt2.bytes_to_unicode def bytes_to_unicode():     """     Returns list ...

[View in documentation](tokenization_qwen2.py_docs.md)

### `clean_up_tokenization_spaces`

Occurrences: 7

Context: ... batching sequences of different lengths.         clean_up_tokenization_spaces (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](tokenization_qwen2.py_docs.md)

### `convert_tokens_to_string`

Occurrences: 2

Context: ...rmers.models.gpt2.tokenization_gpt2.GPT2Tokenizer.convert_tokens_to_string     def convert_tokens_to_string(self, tokens):  ...

[View in documentation](tokenization_qwen2.py_docs.md)

### `decode`

Occurrences: 5

Context: ...n decoding bytes to UTF-8. See             [bytes.decode](https://docs.python.org/3/library/stdtypes.html#...

[View in documentation](tokenization_qwen2.py_docs.md)

### `ensure_ascii`

Occurrences: 1

Context: ...son.dumps(self.encoder, indent=2, sort_keys=True, ensure_ascii=False) + "\n")          index = 0         with op...

[View in documentation](tokenization_qwen2.py_docs.md)

### `eos_token`

Occurrences: 9

Context: ...token. Not applicable for this tokenizer.         eos_token (`str`, *optional*, defaults to `"<|endoftext|>"`...

[View in documentation](tokenization_qwen2.py_docs.md)

### `filename_prefix`

Occurrences: 5

Context: ...   def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> tuple[str]:         if ...

[View in documentation](tokenization_qwen2.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ...wen2Tokenizer      >>> tokenizer = Qwen2Tokenizer.from_pretrained("Qwen/Qwen-tokenizer")     >>> tokenizer("Hello w...

[View in documentation](tokenization_qwen2.py_docs.md)

### `functools`

Occurrences: 1

Context: ...""  import json import os import unicodedata from functools import lru_cache from typing import Optional  imp...

[View in documentation](tokenization_qwen2.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...r from ...utils import logging   logger = logging.get_logger(__name__)  VOCAB_FILES_NAMES = {     "vocab_file"...

[View in documentation](tokenization_qwen2.py_docs.md)

### `get_pairs`

Occurrences: 4

Context: ...d from transformers.models.gpt2.tokenization_gpt2.get_pairs def get_pairs(word):     """     Return set of sy...

[View in documentation](tokenization_qwen2.py_docs.md)

### `get_vocab`

Occurrences: 2

Context: ...rmers.models.gpt2.tokenization_gpt2.GPT2Tokenizer.get_vocab     def get_vocab(self):         return dict(self...

[View in documentation](tokenization_qwen2.py_docs.md)

### `input_ids`

Occurrences: 3

Context: ...wen-tokenizer")     >>> tokenizer("Hello world")["input_ids"]     [9707, 1879]      >>> tokenizer(" Hello wor...

[View in documentation](tokenization_qwen2.py_docs.md)

### `json`

Occurrences: 4

Context: ...se. """Tokenization classes for Qwen2."""  import json import os import unicodedata from functools impor...

[View in documentation](tokenization_qwen2.py_docs.md)

### `logging`

Occurrences: 2

Context: ...edToken, PreTrainedTokenizer from ...utils import logging   logger = logging.get_logger(__name__)  VOCAB_FI...

[View in documentation](tokenization_qwen2.py_docs.md)

### `lru_cache`

Occurrences: 2

Context: ...mport os import unicodedata from functools import lru_cache from typing import Optional  import regex as re  ...

[View in documentation](tokenization_qwen2.py_docs.md)

### `merge_file`

Occurrences: 4

Context: ...VOCAB_FILES_NAMES["vocab_file"]         )         merge_file = os.path.join(             save_directory, (file...

[View in documentation](tokenization_qwen2.py_docs.md)

### `merges_file`

Occurrences: 5

Context: ...ES_NAMES = {     "vocab_file": "vocab.json",     "merges_file": "merges.txt", }   MAX_MODEL_INPUT_SIZES = {"qwe...

[View in documentation](tokenization_qwen2.py_docs.md)

### `merges_handle`

Occurrences: 2

Context: ...      with open(merges_file, encoding="utf-8") as merges_handle:             for i, line in enumerate(merges_hand...

[View in documentation](tokenization_qwen2.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...""      vocab_files_names = VOCAB_FILES_NAMES     model_input_names = ["input_ids", "attention_mask"]      def __init...

[View in documentation](tokenization_qwen2.py_docs.md)

### `new_word`

Occurrences: 8

Context: ...ak             first, second = bigram             new_word = []             i = 0             while i < len(...

[View in documentation](tokenization_qwen2.py_docs.md)

### `pad_token`

Occurrences: 8

Context: ...):             The end of sequence token.         pad_token (`str`, *optional*, defaults to `"<|endoftext|>"`...

[View in documentation](tokenization_qwen2.py_docs.md)

### `prepare_for_tokenization`

Occurrences: 1

Context: ...1          return vocab_file, merge_file      def prepare_for_tokenization(self, text, **kwargs):         text = unicodedata...

[View in documentation](tokenization_qwen2.py_docs.md)

### `prev_char`

Occurrences: 3

Context: ...le-length strings).     """     pairs = set()     prev_char = word[0]     for char in word[1:]:         pairs...

[View in documentation](tokenization_qwen2.py_docs.md)

### `regex`

Occurrences: 1

Context: ...ort lru_cache from typing import Optional  import regex as re  from ...tokenization_utils import AddedTok...

[View in documentation](tokenization_qwen2.py_docs.md)

### `save_directory`

Occurrences: 5

Context: ...zer.save_vocabulary     def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> t...

[View in documentation](tokenization_qwen2.py_docs.md)

### `save_vocabulary`

Occurrences: 2

Context: ...rmers.models.gpt2.tokenization_gpt2.GPT2Tokenizer.save_vocabulary     def save_vocabulary(self, save_directory: str...

[View in documentation](tokenization_qwen2.py_docs.md)

### `skip_special_tokens`

Occurrences: 3

Context: ... decode(         self,         token_ids,         skip_special_tokens: bool = False,         clean_up_tokenization_spac...

[View in documentation](tokenization_qwen2.py_docs.md)

### `sort_keys`

Occurrences: 1

Context: ...       f.write(json.dumps(self.encoder, indent=2, sort_keys=True, ensure_ascii=False) + "\n")          index ...

[View in documentation](tokenization_qwen2.py_docs.md)

### `spaces_between_special_tokens`

Occurrences: 4

Context: ...enization_spaces: Optional[bool] = False,         spaces_between_special_tokens: bool = False,         **kwargs,     ) -> str:   ...

[View in documentation](tokenization_qwen2.py_docs.md)

### `split_special_tokens`

Occurrences: 5

Context: ..., since tokenization does not add spaces.         split_special_tokens (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](tokenization_qwen2.py_docs.md)

### `token_ids`

Occurrences: 2

Context: ...eturn text      def decode(         self,         token_ids,         skip_special_tokens: bool = False,      ...

[View in documentation](tokenization_qwen2.py_docs.md)

### `token_index`

Occurrences: 3

Context: ...te("#version: 0.2\n")             for bpe_tokens, token_index in sorted(self.bpe_ranks.items(), key=lambda kv: ...

[View in documentation](tokenization_qwen2.py_docs.md)

### `tokenization_utils`

Occurrences: 1

Context: ...ping import Optional  import regex as re  from ...tokenization_utils import AddedToken, PreTrainedTokenizer from ...ut...

[View in documentation](tokenization_qwen2.py_docs.md)

### `transformers`

Occurrences: 10

Context: ...r\n]+|\s+(?!\S)|\s+"""   @lru_cache # Copied from transformers.models.gpt2.tokenization_gpt2.bytes_to_unicode de...

[View in documentation](tokenization_qwen2.py_docs.md)

### `transformers.models.gpt2.tokenization_gpt2.GPT2Tokenizer._convert_id_to_token`

Occurrences: 1

Context: ...f.encoder.get(self.unk_token))      # Copied from transformers.models.gpt2.tokenization_gpt2.GPT2Tokenizer._convert_id_to_token     def _convert_id_to_token(self, index):       ...

[View in documentation](tokenization_qwen2.py_docs.md)

### `transformers.models.gpt2.tokenization_gpt2.GPT2Tokenizer._convert_token_to_id`

Occurrences: 1

Context: ... "))         return bpe_tokens      # Copied from transformers.models.gpt2.tokenization_gpt2.GPT2Tokenizer._convert_token_to_id     def _convert_token_to_id(self, token):       ...

[View in documentation](tokenization_qwen2.py_docs.md)

### `transformers.models.gpt2.tokenization_gpt2.GPT2Tokenizer._tokenize`

Occurrences: 1

Context: ...en] = word         return word      # Copied from transformers.models.gpt2.tokenization_gpt2.GPT2Tokenizer._tokenize     def _tokenize(self, text):         """Tokeniz...

[View in documentation](tokenization_qwen2.py_docs.md)

### `transformers.models.gpt2.tokenization_gpt2.GPT2Tokenizer.bpe`

Occurrences: 1

Context: ..., **self.added_tokens_encoder)      # Copied from transformers.models.gpt2.tokenization_gpt2.GPT2Tokenizer.bpe     def bpe(self, token):         if token in sel...

[View in documentation](tokenization_qwen2.py_docs.md)

### `transformers.models.gpt2.tokenization_gpt2.GPT2Tokenizer.convert_tokens_to_string`

Occurrences: 1

Context: ...return self.decoder.get(index)      # Copied from transformers.models.gpt2.tokenization_gpt2.GPT2Tokenizer.convert_tokens_to_string     def convert_tokens_to_string(self, tokens):  ...

[View in documentation](tokenization_qwen2.py_docs.md)

### `transformers.models.gpt2.tokenization_gpt2.GPT2Tokenizer.get_vocab`

Occurrences: 1

Context: ...      return len(self.encoder)      # Copied from transformers.models.gpt2.tokenization_gpt2.GPT2Tokenizer.get_vocab     def get_vocab(self):         return dict(self...

[View in documentation](tokenization_qwen2.py_docs.md)

### `transformers.models.gpt2.tokenization_gpt2.GPT2Tokenizer.save_vocabulary`

Occurrences: 1

Context: ...           **kwargs,         )      # Copied from transformers.models.gpt2.tokenization_gpt2.GPT2Tokenizer.save_vocabulary     def save_vocabulary(self, save_directory: str...

[View in documentation](tokenization_qwen2.py_docs.md)

### `transformers.models.gpt2.tokenization_gpt2.bytes_to_unicode`

Occurrences: 1

Context: ...r\n]+|\s+(?!\S)|\s+"""   @lru_cache # Copied from transformers.models.gpt2.tokenization_gpt2.bytes_to_unicode def bytes_to_unicode():     """     Returns list ...

[View in documentation](tokenization_qwen2.py_docs.md)

### `transformers.models.gpt2.tokenization_gpt2.get_pairs`

Occurrences: 1

Context: ... cs]     return dict(zip(bs, cs))   # Copied from transformers.models.gpt2.tokenization_gpt2.get_pairs def get_pairs(word):     """     Return set of sy...

[View in documentation](tokenization_qwen2.py_docs.md)

### `typing`

Occurrences: 1

Context: ... unicodedata from functools import lru_cache from typing import Optional  import regex as re  from ...toke...

[View in documentation](tokenization_qwen2.py_docs.md)

### `unicodedata`

Occurrences: 2

Context: ...asses for Qwen2."""  import json import os import unicodedata from functools import lru_cache from typing impor...

[View in documentation](tokenization_qwen2.py_docs.md)

### `unk_token`

Occurrences: 9

Context: ....html#bytes.decode) for more information.         unk_token (`str`, *optional*, defaults to `"<|endoftext|>"`...

[View in documentation](tokenization_qwen2.py_docs.md)

### `vocab_file`

Occurrences: 8

Context: ....get_logger(__name__)  VOCAB_FILES_NAMES = {     "vocab_file": "vocab.json",     "merges_file": "merges.txt", ...

[View in documentation](tokenization_qwen2.py_docs.md)

### `vocab_files_names`

Occurrences: 1

Context: ...or `slow` tokenizers for the moment.     """      vocab_files_names = VOCAB_FILES_NAMES     model_input_names = ["inp...

[View in documentation](tokenization_qwen2.py_docs.md)

### `vocab_handle`

Occurrences: 2

Context: ...       with open(vocab_file, encoding="utf-8") as vocab_handle:             self.encoder = json.load(vocab_handl...

[View in documentation](tokenization_qwen2.py_docs.md)

### `vocab_size`

Occurrences: 1

Context: ...       **kwargs,         )      @property     def vocab_size(self) -> int:         return len(self.encoder)   ...

[View in documentation](tokenization_qwen2.py_docs.md)

### `warning_once`

Occurrences: 1

Context: ...et("add_prefix_space", False):             logger.warning_once(                 f"{self.__class__.__name} does n...

[View in documentation](tokenization_qwen2.py_docs.md)

