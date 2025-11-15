# Keywords: tokenization_seamless_m4t.py

**File**: `src/transformers/models/seamless_m4t/tokenization_seamless_m4t.py`
**Keywords extracted**: 150

---

## Keyword Index

### `AddedToken`

Occurrences: 6

Context: ...xtInput, ) from ...tokenization_utils_base import AddedToken from ...utils import PaddingStrategy, logging fro...

[View in documentation](tokenization_seamless_m4t.py_docs.md)

### `BatchEncoding`

Occurrences: 3

Context: ..._protobuf from ...tokenization_utils import (     BatchEncoding,     PreTokenizedInput,     PreTrainedTokenizer, ...

[View in documentation](tokenization_seamless_m4t.py_docs.md)

### `FromString`

Occurrences: 1

Context: ...alse`)")             model = model_pb2.ModelProto.FromString(sp_model)             normalizer_spec = model_pb2...

[View in documentation](tokenization_seamless_m4t.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2023 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](tokenization_seamless_m4t.py_docs.md)

### `IdToPiece`

Occurrences: 1

Context: ... using the vocab."""         return self.sp_model.IdToPiece(index - self.fairseq_offset)      def convert_tok...

[View in documentation](tokenization_seamless_m4t.py_docs.md)

### `LoadFromSerializedProto`

Occurrences: 2

Context: ...sor(**self.sp_model_kwargs)         self.sp_model.LoadFromSerializedProto(self.sp_model_proto)      @property     def vocab...

[View in documentation](tokenization_seamless_m4t.py_docs.md)

### `MergeFrom`

Occurrences: 1

Context: ..._prefix = False             model.normalizer_spec.MergeFrom(normalizer_spec)             sp_model = model.Ser...

[View in documentation](tokenization_seamless_m4t.py_docs.md)

### `ModelProto`

Occurrences: 1

Context: ....legacy = False`)")             model = model_pb2.ModelProto.FromString(sp_model)             normalizer_spec ...

[View in documentation](tokenization_seamless_m4t.py_docs.md)

### `NllbTokenizer`

Occurrences: 10

Context: ...d from transformers.models.nllb.tokenization_nllb.NllbTokenizer.__getstate__     def __getstate__(self):         ...

[View in documentation](tokenization_seamless_m4t.py_docs.md)

### `NormalizerSpec`

Occurrences: 1

Context: ...sp_model)             normalizer_spec = model_pb2.NormalizerSpec()             normalizer_spec.add_dummy_prefix = ...

[View in documentation](tokenization_seamless_m4t.py_docs.md)

### `PaddingStrategy`

Occurrences: 3

Context: ...utils_base import AddedToken from ...utils import PaddingStrategy, logging from ...utils.import_utils import requir...

[View in documentation](tokenization_seamless_m4t.py_docs.md)

### `PieceToId`

Occurrences: 1

Context: ...sing the vocab."""         spm_id = self.sp_model.PieceToId(token)          # Need to return unknown token if...

[View in documentation](tokenization_seamless_m4t.py_docs.md)

### `PreTokenizedInput`

Occurrences: 9

Context: ...okenization_utils import (     BatchEncoding,     PreTokenizedInput,     PreTrainedTokenizer,     TextInput, ) from ....

[View in documentation](tokenization_seamless_m4t.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 3

Context: ...t (     BatchEncoding,     PreTokenizedInput,     PreTrainedTokenizer,     TextInput, ) from ...tokenization_utils_base...

[View in documentation](tokenization_seamless_m4t.py_docs.md)

### `RobertaTokenizer`

Occurrences: 1

Context: ...ruct a SeamlessM4T tokenizer.      Adapted from [`RobertaTokenizer`] and [`XLNetTokenizer`]. Based on     [SentenceP...

[View in documentation](tokenization_seamless_m4t.py_docs.md)

### `SeamlessM4TTokenizer`

Occurrences: 4

Context: ..."}   @requires(backends=("sentencepiece",)) class SeamlessM4TTokenizer(PreTrainedTokenizer):     """     Construct a Sea...

[View in documentation](tokenization_seamless_m4t.py_docs.md)

### `SentencePiece`

Occurrences: 1

Context: ...Tokenizer`] and [`XLNetTokenizer`]. Based on     [SentencePiece](https://github.com/google/sentencepiece).      T...

[View in documentation](tokenization_seamless_m4t.py_docs.md)

### `SentencePieceProcessor`

Occurrences: 2

Context: ...sp_model_kwargs = {}          self.sp_model = spm.SentencePieceProcessor(**self.sp_model_kwargs)         self.sp_model.Loa...

[View in documentation](tokenization_seamless_m4t.py_docs.md)

### `SerializeToString`

Occurrences: 1

Context: ...rom(normalizer_spec)             sp_model = model.SerializeToString()             tokenizer.LoadFromSerializedProto(s...

[View in documentation](tokenization_seamless_m4t.py_docs.md)

### `TextInput`

Occurrences: 10

Context: ...  PreTokenizedInput,     PreTrainedTokenizer,     TextInput, ) from ...tokenization_utils_base import AddedTo...

[View in documentation](tokenization_seamless_m4t.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...ng is None or tgt_lang is None:             raise ValueError("Translation requires a `src_lang` and a `tgt_lan...

