# Keywords: tokenization_gptsan_japanese.py

**File**: `src/transformers/models/deprecated/gptsan_japanese/tokenization_gptsan_japanese.py`
**Keywords extracted**: 88

---

## Keyword Index

### `BatchEncoding`

Occurrences: 2

Context: ...zer from ....tokenization_utils_base import (     BatchEncoding,     PreTokenizedInput,     PreTokenizedInputPair...

[View in documentation](tokenization_gptsan_japanese.py_docs.md)

### `GPTSanJapaneseTokenizer`

Occurrences: 12

Context: ...rn vocab, raw_vocab, ids_to_tokens, emoji   class GPTSanJapaneseTokenizer(PreTrainedTokenizer):     """     This tokenizer ...

[View in documentation](tokenization_gptsan_japanese.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2023 HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](tokenization_gptsan_japanese.py_docs.md)

### `Optional`

Occurrences: 8

Context: ...import os import re import sys from typing import Optional, Union  import numpy as np  from ....tokenization...

[View in documentation](tokenization_gptsan_japanese.py_docs.md)

### `OrderedDict`

Occurrences: 3

Context: ...i = json.loads(f.read())      vocab = collections.OrderedDict()     raw_vocab = collections.OrderedDict()     i...

[View in documentation](tokenization_gptsan_japanese.py_docs.md)

### `PaddingStrategy`

Occurrences: 3

Context: ...,     TruncationStrategy, ) from ....utils import PaddingStrategy, logging   logger = logging.get_logger(__name__) ...

[View in documentation](tokenization_gptsan_japanese.py_docs.md)

### `PreTokenizedInput`

Occurrences: 2

Context: ...zation_utils_base import (     BatchEncoding,     PreTokenizedInput,     PreTokenizedInputPair,     TextInput,     Te...

[View in documentation](tokenization_gptsan_japanese.py_docs.md)

### `PreTokenizedInputPair`

Occurrences: 2

Context: ...t (     BatchEncoding,     PreTokenizedInput,     PreTokenizedInputPair,     TextInput,     TextInputPair,     Truncation...

[View in documentation](tokenization_gptsan_japanese.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 2

Context: ...t numpy as np  from ....tokenization_utils import PreTrainedTokenizer from ....tokenization_utils_base import (     Bat...

[View in documentation](tokenization_gptsan_japanese.py_docs.md)

### `SubWordJapaneseTokenizer`

Occurrences: 2

Context: ...ile, emoji_file)         self.subword_tokenizer = SubWordJapaneseTokenizer(             vocab=self.vocab, ids_to_tokens=self...

[View in documentation](tokenization_gptsan_japanese.py_docs.md)

### `TextInput`

Occurrences: 2

Context: ...PreTokenizedInput,     PreTokenizedInputPair,     TextInput,     TextInputPair,     TruncationStrategy, ) fro...

[View in documentation](tokenization_gptsan_japanese.py_docs.md)

### `TextInputPair`

Occurrences: 2

Context: ...ut,     PreTokenizedInputPair,     TextInput,     TextInputPair,     TruncationStrategy, ) from ....utils import ...

[View in documentation](tokenization_gptsan_japanese.py_docs.md)

### `TruncationStrategy`

Occurrences: 3

Context: ...dInputPair,     TextInput,     TextInputPair,     TruncationStrategy, ) from ....utils import PaddingStrategy, logging...

[View in documentation](tokenization_gptsan_japanese.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...not os.path.isfile(vocab_file):             raise ValueError(                 f"Can't find a vocabulary file a...

[View in documentation](tokenization_gptsan_japanese.py_docs.md)

### `__init__`

Occurrences: 3

Context: ...ds", "attention_mask", "token_type_ids"]      def __init__(         self,         vocab_file,         emoji_...

[View in documentation](tokenization_gptsan_japanese.py_docs.md)

### `__len__`

Occurrences: 1

Context: ...ct.fromkeys(keisen + blocks, "<BLOCK>"))      def __len__(self):         return len(self.ids_to_tokens)    ...

[View in documentation](tokenization_gptsan_japanese.py_docs.md)

### `_batch_encode_plus`

Occurrences: 2

Context: ...= text         return (prepared, kwargs)      def _batch_encode_plus(         self,         batch_text_or_text_pairs: ...

[View in documentation](tokenization_gptsan_japanese.py_docs.md)

### `_convert_id_to_token`

Occurrences: 1

Context: ...t(token, self.vocab.get(self.unk_token))      def _convert_id_to_token(self, index):         """Converts an index (integ...

[View in documentation](tokenization_gptsan_japanese.py_docs.md)

### `_convert_token_to_id`

Occurrences: 1

Context: ...tokenize(text, clean=self.do_clean_text)      def _convert_token_to_id(self, token):         """Converts a token (str) i...

[View in documentation](tokenization_gptsan_japanese.py_docs.md)

### `_tokenize`

Occurrences: 1

Context: ....raw_vocab, **self.added_tokens_encoder)      def _tokenize(self, text):         return self.subword_tokenize...

[View in documentation](tokenization_gptsan_japanese.py_docs.md)

### `add_sep_token`

Occurrences: 4

Context: ...re_for_tokenization(self, text, prefix_text=None, add_sep_token=None, **kwargs):         # GPTSAN inserts extra S...

[View in documentation](tokenization_gptsan_japanese.py_docs.md)

### `add_special_tokens`

Occurrences: 2

Context: ...], list[PreTokenizedInputPair]         ],         add_special_tokens: bool = True,         padding_strategy: PaddingSt...

[View in documentation](tokenization_gptsan_japanese.py_docs.md)

### `added_tokens_encoder`

Occurrences: 1

Context: ...self):         return dict(self.raw_vocab, **self.added_tokens_encoder)      def _tokenize(self, text):         return s...

[View in documentation](tokenization_gptsan_japanese.py_docs.md)

### `attention_mask`

Occurrences: 2

Context: ..."武田信玄", "は、"], ["織田信長", "の配下の、"]], padding=True)["attention_mask"]     [[1, 1, 1, 1, 1, 1, 1, 1, 0, 0], [1, 1, 1, ...

[View in documentation](tokenization_gptsan_japanese.py_docs.md)

### `batch_prefix_texts`

Occurrences: 3

Context: ...t with an explicit un-prefix position             batch_prefix_texts = []             for pref, txt in batch_text_or_t...

[View in documentation](tokenization_gptsan_japanese.py_docs.md)

### `batch_text_or_text_pairs`

Occurrences: 6

Context: ...    def _batch_encode_plus(         self,         batch_text_or_text_pairs: Union[             list[TextInput], list[TextInp...

[View in documentation](tokenization_gptsan_japanese.py_docs.md)

### `bos_token`

Occurrences: 6

Context: ...):             The token used for padding         bos_token (`str`, *optional*, defaults to `"<|startoftext|>...

[View in documentation](tokenization_gptsan_japanese.py_docs.md)

### `byte_tokens`

Occurrences: 7

Context: ...in a single string."""         words = []         byte_tokens = []         for word in tokens:             if w...

[View in documentation](tokenization_gptsan_japanese.py_docs.md)

### `check_simbol`

Occurrences: 2

Context: ...        text = self.clean_text(text)          def check_simbol(x):             e = x.encode()             if len...

[View in documentation](tokenization_gptsan_japanese.py_docs.md)

### `checku2e`

Occurrences: 2

Context: ...return True             return False          def checku2e(x):             e = x.encode()             if len...

[View in documentation](tokenization_gptsan_japanese.py_docs.md)

### `clean_text`

Occurrences: 2

Context: ...:         return len(self.ids_to_tokens)      def clean_text(self, content):         content = self.content_re...

[View in documentation](tokenization_gptsan_japanese.py_docs.md)

### `collections`

Occurrences: 4

Context: ...kenization classes for GPTSANJapanese."""  import collections import json import os import re import sys from t...

[View in documentation](tokenization_gptsan_japanese.py_docs.md)

### `convert_id_to_token`

Occurrences: 2

Context: ...e vocab."""         return self.subword_tokenizer.convert_id_to_token(index)      def convert_tokens_to_string(self, to...

[View in documentation](tokenization_gptsan_japanese.py_docs.md)

### `convert_tokens_to_string`

Occurrences: 1

Context: ...ord_tokenizer.convert_id_to_token(index)      def convert_tokens_to_string(self, tokens):         """Converts a sequence of ...

[View in documentation](tokenization_gptsan_japanese.py_docs.md)

### `create_token_type_ids_from_sequences`

Occurrences: 1

Context: ...r)         return vocab_file, emoji_file      def create_token_type_ids_from_sequences(         self, token_ids_0: list[int], token_ids_...

[View in documentation](tokenization_gptsan_japanese.py_docs.md)

### `do_clean_text`

Occurrences: 7

Context: ...en to prefix part and general input part.         do_clean_text (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](tokenization_gptsan_japanese.py_docs.md)

### `emoji_file`

Occurrences: 14

Context: ... VOCAB_FILES_NAMES = {"vocab_file": "vocab.txt", "emoji_file": "emoji.json"}   def load_vocab_and_emoji(vocab_...

[View in documentation](tokenization_gptsan_japanese.py_docs.md)

### `emoji_inv`

Occurrences: 1

Context: ...|>":                     words.append(self.emoji["emoji_inv"][word])                 elif word == "<SP>":    ...

[View in documentation](tokenization_gptsan_japanese.py_docs.md)

### `eos_token`

Occurrences: 4

Context: ...         The beginning of sequence token.         eos_token (`str`, *optional*, defaults to `"<|endoftext|>"`...

[View in documentation](tokenization_gptsan_japanese.py_docs.md)

### `filename_prefix`

Occurrences: 9

Context: ...   def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> tuple[str]:         ind...

[View in documentation](tokenization_gptsan_japanese.py_docs.md)

### `from_pretrained`

Occurrences: 6

Context: ...izer      >>> tokenizer = GPTSanJapaneseTokenizer.from_pretrained("Tanrei/GPTSAN-japanese")     >>> # You can confi...

[View in documentation](tokenization_gptsan_japanese.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...mport PaddingStrategy, logging   logger = logging.get_logger(__name__)  VOCAB_FILES_NAMES = {"vocab_file": "vo...

[View in documentation](tokenization_gptsan_japanese.py_docs.md)

### `get_vocab`

Occurrences: 1

Context: ...vocab         return len(self.raw_vocab)      def get_vocab(self):         return dict(self.raw_vocab, **self...

[View in documentation](tokenization_gptsan_japanese.py_docs.md)

### `ids_to_tokens`

Occurrences: 12

Context: ...t()     raw_vocab = collections.OrderedDict()     ids_to_tokens = collections.OrderedDict()     with open(vocab_f...

[View in documentation](tokenization_gptsan_japanese.py_docs.md)

### `input_ids`

Occurrences: 8

Context: ...17750     >>> tokenizer("吾輩は猫である🐯。実は慶応(慶應)大学出身")["input_ids"]     [35993, 35998, 34347, 31459, 30647, 31448, ...

[View in documentation](tokenization_gptsan_japanese.py_docs.md)

### `is_split_into_words`

Occurrences: 2

Context: ...nal[int] = None,         stride: int = 0,         is_split_into_words: bool = False,         pad_to_multiple_of: Option...

[View in documentation](tokenization_gptsan_japanese.py_docs.md)

### `json`

Occurrences: 4

Context: ...for GPTSANJapanese."""  import collections import json import os import re import sys from typing import...

[View in documentation](tokenization_gptsan_japanese.py_docs.md)

### `load_vocab_and_emoji`

Occurrences: 2

Context: ...": "vocab.txt", "emoji_file": "emoji.json"}   def load_vocab_and_emoji(vocab_file, emoji_file):     """Loads a vocabular...

[View in documentation](tokenization_gptsan_japanese.py_docs.md)

### `max_length`

Occurrences: 2

Context: ...egy = TruncationStrategy.DO_NOT_TRUNCATE,         max_length: Optional[int] = None,         stride: int = 0,  ...

[View in documentation](tokenization_gptsan_japanese.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...""      vocab_files_names = VOCAB_FILES_NAMES     model_input_names = ["input_ids", "attention_mask", "token_type_ids...

[View in documentation](tokenization_gptsan_japanese.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...rt sys from typing import Optional, Union  import numpy as np  from ....tokenization_utils import PreTrai...

[View in documentation](tokenization_gptsan_japanese.py_docs.md)

### `pad_to_multiple_of`

Occurrences: 2

Context: ...       is_split_into_words: bool = False,         pad_to_multiple_of: Optional[int] = None,         return_tensors: Op...

[View in documentation](tokenization_gptsan_japanese.py_docs.md)

### `pad_token`

Occurrences: 4

Context: ...     The token used for unknown character         pad_token (`str`, *optional*, defaults to `"<|separator|>"`...

[View in documentation](tokenization_gptsan_japanese.py_docs.md)

### `padding_strategy`

Occurrences: 2

Context: ...         add_special_tokens: bool = True,         padding_strategy: PaddingStrategy = PaddingStrategy.DO_NOT_PAD,   ...

[View in documentation](tokenization_gptsan_japanese.py_docs.md)

### `prefix_len`

Occurrences: 4

Context: ...   | 1 | 1 | 0   | 0 | 0 |         ```"""         prefix_len = 0         if self.sep_token in self.vocab:     ...

[View in documentation](tokenization_gptsan_japanese.py_docs.md)

### `prefix_text`

Occurrences: 8

Context: ...ify a prefix position, specify a prefix input for prefix_text, or specify a     sentence of the prefix part and...

[View in documentation](tokenization_gptsan_japanese.py_docs.md)

### `prepare_for_tokenization`

Occurrences: 1

Context: ...n * [1] + (total_len - prefix_len) * [0]      def prepare_for_tokenization(self, text, prefix_text=None, add_sep_token=None,...

[View in documentation](tokenization_gptsan_japanese.py_docs.md)

### `raw_vocab`

Occurrences: 6

Context: ...ead())      vocab = collections.OrderedDict()     raw_vocab = collections.OrderedDict()     ids_to_tokens = c...

[View in documentation](tokenization_gptsan_japanese.py_docs.md)

### `return_attention_mask`

Occurrences: 2

Context: ...rn_token_type_ids: Optional[bool] = None,         return_attention_mask: Optional[bool] = None,         return_overflowin...

[View in documentation](tokenization_gptsan_japanese.py_docs.md)

### `return_length`

Occurrences: 2

Context: ...    return_offsets_mapping: bool = False,         return_length: bool = False,         verbose: bool = True,     ...

[View in documentation](tokenization_gptsan_japanese.py_docs.md)

### `return_offsets_mapping`

Occurrences: 2

Context: ...return_special_tokens_mask: bool = False,         return_offsets_mapping: bool = False,         return_length: bool = Fals...

[View in documentation](tokenization_gptsan_japanese.py_docs.md)

### `return_overflowing_tokens`

Occurrences: 2

Context: ...rn_attention_mask: Optional[bool] = None,         return_overflowing_tokens: bool = False,         return_special_tokens_mask...

[View in documentation](tokenization_gptsan_japanese.py_docs.md)

### `return_special_tokens_mask`

Occurrences: 2

Context: ... return_overflowing_tokens: bool = False,         return_special_tokens_mask: bool = False,         return_offsets_mapping: bo...

[View in documentation](tokenization_gptsan_japanese.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ...pad_to_multiple_of: Optional[int] = None,         return_tensors: Optional[str] = None,         return_token_type_...

[View in documentation](tokenization_gptsan_japanese.py_docs.md)

### `return_token_type_ids`

Occurrences: 2

Context: ...    return_tensors: Optional[str] = None,         return_token_type_ids: Optional[bool] = None,         return_attention_...

[View in documentation](tokenization_gptsan_japanese.py_docs.md)

### `save_directory`

Occurrences: 6

Context: ...       return text      def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> t...

[View in documentation](tokenization_gptsan_japanese.py_docs.md)

### `save_vocabulary`

Occurrences: 1

Context: ...ext = "".join(words)         return text      def save_vocabulary(self, save_directory: str, filename_prefix: Optio...

[View in documentation](tokenization_gptsan_japanese.py_docs.md)

### `sep_token`

Occurrences: 10

Context: ...):             The end of sequence token.         sep_token (`str`, *optional*, defaults to `"<|segmenter|>"`...

[View in documentation](tokenization_gptsan_japanese.py_docs.md)

### `subword_tokenizer`

Occurrences: 3

Context: ...ab_and_emoji(vocab_file, emoji_file)         self.subword_tokenizer = SubWordJapaneseTokenizer(             vocab=sel...

[View in documentation](tokenization_gptsan_japanese.py_docs.md)

### `token_id`

Occurrences: 2

Context: ... "<" else pos + 3             candidates = []  # (token_id, token, pos)             for e in range(end, pos,...

[View in documentation](tokenization_gptsan_japanese.py_docs.md)

### `token_index`

Occurrences: 3

Context: ..."w", encoding="utf-8") as writer:             for token_index, token in self.ids_to_tokens.items():            ...

[View in documentation](tokenization_gptsan_japanese.py_docs.md)

### `token_type_ids`

Occurrences: 10

Context: ...    - Added bagofword token handling     - Return token_type_ids for Prefix-LM model     The bagofword token repre...

[View in documentation](tokenization_gptsan_japanese.py_docs.md)

### `tokenization_utils`

Occurrences: 1

Context: ...ort Optional, Union  import numpy as np  from ....tokenization_utils import PreTrainedTokenizer from ....tokenization_...

[View in documentation](tokenization_gptsan_japanese.py_docs.md)

### `tokenization_utils_base`

Occurrences: 1

Context: ...ization_utils import PreTrainedTokenizer from ....tokenization_utils_base import (     BatchEncoding,     PreTokenizedInput...

[View in documentation](tokenization_gptsan_japanese.py_docs.md)

### `tokenize`

Occurrences: 2

Context: ...elf, text):         return self.subword_tokenizer.tokenize(text, clean=self.do_clean_text)      def _convert...

[View in documentation](tokenization_gptsan_japanese.py_docs.md)

### `total_len`

Occurrences: 3

Context: ...egid)         if token_ids_1 is None:             total_len = len(token_ids_0)         else:             tota...

[View in documentation](tokenization_gptsan_japanese.py_docs.md)

### `transformers`

Occurrences: 4

Context: ... input.      Example:      ```python     >>> from transformers import GPTSanJapaneseTokenizer      >>> tokenizer...

[View in documentation](tokenization_gptsan_japanese.py_docs.md)

### `truncation_strategy`

Occurrences: 2

Context: ...ingStrategy = PaddingStrategy.DO_NOT_PAD,         truncation_strategy: TruncationStrategy = TruncationStrategy.DO_NOT_T...

[View in documentation](tokenization_gptsan_japanese.py_docs.md)

### `typing`

Occurrences: 1

Context: ...s import json import os import re import sys from typing import Optional, Union  import numpy as np  from ...

[View in documentation](tokenization_gptsan_japanese.py_docs.md)

### `unk_token`

Occurrences: 5

Context: ...):             File containing the emoji.         unk_token (`str`, *optional*, defaults to `"<|nottoken|>"`)...

[View in documentation](tokenization_gptsan_japanese.py_docs.md)

### `version_info`

Occurrences: 1

Context: ...ur in most non-pathological cases.         if sys.version_info >= (3, 11):             self.content_repatter6 = ...

[View in documentation](tokenization_gptsan_japanese.py_docs.md)

### `vocab_file`

Occurrences: 15

Context: ...gging.get_logger(__name__)  VOCAB_FILES_NAMES = {"vocab_file": "vocab.txt", "emoji_file": "emoji.json"}   def ...

[View in documentation](tokenization_gptsan_japanese.py_docs.md)

### `vocab_files_names`

Occurrences: 1

Context: ...L, Japanese DATE and Japanese PRICE.     """      vocab_files_names = VOCAB_FILES_NAMES     model_input_names = ["inp...

[View in documentation](tokenization_gptsan_japanese.py_docs.md)

### `vocab_size`

Occurrences: 1

Context: ...       **kwargs,         )      @property     def vocab_size(self):         # self.vocab contains support for ...

[View in documentation](tokenization_gptsan_japanese.py_docs.md)

### `x_token`

Occurrences: 3

Context: ..._pretrained("Tanrei/GPTSAN-japanese")         >>> x_token = tokenizer("ｱｲｳｴ")         >>> # input_ids:     ...

[View in documentation](tokenization_gptsan_japanese.py_docs.md)

