# Keywords: tokenization_utils_fast.py

**File**: `src/transformers/tokenization_utils_fast.py`
**Keywords extracted**: 217

---

## Keyword Index

### `AddedToken`

Occurrences: 10

Context: ...s_base import (     INIT_TOKENIZER_DOCSTRING,     AddedToken,     BatchEncoding,     PreTokenizedInput,     Pr...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `BaseTokenizer`

Occurrences: 1

Context: ...:         """         `tokenizers.implementations.BaseTokenizer`: The Rust tokenizer used as a backend.         "...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `BatchEncoding`

Occurrences: 5

Context: ...    INIT_TOKENIZER_DOCSTRING,     AddedToken,     BatchEncoding,     PreTokenizedInput,     PreTokenizedInputPair...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `BpeTrainer`

Occurrences: 2

Context: ...er as DecoderFast from tokenizers.trainers import BpeTrainer, UnigramTrainer, WordLevelTrainer, WordPieceTrain...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `ByteLevel`

Occurrences: 3

Context: ...      tokenizer_json["pre_tokenizer"]["type"] == "ByteLevel"                 or tokenizer_json["pre_tokenizer...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `Decoder`

Occurrences: 2

Context: ... as TokenizerFast from tokenizers.decoders import Decoder as DecoderFast from tokenizers.trainers import Bp...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `DecoderFast`

Occurrences: 2

Context: ...erFast from tokenizers.decoders import Decoder as DecoderFast from tokenizers.trainers import BpeTrainer, Unigr...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `Encoding`

Occurrences: 1

Context: ...ers as pre_tokenizers_fast from tokenizers import Encoding as EncodingFast from tokenizers import Tokenizer ...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `EncodingFast`

Occurrences: 4

Context: ...okenizers_fast from tokenizers import Encoding as EncodingFast from tokenizers import Tokenizer as TokenizerFast...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `HuggingFace`

Occurrences: 6

Context: ...# Copyright 2020 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `Iterable`

Occurrences: 4

Context: ...ns import defaultdict from collections.abc import Iterable from typing import Any, Optional, Union  import t...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `PaddingStrategy`

Occurrences: 9

Context: ...air,     TruncationStrategy, ) from .utils import PaddingStrategy, add_end_docstrings, logging   logger = logging.g...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `PathLike`

Occurrences: 1

Context: ...      self,         save_directory: Union[str, os.PathLike],         file_names: tuple[str, ...],         le...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `PreTokenizedInput`

Occurrences: 4

Context: ...DOCSTRING,     AddedToken,     BatchEncoding,     PreTokenizedInput,     PreTokenizedInputPair,     PreTrainedTokeniz...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `PreTokenizedInputPair`

Occurrences: 2

Context: ...en,     BatchEncoding,     PreTokenizedInput,     PreTokenizedInputPair,     PreTrainedTokenizerBase,     SpecialTokensMi...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 2

Context: ...d_gguf_checkpoint from .tokenization_utils import PreTrainedTokenizer from .tokenization_utils_base import (     INIT_T...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `PreTrainedTokenizerBase`

Occurrences: 3

Context: ...PreTokenizedInput,     PreTokenizedInputPair,     PreTrainedTokenizerBase,     SpecialTokensMixin,     TextInput,     TextI...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `PreTrainedTokenizerFast`

Occurrences: 2

Context: ...dd_end_docstrings(INIT_TOKENIZER_DOCSTRING) class PreTrainedTokenizerFast(PreTrainedTokenizerBase):     """     Base class ...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `SpecialTokensMixin`

Occurrences: 2

Context: ...enizedInputPair,     PreTrainedTokenizerBase,     SpecialTokensMixin,     TextInput,     TextInputPair,     Truncation...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `TextInput`

Occurrences: 4

Context: ...TrainedTokenizerBase,     SpecialTokensMixin,     TextInput,     TextInputPair,     TruncationStrategy, ) fro...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `TextInputPair`

Occurrences: 2

Context: ...rBase,     SpecialTokensMixin,     TextInput,     TextInputPair,     TruncationStrategy, ) from .utils import Pad...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `Tokenizer`

Occurrences: 4

Context: ...t Encoding as EncodingFast from tokenizers import Tokenizer as TokenizerFast from tokenizers.decoders import ...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `TokenizerFast`

Occurrences: 5

Context: ... EncodingFast from tokenizers import Tokenizer as TokenizerFast from tokenizers.decoders import Decoder as Decode...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `TruncationStrategy`

Occurrences: 8

Context: ...okensMixin,     TextInput,     TextInputPair,     TruncationStrategy, ) from .utils import PaddingStrategy, add_end_do...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `TypeError`

