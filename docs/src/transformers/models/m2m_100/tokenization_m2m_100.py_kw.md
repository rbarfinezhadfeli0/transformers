# Keywords: tokenization_m2m_100.py

**File**: `src/transformers/models/m2m_100/tokenization_m2m_100.py`
**Keywords extracted**: 117

---

## Keyword Index

### `BatchEncoding`

Occurrences: 2

Context: ... sentencepiece  from ...tokenization_utils import BatchEncoding, PreTrainedTokenizer from ...utils import logging...

[View in documentation](tokenization_m2m_100.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2021 The Fairseq Authors and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](tokenization_m2m_100.py_docs.md)

### `M2M100ForConditionalGeneration`

Occurrences: 2

Context: ...:      ```python     >>> from transformers import M2M100ForConditionalGeneration, M2M100Tokenizer      >>> model = M2M100ForCondit...

[View in documentation](tokenization_m2m_100.py_docs.md)

### `M2M100Tokenizer`

Occurrences: 4

Context: ...on   @requires(backends=("sentencepiece",)) class M2M100Tokenizer(PreTrainedTokenizer):     """     Construct an M2...

[View in documentation](tokenization_m2m_100.py_docs.md)

### `Path`

Occurrences: 4

Context: ...00."""  import json import os from pathlib import Path from shutil import copyfile from typing import An...

[View in documentation](tokenization_m2m_100.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 3

Context: ... from ...tokenization_utils import BatchEncoding, PreTrainedTokenizer from ...utils import logging from ...utils.import...

[View in documentation](tokenization_m2m_100.py_docs.md)

### `SentencePiece`

Occurrences: 3

Context: ... """     Construct an M2M100 tokenizer. Based on [SentencePiece](https://github.com/google/sentencepiece).      T...

[View in documentation](tokenization_m2m_100.py_docs.md)

### `SentencePieceProcessor`

Occurrences: 3

Context: ..., *optional*):             Will be passed to the `SentencePieceProcessor.__init__()` method. The [Python wrapper for      ...

[View in documentation](tokenization_m2m_100.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...ng is None or tgt_lang is None:             raise ValueError("Translation requires a `src_lang` and a `tgt_lan...

[View in documentation](tokenization_m2m_100.py_docs.md)

### `__getstate__`

Occurrences: 1

Context: ...ids_0 + token_ids_1 + self.suffix_tokens      def __getstate__(self) -> dict:         state = self.__dict__.copy...

[View in documentation](tokenization_m2m_100.py_docs.md)

### `__init__`

Occurrences: 3

