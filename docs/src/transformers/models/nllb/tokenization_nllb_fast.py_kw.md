# Keywords: tokenization_nllb_fast.py

**File**: `src/transformers/models/nllb/tokenization_nllb_fast.py`
**Keywords extracted**: 86

---

## Keyword Index

### `AddedToken`

Occurrences: 2

Context: ...ort processors  from ...tokenization_utils import AddedToken, BatchEncoding from ...tokenization_utils_fast im...

[View in documentation](tokenization_nllb_fast.py_docs.md)

### `BatchEncoding`

Occurrences: 2

Context: ...rs  from ...tokenization_utils import AddedToken, BatchEncoding from ...tokenization_utils_fast import PreTrained...

[View in documentation](tokenization_nllb_fast.py_docs.md)

### `HuggingFace`

Occurrences: 2

Context: ...022 The Facebook AI Research Team Authors and The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](tokenization_nllb_fast.py_docs.md)

### `NllbTokenizer`

Occurrences: 3

Context: ...e_available():     from .tokenization_nllb import NllbTokenizer else:     NllbTokenizer = None   logger = logging...

[View in documentation](tokenization_nllb_fast.py_docs.md)

### `NllbTokenizerFast`

Occurrences: 4

Context: ...ns', 'zho_Hant', 'zul_Latn']  # fmt: skip   class NllbTokenizerFast(PreTrainedTokenizerFast):     """     Construct a...

[View in documentation](tokenization_nllb_fast.py_docs.md)

### `Optional`

Occurrences: 9

Context: ...os from shutil import copyfile from typing import Optional  from tokenizers import processors  from ...token...

[View in documentation](tokenization_nllb_fast.py_docs.md)

### `PreTrainedTokenizerFast`

Occurrences: 3

Context: ...chEncoding from ...tokenization_utils_fast import PreTrainedTokenizerFast from ...utils import is_sentencepiece_available, ...

[View in documentation](tokenization_nllb_fast.py_docs.md)

### `TemplateProcessing`

Occurrences: 2

