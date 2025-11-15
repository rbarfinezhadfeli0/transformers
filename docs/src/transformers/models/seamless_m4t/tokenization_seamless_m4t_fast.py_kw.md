# Keywords: tokenization_seamless_m4t_fast.py

**File**: `src/transformers/models/seamless_m4t/tokenization_seamless_m4t_fast.py`
**Keywords extracted**: 115

---

## Keyword Index

### `AddedToken`

Occurrences: 1

Context: ...ial_tokens (tuple or list of `str` or `tokenizers.AddedToken`, *optional*):             A tuple or a list of a...

[View in documentation](tokenization_seamless_m4t_fast.py_docs.md)

### `BatchEncoding`

Occurrences: 2

Context: ...ocessors  from ...tokenization_utils import (     BatchEncoding,     PreTokenizedInput,     TextInput, ) from ......

[View in documentation](tokenization_seamless_m4t_fast.py_docs.md)

### `HuggingFace`

Occurrences: 2

Context: ...# coding=utf-8 # Copyright 2023 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](tokenization_seamless_m4t_fast.py_docs.md)

### `NllbTokenizer`

Occurrences: 1

Context: ...d from transformers.models.nllb.tokenization_nllb.NllbTokenizer.src_lang     def src_lang(self) -> str:         r...

[View in documentation](tokenization_seamless_m4t_fast.py_docs.md)

### `NllbTokenizerFast`

Occurrences: 5

Context: ...m transformers.models.nllb.tokenization_nllb_fast.NllbTokenizerFast.create_token_type_ids_from_sequences     def crea...

[View in documentation](tokenization_seamless_m4t_fast.py_docs.md)

### `Optional`

Occurrences: 16

Context: ...os from shutil import copyfile from typing import Optional, Union  from tokenizers import processors  from ....

[View in documentation](tokenization_seamless_m4t_fast.py_docs.md)

### `PaddingStrategy`

Occurrences: 3

Context: ...port PreTrainedTokenizerFast from ...utils import PaddingStrategy, is_sentencepiece_available, logging   if is_sent...

[View in documentation](tokenization_seamless_m4t_fast.py_docs.md)

### `PreTokenizedInput`

Occurrences: 9

Context: ...okenization_utils import (     BatchEncoding,     PreTokenizedInput,     TextInput, ) from ...tokenization_utils_fast...

[View in documentation](tokenization_seamless_m4t_fast.py_docs.md)

### `PreTrainedTokenizerFast`

Occurrences: 4

Context: ...xtInput, ) from ...tokenization_utils_fast import PreTrainedTokenizerFast from ...utils import PaddingStrategy, is_sentence...

[View in documentation](tokenization_seamless_m4t_fast.py_docs.md)

### `SeamlessM4TTokenizer`

Occurrences: 3

Context: ...ble():     from .tokenization_seamless_m4t import SeamlessM4TTokenizer else:     SeamlessM4TTokenizer = None  logger = l...

[View in documentation](tokenization_seamless_m4t_fast.py_docs.md)

### `SeamlessM4TTokenizerFast`

Occurrences: 4

Context: ...del", "tokenizer_file": "tokenizer.json"}   class SeamlessM4TTokenizerFast(PreTrainedTokenizerFast):     """     Construct a...

[View in documentation](tokenization_seamless_m4t_fast.py_docs.md)

### `TemplateProcessing`

Occurrences: 2

