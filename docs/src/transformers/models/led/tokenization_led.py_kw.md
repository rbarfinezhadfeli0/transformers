# Keywords: tokenization_led.py

**File**: `src/transformers/models/led/tokenization_led.py`
**Keywords extracted**: 101

---

## Keyword Index

### `AddedToken`

Occurrences: 8

Context: ...rt regex as re  from ...tokenization_utils import AddedToken, PreTrainedTokenizer from ...tokenization_utils_b...

[View in documentation](tokenization_led.py_docs.md)

### `BartTokenizer`

Occurrences: 13

Context: ...d from transformers.models.bart.tokenization_bart.BartTokenizer.__init__     def __init__(         self,         ...

[View in documentation](tokenization_led.py_docs.md)

### `BatchEncoding`

Occurrences: 2

Context: ...dTokenizer from ...tokenization_utils_base import BatchEncoding, EncodedInput from ...utils import PaddingStrateg...

[View in documentation](tokenization_led.py_docs.md)

### `EncodedInput`

Occurrences: 2

Context: ... ...tokenization_utils_base import BatchEncoding, EncodedInput from ...utils import PaddingStrategy, logging   l...

[View in documentation](tokenization_led.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...z Beltagy, Matthew E. Peters, Arman Cohan and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](tokenization_led.py_docs.md)

### `LEDTokenizer`

Occurrences: 4

Context: ...        prev_char = char     return pairs   class LEDTokenizer(PreTrainedTokenizer):     """     Constructs a LE...

[View in documentation](tokenization_led.py_docs.md)

### `Optional`

Occurrences: 12

Context: ...rom functools import lru_cache from typing import Optional, Union  import regex as re  from ...tokenization_...

[View in documentation](tokenization_led.py_docs.md)

### `PaddingStrategy`

Occurrences: 3

Context: ... BatchEncoding, EncodedInput from ...utils import PaddingStrategy, logging   logger = logging.get_logger(__name__) ...

[View in documentation](tokenization_led.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 3

Context: ...re  from ...tokenization_utils import AddedToken, PreTrainedTokenizer from ...tokenization_utils_base import BatchEncod...

[View in documentation](tokenization_led.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...  j = word.index(first, i)                 except ValueError:                     new_word.extend(word[i:])   ...

[View in documentation](tokenization_led.py_docs.md)

### `__init__`

Occurrences: 3

Context: ...rmers.models.bart.tokenization_bart.BartTokenizer.__init__     def __init__(         self,         vocab_fil...

[View in documentation](tokenization_led.py_docs.md)

### `_convert_id_to_token`

Occurrences: 2

Context: ...rmers.models.bart.tokenization_bart.BartTokenizer._convert_id_to_token     def _convert_id_to_token(self, index):       ...

[View in documentation](tokenization_led.py_docs.md)

### `_convert_token_to_id`

Occurrences: 2

Context: ...rmers.models.bart.tokenization_bart.BartTokenizer._convert_token_to_id     def _convert_token_to_id(self, token):       ...

[View in documentation](tokenization_led.py_docs.md)

### `_pad`

Occurrences: 2

Context: ..." " + text         return (text, kwargs)      def _pad(         self,         encoded_inputs: Union[dict...

[View in documentation](tokenization_led.py_docs.md)

### `_tokenize`

Occurrences: 2

Context: ...rmers.models.bart.tokenization_bart.BartTokenizer._tokenize     def _tokenize(self, text):         """Tokeniz...

[View in documentation](tokenization_led.py_docs.md)

### `add_prefix_space`

Occurrences: 11

Context: ...     You can get around that behavior by passing `add_prefix_space=True` when instantiating this tokenizer or when y...

[View in documentation](tokenization_led.py_docs.md)

### `added_tokens_encoder`

Occurrences: 1

Context: ...b(self):         return dict(self.encoder, **self.added_tokens_encoder)      # Copied from transformers.models.bart.toke...

[View in documentation](tokenization_led.py_docs.md)

### `already_has_special_tokens`

Occurrences: 4

Context: ...st[int], token_ids_1: Optional[list[int]] = None, already_has_special_tokens: bool = False     ) -> list[int]:         """    ...

[View in documentation](tokenization_led.py_docs.md)

### `attention_mask`

Occurrences: 2

Context: ...ILES_NAMES     model_input_names = ["input_ids", "attention_mask"]      # Copied from transformers.models.bart.tok...

[View in documentation](tokenization_led.py_docs.md)

### `bos_token`

Occurrences: 8

Context: ....html#bytes.decode) for more information.         bos_token (`str`, *optional*, defaults to `"<s>"`):        ...

[View in documentation](tokenization_led.py_docs.md)

### `bpe_merges`

Occurrences: 5

Context: ..., encoding="utf-8") as merges_handle:             bpe_merges = merges_handle.read().split("\n")[1:-1]         ...

[View in documentation](tokenization_led.py_docs.md)

### `bpe_ranks`

Occurrences: 4

Context: ...ge.split()) for merge in bpe_merges]         self.bpe_ranks = dict(zip(bpe_merges, range(len(bpe_merges))))  ...

[View in documentation](tokenization_led.py_docs.md)

### `bpe_token`

Occurrences: 2

Context: ...spaces in our case)             bpe_tokens.extend(bpe_token for bpe_token in self.bpe(token).split(" "))     ...

[View in documentation](tokenization_led.py_docs.md)

### `bpe_tokens`

Occurrences: 5

Context: ..., text):         """Tokenize a string."""         bpe_tokens = []         for token in re.findall(self.pat, te...

[View in documentation](tokenization_led.py_docs.md)

### `build_inputs_with_special_tokens`

Occurrences: 2

Context: ...rmers.models.bart.tokenization_bart.BartTokenizer.build_inputs_with_special_tokens with BART->LED     def build_inputs_with_special_...

[View in documentation](tokenization_led.py_docs.md)

### `byte_decoder`

Occurrences: 2

Context: ...lf.byte_encoder = bytes_to_unicode()         self.byte_decoder = {v: k for k, v in self.byte_encoder.items()}   ...

[View in documentation](tokenization_led.py_docs.md)

### `byte_encoder`

Occurrences: 3

Context: ...  # how to handle errors in decoding         self.byte_encoder = bytes_to_unicode()         self.byte_decoder = ...

[View in documentation](tokenization_led.py_docs.md)

### `bytes_to_unicode`

Occurrences: 3

Context: ...d from transformers.models.bart.tokenization_bart.bytes_to_unicode def bytes_to_unicode():     """     Returns list ...

