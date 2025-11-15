# Keywords: tokenization_plbart.py

**File**: `src/transformers/models/plbart/tokenization_plbart.py`
**Keywords extracted**: 116

---

## Keyword Index

### `AddedToken`

Occurrences: 2

Context: ...cepiece as spm  from ...tokenization_utils import AddedToken, BatchEncoding, PreTrainedTokenizer from ...utils...

[View in documentation](tokenization_plbart.py_docs.md)

### `BatchEncoding`

Occurrences: 2

Context: ...pm  from ...tokenization_utils import AddedToken, BatchEncoding, PreTrainedTokenizer from ...utils import logging...

[View in documentation](tokenization_plbart.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...LP, The Facebook AI Research Team Authors and The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](tokenization_plbart.py_docs.md)

### `IdToPiece`

Occurrences: 1

Context: ...ids_to_tokens[index]         return self.sp_model.IdToPiece(index - self.fairseq_offset)      def convert_tok...

[View in documentation](tokenization_plbart.py_docs.md)

### `LoadFromSerializedProto`

Occurrences: 1

Context: ...sor(**self.sp_model_kwargs)         self.sp_model.LoadFromSerializedProto(self.sp_model_proto)      @property     def vocab...

[View in documentation](tokenization_plbart.py_docs.md)

### `PLBartTokenizer`

Occurrences: 4

