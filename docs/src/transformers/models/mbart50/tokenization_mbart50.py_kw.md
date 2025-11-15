# Keywords: tokenization_mbart50.py

**File**: `src/transformers/models/mbart50/tokenization_mbart50.py`
**Keywords extracted**: 108

---

## Keyword Index

### `AddedToken`

Occurrences: 2

Context: ...cepiece as spm  from ...tokenization_utils import AddedToken, BatchEncoding, PreTrainedTokenizer from ...utils...

[View in documentation](tokenization_mbart50.py_docs.md)

### `AlbertTokenizer`

Occurrences: 1

Context: ...om transformers.models.albert.tokenization_albert.AlbertTokenizer.convert_tokens_to_string     def convert_tokens_t...

[View in documentation](tokenization_mbart50.py_docs.md)

### `BatchEncoding`

Occurrences: 2

Context: ...pm  from ...tokenization_utils import AddedToken, BatchEncoding, PreTrainedTokenizer from ...utils import logging...

[View in documentation](tokenization_mbart50.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...021 The Facebook AI Research Team Authors and The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](tokenization_mbart50.py_docs.md)

### `IdToPiece`

Occurrences: 1

Context: ...ids_to_tokens[index]         return self.sp_model.IdToPiece(index - self.fairseq_offset)      # Copied from t...

[View in documentation](tokenization_mbart50.py_docs.md)

### `MBart50Tokenizer`

Occurrences: 4

