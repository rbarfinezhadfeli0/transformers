# Keywords: tokenization_speech_to_text.py

**File**: `src/transformers/models/speech_to_text/tokenization_speech_to_text.py`
**Keywords extracted**: 80

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2021 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](tokenization_speech_to_text.py_docs.md)

### `Path`

Occurrences: 3

Context: ...xt."""  import json import os from pathlib import Path from shutil import copyfile from typing import An...

[View in documentation](tokenization_speech_to_text.py_docs.md)

### `PieceToId`

Occurrences: 1

Context: ...      self.lang_code_to_id = {lang: self.sp_model.PieceToId(f"<lang:{lang}>") for lang in self.langs}        ...

[View in documentation](tokenization_speech_to_text.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 4

Context: ... sentencepiece  from ...tokenization_utils import PreTrainedTokenizer from ...utils import logging from ...utils.import...

[View in documentation](tokenization_speech_to_text.py_docs.md)

### `SentencePiece`

Occurrences: 2

Context: ...       spm_file (`str`):             Path to the [SentencePiece](https://github.com/google/sentencepiece) model f...

[View in documentation](tokenization_speech_to_text.py_docs.md)

### `SentencePieceProcessor`

Occurrences: 3

Context: ..., *optional*):             Will be passed to the `SentencePieceProcessor.__init__()` method. The [Python wrapper for      ...

[View in documentation](tokenization_speech_to_text.py_docs.md)

### `Speech2TextTokenizer`

Occurrences: 2

Context: ...S}   @requires(backends=("sentencepiece",)) class Speech2TextTokenizer(PreTrainedTokenizer):     """     Construct an Sp...

[View in documentation](tokenization_speech_to_text.py_docs.md)

### `__getstate__`

Occurrences: 1

Context: ...+ ([0] * len(token_ids_1)) + suffix_ones      def __getstate__(self) -> dict:         state = self.__dict__.copy...

[View in documentation](tokenization_speech_to_text.py_docs.md)

### `__init__`

Occurrences: 3