[View in documentation](tokenization_seamless_m4t.py_docs.md)

### `__call__`

Occurrences: 3

Context: ...self):         return len(self.sp_model)      def __call__(         self,         text: Optional[Union[TextI...

[View in documentation](tokenization_seamless_m4t.py_docs.md)

### `__getstate__`

Occurrences: 2

Context: ...rmers.models.nllb.tokenization_nllb.NllbTokenizer.__getstate__     def __getstate__(self):         state = self....

[View in documentation](tokenization_seamless_m4t.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...] = []     suffix_tokens: list[int] = []      def __init__(         self,         vocab_file,         bos_to...

[View in documentation](tokenization_seamless_m4t.py_docs.md)

### `__setstate__`

Occurrences: 2

Context: ...rmers.models.nllb.tokenization_nllb.NllbTokenizer.__setstate__     def __setstate__(self, d):         self.__dic...

[View in documentation](tokenization_seamless_m4t.py_docs.md)

### `_build_translation_inputs`

Occurrences: 1

Context: ...0 + sep + sep + token_ids_1 + sep) * [0]      def _build_translation_inputs(         self, raw_inputs, return_tensors: str, s...

[View in documentation](tokenization_seamless_m4t.py_docs.md)

### `_convert_id_to_token`

Occurrences: 1

Context: ..._offset if spm_id else self.unk_token_id      def _convert_id_to_token(self, index):         """Converts an index (integ...

[View in documentation](tokenization_seamless_m4t.py_docs.md)

### `_convert_token_to_id`

Occurrences: 1

Context: ...ns) >= self.unk_token_length else tokens      def _convert_token_to_id(self, token):         """Converts a token (str) i...

[View in documentation](tokenization_seamless_m4t.py_docs.md)

### `_switch_to_input_mode`

Occurrences: 2

Context: ...rmers.models.nllb.tokenization_nllb.NllbTokenizer._switch_to_input_mode     def _switch_to_input_mode(self):         retu...

[View in documentation](tokenization_seamless_m4t.py_docs.md)

### `_switch_to_target_mode`

Occurrences: 2

Context: ...rmers.models.nllb.tokenization_nllb.NllbTokenizer._switch_to_target_mode     def _switch_to_target_mode(self):         ret...

[View in documentation](tokenization_seamless_m4t.py_docs.md)

### `_tokenize`

Occurrences: 2

Context: ...ransformers.models.t5.tokenization_t5.T5Tokenizer._tokenize     def _tokenize(self, text, **kwargs):         ...

[View in documentation](tokenization_seamless_m4t.py_docs.md)

### `add_dummy_prefix`

Occurrences: 2

Context: ..._pb2.NormalizerSpec()             normalizer_spec.add_dummy_prefix = False             model.normalizer_spec.MergeFr...

[View in documentation](tokenization_seamless_m4t.py_docs.md)

### `add_prefix_space`

Occurrences: 8

Context: ...e             supported by the tokenizer.         add_prefix_space (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](tokenization_seamless_m4t.py_docs.md)

### `add_special_tokens`

Occurrences: 1

Context: ...lang = src_lang         inputs = self(raw_inputs, add_special_tokens=True, return_tensors=return_tensors, **extra_kwar...

[View in documentation](tokenization_seamless_m4t.py_docs.md)

### `added_tokens_encoder`

Occurrences: 1

Context: ...irseq_offset)         }         vocab.update(self.added_tokens_encoder)         return vocab      @property     def unk_...

[View in documentation](tokenization_seamless_m4t.py_docs.md)

### `additional_special_tokens`

Occurrences: 4

Context: ...ents to pass to the model initialization.         additional_special_tokens (tuple or list of `str` or `tokenizers.AddedToken...

[View in documentation](tokenization_seamless_m4t.py_docs.md)

### `all_special_tokens`

Occurrences: 1

Context: ...kens[0] == SPIECE_UNDERLINE and tokens[1] in self.all_special_tokens:             tokens = tokens[1:]         return t...

[View in documentation](tokenization_seamless_m4t.py_docs.md)

### `already_has_special_tokens`

Occurrences: 4

Context: ...st[int], token_ids_1: Optional[list[int]] = None, already_has_special_tokens: bool = False     ) -> list[int]:         """    ...

[View in documentation](tokenization_seamless_m4t.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ...ILES_NAMES     model_input_names = ["input_ids", "attention_mask"]      prefix_tokens: list[int] = []     suffix_t...

[View in documentation](tokenization_seamless_m4t.py_docs.md)

### `bos_token`

Occurrences: 7

Context: ...             Path to the vocabulary file.         bos_token (`str`, *optional*, defaults to `"<s>"`):        ...

[View in documentation](tokenization_seamless_m4t.py_docs.md)

### `build_inputs_with_special_tokens`

Occurrences: 2

Context: ...rmers.models.nllb.tokenization_nllb.NllbTokenizer.build_inputs_with_special_tokens     def build_inputs_with_special_tokens(        ...

[View in documentation](tokenization_seamless_m4t.py_docs.md)

### `cls_token`

Occurrences: 5

Context: ...g of             sequence. The token used is the `cls_token`.              </Tip>          eos_token (`str`, ...

[View in documentation](tokenization_seamless_m4t.py_docs.md)

### `cls_token_id`

Occurrences: 1

Context: ...    sep = [self.sep_token_id]         cls = [self.cls_token_id]          if token_ids_1 is None:             ret...

[View in documentation](tokenization_seamless_m4t.py_docs.md)

### `content_spiece_model`

Occurrences: 2

Context: ...open(out_vocab_file, "wb") as fi:                 content_spiece_model = self.sp_model.serialized_model_proto()         ...

[View in documentation](tokenization_seamless_m4t.py_docs.md)

### `convert_ids_to_tokens`

Occurrences: 1

Context: ...t_vocab(self):         vocab = {             self.convert_ids_to_tokens(i): i for i in range(self.fairseq_offset, self.vo...

[View in documentation](tokenization_seamless_m4t.py_docs.md)

### `convert_slow_tokenizer`

Occurrences: 1

Context: ...onal, Union  import sentencepiece as spm  from ...convert_slow_tokenizer import import_protobuf from ...tokenization_utils...

[View in documentation](tokenization_seamless_m4t.py_docs.md)

### `convert_tokens_to_ids`

Occurrences: 3

Context: ...ng = f"__{tgt_lang}__"         tgt_lang_id = self.convert_tokens_to_ids(tgt_lang)         inputs["forced_bos_token_id"] =...

[View in documentation](tokenization_seamless_m4t.py_docs.md)

### `convert_tokens_to_string`

Occurrences: 1

Context: ...l.IdToPiece(index - self.fairseq_offset)      def convert_tokens_to_string(self, tokens):         """Converts a sequence of ...

[View in documentation](tokenization_seamless_m4t.py_docs.md)

### `copyfile`

Occurrences: 2

Context: ...for SeamlessM4T."""  import os from shutil import copyfile from typing import Any, Optional, Union  import s...

[View in documentation](tokenization_seamless_m4t.py_docs.md)

### `create_token_type_ids_from_sequences`

Occurrences: 2

Context: ...rmers.models.nllb.tokenization_nllb.NllbTokenizer.create_token_type_ids_from_sequences     def create_token_type_ids_from_sequences(    ...

[View in documentation](tokenization_seamless_m4t.py_docs.md)

### `cur_lang_code`

Occurrences: 6

Context: ...ng_code], suffix = [eos]         """         self.cur_lang_code = self.convert_tokens_to_ids(src_lang)         se...

[View in documentation](tokenization_seamless_m4t.py_docs.md)

### `decoder_input_ids`

Occurrences: 1

Context: ...(for encoder) `X [eos, src_lang_code]`         - `decoder_input_ids`: (for decoder) `X [eos, tgt_lang_code]`         ...

[View in documentation](tokenization_seamless_m4t.py_docs.md)

### `do_not_pad`

Occurrences: 1

Context: ...t is not provided.                 - `False` or `'do_not_pad'` (default): No padding (i.e., can output a batch...

[View in documentation](tokenization_seamless_m4t.py_docs.md)

### `eos_token`

Occurrences: 7

Context: ... is the `cls_token`.              </Tip>          eos_token (`str`, *optional*, defaults to `"</s>"`):       ...

[View in documentation](tokenization_seamless_m4t.py_docs.md)

### `eos_token_id`

Occurrences: 3

Context: ...cur_lang_code]         self.suffix_tokens = [self.eos_token_id]      # https://github.com/facebookresearch/fairs...

[View in documentation](tokenization_seamless_m4t.py_docs.md)

### `example_english_phrase`

Occurrences: 2

Context: ... src_lang="eng", tgt_lang="fra"     ... )     >>> example_english_phrase = " UN Chief Says There Is No Military Solution i...

[View in documentation](tokenization_seamless_m4t.py_docs.md)

### `expected_translation_french`

Occurrences: 2

Context: ...s There Is No Military Solution in Syria"     >>> expected_translation_french = "Le chef de l'ONU affirme qu'il n'y a pas de so...

[View in documentation](tokenization_seamless_m4t.py_docs.md)

### `extra_kwargs`

Occurrences: 2

Context: ...c_lang: Optional[str], tgt_lang: Optional[str], **extra_kwargs     ):         """Used by translation pipeline, t...

[View in documentation](tokenization_seamless_m4t.py_docs.md)

### `fairseq_offset`

Occurrences: 5

Context: ...ocab and position 3 in the spm vocab         self.fairseq_offset = 1          self.sp_model_size = len(self.sp_mod...

[View in documentation](tokenization_seamless_m4t.py_docs.md)

### `filename_prefix`

Occurrences: 3

Context: ...   def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> tuple[str]:         if ...

[View in documentation](tokenization_seamless_m4t.py_docs.md)

### `forced_bos_token_id`

Occurrences: 1

Context: ...f.convert_tokens_to_ids(tgt_lang)         inputs["forced_bos_token_id"] = tgt_lang_id         return inputs      def ge...

[View in documentation](tokenization_seamless_m4t.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ...kenizer      >>> tokenizer = SeamlessM4TTokenizer.from_pretrained(     ...     "facebook/hf-seamless-m4t-medium", s...

[View in documentation](tokenization_seamless_m4t.py_docs.md)

### `from_slow`

Occurrences: 3

Context: ...elf.sp_model = self.get_spm_processor(kwargs.pop("from_slow", False))          # Vocab    |    0    |    1   ...

[View in documentation](tokenization_seamless_m4t.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...s.import_utils import requires   logger = logging.get_logger(__name__)   SPIECE_UNDERLINE = "▁"   VOCAB_FILES_...

[View in documentation](tokenization_seamless_m4t.py_docs.md)

### `get_special_tokens_mask`

Occurrences: 3

Context: ...rmers.models.nllb.tokenization_nllb.NllbTokenizer.get_special_tokens_mask     def get_special_tokens_mask(         self, to...

[View in documentation](tokenization_seamless_m4t.py_docs.md)

### `get_spm_processor`

Occurrences: 3

Context: ...b_file = vocab_file          self.sp_model = self.get_spm_processor(kwargs.pop("from_slow", False))          # Vocab ...

[View in documentation](tokenization_seamless_m4t.py_docs.md)

### `get_vocab`

Occurrences: 1

Context: ...id"] = tgt_lang_id         return inputs      def get_vocab(self):         vocab = {             self.convert...

[View in documentation](tokenization_seamless_m4t.py_docs.md)

### `import_protobuf`

Occurrences: 2

Context: ...ece as spm  from ...convert_slow_tokenizer import import_protobuf from ...tokenization_utils import (     BatchEnco...

[View in documentation](tokenization_seamless_m4t.py_docs.md)

### `import_utils`

Occurrences: 1

Context: ...ils import PaddingStrategy, logging from ...utils.import_utils import requires   logger = logging.get_logger(__n...

[View in documentation](tokenization_seamless_m4t.py_docs.md)

### `init_kwargs`

Occurrences: 2

Context: ...self.convert_tokens_to_ids(src_lang)         self.init_kwargs["src_lang"] = src_lang          if self.cur_lang_...

[View in documentation](tokenization_seamless_m4t.py_docs.md)

### `input_ids`

Occurrences: 2

Context: ...mes = VOCAB_FILES_NAMES     model_input_names = ["input_ids", "attention_mask"]      prefix_tokens: list[int]...

[View in documentation](tokenization_seamless_m4t.py_docs.md)

### `is_split_into_words`

Occurrences: 4

Context: ...ngs (pretokenized), you must set                 `is_split_into_words=True` (to lift the ambiguity with a batch of sequ...

[View in documentation](tokenization_seamless_m4t.py_docs.md)

### `max_length`

Occurrences: 2

Context: ...       sequence if provided).                 - `'max_length'`: Pad to a maximum length specified with the arg...

[View in documentation](tokenization_seamless_m4t.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...""      vocab_files_names = VOCAB_FILES_NAMES     model_input_names = ["input_ids", "attention_mask"]      prefix_tok...

[View in documentation](tokenization_seamless_m4t.py_docs.md)

### `multiple`

Occurrences: 2

Context: ...oken, which is used when building a sequence from multiple sequences, e.g. two sequences for             seq...

[View in documentation](tokenization_seamless_m4t.py_docs.md)

### `new_src_lang`

Occurrences: 4

Context: ...lang      @src_lang.setter     def src_lang(self, new_src_lang: str) -> None:         if "__" not in new_src_lan...

[View in documentation](tokenization_seamless_m4t.py_docs.md)

### `new_tgt_lang`

Occurrences: 4

Context: ...lang      @tgt_lang.setter     def tgt_lang(self, new_tgt_lang: str) -> None:         if "__" not in new_tgt_lan...

[View in documentation](tokenization_seamless_m4t.py_docs.md)

### `normalizer_spec`

Occurrences: 4

Context: ...l_pb2.ModelProto.FromString(sp_model)             normalizer_spec = model_pb2.NormalizerSpec()             normaliz...

[View in documentation](tokenization_seamless_m4t.py_docs.md)

### `out_string`

Occurrences: 2

Context: ...e:             tokens[0] = tokens[0][1:]          out_string = "".join(tokens).replace(SPIECE_UNDERLINE, " ")....

[View in documentation](tokenization_seamless_m4t.py_docs.md)

### `out_type`

Occurrences: 4

Context: ...: `self.sp_model.encode(f"{SPIECE_UNDERLINE}Hey", out_type = str)` will give         `['H', 'e', 'y']` inste...

[View in documentation](tokenization_seamless_m4t.py_docs.md)

### `out_vocab_file`

Occurrences: 5

Context: ...hould be a directory")             return         out_vocab_file = os.path.join(             save_directory, (file...

[View in documentation](tokenization_seamless_m4t.py_docs.md)

### `pad_to_multiple_of`

Occurrences: 4

Context: ...Union[bool, str, PaddingStrategy] = True,         pad_to_multiple_of: Optional[int] = 2,         src_lang: Optional[st...

[View in documentation](tokenization_seamless_m4t.py_docs.md)

### `pad_token`

Occurrences: 7

Context: ...set to be this             token instead.         pad_token (`str`, *optional*, defaults to `"<pad>"`):      ...

[View in documentation](tokenization_seamless_m4t.py_docs.md)

### `prefix_ones`

Occurrences: 3

Context: ...dy_has_special_tokens=True             )          prefix_ones = [1] * len(self.prefix_tokens)         suffix_on...

[View in documentation](tokenization_seamless_m4t.py_docs.md)

### `prefix_tokens`

Occurrences: 6

Context: ...nput_names = ["input_ids", "attention_mask"]      prefix_tokens: list[int] = []     suffix_tokens: list[int] = []...

[View in documentation](tokenization_seamless_m4t.py_docs.md)

### `prepare_for_model`

Occurrences: 1

Context: ...dding         special tokens using the tokenizer `prepare_for_model` method.          Args:             token_ids_0 (...

[View in documentation](tokenization_seamless_m4t.py_docs.md)

### `prepare_seq2seq_batch`

Occurrences: 3

Context: ...rmers.models.nllb.tokenization_nllb.NllbTokenizer.prepare_seq2seq_batch with eng_Latn->eng, fra_Latn->fra     def prepare...

[View in documentation](tokenization_seamless_m4t.py_docs.md)

### `raw_inputs`

Occurrences: 2

Context: ...     def _build_translation_inputs(         self, raw_inputs, return_tensors: str, src_lang: Optional[str], tg...

[View in documentation](tokenization_seamless_m4t.py_docs.md)

### `requires`

Occurrences: 3

Context: ...rategy, logging from ...utils.import_utils import requires   logger = logging.get_logger(__name__)   SPIECE_...

[View in documentation](tokenization_seamless_m4t.py_docs.md)

### `return_tensors`

Occurrences: 5

Context: ..._phrase, text_target=expected_translation_french, return_tensors="pt")     ```      Args:         vocab_file (`str...

[View in documentation](tokenization_seamless_m4t.py_docs.md)

### `save_directory`

Occurrences: 4

Context: ...zer.save_vocabulary     def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> t...

[View in documentation](tokenization_seamless_m4t.py_docs.md)

### `save_vocabulary`

Occurrences: 2

Context: ...rmers.models.nllb.tokenization_nllb.NllbTokenizer.save_vocabulary     def save_vocabulary(self, save_directory: str...

[View in documentation](tokenization_seamless_m4t.py_docs.md)

### `sentencepiece`

Occurrences: 5

Context: ...e from typing import Any, Optional, Union  import sentencepiece as spm  from ...convert_slow_tokenizer import imp...

[View in documentation](tokenization_seamless_m4t.py_docs.md)

### `sep_token`

Occurrences: 5

Context: ...d of sequence.             The token used is the `sep_token`.              </Tip>          sep_token (`str`, ...

[View in documentation](tokenization_seamless_m4t.py_docs.md)

### `sep_token_id`

Occurrences: 1

Context: ... List of zeros.          """          sep = [self.sep_token_id]         cls = [self.cls_token_id]          if to...

[View in documentation](tokenization_seamless_m4t.py_docs.md)

### `serialized_model_proto`

Occurrences: 2

Context: ...e         state["sp_model_proto"] = self.sp_model.serialized_model_proto()         return state      # Copied from transfo...

[View in documentation](tokenization_seamless_m4t.py_docs.md)

### `set_src_lang_special_tokens`

Occurrences: 4

Context: ...ce,             **kwargs,         )          self.set_src_lang_special_tokens(self._src_lang)         self.set_tgt_lang_special...

[View in documentation](tokenization_seamless_m4t.py_docs.md)

### `set_tgt_lang_special_tokens`

Occurrences: 4

Context: ..._lang_special_tokens(self._src_lang)         self.set_tgt_lang_special_tokens(self._tgt_lang)      # Copied from transformers.m...

[View in documentation](tokenization_seamless_m4t.py_docs.md)

### `shutil`

Occurrences: 1

Context: ...ation classes for SeamlessM4T."""  import os from shutil import copyfile from typing import Any, Optional,...

[View in documentation](tokenization_seamless_m4t.py_docs.md)

### `sp_model`

Occurrences: 19

Context: ...       self.vocab_file = vocab_file          self.sp_model = self.get_spm_processor(kwargs.pop("from_slow", ...

[View in documentation](tokenization_seamless_m4t.py_docs.md)

### `sp_model_kwargs`

Occurrences: 11

Context: ...o use as target language for translation.         sp_model_kwargs (`dict[str, Any]`, *optional*):             Addit...

[View in documentation](tokenization_seamless_m4t.py_docs.md)

### `sp_model_proto`

Occurrences: 2

Context: ...)         state["sp_model"] = None         state["sp_model_proto"] = self.sp_model.serialized_model_proto()       ...

[View in documentation](tokenization_seamless_m4t.py_docs.md)

### `sp_model_size`

Occurrences: 1

Context: ...cab         self.fairseq_offset = 1          self.sp_model_size = len(self.sp_model)          self._src_lang = f"...

[View in documentation](tokenization_seamless_m4t.py_docs.md)

### `spm_id`

Occurrences: 3

Context: ... token (str) in an id using the vocab."""         spm_id = self.sp_model.PieceToId(token)          # Need ...

[View in documentation](tokenization_seamless_m4t.py_docs.md)

### `src_lang`

Occurrences: 33

Context: ...d(     ...     "facebook/hf-seamless-m4t-medium", src_lang="eng", tgt_lang="fra"     ... )     >>> example_e...

[View in documentation](tokenization_seamless_m4t.py_docs.md)

### `src_lang_code`

Occurrences: 2

Context: ...ce:          - `input_ids` (for encoder) `X [eos, src_lang_code]`         - `decoder_input_ids`: (for decoder) `X...

[View in documentation](tokenization_seamless_m4t.py_docs.md)

### `src_texts`

Occurrences: 2

Context: ... def prepare_seq2seq_batch(         self,         src_texts: list[str],         src_lang: str = "eng",       ...

[View in documentation](tokenization_seamless_m4t.py_docs.md)

### `statements`

Occurrences: 1

Context: ...nused argument to keep some important Copied from statements         self.legacy = False         self.vocab_fi...

[View in documentation](tokenization_seamless_m4t.py_docs.md)

### `suffix_ones`

Occurrences: 3

Context: ...efix_ones = [1] * len(self.prefix_tokens)         suffix_ones = [1] * len(self.suffix_tokens)         if token_...

[View in documentation](tokenization_seamless_m4t.py_docs.md)

### `suffix_tokens`

Occurrences: 6

Context: ...ion_mask"]      prefix_tokens: list[int] = []     suffix_tokens: list[int] = []      def __init__(         self, ...

[View in documentation](tokenization_seamless_m4t.py_docs.md)

### `tensor_type`

Occurrences: 1

Context: ...,         )          return BatchEncoding(output, tensor_type=kwargs.get("return_tensors"))      @property     ...

[View in documentation](tokenization_seamless_m4t.py_docs.md)

### `text_pair`

Occurrences: 4

Context: ...Input], list[PreTokenizedInput]]] = None,         text_pair: Optional[Union[TextInput, PreTokenizedInput, lis...

[View in documentation](tokenization_seamless_m4t.py_docs.md)

### `text_pair_target`

Occurrences: 4

Context: ...Input], list[PreTokenizedInput]]] = None,         text_pair_target: Optional[             Union[TextInput, PreTokeni...

[View in documentation](tokenization_seamless_m4t.py_docs.md)

### `text_target`

Occurrences: 5

Context: ...   >>> inputs = tokenizer(example_english_phrase, text_target=expected_translation_french, return_tensors="pt")...

[View in documentation](tokenization_seamless_m4t.py_docs.md)

### `tgt_lang`

Occurrences: 30

Context: ...facebook/hf-seamless-m4t-medium", src_lang="eng", tgt_lang="fra"     ... )     >>> example_english_phrase = ...

[View in documentation](tokenization_seamless_m4t.py_docs.md)

### `tgt_lang_code`

Occurrences: 2

Context: ...    - `decoder_input_ids`: (for decoder) `X [eos, tgt_lang_code]`          BOS is never used. Pairs of sequences ...

[View in documentation](tokenization_seamless_m4t.py_docs.md)

### `tgt_lang_id`

Occurrences: 2

Context: ...             tgt_lang = f"__{tgt_lang}__"         tgt_lang_id = self.convert_tokens_to_ids(tgt_lang)         in...

[View in documentation](tokenization_seamless_m4t.py_docs.md)

### `tgt_texts`

Occurrences: 2

Context: ...list[str],         src_lang: str = "eng",         tgt_texts: Optional[list[str]] = None,         tgt_lang: st...

[View in documentation](tokenization_seamless_m4t.py_docs.md)

### `tokenization_nllb`

Occurrences: 10

Context: ...lang)      # Copied from transformers.models.nllb.tokenization_nllb.NllbTokenizer.__getstate__     def __getstate__(s...

[View in documentation](tokenization_seamless_m4t.py_docs.md)

### `tokenization_utils`

Occurrences: 1

Context: ...ert_slow_tokenizer import import_protobuf from ...tokenization_utils import (     BatchEncoding,     PreTokenizedInput...

[View in documentation](tokenization_seamless_m4t.py_docs.md)

### `tokenization_utils_base`

Occurrences: 1

Context: ...    PreTrainedTokenizer,     TextInput, ) from ...tokenization_utils_base import AddedToken from ...utils import PaddingStr...

[View in documentation](tokenization_seamless_m4t.py_docs.md)

### `tokenize`

Occurrences: 4

Context: ...ransformers.models.t5.tokenization_t5.T5Tokenizer.tokenize     def tokenize(self, text: "TextInput", **kwarg...

[View in documentation](tokenization_seamless_m4t.py_docs.md)

### `tokenizer_file`

Occurrences: 4

Context: ... batching sequences of different lengths.         tokenizer_file (`str`, *optional*):             The path to a to...

[View in documentation](tokenization_seamless_m4t.py_docs.md)

### `transformers`

Occurrences: 14

Context: ...ments.      Examples:      ```python     >>> from transformers import SeamlessM4TTokenizer      >>> tokenizer = ...

[View in documentation](tokenization_seamless_m4t.py_docs.md)

### `transformers.models.nllb.tokenization_nllb.NllbTokenizer.__getstate__`

Occurrences: 1

Context: ...special_tokens(self._tgt_lang)      # Copied from transformers.models.nllb.tokenization_nllb.NllbTokenizer.__getstate__     def __getstate__(self):         state = self....

[View in documentation](tokenization_seamless_m4t.py_docs.md)

### `transformers.models.nllb.tokenization_nllb.NllbTokenizer.__setstate__`

Occurrences: 1

Context: ...l_proto()         return state      # Copied from transformers.models.nllb.tokenization_nllb.NllbTokenizer.__setstate__     def __setstate__(self, d):         self.__dic...

[View in documentation](tokenization_seamless_m4t.py_docs.md)

### `transformers.models.nllb.tokenization_nllb.NllbTokenizer._switch_to_input_mode`

Occurrences: 1

Context: ...rc_texts, tgt_texts, **kwargs)      # Copied from transformers.models.nllb.tokenization_nllb.NllbTokenizer._switch_to_input_mode     def _switch_to_input_mode(self):         retu...

[View in documentation](tokenization_seamless_m4t.py_docs.md)

### `transformers.models.nllb.tokenization_nllb.NllbTokenizer._switch_to_target_mode`

Occurrences: 1

Context: ..._special_tokens(self.src_lang)      # Copied from transformers.models.nllb.tokenization_nllb.NllbTokenizer._switch_to_target_mode     def _switch_to_target_mode(self):         ret...

[View in documentation](tokenization_seamless_m4t.py_docs.md)

### `transformers.models.nllb.tokenization_nllb.NllbTokenizer.build_inputs_with_special_tokens`

Occurrences: 1

Context: ...en(token_ids_1)) + suffix_ones      # Copied from transformers.models.nllb.tokenization_nllb.NllbTokenizer.build_inputs_with_special_tokens     def build_inputs_with_special_tokens(        ...

[View in documentation](tokenization_seamless_m4t.py_docs.md)

### `transformers.models.nllb.tokenization_nllb.NllbTokenizer.create_token_type_ids_from_sequences`

Occurrences: 1

Context: ...ken_ids_1 + self.suffix_tokens      # Copied from transformers.models.nllb.tokenization_nllb.NllbTokenizer.create_token_type_ids_from_sequences     def create_token_type_ids_from_sequences(    ...

[View in documentation](tokenization_seamless_m4t.py_docs.md)

### `transformers.models.nllb.tokenization_nllb.NllbTokenizer.get_special_tokens_mask`

Occurrences: 1

Context: ...special_tokens(self._tgt_lang)      # Copied from transformers.models.nllb.tokenization_nllb.NllbTokenizer.get_special_tokens_mask     def get_special_tokens_mask(         self, to...

[View in documentation](tokenization_seamless_m4t.py_docs.md)

### `transformers.models.nllb.tokenization_nllb.NllbTokenizer.prepare_seq2seq_batch`

Occurrences: 1

Context: ...      return (out_vocab_file,)      # Copied from transformers.models.nllb.tokenization_nllb.NllbTokenizer.prepare_seq2seq_batch with eng_Latn->eng, fra_Latn->fra     def prepare...

[View in documentation](tokenization_seamless_m4t.py_docs.md)

### `transformers.models.nllb.tokenization_nllb.NllbTokenizer.save_vocabulary`

Occurrences: 1

Context: ...ip()         return out_string      # Copied from transformers.models.nllb.tokenization_nllb.NllbTokenizer.save_vocabulary     def save_vocabulary(self, save_directory: str...

[View in documentation](tokenization_seamless_m4t.py_docs.md)

### `transformers.models.nllb.tokenization_nllb.NllbTokenizer.src_lang`

Occurrences: 1

Context: ...eturn_tensors"))      @property     # Copied from transformers.models.nllb.tokenization_nllb.NllbTokenizer.src_lang     def src_lang(self) -> str:         return sel...

[View in documentation](tokenization_seamless_m4t.py_docs.md)

### `transformers.models.t5.tokenization_t5.T5Tokenizer._tokenize`

Occurrences: 1

Context: ...kens[1:]         return tokens      # Copied from transformers.models.t5.tokenization_t5.T5Tokenizer._tokenize     def _tokenize(self, text, **kwargs):         ...

[View in documentation](tokenization_seamless_m4t.py_docs.md)

### `transformers.models.t5.tokenization_t5.T5Tokenizer.get_spm_processor`

Occurrences: 1

Context: ...l.encode(str(self.unk_token)))      # Copied from transformers.models.t5.tokenization_t5.T5Tokenizer.get_spm_processor     def get_spm_processor(self, from_slow=False):...

[View in documentation](tokenization_seamless_m4t.py_docs.md)

### `transformers.models.t5.tokenization_t5.T5Tokenizer.tokenize`

Occurrences: 1

Context: ...odel)         return tokenizer      # Copied from transformers.models.t5.tokenization_t5.T5Tokenizer.tokenize     def tokenize(self, text: "TextInput", **kwarg...

[View in documentation](tokenization_seamless_m4t.py_docs.md)

### `typing`

Occurrences: 1

Context: ...T."""  import os from shutil import copyfile from typing import Any, Optional, Union  import sentencepiece...

[View in documentation](tokenization_seamless_m4t.py_docs.md)

### `unk_token`

Occurrences: 13

Context: ... sequence when built with special tokens.         unk_token (`str`, *optional*, defaults to `"<unk>"`):      ...

[View in documentation](tokenization_seamless_m4t.py_docs.md)

### `unk_token_id`

Occurrences: 3

Context: ... spm_id + self.fairseq_offset if spm_id else self.unk_token_id      def _convert_id_to_token(self, index):      ...

[View in documentation](tokenization_seamless_m4t.py_docs.md)

### `unk_token_length`

Occurrences: 4

Context: ...oder)         return vocab      @property     def unk_token_length(self):         return len(self.sp_model.encode(st...

[View in documentation](tokenization_seamless_m4t.py_docs.md)

### `vocab_file`

Occurrences: 12

Context: ...   SPIECE_UNDERLINE = "▁"   VOCAB_FILES_NAMES = {"vocab_file": "sentencepiece.bpe.model"}   @requires(backends...

[View in documentation](tokenization_seamless_m4t.py_docs.md)

### `vocab_files_names`

Occurrences: 1

Context: ... just as any             other word.     """      vocab_files_names = VOCAB_FILES_NAMES     model_input_names = ["inp...

[View in documentation](tokenization_seamless_m4t.py_docs.md)

### `vocab_size`

Occurrences: 2

Context: ...Proto(self.sp_model_proto)      @property     def vocab_size(self):         return len(self.sp_model)      def...

[View in documentation](tokenization_seamless_m4t.py_docs.md)

### `warning_once`

Occurrences: 2

Context: ...ang_code == self.unk_token_id:             logger.warning_once(                 f"`src_lang={src_lang}` has not ...

[View in documentation](tokenization_seamless_m4t.py_docs.md)

