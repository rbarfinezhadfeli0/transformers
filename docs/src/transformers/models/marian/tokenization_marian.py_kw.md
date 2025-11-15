# Keywords: tokenization_marian.py

**File**: `src/transformers/models/marian/tokenization_marian.py`
**Keywords extracted**: 120

---

## Keyword Index

### `FileNotFoundError`

Occurrences: 1

Context: ...urce_lang).normalize         except (ImportError, FileNotFoundError):             warnings.warn("Recommended: pip ins...

[View in documentation](tokenization_marian.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2020 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](tokenization_marian.py_docs.md)

### `ImportError`

Occurrences: 1

Context: ...lizer(self.source_lang).normalize         except (ImportError, FileNotFoundError):             warnings.warn("R...

[View in documentation](tokenization_marian.py_docs.md)

### `KeyError`

Occurrences: 1

Context: ...unk_token) not in self.encoder:             raise KeyError("<unk> token must be in the vocab")         asser...

[View in documentation](tokenization_marian.py_docs.md)

### `MarianForCausalLM`

Occurrences: 2

Context: ...:      ```python     >>> from transformers import MarianForCausalLM, MarianTokenizer      >>> model = MarianForCausal...

[View in documentation](tokenization_marian.py_docs.md)

### `MarianTokenizer`

Occurrences: 4

Context: ...on   @requires(backends=("sentencepiece",)) class MarianTokenizer(PreTrainedTokenizer):     r"""     Construct a Ma...

[View in documentation](tokenization_marian.py_docs.md)

### `MosesPunctNormalizer`

Occurrences: 2

Context: ...:         try:             from sacremoses import MosesPunctNormalizer              self.punc_normalizer = MosesPunctNor...

[View in documentation](tokenization_marian.py_docs.md)

### `Path`

Occurrences: 2

Context: ...son import os import warnings from pathlib import Path from shutil import copyfile from typing import An...

[View in documentation](tokenization_marian.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 3

Context: ... sentencepiece  from ...tokenization_utils import PreTrainedTokenizer from ...utils import logging from ...utils.import...

[View in documentation](tokenization_marian.py_docs.md)

### `SentencePiece`

Occurrences: 5

Context: ... r"""     Construct a Marian tokenizer. Based on [SentencePiece](https://github.com/google/sentencepiece).      T...

[View in documentation](tokenization_marian.py_docs.md)

### `SentencePieceProcessor`

Occurrences: 3

Context: ..., *optional*):             Will be passed to the `SentencePieceProcessor.__init__()` method. The [Python wrapper for      ...

[View in documentation](tokenization_marian.py_docs.md)

### `__getstate__`

Occurrences: 1

Context: ...et_encoder, **self.added_tokens_decoder)      def __getstate__(self) -> dict:         state = self.__dict__.copy...

[View in documentation](tokenization_marian.py_docs.md)

### `__init__`

Occurrences: 3

Context: ...    Will be passed to the `SentencePieceProcessor.__init__()` method. The [Python wrapper for             Se...

[View in documentation](tokenization_marian.py_docs.md)

### `__setstate__`

Occurrences: 1

Context: ...b_file"])         )         return state      def __setstate__(self, d: dict) -> None:         self.__dict__ = d...

[View in documentation](tokenization_marian.py_docs.md)

### `_convert_id_to_token`

Occurrences: 1

Context: ...t_type=str)         return code + pieces      def _convert_id_to_token(self, index: int) -> str:         """Converts an ...

[View in documentation](tokenization_marian.py_docs.md)

### `_convert_token_to_id`

Occurrences: 1

Context: ...urn self.punc_normalizer(x) if x else ""      def _convert_token_to_id(self, token):         return self.current_encoder...

[View in documentation](tokenization_marian.py_docs.md)

### `_setup_normalizer`

Occurrences: 3

Context: ...sing first supported language code.          self._setup_normalizer()          super().__init__(             # bos_to...

[View in documentation](tokenization_marian.py_docs.md)

### `_special_token_mask`

Occurrences: 4

Context: ...         """Just EOS"""         return 1      def _special_token_mask(self, seq):         all_special_ids = set(self.al...

[View in documentation](tokenization_marian.py_docs.md)

### `_switch_to_input_mode`

Occurrences: 1

Context: ...ds_0 + token_ids_1 + [self.eos_token_id]      def _switch_to_input_mode(self):         self.current_spm = self.spm_source...

[View in documentation](tokenization_marian.py_docs.md)

### `_switch_to_target_mode`

Occurrences: 1

Context: ...     self.current_encoder = self.encoder      def _switch_to_target_mode(self):         self.current_spm = self.spm_target...

[View in documentation](tokenization_marian.py_docs.md)

### `_tokenize`

Occurrences: 1

Context: ...end_loc + 2 :]         return code, text      def _tokenize(self, text: str) -> list[str]:         code, text...

[View in documentation](tokenization_marian.py_docs.md)

### `added_tokens_decoder`

Occurrences: 1

Context: ...:         return dict(self.target_encoder, **self.added_tokens_decoder)      def __getstate__(self) -> dict:         sta...

[View in documentation](tokenization_marian.py_docs.md)

### `added_tokens_encoder`

Occurrences: 1

Context: ...b(self):         return dict(self.encoder, **self.added_tokens_encoder)      def get_tgt_vocab(self):         return dic...

[View in documentation](tokenization_marian.py_docs.md)

### `additional_special_tokens`

Occurrences: 1

Context: ...aximum sentence length the model accepts.         additional_special_tokens (`list[str]`, *optional*, defaults to `["<eop>", ...

[View in documentation](tokenization_marian.py_docs.md)

### `all_special_ids`

Occurrences: 4

Context: ...      def _special_token_mask(self, seq):         all_special_ids = set(self.all_special_ids)  # call it once inste...

[View in documentation](tokenization_marian.py_docs.md)

### `all_special_tokens`

Occurrences: 1

Context: ... sentencepiece model             if token in self.all_special_tokens:                 out_string += sp_model.decode_pi...

[View in documentation](tokenization_marian.py_docs.md)

### `already_has_special_tokens`

Occurrences: 2

Context: ..._ids_0: list, token_ids_1: Optional[list] = None, already_has_special_tokens: bool = False     ) -> list[int]:         """Get ...

[View in documentation](tokenization_marian.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ...ILES_NAMES     model_input_names = ["input_ids", "attention_mask"]      def __init__(         self,         source...

[View in documentation](tokenization_marian.py_docs.md)

### `batch_decode`

Occurrences: 2

Context: ... self.decoder.get(index, self.unk_token)      def batch_decode(self, sequences, **kwargs):         """         C...

[View in documentation](tokenization_marian.py_docs.md)

### `bos_token`

Occurrences: 2

Context: ...alizer()          super().__init__(             # bos_token=bos_token,  unused. Start decoding with config.de...

[View in documentation](tokenization_marian.py_docs.md)

### `build_inputs_with_special_tokens`

Occurrences: 1

Context: ..., " ")         return out_string.strip()      def build_inputs_with_special_tokens(self, token_ids_0, token_ids_1=None) -> list[int]...

[View in documentation](tokenization_marian.py_docs.md)

### `clean_up_tokenization_spaces`

Occurrences: 4

Context: ...emove special tokens in the decoding.             clean_up_tokenization_spaces (`bool`, *optional*):                 Whether or ...

[View in documentation](tokenization_marian.py_docs.md)

### `content_spiece_model`

Occurrences: 2

Context: ...n(spm_save_path, "wb") as fi:                     content_spiece_model = spm_model.serialized_model_proto()             ...

[View in documentation](tokenization_marian.py_docs.md)

### `convert_ids_to_tokens`

Occurrences: 1

Context: ...ilar to doing `self.convert_tokens_to_string(self.convert_ids_to_tokens(token_ids))`.          Args:             token_id...

[View in documentation](tokenization_marian.py_docs.md)

### `convert_tokens_to_string`

Occurrences: 2

Context: ...enization spaces.          Similar to doing `self.convert_tokens_to_string(self.convert_ids_to_tokens(token_ids))`.         ...

[View in documentation](tokenization_marian.py_docs.md)

### `copyfile`

Occurrences: 2

Context: ...nings from pathlib import Path from shutil import copyfile from typing import Any, Optional, Union  import s...

[View in documentation](tokenization_marian.py_docs.md)

### `current_encoder`

Occurrences: 5

Context: ...  self.current_spm = self.spm_source         self.current_encoder = self.encoder          # Multilingual target sid...

[View in documentation](tokenization_marian.py_docs.md)

### `current_spm`

Occurrences: 6

Context: ...pm(target_spm, self.sp_model_kwargs)         self.current_spm = self.spm_source         self.current_encoder = ...

[View in documentation](tokenization_marian.py_docs.md)

### `current_sub_tokens`

Occurrences: 5

Context: ...use_source_tokenizer else self.spm_target         current_sub_tokens = []         out_string = ""         for token in...

[View in documentation](tokenization_marian.py_docs.md)

### `decode`

Occurrences: 7

Context: ...ts of token ids into a list of strings by calling decode.          Args:             sequences (`Union[lis...

[View in documentation](tokenization_marian.py_docs.md)

### `decode_pieces`

Occurrences: 2

Context: ...al_tokens:                 out_string += sp_model.decode_pieces(current_sub_tokens) + token + " "                ...

[View in documentation](tokenization_marian.py_docs.md)

### `decoder_start_token_id`

Occurrences: 1

Context: ...en=bos_token,  unused. Start decoding with config.decoder_start_token_id             source_lang=source_lang,             ...

[View in documentation](tokenization_marian.py_docs.md)

### `enable_sampling`

Occurrences: 1

Context: ...other things,             to set:              - `enable_sampling`: Enable subword regularization.             - `n...

[View in documentation](tokenization_marian.py_docs.md)

### `end_loc`

Occurrences: 3

Context: ...  code = []         if text.startswith(">>") and (end_loc := text.find("<<")) != -1:             code.appen...

[View in documentation](tokenization_marian.py_docs.md)

### `eos_token`

Occurrences: 4

Context: ...set to be this             token instead.         eos_token (`str`, *optional*, defaults to `"</s>"`):       ...

[View in documentation](tokenization_marian.py_docs.md)

### `eos_token_id`

Occurrences: 3

Context: ...""Build model inputs from a sequence by appending eos_token_id."""         if token_ids_1 is None:             r...

[View in documentation](tokenization_marian.py_docs.md)

### `filename_prefix`

Occurrences: 9

Context: ...   def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> tuple[str]:         if ...

[View in documentation](tokenization_marian.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...arianTokenizer      >>> model = MarianForCausalLM.from_pretrained("Helsinki-NLP/opus-mt-en-de")     >>> tokenizer =...

[View in documentation](tokenization_marian.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...s.import_utils import requires   logger = logging.get_logger(__name__)  VOCAB_FILES_NAMES = {     "source_spm"...

[View in documentation](tokenization_marian.py_docs.md)

### `get_special_tokens_mask`

Occurrences: 1

Context: ... in all_special_ids else 0 for x in seq]      def get_special_tokens_mask(         self, token_ids_0: list, token_ids_1: Op...

[View in documentation](tokenization_marian.py_docs.md)

### `get_src_vocab`

Occurrences: 2

Context: ... def get_vocab(self) -> dict:         return self.get_src_vocab()      def get_src_vocab(self):         return di...

[View in documentation](tokenization_marian.py_docs.md)

### `get_tgt_vocab`

Occurrences: 1

Context: ...lf.encoder, **self.added_tokens_encoder)      def get_tgt_vocab(self):         return dict(self.target_encoder, *...

[View in documentation](tokenization_marian.py_docs.md)

### `get_vocab`

Occurrences: 1

Context: ...path)          return tuple(saved_files)      def get_vocab(self) -> dict:         return self.get_src_vocab(...

[View in documentation](tokenization_marian.py_docs.md)

### `import_utils`

Occurrences: 1

Context: ...enizer from ...utils import logging from ...utils.import_utils import requires   logger = logging.get_logger(__n...

[View in documentation](tokenization_marian.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ...mes = VOCAB_FILES_NAMES     model_input_names = ["input_ids", "attention_mask"]      def __init__(         se...

[View in documentation](tokenization_marian.py_docs.md)

### `json`

Occurrences: 7

Context: ...sions and # limitations under the License. import json import os import warnings from pathlib import Pat...

[View in documentation](tokenization_marian.py_docs.md)

### `load_json`

Occurrences: 3

Context: ...e_vocabs = separate_vocabs         self.encoder = load_json(vocab)         if str(unk_token) not in self.enco...

[View in documentation](tokenization_marian.py_docs.md)

### `load_spm`

Occurrences: 4

Context: ...odel for pre-processing         self.spm_source = load_spm(source_spm, self.sp_model_kwargs)         self.sp...

[View in documentation](tokenization_marian.py_docs.md)

### `logging`

Occurrences: 2

Context: ...s import PreTrainedTokenizer from ...utils import logging from ...utils.import_utils import requires   logg...

[View in documentation](tokenization_marian.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...""      vocab_files_names = VOCAB_FILES_NAMES     model_input_names = ["input_ids", "attention_mask"]      def __init...

[View in documentation](tokenization_marian.py_docs.md)

### `model_max_length`

Occurrences: 4

Context: ... batching sequences of different lengths.         model_max_length (`int`, *optional*, defaults to 512):            ...

[View in documentation](tokenization_marian.py_docs.md)

### `nbest_size`

Occurrences: 6

Context: ...g`: Enable subword regularization.             - `nbest_size`: Sampling parameters for unigram. Invalid for BP...

[View in documentation](tokenization_marian.py_docs.md)

### `normalize`

Occurrences: 2

Context: ...rmalizer = MosesPunctNormalizer(self.source_lang).normalize         except (ImportError, FileNotFoundError): ...

[View in documentation](tokenization_marian.py_docs.md)

### `num_special_tokens_to_add`

Occurrences: 1

Context: ..._source         self._setup_normalizer()      def num_special_tokens_to_add(self, *args, **kwargs):         """Just EOS"""   ...

[View in documentation](tokenization_marian.py_docs.md)

### `out_src_vocab_file`

Occurrences: 3

Context: ... []          if self.separate_vocabs:             out_src_vocab_file = os.path.join(                 save_directory,  ...

[View in documentation](tokenization_marian.py_docs.md)

### `out_string`

Occurrences: 6

Context: ...pm_target         current_sub_tokens = []         out_string = ""         for token in tokens:             # m...

[View in documentation](tokenization_marian.py_docs.md)

### `out_tgt_vocab_file`

Occurrences: 3

Context: ...B_FILES_NAMES["vocab"],             )             out_tgt_vocab_file = os.path.join(                 save_directory,  ...

[View in documentation](tokenization_marian.py_docs.md)

### `out_type`

Occurrences: 1

Context: ...t)         pieces = self.current_spm.encode(text, out_type=str)         return code + pieces      def _conve...

[View in documentation](tokenization_marian.py_docs.md)

### `out_vocab_file`

Occurrences: 3

Context: ...end(out_tgt_vocab_file)         else:             out_vocab_file = os.path.join(                 save_directory, (...

[View in documentation](tokenization_marian.py_docs.md)

### `pad_token`

Occurrences: 5

Context: ...):             The end of sequence token.         pad_token (`str`, *optional*, defaults to `"<pad>"`):      ...

[View in documentation](tokenization_marian.py_docs.md)

### `pathlib`

Occurrences: 1

Context: ...cense. import json import os import warnings from pathlib import Path from shutil import copyfile from typi...

[View in documentation](tokenization_marian.py_docs.md)

### `punc_normalizer`

Occurrences: 4

Context: ...ses import MosesPunctNormalizer              self.punc_normalizer = MosesPunctNormalizer(self.source_lang).normaliz...

[View in documentation](tokenization_marian.py_docs.md)

### `remove_language_code`

Occurrences: 2

Context: ...n, self.current_encoder[self.unk_token])      def remove_language_code(self, text: str):         """Remove language code...

[View in documentation](tokenization_marian.py_docs.md)

### `requires`

Occurrences: 2

Context: ... import logging from ...utils.import_utils import requires   logger = logging.get_logger(__name__)  VOCAB_FI...

[View in documentation](tokenization_marian.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...uts = tokenizer(src_texts, text_target=tgt_texts, return_tensors="pt", padding=True)      >>> outputs = model(**in...

[View in documentation](tokenization_marian.py_docs.md)

### `sacremoses`

Occurrences: 2

Context: ...p_normalizer(self):         try:             from sacremoses import MosesPunctNormalizer              self.pun...

[View in documentation](tokenization_marian.py_docs.md)

### `save_directory`

Occurrences: 7

Context: ... len(self.encoder)      def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> t...

[View in documentation](tokenization_marian.py_docs.md)

### `save_json`

Occurrences: 4

Context: ...S["target_vocab_file"],             )             save_json(self.encoder, out_src_vocab_file)             sav...

[View in documentation](tokenization_marian.py_docs.md)

### `save_vocabulary`

Occurrences: 1

Context: ...-> int:         return len(self.encoder)      def save_vocabulary(self, save_directory: str, filename_prefix: Optio...

[View in documentation](tokenization_marian.py_docs.md)

### `saved_files`

Occurrences: 7

Context: ...hould be a directory")             return         saved_files = []          if self.separate_vocabs:           ...

[View in documentation](tokenization_marian.py_docs.md)

### `sentencepiece`

Occurrences: 10

Context: ...e from typing import Any, Optional, Union  import sentencepiece  from ...tokenization_utils import PreTrainedToke...

[View in documentation](tokenization_marian.py_docs.md)

### `separate_vocabs`

Occurrences: 8

Context: ..._kwargs: Optional[dict[str, Any]] = None,         separate_vocabs=False,         **kwargs,     ) -> None:         s...

[View in documentation](tokenization_marian.py_docs.md)

### `serialized_model_proto`

Occurrences: 1

Context: ...                 content_spiece_model = spm_model.serialized_model_proto()                     fi.write(content_spiece_mod...

[View in documentation](tokenization_marian.py_docs.md)

### `shutil`

Occurrences: 1

Context: ... os import warnings from pathlib import Path from shutil import copyfile from typing import Any, Optional,...

[View in documentation](tokenization_marian.py_docs.md)

### `skip_special_tokens`

Occurrences: 2

Context: ...obtained using the `__call__` method.             skip_special_tokens (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](tokenization_marian.py_docs.md)

### `source_lang`

Occurrences: 7

Context: ...s the vocabulary for the target language.         source_lang (`str`, *optional*):             A string represe...

[View in documentation](tokenization_marian.py_docs.md)

### `source_spm`

Occurrences: 8

Context: ....get_logger(__name__)  VOCAB_FILES_NAMES = {     "source_spm": "source.spm",     "target_spm": "target.spm",  ...

[View in documentation](tokenization_marian.py_docs.md)

### `sp_model`

Occurrences: 3

Context: ...izer is True, and target spm otherwise"""         sp_model = self.spm_source if self._decode_use_source_toke...

[View in documentation](tokenization_marian.py_docs.md)

### `sp_model_kwargs`

Occurrences: 14

Context: ...nal special tokens used by the tokenizer.         sp_model_kwargs (`dict`, *optional*):             Will be passed ...

[View in documentation](tokenization_marian.py_docs.md)

### `spm_files`

Occurrences: 3

Context: ...      self.target_lang = target_lang         self.spm_files = [source_spm, target_spm]          # load Senten...

[View in documentation](tokenization_marian.py_docs.md)

### `spm_model`

Occurrences: 2

Context: ...e)          for spm_save_filename, spm_orig_path, spm_model in zip(             [VOCAB_FILES_NAMES["source_sp...

[View in documentation](tokenization_marian.py_docs.md)

### `spm_orig_path`

Occurrences: 5

Context: ...d(out_vocab_file)          for spm_save_filename, spm_orig_path, spm_model in zip(             [VOCAB_FILES_NAMES...

[View in documentation](tokenization_marian.py_docs.md)

### `spm_save_filename`

Occurrences: 2

Context: ...  saved_files.append(out_vocab_file)          for spm_save_filename, spm_orig_path, spm_model in zip(             [VO...

[View in documentation](tokenization_marian.py_docs.md)

### `spm_save_path`

Occurrences: 6

Context: ..._source, self.spm_target],         ):             spm_save_path = os.path.join(                 save_directory, (...

[View in documentation](tokenization_marian.py_docs.md)

### `spm_source`

Occurrences: 8

Context: ...ntencePiece model for pre-processing         self.spm_source = load_spm(source_spm, self.sp_model_kwargs)     ...

[View in documentation](tokenization_marian.py_docs.md)

### `spm_target`

Occurrences: 6

Context: ...pm(source_spm, self.sp_model_kwargs)         self.spm_target = load_spm(target_spm, self.sp_model_kwargs)     ...

[View in documentation](tokenization_marian.py_docs.md)

### `src_texts`

Occurrences: 2

Context: ..._pretrained("Helsinki-NLP/opus-mt-en-de")     >>> src_texts = ["I am a small frog.", "Tom asked his teacher f...

[View in documentation](tokenization_marian.py_docs.md)

### `supported_language_codes`

Occurrences: 2

Context: ... in self.target_encoder.items()}             self.supported_language_codes = []         else:             self.decoder = {v:...

[View in documentation](tokenization_marian.py_docs.md)

### `target_encoder`

Occurrences: 5

Context: ...der          if separate_vocabs:             self.target_encoder = load_json(target_vocab_file)             self.d...

[View in documentation](tokenization_marian.py_docs.md)

### `target_lang`

Occurrences: 6

Context: ... string representing the source language.         target_lang (`str`, *optional*):             A string represe...

[View in documentation](tokenization_marian.py_docs.md)

### `target_spm`

Occurrences: 6

Context: ...ES_NAMES = {     "source_spm": "source.spm",     "target_spm": "target.spm",     "vocab": "vocab.json",     "t...

[View in documentation](tokenization_marian.py_docs.md)

### `target_vocab`

Occurrences: 1

Context: ... "vocab": "vocab.json",     "target_vocab_file": "target_vocab.json",     "tokenizer_config_file": "tokenizer_co...

[View in documentation](tokenization_marian.py_docs.md)

### `target_vocab_file`

Occurrences: 7

Context: ...m": "target.spm",     "vocab": "vocab.json",     "target_vocab_file": "target_vocab.json",     "tokenizer_config_file...

[View in documentation](tokenization_marian.py_docs.md)

### `text_target`

Occurrences: 1

Context: ... # optional     >>> inputs = tokenizer(src_texts, text_target=tgt_texts, return_tensors="pt", padding=True)    ...

[View in documentation](tokenization_marian.py_docs.md)

### `tgt_texts`

Occurrences: 2

Context: ...g.", "Tom asked his teacher for advice."]     >>> tgt_texts = ["Ich bin ein kleiner Frosch.", "Tom bat seinen...

[View in documentation](tokenization_marian.py_docs.md)

### `token_ids`

Occurrences: 4

Context: ...decode(sequences, **kwargs)      def decode(self, token_ids, **kwargs):         """         Converts a sequen...

[View in documentation](tokenization_marian.py_docs.md)

### `tokenization_utils`

Occurrences: 1

Context: ...y, Optional, Union  import sentencepiece  from ...tokenization_utils import PreTrainedTokenizer from ...utils import l...

[View in documentation](tokenization_marian.py_docs.md)

### `tokenizer_config`

Occurrences: 3

Context: ...target_vocab.json",     "tokenizer_config_file": "tokenizer_config.json", }   SPIECE_UNDERLINE = "▁"  # Example URL ...

[View in documentation](tokenization_marian.py_docs.md)

### `tokenizer_config_file`

Occurrences: 1

Context: ...   "target_vocab_file": "target_vocab.json",     "tokenizer_config_file": "tokenizer_config.json", }   SPIECE_UNDERLINE =...

[View in documentation](tokenization_marian.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...opout.      Examples:      ```python     >>> from transformers import MarianForCausalLM, MarianTokenizer      >>...

[View in documentation](tokenization_marian.py_docs.md)

### `typing`

Occurrences: 1

Context: ...hlib import Path from shutil import copyfile from typing import Any, Optional, Union  import sentencepiece...

[View in documentation](tokenization_marian.py_docs.md)

### `unk_token`

Occurrences: 7

Context: ... string representing the target language.         unk_token (`str`, *optional*, defaults to `"<unk>"`):      ...

[View in documentation](tokenization_marian.py_docs.md)

### `unk_token_id`

Occurrences: 1

Context: ...ide list comp         all_special_ids.remove(self.unk_token_id)  # <unk> is only sometimes special         retur...

[View in documentation](tokenization_marian.py_docs.md)

### `use_source_tokenizer`

Occurrences: 2

Context: ...available in the `tokenizer_config`).             use_source_tokenizer (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](tokenization_marian.py_docs.md)

### `vocab_files_names`

Occurrences: 1

Context: ... = model(**inputs)  # should work     ```"""      vocab_files_names = VOCAB_FILES_NAMES     model_input_names = ["inp...

[View in documentation](tokenization_marian.py_docs.md)

### `vocab_size`

Occurrences: 1

Context: ...oder = self.target_encoder      @property     def vocab_size(self) -> int:         return len(self.encoder)   ...

[View in documentation](tokenization_marian.py_docs.md)

### `warnings`

Occurrences: 2

Context: ...s under the License. import json import os import warnings from pathlib import Path from shutil import copyf...

[View in documentation](tokenization_marian.py_docs.md)