Occurrences: 1

Context: ..._or_text_pairs, (tuple, list)):             raise TypeError(                 f"batch_text_or_text_pairs has t...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `UnigramTrainer`

Occurrences: 2

Context: ...rFast from tokenizers.trainers import BpeTrainer, UnigramTrainer, WordLevelTrainer, WordPieceTrainer  from .conver...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `ValueError`

Occurrences: 6

Context: ...f.slow_tokenizer_class is None:             raise ValueError(                 "Cannot instantiate this tokeniz...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `WordLevel`

Occurrences: 3

Context: ...: BpeTrainer,     "Unigram": UnigramTrainer,     "WordLevel": WordLevelTrainer,     "WordPiece": WordPieceTra...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `WordLevelTrainer`

Occurrences: 2

Context: ...izers.trainers import BpeTrainer, UnigramTrainer, WordLevelTrainer, WordPieceTrainer  from .convert_slow_tokenizer i...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `WordPiece`

Occurrences: 3

Context: ...mTrainer,     "WordLevel": WordLevelTrainer,     "WordPiece": WordPieceTrainer, }  VOCAB_FILES_NAMES = {"toke...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `WordPieceTrainer`

Occurrences: 2

Context: ...ort BpeTrainer, UnigramTrainer, WordLevelTrainer, WordPieceTrainer  from .convert_slow_tokenizer import convert_slow...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `__bool__`

Occurrences: 1

Context: ...oder.items(), key=lambda item: item[0])}      def __bool__(self) -> bool:         """         Returns True, ...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...tional[type[PreTrainedTokenizer]] = None      def __init__(self, *args, **kwargs):         tokenizer_object ...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `__len__`

Occurrences: 1

Context: ...gotchas.         """         return True      def __len__(self) -> int:         """         Size of the ful...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `_add_tokens`

Occurrences: 1

Context: ... self._tokenizer.id_to_token(int(index))      def _add_tokens(self, new_tokens: list[Union[str, AddedToken]], s...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `_batch_encode_plus`

Occurrences: 2

Context: ...self._tokenizer.enable_padding(**target)      def _batch_encode_plus(         self,         batch_text_or_text_pairs: ...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `_convert_encoding`

Occurrences: 2

Context: ..."         return self._tokenizer.decoder      def _convert_encoding(         self,         encoding: EncodingFast,   ...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `_convert_id_to_token`

Occurrences: 1

Context: ...n self.unk_token_id         return index      def _convert_id_to_token(self, index: int) -> Optional[str]:         retur...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `_convert_token_to_id_with_added_voc`

Occurrences: 3

Context: ... isinstance(tokens, str):             return self._convert_token_to_id_with_added_voc(tokens)          return [self._convert_token_to_i...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `_decode`

Occurrences: 1

Context: ...         else " ".join(tokens)         )      def _decode(         self,         token_ids: Union[int, list...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `_encode_plus`

Occurrences: 1

Context: ...d_encodings, tensor_type=return_tensors)      def _encode_plus(         self,         text: Union[TextInput, Pre...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `_save_pretrained`

Occurrences: 1

Context: ...xt         else:             return text      def _save_pretrained(         self,         save_directory: Union[str,...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `add_end_docstrings`

Occurrences: 2

Context: ...onStrategy, ) from .utils import PaddingStrategy, add_end_docstrings, logging   logger = logging.get_logger(__name__) ...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `add_prefix_space`

Occurrences: 8

Context: ...args.pop("added_tokens_decoder", {})         self.add_prefix_space = kwargs.get("add_prefix_space", False)          ...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `add_special_tokens`

Occurrences: 10

Context: ...pecial_tokens:             return self._tokenizer.add_special_tokens(new_tokens)          return self._tokenizer.add_t...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `add_tokens`

Occurrences: 2

Context: ...oken)             if tokens:                 self.add_tokens(tokens)          try:             pre_tok_state =...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `added_token`

Occurrences: 7

Context: ...pecified.         special_tokens = []         for added_token in added_tokens:             special = added_toke...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `added_tokens`

Occurrences: 4

Context: ...dditional added tokens files ADDED_TOKENS_FILE = "added_tokens.json"  INIT_TOKENIZER_DOCSTRING += """         to...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `added_tokens_decoder`

Occurrences: 7

Context: ...rom_slow = kwargs.pop("from_slow", False)         added_tokens_decoder = kwargs.pop("added_tokens_decoder", {})         ...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `added_tokens_decoder_hash`

Occurrences: 2

Context: ...ecial_tokens = self.split_special_tokens          added_tokens_decoder_hash = {hash(repr(token)) for token in self.added_toke...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `added_tokens_encoder`

Occurrences: 3

Context: ...ecoder_hash         ]         encoder = list(self.added_tokens_encoder.keys()) + [str(token) for token in tokens_to_add]...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `added_tokens_file`