Context: ...    Will be passed to the `SentencePieceProcessor.__init__()` method. The [Python wrapper for             Se...

[View in documentation](tokenization_speech_to_text.py_docs.md)

### `__setstate__`

Occurrences: 1

Context: ...["sp_model"] = None         return state      def __setstate__(self, d: dict) -> None:         self.__dict__ = d...

[View in documentation](tokenization_speech_to_text.py_docs.md)

### `_convert_id_to_token`

Occurrences: 1

Context: ...get(token, self.encoder[self.unk_token])      def _convert_id_to_token(self, index: int) -> str:         """Converts an ...

[View in documentation](tokenization_speech_to_text.py_docs.md)

### `_convert_token_to_id`

Occurrences: 1

Context: ...self.sp_model.encode(text, out_type=str)      def _convert_token_to_id(self, token):         return self.encoder.get(tok...

[View in documentation](tokenization_speech_to_text.py_docs.md)

### `_tokenize`

Occurrences: 1

Context: ...     self.prefix_tokens = [lang_code_id]      def _tokenize(self, text: str) -> list[str]:         return sel...

[View in documentation](tokenization_speech_to_text.py_docs.md)

### `added_tokens_encoder`

Occurrences: 1

Context: ...b = self.encoder.copy()         vocab.update(self.added_tokens_encoder)         return vocab      @property     def tgt_...

[View in documentation](tokenization_speech_to_text.py_docs.md)

### `additional_special_tokens`

Occurrences: 7

Context: ...  tgt_lang=None,         lang_codes=None,         additional_special_tokens=None,         sp_model_kwargs: Optional[dict[str,...

[View in documentation](tokenization_speech_to_text.py_docs.md)

### `all_special_tokens`

Occurrences: 1

Context: ... sentencepiece model             if token in self.all_special_tokens:                 decoded = self.sp_model.decode(c...

[View in documentation](tokenization_speech_to_text.py_docs.md)

### `already_has_special_tokens`

Occurrences: 4

Context: ...st[int], token_ids_1: Optional[list[int]] = None, already_has_special_tokens: bool = False     ) -> list[int]:         """    ...

[View in documentation](tokenization_speech_to_text.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ...ILES_NAMES     model_input_names = ["input_ids", "attention_mask"]      prefix_tokens: list[int] = []      def __i...

[View in documentation](tokenization_speech_to_text.py_docs.md)

### `bos_token`

Occurrences: 4

Context: ...thub.com/google/sentencepiece) model file         bos_token (`str`, *optional*, defaults to `"<s>"`):        ...

[View in documentation](tokenization_speech_to_text.py_docs.md)

### `build_inputs_with_special_tokens`

Occurrences: 1

Context: ...ecoded         return out_string.strip()      def build_inputs_with_special_tokens(self, token_ids_0, token_ids_1=None) -> list[int]...

[View in documentation](tokenization_speech_to_text.py_docs.md)

### `content_spiece_model`

Occurrences: 2

Context: ... open(spm_save_path, "wb") as fi:                 content_spiece_model = self.sp_model.serialized_model_proto()         ...

[View in documentation](tokenization_speech_to_text.py_docs.md)

### `convert_tokens_to_string`

Occurrences: 1

Context: ... self.decoder.get(index, self.unk_token)      def convert_tokens_to_string(self, tokens: list[str]) -> str:         """Conve...

[View in documentation](tokenization_speech_to_text.py_docs.md)

### `copyfile`

Occurrences: 2

Context: ...rt os from pathlib import Path from shutil import copyfile from typing import Any, Optional, Union  import s...

[View in documentation](tokenization_speech_to_text.py_docs.md)

### `current_sub_tokens`

Occurrences: 5

Context: ...ngs for sub-words) in a single string."""         current_sub_tokens = []         out_string = ""         for token in...

[View in documentation](tokenization_speech_to_text.py_docs.md)

### `do_lower_case`

Occurrences: 6

Context: ...ot to uppercase the output when decoding.         do_lower_case (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](tokenization_speech_to_text.py_docs.md)

### `do_upper_case`

Occurrences: 8

Context: ... batching sequences of different lengths.         do_upper_case (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](tokenization_speech_to_text.py_docs.md)

### `enable_sampling`

Occurrences: 1

Context: ...other things,             to set:              - `enable_sampling`: Enable subword regularization.             - `n...

[View in documentation](tokenization_speech_to_text.py_docs.md)

### `eos_token`

Occurrences: 4

Context: ...         The beginning of sentence token.         eos_token (`str`, *optional*, defaults to `"</s>"`):       ...

[View in documentation](tokenization_speech_to_text.py_docs.md)

### `eos_token_id`

Occurrences: 3

Context: ...""Build model inputs from a sequence by appending eos_token_id."""         if token_ids_1 is None:             r...

[View in documentation](tokenization_speech_to_text.py_docs.md)

### `filename_prefix`

Occurrences: 5

Context: ...   def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> tuple[str]:         sav...

[View in documentation](tokenization_speech_to_text.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...s.import_utils import requires   logger = logging.get_logger(__name__)  SPIECE_UNDERLINE = "▁"  VOCAB_FILES_NA...

[View in documentation](tokenization_speech_to_text.py_docs.md)

### `get_special_tokens_mask`

Occurrences: 2

Context: ...ds_0 + token_ids_1 + [self.eos_token_id]      def get_special_tokens_mask(         self, token_ids_0: list[int], token_ids_...

[View in documentation](tokenization_speech_to_text.py_docs.md)

### `get_vocab`

Occurrences: 1

Context: ...-> int:         return len(self.encoder)      def get_vocab(self) -> dict:         vocab = self.encoder.copy(...

[View in documentation](tokenization_speech_to_text.py_docs.md)

### `import_utils`

Occurrences: 1

Context: ...enizer from ...utils import logging from ...utils.import_utils import requires   logger = logging.get_logger(__n...

[View in documentation](tokenization_speech_to_text.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ...mes = VOCAB_FILES_NAMES     model_input_names = ["input_ids", "attention_mask"]      prefix_tokens: list[int]...

[View in documentation](tokenization_speech_to_text.py_docs.md)

### `is_dir`

Occurrences: 1

Context: ...ir = Path(save_directory)         assert save_dir.is_dir(), f"{save_directory} should be a directory"     ...

[View in documentation](tokenization_speech_to_text.py_docs.md)

### `json`

Occurrences: 4

Context: ..."Tokenization classes for Speech2Text."""  import json import os from pathlib import Path from shutil im...

[View in documentation](tokenization_speech_to_text.py_docs.md)

### `lang_code_id`

Occurrences: 2

Context: ...[eos, tgt_lang_code] and suffix=[eos]."""         lang_code_id = self.lang_code_to_id[tgt_lang]         self.pre...

[View in documentation](tokenization_speech_to_text.py_docs.md)

### `lang_code_to_id`

Occurrences: 3

Context: ...{lang}>" for lang in self.langs]             self.lang_code_to_id = {lang: self.sp_model.PieceToId(f"<lang:{lang}>"...

[View in documentation](tokenization_speech_to_text.py_docs.md)

### `lang_codes`

Occurrences: 7

Context: ..._lower_case=False,         tgt_lang=None,         lang_codes=None,         additional_special_tokens=None,    ...

[View in documentation](tokenization_speech_to_text.py_docs.md)

### `lang_tokens`

Occurrences: 3

Context: ...lf.langs = LANGUAGES[lang_codes]             self.lang_tokens = [f"<lang:{lang}>" for lang in self.langs]      ...

[View in documentation](tokenization_speech_to_text.py_docs.md)

### `load_json`

Occurrences: 2

Context: ...ower_case = do_lower_case          self.encoder = load_json(vocab_file)         self.decoder = {v: k for k, v...

[View in documentation](tokenization_speech_to_text.py_docs.md)

### `load_spm`

Occurrences: 3

Context: ... self.spm_file = spm_file         self.sp_model = load_spm(spm_file, self.sp_model_kwargs)          if lang_...

[View in documentation](tokenization_speech_to_text.py_docs.md)

### `logging`

Occurrences: 2

Context: ...s import PreTrainedTokenizer from ...utils import logging from ...utils.import_utils import requires   logg...

[View in documentation](tokenization_speech_to_text.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...""      vocab_files_names = VOCAB_FILES_NAMES     model_input_names = ["input_ids", "attention_mask"]      prefix_tok...

[View in documentation](tokenization_speech_to_text.py_docs.md)

### `nbest_size`

Occurrences: 6

Context: ...g`: Enable subword regularization.             - `nbest_size`: Sampling parameters for unigram. Invalid for BP...

[View in documentation](tokenization_speech_to_text.py_docs.md)

### `new_tgt_lang`

Occurrences: 3

Context: ...lang      @tgt_lang.setter     def tgt_lang(self, new_tgt_lang) -> None:         self._tgt_lang = new_tgt_lang  ...

[View in documentation](tokenization_speech_to_text.py_docs.md)

### `out_string`

Occurrences: 4

Context: ...tring."""         current_sub_tokens = []         out_string = ""         for token in tokens:             # m...

[View in documentation](tokenization_speech_to_text.py_docs.md)

### `out_type`

Occurrences: 1

Context: ...t[str]:         return self.sp_model.encode(text, out_type=str)      def _convert_token_to_id(self, token): ...

[View in documentation](tokenization_speech_to_text.py_docs.md)

### `pad_token`

Occurrences: 4

Context: ...set to be this             token instead.         pad_token (`str`, *optional*, defaults to `"<pad>"`):      ...

[View in documentation](tokenization_speech_to_text.py_docs.md)

### `pathlib`

Occurrences: 1

Context: ...s for Speech2Text."""  import json import os from pathlib import Path from shutil import copyfile from typi...

[View in documentation](tokenization_speech_to_text.py_docs.md)

### `prefix_ones`

Occurrences: 3

Context: ...dy_has_special_tokens=True             )          prefix_ones = [1] * len(self.prefix_tokens)         suffix_on...

