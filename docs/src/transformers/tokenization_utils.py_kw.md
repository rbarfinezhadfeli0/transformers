# Keywords: tokenization_utils.py

**File**: `src/transformers/tokenization_utils.py`
**Keywords extracted**: 167

---

## Keyword Index

### `AddedToken`

Occurrences: 16

Context: ...ARGS_DOCSTRING,     INIT_TOKENIZER_DOCSTRING,     AddedToken,     BatchEncoding,     EncodedInput,     Encoded...

[View in documentation](tokenization_utils.py_docs.md)

### `AddedTokens`

Occurrences: 1

Context: ...  # this is important and the only reason why the AddedTokens in each class are normalized by default          ...

[View in documentation](tokenization_utils.py_docs.md)

### `BatchEncoding`

Occurrences: 6

Context: ...    INIT_TOKENIZER_DOCSTRING,     AddedToken,     BatchEncoding,     EncodedInput,     EncodedInputPair,     PreT...

[View in documentation](tokenization_utils.py_docs.md)

### `BertModel`

Occurrences: 1

Context: ...("google-bert/bert-base-uncased")         model = BertModel.from_pretrained("google-bert/bert-base-uncased") ...

[View in documentation](tokenization_utils.py_docs.md)

### `BertTokenizer`

Occurrences: 1

Context: ...y of Bert model and tokenizer         tokenizer = BertTokenizer.from_pretrained("google-bert/bert-base-uncased") ...

[View in documentation](tokenization_utils.py_docs.md)

### `EncodedInput`

Occurrences: 4

Context: ...DOCSTRING,     AddedToken,     BatchEncoding,     EncodedInput,     EncodedInputPair,     PreTokenizedInput,    ...

[View in documentation](tokenization_utils.py_docs.md)

### `EncodedInputPair`

Occurrences: 2

Context: ...edToken,     BatchEncoding,     EncodedInput,     EncodedInputPair,     PreTokenizedInput,     PreTokenizedInputPair...

[View in documentation](tokenization_utils.py_docs.md)

### `ExtensionsTrie`

Occurrences: 1

Context: ...       start = end          return tokens   class ExtensionsTrie(Trie):     def __init__(self, *args):         sup...

[View in documentation](tokenization_utils.py_docs.md)

### `HuggingFace`

Occurrences: 2

Context: ...# Copyright 2020 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](tokenization_utils.py_docs.md)

### `NotImplementedError`

Occurrences: 6

Context: ...hout the added tokens).         """         raise NotImplementedError      @property     def added_tokens_encoder(self)...

[View in documentation](tokenization_utils.py_docs.md)

### `OrderedDict`

Occurrences: 2

Context: ...ort re import unicodedata from collections import OrderedDict from typing import Any, Optional, Union, overload...

[View in documentation](tokenization_utils.py_docs.md)

### `PaddingStrategy`

Occurrences: 8

Context: ...air,     TruncationStrategy, ) from .utils import PaddingStrategy, TensorType, add_end_docstrings, logging   logger...

[View in documentation](tokenization_utils.py_docs.md)

### `PreTokenizedInput`

Occurrences: 4

Context: ...ding,     EncodedInput,     EncodedInputPair,     PreTokenizedInput,     PreTokenizedInputPair,     PreTrainedTokeniz...

[View in documentation](tokenization_utils.py_docs.md)

### `PreTokenizedInputPair`

Occurrences: 3

Context: ...     EncodedInputPair,     PreTokenizedInput,     PreTokenizedInputPair,     PreTrainedTokenizerBase,     TextInput,     ...

[View in documentation](tokenization_utils.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 1

Context: ...dd_end_docstrings(INIT_TOKENIZER_DOCSTRING) class PreTrainedTokenizer(PreTrainedTokenizerBase):     """     Base class ...

[View in documentation](tokenization_utils.py_docs.md)

### `PreTrainedTokenizerBase`

Occurrences: 3

Context: ...PreTokenizedInput,     PreTokenizedInputPair,     PreTrainedTokenizerBase,     TextInput,     TextInputPair,     Truncation...

[View in documentation](tokenization_utils.py_docs.md)

### `PreTrainedTokenizerFast`

Occurrences: 2

Context: ...one deriving from "                 "transformers.PreTrainedTokenizerFast. "                 "More information on available...

[View in documentation](tokenization_utils.py_docs.md)

### `SentencePieces`

Occurrences: 2

Context: ...ords for sub-word-based vocabularies         (BPE/SentencePieces/WordPieces). Takes care of added tokens.         ...

[View in documentation](tokenization_utils.py_docs.md)

### `TensorType`

Occurrences: 3

Context: ...onStrategy, ) from .utils import PaddingStrategy, TensorType, add_end_docstrings, logging   logger = logging.g...