Context: ...    Will be passed to the `SentencePieceProcessor.__init__()` method. The [Python wrapper for             Se...

[View in documentation](tokenization_m2m_100.py_docs.md)

### `__setstate__`

Occurrences: 1

Context: ...["sp_model"] = None         return state      def __setstate__(self, d: dict) -> None:         self.__dict__ = d...

[View in documentation](tokenization_m2m_100.py_docs.md)

### `_build_translation_inputs`

Occurrences: 1

Context: ...eq_batch(src_texts, tgt_texts, **kwargs)      def _build_translation_inputs(self, raw_inputs, src_lang: Optional[str], tgt_la...

[View in documentation](tokenization_m2m_100.py_docs.md)

### `_convert_id_to_token`

Occurrences: 1

Context: ...get(token, self.encoder[self.unk_token])      def _convert_id_to_token(self, index: int) -> str:         """Converts an ...

[View in documentation](tokenization_m2m_100.py_docs.md)

### `_convert_token_to_id`

Occurrences: 1

Context: ...self.sp_model.encode(text, out_type=str)      def _convert_token_to_id(self, token):         if token in self.lang_token...

[View in documentation](tokenization_m2m_100.py_docs.md)

### `_switch_to_input_mode`

Occurrences: 1

Context: ...id"] = tgt_lang_id         return inputs      def _switch_to_input_mode(self):         self.set_src_lang_special_tokens(s...

[View in documentation](tokenization_m2m_100.py_docs.md)

### `_switch_to_target_mode`

Occurrences: 1

Context: ...t_src_lang_special_tokens(self.src_lang)      def _switch_to_target_mode(self):         self.set_tgt_lang_special_tokens(s...

[View in documentation](tokenization_m2m_100.py_docs.md)

### `_tokenize`

Occurrences: 1

Context: ..._src_lang_special_tokens(self._src_lang)      def _tokenize(self, text: str) -> list[str]:         return sel...

[View in documentation](tokenization_m2m_100.py_docs.md)

### `add_special_tokens`

Occurrences: 1

Context: ...lang = src_lang         inputs = self(raw_inputs, add_special_tokens=True, **extra_kwargs)         tgt_lang_id = self....

[View in documentation](tokenization_m2m_100.py_docs.md)

### `added_tokens_encoder`

Occurrences: 2

Context: ...okens and lang_code not in str(token) not in self.added_tokens_encoder:                 additional_special_tokens.append...

[View in documentation](tokenization_m2m_100.py_docs.md)

### `additional_special_tokens`

Occurrences: 6

Context: ... for lang_code in fairseq_language_code}          additional_special_tokens = kwargs.pop("additional_special_tokens", [])    ...

[View in documentation](tokenization_m2m_100.py_docs.md)

### `all_special_tokens`

Occurrences: 1

Context: ... sentencepiece model             if token in self.all_special_tokens:                 out_string += self.sp_model.deco...

[View in documentation](tokenization_m2m_100.py_docs.md)

### `already_has_special_tokens`

Occurrences: 4

Context: ...st[int], token_ids_1: Optional[list[int]] = None, already_has_special_tokens: bool = False     ) -> list[int]:         """    ...

[View in documentation](tokenization_m2m_100.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ...ILES_NAMES     model_input_names = ["input_ids", "attention_mask"]      prefix_tokens: list[int] = []     suffix_t...

[View in documentation](tokenization_m2m_100.py_docs.md)

### `bos_token`

Occurrences: 3

Context: ...    src_lang=None,         tgt_lang=None,         bos_token="<s>",         eos_token="</s>",         sep_toke...

[View in documentation](tokenization_m2m_100.py_docs.md)

### `build_inputs_with_special_tokens`

Occurrences: 1

Context: ...+ ([0] * len(token_ids_1)) + suffix_ones      def build_inputs_with_special_tokens(         self, token_ids_0: list[int], token_ids_...

[View in documentation](tokenization_m2m_100.py_docs.md)

### `content_spiece_model`

Occurrences: 2

Context: ... open(spm_save_path, "wb") as fi:                 content_spiece_model = self.sp_model.serialized_model_proto()         ...

[View in documentation](tokenization_m2m_100.py_docs.md)

### `convert_ids_to_tokens`

Occurrences: 1

Context: ...ef get_vocab(self) -> dict:         vocab = {self.convert_ids_to_tokens(i): i for i in range(self.vocab_size)}         vo...

[View in documentation](tokenization_m2m_100.py_docs.md)

### `convert_tokens_to_string`

Occurrences: 1

Context: ... self.decoder.get(index, self.unk_token)      def convert_tokens_to_string(self, tokens):         """Converts a sequence of ...

[View in documentation](tokenization_m2m_100.py_docs.md)

### `copyfile`

Occurrences: 2

Context: ...rt os from pathlib import Path from shutil import copyfile from typing import Any, Optional, Union  import s...

[View in documentation](tokenization_m2m_100.py_docs.md)

### `cur_lang_id`

Occurrences: 5

Context: ...en"         self.tgt_lang = tgt_lang         self.cur_lang_id = self.get_lang_id(self._src_lang)          self....

[View in documentation](tokenization_m2m_100.py_docs.md)

### `current_sub_tokens`

Occurrences: 5

Context: ...of tokens (string) in a single string."""         current_sub_tokens = []         out_string = ""         for token in...

[View in documentation](tokenization_m2m_100.py_docs.md)

### `decoder_input_ids`

Occurrences: 1

Context: ...(for encoder) `X [eos, src_lang_code]`         - `decoder_input_ids`: (for decoder) `X [eos, tgt_lang_code]`         ...

[View in documentation](tokenization_m2m_100.py_docs.md)

### `enable_sampling`

Occurrences: 1

Context: ...other things,             to set:              - `enable_sampling`: Enable subword regularization.             - `n...

[View in documentation](tokenization_m2m_100.py_docs.md)

### `encoder_size`

Occurrences: 3

Context: ...spm(spm_file, self.sp_model_kwargs)          self.encoder_size = len(self.encoder)          self.lang_token_to_i...

[View in documentation](tokenization_m2m_100.py_docs.md)

### `eos_token`

Occurrences: 4

Context: ... string representing the target language.         eos_token (`str`, *optional*, defaults to `"</s>"`):       ...

[View in documentation](tokenization_m2m_100.py_docs.md)

### `eos_token_id`

Occurrences: 2

Context: ...f.cur_lang_id]         self.suffix_tokens = [self.eos_token_id]      def set_tgt_lang_special_tokens(self, tgt_l...

[View in documentation](tokenization_m2m_100.py_docs.md)

### `extra_kwargs`

Occurrences: 2

Context: ...c_lang: Optional[str], tgt_lang: Optional[str], **extra_kwargs):         """Used by translation pipeline, to pre...

[View in documentation](tokenization_m2m_100.py_docs.md)

### `fairseq_language_code`

Occurrences: 5

Context: ...     self.language_codes = language_codes         fairseq_language_code = FAIRSEQ_LANGUAGE_CODES[language_codes]         ...

[View in documentation](tokenization_m2m_100.py_docs.md)

### `filename_prefix`

Occurrences: 5

Context: ...   def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> tuple[str]:         sav...

[View in documentation](tokenization_m2m_100.py_docs.md)

### `forced_bos_token_id`

Occurrences: 1

Context: ...g_id = self.get_lang_id(tgt_lang)         inputs["forced_bos_token_id"] = tgt_lang_id         return inputs      def _s...

[View in documentation](tokenization_m2m_100.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...r      >>> model = M2M100ForConditionalGeneration.from_pretrained("facebook/m2m100_418M")     >>> tokenizer = M2M10...

[View in documentation](tokenization_m2m_100.py_docs.md)

### `get_lang_id`

Occurrences: 3

Context: ...t_lang = tgt_lang         self.cur_lang_id = self.get_lang_id(self._src_lang)          self.num_madeup_words = ...

[View in documentation](tokenization_m2m_100.py_docs.md)

### `get_lang_token`

Occurrences: 6

Context: ...n fairseq_language_code:             token = self.get_lang_token(lang_code)             if token not in additional...

[View in documentation](tokenization_m2m_100.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...s.import_utils import requires   logger = logging.get_logger(__name__)  SPIECE_UNDERLINE = "▁"  VOCAB_FILES_NA...

[View in documentation](tokenization_m2m_100.py_docs.md)

### `get_special_tokens_mask`

Occurrences: 2

Context: ...okens)         return out_string.strip()      def get_special_tokens_mask(         self, token_ids_0: list[int], token_ids_...

[View in documentation](tokenization_m2m_100.py_docs.md)

### `get_vocab`

Occurrences: 1

Context: ...-> int:         return len(self.encoder)      def get_vocab(self) -> dict:         vocab = {self.convert_ids_...

[View in documentation](tokenization_m2m_100.py_docs.md)

### `id_to_lang_token`

Occurrences: 3

Context: ...in enumerate(fairseq_language_code)}         self.id_to_lang_token = {v: k for k, v in self.lang_token_to_id.items()...

[View in documentation](tokenization_m2m_100.py_docs.md)

### `import_utils`

Occurrences: 1

Context: ...enizer from ...utils import logging from ...utils.import_utils import requires   logger = logging.get_logger(__n...

[View in documentation](tokenization_m2m_100.py_docs.md)

### `input_ids`

Occurrences: 2

Context: ...mes = VOCAB_FILES_NAMES     model_input_names = ["input_ids", "attention_mask"]      prefix_tokens: list[int]...

[View in documentation](tokenization_m2m_100.py_docs.md)

### `is_dir`

Occurrences: 1

Context: ...ir = Path(save_directory)         if not save_dir.is_dir():             raise OSError(f"{save_directory} s...

[View in documentation](tokenization_m2m_100.py_docs.md)

### `json`

Occurrences: 5

Context: ...e. """Tokenization classes for M2M100."""  import json import os from pathlib import Path from shutil im...

[View in documentation](tokenization_m2m_100.py_docs.md)

### `lang_code`

Occurrences: 10

Context: ...anguage_codes]         self.lang_code_to_token = {lang_code: f"__{lang_code}__" for lang_code in fairseq_lang...

[View in documentation](tokenization_m2m_100.py_docs.md)

### `lang_code_to_id`

Occurrences: 1

Context: ...ate(fairseq_language_code)         }         self.lang_code_to_id = {lang_code: self.encoder_size + i for i, lang_c...

[View in documentation](tokenization_m2m_100.py_docs.md)

### `lang_code_to_token`

Occurrences: 2

Context: ...IRSEQ_LANGUAGE_CODES[language_codes]         self.lang_code_to_token = {lang_code: f"__{lang_code}__" for lang_code in...

[View in documentation](tokenization_m2m_100.py_docs.md)

### `lang_token`

Occurrences: 6

Context: ...refix and suffix=[eos, src_lang_code]."""         lang_token = self.get_lang_token(src_lang)         self.cur_...

[View in documentation](tokenization_m2m_100.py_docs.md)

### `lang_token_to_id`

Occurrences: 7

Context: ...lf.encoder_size = len(self.encoder)          self.lang_token_to_id = {             self.get_lang_token(lang_code): s...

[View in documentation](tokenization_m2m_100.py_docs.md)

### `language_codes`

Occurrences: 7

Context: ... batching sequences of different lengths.         language_codes (`str`, *optional*, defaults to `"m2m100"`):     ...

[View in documentation](tokenization_m2m_100.py_docs.md)

### `load_json`

Occurrences: 2

Context: ...lf.vocab_file = vocab_file         self.encoder = load_json(vocab_file)         self.decoder = {v: k for k, v...

[View in documentation](tokenization_m2m_100.py_docs.md)

### `load_spm`

Occurrences: 3

Context: ... self.spm_file = spm_file         self.sp_model = load_spm(spm_file, self.sp_model_kwargs)          self.enc...

[View in documentation](tokenization_m2m_100.py_docs.md)

### `logging`

Occurrences: 2

Context: ...ncoding, PreTrainedTokenizer from ...utils import logging from ...utils.import_utils import requires   logg...

[View in documentation](tokenization_m2m_100.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...""      vocab_files_names = VOCAB_FILES_NAMES     model_input_names = ["input_ids", "attention_mask"]      prefix_tok...

[View in documentation](tokenization_m2m_100.py_docs.md)

### `model_inputs`

Occurrences: 2

Context: ...că nu există o soluţie militară în Siria"     >>> model_inputs = tokenizer(src_text, text_target=tgt_text, retur...

[View in documentation](tokenization_m2m_100.py_docs.md)

### `multiple`

Occurrences: 1

Context: ...oken, which is used when building a sequence from multiple sequences, e.g. two sequences for             seq...

[View in documentation](tokenization_m2m_100.py_docs.md)

### `nbest_size`

Occurrences: 6

Context: ...g`: Enable subword regularization.             - `nbest_size`: Sampling parameters for unigram. Invalid for BP...

[View in documentation](tokenization_m2m_100.py_docs.md)

### `new_src_lang`

Occurrences: 2

Context: ...lang      @src_lang.setter     def src_lang(self, new_src_lang: str) -> None:         self._src_lang = new_src_l...

[View in documentation](tokenization_m2m_100.py_docs.md)

### `num_madeup_words`

Occurrences: 5

Context: ..._kwargs: Optional[dict[str, Any]] = None,         num_madeup_words=8,         **kwargs,     ) -> None:         self....

[View in documentation](tokenization_m2m_100.py_docs.md)

### `out_string`

Occurrences: 4

Context: ...tring."""         current_sub_tokens = []         out_string = ""         for token in tokens:             # m...

[View in documentation](tokenization_m2m_100.py_docs.md)

### `out_type`

Occurrences: 1

Context: ...t[str]:         return self.sp_model.encode(text, out_type=str)      def _convert_token_to_id(self, token): ...

[View in documentation](tokenization_m2m_100.py_docs.md)

### `pad_token`

Occurrences: 4

Context: ...set to be this             token instead.         pad_token (`str`, *optional*, defaults to `"<pad>"`):      ...

[View in documentation](tokenization_m2m_100.py_docs.md)

### `pathlib`

Occurrences: 1

Context: ...lasses for M2M100."""  import json import os from pathlib import Path from shutil import copyfile from typi...

[View in documentation](tokenization_m2m_100.py_docs.md)

### `prefix_ones`

Occurrences: 3

Context: ...dy_has_special_tokens=True             )          prefix_ones = [1] * len(self.prefix_tokens)         suffix_on...

[View in documentation](tokenization_m2m_100.py_docs.md)

### `prefix_tokens`

Occurrences: 6

Context: ...nput_names = ["input_ids", "attention_mask"]      prefix_tokens: list[int] = []     suffix_tokens: list[int] = []...

[View in documentation](tokenization_m2m_100.py_docs.md)

### `prepare_for_model`

Occurrences: 1

Context: ...dding         special tokens using the tokenizer `prepare_for_model` method.          Args:             token_ids_0 (...

[View in documentation](tokenization_m2m_100.py_docs.md)

### `prepare_seq2seq_batch`

Occurrences: 2

Context: ...tr(vocab_save_path), str(spm_save_path))      def prepare_seq2seq_batch(         self,         src_texts: list[str],     ...

[View in documentation](tokenization_m2m_100.py_docs.md)

### `raw_inputs`

Occurrences: 2

Context: ...*kwargs)      def _build_translation_inputs(self, raw_inputs, src_lang: Optional[str], tgt_lang: Optional[str]...

[View in documentation](tokenization_m2m_100.py_docs.md)

### `requires`

Occurrences: 3

Context: ... import logging from ...utils.import_utils import requires   logger = logging.get_logger(__name__)  SPIECE_U...

[View in documentation](tokenization_m2m_100.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...nputs = tokenizer(src_text, text_target=tgt_text, return_tensors="pt")     >>> outputs = model(**model_inputs)  # ...

[View in documentation](tokenization_m2m_100.py_docs.md)

### `save_dir`

Occurrences: 4

Context: ...fix: Optional[str] = None) -> tuple[str]:         save_dir = Path(save_directory)         if not save_dir.is...

[View in documentation](tokenization_m2m_100.py_docs.md)

### `save_directory`

Occurrences: 3

Context: ...f.sp_model_kwargs)      def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> t...

[View in documentation](tokenization_m2m_100.py_docs.md)

### `save_json`

Occurrences: 2

Context: ....vocab_files_names["spm_file"]         )          save_json(self.encoder, vocab_save_path)          if os.pat...

[View in documentation](tokenization_m2m_100.py_docs.md)

### `save_vocabulary`

Occurrences: 1

Context: ...spm(self.spm_file, self.sp_model_kwargs)      def save_vocabulary(self, save_directory: str, filename_prefix: Optio...

[View in documentation](tokenization_m2m_100.py_docs.md)

### `sentencepiece`

Occurrences: 9

Context: ...e from typing import Any, Optional, Union  import sentencepiece  from ...tokenization_utils import BatchEncoding,...

[View in documentation](tokenization_m2m_100.py_docs.md)

### `sep_token`

Occurrences: 4

Context: ...):             The end of sequence token.         sep_token (`str`, *optional*, defaults to `"</s>"`):       ...

[View in documentation](tokenization_m2m_100.py_docs.md)

### `serialized_model_proto`

Occurrences: 1

Context: ...             content_spiece_model = self.sp_model.serialized_model_proto()                 fi.write(content_spiece_model) ...

[View in documentation](tokenization_m2m_100.py_docs.md)

### `set_src_lang_special_tokens`

Occurrences: 5

Context: ...rds,             **kwargs,         )         self.set_src_lang_special_tokens(self._src_lang)      @property     def vocab_size...

