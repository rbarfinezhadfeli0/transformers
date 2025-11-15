# Keywords: tokenization_mbart50_fast.py

**File**: `src/transformers/models/mbart50/tokenization_mbart50_fast.py`
**Keywords extracted**: 82

---

## Keyword Index

### `AddedToken`

Occurrences: 2

Context: ...ort processors  from ...tokenization_utils import AddedToken, BatchEncoding from ...tokenization_utils_fast im...

[View in documentation](tokenization_mbart50_fast.py_docs.md)

### `BatchEncoding`

Occurrences: 2

Context: ...rs  from ...tokenization_utils import AddedToken, BatchEncoding from ...tokenization_utils_fast import PreTrained...

[View in documentation](tokenization_mbart50_fast.py_docs.md)

### `HuggingFace`

Occurrences: 2

Context: ...021 The Facebook AI Research Team Authors and The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](tokenization_mbart50_fast.py_docs.md)

### `MBart50Tokenizer`

Occurrences: 3

Context: ...vailable():     from .tokenization_mbart50 import MBart50Tokenizer else:     MBart50Tokenizer = None   logger = logg...

[View in documentation](tokenization_mbart50_fast.py_docs.md)

### `MBart50TokenizerFast`

Occurrences: 4

Context: ..., "xh_ZA", "gl_ES", "sl_SI"]  # fmt: skip   class MBart50TokenizerFast(PreTrainedTokenizerFast):     """     Construct a...

[View in documentation](tokenization_mbart50_fast.py_docs.md)

### `Optional`

Occurrences: 7

Context: ...os from shutil import copyfile from typing import Optional  from tokenizers import processors  from ...token...

[View in documentation](tokenization_mbart50_fast.py_docs.md)

### `PreTrainedTokenizerFast`

Occurrences: 3

Context: ...chEncoding from ...tokenization_utils_fast import PreTrainedTokenizerFast from ...utils import is_sentencepiece_available, ...

[View in documentation](tokenization_mbart50_fast.py_docs.md)

### `TemplateProcessing`

Occurrences: 2