Context: ...ip   @requires(backends=("sentencepiece",)) class MBart50Tokenizer(PreTrainedTokenizer):     """     Construct a MBa...

[View in documentation](tokenization_mbart50.py_docs.md)

### `PieceToId`

Occurrences: 1

Context: ...kens_to_ids[token]         spm_id = self.sp_model.PieceToId(token)          # Need to return unknown token if...

[View in documentation](tokenization_mbart50.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 3

Context: ...enization_utils import AddedToken, BatchEncoding, PreTrainedTokenizer from ...utils import logging from ...utils.import...

[View in documentation](tokenization_mbart50.py_docs.md)

### `SentencePiece`

Occurrences: 2

Context: ... """     Construct a MBart50 tokenizer. Based on [SentencePiece](https://github.com/google/sentencepiece).      T...

[View in documentation](tokenization_mbart50.py_docs.md)

### `SentencePieceProcessor`

Occurrences: 3

Context: ..., *optional*):             Will be passed to the `SentencePieceProcessor.__init__()` method. The [Python wrapper for      ...

[View in documentation](tokenization_mbart50.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...ng is None or tgt_lang is None:             raise ValueError("Translation requires a `src_lang` and a `tgt_lan...

[View in documentation](tokenization_mbart50.py_docs.md)

### `__getstate__`

Occurrences: 1

Context: ..._src_lang_special_tokens(self._src_lang)      def __getstate__(self) -> dict:         state = self.__dict__.copy...

[View in documentation](tokenization_mbart50.py_docs.md)

### `__init__`

Occurrences: 3

Context: ...    Will be passed to the `SentencePieceProcessor.__init__()` method. The [Python wrapper for             Se...

[View in documentation](tokenization_mbart50.py_docs.md)

### `__setstate__`

Occurrences: 1

Context: ...["sp_model"] = None         return state      def __setstate__(self, d: dict) -> None:         self.__dict__ = d...

[View in documentation](tokenization_mbart50.py_docs.md)

### `_build_translation_inputs`

Occurrences: 1

Context: ...ids_0 + token_ids_1 + self.suffix_tokens      def _build_translation_inputs(         self, raw_inputs, return_tensors: str, s...

[View in documentation](tokenization_mbart50.py_docs.md)

### `_convert_id_to_token`

Occurrences: 1

Context: ..._offset if spm_id else self.unk_token_id      def _convert_id_to_token(self, index: int) -> str:         """Converts an ...

[View in documentation](tokenization_mbart50.py_docs.md)

### `_convert_token_to_id`

Occurrences: 1

Context: ...self.sp_model.encode(text, out_type=str)      def _convert_token_to_id(self, token: str) -> int:         """Converts a t...

[View in documentation](tokenization_mbart50.py_docs.md)

### `_switch_to_input_mode`

Occurrences: 1

Context: ...eq_batch(src_texts, tgt_texts, **kwargs)      def _switch_to_input_mode(self):         return self.set_src_lang_special_t...

[View in documentation](tokenization_mbart50.py_docs.md)

### `_switch_to_target_mode`

Occurrences: 1

Context: ...t_src_lang_special_tokens(self.src_lang)      def _switch_to_target_mode(self):         return self.set_tgt_lang_special_t...

[View in documentation](tokenization_mbart50.py_docs.md)

### `_tokenize`

Occurrences: 1

Context: ...ded_tokens_encoder)         return vocab      def _tokenize(self, text: str) -> list[str]:         return sel...

[View in documentation](tokenization_mbart50.py_docs.md)

### `add_special_tokens`

Occurrences: 1

Context: ...lang = src_lang         inputs = self(raw_inputs, add_special_tokens=True, return_tensors=return_tensors, **extra_kwar...

[View in documentation](tokenization_mbart50.py_docs.md)

### `added_tokens_encoder`

Occurrences: 1

Context: ...range(self.vocab_size)}         vocab.update(self.added_tokens_encoder)         return vocab      def _tokenize(self, te...

[View in documentation](tokenization_mbart50.py_docs.md)

### `additional_special_tokens`

Occurrences: 4

Context: ...rgs is None else sp_model_kwargs          kwargs["additional_special_tokens"] = kwargs.get("additional_special_tokens", []) o...

[View in documentation](tokenization_mbart50.py_docs.md)

### `all_special_tokens`

Occurrences: 1

Context: ... sentencepiece model             if token in self.all_special_tokens:                 if not prev_is_special:         ...

[View in documentation](tokenization_mbart50.py_docs.md)

### `already_has_special_tokens`

Occurrences: 4

Context: ...st[int], token_ids_1: Optional[list[int]] = None, already_has_special_tokens: bool = False     ) -> list[int]:         """    ...

[View in documentation](tokenization_mbart50.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ...ILES_NAMES     model_input_names = ["input_ids", "attention_mask"]      prefix_tokens: list[int] = []     suffix_t...

[View in documentation](tokenization_mbart50.py_docs.md)

### `build_inputs_with_special_tokens`

Occurrences: 1

Context: ...+ ([0] * len(token_ids_1)) + suffix_ones      def build_inputs_with_special_tokens(         self, token_ids_0: list[int], token_ids_...

[View in documentation](tokenization_mbart50.py_docs.md)

### `cls_token`

Occurrences: 4

Context: ... of a sequence built with special tokens.         cls_token (`str`, *optional*, defaults to `"<s>"`):        ...

[View in documentation](tokenization_mbart50.py_docs.md)

### `content_spiece_model`

Occurrences: 2

Context: ...open(out_vocab_file, "wb") as fi:                 content_spiece_model = self.sp_model.serialized_model_proto()         ...

[View in documentation](tokenization_mbart50.py_docs.md)

### `convert_ids_to_tokens`

Occurrences: 1

Context: ...ef get_vocab(self) -> dict:         vocab = {self.convert_ids_to_tokens(i): i for i in range(self.vocab_size)}         vo...

[View in documentation](tokenization_mbart50.py_docs.md)

### `convert_tokens_to_ids`

Occurrences: 1

Context: ...nsors, **extra_kwargs)         tgt_lang_id = self.convert_tokens_to_ids(tgt_lang)         inputs["forced_bos_token_id"] =...

[View in documentation](tokenization_mbart50.py_docs.md)

### `convert_tokens_to_string`

Occurrences: 2

Context: ...models.albert.tokenization_albert.AlbertTokenizer.convert_tokens_to_string     def convert_tokens_to_string(self, tokens):  ...

[View in documentation](tokenization_mbart50.py_docs.md)

### `copyfile`

Occurrences: 2

Context: ... under the License.  import os from shutil import copyfile from typing import Any, Optional  import sentence...

[View in documentation](tokenization_mbart50.py_docs.md)

### `cur_lang_code_id`

Occurrences: 5

Context: ...if src_lang is not None else "en_XX"         self.cur_lang_code_id = self.lang_code_to_id[self._src_lang]         se...

[View in documentation](tokenization_mbart50.py_docs.md)

### `current_sub_tokens`

Occurrences: 5

Context: ...of tokens (string) in a single string."""         current_sub_tokens = []         out_string = ""         prev_is_spec...

[View in documentation](tokenization_mbart50.py_docs.md)

### `enable_sampling`

Occurrences: 1

Context: ...other things,             to set:              - `enable_sampling`: Enable subword regularization.             - `n...

[View in documentation](tokenization_mbart50.py_docs.md)

### `eos_token`

Occurrences: 4

Context: ... string representing the target language.         eos_token (`str`, *optional*, defaults to `"</s>"`):       ...

[View in documentation](tokenization_mbart50.py_docs.md)

### `eos_token_id`

Occurrences: 2

Context: ..._lang_code_id]         self.suffix_tokens = [self.eos_token_id]      def set_tgt_lang_special_tokens(self, tgt_l...

[View in documentation](tokenization_mbart50.py_docs.md)

### `extra_kwargs`

Occurrences: 2

Context: ...c_lang: Optional[str], tgt_lang: Optional[str], **extra_kwargs     ):         """Used by translation pipeline, t...

[View in documentation](tokenization_mbart50.py_docs.md)

### `fairseq_ids_to_tokens`

Occurrences: 3

Context: ..._to_ids.update(self.lang_code_to_id)         self.fairseq_ids_to_tokens = {v: k for k, v in self.fairseq_tokens_to_ids.it...

[View in documentation](tokenization_mbart50.py_docs.md)

### `fairseq_offset`

Occurrences: 6

Context: ...ocab and position 3 in the spm vocab         self.fairseq_offset = 1          self.sp_model_size = len(self.sp_mod...

[View in documentation](tokenization_mbart50.py_docs.md)

### `fairseq_tokens_to_ids`

Occurrences: 6

Context: ...o-id alignment for the first 4 token         self.fairseq_tokens_to_ids = {"<s>": 0, "<pad>": 1, "</s>": 2, "<unk>": 3}  ...

[View in documentation](tokenization_mbart50.py_docs.md)

### `filename_prefix`

Occurrences: 3

Context: ...   def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> tuple[str]:         if ...

[View in documentation](tokenization_mbart50.py_docs.md)

### `forced_bos_token_id`

Occurrences: 1

Context: ...f.convert_tokens_to_ids(tgt_lang)         inputs["forced_bos_token_id"] = tgt_lang_id         return inputs      def pr...

[View in documentation](tokenization_mbart50.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ...50Tokenizer      >>> tokenizer = MBart50Tokenizer.from_pretrained("facebook/mbart-large-50", src_lang="en_XX", tgt_...

[View in documentation](tokenization_mbart50.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...s.import_utils import requires   logger = logging.get_logger(__name__)  SPIECE_UNDERLINE = "▁"  VOCAB_FILES_NA...

[View in documentation](tokenization_mbart50.py_docs.md)

### `get_special_tokens_mask`

Occurrences: 2

Context: ...model)          return (out_vocab_file,)      def get_special_tokens_mask(         self, token_ids_0: list[int], token_ids_...

[View in documentation](tokenization_mbart50.py_docs.md)

### `get_vocab`

Occurrences: 1

Context: ...     self.sp_model.Load(self.vocab_file)      def get_vocab(self) -> dict:         vocab = {self.convert_ids_...

[View in documentation](tokenization_mbart50.py_docs.md)

### `id_to_lang_code`

Occurrences: 1

Context: ...te(FAIRSEQ_LANGUAGE_CODES)         }         self.id_to_lang_code = {v: k for k, v in self.lang_code_to_id.items()}...

[View in documentation](tokenization_mbart50.py_docs.md)

### `import_utils`

Occurrences: 1

Context: ...enizer from ...utils import logging from ...utils.import_utils import requires   logger = logging.get_logger(__n...

[View in documentation](tokenization_mbart50.py_docs.md)

### `input_ids`

Occurrences: 2

Context: ...mes = VOCAB_FILES_NAMES     model_input_names = ["input_ids", "attention_mask"]      prefix_tokens: list[int]...

[View in documentation](tokenization_mbart50.py_docs.md)

### `lang_code_to_id`

Occurrences: 8

Context: ...f.sp_model_size = len(self.sp_model)         self.lang_code_to_id = {             code: self.sp_model_size + i + se...

[View in documentation](tokenization_mbart50.py_docs.md)

### `logging`

Occurrences: 2

Context: ...ncoding, PreTrainedTokenizer from ...utils import logging from ...utils.import_utils import requires   logg...

[View in documentation](tokenization_mbart50.py_docs.md)

### `mask_token`

Occurrences: 8

Context: ... batching sequences of different lengths.         mask_token (`str`, *optional*, defaults to `"<mask>"`):     ...

[View in documentation](tokenization_mbart50.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...""      vocab_files_names = VOCAB_FILES_NAMES     model_input_names = ["input_ids", "attention_mask"]      prefix_tok...

[View in documentation](tokenization_mbart50.py_docs.md)

### `model_inputs`

Occurrences: 2

Context: ...că nu există o soluţie militară în Siria"     >>> model_inputs = tokenizer(src_text, text_target=tgt_text, retur...

[View in documentation](tokenization_mbart50.py_docs.md)

### `multiple`

Occurrences: 1

Context: ...oken, which is used when building a sequence from multiple sequences, e.g. two sequences for             seq...

[View in documentation](tokenization_mbart50.py_docs.md)

### `nbest_size`

Occurrences: 6

Context: ...g`: Enable subword regularization.             - `nbest_size`: Sampling parameters for unigram. Invalid for BP...

[View in documentation](tokenization_mbart50.py_docs.md)

### `new_src_lang`

Occurrences: 2

Context: ...lang      @src_lang.setter     def src_lang(self, new_src_lang: str) -> None:         self._src_lang = new_src_l...

[View in documentation](tokenization_mbart50.py_docs.md)

### `out_string`

Occurrences: 5

Context: ...tring."""         current_sub_tokens = []         out_string = ""         prev_is_special = False         for ...

[View in documentation](tokenization_mbart50.py_docs.md)

### `out_type`

Occurrences: 1

Context: ...t[str]:         return self.sp_model.encode(text, out_type=str)      def _convert_token_to_id(self, token: s...

[View in documentation](tokenization_mbart50.py_docs.md)

### `out_vocab_file`

Occurrences: 5

Context: ...hould be a directory")             return         out_vocab_file = os.path.join(             save_directory, (file...

[View in documentation](tokenization_mbart50.py_docs.md)

### `pad_token`

Occurrences: 4

Context: ...set to be this             token instead.         pad_token (`str`, *optional*, defaults to `"<pad>"`):      ...

[View in documentation](tokenization_mbart50.py_docs.md)

### `prefix_ones`

Occurrences: 3

Context: ...dy_has_special_tokens=True             )          prefix_ones = [1] * len(self.prefix_tokens)         suffix_on...

[View in documentation](tokenization_mbart50.py_docs.md)

### `prefix_tokens`

Occurrences: 6

Context: ...nput_names = ["input_ids", "attention_mask"]      prefix_tokens: list[int] = []     suffix_tokens: list[int] = []...

[View in documentation](tokenization_mbart50.py_docs.md)

### `prepare_for_model`

Occurrences: 1

Context: ...dding         special tokens using the tokenizer `prepare_for_model` method.          Args:             token_ids_0 (...

[View in documentation](tokenization_mbart50.py_docs.md)

### `prepare_seq2seq_batch`

Occurrences: 2

Context: ...id"] = tgt_lang_id         return inputs      def prepare_seq2seq_batch(         self,         src_texts: list[str],     ...

[View in documentation](tokenization_mbart50.py_docs.md)

### `prev_is_special`

Occurrences: 4

Context: ...t_sub_tokens = []         out_string = ""         prev_is_special = False         for token in tokens:             ...

[View in documentation](tokenization_mbart50.py_docs.md)

### `raw_inputs`

Occurrences: 2

Context: ...     def _build_translation_inputs(         self, raw_inputs, return_tensors: str, src_lang: Optional[str], tg...

[View in documentation](tokenization_mbart50.py_docs.md)

### `requires`

Occurrences: 3

Context: ... import logging from ...utils.import_utils import requires   logger = logging.get_logger(__name__)  SPIECE_U...

[View in documentation](tokenization_mbart50.py_docs.md)

### `return_tensors`

Occurrences: 4

Context: ...nputs = tokenizer(src_text, text_target=tgt_text, return_tensors="pt")     >>> # model(**model_inputs) should work...

[View in documentation](tokenization_mbart50.py_docs.md)

### `save_directory`

Occurrences: 4

Context: ...out_string.strip()      def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> t...

[View in documentation](tokenization_mbart50.py_docs.md)

### `save_vocabulary`

Occurrences: 1

Context: ...okens)         return out_string.strip()      def save_vocabulary(self, save_directory: str, filename_prefix: Optio...

[View in documentation](tokenization_mbart50.py_docs.md)

### `sentencepiece`

Occurrences: 6

Context: ...copyfile from typing import Any, Optional  import sentencepiece as spm  from ...tokenization_utils import AddedTo...

[View in documentation](tokenization_mbart50.py_docs.md)

### `sep_token`

Occurrences: 4

Context: ...):             The end of sequence token.         sep_token (`str`, *optional*, defaults to `"</s>"`):       ...

[View in documentation](tokenization_mbart50.py_docs.md)

### `serialized_model_proto`

Occurrences: 1

Context: ...             content_spiece_model = self.sp_model.serialized_model_proto()                 fi.write(content_spiece_model) ...

[View in documentation](tokenization_mbart50.py_docs.md)

### `set_src_lang_special_tokens`

Occurrences: 4

Context: ...ng]         self.tgt_lang = tgt_lang         self.set_src_lang_special_tokens(self._src_lang)      @property     def vocab_size...

[View in documentation](tokenization_mbart50.py_docs.md)

### `set_tgt_lang_special_tokens`

Occurrences: 2

Context: ..._switch_to_target_mode(self):         return self.set_tgt_lang_special_tokens(self.tgt_lang)      def set_src_lang_special_toke...

[View in documentation](tokenization_mbart50.py_docs.md)

### `shutil`

Occurrences: 1

Context: ... # limitations under the License.  import os from shutil import copyfile from typing import Any, Optional ...

[View in documentation](tokenization_mbart50.py_docs.md)

### `sp_model`

Occurrences: 14

Context: ...ditional_special_tokens"]         ]          self.sp_model = spm.SentencePieceProcessor(**self.sp_model_kwar...

[View in documentation](tokenization_mbart50.py_docs.md)

### `sp_model_kwargs`

Occurrences: 11

Context: ...oken which the model will try to predict.         sp_model_kwargs (`dict`, *optional*):             Will be passed ...

[View in documentation](tokenization_mbart50.py_docs.md)

### `sp_model_size`

Occurrences: 2

Context: ...cab         self.fairseq_offset = 1          self.sp_model_size = len(self.sp_model)         self.lang_code_to_id...

[View in documentation](tokenization_mbart50.py_docs.md)

### `spm_id`

Occurrences: 3

Context: ... return self.fairseq_tokens_to_ids[token]         spm_id = self.sp_model.PieceToId(token)          # Need ...

[View in documentation](tokenization_mbart50.py_docs.md)

### `src_lang`

Occurrences: 21

Context: ...             Path to the vocabulary file.         src_lang (`str`, *optional*):             A string represe...

[View in documentation](tokenization_mbart50.py_docs.md)

### `src_lang_code`

Occurrences: 2

Context: ... sequence:          - `input_ids` (for encoder) `[src_lang_code] X [eos]`         - `labels`: (for decoder) `[tgt...

[View in documentation](tokenization_mbart50.py_docs.md)

### `src_text`

Occurrences: 2

Context: ...-50", src_lang="en_XX", tgt_lang="ro_RO")     >>> src_text = " UN Chief Says There Is No Military Solution i...

[View in documentation](tokenization_mbart50.py_docs.md)

### `src_texts`

Occurrences: 2

Context: ... def prepare_seq2seq_batch(         self,         src_texts: list[str],         src_lang: str = "en_XX",     ...

[View in documentation](tokenization_mbart50.py_docs.md)

### `suffix_ones`

Occurrences: 3

Context: ...efix_ones = [1] * len(self.prefix_tokens)         suffix_ones = [1] * len(self.suffix_tokens)         if token_...

[View in documentation](tokenization_mbart50.py_docs.md)

### `suffix_tokens`

Occurrences: 6

Context: ...ion_mask"]      prefix_tokens: list[int] = []     suffix_tokens: list[int] = []      def __init__(         self, ...

[View in documentation](tokenization_mbart50.py_docs.md)

### `text_target`

Occurrences: 1

Context: ...Siria"     >>> model_inputs = tokenizer(src_text, text_target=tgt_text, return_tensors="pt")     >>> # model(**...

[View in documentation](tokenization_mbart50.py_docs.md)

### `tgt_lang`

Occurrences: 17

Context: ... string representing the source language.         tgt_lang (`str`, *optional*):             A string represe...

[View in documentation](tokenization_mbart50.py_docs.md)

### `tgt_lang_code`

Occurrences: 2

Context: ...ode] X [eos]`         - `labels`: (for decoder) `[tgt_lang_code] X [eos]`          BOS is never used. Pairs of se...

[View in documentation](tokenization_mbart50.py_docs.md)

### `tgt_lang_id`

Occurrences: 2

Context: ...n_tensors=return_tensors, **extra_kwargs)         tgt_lang_id = self.convert_tokens_to_ids(tgt_lang)         in...

[View in documentation](tokenization_mbart50.py_docs.md)

### `tgt_text`

Occurrences: 2

Context: ...s There Is No Military Solution in Syria"     >>> tgt_text = "Şeful ONU declară că nu există o soluţie milit...

[View in documentation](tokenization_mbart50.py_docs.md)

### `tgt_texts`

Occurrences: 2

Context: ...st[str],         src_lang: str = "en_XX",         tgt_texts: Optional[list[str]] = None,         tgt_lang: st...

[View in documentation](tokenization_mbart50.py_docs.md)

### `tokenization_albert`

Occurrences: 1

Context: ...et)      # Copied from transformers.models.albert.tokenization_albert.AlbertTokenizer.convert_tokens_to_string     def ...

[View in documentation](tokenization_mbart50.py_docs.md)

### `tokenization_utils`

Occurrences: 1

Context: ...y, Optional  import sentencepiece as spm  from ...tokenization_utils import AddedToken, BatchEncoding, PreTrainedToken...

[View in documentation](tokenization_mbart50.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...opout.      Examples:      ```python     >>> from transformers import MBart50Tokenizer      >>> tokenizer = MBar...

[View in documentation](tokenization_mbart50.py_docs.md)

### `transformers.models.albert.tokenization_albert.AlbertTokenizer.convert_tokens_to_string`

Occurrences: 1

Context: ...e(index - self.fairseq_offset)      # Copied from transformers.models.albert.tokenization_albert.AlbertTokenizer.convert_tokens_to_string     def convert_tokens_to_string(self, tokens):  ...

[View in documentation](tokenization_mbart50.py_docs.md)

### `typing`

Occurrences: 1

Context: ...ense.  import os from shutil import copyfile from typing import Any, Optional  import sentencepiece as spm...

[View in documentation](tokenization_mbart50.py_docs.md)

### `unk_token`

Occurrences: 4

Context: ... sequence when built with special tokens.         unk_token (`str`, *optional*, defaults to `"<unk>"`):      ...

[View in documentation](tokenization_mbart50.py_docs.md)

### `unk_token_id`

Occurrences: 1

Context: ... spm_id + self.fairseq_offset if spm_id else self.unk_token_id      def _convert_id_to_token(self, index: int) -...

[View in documentation](tokenization_mbart50.py_docs.md)

### `vocab_file`

Occurrences: 12

Context: ..._)  SPIECE_UNDERLINE = "▁"  VOCAB_FILES_NAMES = {"vocab_file": "sentencepiece.bpe.model"}   FAIRSEQ_LANGUAGE_C...

[View in documentation](tokenization_mbart50.py_docs.md)

### `vocab_files_names`

Occurrences: 1

Context: ...model(**model_inputs) should work     ```"""      vocab_files_names = VOCAB_FILES_NAMES     model_input_names = ["inp...

[View in documentation](tokenization_mbart50.py_docs.md)

### `vocab_size`

Occurrences: 2

Context: ...ial_tokens(self._src_lang)      @property     def vocab_size(self) -> int:         return len(self.sp_model) +...

[View in documentation](tokenization_mbart50.py_docs.md)