[View in documentation](tokenization_led.py_docs.md)

### `cls_token`

Occurrences: 9

Context: ...g of             sequence. The token used is the `cls_token`.              </Tip>          eos_token (`str`, ...

[View in documentation](tokenization_led.py_docs.md)

### `cls_token_id`

Occurrences: 3

Context: ... if token_ids_1 is None:             return [self.cls_token_id] + token_ids_0 + [self.sep_token_id]         cls ...

[View in documentation](tokenization_led.py_docs.md)

### `convert_tokens_to_string`

Occurrences: 2

Context: ...rmers.models.bart.tokenization_bart.BartTokenizer.convert_tokens_to_string     def convert_tokens_to_string(self, tokens):  ...

[View in documentation](tokenization_led.py_docs.md)

### `create_token_type_ids_from_sequences`

Occurrences: 2

Context: ...rmers.models.bart.tokenization_bart.BartTokenizer.create_token_type_ids_from_sequences with BART->LED     def create_token_type_ids_from...

[View in documentation](tokenization_led.py_docs.md)

### `encoded_inputs`

Occurrences: 13

Context: ...ext, kwargs)      def _pad(         self,         encoded_inputs: Union[dict[str, EncodedInput], BatchEncoding],  ...

[View in documentation](tokenization_led.py_docs.md)

### `ensure_ascii`

Occurrences: 1

Context: ...son.dumps(self.encoder, indent=2, sort_keys=True, ensure_ascii=False) + "\n")          index = 0         with op...

[View in documentation](tokenization_led.py_docs.md)

### `eos_token`