Context: ... }   @requires(backends=("sentencepiece",)) class PLBartTokenizer(PreTrainedTokenizer):     """     Construct an PL...

[View in documentation](tokenization_plbart.py_docs.md)

### `PieceToId`

Occurrences: 1

Context: ...kens_to_ids[token]         spm_id = self.sp_model.PieceToId(token)          # Need to return unknown token if...

[View in documentation](tokenization_plbart.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 2

Context: ...enization_utils import AddedToken, BatchEncoding, PreTrainedTokenizer from ...utils import logging from ...utils.import...

[View in documentation](tokenization_plbart.py_docs.md)

### `RobertaTokenizer`

Occurrences: 1

Context: ...onstruct an PLBART tokenizer.      Adapted from [`RobertaTokenizer`] and [`XLNetTokenizer`]. Based on     [SentenceP...

[View in documentation](tokenization_plbart.py_docs.md)

### `SentencePiece`

Occurrences: 2

Context: ...Tokenizer`] and [`XLNetTokenizer`]. Based on     [SentencePiece](https://github.com/google/sentencepiece).      T...

[View in documentation](tokenization_plbart.py_docs.md)

### `SentencePieceProcessor`

Occurrences: 3

Context: ..., *optional*):             Will be passed to the `SentencePieceProcessor.__init__()` method. The [Python wrapper for      ...

[View in documentation](tokenization_plbart.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...ng is None or tgt_lang is None:             raise ValueError("Translation requires a `src_lang` and a `tgt_lan...

[View in documentation](tokenization_plbart.py_docs.md)

### `__getstate__`

Occurrences: 1

Context: ..._src_lang_special_tokens(self._src_lang)      def __getstate__(self):         state = self.__dict__.copy()      ...

[View in documentation](tokenization_plbart.py_docs.md)

### `__init__`

Occurrences: 3

Context: ...    Will be passed to the `SentencePieceProcessor.__init__()` method. The [Python wrapper for             Se...

[View in documentation](tokenization_plbart.py_docs.md)

### `__setstate__`

Occurrences: 1

Context: ...lized_model_proto()         return state      def __setstate__(self, d):         self.__dict__ = d          # fo...

[View in documentation](tokenization_plbart.py_docs.md)

### `_build_translation_inputs`

Occurrences: 1

Context: ...0 + sep + sep + token_ids_1 + sep) * [0]      def _build_translation_inputs(         self, raw_inputs, return_tensors: str, s...

[View in documentation](tokenization_plbart.py_docs.md)

### `_convert_id_to_token`

Occurrences: 1

Context: ..._offset if spm_id else self.unk_token_id      def _convert_id_to_token(self, index):         """Converts an index (integ...

[View in documentation](tokenization_plbart.py_docs.md)

### `_convert_lang_code_special_format`

Occurrences: 10

Context: ...None else sp_model_kwargs         src_lang = self._convert_lang_code_special_format(src_lang)         tgt_lang = self._convert_lang_c...

[View in documentation](tokenization_plbart.py_docs.md)

### `_convert_token_to_id`

Occurrences: 1

Context: ...self.sp_model.encode(text, out_type=str)      def _convert_token_to_id(self, token):         """Converts a token (str) i...

[View in documentation](tokenization_plbart.py_docs.md)

### `_switch_to_input_mode`

Occurrences: 1

Context: ...eq_batch(src_texts, tgt_texts, **kwargs)      def _switch_to_input_mode(self):         return self.set_src_lang_special_t...

[View in documentation](tokenization_plbart.py_docs.md)

### `_switch_to_target_mode`

Occurrences: 1

Context: ...t_src_lang_special_tokens(self.src_lang)      def _switch_to_target_mode(self):         return self.set_tgt_lang_special_t...

[View in documentation](tokenization_plbart.py_docs.md)

### `_tokenize`

Occurrences: 1

Context: ...ded_tokens_encoder)         return vocab      def _tokenize(self, text: str) -> list[str]:         return sel...

[View in documentation](tokenization_plbart.py_docs.md)

### `add_special_tokens`

Occurrences: 1

Context: ...ormat(tgt_lang)         inputs = self(raw_inputs, add_special_tokens=True, return_tensors=return_tensors, **extra_kwar...

[View in documentation](tokenization_plbart.py_docs.md)

### `added_tokens_encoder`

Occurrences: 1

Context: ...range(self.vocab_size)}         vocab.update(self.added_tokens_encoder)         return vocab      def _tokenize(self, te...

[View in documentation](tokenization_plbart.py_docs.md)

### `additional_special_tokens`

Occurrences: 4

Context: ..._kwargs: Optional[dict[str, Any]] = None,         additional_special_tokens=None,         clean_up_tokenization_spaces=True, ...

[View in documentation](tokenization_plbart.py_docs.md)

### `already_has_special_tokens`

Occurrences: 4

Context: ...st[int], token_ids_1: Optional[list[int]] = None, already_has_special_tokens: bool = False     ) -> list[int]:         """    ...

[View in documentation](tokenization_plbart.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ...ILES_NAMES     model_input_names = ["input_ids", "attention_mask"]      prefix_tokens: list[int] = []     suffix_t...

[View in documentation](tokenization_plbart.py_docs.md)

### `bos_token`

Occurrences: 4

Context: ... string representing the target language.         bos_token (`str`, *optional*, defaults to `"<s>"`):        ...

[View in documentation](tokenization_plbart.py_docs.md)

### `build_inputs_with_special_tokens`

Occurrences: 1

Context: ...+ ([0] * len(token_ids_1)) + suffix_ones      def build_inputs_with_special_tokens(         self, token_ids_0: list[int], token_ids_...

[View in documentation](tokenization_plbart.py_docs.md)

### `clean_up_tokenization_spaces`

Occurrences: 3

Context: ...,         additional_special_tokens=None,         clean_up_tokenization_spaces=True,         **kwargs,     ):         # Mask tok...

[View in documentation](tokenization_plbart.py_docs.md)

### `cls_token`

Occurrences: 4

Context: ... of a sequence built with special tokens.         cls_token (`str`, *optional*, defaults to `"<s>"`):        ...

[View in documentation](tokenization_plbart.py_docs.md)

### `cls_token_id`

Occurrences: 1

Context: ...    sep = [self.sep_token_id]         cls = [self.cls_token_id]          if token_ids_1 is None:             ret...

[View in documentation](tokenization_plbart.py_docs.md)

### `content_spiece_model`

Occurrences: 2

Context: ...open(out_vocab_file, "wb") as fi:                 content_spiece_model = self.sp_model.serialized_model_proto()         ...

[View in documentation](tokenization_plbart.py_docs.md)

### `convert_ids_to_tokens`

Occurrences: 1

Context: ...s      def get_vocab(self):         vocab = {self.convert_ids_to_tokens(i): i for i in range(self.vocab_size)}         vo...

[View in documentation](tokenization_plbart.py_docs.md)

### `convert_tokens_to_ids`

Occurrences: 1

Context: ...nsors, **extra_kwargs)         tgt_lang_id = self.convert_tokens_to_ids(self.tgt_lang)         inputs["forced_bos_token_i...

[View in documentation](tokenization_plbart.py_docs.md)

### `convert_tokens_to_string`

Occurrences: 1

Context: ...l.IdToPiece(index - self.fairseq_offset)      def convert_tokens_to_string(self, tokens):         """Converts a sequence of ...

[View in documentation](tokenization_plbart.py_docs.md)

### `copyfile`

Occurrences: 2

Context: ... under the License.  import os from shutil import copyfile from typing import Any, Optional  import sentence...

[View in documentation](tokenization_plbart.py_docs.md)

### `create_token_type_ids_from_sequences`

Occurrences: 1

Context: ...ids_0 + token_ids_1 + self.suffix_tokens      def create_token_type_ids_from_sequences(         self, token_ids_0: list[int], token_ids_...

[View in documentation](tokenization_plbart.py_docs.md)

### `cur_lang_code`

Occurrences: 6

Context: ...t_lang_code_special_format(src_lang)         self.cur_lang_code = self.lang_code_to_id[src_lang] if src_lang is n...

[View in documentation](tokenization_plbart.py_docs.md)

### `cur_lang_code_id`

Occurrences: 2

Context: ...       self._src_lang = src_lang             self.cur_lang_code_id = (                 self.lang_code_to_id[self._sr...

[View in documentation](tokenization_plbart.py_docs.md)

### `decoder_input_ids`

Occurrences: 1

Context: ...(for encoder) `X [eos, src_lang_code]`         - `decoder_input_ids`: (for decoder) `X [eos, tgt_lang_code]`         ...

[View in documentation](tokenization_plbart.py_docs.md)

### `enable_sampling`

Occurrences: 1

Context: ... other things,             to set:             - `enable_sampling`: Enable subword regularization.             - `n...

[View in documentation](tokenization_plbart.py_docs.md)

### `eos_token`

Occurrences: 4

Context: ...             The start of sequence token.         eos_token (`str`, *optional*, defaults to `"</s>"`):       ...

[View in documentation](tokenization_plbart.py_docs.md)

### `eos_token_id`

Occurrences: 4

Context: ... not None:             self.suffix_tokens = [self.eos_token_id, self.cur_lang_code]         else:             se...

[View in documentation](tokenization_plbart.py_docs.md)

### `example_python_phrase`

Occurrences: 2

Context: ...XX", src_lang="python", tgt_lang="en_XX")     >>> example_python_phrase = "def maximum(a,b,c):NEW_LINE_INDENTreturn max([...

[View in documentation](tokenization_plbart.py_docs.md)

### `expected_translation_english`

Occurrences: 2

Context: ...,b,c):NEW_LINE_INDENTreturn max([a,b,c])"     >>> expected_translation_english = "Returns the maximum value of a b c."     >>> i...

[View in documentation](tokenization_plbart.py_docs.md)

### `extra_kwargs`

Occurrences: 2

Context: ...c_lang: Optional[str], tgt_lang: Optional[str], **extra_kwargs     ):         """Used by translation pipeline, t...

[View in documentation](tokenization_plbart.py_docs.md)

### `fairseq_ids_to_tokens`

Occurrences: 3

Context: ..._to_ids.update(self.lang_code_to_id)         self.fairseq_ids_to_tokens = {v: k for k, v in self.fairseq_tokens_to_ids.it...

[View in documentation](tokenization_plbart.py_docs.md)

### `fairseq_language_codes`

Occurrences: 2

Context: ...    self.language_codes = language_codes          fairseq_language_codes = FAIRSEQ_LANGUAGE_CODES[self.language_codes]    ...

[View in documentation](tokenization_plbart.py_docs.md)

### `fairseq_offset`

Occurrences: 7

Context: ...ocab and position 3 in the spm vocab         self.fairseq_offset = 1          self.sp_model_size = len(self.sp_mod...

[View in documentation](tokenization_plbart.py_docs.md)

### `fairseq_tokens_to_ids`

Occurrences: 6

Context: ...o-id alignment for the first 4 token         self.fairseq_tokens_to_ids = {"<s>": 0, "<pad>": 1, "</s>": 2, "<unk>": 3}  ...

[View in documentation](tokenization_plbart.py_docs.md)

### `filename_prefix`

Occurrences: 3

Context: ...   def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> tuple[str]:         if ...

[View in documentation](tokenization_plbart.py_docs.md)

### `forced_bos_token_id`

Occurrences: 1

Context: ...vert_tokens_to_ids(self.tgt_lang)         inputs["forced_bos_token_id"] = tgt_lang_id         return inputs      def ge...

[View in documentation](tokenization_plbart.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ...artTokenizer      >>> tokenizer = PLBartTokenizer.from_pretrained("uclanlp/plbart-python-en_XX", src_lang="python",...

[View in documentation](tokenization_plbart.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...s.import_utils import requires   logger = logging.get_logger(__name__)  SPIECE_UNDERLINE = "▁"  VOCAB_FILES_NA...

[View in documentation](tokenization_plbart.py_docs.md)

### `get_special_tokens_mask`

Occurrences: 2

Context: ..._src_lang_special_tokens(self._src_lang)      def get_special_tokens_mask(         self, token_ids_0: list[int], token_ids_...

[View in documentation](tokenization_plbart.py_docs.md)

### `get_vocab`

Occurrences: 1

Context: ...id"] = tgt_lang_id         return inputs      def get_vocab(self):         vocab = {self.convert_ids_to_token...

[View in documentation](tokenization_plbart.py_docs.md)

### `id_to_lang_code`

Occurrences: 1

Context: ...te(fairseq_language_codes)         }         self.id_to_lang_code = {v: k for k, v in self.lang_code_to_id.items()}...

[View in documentation](tokenization_plbart.py_docs.md)

### `import_utils`

Occurrences: 1

Context: ...enizer from ...utils import logging from ...utils.import_utils import requires   logger = logging.get_logger(__n...

[View in documentation](tokenization_plbart.py_docs.md)

### `input_ids`

Occurrences: 2

Context: ...mes = VOCAB_FILES_NAMES     model_input_names = ["input_ids", "attention_mask"]      prefix_tokens: list[int]...

[View in documentation](tokenization_plbart.py_docs.md)

### `lang_code_to_id`

Occurrences: 11

Context: ...f.sp_model_size = len(self.sp_model)         self.lang_code_to_id = {             code: self.sp_model_size + i + se...

[View in documentation](tokenization_plbart.py_docs.md)

### `language_codes`

Occurrences: 10

Context: ...one for the             downstream tasks.         language_codes (`str`, *optional*, defaults to `"base"`):       ...

[View in documentation](tokenization_plbart.py_docs.md)

### `logging`

Occurrences: 2

Context: ...ncoding, PreTrainedTokenizer from ...utils import logging from ...utils.import_utils import requires   logg...

[View in documentation](tokenization_plbart.py_docs.md)

### `mask_token`

Occurrences: 8

Context: ... batching sequences of different lengths.         mask_token(`str`, *optional*, defaults to `"<mask>"`):      ...

[View in documentation](tokenization_plbart.py_docs.md)

### `maximum`

Occurrences: 2

Context: ...ang="en_XX")     >>> example_python_phrase = "def maximum(a,b,c):NEW_LINE_INDENTreturn max([a,b,c])"     >>...

[View in documentation](tokenization_plbart.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...""      vocab_files_names = VOCAB_FILES_NAMES     model_input_names = ["input_ids", "attention_mask"]      prefix_tok...

[View in documentation](tokenization_plbart.py_docs.md)

### `multiple`

Occurrences: 1

Context: ...oken, which is used when building a sequence from multiple sequences, e.g. two sequences for             seq...

[View in documentation](tokenization_plbart.py_docs.md)

### `nbest_size`

Occurrences: 6

Context: ...g`: Enable subword regularization.             - `nbest_size`: Sampling parameters for unigram. Invalid for BP...

[View in documentation](tokenization_plbart.py_docs.md)

### `new_src_lang`

Occurrences: 4

Context: ...lang      @src_lang.setter     def src_lang(self, new_src_lang: str) -> None:         new_src_lang = self._conve...

[View in documentation](tokenization_plbart.py_docs.md)

### `out_string`

Occurrences: 2

Context: ...ngs for sub-words) in a single string."""         out_string = "".join(tokens).replace(SPIECE_UNDERLINE, " ")....

[View in documentation](tokenization_plbart.py_docs.md)

### `out_type`

Occurrences: 1

Context: ...t[str]:         return self.sp_model.encode(text, out_type=str)      def _convert_token_to_id(self, token): ...

[View in documentation](tokenization_plbart.py_docs.md)

### `out_vocab_file`

Occurrences: 5

Context: ...hould be a directory")             return         out_vocab_file = os.path.join(             save_directory, (file...

[View in documentation](tokenization_plbart.py_docs.md)

### `pad_token`

Occurrences: 4

Context: ...set to be this             token instead.         pad_token (`str`, *optional*, defaults to `"<pad>"`):      ...

[View in documentation](tokenization_plbart.py_docs.md)

### `prefix_ones`

Occurrences: 3

Context: ...dy_has_special_tokens=True             )          prefix_ones = [1] * len(self.prefix_tokens)         suffix_on...

[View in documentation](tokenization_plbart.py_docs.md)

### `prefix_tokens`

Occurrences: 6

Context: ...nput_names = ["input_ids", "attention_mask"]      prefix_tokens: list[int] = []     suffix_tokens: list[int] = []...

[View in documentation](tokenization_plbart.py_docs.md)

### `prepare_for_model`

Occurrences: 1

Context: ...dding         special tokens using the tokenizer `prepare_for_model` method.          Args:             token_ids_0 (...

[View in documentation](tokenization_plbart.py_docs.md)

### `prepare_seq2seq_batch`

Occurrences: 2

Context: ...model)          return (out_vocab_file,)      def prepare_seq2seq_batch(         self,         src_texts: list[str],     ...

[View in documentation](tokenization_plbart.py_docs.md)

### `raw_inputs`

Occurrences: 2

Context: ...     def _build_translation_inputs(         self, raw_inputs, return_tensors: str, src_lang: Optional[str], tg...

[View in documentation](tokenization_plbart.py_docs.md)

### `requires`

Occurrences: 3

Context: ... import logging from ...utils.import_utils import requires   logger = logging.get_logger(__name__)  SPIECE_U...

[View in documentation](tokenization_plbart.py_docs.md)

### `return_tensors`

Occurrences: 4

Context: ...phrase, text_target=expected_translation_english, return_tensors="pt")     ```"""      vocab_files_names = VOCAB_F...

[View in documentation](tokenization_plbart.py_docs.md)

### `save_directory`

Occurrences: 4

Context: ... return out_string      def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> t...

[View in documentation](tokenization_plbart.py_docs.md)

### `save_vocabulary`

Occurrences: 1

Context: ..., " ").strip()         return out_string      def save_vocabulary(self, save_directory: str, filename_prefix: Optio...

[View in documentation](tokenization_plbart.py_docs.md)

### `sentencepiece`

Occurrences: 5

Context: ...copyfile from typing import Any, Optional  import sentencepiece as spm  from ...tokenization_utils import AddedTo...

[View in documentation](tokenization_plbart.py_docs.md)

### `sep_token`

Occurrences: 4

Context: ...):             The end of sequence token.         sep_token (`str`, *optional*, defaults to `"</s>"`):       ...

[View in documentation](tokenization_plbart.py_docs.md)

### `sep_token_id`

Occurrences: 1

Context: ...: List of zeros.         """          sep = [self.sep_token_id]         cls = [self.cls_token_id]          if to...

[View in documentation](tokenization_plbart.py_docs.md)

### `serialized_model_proto`

Occurrences: 2

Context: ...e         state["sp_model_proto"] = self.sp_model.serialized_model_proto()         return state      def __setstate__(self...

[View in documentation](tokenization_plbart.py_docs.md)

### `set_src_lang_special_tokens`

Occurrences: 4

Context: ... )          self.tgt_lang = tgt_lang         self.set_src_lang_special_tokens(self._src_lang)      def __getstate__(self):     ...

[View in documentation](tokenization_plbart.py_docs.md)

### `set_tgt_lang_special_tokens`

Occurrences: 2

Context: ..._switch_to_target_mode(self):         return self.set_tgt_lang_special_tokens(self.tgt_lang)      def set_src_lang_special_toke...

[View in documentation](tokenization_plbart.py_docs.md)

### `shutil`

Occurrences: 1

Context: ... # limitations under the License.  import os from shutil import copyfile from typing import Any, Optional ...

[View in documentation](tokenization_plbart.py_docs.md)

### `sp_model`

Occurrences: 14

Context: ..._lang_code_special_format(tgt_lang)          self.sp_model = spm.SentencePieceProcessor(**self.sp_model_kwar...

[View in documentation](tokenization_plbart.py_docs.md)

### `sp_model_kwargs`

Occurrences: 11

Context: .... Should be one of `"base"` or `"multi"`.         sp_model_kwargs (`dict`, *optional*):             Will be passed ...

[View in documentation](tokenization_plbart.py_docs.md)

### `sp_model_proto`

Occurrences: 2

Context: ...)         state["sp_model"] = None         state["sp_model_proto"] = self.sp_model.serialized_model_proto()       ...

[View in documentation](tokenization_plbart.py_docs.md)

### `sp_model_size`

Occurrences: 2

Context: ...cab         self.fairseq_offset = 1          self.sp_model_size = len(self.sp_model)         self.lang_code_to_id...

[View in documentation](tokenization_plbart.py_docs.md)

### `spm_id`

Occurrences: 3

Context: ... return self.fairseq_tokens_to_ids[token]         spm_id = self.sp_model.PieceToId(token)          # Need ...

[View in documentation](tokenization_plbart.py_docs.md)

### `src_lang`

Occurrences: 27

Context: ...             Path to the vocabulary file.         src_lang (`str`, *optional*):             A string represe...

[View in documentation](tokenization_plbart.py_docs.md)

### `src_lang_code`

Occurrences: 2

Context: ...ce:          - `input_ids` (for encoder) `X [eos, src_lang_code]`         - `decoder_input_ids`: (for decoder) `X...

[View in documentation](tokenization_plbart.py_docs.md)

### `src_texts`

Occurrences: 2

Context: ... def prepare_seq2seq_batch(         self,         src_texts: list[str],         src_lang: str = "en_XX",     ...

[View in documentation](tokenization_plbart.py_docs.md)

### `suffix_ones`

Occurrences: 3

Context: ...efix_ones = [1] * len(self.prefix_tokens)         suffix_ones = [1] * len(self.suffix_tokens)         if token_...

[View in documentation](tokenization_plbart.py_docs.md)

### `suffix_tokens`

Occurrences: 8

Context: ...ion_mask"]      prefix_tokens: list[int] = []     suffix_tokens: list[int] = []      def __init__(         self, ...

[View in documentation](tokenization_plbart.py_docs.md)

### `text_target`

Occurrences: 1

Context: ...    >>> inputs = tokenizer(example_python_phrase, text_target=expected_translation_english, return_tensors="pt"...

[View in documentation](tokenization_plbart.py_docs.md)

### `tgt_lang`

Occurrences: 19

Context: ... string representing the source language.         tgt_lang (`str`, *optional*):             A string represe...

[View in documentation](tokenization_plbart.py_docs.md)

### `tgt_lang_code`

Occurrences: 2

Context: ...    - `decoder_input_ids`: (for decoder) `X [eos, tgt_lang_code]`          BOS is never used. Pairs of sequences ...

[View in documentation](tokenization_plbart.py_docs.md)

### `tgt_lang_id`

Occurrences: 2

Context: ...n_tensors=return_tensors, **extra_kwargs)         tgt_lang_id = self.convert_tokens_to_ids(self.tgt_lang)      ...

[View in documentation](tokenization_plbart.py_docs.md)

### `tgt_texts`

Occurrences: 2

Context: ...st[str],         src_lang: str = "en_XX",         tgt_texts: Optional[list[str]] = None,         tgt_lang: st...

[View in documentation](tokenization_plbart.py_docs.md)

### `tokenization_utils`

Occurrences: 1

Context: ...y, Optional  import sentencepiece as spm  from ...tokenization_utils import AddedToken, BatchEncoding, PreTrainedToken...

[View in documentation](tokenization_plbart.py_docs.md)

### `tokenizer_file`

Occurrences: 4

Context: ...AMES = {"vocab_file": "sentencepiece.bpe.model", "tokenizer_file": "tokenizer.json"}   FAIRSEQ_LANGUAGE_CODES = { ...

[View in documentation](tokenization_plbart.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...opout.      Examples:      ```python     >>> from transformers import PLBartTokenizer      >>> tokenizer = PLBar...

[View in documentation](tokenization_plbart.py_docs.md)

### `typing`

Occurrences: 1

Context: ...ense.  import os from shutil import copyfile from typing import Any, Optional  import sentencepiece as spm...

[View in documentation](tokenization_plbart.py_docs.md)

### `unk_token`

Occurrences: 4

Context: ...en used as the first token for all tasks.         unk_token (`str`, *optional*, defaults to `"<unk>"`):      ...

[View in documentation](tokenization_plbart.py_docs.md)

### `unk_token_id`

Occurrences: 1

Context: ... spm_id + self.fairseq_offset if spm_id else self.unk_token_id      def _convert_id_to_token(self, index):      ...

[View in documentation](tokenization_plbart.py_docs.md)

### `vocab_file`

Occurrences: 11

Context: ..._)  SPIECE_UNDERLINE = "▁"  VOCAB_FILES_NAMES = {"vocab_file": "sentencepiece.bpe.model", "tokenizer_file": "t...

[View in documentation](tokenization_plbart.py_docs.md)

### `vocab_files_names`

Occurrences: 1

Context: ...ion_english, return_tensors="pt")     ```"""      vocab_files_names = VOCAB_FILES_NAMES     model_input_names = ["inp...

[View in documentation](tokenization_plbart.py_docs.md)

### `vocab_size`

Occurrences: 2

Context: ...Proto(self.sp_model_proto)      @property     def vocab_size(self):         if self.language_codes == "base": ...

[View in documentation](tokenization_plbart.py_docs.md)