[View in documentation](tokenization_utils.py_docs.md)

### `TextInput`

Occurrences: 5

Context: ...enizedInputPair,     PreTrainedTokenizerBase,     TextInput,     TextInputPair,     TruncationStrategy, ) fro...

[View in documentation](tokenization_utils.py_docs.md)

### `TextInputPair`

Occurrences: 2

Context: ...,     PreTrainedTokenizerBase,     TextInput,     TextInputPair,     TruncationStrategy, ) from .utils import Pad...

[View in documentation](tokenization_utils.py_docs.md)

### `Trie`

Occurrences: 17

Context: ...ZER_CONFIG_FILE = "tokenizer_config.json"   class Trie:     """     Trie in Python. Creates a Trie out o...

[View in documentation](tokenization_utils.py_docs.md)

### `TruncationStrategy`

Occurrences: 7

Context: ...enizerBase,     TextInput,     TextInputPair,     TruncationStrategy, ) from .utils import PaddingStrategy, TensorType...

[View in documentation](tokenization_utils.py_docs.md)

### `TypeError`

Occurrences: 2

Context: ...not isinstance(index, int):                 raise TypeError(                     f"The provided `added_tokens...

[View in documentation](tokenization_utils.py_docs.md)

### `ValueError`

Occurrences: 5

Context: ..."                 else:                     raise ValueError(                         f"{tok_extended} cannot ...

[View in documentation](tokenization_utils.py_docs.md)

### `WordPieces`

Occurrences: 2

Context: ...rd-based vocabularies         (BPE/SentencePieces/WordPieces). Takes care of added tokens.          Args:     ...

[View in documentation](tokenization_utils.py_docs.md)

### `__init__`

Occurrences: 5

Context: ...tps://en.wikipedia.org/wiki/Trie     """      def __init__(self, *args):         self.data = {}         self...

[View in documentation](tokenization_utils.py_docs.md)

### `__len__`

Occurrences: 1

Context: ...       return self._added_tokens_encoder      def __len__(self):         """         Size of the full vocab...

[View in documentation](tokenization_utils.py_docs.md)

### `_add_tokens`

Occurrences: 2

Context: ...NS_ATTRIBUTES following `tokenizers`         self._add_tokens(             [token for token in self.all_special...

[View in documentation](tokenization_utils.py_docs.md)

### `_batch_encode_plus`

Occurrences: 1

Context: ...,             verbose=verbose,         )      def _batch_encode_plus(         self,         batch_text_or_text_pairs: ...

[View in documentation](tokenization_utils.py_docs.md)

### `_batch_prepare_for_model`

Occurrences: 2

Context: ...t_ids, second_ids))          batch_outputs = self._batch_prepare_for_model(             input_ids,             add_special_t...

[View in documentation](tokenization_utils.py_docs.md)

### `_collect_tokens`

Occurrences: 3

Context: ..._node = self._get_node(prefix)         ret = self._collect_tokens(prefix_node)         return [prefix + token for t...

[View in documentation](tokenization_utils.py_docs.md)

### `_convert_id_to_token`

Occurrences: 3

Context: ...ent             else:                 return self._convert_id_to_token(ids)         tokens = []         for index in ids...

[View in documentation](tokenization_utils.py_docs.md)

### `_convert_token_to_id`

Occurrences: 2

Context: ...._added_tokens_encoder[token]         return self._convert_token_to_id(token)      def _convert_token_to_id(self, token)...

[View in documentation](tokenization_utils.py_docs.md)

### `_convert_token_to_id_with_added_voc`

Occurrences: 3

Context: ... isinstance(tokens, str):             return self._convert_token_to_id_with_added_voc(tokens)          ids = []         for token in to...

[View in documentation](tokenization_utils.py_docs.md)

### `_decode`

Occurrences: 1

Context: ... -> str:         return " ".join(tokens)      def _decode(         self,         token_ids: Union[int, list...

[View in documentation](tokenization_utils.py_docs.md)

### `_encode_plus`

Occurrences: 1

Context: ...oken):         raise NotImplementedError      def _encode_plus(         self,         text: Union[TextInput, Pre...

[View in documentation](tokenization_utils.py_docs.md)

### `_get_node`

Occurrences: 2

Context: ...       ```         """         prefix_node = self._get_node(prefix)         ret = self._collect_tokens(prefix...

[View in documentation](tokenization_utils.py_docs.md)

### `_insert_one_token_to_ordered_list`

Occurrences: 1

Context: ...n(first_char) | _is_whitespace(first_char))   def _insert_one_token_to_ordered_list(token_list: list[str], new_token: str):     """  ...

[View in documentation](tokenization_utils.py_docs.md)

### `_is_control`

Occurrences: 3

Context: ... "Zs":         return True     return False   def _is_control(char):     """Checks whether `char` is a control ...