Occurrences: 8

Context: ... is the `cls_token`.              </Tip>          eos_token (`str`, *optional*, defaults to `"</s>"`):       ...

[View in documentation](tokenization_led.py_docs.md)

### `filename_prefix`

Occurrences: 5

Context: ...   def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> tuple[str]:         if ...

[View in documentation](tokenization_led.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ...rt LEDTokenizer      >>> tokenizer = LEDTokenizer.from_pretrained("allenai/led-base-16384")     >>> tokenizer("Hell...

[View in documentation](tokenization_led.py_docs.md)

### `functools`

Occurrences: 1

Context: ...n classes for LED."""  import json import os from functools import lru_cache from typing import Optional, Uni...

[View in documentation](tokenization_led.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...mport PaddingStrategy, logging   logger = logging.get_logger(__name__)   VOCAB_FILES_NAMES = {"vocab_file": "v...

[View in documentation](tokenization_led.py_docs.md)

### `get_pairs`

Occurrences: 4

Context: ...d from transformers.models.bart.tokenization_bart.get_pairs def get_pairs(word):     """     Return set of sy...

[View in documentation](tokenization_led.py_docs.md)

### `get_special_tokens_mask`

Occurrences: 3

Context: ...rmers.models.bart.tokenization_bart.BartTokenizer.get_special_tokens_mask     def get_special_tokens_mask(         self, to...

[View in documentation](tokenization_led.py_docs.md)

### `get_vocab`

Occurrences: 2

Context: ...rmers.models.bart.tokenization_bart.BartTokenizer.get_vocab     def get_vocab(self):         return dict(self...

[View in documentation](tokenization_led.py_docs.md)

### `global_attention_mask`

Occurrences: 9

Context: ...nput_names          if return_attention_mask and "global_attention_mask" in encoded_inputs:             required_input = ...

[View in documentation](tokenization_led.py_docs.md)

### `input_ids`

Occurrences: 3

Context: ...ed-base-16384")     >>> tokenizer("Hello world")["input_ids"]     [0, 31414, 232, 2]      >>> tokenizer(" Hel...

[View in documentation](tokenization_led.py_docs.md)

### `is_split_into_words`

Occurrences: 3

Context: ...e in performance.      <Tip>      When used with `is_split_into_words=True`, this tokenizer will add a space before eac...

[View in documentation](tokenization_led.py_docs.md)

### `json`

Occurrences: 4

Context: ...ense. """Tokenization classes for LED."""  import json import os from functools import lru_cache from ty...

[View in documentation](tokenization_led.py_docs.md)

### `lru_cache`

Occurrences: 2

Context: ...."""  import json import os from functools import lru_cache from typing import Optional, Union  import regex ...

[View in documentation](tokenization_led.py_docs.md)

### `mask_token`

Occurrences: 8

Context: ... batching sequences of different lengths.         mask_token (`str`, *optional*, defaults to `"<mask>"`):     ...

[View in documentation](tokenization_led.py_docs.md)

### `max_length`

Occurrences: 3

Context: ...[dict[str, EncodedInput], BatchEncoding],         max_length: Optional[int] = None,         padding_strategy: ...

[View in documentation](tokenization_led.py_docs.md)

### `merge_file`

Occurrences: 4

Context: ...VOCAB_FILES_NAMES["vocab_file"]         )         merge_file = os.path.join(             save_directory, (file...

[View in documentation](tokenization_led.py_docs.md)

### `merges_file`

Occurrences: 5

Context: ...VOCAB_FILES_NAMES = {"vocab_file": "vocab.json", "merges_file": "merges.txt"}  # See all LED models at https://...

[View in documentation](tokenization_led.py_docs.md)

### `merges_handle`

Occurrences: 2

Context: ...      with open(merges_file, encoding="utf-8") as merges_handle:             bpe_merges = merges_handle.read().sp...

[View in documentation](tokenization_led.py_docs.md)

### `model`

Occurrences: 6

Context: ... when you     call it on some text, but since the model was not pretrained this way, it might yield a dec...

[View in documentation](tokenization_led.py_docs.md)

### `model_input_names`

Occurrences: 3

Context: ...""      vocab_files_names = VOCAB_FILES_NAMES     model_input_names = ["input_ids", "attention_mask"]      # Copied f...

[View in documentation](tokenization_led.py_docs.md)

### `multiple`

Occurrences: 1

Context: ...oken, which is used when building a sequence from multiple sequences, e.g. two sequences for             seq...

[View in documentation](tokenization_led.py_docs.md)

### `needs_to_be_padded`

Occurrences: 2

Context: ... length as other (sequential) inputs.             needs_to_be_padded = len(encoded_inputs["global_attention_mask"]) !=...

[View in documentation](tokenization_led.py_docs.md)

### `new_word`

Occurrences: 8

Context: ...ak             first, second = bigram             new_word = []             i = 0             while i < len(...

[View in documentation](tokenization_led.py_docs.md)

### `pad_to_multiple_of`

Occurrences: 3

Context: ...ingStrategy = PaddingStrategy.DO_NOT_PAD,         pad_to_multiple_of: Optional[int] = None,         padding_side: Opti...

[View in documentation](tokenization_led.py_docs.md)

### `pad_token`

Occurrences: 8

Context: ...set to be this             token instead.         pad_token (`str`, *optional*, defaults to `"<pad>"`):      ...

[View in documentation](tokenization_led.py_docs.md)

### `padding_side`

Occurrences: 6

Context: ...pad_to_multiple_of: Optional[int] = None,         padding_side: Optional[str] = None,         return_attention_m...

[View in documentation](tokenization_led.py_docs.md)

### `padding_strategy`

Occurrences: 3

Context: ...        max_length: Optional[int] = None,         padding_strategy: PaddingStrategy = PaddingStrategy.DO_NOT_PAD,   ...

[View in documentation](tokenization_led.py_docs.md)

### `prepare_for_model`

Occurrences: 1

Context: ...dding         special tokens using the tokenizer `prepare_for_model` method.          Args:             token_ids_0 (...

[View in documentation](tokenization_led.py_docs.md)

### `prepare_for_tokenization`

Occurrences: 2

Context: ...rmers.models.bart.tokenization_bart.BartTokenizer.prepare_for_tokenization     def prepare_for_tokenization(self, text, is_s...

[View in documentation](tokenization_led.py_docs.md)

### `prev_char`

Occurrences: 3

Context: ...le-length strings).     """     pairs = set()     prev_char = word[0]     for char in word[1:]:         pairs...

[View in documentation](tokenization_led.py_docs.md)

### `regex`

Occurrences: 1

Context: ..._cache from typing import Optional, Union  import regex as re  from ...tokenization_utils import AddedTok...

[View in documentation](tokenization_led.py_docs.md)

### `required_input`

Occurrences: 3

Context: ...al_attention_mask" in encoded_inputs:             required_input = encoded_inputs[self.model_input_names[0]]      ...

[View in documentation](tokenization_led.py_docs.md)

### `return_attention_mask`

Occurrences: 6

Context: ...      padding_side: Optional[str] = None,         return_attention_mask: Optional[bool] = None,     ) -> dict:         en...

[View in documentation](tokenization_led.py_docs.md)

### `save_directory`

Occurrences: 5

Context: ...zer.save_vocabulary     def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> t...

[View in documentation](tokenization_led.py_docs.md)

### `save_vocabulary`

Occurrences: 2

Context: ...rmers.models.bart.tokenization_bart.BartTokenizer.save_vocabulary     def save_vocabulary(self, save_directory: str...

[View in documentation](tokenization_led.py_docs.md)

### `sep_token`

Occurrences: 9

Context: ...d of sequence.             The token used is the `sep_token`.              </Tip>          sep_token (`str`, ...

[View in documentation](tokenization_led.py_docs.md)

### `sep_token_id`

Occurrences: 3

Context: ... return [self.cls_token_id] + token_ids_0 + [self.sep_token_id]         cls = [self.cls_token_id]         sep = ...

[View in documentation](tokenization_led.py_docs.md)

### `sort_keys`

Occurrences: 1

Context: ...       f.write(json.dumps(self.encoder, indent=2, sort_keys=True, ensure_ascii=False) + "\n")          index ...

[View in documentation](tokenization_led.py_docs.md)

### `token_index`

Occurrences: 3

Context: ...te("#version: 0.2\n")             for bpe_tokens, token_index in sorted(self.bpe_ranks.items(), key=lambda kv: ...

[View in documentation](tokenization_led.py_docs.md)

### `tokenization_bart`

Occurrences: 15

Context: ...@lru_cache # Copied from transformers.models.bart.tokenization_bart.bytes_to_unicode def bytes_to_unicode():     """ ...

[View in documentation](tokenization_led.py_docs.md)

### `tokenization_utils`

Occurrences: 1

Context: ...port Optional, Union  import regex as re  from ...tokenization_utils import AddedToken, PreTrainedTokenizer from ...to...

[View in documentation](tokenization_led.py_docs.md)

### `tokenization_utils_base`

Occurrences: 1

Context: ...ls import AddedToken, PreTrainedTokenizer from ...tokenization_utils_base import BatchEncoding, EncodedInput from ...utils ...

[View in documentation](tokenization_led.py_docs.md)

### `transformers`

Occurrences: 16

Context: ...e.co/models?filter=LED   @lru_cache # Copied from transformers.models.bart.tokenization_bart.bytes_to_unicode de...

[View in documentation](tokenization_led.py_docs.md)

### `transformers.models.bart.tokenization_bart.BartTokenizer.__init__`

Occurrences: 1

Context: ..."input_ids", "attention_mask"]      # Copied from transformers.models.bart.tokenization_bart.BartTokenizer.__init__     def __init__(         self,         vocab_fil...

[View in documentation](tokenization_led.py_docs.md)

### `transformers.models.bart.tokenization_bart.BartTokenizer._convert_id_to_token`

Occurrences: 1

Context: ...f.encoder.get(self.unk_token))      # Copied from transformers.models.bart.tokenization_bart.BartTokenizer._convert_id_to_token     def _convert_id_to_token(self, index):       ...

[View in documentation](tokenization_led.py_docs.md)

### `transformers.models.bart.tokenization_bart.BartTokenizer._convert_token_to_id`

Occurrences: 1

Context: ... "))         return bpe_tokens      # Copied from transformers.models.bart.tokenization_bart.BartTokenizer._convert_token_to_id     def _convert_token_to_id(self, token):       ...

[View in documentation](tokenization_led.py_docs.md)

### `transformers.models.bart.tokenization_bart.BartTokenizer._tokenize`

Occurrences: 1

Context: ...en] = word         return word      # Copied from transformers.models.bart.tokenization_bart.BartTokenizer._tokenize     def _tokenize(self, text):         """Tokeniz...

[View in documentation](tokenization_led.py_docs.md)

### `transformers.models.bart.tokenization_bart.BartTokenizer.bpe`

Occurrences: 1

Context: ..., **self.added_tokens_encoder)      # Copied from transformers.models.bart.tokenization_bart.BartTokenizer.bpe     def bpe(self, token):         if token in sel...

[View in documentation](tokenization_led.py_docs.md)

### `transformers.models.bart.tokenization_bart.BartTokenizer.build_inputs_with_special_tokens`

Occurrences: 1

Context: ... return vocab_file, merge_file      # Copied from transformers.models.bart.tokenization_bart.BartTokenizer.build_inputs_with_special_tokens with BART->LED     def build_inputs_with_special_...

[View in documentation](tokenization_led.py_docs.md)

### `transformers.models.bart.tokenization_bart.BartTokenizer.convert_tokens_to_string`

Occurrences: 1

Context: ...return self.decoder.get(index)      # Copied from transformers.models.bart.tokenization_bart.BartTokenizer.convert_tokens_to_string     def convert_tokens_to_string(self, tokens):  ...

[View in documentation](tokenization_led.py_docs.md)

### `transformers.models.bart.tokenization_bart.BartTokenizer.create_token_type_ids_from_sequences`

Occurrences: 1

Context: ...([0] * len(token_ids_1)) + [1]      # Copied from transformers.models.bart.tokenization_bart.BartTokenizer.create_token_type_ids_from_sequences with BART->LED     def create_token_type_ids_from...

[View in documentation](tokenization_led.py_docs.md)

### `transformers.models.bart.tokenization_bart.BartTokenizer.get_special_tokens_mask`

Occurrences: 1

Context: ... sep + sep + token_ids_1 + sep      # Copied from transformers.models.bart.tokenization_bart.BartTokenizer.get_special_tokens_mask     def get_special_tokens_mask(         self, to...

[View in documentation](tokenization_led.py_docs.md)

### `transformers.models.bart.tokenization_bart.BartTokenizer.get_vocab`

Occurrences: 1

Context: ...      return len(self.encoder)      # Copied from transformers.models.bart.tokenization_bart.BartTokenizer.get_vocab     def get_vocab(self):         return dict(self...

[View in documentation](tokenization_led.py_docs.md)

### `transformers.models.bart.tokenization_bart.BartTokenizer.prepare_for_tokenization`

Occurrences: 1

Context: ...sep + token_ids_1 + sep) * [0]      # Copied from transformers.models.bart.tokenization_bart.BartTokenizer.prepare_for_tokenization     def prepare_for_tokenization(self, text, is_s...

[View in documentation](tokenization_led.py_docs.md)

### `transformers.models.bart.tokenization_bart.BartTokenizer.save_vocabulary`

Occurrences: 1

Context: ...lf.errors)         return text      # Copied from transformers.models.bart.tokenization_bart.BartTokenizer.save_vocabulary     def save_vocabulary(self, save_directory: str...