Context: ...      self._tokenizer.post_processor = processors.TemplateProcessing(             single=prefix_tokens_str + ["$A"] + ...

[View in documentation](tokenization_mbart50_fast.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...ng is None or tgt_lang is None:             raise ValueError("Translation requires a `src_lang` and a `tgt_lan...

[View in documentation](tokenization_mbart50_fast.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...] = []     suffix_tokens: list[int] = []      def __init__(         self,         vocab_file=None,         s...

[View in documentation](tokenization_mbart50_fast.py_docs.md)

### `_build_translation_inputs`

Occurrences: 1

Context: ...tokens + self.suffix_tokens)),         )      def _build_translation_inputs(         self, raw_inputs, return_tensors: str, s...

[View in documentation](tokenization_mbart50_fast.py_docs.md)

### `_switch_to_input_mode`

Occurrences: 1

Context: ...eq_batch(src_texts, tgt_texts, **kwargs)      def _switch_to_input_mode(self):         return self.set_src_lang_special_t...

[View in documentation](tokenization_mbart50_fast.py_docs.md)

### `_switch_to_target_mode`

Occurrences: 1

Context: ...t_src_lang_special_tokens(self.src_lang)      def _switch_to_target_mode(self):         return self.set_tgt_lang_special_t...

[View in documentation](tokenization_mbart50_fast.py_docs.md)

### `add_special_tokens`

Occurrences: 1

Context: ...lang = src_lang         inputs = self(raw_inputs, add_special_tokens=True, return_tensors=return_tensors, **extra_kwar...

[View in documentation](tokenization_mbart50_fast.py_docs.md)

### `additional_special_tokens`

Occurrences: 4

Context: ...mask_token, str) else mask_token          kwargs["additional_special_tokens"] = kwargs.get("additional_special_tokens", []) o...

[View in documentation](tokenization_mbart50_fast.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ...ILES_NAMES     model_input_names = ["input_ids", "attention_mask"]     slow_tokenizer_class = MBart50Tokenizer    ...

[View in documentation](tokenization_mbart50_fast.py_docs.md)

### `build_inputs_with_special_tokens`

Occurrences: 1

Context: ..._src_lang_special_tokens(self._src_lang)      def build_inputs_with_special_tokens(         self, token_ids_0: list[int], token_ids_...

[View in documentation](tokenization_mbart50_fast.py_docs.md)

### `can_save_slow_tokenizer`

Occurrences: 1

Context: ...l[str] = None) -> tuple[str]:         if not self.can_save_slow_tokenizer:             raise ValueError(                 "Y...

[View in documentation](tokenization_mbart50_fast.py_docs.md)

### `cls_token`

Occurrences: 4

Context: ... of a sequence built with special tokens.         cls_token (`str`, *optional*, defaults to `"<s>"`):        ...

[View in documentation](tokenization_mbart50_fast.py_docs.md)

### `convert_ids_to_tokens`

Occurrences: 4

Context: ...f.eos_token_id]          prefix_tokens_str = self.convert_ids_to_tokens(self.prefix_tokens)         suffix_tokens_str = s...

[View in documentation](tokenization_mbart50_fast.py_docs.md)

### `convert_tokens_to_ids`

Occurrences: 4

Context: ...f.lang_code_to_id = {             lang_code: self.convert_tokens_to_ids(lang_code) for lang_code in FAIRSEQ_LANGUAGE_CODE...

[View in documentation](tokenization_mbart50_fast.py_docs.md)

### `copyfile`

Occurrences: 2

Context: ... under the License.  import os from shutil import copyfile from typing import Optional  from tokenizers impo...

[View in documentation](tokenization_mbart50_fast.py_docs.md)

### `cur_lang_code_id`

Occurrences: 5

Context: ...XX"         self.tgt_lang = tgt_lang         self.cur_lang_code_id = self.lang_code_to_id[self._src_lang]         se...

[View in documentation](tokenization_mbart50_fast.py_docs.md)

### `eos_token`

Occurrences: 4

Context: ... string representing the target language.         eos_token (`str`, *optional*, defaults to `"</s>"`):       ...

[View in documentation](tokenization_mbart50_fast.py_docs.md)

### `eos_token_id`

Occurrences: 2

Context: ..._lang_code_id]         self.suffix_tokens = [self.eos_token_id]          prefix_tokens_str = self.convert_ids_to...

[View in documentation](tokenization_mbart50_fast.py_docs.md)

### `extra_kwargs`

Occurrences: 2

Context: ...c_lang: Optional[str], tgt_lang: Optional[str], **extra_kwargs     ):         """Used by translation pipeline, t...

[View in documentation](tokenization_mbart50_fast.py_docs.md)

### `filename_prefix`

Occurrences: 3

Context: ...   def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> tuple[str]:         if ...

[View in documentation](tokenization_mbart50_fast.py_docs.md)

### `forced_bos_token_id`

Occurrences: 1

Context: ...f.convert_tokens_to_ids(tgt_lang)         inputs["forced_bos_token_id"] = tgt_lang_id         return inputs      def sa...

[View in documentation](tokenization_mbart50_fast.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ...zerFast      >>> tokenizer = MBart50TokenizerFast.from_pretrained("facebook/mbart-large-50", src_lang="en_XX", tgt_...

[View in documentation](tokenization_mbart50_fast.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...e:     MBart50Tokenizer = None   logger = logging.get_logger(__name__)  VOCAB_FILES_NAMES = {"vocab_file": "se...

[View in documentation](tokenization_mbart50_fast.py_docs.md)

### `input_ids`

Occurrences: 2

Context: ...mes = VOCAB_FILES_NAMES     model_input_names = ["input_ids", "attention_mask"]     slow_tokenizer_class = MB...

[View in documentation](tokenization_mbart50_fast.py_docs.md)

### `is_sentencepiece_available`

Occurrences: 2

Context: ...port PreTrainedTokenizerFast from ...utils import is_sentencepiece_available, logging   if is_sentencepiece_available():     f...

[View in documentation](tokenization_mbart50_fast.py_docs.md)

### `lang_code`

Occurrences: 3

Context: ...ile          self.lang_code_to_id = {             lang_code: self.convert_tokens_to_ids(lang_code) for lang_c...

[View in documentation](tokenization_mbart50_fast.py_docs.md)

### `lang_code_to_id`

Occurrences: 2

Context: ...       self.vocab_file = vocab_file          self.lang_code_to_id = {             lang_code: self.convert_tokens_to...

[View in documentation](tokenization_mbart50_fast.py_docs.md)

### `mask_token`

Occurrences: 8

Context: ... batching sequences of different lengths.         mask_token (`str`, *optional*, defaults to `"<mask>"`):     ...

[View in documentation](tokenization_mbart50_fast.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...""      vocab_files_names = VOCAB_FILES_NAMES     model_input_names = ["input_ids", "attention_mask"]     slow_tokeni...

[View in documentation](tokenization_mbart50_fast.py_docs.md)

### `model_inputs`

Occurrences: 2

Context: ...că nu există o soluţie militară în Siria"     >>> model_inputs = tokenizer(src_text, text_target=tgt_text, retur...

[View in documentation](tokenization_mbart50_fast.py_docs.md)

### `multiple`

Occurrences: 1

Context: ...oken, which is used when building a sequence from multiple sequences, e.g. two sequences for             seq...

[View in documentation](tokenization_mbart50_fast.py_docs.md)

### `new_src_lang`

Occurrences: 2

Context: ...lang      @src_lang.setter     def src_lang(self, new_src_lang: str) -> None:         self._src_lang = new_src_l...

[View in documentation](tokenization_mbart50_fast.py_docs.md)

### `out_vocab_file`

Occurrences: 4

Context: ...hould be a directory")             return         out_vocab_file = os.path.join(             save_directory, (file...

[View in documentation](tokenization_mbart50_fast.py_docs.md)

### `pad_token`

Occurrences: 4

Context: ...set to be this             token instead.         pad_token (`str`, *optional*, defaults to `"<pad>"`):      ...

[View in documentation](tokenization_mbart50_fast.py_docs.md)

### `post_processor`

Occurrences: 2

Context: ...kens(self.suffix_tokens)          self._tokenizer.post_processor = processors.TemplateProcessing(             sing...

[View in documentation](tokenization_mbart50_fast.py_docs.md)

### `prefix_tokens`

Occurrences: 9

Context: ...     slow_tokenizer_class = MBart50Tokenizer      prefix_tokens: list[int] = []     suffix_tokens: list[int] = []...

[View in documentation](tokenization_mbart50_fast.py_docs.md)

### `prefix_tokens_str`

Occurrences: 8

Context: ...self.suffix_tokens = [self.eos_token_id]          prefix_tokens_str = self.convert_ids_to_tokens(self.prefix_tokens) ...

[View in documentation](tokenization_mbart50_fast.py_docs.md)

### `prepare_seq2seq_batch`

Occurrences: 2

Context: ...ids_0 + token_ids_1 + self.suffix_tokens      def prepare_seq2seq_batch(         self,         src_texts: list[str],     ...

[View in documentation](tokenization_mbart50_fast.py_docs.md)

### `processors`

Occurrences: 3

Context: ...om typing import Optional  from tokenizers import processors  from ...tokenization_utils import AddedToken, Ba...

[View in documentation](tokenization_mbart50_fast.py_docs.md)

### `raw_inputs`

Occurrences: 2

Context: ...     def _build_translation_inputs(         self, raw_inputs, return_tensors: str, src_lang: Optional[str], tg...

[View in documentation](tokenization_mbart50_fast.py_docs.md)

### `return_tensors`

Occurrences: 4

Context: ...nputs = tokenizer(src_text, text_target=tgt_text, return_tensors="pt")     >>> # model(**model_inputs) should work...

[View in documentation](tokenization_mbart50_fast.py_docs.md)

### `save_directory`

Occurrences: 4

Context: ...     return inputs      def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> t...

[View in documentation](tokenization_mbart50_fast.py_docs.md)

### `save_vocabulary`

Occurrences: 1

Context: ...id"] = tgt_lang_id         return inputs      def save_vocabulary(self, save_directory: str, filename_prefix: Optio...

[View in documentation](tokenization_mbart50_fast.py_docs.md)

### `sep_token`

Occurrences: 4

Context: ...):             The end of sequence token.         sep_token (`str`, *optional*, defaults to `"</s>"`):       ...

[View in documentation](tokenization_mbart50_fast.py_docs.md)

### `set_lang`

Occurrences: 1

Context: ...cial tokens. The special tokens depend on calling set_lang.          An MBART-50 sequence has the following ...

[View in documentation](tokenization_mbart50_fast.py_docs.md)

### `set_src_lang_special_tokens`

Occurrences: 4

Context: ...self.lang_code_to_id[self._src_lang]         self.set_src_lang_special_tokens(self._src_lang)      @property     def src_lang(s...

[View in documentation](tokenization_mbart50_fast.py_docs.md)

### `set_tgt_lang_special_tokens`

Occurrences: 2

Context: ..._switch_to_target_mode(self):         return self.set_tgt_lang_special_tokens(self.tgt_lang)      def set_src_lang_special_toke...

[View in documentation](tokenization_mbart50_fast.py_docs.md)

### `shutil`

Occurrences: 1

Context: ... # limitations under the License.  import os from shutil import copyfile from typing import Optional  from...

[View in documentation](tokenization_mbart50_fast.py_docs.md)

### `slow_tokenizer_class`

Occurrences: 1

Context: ...input_names = ["input_ids", "attention_mask"]     slow_tokenizer_class = MBart50Tokenizer      prefix_tokens: list[int] ...

[View in documentation](tokenization_mbart50_fast.py_docs.md)

### `special_tokens`

Occurrences: 2

Context: ...r + ["$A", "$B"] + suffix_tokens_str,             special_tokens=list(zip(prefix_tokens_str + suffix_tokens_str, s...

[View in documentation](tokenization_mbart50_fast.py_docs.md)

### `src_lang`

Occurrences: 21

Context: ...             Path to the vocabulary file.         src_lang (`str`, *optional*):             A string represe...

[View in documentation](tokenization_mbart50_fast.py_docs.md)

### `src_lang_code`

Occurrences: 3

Context: ... sequence:          - `input_ids` (for encoder) `[src_lang_code] X [eos]`         - `labels`: (for decoder) `[tgt...

[View in documentation](tokenization_mbart50_fast.py_docs.md)

### `src_text`

Occurrences: 2

Context: ...-50", src_lang="en_XX", tgt_lang="ro_RO")     >>> src_text = " UN Chief Says There Is No Military Solution i...

[View in documentation](tokenization_mbart50_fast.py_docs.md)

### `src_texts`

Occurrences: 2

Context: ... def prepare_seq2seq_batch(         self,         src_texts: list[str],         src_lang: str = "en_XX",     ...

[View in documentation](tokenization_mbart50_fast.py_docs.md)

### `suffix_tokens`

Occurrences: 9

Context: ...0Tokenizer      prefix_tokens: list[int] = []     suffix_tokens: list[int] = []      def __init__(         self, ...

[View in documentation](tokenization_mbart50_fast.py_docs.md)

### `suffix_tokens_str`

Occurrences: 8

Context: ...convert_ids_to_tokens(self.prefix_tokens)         suffix_tokens_str = self.convert_ids_to_tokens(self.suffix_tokens) ...

[View in documentation](tokenization_mbart50_fast.py_docs.md)

### `text_target`

Occurrences: 1

Context: ...Siria"     >>> model_inputs = tokenizer(src_text, text_target=tgt_text, return_tensors="pt")     >>> # model(**...

[View in documentation](tokenization_mbart50_fast.py_docs.md)

### `tgt_lang`

Occurrences: 17

Context: ... string representing the source language.         tgt_lang (`str`, *optional*):             A string represe...

[View in documentation](tokenization_mbart50_fast.py_docs.md)

### `tgt_lang_code`

Occurrences: 1

Context: ...ode] X [eos]`         - `labels`: (for decoder) `[tgt_lang_code] X [eos]`          BOS is never used. Pairs of se...

[View in documentation](tokenization_mbart50_fast.py_docs.md)

### `tgt_lang_id`

Occurrences: 2

Context: ...n_tensors=return_tensors, **extra_kwargs)         tgt_lang_id = self.convert_tokens_to_ids(tgt_lang)         in...

[View in documentation](tokenization_mbart50_fast.py_docs.md)

### `tgt_text`

Occurrences: 2

Context: ...s There Is No Military Solution in Syria"     >>> tgt_text = "Şeful ONU declară că nu există o soluţie milit...

[View in documentation](tokenization_mbart50_fast.py_docs.md)

### `tgt_texts`

Occurrences: 2

Context: ...st[str],         src_lang: str = "en_XX",         tgt_texts: Optional[list[str]] = None,         tgt_lang: st...

[View in documentation](tokenization_mbart50_fast.py_docs.md)

### `tokenization_utils`

Occurrences: 1

Context: ...ional  from tokenizers import processors  from ...tokenization_utils import AddedToken, BatchEncoding from ...tokeniza...

[View in documentation](tokenization_mbart50_fast.py_docs.md)

### `tokenization_utils_fast`

Occurrences: 1

Context: ...on_utils import AddedToken, BatchEncoding from ...tokenization_utils_fast import PreTrainedTokenizerFast from ...utils impo...

[View in documentation](tokenization_mbart50_fast.py_docs.md)

### `tokenizer_file`

Occurrences: 4

Context: ...AMES = {"vocab_file": "sentencepiece.bpe.model", "tokenizer_file": "tokenizer.json"}   FAIRSEQ_LANGUAGE_CODES = ["...

[View in documentation](tokenization_mbart50_fast.py_docs.md)

### `tokenizers`

Occurrences: 3

Context: ...import copyfile from typing import Optional  from tokenizers import processors  from ...tokenization_utils imp...

[View in documentation](tokenization_mbart50_fast.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...edict.      Examples:      ```python     >>> from transformers import MBart50TokenizerFast      >>> tokenizer = ...

[View in documentation](tokenization_mbart50_fast.py_docs.md)

### `typing`

Occurrences: 1

Context: ...ense.  import os from shutil import copyfile from typing import Optional  from tokenizers import processor...

[View in documentation](tokenization_mbart50_fast.py_docs.md)

### `unk_token`

Occurrences: 4

Context: ... sequence when built with special tokens.         unk_token (`str`, *optional*, defaults to `"<unk>"`):      ...

[View in documentation](tokenization_mbart50_fast.py_docs.md)

### `vocab_file`

Occurrences: 9

Context: ...gging.get_logger(__name__)  VOCAB_FILES_NAMES = {"vocab_file": "sentencepiece.bpe.model", "tokenizer_file": "t...

[View in documentation](tokenization_mbart50_fast.py_docs.md)

### `vocab_files_names`

Occurrences: 1

Context: ...model(**model_inputs) should work     ```"""      vocab_files_names = VOCAB_FILES_NAMES     model_input_names = ["inp...

[View in documentation](tokenization_mbart50_fast.py_docs.md)