Context: ...      self._tokenizer.post_processor = processors.TemplateProcessing(             single=prefix_tokens_str + ["$A"] + ...

[View in documentation](tokenization_seamless_m4t_fast.py_docs.md)

### `TextInput`

Occurrences: 9

Context: ...t (     BatchEncoding,     PreTokenizedInput,     TextInput, ) from ...tokenization_utils_fast import PreTrai...

[View in documentation](tokenization_seamless_m4t_fast.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...ng is None or tgt_lang is None:             raise ValueError("Translation requires a `src_lang` and a `tgt_lan...

[View in documentation](tokenization_seamless_m4t_fast.py_docs.md)

### `__call__`

Occurrences: 3

Context: ...zer._tgt_lang)          return tokenizer      def __call__(         self,         text: Optional[Union[TextI...

[View in documentation](tokenization_seamless_m4t_fast.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...] = []     suffix_tokens: list[int] = []      def __init__(         self,         vocab_file=None,         t...

[View in documentation](tokenization_seamless_m4t_fast.py_docs.md)

### `_build_translation_inputs`

Occurrences: 1

Context: ...0 + sep + sep + token_ids_1 + sep) * [0]      def _build_translation_inputs(         self, raw_inputs, return_tensors: str, s...

[View in documentation](tokenization_seamless_m4t_fast.py_docs.md)

### `_from_pretrained`

Occurrences: 2

Context: ...eturn (out_vocab_file,)      @classmethod     def _from_pretrained(         cls,         resolved_vocab_files,      ...

[View in documentation](tokenization_seamless_m4t_fast.py_docs.md)

### `_switch_to_input_mode`

Occurrences: 2

Context: ...els.nllb.tokenization_nllb_fast.NllbTokenizerFast._switch_to_input_mode     def _switch_to_input_mode(self):         retu...

[View in documentation](tokenization_seamless_m4t_fast.py_docs.md)

### `_switch_to_target_mode`

Occurrences: 2

Context: ...els.nllb.tokenization_nllb_fast.NllbTokenizerFast._switch_to_target_mode     def _switch_to_target_mode(self):         ret...

[View in documentation](tokenization_seamless_m4t_fast.py_docs.md)

### `add_special_tokens`

Occurrences: 1

Context: ...lang = src_lang         inputs = self(raw_inputs, add_special_tokens=True, return_tensors=return_tensors, **extra_kwar...

[View in documentation](tokenization_seamless_m4t_fast.py_docs.md)

### `additional_special_tokens`

Occurrences: 4

Context: ...o use as target language for translation.         additional_special_tokens (tuple or list of `str` or `tokenizers.AddedToken...

[View in documentation](tokenization_seamless_m4t_fast.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ...TTokenizer     model_input_names = ["input_ids", "attention_mask"]      prefix_tokens: list[int] = []     suffix_t...

[View in documentation](tokenization_seamless_m4t_fast.py_docs.md)

### `bos_token`

Occurrences: 4

Context: ...er file to use instead of the vocab file.         bos_token (`str`, *optional*, defaults to `"<s>"`):        ...

[View in documentation](tokenization_seamless_m4t_fast.py_docs.md)

### `build_inputs_with_special_tokens`

Occurrences: 1

Context: ..._tgt_lang_special_tokens(self._tgt_lang)      def build_inputs_with_special_tokens(         self, token_ids_0: list[int], token_ids_...

[View in documentation](tokenization_seamless_m4t_fast.py_docs.md)

### `cache_dir`

Occurrences: 3

Context: ...        *init_inputs,         token=None,         cache_dir=None,         local_files_only=False,         _co...

[View in documentation](tokenization_seamless_m4t_fast.py_docs.md)

### `can_save_slow_tokenizer`

Occurrences: 1

Context: ...l[str] = None) -> tuple[str]:         if not self.can_save_slow_tokenizer:             raise ValueError(                 "Y...

[View in documentation](tokenization_seamless_m4t_fast.py_docs.md)

### `cls_token`

Occurrences: 5

Context: ...g of             sequence. The token used is the `cls_token`.              </Tip>          eos_token (`str`, ...

[View in documentation](tokenization_seamless_m4t_fast.py_docs.md)

### `cls_token_id`

Occurrences: 1

Context: ...    sep = [self.sep_token_id]         cls = [self.cls_token_id]          if token_ids_1 is None:             ret...

[View in documentation](tokenization_seamless_m4t_fast.py_docs.md)

### `convert_ids_to_tokens`

Occurrences: 4

Context: ...f.eos_token_id]          prefix_tokens_str = self.convert_ids_to_tokens(self.prefix_tokens)         suffix_tokens_str = s...

[View in documentation](tokenization_seamless_m4t_fast.py_docs.md)

### `convert_tokens_to_ids`

Occurrences: 3

Context: ...ng = f"__{tgt_lang}__"         tgt_lang_id = self.convert_tokens_to_ids(tgt_lang)         inputs["forced_bos_token_id"] =...

[View in documentation](tokenization_seamless_m4t_fast.py_docs.md)

### `copyfile`

Occurrences: 2

Context: ...for SeamlessM4T."""  import os from shutil import copyfile from typing import Optional, Union  from tokenize...

[View in documentation](tokenization_seamless_m4t_fast.py_docs.md)

### `create_token_type_ids_from_sequences`

Occurrences: 2

Context: ...els.nllb.tokenization_nllb_fast.NllbTokenizerFast.create_token_type_ids_from_sequences     def create_token_type_ids_from_sequences(    ...

[View in documentation](tokenization_seamless_m4t_fast.py_docs.md)

### `cur_lang_code`

Occurrences: 6

Context: ...ng_code], suffix = [eos]         """         self.cur_lang_code = self.convert_tokens_to_ids(src_lang)          i...

[View in documentation](tokenization_seamless_m4t_fast.py_docs.md)

### `decoder_input_ids`

Occurrences: 1

Context: ...for encoder) `[src_lang_code] X [eos]`         - `decoder_input_ids`: (for decoder) `[eos, tgt_lang_code] X [eos]`   ...

[View in documentation](tokenization_seamless_m4t_fast.py_docs.md)

### `do_not_pad`

Occurrences: 1

Context: ...t is not provided.                 - `False` or `'do_not_pad'` (default): No padding (i.e., can output a batch...

[View in documentation](tokenization_seamless_m4t_fast.py_docs.md)

### `eos_token`

Occurrences: 4

Context: ... is the `cls_token`.              </Tip>          eos_token (`str`, *optional*, defaults to `"</s>"`):       ...

[View in documentation](tokenization_seamless_m4t_fast.py_docs.md)

### `eos_token_id`

Occurrences: 3

Context: ...cur_lang_code]         self.suffix_tokens = [self.eos_token_id]          prefix_tokens_str = self.convert_ids_to...

[View in documentation](tokenization_seamless_m4t_fast.py_docs.md)

### `example_english_phrase`

Occurrences: 2

Context: ... src_lang="eng", tgt_lang="fra"     ... )     >>> example_english_phrase = " UN Chief Says There Is No Military Solution i...

[View in documentation](tokenization_seamless_m4t_fast.py_docs.md)

### `expected_translation_french`

Occurrences: 2

Context: ...s There Is No Military Solution in Syria"     >>> expected_translation_french = "Le chef de l'ONU affirme qu'il n'y a pas de so...

[View in documentation](tokenization_seamless_m4t_fast.py_docs.md)

### `extra_kwargs`

Occurrences: 2

Context: ...c_lang: Optional[str], tgt_lang: Optional[str], **extra_kwargs     ):         """Used by translation pipeline, t...

[View in documentation](tokenization_seamless_m4t_fast.py_docs.md)

### `filename_prefix`

Occurrences: 3

Context: ...   def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> tuple[str]:         if ...

[View in documentation](tokenization_seamless_m4t_fast.py_docs.md)

### `forced_bos_token_id`

Occurrences: 1

Context: ...f.convert_tokens_to_ids(tgt_lang)         inputs["forced_bos_token_id"] = tgt_lang_id         return inputs      # Copi...

[View in documentation](tokenization_seamless_m4t_fast.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ...ast      >>> tokenizer = SeamlessM4TTokenizerFast.from_pretrained(     ...     "facebook/hf-seamless-m4t-medium", s...

[View in documentation](tokenization_seamless_m4t_fast.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...    SeamlessM4TTokenizer = None  logger = logging.get_logger(__name__)  VOCAB_FILES_NAMES = {"vocab_file": "se...

[View in documentation](tokenization_seamless_m4t_fast.py_docs.md)

### `init_configuration`

Occurrences: 2

Context: ...s,         pretrained_model_name_or_path,         init_configuration,         *init_inputs,         token=None,       ...

[View in documentation](tokenization_seamless_m4t_fast.py_docs.md)

### `init_inputs`

Occurrences: 2

Context: ...ame_or_path,         init_configuration,         *init_inputs,         token=None,         cache_dir=None,     ...

[View in documentation](tokenization_seamless_m4t_fast.py_docs.md)

### `init_kwargs`

Occurrences: 2

Context: ...he unknown token id."             )          self.init_kwargs["src_lang"] = src_lang          self.prefix_token...

[View in documentation](tokenization_seamless_m4t_fast.py_docs.md)

### `input_ids`

Occurrences: 2

Context: ... = SeamlessM4TTokenizer     model_input_names = ["input_ids", "attention_mask"]      prefix_tokens: list[int]...

[View in documentation](tokenization_seamless_m4t_fast.py_docs.md)

### `is_sentencepiece_available`

Occurrences: 2

Context: ...kenizerFast from ...utils import PaddingStrategy, is_sentencepiece_available, logging   if is_sentencepiece_available():     f...

[View in documentation](tokenization_seamless_m4t_fast.py_docs.md)

### `is_split_into_words`

Occurrences: 4

Context: ...ngs (pretokenized), you must set                 `is_split_into_words=True` (to lift the ambiguity with a batch of sequ...

[View in documentation](tokenization_seamless_m4t_fast.py_docs.md)

### `local_files_only`

Occurrences: 3

Context: ...      token=None,         cache_dir=None,         local_files_only=False,         _commit_hash=None,         _is_loc...

[View in documentation](tokenization_seamless_m4t_fast.py_docs.md)

### `max_length`

Occurrences: 2

Context: ...       sequence if provided).                 - `'max_length'`: Pad to a maximum length specified with the arg...

[View in documentation](tokenization_seamless_m4t_fast.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...  slow_tokenizer_class = SeamlessM4TTokenizer     model_input_names = ["input_ids", "attention_mask"]      prefix_tok...

[View in documentation](tokenization_seamless_m4t_fast.py_docs.md)

### `multiple`

Occurrences: 2

Context: ...oken, which is used when building a sequence from multiple sequences, e.g. two sequences for             seq...

[View in documentation](tokenization_seamless_m4t_fast.py_docs.md)

### `new_src_lang`

Occurrences: 4

Context: ...lang      @src_lang.setter     def src_lang(self, new_src_lang: str) -> None:         if "__" not in new_src_lan...

[View in documentation](tokenization_seamless_m4t_fast.py_docs.md)

### `new_tgt_lang`

Occurrences: 4

Context: ...lang      @tgt_lang.setter     def tgt_lang(self, new_tgt_lang: str) -> None:         if "__" not in new_tgt_lan...

[View in documentation](tokenization_seamless_m4t_fast.py_docs.md)

### `out_vocab_file`

Occurrences: 4

Context: ...ould be a directory.")             return         out_vocab_file = os.path.join(             save_directory, (file...

[View in documentation](tokenization_seamless_m4t_fast.py_docs.md)

### `pad_to_multiple_of`

Occurrences: 4

Context: ...Union[bool, str, PaddingStrategy] = True,         pad_to_multiple_of: Optional[int] = 2,         src_lang: Optional[st...

[View in documentation](tokenization_seamless_m4t_fast.py_docs.md)

### `pad_token`

Occurrences: 4

Context: ...set to be this             token instead.         pad_token (`str`, *optional*, defaults to `"<pad>"`):      ...

[View in documentation](tokenization_seamless_m4t_fast.py_docs.md)

### `post_processor`

Occurrences: 2

Context: ...kens(self.suffix_tokens)          self._tokenizer.post_processor = processors.TemplateProcessing(             sing...

[View in documentation](tokenization_seamless_m4t_fast.py_docs.md)

### `prefix_tokens`

Occurrences: 9

Context: ...nput_names = ["input_ids", "attention_mask"]      prefix_tokens: list[int] = []     suffix_tokens: list[int] = []...

[View in documentation](tokenization_seamless_m4t_fast.py_docs.md)

### `prefix_tokens_str`

Occurrences: 8

Context: ...self.suffix_tokens = [self.eos_token_id]          prefix_tokens_str = self.convert_ids_to_tokens(self.prefix_tokens) ...

[View in documentation](tokenization_seamless_m4t_fast.py_docs.md)

### `prepare_seq2seq_batch`

Occurrences: 3

Context: ...els.nllb.tokenization_nllb_fast.NllbTokenizerFast.prepare_seq2seq_batch with "fra_Latn"->"fra", "eng_Latn"->"eng"     def...

[View in documentation](tokenization_seamless_m4t_fast.py_docs.md)

### `pretrained`

Occurrences: 1

Context: ...,         )          # ensure also set after from pretrained         tokenizer.set_src_lang_special_tokens(tok...

[View in documentation](tokenization_seamless_m4t_fast.py_docs.md)

### `pretrained_model_name_or_path`

Occurrences: 2

Context: ...       cls,         resolved_vocab_files,         pretrained_model_name_or_path,         init_configuration,         *init_inputs...

[View in documentation](tokenization_seamless_m4t_fast.py_docs.md)

### `processors`

Occurrences: 3

Context: ...ng import Optional, Union  from tokenizers import processors  from ...tokenization_utils import (     BatchEnc...

[View in documentation](tokenization_seamless_m4t_fast.py_docs.md)

### `raw_inputs`

Occurrences: 2

Context: ...     def _build_translation_inputs(         self, raw_inputs, return_tensors: str, src_lang: Optional[str], tg...

[View in documentation](tokenization_seamless_m4t_fast.py_docs.md)

### `resolved_vocab_files`

Occurrences: 2

Context: ...od     def _from_pretrained(         cls,         resolved_vocab_files,         pretrained_model_name_or_path,         i...

[View in documentation](tokenization_seamless_m4t_fast.py_docs.md)

### `return_tensors`

Occurrences: 4

Context: ..._phrase, text_target=expected_translation_french, return_tensors="pt")     ```      Args:         vocab_file (`str...

[View in documentation](tokenization_seamless_m4t_fast.py_docs.md)

### `save_directory`

Occurrences: 4

Context: ...ast.save_vocabulary     def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> t...

[View in documentation](tokenization_seamless_m4t_fast.py_docs.md)

### `save_vocabulary`

Occurrences: 2

Context: ...els.nllb.tokenization_nllb_fast.NllbTokenizerFast.save_vocabulary     def save_vocabulary(self, save_directory: str...

[View in documentation](tokenization_seamless_m4t_fast.py_docs.md)

### `sep_token`

Occurrences: 5

Context: ...d of sequence.             The token used is the `sep_token`.              </Tip>          sep_token (`str`, ...

[View in documentation](tokenization_seamless_m4t_fast.py_docs.md)

### `sep_token_id`

Occurrences: 1

Context: ... List of zeros.          """          sep = [self.sep_token_id]         cls = [self.cls_token_id]          if to...

[View in documentation](tokenization_seamless_m4t_fast.py_docs.md)

### `set_lang`

Occurrences: 1

Context: ...cial tokens. The special tokens depend on calling set_lang.          An SeamlessM4T sequence has the followi...

[View in documentation](tokenization_seamless_m4t_fast.py_docs.md)

### `set_src_lang_special_tokens`

Occurrences: 5

Context: ...f "__" not in tgt_lang else tgt_lang         self.set_src_lang_special_tokens(self._src_lang)         self.set_tgt_lang_special...

[View in documentation](tokenization_seamless_m4t_fast.py_docs.md)

### `set_tgt_lang_special_tokens`

Occurrences: 5

Context: ..._lang_special_tokens(self._src_lang)         self.set_tgt_lang_special_tokens(self._tgt_lang)      @property     # Copied from ...

[View in documentation](tokenization_seamless_m4t_fast.py_docs.md)

### `shutil`

Occurrences: 1

Context: ...ization class for SeamlessM4T."""  import os from shutil import copyfile from typing import Optional, Unio...

[View in documentation](tokenization_seamless_m4t_fast.py_docs.md)

### `slow_tokenizer_class`

Occurrences: 1

Context: ...""      vocab_files_names = VOCAB_FILES_NAMES     slow_tokenizer_class = SeamlessM4TTokenizer     model_input_names = ["...

[View in documentation](tokenization_seamless_m4t_fast.py_docs.md)

### `special_tokens`

Occurrences: 2

Context: ...r + ["$A", "$B"] + suffix_tokens_str,             special_tokens=list(zip(prefix_tokens_str + suffix_tokens_str, s...

[View in documentation](tokenization_seamless_m4t_fast.py_docs.md)

### `src_lang`

Occurrences: 32

Context: ...d(     ...     "facebook/hf-seamless-m4t-medium", src_lang="eng", tgt_lang="fra"     ... )     >>> example_e...

[View in documentation](tokenization_seamless_m4t_fast.py_docs.md)

### `src_lang_code`

Occurrences: 2

Context: ... sequence:          - `input_ids` (for encoder) `[src_lang_code] X [eos]`         - `decoder_input_ids`: (for dec...

[View in documentation](tokenization_seamless_m4t_fast.py_docs.md)

### `src_texts`

Occurrences: 2

Context: ... def prepare_seq2seq_batch(         self,         src_texts: list[str],         src_lang: str = "eng",       ...

[View in documentation](tokenization_seamless_m4t_fast.py_docs.md)

### `suffix_tokens`

Occurrences: 9

Context: ...ion_mask"]      prefix_tokens: list[int] = []     suffix_tokens: list[int] = []      def __init__(         self, ...

[View in documentation](tokenization_seamless_m4t_fast.py_docs.md)

### `suffix_tokens_str`

Occurrences: 8

Context: ...convert_ids_to_tokens(self.prefix_tokens)         suffix_tokens_str = self.convert_ids_to_tokens(self.suffix_tokens) ...

[View in documentation](tokenization_seamless_m4t_fast.py_docs.md)

### `text_pair`

Occurrences: 4

Context: ...Input], list[PreTokenizedInput]]] = None,         text_pair: Optional[Union[TextInput, PreTokenizedInput, lis...

[View in documentation](tokenization_seamless_m4t_fast.py_docs.md)

### `text_pair_target`

Occurrences: 4

Context: ...Input], list[PreTokenizedInput]]] = None,         text_pair_target: Optional[             Union[TextInput, PreTokeni...

[View in documentation](tokenization_seamless_m4t_fast.py_docs.md)

### `text_target`

Occurrences: 5

Context: ...   >>> inputs = tokenizer(example_english_phrase, text_target=expected_translation_french, return_tensors="pt")...

[View in documentation](tokenization_seamless_m4t_fast.py_docs.md)

### `tgt_lang`

Occurrences: 31

Context: ...facebook/hf-seamless-m4t-medium", src_lang="eng", tgt_lang="fra"     ... )     >>> example_english_phrase = ...

[View in documentation](tokenization_seamless_m4t_fast.py_docs.md)

### `tgt_lang_code`

Occurrences: 2

Context: ...      - `decoder_input_ids`: (for decoder) `[eos, tgt_lang_code] X [eos]`          BOS is never used. Pairs of se...

[View in documentation](tokenization_seamless_m4t_fast.py_docs.md)

### `tgt_lang_id`

Occurrences: 2

Context: ...             tgt_lang = f"__{tgt_lang}__"         tgt_lang_id = self.convert_tokens_to_ids(tgt_lang)         in...

[View in documentation](tokenization_seamless_m4t_fast.py_docs.md)

### `tgt_texts`

Occurrences: 2

Context: ...list[str],         src_lang: str = "eng",         tgt_texts: Optional[list[str]] = None,         tgt_lang: st...

[View in documentation](tokenization_seamless_m4t_fast.py_docs.md)

### `tokenization_nllb`

Occurrences: 1

Context: ...operty     # Copied from transformers.models.nllb.tokenization_nllb.NllbTokenizer.src_lang     def src_lang(self) -> ...

[View in documentation](tokenization_seamless_m4t_fast.py_docs.md)

### `tokenization_nllb_fast`

Occurrences: 5

Context: ...okens      # Copied from transformers.models.nllb.tokenization_nllb_fast.NllbTokenizerFast.create_token_type_ids_from_sequ...

[View in documentation](tokenization_seamless_m4t_fast.py_docs.md)

### `tokenization_utils`

Occurrences: 1

Context: ...Union  from tokenizers import processors  from ...tokenization_utils import (     BatchEncoding,     PreTokenizedInput...

[View in documentation](tokenization_seamless_m4t_fast.py_docs.md)

### `tokenization_utils_fast`

Occurrences: 1

Context: ...,     PreTokenizedInput,     TextInput, ) from ...tokenization_utils_fast import PreTrainedTokenizerFast from ...utils impo...

[View in documentation](tokenization_seamless_m4t_fast.py_docs.md)

### `tokenizer_file`

Occurrences: 5

Context: ...AMES = {"vocab_file": "sentencepiece.bpe.model", "tokenizer_file": "tokenizer.json"}   class SeamlessM4TTokenizerF...

[View in documentation](tokenization_seamless_m4t_fast.py_docs.md)

### `tokenizers`

Occurrences: 4

Context: ...copyfile from typing import Optional, Union  from tokenizers import processors  from ...tokenization_utils imp...

[View in documentation](tokenization_seamless_m4t_fast.py_docs.md)

### `transformers`

Occurrences: 7

Context: ...ments.      Examples:      ```python     >>> from transformers import SeamlessM4TTokenizerFast      >>> tokenize...

[View in documentation](tokenization_seamless_m4t_fast.py_docs.md)

### `transformers.models.nllb.tokenization_nllb.NllbTokenizer.src_lang`

Occurrences: 1

Context: ...(self._tgt_lang)      @property     # Copied from transformers.models.nllb.tokenization_nllb.NllbTokenizer.src_lang     def src_lang(self) -> str:         return sel...

[View in documentation](tokenization_seamless_m4t_fast.py_docs.md)

### `transformers.models.nllb.tokenization_nllb_fast.NllbTokenizerFast._switch_to_input_mode`

Occurrences: 1

Context: ...rc_texts, tgt_texts, **kwargs)      # Copied from transformers.models.nllb.tokenization_nllb_fast.NllbTokenizerFast._switch_to_input_mode     def _switch_to_input_mode(self):         retu...

[View in documentation](tokenization_seamless_m4t_fast.py_docs.md)

### `transformers.models.nllb.tokenization_nllb_fast.NllbTokenizerFast._switch_to_target_mode`

Occurrences: 1

Context: ..._special_tokens(self.src_lang)      # Copied from transformers.models.nllb.tokenization_nllb_fast.NllbTokenizerFast._switch_to_target_mode     def _switch_to_target_mode(self):         ret...

[View in documentation](tokenization_seamless_m4t_fast.py_docs.md)

### `transformers.models.nllb.tokenization_nllb_fast.NllbTokenizerFast.create_token_type_ids_from_sequences`

Occurrences: 1

Context: ...ken_ids_1 + self.suffix_tokens      # Copied from transformers.models.nllb.tokenization_nllb_fast.NllbTokenizerFast.create_token_type_ids_from_sequences     def create_token_type_ids_from_sequences(    ...

[View in documentation](tokenization_seamless_m4t_fast.py_docs.md)

### `transformers.models.nllb.tokenization_nllb_fast.NllbTokenizerFast.prepare_seq2seq_batch`

Occurrences: 1

Context: ..._lang_id         return inputs      # Copied from transformers.models.nllb.tokenization_nllb_fast.NllbTokenizerFast.prepare_seq2seq_batch with "fra_Latn"->"fra", "eng_Latn"->"eng"     def...

[View in documentation](tokenization_seamless_m4t_fast.py_docs.md)

### `transformers.models.nllb.tokenization_nllb_fast.NllbTokenizerFast.save_vocabulary`

Occurrences: 1

Context: ...elf.suffix_tokens)),         )      # Copied from transformers.models.nllb.tokenization_nllb_fast.NllbTokenizerFast.save_vocabulary     def save_vocabulary(self, save_directory: str...

[View in documentation](tokenization_seamless_m4t_fast.py_docs.md)

### `typing`

Occurrences: 1

Context: ...T."""  import os from shutil import copyfile from typing import Optional, Union  from tokenizers import pr...

[View in documentation](tokenization_seamless_m4t_fast.py_docs.md)

### `unk_token`

Occurrences: 4

Context: ... sequence when built with special tokens.         unk_token (`str`, *optional*, defaults to `"<unk>"`):      ...

[View in documentation](tokenization_seamless_m4t_fast.py_docs.md)

### `unk_token_id`

Occurrences: 2

Context: ...(src_lang)          if self.cur_lang_code == self.unk_token_id:             logger.warning_once(                ...

[View in documentation](tokenization_seamless_m4t_fast.py_docs.md)

### `vocab_file`

Occurrences: 10

Context: ...gging.get_logger(__name__)  VOCAB_FILES_NAMES = {"vocab_file": "sentencepiece.bpe.model", "tokenizer_file": "t...

[View in documentation](tokenization_seamless_m4t_fast.py_docs.md)

### `vocab_files_names`

Occurrences: 1

Context: ...a list of additional special tokens.     """      vocab_files_names = VOCAB_FILES_NAMES     slow_tokenizer_class = Se...

[View in documentation](tokenization_seamless_m4t_fast.py_docs.md)

### `warning_once`

Occurrences: 2

Context: ...ang_code == self.unk_token_id:             logger.warning_once(                 f"`tgt_lang={src_lang}` has not ...

[View in documentation](tokenization_seamless_m4t_fast.py_docs.md)