Occurrences: 3

Context: ...ormat is False          if save_slow:             added_tokens_file = os.path.join(                 save_directory, (...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `added_vocab`

Occurrences: 3

Context: ... # make sure to be forward compatible             added_vocab = {tok: index for tok, index in self.added_tokens...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `additional_kwargs`

Occurrences: 3

Context: ...m["tokenizer_config"]             fast_tokenizer, additional_kwargs = convert_gguf_tokenizer(architecture, tokenizer_...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `additional_special_tokens`

Occurrences: 9

Context: ..._file = kwargs.get("vocab_file")             self.additional_special_tokens = kwargs.get("additional_special_tokens", [])    ...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `all_special_ids`

Occurrences: 2

Context: ..._to_token(ids)         tokens = []         # self.all_special_ids is an @property which may be slow, so only comput...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `all_special_tokens`

Occurrences: 1

Context: ...    tokens = []             special_tokens = self.all_special_tokens             for token in tokens_to_add:          ...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `all_special_tokens_extended`

Occurrences: 1

Context: ...s_to_add += [             token for token in self.all_special_tokens_extended if token not in encoder and token not in tokens_t...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `also`

Occurrences: 1

Context: ... adding tokens to the vocabulary.      This class also contains the added tokens in a unified way on top...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `attention_mask`

Occurrences: 3

Context: ...ask is None:             return_attention_mask = "attention_mask" in self.model_input_names          if return_ove...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `attribute`

Occurrences: 2

Context: ...or which we need to update the `add_prefix_space` attribute.             pass      @property     def is_fast(...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `backend_tokenizer`

Occurrences: 6

Context: ... try:             pre_tok_state = json.loads(self.backend_tokenizer.pre_tokenizer.__getstate__())             if pre_...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `batch_text_or_text_pairs`

Occurrences: 5

Context: ...    def _batch_encode_plus(         self,         batch_text_or_text_pairs: Union[             list[TextInput], list[TextInp...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `batched_input`

Occurrences: 2

Context: ...        **kwargs,     ) -> BatchEncoding:         batched_input = [(text, text_pair)] if text_pair else [text]   ...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `batched_output`

Occurrences: 6

Context: ...ext, text_pair)] if text_pair else [text]         batched_output = self._batch_encode_plus(             batched_in...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `can_save_slow_tokenizer`

Occurrences: 2

Context: ... bool:         return True      @property     def can_save_slow_tokenizer(self) -> bool:         """         `bool`: Whethe...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `clean_text`

Occurrences: 2

Context: ...     if clean_up_tokenization_spaces:             clean_text = self.clean_up_tokenization(text)             re...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `clean_up_tokenization`

Occurrences: 1

Context: ...okenization_spaces:             clean_text = self.clean_up_tokenization(text)             return clean_text         else:...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `clean_up_tokenization_spaces`

Occurrences: 6

Context: ...       skip_special_tokens: bool = False,         clean_up_tokenization_spaces: Optional[bool] = None,         **kwargs,     ) -...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `collections`

Occurrences: 2

Context: ...ls.py """  import copy import json import os from collections import defaultdict from collections.abc import It...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...mport os from collections import defaultdict from collections.abc import Iterable from typing import Any, Optional,...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `continuing_subword_prefix`

Occurrences: 4

Context: ...r_json["model"]["type"] == "BPE"             and "continuing_subword_prefix" not in kwargs             and tokenizer_json["mo...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `convert_gguf_tokenizer`

Occurrences: 2

Context: ...ert_slow_tokenizer from .integrations.ggml import convert_gguf_tokenizer from .modeling_gguf_pytorch_utils import load_ggu...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `convert_ids_to_tokens`

Occurrences: 1

Context: ...okenizer.num_special_tokens_to_add(pair)      def convert_ids_to_tokens(         self, ids: Union[int, list[int]], skip_s...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `convert_slow_tokenizer`

Occurrences: 5

Context: ...rainer, WordLevelTrainer, WordPieceTrainer  from .convert_slow_tokenizer import convert_slow_tokenizer from .integrations....

[View in documentation](tokenization_utils_fast.py_docs.md)

### `convert_tokens_to_ids`

Occurrences: 1

Context: ...         return encoding_dict, encodings      def convert_tokens_to_ids(self, tokens: Union[str, Iterable[str]]) -> Union...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `convert_tokens_to_string`

Occurrences: 1

Context: ... verbose)          return batched_output      def convert_tokens_to_string(self, tokens: list[str]) -> str:         return (...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `copy`

Occurrences: 5

Context: ...n compliance with the License. # You may obtain a copy of the License at # #     http://www.apache.org/l...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `decoder`

Occurrences: 5

Context: ...    return self._tokenizer      @property     def decoder(self) -> DecoderFast:         """         `tokeni...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `defaultdict`

Occurrences: 2

Context: ...opy import json import os from collections import defaultdict from collections.abc import Iterable from typing ...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `enable_padding`

Occurrences: 2

Context: ..._padding is not None:             self._tokenizer.enable_padding(**_padding)             kwargs.setdefault("pad_to...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `enable_truncation`

Occurrences: 3

Context: ...uncation is not None:             self._tokenizer.enable_truncation(**_truncation)             kwargs.setdefault("max...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `encode_batch`

Occurrences: 1

Context: ...ecial_tokens          encodings = self._tokenizer.encode_batch(             batch_text_or_text_pairs,           ...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `encode_plus`

Occurrences: 1

Context: ...alse, **kwargs) -> list[str]:         return self.encode_plus(text=text, text_pair=pair, add_special_tokens=add...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `encode_special_tokens`

Occurrences: 3

Context: ...uper().__init__(**kwargs)         self._tokenizer.encode_special_tokens = self.split_special_tokens          added_tokens...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `encoding_dict`

Occurrences: 8

Context: ...else:             encodings = [encoding]          encoding_dict = defaultdict(list)         for e in encodings:  ...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `end_of_word_suffix`

Occurrences: 4

Context: ...r_json["model"]["type"] == "BPE"             and "end_of_word_suffix" not in kwargs             and tokenizer_json["mo...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `ensure_ascii`

Occurrences: 1

Context: ...json.dumps(added_vocab, indent=2, sort_keys=True, ensure_ascii=False) + "\n"                     f.write(out_str...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `fast_tokenizer`

Occurrences: 7

Context: ...     if tokenizer_object is not None:             fast_tokenizer = copy.deepcopy(tokenizer_object)         elif fa...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `fast_tokenizer_file`

Occurrences: 3

Context: ...gguf_file = kwargs.pop("gguf_file", None)         fast_tokenizer_file = kwargs.pop("tokenizer_file", None)         from...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `fast_tokenizers`

Occurrences: 1

Context: ...sing tokenizers from 🤗             tokenizers](../fast_tokenizers) for more information.         tokenizer_file ([`...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `file_names`

Occurrences: 6

Context: ... save_directory: Union[str, os.PathLike],         file_names: tuple[str, ...],         legacy_format: Optional...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `filename_prefix`

Occurrences: 7

Context: ...    legacy_format: Optional[bool] = None,         filename_prefix: Optional[str] = None,     ) -> tuple[str, ...]: ...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `from_file`

Occurrences: 1

Context: ...ackend             fast_tokenizer = TokenizerFast.from_file(fast_tokenizer_file)         elif slow_tokenizer:...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `from_slow`

Occurrences: 4

Context: ...file = kwargs.pop("tokenizer_file", None)         from_slow = kwargs.pop("from_slow", False)         added_to...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `from_str`

Occurrences: 2

Context: ...["unk_token"]]          tokenizer = TokenizerFast.from_str(json.dumps(tokenizer_json))          # Get the sp...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `from_tiktoken`

Occurrences: 1

Context: ...    fast_tokenizer = convert_slow_tokenizer(self, from_tiktoken=True)             slow_tokenizer = None         e...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `get_added_tokens_decoder`

Occurrences: 1

Context: ...okens.         """         return self._tokenizer.get_added_tokens_decoder()      def get_added_vocab(self) -> dict[str, int...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `get_added_vocab`

Occurrences: 1

Context: ...lf._tokenizer.get_added_tokens_decoder()      def get_added_vocab(self) -> dict[str, int]:         """         Retu...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...y, add_end_docstrings, logging   logger = logging.get_logger(__name__)  # Fast tokenizers (provided by Hugging...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `get_vocab`

Occurrences: 3

Context: ....get_vocab_size(with_added_tokens=False)      def get_vocab(self) -> dict[str, int]:         return self._tok...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `get_vocab_size`

Occurrences: 2

Context: ...kens).         """         return self._tokenizer.get_vocab_size(with_added_tokens=False)      def get_vocab(self)...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `gguf_file`

Occurrences: 3

Context: ...er = kwargs.pop("__slow_tokenizer", None)         gguf_file = kwargs.pop("gguf_file", None)         fast_toke...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `gguf_param`

Occurrences: 4

Context: ...a slow tokenizer to build the backend             gguf_param = load_gguf_checkpoint(kwargs.get("vocab_file")) ...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `id_to_token`

Occurrences: 3

Context: ... -> Optional[str]:         return self._tokenizer.id_to_token(int(index))      def _add_tokens(self, new_tokens...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `ids_to_skip`

Occurrences: 2

Context: ..., so only compute it once before the loop         ids_to_skip = set(self.all_special_ids) if skip_special_token...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `init_kwargs`

Occurrences: 2

Context: ...ot None:             kwargs.update(slow_tokenizer.init_kwargs)          self._decode_use_source_tokenizer = Fal...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `initial_alphabet`

Occurrences: 1

Context: ...         )             ):                 kwargs["initial_alphabet"] = pre_tokenizers_fast.ByteLevel.alphabet()     ...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `input_ids`

Occurrences: 6

Context: ...   for e in encodings:             encoding_dict["input_ids"].append(e.ids)              if return_token_type...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `is_fast`

Occurrences: 1

Context: ...ttribute.             pass      @property     def is_fast(self) -> bool:         return True      @property...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `is_pretokenized`

Occurrences: 1

Context: ...dd_special_tokens=add_special_tokens,             is_pretokenized=is_split_into_words,         )          # Convert...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `is_special`

Occurrences: 3

Context: ...      for token in tokens_to_add:                 is_special = (                     (token.special or str(tok...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `is_split_into_words`

Occurrences: 5

Context: ...nal[int] = None,         stride: int = 0,         is_split_into_words: bool = False,         pad_to_multiple_of: Option...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `json`

Occurrences: 11

Context: ...see tokenization_utils.py """  import copy import json import os from collections import defaultdict fro...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `legacy_format`

Occurrences: 7

Context: ...ke],         file_names: tuple[str, ...],         legacy_format: Optional[bool] = None,         filename_prefix: ...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `list`

Occurrences: 33

Context: ...d_tokens_decoder_hash         ]         encoder = list(self.added_tokens_encoder.keys()) + [str(token) f...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `load_gguf_checkpoint`

Occurrences: 2

Context: ...okenizer from .modeling_gguf_pytorch_utils import load_gguf_checkpoint from .tokenization_utils import PreTrainedTokeniz...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `max_length`

Occurrences: 16

Context: ...ion(**_truncation)             kwargs.setdefault("max_length", _truncation["max_length"])             kwargs.s...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `model_input_names`

Occurrences: 2

Context: ... return_token_type_ids = "token_type_ids" in self.model_input_names         if return_attention_mask is None:        ...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `model_type`

Occurrences: 1

Context: ...             architecture = gguf_param["config"]["model_type"]             tokenizer_dict = gguf_param["tokeni...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `modeling_gguf_pytorch_utils`

Occurrences: 1

Context: ...grations.ggml import convert_gguf_tokenizer from .modeling_gguf_pytorch_utils import load_gguf_checkpoint from .tokenization_ut...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `new_special_tokens`

Occurrences: 6

Context: ...         vocab_size,         length=None,         new_special_tokens=None,         special_tokens_map=None,         **...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `new_tokens`

Occurrences: 3

Context: ...d_to_token(int(index))      def _add_tokens(self, new_tokens: list[Union[str, AddedToken]], special_tokens=Fal...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `no_padding`

Occurrences: 1

Context: ...ding is not None:                 self._tokenizer.no_padding()         else:             length = max_length i...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `no_truncation`

Occurrences: 2

Context: ...tegy"])         else:             self._tokenizer.no_truncation()          _padding = self._tokenizer.padding    ...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `num_special_tokens_to_add`

Occurrences: 2

Context: ...n self._tokenizer.add_tokens(new_tokens)      def num_special_tokens_to_add(self, pair: bool = False) -> int:         """    ...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `offset_mapping`

Occurrences: 1

Context: ...n_offsets_mapping:                 encoding_dict["offset_mapping"].append(e.offsets)             if return_length:...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `out_str`

Occurrences: 2

Context: ... "w", encoding="utf-8") as f:                     out_str = json.dumps(added_vocab, indent=2, sort_keys=Tru...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `overflow_to_sample_mapping`

Occurrences: 5

Context: ... original sample in the batch         # we add an overflow_to_sample_mapping array (see below)         sanitized_tokens = {}  ...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `overflowing`

Occurrences: 5

Context: ... of encodings, take care of building a batch from overflowing tokens.          Overflowing tokens are converted...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `pad_id`

Occurrences: 1

Context: ...not None else self.padding_side,                 "pad_id": self.pad_token_id,                 "pad_token":...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `pad_to_multiple_of`

Occurrences: 12

Context: ...padding["length"])             kwargs.setdefault("pad_to_multiple_of", _padding["pad_to_multiple_of"])          # We c...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `pad_token`

Occurrences: 4

Context: ...adding(**_padding)             kwargs.setdefault("pad_token", _padding["pad_token"])             kwargs.setde...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `pad_token_id`

Occurrences: 1

Context: ...self.padding_side,                 "pad_id": self.pad_token_id,                 "pad_token": self.pad_token,    ...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `pad_token_type_id`

Occurrences: 2

Context: ...ding["pad_token"])             kwargs.setdefault("pad_token_type_id", _padding["pad_type_id"])             kwargs.set...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `pad_type_id`

Occurrences: 2

Context: ... kwargs.setdefault("pad_token_type_id", _padding["pad_type_id"])             kwargs.setdefault("padding_side", ...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `padding_side`

Occurrences: 12

Context: ...ng["pad_type_id"])             kwargs.setdefault("padding_side", _padding["direction"])             kwargs.setde...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `padding_strategy`

Occurrences: 10

Context: ...set_truncation_and_padding(         self,         padding_strategy: PaddingStrategy,         truncation_strategy: Tr...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `post_processor`

Occurrences: 13

Context: ...st processor for now (uses IDs of tokens)         post_processor = tokenizer_json.pop("post_processor")          u...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `pre_tok_class`

Occurrences: 2

Context: ..._space) != self.add_prefix_space:                 pre_tok_class = getattr(pre_tokenizers_fast, pre_tok_state.pop(...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `pre_tok_state`

Occurrences: 5

Context: ...self.add_tokens(tokens)          try:             pre_tok_state = json.loads(self.backend_tokenizer.pre_tokenizer...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `pre_tokenizer`

Occurrences: 10

Context: ...pre_tok_state = json.loads(self.backend_tokenizer.pre_tokenizer.__getstate__())             if pre_tok_state.get(...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `pre_tokenizers`

Occurrences: 1

Context: ...ng import Any, Optional, Union  import tokenizers.pre_tokenizers as pre_tokenizers_fast from tokenizers import Enc...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `pre_tokenizers_fast`

Occurrences: 3

Context: ...ional, Union  import tokenizers.pre_tokenizers as pre_tokenizers_fast from tokenizers import Encoding as EncodingFast f...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `return_attention_mask`

Occurrences: 10

Context: ...rn_token_type_ids: Optional[bool] = None,         return_attention_mask: Optional[bool] = None,         return_overflowin...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `return_length`

Occurrences: 8

Context: ...    return_offsets_mapping: bool = False,         return_length: bool = False,         verbose: bool = True,     ...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `return_offsets_mapping`

Occurrences: 8

Context: ...return_special_tokens_mask: bool = False,         return_offsets_mapping: bool = False,         return_length: bool = Fals...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `return_overflowing_tokens`

Occurrences: 10

Context: ...rn_attention_mask: Optional[bool] = None,         return_overflowing_tokens: bool = False,         return_special_tokens_mask...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `return_special_tokens_mask`

Occurrences: 8

Context: ... return_overflowing_tokens: bool = False,         return_special_tokens_mask: bool = False,         return_offsets_mapping: bo...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `return_tensors`

Occurrences: 6

Context: ...      padding_side: Optional[str] = None,         return_tensors: Optional[str] = None,         return_token_type_...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `return_token_type_ids`

Occurrences: 10

Context: ...    self,         encoding: EncodingFast,         return_token_type_ids: Optional[bool] = None,         return_attention_...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `sanitized_encodings`

Occurrences: 2

Context: ...            sanitized_tokens[key] = stack         sanitized_encodings = [e for _, item in tokens_and_encodings for e in...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `sanitized_tokens`

Occurrences: 5

Context: ...rflow_to_sample_mapping array (see below)         sanitized_tokens = {}         for key in tokens_and_encodings[0][0...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `save_directory`

Occurrences: 6

Context: ...      def _save_pretrained(         self,         save_directory: Union[str, os.PathLike],         file_names: tup...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `save_fast`

Occurrences: 2

Context: ...nd self.can_save_slow_tokenizer         )         save_fast = legacy_format is None or legacy_format is False...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `save_slow`

Occurrences: 2

Context: ...or setting it to `False`."             )          save_slow = (             (legacy_format is None or legacy_...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `save_vocabulary`

Occurrences: 1

Context: ... f.write(out_str)              vocab_files = self.save_vocabulary(save_directory, filename_prefix=filename_prefix) ...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `set_truncation_and_padding`

Occurrences: 2

Context: ...s=add_special_tokens, **kwargs).tokens()      def set_truncation_and_padding(         self,         padding_strategy: PaddingS...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `single_word`

Occurrences: 2

Context: ...           special_token,                         single_word=special_token_full.single_word,                  ...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `skip_special_tokens`

Occurrences: 6

Context: ...tokens(         self, ids: Union[int, list[int]], skip_special_tokens: bool = False     ) -> Union[str, list[str]]:    ...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `slow_tokenizer`

Occurrences: 12

Context: ...ct = kwargs.pop("tokenizer_object", None)         slow_tokenizer = kwargs.pop("__slow_tokenizer", None)         gg...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `slow_tokenizer_class`

Occurrences: 6

Context: ...""      vocab_files_names = VOCAB_FILES_NAMES     slow_tokenizer_class: Optional[type[PreTrainedTokenizer]] = None      ...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `sort_keys`

Occurrences: 1

Context: ...      out_str = json.dumps(added_vocab, indent=2, sort_keys=True, ensure_ascii=False) + "\n"                 ...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `special_token`

Occurrences: 10

Context: ...o_id(token) for token in tokens]              for special_token in ["cls", "sep"]:                 if special_tok...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `special_token_full`

Occurrences: 6

Context: ...pecial_tokens_map[special_token]                  special_token_full = self._special_tokens_map.get(token, None)      ...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `special_tokens`

Occurrences: 15

Context: ..._to_add) > 0:             tokens = []             special_tokens = self.all_special_tokens             for token i...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `special_tokens_list`

Occurrences: 3

Context: .../cls/mask token at the Transformers level         special_tokens_list = SpecialTokensMixin.SPECIAL_TOKENS_ATTRIBUTES.co...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `special_tokens_map`

Occurrences: 20

Context: ...ILE = "tokenizer.json" SPECIAL_TOKENS_MAP_FILE = "special_tokens_map.json" TOKENIZER_CONFIG_FILE = "tokenizer_config.j...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `special_tokens_mask`

Occurrences: 2

Context: ...ecial_tokens_mask:                 encoding_dict["special_tokens_mask"].append(e.special_tokens_mask)             if re...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `split_special_tokens`

Occurrences: 7

Context: ...     self._tokenizer.encode_special_tokens = self.split_special_tokens          added_tokens_decoder_hash = {hash(repr(t...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `string`

Occurrences: 2

Context: ...      """         Returns the sorted mapping from string to index. The added tokens encoder is cached for ...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `tensor_type`

Occurrences: 1

Context: ...chEncoding(sanitized_tokens, sanitized_encodings, tensor_type=return_tensors)      def _encode_plus(         se...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `text_iterator`

Occurrences: 4

Context: ...ef train_new_from_iterator(         self,         text_iterator,         vocab_size,         length=None,        ...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `text_pair`

Occurrences: 4

Context: ...[str]:         return self.encode_plus(text=text, text_pair=pair, add_special_tokens=add_special_tokens, **kw...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `to_str`

Occurrences: 2

Context: ...      tokenizer_json = json.loads(self._tokenizer.to_str())         # Remove added tokens for now (uses ID...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `token_id`

Occurrences: 5

Context: ...     for token in tokens:                         token_id = tokenizer.token_to_id(token)                   ...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `token_ids`

Occurrences: 5

Context: ...        )      def _decode(         self,         token_ids: Union[int, list[int]],         skip_special_toke...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `token_to_id`

Occurrences: 4

Context: ...ken: str) -> int:         index = self._tokenizer.token_to_id(token)         if index is None:             retu...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `token_type_ids`

Occurrences: 2

Context: ...ids is None:             return_token_type_ids = "token_type_ids" in self.model_input_names         if return_atte...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `tokenization_utils`

Occurrences: 2

Context: ...nizers library). For slow (python) tokenizers see tokenization_utils.py """  import copy import json import os from co...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `tokenization_utils_base`

Occurrences: 3

Context: ...kenization_utils import PreTrainedTokenizer from .tokenization_utils_base import (     INIT_TOKENIZER_DOCSTRING,     AddedT...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `tokenize`

Occurrences: 1

Context: ...d_to_token(index))         return tokens      def tokenize(self, text: str, pair: Optional[str] = None, add_...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `tokenizer_config`

Occurrences: 4

Context: ...special_tokens_map.json" TOKENIZER_CONFIG_FILE = "tokenizer_config.json" TIKTOKEN_VOCAB_FILE = "tokenizer.model"  # ...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `tokenizer_dict`

Occurrences: 2

Context: ... = gguf_param["config"]["model_type"]             tokenizer_dict = gguf_param["tokenizer"]             tokenizer_c...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `tokenizer_file`

Occurrences: 6

Context: ...../fast_tokenizers) for more information.         tokenizer_file ([`str`]):             A path to a local JSON fil...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `tokenizer_json`

Occurrences: 34

Context: ...            `text_iterator`.          """         tokenizer_json = json.loads(self._tokenizer.to_str())         # ...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `tokenizer_object`

Occurrences: 6

Context: ...ns.json"  INIT_TOKENIZER_DOCSTRING += """         tokenizer_object ([`tokenizers.Tokenizer`]):             A [`token...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `tokenizers`

Occurrences: 29

Context: ...er the License. """ Tokenization classes for fast tokenizers (provided by HuggingFace's tokenizers library). F...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `tokenizers.decoders`

Occurrences: 2

Context: ...tokenizers import Tokenizer as TokenizerFast from tokenizers.decoders import Decoder as DecoderFast from tokenizers.tra...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `tokenizers.pre_tokenizers`

Occurrences: 1

Context: ...e from typing import Any, Optional, Union  import tokenizers.pre_tokenizers as pre_tokenizers_fast from tokenizers import Enc...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `tokenizers.trainers`

Occurrences: 1

Context: ...izers.decoders import Decoder as DecoderFast from tokenizers.trainers import BpeTrainer, UnigramTrainer, WordLevelTrain...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `tokens_and_encodings`

Occurrences: 5

Context: ...ding to batch, overflows, sequence length         tokens_and_encodings = [             self._convert_encoding(          ...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `tokens_to_add`

Occurrences: 6

Context: ...) for token in self.added_tokens_decoder}         tokens_to_add = [             token             for index, toke...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `train_from_iterator`

Occurrences: 1

Context: ...okens=special_tokens, **kwargs)         tokenizer.train_from_iterator(text_iterator, length=length, trainer=trainer)   ...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `train_new_from_iterator`

Occurrences: 1

Context: ...enizer_file,)          return file_names      def train_new_from_iterator(         self,         text_iterator,         voc...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `trained_tokenizer_json`

Occurrences: 3

Context: ...       if post_processor is not None:             trained_tokenizer_json = json.loads(tokenizer.to_str())             # Al...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `trainer_class`

Occurrences: 2

Context: ...pre_tokenizers_fast.ByteLevel.alphabet()          trainer_class = MODEL_TO_TRAINER_MAPPING[tokenizer_json["model"...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `truncation_side`

Occurrences: 2

Context: ...ion["max_length"])             kwargs.setdefault("truncation_side", _truncation["direction"])             kwargs.se...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `truncation_strategy`

Occurrences: 11

Context: ...ncation["stride"])             kwargs.setdefault("truncation_strategy", _truncation["strategy"])         else:         ...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `type_ids`

Occurrences: 1

Context: ...         encoding_dict["token_type_ids"].append(e.type_ids)             if return_attention_mask:           ...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `typing`

Occurrences: 1

Context: ...ultdict from collections.abc import Iterable from typing import Any, Optional, Union  import tokenizers.pr...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `unk_id`

Occurrences: 5

Context: ...Unigram":             if tokenizer_json["model"]["unk_id"] is not None:                 unk_id = tokenizer...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `unk_token`

Occurrences: 13

Context: ...r = tokenizer_json.pop("post_processor")          unk_token = None         # Remove vocab         if tokenize...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `unk_token_id`

Occurrences: 1

Context: ...        if index is None:             return self.unk_token_id         return index      def _convert_id_to_toke...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `use_source_tokenizer`

Occurrences: 1

Context: ...  self._decode_use_source_tokenizer = kwargs.pop("use_source_tokenizer", False)          if isinstance(token_ids, int): ...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `vocab`

Occurrences: 8

Context: ...e") and self.vocab_file:                 # If the vocab file is a sentencepiece model, we can save it    ...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `vocab_file`

Occurrences: 9

Context: ...FILES_NAMES = {"tokenizer_file": TOKENIZER_FILE, "vocab_file": TIKTOKEN_VOCAB_FILE}   @add_end_docstrings(INIT...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `vocab_files`

Occurrences: 2

Context: ...                    f.write(out_str)              vocab_files = self.save_vocabulary(save_directory, filename_p...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `vocab_files_names`

Occurrences: 3

Context: ... structures (BPE, sentencepiece...).     """      vocab_files_names = VOCAB_FILES_NAMES     slow_tokenizer_class: Opt...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `vocab_size`

Occurrences: 6

Context: ...e:             return True      @property     def vocab_size(self) -> int:         """         `int`: Size of ...

[View in documentation](tokenization_utils_fast.py_docs.md)

### `with_added_tokens`

Occurrences: 3

Context: ..."""         return self._tokenizer.get_vocab_size(with_added_tokens=False)      def get_vocab(self) -> dict[str, int]...

[View in documentation](tokenization_utils_fast.py_docs.md)