[View in documentation](tokenization_led.py_docs.md)

### `transformers.models.bart.tokenization_bart.BartTokenizer.vocab_size`

Occurrences: 1

Context: ...wargs,         )      @property     # Copied from transformers.models.bart.tokenization_bart.BartTokenizer.vocab_size     def vocab_size(self):         return len(self...

[View in documentation](tokenization_led.py_docs.md)

### `transformers.models.bart.tokenization_bart.bytes_to_unicode`

Occurrences: 1

Context: ...e.co/models?filter=LED   @lru_cache # Copied from transformers.models.bart.tokenization_bart.bytes_to_unicode def bytes_to_unicode():     """     Returns list ...

[View in documentation](tokenization_led.py_docs.md)

### `transformers.models.bart.tokenization_bart.get_pairs`

Occurrences: 1

Context: ... cs]     return dict(zip(bs, cs))   # Copied from transformers.models.bart.tokenization_bart.get_pairs def get_pairs(word):     """     Return set of sy...

[View in documentation](tokenization_led.py_docs.md)

### `typing`

Occurrences: 1

Context: ...on import os from functools import lru_cache from typing import Optional, Union  import regex as re  from ...

[View in documentation](tokenization_led.py_docs.md)

### `unk_token`

Occurrences: 9

Context: ... sequence when built with special tokens.         unk_token (`str`, *optional*, defaults to `"<unk>"`):      ...

[View in documentation](tokenization_led.py_docs.md)

### `vocab_file`

Occurrences: 8

Context: ...ging.get_logger(__name__)   VOCAB_FILES_NAMES = {"vocab_file": "vocab.json", "merges_file": "merges.txt"}  # S...

[View in documentation](tokenization_led.py_docs.md)

### `vocab_files_names`

Occurrences: 1

Context: ...ng of words by the preceding space).     """      vocab_files_names = VOCAB_FILES_NAMES     model_input_names = ["inp...

[View in documentation](tokenization_led.py_docs.md)

### `vocab_handle`

Occurrences: 2

Context: ...       with open(vocab_file, encoding="utf-8") as vocab_handle:             self.encoder = json.load(vocab_handl...

[View in documentation](tokenization_led.py_docs.md)

### `vocab_size`

Occurrences: 2

Context: ...rmers.models.bart.tokenization_bart.BartTokenizer.vocab_size     def vocab_size(self):         return len(self...

[View in documentation](tokenization_led.py_docs.md)

