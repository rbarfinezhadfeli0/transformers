# Keywords: tokenization_markuplm.py

**File**: `src/transformers/models/markuplm/tokenization_markuplm.py`
**Keywords extracted**: 175

---

## Keyword Index

### `AddedToken`

Occurrences: 8

Context: ..._end_docstrings from ...tokenization_utils import AddedToken, PreTrainedTokenizer from ...tokenization_utils_b...

[View in documentation](tokenization_markuplm.py_docs.md)

### `BatchEncoding`

Occurrences: 12

Context: ...ls_base import (     ENCODE_KWARGS_DOCSTRING,     BatchEncoding,     EncodedInput,     PreTokenizedInput,     Tex...

[View in documentation](tokenization_markuplm.py_docs.md)

### `EncodedInput`

Occurrences: 2

Context: ...  ENCODE_KWARGS_DOCSTRING,     BatchEncoding,     EncodedInput,     PreTokenizedInput,     TextInput,     TextIn...

[View in documentation](tokenization_markuplm.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...ding=utf-8 # Copyright Microsoft Research and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](tokenization_markuplm.py_docs.md)

### `MarkupLMTokenizer`

Occurrences: 3

Context: ...        prev_char = char     return pairs   class MarkupLMTokenizer(PreTrainedTokenizer):     r"""     Construct a Ma...

[View in documentation](tokenization_markuplm.py_docs.md)

### `NotImplementedError`

Occurrences: 2

Context: ...     if return_offsets_mapping:             raise NotImplementedError(                 "return_offset_mapping is not av...

[View in documentation](tokenization_markuplm.py_docs.md)

### `Optional`

Occurrences: 92

Context: ...rom functools import lru_cache from typing import Optional, Union  import regex as re  from ...file_utils im...

[View in documentation](tokenization_markuplm.py_docs.md)

### `PaddingStrategy`

Occurrences: 23

Context: ...on  import regex as re  from ...file_utils import PaddingStrategy, TensorType, add_end_docstrings from ...tokenizat...

[View in documentation](tokenization_markuplm.py_docs.md)

### `PreTokenizedInput`

Occurrences: 15

Context: ...CSTRING,     BatchEncoding,     EncodedInput,     PreTokenizedInput,     TextInput,     TextInputPair,     Truncation...

[View in documentation](tokenization_markuplm.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 3

Context: ...ngs from ...tokenization_utils import AddedToken, PreTrainedTokenizer from ...tokenization_utils_base import (     ENCO...

[View in documentation](tokenization_markuplm.py_docs.md)

### `PreTrainedTokenizerFast`

Occurrences: 2

Context: ...one deriving from "                 "transformers.PreTrainedTokenizerFast."             )          batch_outputs = self._ba...

[View in documentation](tokenization_markuplm.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...ble values are:                  - `'pt'`: Return PyTorch `torch.Tensor` objects.                 - `'np'`:...

[View in documentation](tokenization_markuplm.py_docs.md)

### `TensorType`

Occurrences: 9

Context: ...as re  from ...file_utils import PaddingStrategy, TensorType, add_end_docstrings from ...tokenization_utils im...

[View in documentation](tokenization_markuplm.py_docs.md)

### `TextInput`

Occurrences: 9

Context: ...ing,     EncodedInput,     PreTokenizedInput,     TextInput,     TextInputPair,     TruncationStrategy, ) fro...

[View in documentation](tokenization_markuplm.py_docs.md)

### `TextInputPair`

Occurrences: 3

Context: ...dInput,     PreTokenizedInput,     TextInput,     TextInputPair,     TruncationStrategy, ) from ...utils import l...

[View in documentation](tokenization_markuplm.py_docs.md)

### `TruncationStrategy`

Occurrences: 25

Context: ...nizedInput,     TextInput,     TextInputPair,     TruncationStrategy, ) from ...utils import logging   logger = loggin...

[View in documentation](tokenization_markuplm.py_docs.md)

### `ValueError`

Occurrences: 8

Context: ...  j = word.index(first, i)                 except ValueError:                     new_word.extend(word[i:])   ...

[View in documentation](tokenization_markuplm.py_docs.md)

### `__call__`

Occurrences: 2

Context: ..._ENCODE_PLUS_ADDITIONAL_KWARGS_DOCSTRING)     def __call__(         self,         text: Union[TextInput, Pre...

[View in documentation](tokenization_markuplm.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...   vocab_files_names = VOCAB_FILES_NAMES      def __init__(         self,         vocab_file,         merges...

[View in documentation](tokenization_markuplm.py_docs.md)

### `_batch_encode_plus`

Occurrences: 2

Context: ...         **kwargs,         )          return self._batch_encode_plus(             batch_text_or_text_pairs=batch_text_...

[View in documentation](tokenization_markuplm.py_docs.md)

### `_batch_prepare_for_model`

Occurrences: 2

Context: ...ast."             )          batch_outputs = self._batch_prepare_for_model(             batch_text_or_text_pairs=batch_text_...

[View in documentation](tokenization_markuplm.py_docs.md)

### `_convert_id_to_token`

Occurrences: 1

Context: ...token, self.encoder.get(self.unk_token))      def _convert_id_to_token(self, index):         """Converts an index (integ...

[View in documentation](tokenization_markuplm.py_docs.md)

### `_convert_token_to_id`

Occurrences: 1

Context: ...n).split(" "))         return bpe_tokens      def _convert_token_to_id(self, token):         """Converts a token (str) i...

[View in documentation](tokenization_markuplm.py_docs.md)

### `_encode_plus`

Occurrences: 2

Context: ...         **kwargs,         )          return self._encode_plus(             text=text,             xpaths=xpaths...

[View in documentation](tokenization_markuplm.py_docs.md)

### `_is_valid_text_input`

Occurrences: 2

Context: ...Input type checking for clearer error         def _is_valid_text_input(t):             if isinstance(t, str):           ...

[View in documentation](tokenization_markuplm.py_docs.md)

### `_pad`

Occurrences: 1

Context: ...           overflowing_labels,         )      def _pad(         self,         encoded_inputs: Union[dict...

[View in documentation](tokenization_markuplm.py_docs.md)

### `_tokenize`

Occurrences: 1

Context: ....cache[token] = word         return word      def _tokenize(self, text):         """Tokenize a string."""    ...

[View in documentation](tokenization_markuplm.py_docs.md)

### `add_end_docstrings`

Occurrences: 7

Context: ......file_utils import PaddingStrategy, TensorType, add_end_docstrings from ...tokenization_utils import AddedToken, Pre...

[View in documentation](tokenization_markuplm.py_docs.md)

### `add_prefix_space`

Occurrences: 10

Context: ...oken which the model will try to predict.         add_prefix_space (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](tokenization_markuplm.py_docs.md)

### `add_special_tokens`

Occurrences: 31

Context: ...US_ADDITIONAL_KWARGS_DOCSTRING = r"""             add_special_tokens (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](tokenization_markuplm.py_docs.md)

### `added_tokens_encoder`

Occurrences: 1

Context: ...b = self.encoder.copy()         vocab.update(self.added_tokens_encoder)         return vocab      def bpe(self, token): ...

[View in documentation](tokenization_markuplm.py_docs.md)

### `already_has_special_tokens`

Occurrences: 4

Context: ...st[int], token_ids_1: Optional[list[int]] = None, already_has_special_tokens: bool = False     ) -> list[int]:         """    ...

[View in documentation](tokenization_markuplm.py_docs.md)

### `attention_mask`

Occurrences: 9

Context: ...rn HTML strings into to token-level `input_ids`, `attention_mask`, `token_type_ids`, `xpath_tags_seq` and     `xpa...

[View in documentation](tokenization_markuplm.py_docs.md)

### `attribute`

Occurrences: 1

Context: ...           Default value is picked from the class attribute of the same name.             return_attention_ma...

[View in documentation](tokenization_markuplm.py_docs.md)

### `batch_encode_plus`

Occurrences: 2

Context: ...ol(text_pair is not None)             return self.batch_encode_plus(                 batch_text_or_text_pairs=batch_t...

[View in documentation](tokenization_markuplm.py_docs.md)

### `batch_ids_pairs`

Occurrences: 1

Context: ...or overflowing tokens.          Args:             batch_ids_pairs: list of tokenized input ids or input ids pairs  ...

[View in documentation](tokenization_markuplm.py_docs.md)

### `batch_outputs`

Occurrences: 13

Context: ....PreTrainedTokenizerFast."             )          batch_outputs = self._batch_prepare_for_model(             batc...

[View in documentation](tokenization_markuplm.py_docs.md)

### `batch_text_or_text_pair`

Occurrences: 4

Context: ...p(batch_text_or_text_pairs, xpaths)):             batch_text_or_text_pair, xpaths_example = example             outputs = s...

[View in documentation](tokenization_markuplm.py_docs.md)

### `batch_text_or_text_pairs`

Occurrences: 11

Context: ... {len(text_pair)}."                 )             batch_text_or_text_pairs = list(zip(text, text_pair)) if text_pair is not ...

[View in documentation](tokenization_markuplm.py_docs.md)

### `bos_token`

Occurrences: 8

Context: ....html#bytes.decode) for more information.         bos_token (`str`, *optional*, defaults to `"<s>"`):        ...

[View in documentation](tokenization_markuplm.py_docs.md)

### `bpe_merges`

Occurrences: 5

Context: ..., encoding="utf-8") as merges_handle:             bpe_merges = merges_handle.read().split("\n")[1:-1]         ...

[View in documentation](tokenization_markuplm.py_docs.md)

### `bpe_ranks`

Occurrences: 4

Context: ...ge.split()) for merge in bpe_merges]         self.bpe_ranks = dict(zip(bpe_merges, range(len(bpe_merges))))  ...

[View in documentation](tokenization_markuplm.py_docs.md)

### `bpe_token`

Occurrences: 2

Context: ...spaces in our case)             bpe_tokens.extend(bpe_token for bpe_token in self.bpe(token).split(" "))     ...

[View in documentation](tokenization_markuplm.py_docs.md)

### `bpe_tokens`

Occurrences: 5

Context: ..., text):         """Tokenize a string."""         bpe_tokens = []         for token in re.findall(self.pat, te...

[View in documentation](tokenization_markuplm.py_docs.md)

### `build_inputs_with_special_tokens`

Occurrences: 2

Context: ..." " + text         return (text, kwargs)      def build_inputs_with_special_tokens(         self, token_ids_0: list[int], token_ids_...

[View in documentation](tokenization_markuplm.py_docs.md)

### `build_xpath_subs_with_special_tokens`

Occurrences: 2

Context: ... xpath_tags_0 + pad + xpath_tags_1 + pad      def build_xpath_subs_with_special_tokens(         self, xpath_subs_0: list[int], xpath_sub...

[View in documentation](tokenization_markuplm.py_docs.md)

### `build_xpath_tags_with_special_tokens`

Occurrences: 2

Context: ... + token_ids_0 + sep + token_ids_1 + sep      def build_xpath_tags_with_special_tokens(         self, xpath_tags_0: list[int], xpath_tag...

[View in documentation](tokenization_markuplm.py_docs.md)

### `byte_decoder`

Occurrences: 2

Context: ...lf.byte_encoder = bytes_to_unicode()         self.byte_decoder = {v: k for k, v in self.byte_encoder.items()}   ...

[View in documentation](tokenization_markuplm.py_docs.md)

### `byte_encoder`

Occurrences: 3

Context: ...  # how to handle errors in decoding         self.byte_encoder = bytes_to_unicode()         self.byte_decoder = ...

[View in documentation](tokenization_markuplm.py_docs.md)

### `bytes_to_unicode`

Occurrences: 2

Context: ... Numpy `np.ndarray` objects. """   @lru_cache def bytes_to_unicode():     """     Returns list of utf-8 byte and a m...

[View in documentation](tokenization_markuplm.py_docs.md)

### `cls_token`

Occurrences: 9

Context: ...g of             sequence. The token used is the `cls_token`.              </Tip>          eos_token (`str`, ...

[View in documentation](tokenization_markuplm.py_docs.md)

### `cls_token_id`

Occurrences: 3

Context: ... if token_ids_1 is None:             return [self.cls_token_id] + token_ids_0 + [self.sep_token_id]         cls ...

[View in documentation](tokenization_markuplm.py_docs.md)

### `convert_tokens_to_ids`

Occurrences: 4

Context: ...       # Create ids + pair_ids         ids = self.convert_tokens_to_ids(tokens)         pair_ids = self.convert_tokens_to...

[View in documentation](tokenization_markuplm.py_docs.md)

### `convert_tokens_to_string`

Occurrences: 1

Context: ..."         return self.decoder.get(index)      def convert_tokens_to_string(self, tokens):         """Converts a sequence of ...