[View in documentation](tokenization_speech_to_text.py_docs.md)

### `prefix_tokens`

Occurrences: 5

Context: ...nput_names = ["input_ids", "attention_mask"]      prefix_tokens: list[int] = []      def __init__(         self, ...

[View in documentation](tokenization_speech_to_text.py_docs.md)

### `prepare_for_model`

Occurrences: 1

Context: ...dding         special tokens using the tokenizer `prepare_for_model` method.          Args:             token_ids_0 (...

[View in documentation](tokenization_speech_to_text.py_docs.md)

### `requires`

Occurrences: 2

Context: ... import logging from ...utils.import_utils import requires   logger = logging.get_logger(__name__)  SPIECE_U...

[View in documentation](tokenization_speech_to_text.py_docs.md)

### `save_dir`

Occurrences: 4

Context: ...fix: Optional[str] = None) -> tuple[str]:         save_dir = Path(save_directory)         assert save_dir.is...

[View in documentation](tokenization_speech_to_text.py_docs.md)

### `save_directory`

Occurrences: 3

Context: ...f.sp_model_kwargs)      def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> t...

[View in documentation](tokenization_speech_to_text.py_docs.md)

### `save_json`

Occurrences: 2

Context: ....vocab_files_names["spm_file"]         )          save_json(self.encoder, vocab_save_path)          if os.pat...

[View in documentation](tokenization_speech_to_text.py_docs.md)

### `save_vocabulary`

Occurrences: 1