Context: ...      self._tokenizer.post_processor = processors.TemplateProcessing(             single=prefix_tokens_str + ["$A"] + ...

[View in documentation](tokenization_nllb_fast.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...ng is None or tgt_lang is None:             raise ValueError("Translation requires a `src_lang` and a `tgt_lan...

[View in documentation](tokenization_nllb_fast.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...] = []     suffix_tokens: list[int] = []      def __init__(         self,         vocab_file=None,         t...

[View in documentation](tokenization_nllb_fast.py_docs.md)

### `_build_translation_inputs`

Occurrences: 1

Context: ...0 + sep + sep + token_ids_1 + sep) * [0]      def _build_translation_inputs(         self, raw_inputs, return_tensors: str, s...

[View in documentation](tokenization_nllb_fast.py_docs.md)

### `_switch_to_input_mode`

Occurrences: 1

Context: ...eq_batch(src_texts, tgt_texts, **kwargs)      def _switch_to_input_mode(self):         return self.set_src_lang_special_t...

[View in documentation](tokenization_nllb_fast.py_docs.md)

### `_switch_to_target_mode`

Occurrences: 1

Context: ...t_src_lang_special_tokens(self.src_lang)      def _switch_to_target_mode(self):         return self.set_tgt_lang_special_t...

[View in documentation](tokenization_nllb_fast.py_docs.md)

### `add_special_tokens`

Occurrences: 1

Context: ...lang = src_lang         inputs = self(raw_inputs, add_special_tokens=True, return_tensors=return_tensors, **extra_kwar...

[View in documentation](tokenization_nllb_fast.py_docs.md)

### `additional_special_tokens`

Occurrences: 5

Context: ...    src_lang=None,         tgt_lang=None,         additional_special_tokens=None,         legacy_behaviour=False,         **k...

[View in documentation](tokenization_nllb_fast.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ...ILES_NAMES     model_input_names = ["input_ids", "attention_mask"]     slow_tokenizer_class = NllbTokenizer      p...

[View in documentation](tokenization_nllb_fast.py_docs.md)

### `bos_token`

Occurrences: 4

Context: ...             Path to the vocabulary file.         bos_token (`str`, *optional*, defaults to `"<s>"`):        ...

[View in documentation](tokenization_nllb_fast.py_docs.md)

### `build_inputs_with_special_tokens`

Occurrences: 1

Context: ..._src_lang_special_tokens(self._src_lang)      def build_inputs_with_special_tokens(         self, token_ids_0: list[int], token_ids_...

[View in documentation](tokenization_nllb_fast.py_docs.md)

### `can_save_slow_tokenizer`

Occurrences: 1

Context: ...l[str] = None) -> tuple[str]:         if not self.can_save_slow_tokenizer:             raise ValueError(                 "Y...

[View in documentation](tokenization_nllb_fast.py_docs.md)

### `cls_token`

Occurrences: 5

Context: ...g of             sequence. The token used is the `cls_token`.              </Tip>          eos_token (`str`, ...

[View in documentation](tokenization_nllb_fast.py_docs.md)

### `cls_token_id`

Occurrences: 1

Context: ...    sep = [self.sep_token_id]         cls = [self.cls_token_id]          if token_ids_1 is None:             ret...

[View in documentation](tokenization_nllb_fast.py_docs.md)

### `convert_ids_to_tokens`

Occurrences: 4

Context: ...f.eos_token_id]          prefix_tokens_str = self.convert_ids_to_tokens(self.prefix_tokens)         suffix_tokens_str = s...

[View in documentation](tokenization_nllb_fast.py_docs.md)

### `convert_tokens_to_ids`

Occurrences: 4

Context: ...else "eng_Latn"         self.cur_lang_code = self.convert_tokens_to_ids(self._src_lang)         self.tgt_lang = tgt_lang ...

[View in documentation](tokenization_nllb_fast.py_docs.md)

### `copyfile`

Occurrences: 2

Context: ... under the License.  import os from shutil import copyfile from typing import Optional  from tokenizers impo...

[View in documentation](tokenization_nllb_fast.py_docs.md)

### `create_token_type_ids_from_sequences`

Occurrences: 1

Context: ...ids_0 + token_ids_1 + self.suffix_tokens      def create_token_type_ids_from_sequences(         self, token_ids_0: list[int], token_ids_...

[View in documentation](tokenization_nllb_fast.py_docs.md)

### `cur_lang_code`

Occurrences: 7

Context: ...src_lang is not None else "eng_Latn"         self.cur_lang_code = self.convert_tokens_to_ids(self._src_lang)     ...

[View in documentation](tokenization_nllb_fast.py_docs.md)

### `decoder_input_ids`

Occurrences: 1

Context: ...(for encoder) `X [eos, src_lang_code]`         - `decoder_input_ids`: (for decoder) `X [eos, tgt_lang_code]`         ...

[View in documentation](tokenization_nllb_fast.py_docs.md)

### `eos_token`

Occurrences: 4

Context: ... is the `cls_token`.              </Tip>          eos_token (`str`, *optional*, defaults to `"</s>"`):       ...

[View in documentation](tokenization_nllb_fast.py_docs.md)

### `eos_token_id`

Occurrences: 4

Context: ...okens = []             self.suffix_tokens = [self.eos_token_id, self.cur_lang_code]         else:             se...

[View in documentation](tokenization_nllb_fast.py_docs.md)

### `example_english_phrase`

Occurrences: 2

Context: ..."eng_Latn", tgt_lang="fra_Latn"     ... )     >>> example_english_phrase = " UN Chief Says There Is No Military Solution i...

[View in documentation](tokenization_nllb_fast.py_docs.md)

### `expected_translation_french`

Occurrences: 2

Context: ...s There Is No Military Solution in Syria"     >>> expected_translation_french = "Le chef de l'ONU affirme qu'il n'y a pas de so...

[View in documentation](tokenization_nllb_fast.py_docs.md)

### `extra_kwargs`

Occurrences: 2

Context: ...c_lang: Optional[str], tgt_lang: Optional[str], **extra_kwargs     ):         """Used by translation pipeline, t...

[View in documentation](tokenization_nllb_fast.py_docs.md)

### `filename_prefix`

Occurrences: 3

Context: ...   def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> tuple[str]:         if ...

[View in documentation](tokenization_nllb_fast.py_docs.md)

### `forced_bos_token_id`

Occurrences: 1

Context: ...f.convert_tokens_to_ids(tgt_lang)         inputs["forced_bos_token_id"] = tgt_lang_id         return inputs      def pr...

[View in documentation](tokenization_nllb_fast.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ...enizerFast      >>> tokenizer = NllbTokenizerFast.from_pretrained(     ...     "facebook/nllb-200-distilled-600M", ...

[View in documentation](tokenization_nllb_fast.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...else:     NllbTokenizer = None   logger = logging.get_logger(__name__)   VOCAB_FILES_NAMES = {"vocab_file": "s...

[View in documentation](tokenization_nllb_fast.py_docs.md)

### `input_ids`

Occurrences: 2

Context: ...mes = VOCAB_FILES_NAMES     model_input_names = ["input_ids", "attention_mask"]     slow_tokenizer_class = Nl...

[View in documentation](tokenization_nllb_fast.py_docs.md)

### `is_sentencepiece_available`

Occurrences: 2

Context: ...port PreTrainedTokenizerFast from ...utils import is_sentencepiece_available, logging   if is_sentencepiece_available():     f...

[View in documentation](tokenization_nllb_fast.py_docs.md)

### `legacy_behaviour`

Occurrences: 7

Context: ...,         additional_special_tokens=None,         legacy_behaviour=False,         **kwargs,     ):         if additi...

[View in documentation](tokenization_nllb_fast.py_docs.md)

### `mask_token`

Occurrences: 8

Context: ... batching sequences of different lengths.         mask_token (`str`, *optional*, defaults to `"<mask>"`):     ...

[View in documentation](tokenization_nllb_fast.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...""      vocab_files_names = VOCAB_FILES_NAMES     model_input_names = ["input_ids", "attention_mask"]     slow_tokeni...

[View in documentation](tokenization_nllb_fast.py_docs.md)

### `multiple`

Occurrences: 1

Context: ...oken, which is used when building a sequence from multiple sequences, e.g. two sequences for             seq...

[View in documentation](tokenization_nllb_fast.py_docs.md)

### `new_src_lang`

Occurrences: 2

Context: ...lang      @src_lang.setter     def src_lang(self, new_src_lang: str) -> None:         self._src_lang = new_src_l...

[View in documentation](tokenization_nllb_fast.py_docs.md)

### `out_vocab_file`

Occurrences: 4

Context: ...ould be a directory.")             return         out_vocab_file = os.path.join(             save_directory, (file...

[View in documentation](tokenization_nllb_fast.py_docs.md)

### `pad_token`

Occurrences: 4

Context: ...set to be this             token instead.         pad_token (`str`, *optional*, defaults to `"<pad>"`):      ...

[View in documentation](tokenization_nllb_fast.py_docs.md)

### `post_processor`

Occurrences: 2

Context: ...kens(self.suffix_tokens)          self._tokenizer.post_processor = processors.TemplateProcessing(             sing...

[View in documentation](tokenization_nllb_fast.py_docs.md)

### `prefix_tokens`

Occurrences: 11

Context: ...k"]     slow_tokenizer_class = NllbTokenizer      prefix_tokens: list[int] = []     suffix_tokens: list[int] = []...

[View in documentation](tokenization_nllb_fast.py_docs.md)

### `prefix_tokens_str`

Occurrences: 8

Context: ...self.suffix_tokens = [self.eos_token_id]          prefix_tokens_str = self.convert_ids_to_tokens(self.prefix_tokens) ...

[View in documentation](tokenization_nllb_fast.py_docs.md)

### `prepare_seq2seq_batch`

Occurrences: 2

Context: ...id"] = tgt_lang_id         return inputs      def prepare_seq2seq_batch(         self,         src_texts: list[str],     ...

[View in documentation](tokenization_nllb_fast.py_docs.md)

### `processors`

Occurrences: 3

Context: ...om typing import Optional  from tokenizers import processors  from ...tokenization_utils import AddedToken, Ba...

[View in documentation](tokenization_nllb_fast.py_docs.md)

### `raw_inputs`

Occurrences: 2

Context: ...     def _build_translation_inputs(         self, raw_inputs, return_tensors: str, src_lang: Optional[str], tg...

[View in documentation](tokenization_nllb_fast.py_docs.md)

### `return_tensors`

Occurrences: 4

Context: ..._phrase, text_target=expected_translation_french, return_tensors="pt")     ```      Args:         vocab_file (`str...

[View in documentation](tokenization_nllb_fast.py_docs.md)

### `save_directory`

Occurrences: 4

Context: ...okens)),         )      def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> t...

[View in documentation](tokenization_nllb_fast.py_docs.md)

### `save_vocabulary`

Occurrences: 1

Context: ...tokens + self.suffix_tokens)),         )      def save_vocabulary(self, save_directory: str, filename_prefix: Optio...

[View in documentation](tokenization_nllb_fast.py_docs.md)

### `sep_token`

Occurrences: 5

Context: ...d of sequence.             The token used is the `sep_token`.              </Tip>          sep_token (`str`, ...

[View in documentation](tokenization_nllb_fast.py_docs.md)

### `sep_token_id`

Occurrences: 1

Context: ... List of zeros.          """          sep = [self.sep_token_id]         cls = [self.cls_token_id]          if to...

[View in documentation](tokenization_nllb_fast.py_docs.md)

### `set_lang`

Occurrences: 1

Context: ...cial tokens. The special tokens depend on calling set_lang.          An NLLB sequence has the following form...

[View in documentation](tokenization_nllb_fast.py_docs.md)

### `set_src_lang_special_tokens`

Occurrences: 4

Context: ...ng)         self.tgt_lang = tgt_lang         self.set_src_lang_special_tokens(self._src_lang)      @property     def src_lang(s...

[View in documentation](tokenization_nllb_fast.py_docs.md)

### `set_tgt_lang_special_tokens`

Occurrences: 2

Context: ..._switch_to_target_mode(self):         return self.set_tgt_lang_special_tokens(self.tgt_lang)      def set_src_lang_special_toke...

[View in documentation](tokenization_nllb_fast.py_docs.md)

### `shutil`

Occurrences: 1

Context: ... # limitations under the License.  import os from shutil import copyfile from typing import Optional  from...

[View in documentation](tokenization_nllb_fast.py_docs.md)

### `slow_tokenizer_class`

Occurrences: 1

Context: ...input_names = ["input_ids", "attention_mask"]     slow_tokenizer_class = NllbTokenizer      prefix_tokens: list[int] = [...

[View in documentation](tokenization_nllb_fast.py_docs.md)

### `special_tokens`

Occurrences: 2

Context: ...r + ["$A", "$B"] + suffix_tokens_str,             special_tokens=list(zip(prefix_tokens_str + suffix_tokens_str, s...

[View in documentation](tokenization_nllb_fast.py_docs.md)

### `src_lang`

Occurrences: 21

Context: ...(     ...     "facebook/nllb-200-distilled-600M", src_lang="eng_Latn", tgt_lang="fra_Latn"     ... )     >>>...

[View in documentation](tokenization_nllb_fast.py_docs.md)

### `src_lang_code`

Occurrences: 3

Context: ...ce:          - `input_ids` (for encoder) `X [eos, src_lang_code]`         - `decoder_input_ids`: (for decoder) `X...

[View in documentation](tokenization_nllb_fast.py_docs.md)

### `src_texts`

Occurrences: 2

Context: ... def prepare_seq2seq_batch(         self,         src_texts: list[str],         src_lang: str = "eng_Latn",  ...

[View in documentation](tokenization_nllb_fast.py_docs.md)

### `suffix_tokens`

Occurrences: 11

Context: ...bTokenizer      prefix_tokens: list[int] = []     suffix_tokens: list[int] = []      def __init__(         self, ...

[View in documentation](tokenization_nllb_fast.py_docs.md)

### `suffix_tokens_str`

Occurrences: 8

Context: ...convert_ids_to_tokens(self.prefix_tokens)         suffix_tokens_str = self.convert_ids_to_tokens(self.suffix_tokens) ...

[View in documentation](tokenization_nllb_fast.py_docs.md)

### `text_target`

Occurrences: 1

Context: ...   >>> inputs = tokenizer(example_english_phrase, text_target=expected_translation_french, return_tensors="pt")...

[View in documentation](tokenization_nllb_fast.py_docs.md)

### `tgt_lang`

Occurrences: 15

Context: ...ok/nllb-200-distilled-600M", src_lang="eng_Latn", tgt_lang="fra_Latn"     ... )     >>> example_english_phra...

[View in documentation](tokenization_nllb_fast.py_docs.md)

### `tgt_lang_code`

Occurrences: 3

Context: ...    - `decoder_input_ids`: (for decoder) `X [eos, tgt_lang_code]`          BOS is never used. Pairs of sequences ...

[View in documentation](tokenization_nllb_fast.py_docs.md)

### `tgt_lang_id`

Occurrences: 2

Context: ...n_tensors=return_tensors, **extra_kwargs)         tgt_lang_id = self.convert_tokens_to_ids(tgt_lang)         in...

[View in documentation](tokenization_nllb_fast.py_docs.md)

### `tgt_texts`

Occurrences: 2

Context: ...str],         src_lang: str = "eng_Latn",         tgt_texts: Optional[list[str]] = None,         tgt_lang: st...

[View in documentation](tokenization_nllb_fast.py_docs.md)

### `tokenization_nllb`

Occurrences: 1

Context: ...ging   if is_sentencepiece_available():     from .tokenization_nllb import NllbTokenizer else:     NllbTokenizer = No...

[View in documentation](tokenization_nllb_fast.py_docs.md)

### `tokenization_utils`

Occurrences: 1

Context: ...ional  from tokenizers import processors  from ...tokenization_utils import AddedToken, BatchEncoding from ...tokeniza...

[View in documentation](tokenization_nllb_fast.py_docs.md)

### `tokenization_utils_fast`

Occurrences: 1

Context: ...on_utils import AddedToken, BatchEncoding from ...tokenization_utils_fast import PreTrainedTokenizerFast from ...utils impo...

[View in documentation](tokenization_nllb_fast.py_docs.md)

### `tokenizer_file`

Occurrences: 5

Context: ...AMES = {"vocab_file": "sentencepiece.bpe.model", "tokenizer_file": "tokenizer.json"}   FAIRSEQ_LANGUAGE_CODES = ['...

[View in documentation](tokenization_nllb_fast.py_docs.md)

### `tokenizers`

Occurrences: 3

Context: ...import copyfile from typing import Optional  from tokenizers import processors  from ...tokenization_utils imp...

[View in documentation](tokenization_nllb_fast.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...ments.      Examples:      ```python     >>> from transformers import NllbTokenizerFast      >>> tokenizer = Nll...

[View in documentation](tokenization_nllb_fast.py_docs.md)

### `typing`

Occurrences: 1

Context: ...ense.  import os from shutil import copyfile from typing import Optional  from tokenizers import processor...

[View in documentation](tokenization_nllb_fast.py_docs.md)

### `unk_token`

Occurrences: 4

Context: ... sequence when built with special tokens.         unk_token (`str`, *optional*, defaults to `"<unk>"`):      ...

[View in documentation](tokenization_nllb_fast.py_docs.md)

### `vocab_file`

Occurrences: 10

Context: ...ging.get_logger(__name__)   VOCAB_FILES_NAMES = {"vocab_file": "sentencepiece.bpe.model", "tokenizer_file": "t...

[View in documentation](tokenization_nllb_fast.py_docs.md)

### `vocab_files_names`

Occurrences: 1

Context: ... as target language for translation.     """      vocab_files_names = VOCAB_FILES_NAMES     model_input_names = ["inp...

[View in documentation](tokenization_nllb_fast.py_docs.md)