[View in documentation](tokenization_markuplm.py_docs.md)

### `create_token_type_ids_from_sequences`

Occurrences: 2

Context: ... [1, 1] + ([0] * len(token_ids_1)) + [1]      def create_token_type_ids_from_sequences(         self, token_ids_0: list[int], token_ids_...

[View in documentation](tokenization_markuplm.py_docs.md)

### `do_not_pad`

Occurrences: 1

Context: ...t is not provided.                 - `False` or `'do_not_pad'` (default): No padding (i.e., can output a batch...

[View in documentation](tokenization_markuplm.py_docs.md)

### `do_not_truncate`

Occurrences: 2

Context: ...airs) is provided.                 - `False` or `'do_not_truncate'` (default): No truncation (i.e., can output batc...

[View in documentation](tokenization_markuplm.py_docs.md)

### `encode`

Occurrences: 3

Context: ...lts to `True`):                 Whether or not to encode the sequences with the special tokens relative to...

[View in documentation](tokenization_markuplm.py_docs.md)

### `encode_plus`

Occurrences: 3

Context: ...          )         else:             return self.encode_plus(                 text=text,                 text_...

[View in documentation](tokenization_markuplm.py_docs.md)

### `encoded_inputs`

Occurrences: 63

Context: ...ue,         **kwargs,     ) -> list[int]:         encoded_inputs = self.encode_plus(             text=text,       ...

[View in documentation](tokenization_markuplm.py_docs.md)

### `ensure_ascii`

Occurrences: 1

Context: ...son.dumps(self.encoder, indent=2, sort_keys=True, ensure_ascii=False) + "\n")          # save merge_file        ...