[View in documentation](tokenization_utils.py_docs.md)

### `_is_end_of_word`

Occurrences: 1

Context: ...("P"):         return True     return False   def _is_end_of_word(text):     """Checks whether the last character i...

[View in documentation](tokenization_utils.py_docs.md)

### `_is_punctuation`

Occurrences: 3

Context: ...("C"):         return True     return False   def _is_punctuation(char):     """Checks whether `char` is a punctuat...

[View in documentation](tokenization_utils.py_docs.md)

### `_is_start_of_word`

Occurrences: 1

Context: ...ion(last_char) | _is_whitespace(last_char))   def _is_start_of_word(text):     """Checks whether the first character ...

[View in documentation](tokenization_utils.py_docs.md)

### `_is_whitespace`

Occurrences: 3

Context: ...btoken in subtokens])         return tokens   def _is_whitespace(char):     """Checks whether `char` is a whitespa...

[View in documentation](tokenization_utils.py_docs.md)

### `_tokenize`

Occurrences: 2

Context: ... else:                 tokenized_text.extend(self._tokenize(token))         # ["This", " is", " something", "...

[View in documentation](tokenization_utils.py_docs.md)

### `_update_total_vocab_size`

Occurrences: 3

Context: ...d_tokens_encoder[str(token)] = index         self._update_total_vocab_size()      def get_added_vocab(self) -> dict[str, int...

[View in documentation](tokenization_utils.py_docs.md)

### `_update_trie`

Occurrences: 2

Context: ..."Adding {token} to the vocabulary")          self._update_trie()         self._update_total_vocab_size()        ...

[View in documentation](tokenization_utils.py_docs.md)

### `add_end_docstrings`

Occurrences: 3

Context: ...) from .utils import PaddingStrategy, TensorType, add_end_docstrings, logging   logger = logging.get_logger(__name__) ...

[View in documentation](tokenization_utils.py_docs.md)

### `add_special_tokens`

Occurrences: 9

Context: ...PreTokenizedInput, EncodedInput]] = None,         add_special_tokens: bool = True,         padding_strategy: PaddingSt...

[View in documentation](tokenization_utils.py_docs.md)

### `add_tokens`

Occurrences: 1

Context: ...ase-uncased")          num_added_toks = tokenizer.add_tokens(["new_tok1", "my_new-tok2"])         print("We ha...

[View in documentation](tokenization_utils.py_docs.md)

### `added_tokens`

Occurrences: 7

Context: ... = "special_tokens_map.json" ADDED_TOKENS_FILE = "added_tokens.json" TOKENIZER_CONFIG_FILE = "tokenizer_config.j...

[View in documentation](tokenization_utils.py_docs.md)

### `added_tokens_decoder`

Occurrences: 6

Context: ...r: dict[int, AddedToken] = {}          # 3. if a `added_tokens_decoder` is passed, we are loading from a saved tokenizer...

[View in documentation](tokenization_utils.py_docs.md)

### `added_tokens_encoder`

Occurrences: 1

Context: ... raise NotImplementedError      @property     def added_tokens_encoder(self) -> dict[str, int]:         """         Retu...

[View in documentation](tokenization_utils.py_docs.md)

### `additional_special_tokens`

Occurrences: 2

Context: ...tokens:                 self._special_tokens_map["additional_special_tokens"].append(token)             # the setter automati...

[View in documentation](tokenization_utils.py_docs.md)

### `all_special_ids`

Occurrences: 1

Context: ...         if skip_special_tokens and index in self.all_special_ids:                 continue             if index in...

[View in documentation](tokenization_utils.py_docs.md)

### `all_special_tokens`

Occurrences: 5

Context: ...e!                     is_special = token in self.all_special_tokens or special_tokens                     token = Add...

[View in documentation](tokenization_utils.py_docs.md)

### `all_special_tokens_extended`

Occurrences: 1

Context: ..._add_tokens(             [token for token in self.all_special_tokens_extended if token not in self._added_tokens_encoder],     ...

[View in documentation](tokenization_utils.py_docs.md)

### `already_has_special_tokens`

Occurrences: 4

Context: ..._ids_0: list, token_ids_1: Optional[list] = None, already_has_special_tokens: bool = False     ) -> list[int]:         """    ...

[View in documentation](tokenization_utils.py_docs.md)

### `also`

Occurrences: 3

Context: ...vs extra_id_100                     # Here we are also actively looking for other earlier partial       ...

[View in documentation](tokenization_utils.py_docs.md)

### `batch_ids_pairs`

Occurrences: 3