Context: ...spm(self.spm_file, self.sp_model_kwargs)      def save_vocabulary(self, save_directory: str, filename_prefix: Optio...

[View in documentation](tokenization_speech_to_text.py_docs.md)

### `sentencepiece`

Occurrences: 8

Context: ...e from typing import Any, Optional, Union  import sentencepiece  from ...tokenization_utils import PreTrainedToke...

[View in documentation](tokenization_speech_to_text.py_docs.md)

### `serialized_model_proto`

Occurrences: 1

Context: ...             content_spiece_model = self.sp_model.serialized_model_proto()                 fi.write(content_spiece_model) ...

[View in documentation](tokenization_speech_to_text.py_docs.md)

### `set_tgt_lang_special_tokens`

Occurrences: 3

Context: ... is not None else self.langs[0]              self.set_tgt_lang_special_tokens(self._tgt_lang)         else:             self.la...

[View in documentation](tokenization_speech_to_text.py_docs.md)

### `shutil`

Occurrences: 1

Context: ...port json import os from pathlib import Path from shutil import copyfile from typing import Any, Optional,...

[View in documentation](tokenization_speech_to_text.py_docs.md)

### `sp_model`

Occurrences: 8

Context: ...()}         self.spm_file = spm_file         self.sp_model = load_spm(spm_file, self.sp_model_kwargs)       ...

[View in documentation](tokenization_speech_to_text.py_docs.md)

### `sp_model_kwargs`

Occurrences: 13

Context: ... string representing the target language.         sp_model_kwargs (`dict`, *optional*):             Will be passed ...

[View in documentation](tokenization_speech_to_text.py_docs.md)

### `spm_file`

Occurrences: 12

Context: ...ES_NAMES = {     "vocab_file": "vocab.json",     "spm_file": "sentencepiece.bpe.model", }   MAX_MODEL_INPUT_...

[View in documentation](tokenization_speech_to_text.py_docs.md)

### `spm_save_path`

Occurrences: 5

Context: ...vocab_files_names["vocab_file"]         )         spm_save_path = save_dir / (             (filename_prefix + "-"...

[View in documentation](tokenization_speech_to_text.py_docs.md)

### `suffix_ones`

Occurrences: 3

Context: ...efix_ones = [1] * len(self.prefix_tokens)         suffix_ones = [1]         if token_ids_1 is None:            ...

[View in documentation](tokenization_speech_to_text.py_docs.md)

### `tgt_lang`

Occurrences: 11

Context: ...t to lowercase the input when tokenizing.         tgt_lang (`str`, *optional*):             A string represe...

[View in documentation](tokenization_speech_to_text.py_docs.md)

### `tgt_lang_code`

Occurrences: 1

Context: ...kens to the target language setting. prefix=[eos, tgt_lang_code] and suffix=[eos]."""         lang_code_id = self...

[View in documentation](tokenization_speech_to_text.py_docs.md)

### `tokenization_utils`

Occurrences: 1

Context: ...y, Optional, Union  import sentencepiece  from ...tokenization_utils import PreTrainedTokenizer from ...utils import l...

[View in documentation](tokenization_speech_to_text.py_docs.md)

### `typing`

Occurrences: 1

Context: ...hlib import Path from shutil import copyfile from typing import Any, Optional, Union  import sentencepiece...

[View in documentation](tokenization_speech_to_text.py_docs.md)

### `unk_token`

Occurrences: 6

Context: ...):             The end of sentence token.         unk_token (`str`, *optional*, defaults to `"<unk>"`):      ...

[View in documentation](tokenization_speech_to_text.py_docs.md)

### `vocab_file`

Occurrences: 5

Context: ...PIECE_UNDERLINE = "▁"  VOCAB_FILES_NAMES = {     "vocab_file": "vocab.json",     "spm_file": "sentencepiece.bp...

[View in documentation](tokenization_speech_to_text.py_docs.md)

### `vocab_files_names`

Occurrences: 3

Context: ...sed along to [`PreTrainedTokenizer`]     """      vocab_files_names = VOCAB_FILES_NAMES     model_input_names = ["inp...

[View in documentation](tokenization_speech_to_text.py_docs.md)

### `vocab_save_path`

Occurrences: 3

Context: ...f"{save_directory} should be a directory"         vocab_save_path = save_dir / (             (filename_prefix + "-"...

[View in documentation](tokenization_speech_to_text.py_docs.md)

### `vocab_size`

Occurrences: 1

Context: ...       **kwargs,         )      @property     def vocab_size(self) -> int:         return len(self.encoder)   ...

[View in documentation](tokenization_speech_to_text.py_docs.md)