[View in documentation](tokenization_markuplm.py_docs.md)

### `eos_token`

Occurrences: 8

Context: ... is the `cls_token`.              </Tip>          eos_token (`str`, *optional*, defaults to `"</s>"`):       ...

[View in documentation](tokenization_markuplm.py_docs.md)

### `error_msg`

Occurrences: 4

Context: ...kens_to_remove]             else:                 error_msg = (                     f"We need to remove {num_...

[View in documentation](tokenization_markuplm.py_docs.md)

### `file_utils`

Occurrences: 3

Context: ...port Optional, Union  import regex as re  from ...file_utils import PaddingStrategy, TensorType, add_end_docst...

[View in documentation](tokenization_markuplm.py_docs.md)

### `filename_prefix`

Occurrences: 5

Context: ...   def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> tuple[str]:         if ...

[View in documentation](tokenization_markuplm.py_docs.md)

### `functools`

Occurrences: 1

Context: ...lass for MarkupLM."""  import json import os from functools import lru_cache from typing import Optional, Uni...

[View in documentation](tokenization_markuplm.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...) from ...utils import logging   logger = logging.get_logger(__name__)  VOCAB_FILES_NAMES = {"vocab_file": "vo...

[View in documentation](tokenization_markuplm.py_docs.md)

### `get_pairs`

Occurrences: 3

Context: ...) for n in cs]     return dict(zip(bs, cs))   def get_pairs(word):     """     Return set of symbol pairs in ...

[View in documentation](tokenization_markuplm.py_docs.md)

### `get_special_tokens_mask`

Occurrences: 3

Context: ... xpath_subs_0 + pad + xpath_subs_1 + pad      def get_special_tokens_mask(         self, token_ids_0: list[int], token_ids_...

[View in documentation](tokenization_markuplm.py_docs.md)

### `get_vocab`

Occurrences: 1

Context: ...(self):         return len(self.encoder)      def get_vocab(self):         vocab = self.encoder.copy()       ...

[View in documentation](tokenization_markuplm.py_docs.md)

### `get_xpath_seq`

Occurrences: 4

Context: ...first_subword = only_label_first_subword      def get_xpath_seq(self, xpath):         """         Given the xpath...

[View in documentation](tokenization_markuplm.py_docs.md)

### `input_ids`

Occurrences: 5

Context: ...sed to     turn HTML strings into to token-level `input_ids`, `attention_mask`, `token_type_ids`, `xpath_tags...

[View in documentation](tokenization_markuplm.py_docs.md)

### `is_batched`

Occurrences: 4

Context: ... )          if text_pair is not None:             is_batched = isinstance(text, (list, tuple))         else:  ...

[View in documentation](tokenization_markuplm.py_docs.md)

### `is_pair`

Occurrences: 12

Context: ...)) if text_pair is not None else text             is_pair = bool(text_pair is not None)             return ...

[View in documentation](tokenization_markuplm.py_docs.md)

### `is_split_into_words`

Occurrences: 2

Context: ...ile      def prepare_for_tokenization(self, text, is_split_into_words=False, **kwargs):         add_prefix_space = kwar...

[View in documentation](tokenization_markuplm.py_docs.md)

### `json`

Occurrences: 5

Context: ...e. """Tokenization class for MarkupLM."""  import json import os from functools import lru_cache from ty...

[View in documentation](tokenization_markuplm.py_docs.md)

### `len_ids`

Occurrences: 2

Context: ...        pair = bool(pair_ids is not None)         len_ids = len(ids)         len_pair_ids = len(pair_ids) i...

[View in documentation](tokenization_markuplm.py_docs.md)

### `len_pair_ids`

Occurrences: 2

Context: ...s is not None)         len_ids = len(ids)         len_pair_ids = len(pair_ids) if pair else 0         total_len ...

[View in documentation](tokenization_markuplm.py_docs.md)

### `logging`

Occurrences: 2

Context: ...r,     TruncationStrategy, ) from ...utils import logging   logger = logging.get_logger(__name__)  VOCAB_FI...

[View in documentation](tokenization_markuplm.py_docs.md)

### `longest_first`

Occurrences: 9

Context: ... following values:                  - `True` or `'longest_first'`: Truncate to a maximum length specified with th...

[View in documentation](tokenization_markuplm.py_docs.md)

### `lru_cache`

Occurrences: 2

Context: ...."""  import json import os from functools import lru_cache from typing import Optional, Union  import regex ...

[View in documentation](tokenization_markuplm.py_docs.md)

### `mask_token`

Occurrences: 8

Context: ... batching sequences of different lengths.         mask_token (`str`, *optional*, defaults to `"<mask>"`):     ...

[View in documentation](tokenization_markuplm.py_docs.md)

### `max_depth`

Occurrences: 11

Context: ..."<mask>",         add_prefix_space=False,         max_depth=50,         max_width=1000,         pad_width=100...

[View in documentation](tokenization_markuplm.py_docs.md)

### `max_length`

Occurrences: 61

Context: ...       sequence if provided).                 - `'max_length'`: Pad to a maximum length specified with the arg...

[View in documentation](tokenization_markuplm.py_docs.md)

### `max_width`

Occurrences: 6

Context: ...prefix_space=False,         max_depth=50,         max_width=1000,         pad_width=1001,         pad_token_l...

[View in documentation](tokenization_markuplm.py_docs.md)

### `merge_file`

Occurrences: 5

Context: ...VOCAB_FILES_NAMES["vocab_file"]         )         merge_file = os.path.join(             save_directory, (file...

[View in documentation](tokenization_markuplm.py_docs.md)

### `merges_file`

Occurrences: 7

Context: ...VOCAB_FILES_NAMES = {"vocab_file": "vocab.json", "merges_file": "merges.txt", "tokenizer_file": "tokenizer.json...

[View in documentation](tokenization_markuplm.py_docs.md)

### `merges_handle`

Occurrences: 2

Context: ...      with open(merges_file, encoding="utf-8") as merges_handle:             bpe_merges = merges_handle.read().sp...

[View in documentation](tokenization_markuplm.py_docs.md)

### `model`

Occurrences: 24

Context: ...quences with the special tokens relative to their model.             padding (`bool`, `str` or [`~file_ut...

[View in documentation](tokenization_markuplm.py_docs.md)

### `model_input_names`

Occurrences: 6

Context: ... return_token_type_ids = "token_type_ids" in self.model_input_names         if return_attention_mask is None:        ...

[View in documentation](tokenization_markuplm.py_docs.md)

### `multiple`

Occurrences: 3

Context: ...                If set will pad the sequence to a multiple of the provided value. This is especially useful ...

[View in documentation](tokenization_markuplm.py_docs.md)

### `name_subs`

Occurrences: 4

Context: ...nit.strip():                 continue             name_subs = unit.strip().split("[")             tag_name = ...

[View in documentation](tokenization_markuplm.py_docs.md)

### `needs_to_be_padded`

Occurrences: 2

Context: ...o_multiple_of) + 1) * pad_to_multiple_of          needs_to_be_padded = padding_strategy != PaddingStrategy.DO_NOT_PAD ...

[View in documentation](tokenization_markuplm.py_docs.md)

### `new_word`

Occurrences: 8

Context: ...ak             first, second = bigram             new_word = []             i = 0             while i < len(...

[View in documentation](tokenization_markuplm.py_docs.md)

### `node_labels`

Occurrences: 29

Context: ...st[int]], list[list[list[int]]]]] = None,         node_labels: Optional[Union[list[int], list[list[int]]]] = No...

[View in documentation](tokenization_markuplm.py_docs.md)

### `nodes_example`

Occurrences: 2

Context: ... for an equal amount of examples"             for nodes_example, xpaths_example in zip(nodes, xpaths):           ...

[View in documentation](tokenization_markuplm.py_docs.md)

### `num_special_tokens_to_add`

Occurrences: 1

Context: ...       total_len = len_ids + len_pair_ids + (self.num_special_tokens_to_add(pair=pair) if add_special_tokens else 0)         ...

[View in documentation](tokenization_markuplm.py_docs.md)

### `num_tokens_to_remove`

Occurrences: 18

Context: ...q,                 labels=labels,                 num_tokens_to_remove=total_len - max_length,                 truncatio...

[View in documentation](tokenization_markuplm.py_docs.md)

### `num_truncated_tokens`

Occurrences: 1

Context: ... = overflowing_labels             encoded_inputs["num_truncated_tokens"] = total_len - max_length          # Add special...

[View in documentation](tokenization_markuplm.py_docs.md)

### `only_first`

Occurrences: 4

Context: ... batch of pairs) is provided.                 - `'only_first'`: Truncate to a maximum length specified with th...

[View in documentation](tokenization_markuplm.py_docs.md)

### `only_label_first_subword`

Occurrences: 6

Context: ...width=1001,         pad_token_label=-100,         only_label_first_subword=True,         **kwargs,     ):         bos_token ...

[View in documentation](tokenization_markuplm.py_docs.md)

### `only_second`

Occurrences: 4

Context: ... batch of pairs) is provided.                 - `'only_second'`: Truncate to a maximum length specified with th...

[View in documentation](tokenization_markuplm.py_docs.md)

### `overflowing_labels`

Occurrences: 6

Context: ...]         overflowing_xpath_subs_seq = []         overflowing_labels = []         if truncation_strategy != Truncation...

[View in documentation](tokenization_markuplm.py_docs.md)

### `overflowing_tokens`

Occurrences: 8

Context: ... # Truncation: Handle max sequence length         overflowing_tokens = []         overflowing_xpath_tags_seq = []     ...

[View in documentation](tokenization_markuplm.py_docs.md)

### `overflowing_xpath_subs_seq`

Occurrences: 8

Context: ...]         overflowing_xpath_tags_seq = []         overflowing_xpath_subs_seq = []         overflowing_labels = []         if t...

[View in documentation](tokenization_markuplm.py_docs.md)

### `overflowing_xpath_tags_seq`

Occurrences: 8

Context: ...ce length         overflowing_tokens = []         overflowing_xpath_tags_seq = []         overflowing_xpath_subs_seq = []     ...

[View in documentation](tokenization_markuplm.py_docs.md)

### `pad_tag_id`

Occurrences: 3

Context: ...elf.unk_tag_id = len(self.tags_dict)         self.pad_tag_id = self.unk_tag_id + 1         self.pad_xpath_tags...

[View in documentation](tokenization_markuplm.py_docs.md)

### `pad_to_max_length`

Occurrences: 3

Context: ...ackward compatibility for 'truncation_strategy', 'pad_to_max_length'         padding_strategy, truncation_strategy, m...

[View in documentation](tokenization_markuplm.py_docs.md)

### `pad_to_multiple_of`

Occurrences: 40

Context: ...nes the number of overlapping tokens.             pad_to_multiple_of (`int`, *optional*):                 If set will ...

[View in documentation](tokenization_markuplm.py_docs.md)

### `pad_token`

Occurrences: 8

Context: ...set to be this             token instead.         pad_token (`str`, *optional*, defaults to `"<pad>"`):      ...

[View in documentation](tokenization_markuplm.py_docs.md)

### `pad_token_id`

Occurrences: 2

Context: ...lf.model_input_names[0]] = required_input + [self.pad_token_id] * difference             elif padding_side == "l...

[View in documentation](tokenization_markuplm.py_docs.md)

### `pad_token_label`

Occurrences: 10

Context: ...  max_width=1000,         pad_width=1001,         pad_token_label=-100,         only_label_first_subword=True,     ...

[View in documentation](tokenization_markuplm.py_docs.md)

### `pad_token_type_id`

Occurrences: 2

Context: ...         encoded_inputs["token_type_ids"] + [self.pad_token_type_id] * difference                     )              ...

[View in documentation](tokenization_markuplm.py_docs.md)

### `pad_width`

Occurrences: 7

Context: ...    max_depth=50,         max_width=1000,         pad_width=1001,         pad_token_label=-100,         only_...

[View in documentation](tokenization_markuplm.py_docs.md)

### `pad_xpath_subs_seq`

Occurrences: 5

Context: ...= [self.pad_tag_id] * self.max_depth         self.pad_xpath_subs_seq = [self.pad_width] * self.max_depth          supe...

[View in documentation](tokenization_markuplm.py_docs.md)

### `pad_xpath_tags_seq`

Occurrences: 5

Context: ...elf.pad_tag_id = self.unk_tag_id + 1         self.pad_xpath_tags_seq = [self.pad_tag_id] * self.max_depth         self...

[View in documentation](tokenization_markuplm.py_docs.md)

### `padding_side`

Occurrences: 37

Context: ...pad_to_multiple_of: Optional[int] = None,         padding_side: Optional[str] = None,         return_tensors: Op...

[View in documentation](tokenization_markuplm.py_docs.md)

### `padding_strategy`

Occurrences: 20

Context: ...truncation_strategy', 'pad_to_max_length'         padding_strategy, truncation_strategy, max_length, kwargs = self._...

[View in documentation](tokenization_markuplm.py_docs.md)

### `pair_ids`

Occurrences: 30

Context: ...list] * len(word_tokens))          # Create ids + pair_ids         ids = self.convert_tokens_to_ids(tokens) ...

[View in documentation](tokenization_markuplm.py_docs.md)

### `pair_tokens`

Occurrences: 4

Context: ... **kwargs,         )          tokens = []         pair_tokens = []         xpath_tags_seq = []         xpath_su...

[View in documentation](tokenization_markuplm.py_docs.md)

### `pair_xpath_subs_seq`

Occurrences: 16

Context: ...seq = []         pair_xpath_tags_seq = []         pair_xpath_subs_seq = []         labels = []          if text_pair is...

[View in documentation](tokenization_markuplm.py_docs.md)

### `pair_xpath_tags_seq`

Occurrences: 16

Context: ...tags_seq = []         xpath_subs_seq = []         pair_xpath_tags_seq = []         pair_xpath_subs_seq = []         lab...

[View in documentation](tokenization_markuplm.py_docs.md)

### `prepare_for_model`

Occurrences: 4

Context: ...dding         special tokens using the tokenizer `prepare_for_model` method.             token_ids_0 (`list[int]`):  ...

[View in documentation](tokenization_markuplm.py_docs.md)

### `prepare_for_tokenization`

Occurrences: 1

Context: ...1          return vocab_file, merge_file      def prepare_for_tokenization(self, text, is_split_into_words=False, **kwargs):...

[View in documentation](tokenization_markuplm.py_docs.md)

### `prepend_batch_axis`

Occurrences: 5

Context: ...whole batch to tensors at the end                 prepend_batch_axis=False,                 verbose=verbose,          ...

[View in documentation](tokenization_markuplm.py_docs.md)

### `prev_char`

Occurrences: 3

Context: ...ength     strings).     """     pairs = set()     prev_char = word[0]     for char in word[1:]:         pairs...

[View in documentation](tokenization_markuplm.py_docs.md)

### `regex`

Occurrences: 1

Context: ..._cache from typing import Optional, Union  import regex as re  from ...file_utils import PaddingStrategy,...

[View in documentation](tokenization_markuplm.py_docs.md)

### `required_input`

Occurrences: 7

Context: ...ttention_mask" in self.model_input_names          required_input = encoded_inputs[self.model_input_names[0]]      ...

[View in documentation](tokenization_markuplm.py_docs.md)

### `return_attention_mask`

Occurrences: 37

Context: ...rn_token_type_ids: Optional[bool] = None,         return_attention_mask: Optional[bool] = None,         return_overflowin...

[View in documentation](tokenization_markuplm.py_docs.md)

### `return_length`

Occurrences: 25

Context: ...    return_offsets_mapping: bool = False,         return_length: bool = False,         verbose: bool = True,     ...

[View in documentation](tokenization_markuplm.py_docs.md)

### `return_offset_mapping`

Occurrences: 2

Context: ...      raise NotImplementedError(                 "return_offset_mapping is not available when using Python tokenizers. " ...

[View in documentation](tokenization_markuplm.py_docs.md)

### `return_offsets_mapping`

Occurrences: 19

Context: ...return_special_tokens_mask: bool = False,         return_offsets_mapping: bool = False,         return_length: bool = Fals...

[View in documentation](tokenization_markuplm.py_docs.md)

### `return_overflowing_tokens`

Occurrences: 27

Context: ...overflowing tokens returned when                 `return_overflowing_tokens=True` will contain some tokens from the end of th...

[View in documentation](tokenization_markuplm.py_docs.md)

### `return_special_tokens_mask`

Occurrences: 25

Context: ... return_overflowing_tokens: bool = False,         return_special_tokens_mask: bool = False,         return_offsets_mapping: bo...

[View in documentation](tokenization_markuplm.py_docs.md)

### `return_tensors`

Occurrences: 26

Context: ... compute capability `>= 7.5` (Volta).             return_tensors (`str` or [`~file_utils.TensorType`], *optional*)...

[View in documentation](tokenization_markuplm.py_docs.md)

### `return_token_type_ids`

Occurrences: 29

Context: ... Optional[Union[str, TensorType]] = None,         return_token_type_ids: Optional[bool] = None,         return_attention_...

[View in documentation](tokenization_markuplm.py_docs.md)

### `save_directory`

Occurrences: 5

Context: ...       return text      def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> t...

[View in documentation](tokenization_markuplm.py_docs.md)

### `save_vocabulary`

Occurrences: 1

Context: ... errors=self.errors)         return text      def save_vocabulary(self, save_directory: str, filename_prefix: Optio...

[View in documentation](tokenization_markuplm.py_docs.md)

### `sep_token`

Occurrences: 9

Context: ...d of sequence.             The token used is the `sep_token`.              </Tip>          sep_token (`str`, ...

[View in documentation](tokenization_markuplm.py_docs.md)

### `sep_token_id`

Occurrences: 3

Context: ... return [self.cls_token_id] + token_ids_0 + [self.sep_token_id]         cls = [self.cls_token_id]         sep = ...

[View in documentation](tokenization_markuplm.py_docs.md)

### `sort_keys`

Occurrences: 1

Context: ...       f.write(json.dumps(self.encoder, indent=2, sort_keys=True, ensure_ascii=False) + "\n")          # save...

[View in documentation](tokenization_markuplm.py_docs.md)

### `special_tokens_mask`

Occurrences: 8

Context: ...d_special_tokens:                 encoded_inputs["special_tokens_mask"] = self.get_special_tokens_mask(ids, pair_ids)  ...

[View in documentation](tokenization_markuplm.py_docs.md)

### `tag_name`

Occurrences: 2

Context: ...  name_subs = unit.strip().split("[")             tag_name = name_subs[0]             sub = 0 if len(name_su...

[View in documentation](tokenization_markuplm.py_docs.md)

### `tags_dict`

Occurrences: 7

Context: ...         vocab_file,         merges_file,         tags_dict,         errors="replace",         bos_token="<s>...

[View in documentation](tokenization_markuplm.py_docs.md)

### `tensor_type`

Occurrences: 2

Context: ...     batch_outputs = BatchEncoding(batch_outputs, tensor_type=return_tensors)          return batch_outputs    ...

[View in documentation](tokenization_markuplm.py_docs.md)

### `text_pair`

Occurrences: 34

Context: ...ist[TextInput], list[PreTokenizedInput]],         text_pair: Optional[Union[PreTokenizedInput, list[PreTokeni...

[View in documentation](tokenization_markuplm.py_docs.md)

### `token_index`

Occurrences: 3

Context: ...te("#version: 0.2\n")             for bpe_tokens, token_index in sorted(self.bpe_ranks.items(), key=lambda kv: ...

[View in documentation](tokenization_markuplm.py_docs.md)

### `token_type_ids`

Occurrences: 13

Context: ...to to token-level `input_ids`, `attention_mask`, `token_type_ids`, `xpath_tags_seq` and     `xpath_tags_seq`. This...

[View in documentation](tokenization_markuplm.py_docs.md)

### `tokenization_utils`

Occurrences: 1

Context: ...gStrategy, TensorType, add_end_docstrings from ...tokenization_utils import AddedToken, PreTrainedTokenizer from ...to...

[View in documentation](tokenization_markuplm.py_docs.md)

### `tokenization_utils_base`

Occurrences: 3

Context: ...ls import AddedToken, PreTrainedTokenizer from ...tokenization_utils_base import (     ENCODE_KWARGS_DOCSTRING,     BatchEn...

[View in documentation](tokenization_markuplm.py_docs.md)

### `tokenizer_file`

Occurrences: 1

Context: ...ile": "vocab.json", "merges_file": "merges.txt", "tokenizer_file": "tokenizer.json"}   MARKUPLM_ENCODE_PLUS_ADDITI...

[View in documentation](tokenization_markuplm.py_docs.md)

### `total_len`

Occurrences: 4

Context: ...n_pair_ids = len(pair_ids) if pair else 0         total_len = len_ids + len_pair_ids + (self.num_special_toke...

[View in documentation](tokenization_markuplm.py_docs.md)

### `truncate_sequences`

Occurrences: 2

Context: ...         overflowing_labels,             ) = self.truncate_sequences(                 ids,                 xpath_tags_...

[View in documentation](tokenization_markuplm.py_docs.md)

### `truncation_strategy`

Occurrences: 34

Context: ...chEncoding:         # Backward compatibility for 'truncation_strategy', 'pad_to_max_length'         padding_strategy, t...

[View in documentation](tokenization_markuplm.py_docs.md)

### `typing`

Occurrences: 1

Context: ...on import os from functools import lru_cache from typing import Optional, Union  import regex as re  from ...

[View in documentation](tokenization_markuplm.py_docs.md)

### `unk_tag_id`

Occurrences: 3

Context: ...h         self.pad_width = pad_width         self.unk_tag_id = len(self.tags_dict)         self.pad_tag_id = s...

[View in documentation](tokenization_markuplm.py_docs.md)

### `unk_token`

Occurrences: 9

Context: ... sequence when built with special tokens.         unk_token (`str`, *optional*, defaults to `"<unk>"`):      ...

[View in documentation](tokenization_markuplm.py_docs.md)

### `vocab_file`

Occurrences: 11

Context: ...gging.get_logger(__name__)  VOCAB_FILES_NAMES = {"vocab_file": "vocab.json", "merges_file": "merges.txt", "tok...

[View in documentation](tokenization_markuplm.py_docs.md)

### `vocab_files_names`

Occurrences: 1

Context: ...ng of words by the preceding space).     """      vocab_files_names = VOCAB_FILES_NAMES      def __init__(         se...

[View in documentation](tokenization_markuplm.py_docs.md)

### `vocab_handle`

Occurrences: 2

Context: ...       with open(vocab_file, encoding="utf-8") as vocab_handle:             self.encoder = json.load(vocab_handl...

[View in documentation](tokenization_markuplm.py_docs.md)

### `vocab_size`

Occurrences: 1

Context: ...tags_list, xpath_subs_list      @property     def vocab_size(self):         return len(self.encoder)      def ...

[View in documentation](tokenization_markuplm.py_docs.md)

### `window_len`

Occurrences: 8

Context: ... len(ids) > num_tokens_to_remove:                 window_len = min(len(ids), stride + num_tokens_to_remove)   ...

[View in documentation](tokenization_markuplm.py_docs.md)

### `word_tokens`

Occurrences: 14

Context: ...                     continue                     word_tokens = self.tokenize(word)                     tokens....

[View in documentation](tokenization_markuplm.py_docs.md)

### `xpath_subs_ids`

Occurrences: 3

Context: ...(xpath_tags_seq, pair_xpath_tags_seq)             xpath_subs_ids = self.build_xpath_subs_with_special_tokens(xpath...

[View in documentation](tokenization_markuplm.py_docs.md)

### `xpath_subs_list`

Occurrences: 13

Context: ...         """         xpath_tags_list = []         xpath_subs_list = []          xpath_units = xpath.split("/")     ...

[View in documentation](tokenization_markuplm.py_docs.md)

### `xpath_subs_seq`

Occurrences: 27

Context: ...are turned into token-level `xpath_tags_seq` and `xpath_subs_seq`. If provided, node-level         `node_labels` a...

[View in documentation](tokenization_markuplm.py_docs.md)

### `xpath_tags_ids`

Occurrences: 3

Context: ...ype_ids_from_sequences(ids, pair_ids)             xpath_tags_ids = self.build_xpath_tags_with_special_tokens(xpath...

[View in documentation](tokenization_markuplm.py_docs.md)

### `xpath_tags_list`

Occurrences: 13

Context: ...aking into account max depth.         """         xpath_tags_list = []         xpath_subs_list = []          xpath_...

[View in documentation](tokenization_markuplm.py_docs.md)

### `xpath_tags_seq`

Occurrences: 29

Context: ...`input_ids`, `attention_mask`, `token_type_ids`, `xpath_tags_seq` and     `xpath_tags_seq`. This tokenizer inherit...

[View in documentation](tokenization_markuplm.py_docs.md)

### `xpath_units`

Occurrences: 2

Context: ...s_list = []         xpath_subs_list = []          xpath_units = xpath.split("/")         for unit in xpath_unit...

[View in documentation](tokenization_markuplm.py_docs.md)

### `xpaths_example`

Occurrences: 4

Context: ...mount of examples"             for nodes_example, xpaths_example in zip(nodes, xpaths):                 assert len...

[View in documentation](tokenization_markuplm.py_docs.md)