Context: ...f _batch_prepare_for_model(         self,         batch_ids_pairs: list[Union[PreTokenizedInputPair, tuple[list[int...

[View in documentation](tokenization_utils.py_docs.md)

### `batch_outputs`

Occurrences: 11

Context: ...nput_ids.append((first_ids, second_ids))          batch_outputs = self._batch_prepare_for_model(             inpu...

[View in documentation](tokenization_utils.py_docs.md)

### `batch_text_or_text_pairs`

Occurrences: 2

Context: ...    def _batch_encode_plus(         self,         batch_text_or_text_pairs: Union[             list[TextInput],             ...

[View in documentation](tokenization_utils.py_docs.md)

### `bisect`

Occurrences: 2

Context: ...brary) see tokenization_utils_fast.py """  import bisect import itertools import re import unicodedata fro...

[View in documentation](tokenization_utils.py_docs.md)

### `bisect_left`

Occurrences: 1

Context: ...ust be sorted.     """     insertion_idx = bisect.bisect_left(token_list, new_token)     # Checks if new_token ...

[View in documentation](tokenization_utils.py_docs.md)

### `build_inputs_with_special_tokens`

Occurrences: 1

Context: ...         token_ids_1 = []         return len(self.build_inputs_with_special_tokens(token_ids_0, token_ids_1 if pair else None))     ...

[View in documentation](tokenization_utils.py_docs.md)

### `clean_text`

Occurrences: 2

Context: ...     if clean_up_tokenization_spaces:             clean_text = self.clean_up_tokenization(text)             re...

[View in documentation](tokenization_utils.py_docs.md)

### `clean_up_tokenization`

Occurrences: 1

Context: ...okenization_spaces:             clean_text = self.clean_up_tokenization(text)             return clean_text         else:...

[View in documentation](tokenization_utils.py_docs.md)

### `clean_up_tokenization_spaces`

Occurrences: 6

Context: ...       skip_special_tokens: bool = False,         clean_up_tokenization_spaces: Optional[bool] = None,         spaces_between_sp...

[View in documentation](tokenization_utils.py_docs.md)

### `collections`

Occurrences: 1

Context: ...mport itertools import re import unicodedata from collections import OrderedDict from typing import Any, Option...

[View in documentation](tokenization_utils.py_docs.md)

### `convert_ids_to_tokens`

Occurrences: 4

Context: ...lse 0) + len(token_ids_0))      @overload     def convert_ids_to_tokens(self, ids: int, skip_special_tokens: bool = False...

[View in documentation](tokenization_utils.py_docs.md)

### `convert_tokens_to_ids`

Occurrences: 8

Context: ...   """         raise NotImplementedError      def convert_tokens_to_ids(self, tokens: str | list[str]) -> int | list[int]...

[View in documentation](tokenization_utils.py_docs.md)

### `convert_tokens_to_string`

Occurrences: 4

Context: ...> str:         raise NotImplementedError      def convert_tokens_to_string(self, tokens: list[str]) -> str:         return "...

[View in documentation](tokenization_utils.py_docs.md)

### `current_char`

Occurrences: 5

Context: ...is algorithm O(n) complexity         for current, current_char in enumerate(text):             if skip and curre...

[View in documentation](tokenization_utils.py_docs.md)

### `current_sub_text`

Occurrences: 7

Context: ...ormers/issues/1133         sub_texts = []         current_sub_text = []         # TODO @ArthurZ in version 5, specia...

[View in documentation](tokenization_utils.py_docs.md)

### `current_vocab`

Occurrences: 5

Context: ...   # TODO this is fairly slow to improve!         current_vocab = self.get_vocab().copy()         new_idx = len(c...

[View in documentation](tokenization_utils.py_docs.md)

### `cut_text`

Occurrences: 2

Context: ...break.                 break          return self.cut_text(text, offsets)      def cut_text(self, text, offs...

[View in documentation](tokenization_utils.py_docs.md)

### `do_lower_case`

Occurrences: 3

Context: ...n.special and token.normalized and getattr(self, "do_lower_case", False):                 # Normalize if requeste...

[View in documentation](tokenization_utils.py_docs.md)

### `encode_plus`

Occurrences: 1

Context: ...okens using the tokenizer `prepare_for_model` or `encode_plus` methods.          Args:             token_ids_0 ...

[View in documentation](tokenization_utils.py_docs.md)

### `escaped_special_toks`

Occurrences: 3

Context: ...wercase. Might be super slow as well?             escaped_special_toks = [re.escape(s_tok) for s_tok in (self.all_specia...

[View in documentation](tokenization_utils.py_docs.md)

### `extensions`

Occurrences: 3

Context: ... *args):         super().__init__(*args)      def extensions(self, prefix: str):         """         Generates...

[View in documentation](tokenization_utils.py_docs.md)

### `filtered_tokens`

Occurrences: 5

Context: ...wargs.pop("use_source_tokenizer", False)          filtered_tokens = self.convert_ids_to_tokens(token_ids, skip_spec...

[View in documentation](tokenization_utils.py_docs.md)

### `first_char`

Occurrences: 4

Context: ...ctuation, control or whitespace character."""     first_char = text[0]     return bool(_is_control(first_char)...

[View in documentation](tokenization_utils.py_docs.md)

### `first_ids`

Occurrences: 6

Context: ...ce/transformers/pull/2674"             )          first_ids = get_input_ids(text)         second_ids = get_in...

[View in documentation](tokenization_utils.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...l and tokenizer         tokenizer = BertTokenizer.from_pretrained("google-bert/bert-base-uncased")         model = ...

[View in documentation](tokenization_utils.py_docs.md)

### `get_added_vocab`

Occurrences: 1

Context: ...         self._update_total_vocab_size()      def get_added_vocab(self) -> dict[str, int]:         """         Retu...

[View in documentation](tokenization_utils.py_docs.md)

### `get_input_ids`

Occurrences: 6

Context: ...    **kwargs,     ) -> BatchEncoding:         def get_input_ids(text):             if isinstance(text, str):     ...

[View in documentation](tokenization_utils.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...e, add_end_docstrings, logging   logger = logging.get_logger(__name__)  # Slow tokenizers are saved in a vocab...

[View in documentation](tokenization_utils.py_docs.md)

### `get_special_tokens_mask`

Occurrences: 2

Context: ...       """         return (text, kwargs)      def get_special_tokens_mask(         self, token_ids_0: list, token_ids_1: Op...

[View in documentation](tokenization_utils.py_docs.md)

### `get_vocab`

Occurrences: 2

Context: ...     """         self.total_vocab_size = len(self.get_vocab())      def _add_tokens(self, new_tokens: list[st...

[View in documentation](tokenization_utils.py_docs.md)

### `ids_or_pair_ids`

Occurrences: 5

Context: ...            )          input_ids = []         for ids_or_pair_ids in batch_text_or_text_pairs:             if (    ...

[View in documentation](tokenization_utils.py_docs.md)

### `input_ids`

Occurrences: 3

Context: ....PreTrainedTokenizerFast."             )          input_ids = []         for ids_or_pair_ids in batch_text_or...

[View in documentation](tokenization_utils.py_docs.md)

### `insertion_idx`

Occurrences: 4

Context: ...ist. Note: token_list must be sorted.     """     insertion_idx = bisect.bisect_left(token_list, new_token)     #...

[View in documentation](tokenization_utils.py_docs.md)

### `is_fast`

Occurrences: 1

Context: ...e_source_tokenizer = False      @property     def is_fast(self) -> bool:         return False      @propert...

[View in documentation](tokenization_utils.py_docs.md)

### `is_special`

Occurrences: 3

Context: ...or fast and slow equivalence!                     is_special = token in self.all_special_tokens or special_tok...

[View in documentation](tokenization_utils.py_docs.md)

### `is_split_into_words`

Occurrences: 11

Context: ...nal[int] = None,         stride: int = 0,         is_split_into_words: bool = False,         pad_to_multiple_of: Option...

[View in documentation](tokenization_utils.py_docs.md)

### `itertools`

Occurrences: 3

Context: ...enization_utils_fast.py """  import bisect import itertools import re import unicodedata from collections imp...

[View in documentation](tokenization_utils.py_docs.md)

### `kwargs`

Occurrences: 26

Context: ...tencepiece...).     """      def __init__(self, **kwargs):         # 1. Init the parent class          sel...

[View in documentation](tokenization_utils.py_docs.md)

### `last_char`

Occurrences: 4

Context: ...ctuation, control or whitespace character."""     last_char = text[-1]     return bool(_is_control(last_char)...

[View in documentation](tokenization_utils.py_docs.md)

### `legacy_added_tokens`

Occurrences: 2

Context: ...     filtered_tokens = [filtered_tokens]          legacy_added_tokens = set(self._added_tokens_encoder.keys()) - set(se...

[View in documentation](tokenization_utils.py_docs.md)

### `length`

Occurrences: 2

Context: ...re added to         it with indices starting from length of the current vocabulary. Special tokens are som...

[View in documentation](tokenization_utils.py_docs.md)

### `lookahead_index`

Occurrences: 11

Context: ...ated, so index is + 1                             lookahead_index = current + 1                             end = c...

[View in documentation](tokenization_utils.py_docs.md)

### `looktrie_pointer`

Occurrences: 7

Context: ...f L is special                     for lookstart, looktrie_pointer in states.items():                         if loo...

[View in documentation](tokenization_utils.py_docs.md)

### `max_length`

Occurrences: 11

Context: ...egy = TruncationStrategy.DO_NOT_TRUNCATE,         max_length: Optional[int] = None,         stride: int = 0,  ...

[View in documentation](tokenization_utils.py_docs.md)

### `my_new`

Occurrences: 1

Context: ...m_added_toks = tokenizer.add_tokens(["new_tok1", "my_new-tok2"])         print("We have added", num_added_...

[View in documentation](tokenization_utils.py_docs.md)

### `new_idx`

Occurrences: 2

Context: ...  current_vocab = self.get_vocab().copy()         new_idx = len(current_vocab)  # only call this once, len ...

[View in documentation](tokenization_utils.py_docs.md)

### `new_token`

Occurrences: 6

Context: ..._one_token_to_ordered_list(token_list: list[str], new_token: str):     """     Inserts one token to an ordere...

[View in documentation](tokenization_utils.py_docs.md)

### `new_tokens`

Occurrences: 4

Context: ... len(self.get_vocab())      def _add_tokens(self, new_tokens: list[str] | list[AddedToken], special_tokens: bo...

[View in documentation](tokenization_utils.py_docs.md)

### `next_char`

Occurrences: 4

Context: ...            end = current                         next_char = text[lookahead_index] if lookahead_index < len(...

[View in documentation](tokenization_utils.py_docs.md)

### `no_split_token`

Occurrences: 4

Context: ...xt)          if split_special_tokens:             no_split_token = []             tokens = [text]         else:   ...

[View in documentation](tokenization_utils.py_docs.md)

### `num_added_toks`

Occurrences: 2

Context: ...trained("google-bert/bert-base-uncased")          num_added_toks = tokenizer.add_tokens(["new_tok1", "my_new-tok2"...

[View in documentation](tokenization_utils.py_docs.md)

### `num_special_tokens_to_add`

Occurrences: 1

Context: ...             self.tokens_trie.add(token)      def num_special_tokens_to_add(self, pair: bool = False) -> int:         """    ...

[View in documentation](tokenization_utils.py_docs.md)

### `pad_to_multiple_of`

Occurrences: 10

Context: ...       is_split_into_words: bool = False,         pad_to_multiple_of: Optional[int] = None,         padding_side: Opti...

[View in documentation](tokenization_utils.py_docs.md)

### `padding_side`

Occurrences: 10

Context: ...pad_to_multiple_of: Optional[int] = None,         padding_side: Optional[str] = None,         return_tensors: Op...

[View in documentation](tokenization_utils.py_docs.md)

### `padding_strategy`

Occurrences: 7

Context: ...         add_special_tokens: bool = True,         padding_strategy: PaddingStrategy = PaddingStrategy.DO_NOT_PAD,   ...

[View in documentation](tokenization_utils.py_docs.md)

### `pair_ids`

Occurrences: 5

Context: ...are_for_model(             first_ids,             pair_ids=second_ids,             add_special_tokens=add_sp...

[View in documentation](tokenization_utils.py_docs.md)

### `prefix_node`

Occurrences: 2

Context: ...', 'application']         ```         """         prefix_node = self._get_node(prefix)         ret = self._coll...

[View in documentation](tokenization_utils.py_docs.md)

### `prepare_for_model`

Occurrences: 3

Context: ...t_pair is not None else None          return self.prepare_for_model(             first_ids,             pair_ids=seco...

[View in documentation](tokenization_utils.py_docs.md)

### `prepare_for_tokenization`

Occurrences: 3

Context: ...              Passed along to the model-specific `prepare_for_tokenization` preprocessing method.          Returns:         ...

[View in documentation](tokenization_utils.py_docs.md)

### `prepend_batch_axis`

Occurrences: 2

Context: ...       return_tensors=return_tensors,             prepend_batch_axis=True,             return_attention_mask=return_at...

[View in documentation](tokenization_utils.py_docs.md)

### `resize_token_embeddings`

Occurrences: 2

Context: ...added", num_added_toks, "tokens")         # Note: resize_token_embeddings expects to receive the full size of the new vocab...

[View in documentation](tokenization_utils.py_docs.md)

### `return_attention_mask`

Occurrences: 10

Context: ...rn_token_type_ids: Optional[bool] = None,         return_attention_mask: Optional[bool] = None,         return_overflowin...

[View in documentation](tokenization_utils.py_docs.md)

### `return_length`

Occurrences: 9

Context: ...    return_offsets_mapping: bool = False,         return_length: bool = False,         verbose: bool = True,     ...

[View in documentation](tokenization_utils.py_docs.md)

### `return_offset_mapping`

Occurrences: 2

Context: ...      raise NotImplementedError(                 "return_offset_mapping is not available when using Python tokenizers. " ...

[View in documentation](tokenization_utils.py_docs.md)

### `return_offsets_mapping`

Occurrences: 4

Context: ...return_special_tokens_mask: bool = False,         return_offsets_mapping: bool = False,         return_length: bool = Fals...

[View in documentation](tokenization_utils.py_docs.md)

### `return_overflowing_tokens`

Occurrences: 9

Context: ...rn_attention_mask: Optional[bool] = None,         return_overflowing_tokens: bool = False,         return_special_tokens_mask...

[View in documentation](tokenization_utils.py_docs.md)

### `return_special_tokens_mask`

Occurrences: 9

Context: ... return_overflowing_tokens: bool = False,         return_special_tokens_mask: bool = False,         return_offsets_mapping: bo...

[View in documentation](tokenization_utils.py_docs.md)

### `return_tensors`

Occurrences: 9

Context: ...      padding_side: Optional[str] = None,         return_tensors: Optional[Union[str, TensorType]] = None,        ...

[View in documentation](tokenization_utils.py_docs.md)

### `return_token_type_ids`

Occurrences: 9

Context: ... Optional[Union[str, TensorType]] = None,         return_token_type_ids: Optional[bool] = None,         return_attention_...

[View in documentation](tokenization_utils.py_docs.md)

### `s_tok`

Occurrences: 6

Context: ...ll?             escaped_special_toks = [re.escape(s_tok) for s_tok in (self.all_special_tokens)]         ...

[View in documentation](tokenization_utils.py_docs.md)

### `second_ids`

Occurrences: 6

Context: ...          first_ids = get_input_ids(text)         second_ids = get_input_ids(text_pair) if text_pair is not No...

[View in documentation](tokenization_utils.py_docs.md)

### `single_word`

Occurrences: 2

Context: ...Opposite here                     if tok_extended.single_word and left and left[-1] != " ":                    ...

[View in documentation](tokenization_utils.py_docs.md)

### `skip_special_tokens`

Occurrences: 9

Context: ...oad     def convert_ids_to_tokens(self, ids: int, skip_special_tokens: bool = False) -> str: ...      @overload     def...

[View in documentation](tokenization_utils.py_docs.md)

### `spaces_between_special_tokens`

Occurrences: 2

Context: ...kenization_spaces: Optional[bool] = None,         spaces_between_special_tokens: bool = True,         **kwargs,     ) -> str:    ...

[View in documentation](tokenization_utils.py_docs.md)

### `special_tokens`

Occurrences: 5

Context: ...n not in self._added_tokens_encoder],             special_tokens=True,         )          self._decode_use_source_...

[View in documentation](tokenization_utils.py_docs.md)

### `special_tokens_map`

Occurrences: 1

Context: ... three separated files SPECIAL_TOKENS_MAP_FILE = "special_tokens_map.json" ADDED_TOKENS_FILE = "added_tokens.json" TOK...

[View in documentation](tokenization_utils.py_docs.md)

### `split`

Occurrences: 10

Context: ... Trie out of a list of words. The trie is used to split on `added_tokens` in one pass     Loose reference...

[View in documentation](tokenization_utils.py_docs.md)

### `split_special_tokens`

Occurrences: 10

Context: ...st[str]`: The list of tokens.         """         split_special_tokens = kwargs.pop("split_special_tokens", self.split_s...

[View in documentation](tokenization_utils.py_docs.md)

### `string`

Occurrences: 22

Context: ...         if not word:             # Prevent empty string             return          self._tokens.add(word...

[View in documentation](tokenization_utils.py_docs.md)

### `sub_texts`

Occurrences: 6

Context: ....com/huggingface/transformers/issues/1133         sub_texts = []         current_sub_text = []         # TODO...

[View in documentation](tokenization_utils.py_docs.md)

### `subtrie_head`

Occurrences: 2

Context: ...rmination_char in node else []         for token, subtrie_head in node.items():             if token != self._te...

[View in documentation](tokenization_utils.py_docs.md)

### `super`

Occurrences: 4

Context: ...rie(Trie):     def __init__(self, *args):         super().__init__(*args)      def extensions(self, prefi...

[View in documentation](tokenization_utils.py_docs.md)

### `tensor_type`

Occurrences: 1

Context: ...     batch_outputs = BatchEncoding(batch_outputs, tensor_type=return_tensors)          return batch_outputs    ...

[View in documentation](tokenization_utils.py_docs.md)

### `text_pair`

Occurrences: 3

Context: ...tInput, PreTokenizedInput, EncodedInput],         text_pair: Optional[Union[TextInput, PreTokenizedInput, Enc...

[View in documentation](tokenization_utils.py_docs.md)

### `to_remove`

Occurrences: 3

Context: ...ed to remove 0 from the valid states.             to_remove = set()             # Whenever we found a match, ...

[View in documentation](tokenization_utils.py_docs.md)

### `tok_extended`

Occurrences: 9

Context: ...      if token in no_split_token:                 tok_extended = self._added_tokens_decoder.get(self._added_toke...

[View in documentation](tokenization_utils.py_docs.md)

### `token_ids`

Occurrences: 2

Context: ...n(tokens)      def _decode(         self,         token_ids: Union[int, list[int]],         skip_special_toke...

[View in documentation](tokenization_utils.py_docs.md)

### `token_index`

Occurrences: 5

Context: ...ken.content not in current_vocab:                 token_index = new_idx + added_tokens                 current_...

[View in documentation](tokenization_utils.py_docs.md)

### `token_list`

Occurrences: 8

Context: ...st_char))   def _insert_one_token_to_ordered_list(token_list: list[str], new_token: str):     """     Inserts ...

[View in documentation](tokenization_utils.py_docs.md)

### `tokenization_utils_base`

Occurrences: 2

Context: ...ping import Any, Optional, Union, overload  from .tokenization_utils_base import (     ENCODE_KWARGS_DOCSTRING,     ENCODE_...

[View in documentation](tokenization_utils.py_docs.md)

### `tokenization_utils_fast`

Occurrences: 1

Context: ...provided by HuggingFace's tokenizers library) see tokenization_utils_fast.py """  import bisect import itertools import re ...

[View in documentation](tokenization_utils.py_docs.md)

### `tokenize`

Occurrences: 6

Context: ...n_ids_0, token_ids_1 if pair else None))      def tokenize(self, text: TextInput, **kwargs) -> list[str]:   ...

[View in documentation](tokenization_utils.py_docs.md)

### `tokenized_text`

Occurrences: 4

Context: ... something", "<special_token_1>", "else"]         tokenized_text = []         for token in tokens:             # N...

[View in documentation](tokenization_utils.py_docs.md)

### `tokenizer_config`

Occurrences: 1

Context: ...LE = "added_tokens.json" TOKENIZER_CONFIG_FILE = "tokenizer_config.json"   class Trie:     """     Trie in Python. C...

[View in documentation](tokenization_utils.py_docs.md)

### `tokens_trie`

Occurrences: 6

Context: ...         # 1. Init the parent class          self.tokens_trie = Trie()          # 2. init `_added_tokens_decode...

[View in documentation](tokenization_utils.py_docs.md)

### `total_vocab_size`

Occurrences: 2

Context: ...the added tokens.         """         return self.total_vocab_size      def _update_total_vocab_size(self):         ...

[View in documentation](tokenization_utils.py_docs.md)

### `trie_pointer`

Occurrences: 9

Context: ...l matches (But unfinished)             for start, trie_pointer in states.items():                 if "" in trie_...

[View in documentation](tokenization_utils.py_docs.md)

### `truncation_strategy`

Occurrences: 7

Context: ...ingStrategy = PaddingStrategy.DO_NOT_PAD,         truncation_strategy: TruncationStrategy = TruncationStrategy.DO_NOT_T...

[View in documentation](tokenization_utils.py_docs.md)

### `typing`

Occurrences: 1

Context: ...codedata from collections import OrderedDict from typing import Any, Optional, Union, overload  from .toke...

[View in documentation](tokenization_utils.py_docs.md)

### `unicodedata`

Occurrences: 4

Context: ...  import bisect import itertools import re import unicodedata from collections import OrderedDict from typing i...

[View in documentation](tokenization_utils.py_docs.md)

### `unique_no_split_tokens`

Occurrences: 2

Context: ...  return added_tokens      def _update_trie(self, unique_no_split_tokens: Optional[list[str]] = None):         for token i...

[View in documentation](tokenization_utils.py_docs.md)

### `unk_token`

Occurrences: 1

Context: ...hecking if the tokenizer assign the index of the `unk_token` to them). If a token is part                 of ...

[View in documentation](tokenization_utils.py_docs.md)

### `update`

Occurrences: 4

Context: ...         self._termination_char = ""         self.update(*args)      def update(self, *args):         """ ...

[View in documentation](tokenization_utils.py_docs.md)

### `use_source_tokenizer`

Occurrences: 1

Context: ...  self._decode_use_source_tokenizer = kwargs.pop("use_source_tokenizer", False)          filtered_tokens = self.convert_...

[View in documentation](tokenization_utils.py_docs.md)

### `vocab_size`

Occurrences: 2

Context: ...bool:         return False      @property     def vocab_size(self) -> int:         """         `int`: Size of ...

[View in documentation](tokenization_utils.py_docs.md)

### `which`

Occurrences: 6

Context: ...ts = [0]          # This is used by the lookahead which needs to skip over         # some text where the ...

[View in documentation](tokenization_utils.py_docs.md)