[View in documentation](tokenization_m2m_100.py_docs.md)

### `set_tgt_lang_special_tokens`

Occurrences: 2

Context: ...   def _switch_to_target_mode(self):         self.set_tgt_lang_special_tokens(self.tgt_lang)      def set_src_lang_special_toke...

[View in documentation](tokenization_m2m_100.py_docs.md)

### `shutil`

Occurrences: 1

Context: ...port json import os from pathlib import Path from shutil import copyfile from typing import Any, Optional,...

[View in documentation](tokenization_m2m_100.py_docs.md)

### `sp_model`

Occurrences: 7

Context: ...()}         self.spm_file = spm_file         self.sp_model = load_spm(spm_file, self.sp_model_kwargs)       ...

[View in documentation](tokenization_m2m_100.py_docs.md)

### `sp_model_kwargs`

Occurrences: 13

Context: ...Should be one of `"m2m100"` or `"wmt21"`.         sp_model_kwargs (`dict`, *optional*):             Will be passed ...

[View in documentation](tokenization_m2m_100.py_docs.md)

### `spm_file`

Occurrences: 12

Context: ...ES_NAMES = {     "vocab_file": "vocab.json",     "spm_file": "sentencepiece.bpe.model",     "tokenizer_confi...

[View in documentation](tokenization_m2m_100.py_docs.md)

### `spm_save_path`

Occurrences: 5

Context: ...vocab_files_names["vocab_file"]         )         spm_save_path = save_dir / (             (filename_prefix + "-"...

[View in documentation](tokenization_m2m_100.py_docs.md)

### `src_lang`

Occurrences: 22

Context: ...that             contains the vocabulary.         src_lang (`str`, *optional*):             A string represe...

[View in documentation](tokenization_m2m_100.py_docs.md)

### `src_lang_code`

Occurrences: 2

Context: ...ce:          - `input_ids` (for encoder) `X [eos, src_lang_code]`         - `decoder_input_ids`: (for decoder) `X...

[View in documentation](tokenization_m2m_100.py_docs.md)

### `src_text`

Occurrences: 2

Context: ...m100_418M", src_lang="en", tgt_lang="ro")     >>> src_text = " UN Chief Says There Is No Military Solution i...

[View in documentation](tokenization_m2m_100.py_docs.md)

### `src_texts`

Occurrences: 2

Context: ... def prepare_seq2seq_batch(         self,         src_texts: list[str],         src_lang: str = "en",        ...

[View in documentation](tokenization_m2m_100.py_docs.md)

### `suffix_ones`

Occurrences: 3

Context: ...efix_ones = [1] * len(self.prefix_tokens)         suffix_ones = [1] * len(self.suffix_tokens)         if token_...

[View in documentation](tokenization_m2m_100.py_docs.md)

### `suffix_tokens`

Occurrences: 6

Context: ...ion_mask"]      prefix_tokens: list[int] = []     suffix_tokens: list[int] = []      def __init__(         self, ...

[View in documentation](tokenization_m2m_100.py_docs.md)

### `text_target`

Occurrences: 1

Context: ...Siria"     >>> model_inputs = tokenizer(src_text, text_target=tgt_text, return_tensors="pt")     >>> outputs = ...

[View in documentation](tokenization_m2m_100.py_docs.md)

### `tgt_lang`

Occurrences: 17

Context: ... string representing the source language.         tgt_lang (`str`, *optional*):             A string represe...

[View in documentation](tokenization_m2m_100.py_docs.md)

### `tgt_lang_code`

Occurrences: 2

Context: ...    - `decoder_input_ids`: (for decoder) `X [eos, tgt_lang_code]`          BOS is never used. Pairs of sequences ...

[View in documentation](tokenization_m2m_100.py_docs.md)

### `tgt_lang_id`

Occurrences: 2

Context: ... add_special_tokens=True, **extra_kwargs)         tgt_lang_id = self.get_lang_id(tgt_lang)         inputs["forc...

[View in documentation](tokenization_m2m_100.py_docs.md)

### `tgt_text`

Occurrences: 2

Context: ...s There Is No Military Solution in Syria"     >>> tgt_text = "Şeful ONU declară că nu există o soluţie milit...

[View in documentation](tokenization_m2m_100.py_docs.md)

### `tgt_texts`

Occurrences: 2

Context: ... list[str],         src_lang: str = "en",         tgt_texts: Optional[list[str]] = None,         tgt_lang: st...

[View in documentation](tokenization_m2m_100.py_docs.md)

### `tokenization_utils`

Occurrences: 1

Context: ...y, Optional, Union  import sentencepiece  from ...tokenization_utils import BatchEncoding, PreTrainedTokenizer from .....

[View in documentation](tokenization_m2m_100.py_docs.md)

### `tokenizer_config`

Occurrences: 1

Context: ...cepiece.bpe.model",     "tokenizer_config_file": "tokenizer_config.json", }   # fmt: off FAIRSEQ_LANGUAGE_CODES = { ...

[View in documentation](tokenization_m2m_100.py_docs.md)

### `tokenizer_config_file`

Occurrences: 1

Context: ...,     "spm_file": "sentencepiece.bpe.model",     "tokenizer_config_file": "tokenizer_config.json", }   # fmt: off FAIRSEQ...

[View in documentation](tokenization_m2m_100.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...opout.      Examples:      ```python     >>> from transformers import M2M100ForConditionalGeneration, M2M100Toke...

[View in documentation](tokenization_m2m_100.py_docs.md)

### `typing`

Occurrences: 1

Context: ...hlib import Path from shutil import copyfile from typing import Any, Optional, Union  import sentencepiece...

[View in documentation](tokenization_m2m_100.py_docs.md)

### `unk_token`

Occurrences: 6

Context: ... of a sequence built with special tokens.         unk_token (`str`, *optional*, defaults to `"<unk>"`):      ...

[View in documentation](tokenization_m2m_100.py_docs.md)

### `vocab_file`

Occurrences: 7

Context: ...PIECE_UNDERLINE = "▁"  VOCAB_FILES_NAMES = {     "vocab_file": "vocab.json",     "spm_file": "sentencepiece.bp...

[View in documentation](tokenization_m2m_100.py_docs.md)

### `vocab_files_names`

Occurrences: 3

Context: ...el(**model_inputs)  # should work     ```"""      vocab_files_names = VOCAB_FILES_NAMES     model_input_names = ["inp...

[View in documentation](tokenization_m2m_100.py_docs.md)

### `vocab_save_path`

Occurrences: 3

Context: ..."{save_directory} should be a directory")         vocab_save_path = save_dir / (             (filename_prefix + "-"...

[View in documentation](tokenization_m2m_100.py_docs.md)

### `vocab_size`

Occurrences: 2

Context: ...ial_tokens(self._src_lang)      @property     def vocab_size(self) -> int:         return len(self.encoder)   ...

[View in documentation](tokenization_m2m_100.py_docs.md)

