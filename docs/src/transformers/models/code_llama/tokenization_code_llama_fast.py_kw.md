# Keywords: tokenization_code_llama_fast.py

**File**: `src/transformers/models/code_llama/tokenization_code_llama_fast.py`
**Keywords extracted**: 76

---

## Keyword Index

### `ByteFallback`

Occurrences: 1

Context: ...-level Byte-Pair-Encoding.      This uses notably ByteFallback and no normalization.      ```python     >>> from...

[View in documentation](tokenization_code_llama_fast.py_docs.md)

### `CodeLlama`

Occurrences: 2

Context: ...fault configuration match that of     [meta-llama/CodeLlama-7b-Instruct-hf](https://huggingface.co/meta-llama...

[View in documentation](tokenization_code_llama_fast.py_docs.md)

### `CodeLlamaTokenizer`

Occurrences: 3

Context: ...lable():     from .tokenization_code_llama import CodeLlamaTokenizer else:     CodeLlamaTokenizer = None  logger = log...

[View in documentation](tokenization_code_llama_fast.py_docs.md)

### `CodeLlamaTokenizerFast`

Occurrences: 4

Context: ...n't share false information.""" # fmt: on   class CodeLlamaTokenizerFast(PreTrainedTokenizerFast):     """     Construct a...

[View in documentation](tokenization_code_llama_fast.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2023 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](tokenization_code_llama_fast.py_docs.md)

### `LlamaTokenizerFast`

Occurrences: 2

Context: ...transformers.models.llama.tokenization_llama_fast.LlamaTokenizerFast.update_post_processor     def update_post_process...

[View in documentation](tokenization_code_llama_fast.py_docs.md)

### `Optional`

Occurrences: 4

Context: ...os from shutil import copyfile from typing import Optional  from tokenizers import normalizers, processors  ...

[View in documentation](tokenization_code_llama_fast.py_docs.md)

### `PreTrainedTokenizerFast`

Occurrences: 3

Context: ...rocessors  from ...tokenization_utils_fast import PreTrainedTokenizerFast from ...utils import is_sentencepiece_available, ...

[View in documentation](tokenization_code_llama_fast.py_docs.md)

### `SentencePiece`

Occurrences: 1

Context: ...     vocab_file (`str`, *optional*):             [SentencePiece](https://github.com/google/sentencepiece) file (g...

[View in documentation](tokenization_code_llama_fast.py_docs.md)

### `TemplateProcessing`

Occurrences: 2

Context: ...      self._tokenizer.post_processor = processors.TemplateProcessing(             single=single, pair=pair, special_to...

[View in documentation](tokenization_code_llama_fast.py_docs.md)

### `ValueError`

Occurrences: 4

Context: ...is None and self.add_bos_token:             raise ValueError("add_bos_token = True but bos_token = None")     ...

[View in documentation](tokenization_code_llama_fast.py_docs.md)

### `__init__`

Occurrences: 2

Context: ..._names = ["input_ids", "attention_mask"]      def __init__(         self,         vocab_file=None,         t...

[View in documentation](tokenization_code_llama_fast.py_docs.md)

### `add_bos_token`

Occurrences: 15

Context: ...nal special tokens used by the tokenizer.         add_bos_token (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](tokenization_code_llama_fast.py_docs.md)

### `add_eos_token`

Occurrences: 14

Context: ...sequence token at the start of sequences.         add_eos_token (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](tokenization_code_llama_fast.py_docs.md)

### `add_special_tokens`

Occurrences: 10

Context: ...illing_processor(self, reset, suffix_first=False, add_special_tokens=True):         """         Updates the normalizer...

[View in documentation](tokenization_code_llama_fast.py_docs.md)

### `additional_special_tokens`

Occurrences: 7

Context: ... the input between the prefix and suffix.         additional_special_tokens (`list[str]`, *optional*):             Additional...

[View in documentation](tokenization_code_llama_fast.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ...e = "left"     model_input_names = ["input_ids", "attention_mask"]      def __init__(         self,         vocab_...

[View in documentation](tokenization_code_llama_fast.py_docs.md)

### `bos_token`

Occurrences: 11

Context: ...63, 1243]     ```      If you want to change the `bos_token` or the `eos_token`, make sure to specify them wh...

[View in documentation](tokenization_code_llama_fast.py_docs.md)

### `bos_token_id`

Occurrences: 6

Context: ...         """         bos = self.bos_token         bos_token_id = self.bos_token_id         if bos is None and se...

[View in documentation](tokenization_code_llama_fast.py_docs.md)

### `build_inputs_with_special_tokens`

Occurrences: 1

Context: ..._file)          return (out_vocab_file,)      def build_inputs_with_special_tokens(         self, token_ids_0: list[int], token_ids_...

[View in documentation](tokenization_code_llama_fast.py_docs.md)

### `can_save_slow_tokenizer`

Occurrences: 1

Context: ...l[str] = None) -> tuple[str]:         if not self.can_save_slow_tokenizer:             raise ValueError(                 "Y...

[View in documentation](tokenization_code_llama_fast.py_docs.md)

### `clean_up_tokenization_spaces`

Occurrences: 4

Context: ... everything needed to load the tokenizer.         clean_up_tokenization_spaces (`str`, *optional*, defaults to `False`):        ...

[View in documentation](tokenization_code_llama_fast.py_docs.md)

### `convert_tokens_to_ids`

Occurrences: 4

Context: ...None:             return None         return self.convert_tokens_to_ids(self.prefix_token)      @property     def middle_...

[View in documentation](tokenization_code_llama_fast.py_docs.md)

### `copyfile`

Occurrences: 2

Context: ...s under the License. import os from shutil import copyfile from typing import Optional  from tokenizers impo...

[View in documentation](tokenization_code_llama_fast.py_docs.md)

### `decoder_input_ids`

Occurrences: 1

Context: ...(for encoder) `X [eos, src_lang_code]`         - `decoder_input_ids`: (for decoder) `X [eos, tgt_lang_code]`         ...

[View in documentation](tokenization_code_llama_fast.py_docs.md)

### `encode_plus`

Occurrences: 3

Context: ... special_tokens=special_tokens         )      def encode_plus(self, text, text_pair=None, suffix_first=False, a...

[View in documentation](tokenization_code_llama_fast.py_docs.md)

### `eos_token`

Occurrences: 10

Context: ...    If you want to change the `bos_token` or the `eos_token`, make sure to specify them when initializing the...

[View in documentation](tokenization_code_llama_fast.py_docs.md)

### `eos_token_id`

Occurrences: 6

Context: ...en = None")          eos = self.eos_token         eos_token_id = self.eos_token_id         if eos is None and se...

[View in documentation](tokenization_code_llama_fast.py_docs.md)

### `eot_id`

Occurrences: 1

Context: ..._to_ids(self.suffix_token)      @property     def eot_id(self):         if self._eot_token is None:       ...

[View in documentation](tokenization_code_llama_fast.py_docs.md)

### `eot_token`

Occurrences: 8

Context: ...         Suffix token used for infilling.         eot_token (`str`, *optional*, defaults to `"▁<EOT>"`):     ...

[View in documentation](tokenization_code_llama_fast.py_docs.md)

### `filename_prefix`

Occurrences: 3

Context: ...   def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> tuple[str]:         if ...

[View in documentation](tokenization_code_llama_fast.py_docs.md)

### `fill_token`

Occurrences: 9

Context: ...    End of text token used for infilling.         fill_token (`str`, *optional*, defaults to `"<FILL_ME>"`):  ...

[View in documentation](tokenization_code_llama_fast.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ...rFast      >>> tokenizer = CodeLlamaTokenizerFast.from_pretrained("hf-internal-testing/llama-tokenizer")     >>> to...

[View in documentation](tokenization_code_llama_fast.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...:     CodeLlamaTokenizer = None  logger = logging.get_logger(__name__) VOCAB_FILES_NAMES = {"vocab_file": "tok...

[View in documentation](tokenization_code_llama_fast.py_docs.md)

### `input_ids`

Occurrences: 2

Context: ...  padding_side = "left"     model_input_names = ["input_ids", "attention_mask"]      def __init__(         se...

[View in documentation](tokenization_code_llama_fast.py_docs.md)

### `is_sentencepiece_available`

Occurrences: 2

Context: ...port PreTrainedTokenizerFast from ...utils import is_sentencepiece_available, logging   if is_sentencepiece_available():     f...

[View in documentation](tokenization_code_llama_fast.py_docs.md)

### `middle_id`

Occurrences: 6

Context: ... return self._middle_token      @property     def middle_id(self):         if self._middle_token is None:    ...

[View in documentation](tokenization_code_llama_fast.py_docs.md)

### `middle_token`

Occurrences: 12

Context: ...         Prefix token used for infilling.         middle_token (`str`, *optional*, defaults to `"▁<MID>"`):     ...

[View in documentation](tokenization_code_llama_fast.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ... CodeLlamaTokenizer     padding_side = "left"     model_input_names = ["input_ids", "attention_mask"]      def __init...

[View in documentation](tokenization_code_llama_fast.py_docs.md)

### `normalizers`

Occurrences: 5

Context: ...om typing import Optional  from tokenizers import normalizers, processors  from ...tokenization_utils_fast impo...

[View in documentation](tokenization_code_llama_fast.py_docs.md)

### `out_vocab_file`

Occurrences: 4

Context: ...hould be a directory")             return         out_vocab_file = os.path.join(             save_directory, (file...

[View in documentation](tokenization_code_llama_fast.py_docs.md)

### `padding_side`

Occurrences: 1

Context: ...    slow_tokenizer_class = CodeLlamaTokenizer     padding_side = "left"     model_input_names = ["input_ids", "a...

[View in documentation](tokenization_code_llama_fast.py_docs.md)

### `post_processor`

Occurrences: 4

Context: ...pend((eos, eos_token_id))         self._tokenizer.post_processor = processors.TemplateProcessing(             sing...

[View in documentation](tokenization_code_llama_fast.py_docs.md)

### `prefix_id`

Occurrences: 6

Context: ... return self._prefix_token      @property     def prefix_id(self):         if self._prefix_token is None:    ...

[View in documentation](tokenization_code_llama_fast.py_docs.md)

### `prefix_token`

Occurrences: 12

Context: ...):             The end of sequence token.         prefix_token (`str`, *optional*, defaults to `"▁<PRE>"`):     ...

[View in documentation](tokenization_code_llama_fast.py_docs.md)

### `save_directory`

Occurrences: 4

Context: ...ast.save_vocabulary     def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> t...

[View in documentation](tokenization_code_llama_fast.py_docs.md)

### `save_vocabulary`

Occurrences: 2

Context: ....llama.tokenization_llama_fast.LlamaTokenizerFast.save_vocabulary     def save_vocabulary(self, save_directory: str...

[View in documentation](tokenization_code_llama_fast.py_docs.md)

### `set_infilling_processor`

Occurrences: 3

Context: ...lue         self.update_post_processor()      def set_infilling_processor(self, reset, suffix_first=False, add_special_toke...

[View in documentation](tokenization_code_llama_fast.py_docs.md)

### `set_lang`

Occurrences: 1

Context: ...cial tokens. The special tokens depend on calling set_lang.          An NLLB sequence has the following form...

[View in documentation](tokenization_code_llama_fast.py_docs.md)

### `shutil`

Occurrences: 1

Context: ...d # limitations under the License. import os from shutil import copyfile from typing import Optional  from...

[View in documentation](tokenization_code_llama_fast.py_docs.md)

### `slow_tokenizer_class`

Occurrences: 1

Context: ...""      vocab_files_names = VOCAB_FILES_NAMES     slow_tokenizer_class = CodeLlamaTokenizer     padding_side = "left"   ...

[View in documentation](tokenization_code_llama_fast.py_docs.md)

### `special_tokens`

Occurrences: 11

Context: ... + ':1') if self.add_eos_token else ''}"          special_tokens = []         if self.add_bos_token:             s...

[View in documentation](tokenization_code_llama_fast.py_docs.md)

### `src_lang_code`

Occurrences: 1

Context: ...ce:          - `input_ids` (for encoder) `X [eos, src_lang_code]`         - `decoder_input_ids`: (for decoder) `X...

[View in documentation](tokenization_code_llama_fast.py_docs.md)

### `suffix_first`

Occurrences: 6

Context: ...r()      def set_infilling_processor(self, reset, suffix_first=False, add_special_tokens=True):         """     ...

[View in documentation](tokenization_code_llama_fast.py_docs.md)

### `suffix_id`

Occurrences: 6

Context: ... return self._suffix_token      @property     def suffix_id(self):         if self._suffix_token is None:    ...

[View in documentation](tokenization_code_llama_fast.py_docs.md)

### `suffix_token`

Occurrences: 12

Context: ...         Middle token used for infilling.         suffix_token (`str`, *optional*, defaults to `"▁<SUF>"`):     ...

[View in documentation](tokenization_code_llama_fast.py_docs.md)

### `text_pair`

Occurrences: 10

Context: ...tokens         )      def encode_plus(self, text, text_pair=None, suffix_first=False, add_special_tokens=True...

[View in documentation](tokenization_code_llama_fast.py_docs.md)

### `tgt_lang_code`

Occurrences: 1

Context: ...    - `decoder_input_ids`: (for decoder) `X [eos, tgt_lang_code]`          BOS is never used. Pairs of sequences ...

[View in documentation](tokenization_code_llama_fast.py_docs.md)

### `tokenization_code_llama`

Occurrences: 1

Context: ...ging   if is_sentencepiece_available():     from .tokenization_code_llama import CodeLlamaTokenizer else:     CodeLlamaToke...

[View in documentation](tokenization_code_llama_fast.py_docs.md)

### `tokenization_llama_fast`

Occurrences: 2

Context: ...oken      # Copied from transformers.models.llama.tokenization_llama_fast.LlamaTokenizerFast.update_post_processor     def ...

[View in documentation](tokenization_code_llama_fast.py_docs.md)

### `tokenization_utils_fast`

Occurrences: 1

Context: ...okenizers import normalizers, processors  from ...tokenization_utils_fast import PreTrainedTokenizerFast from ...utils impo...

[View in documentation](tokenization_code_llama_fast.py_docs.md)

### `tokenizer_config`

Occurrences: 1

Context: ....co/meta-llama/CodeLlama-7b-Instruct-hf/blob/main/tokenizer_config.json)     which supports prompt infilling.      A...

[View in documentation](tokenization_code_llama_fast.py_docs.md)

### `tokenizer_file`

Occurrences: 5

Context: ..._FILES_NAMES = {"vocab_file": "tokenizer.model", "tokenizer_file": "tokenizer.json"}  SPIECE_UNDERLINE = "▁"   B_I...

[View in documentation](tokenization_code_llama_fast.py_docs.md)

### `tokenizers`

Occurrences: 4

Context: ...import copyfile from typing import Optional  from tokenizers import normalizers, processors  from ...tokenizat...

[View in documentation](tokenization_code_llama_fast.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...and no normalization.      ```python     >>> from transformers import CodeLlamaTokenizerFast      >>> tokenizer ...

[View in documentation](tokenization_code_llama_fast.py_docs.md)

### `transformers.models.llama.tokenization_llama_fast.LlamaTokenizerFast.save_vocabulary`

Occurrences: 1

Context: ...or(True)         return tokens      # Copied from transformers.models.llama.tokenization_llama_fast.LlamaTokenizerFast.save_vocabulary     def save_vocabulary(self, save_directory: str...

[View in documentation](tokenization_code_llama_fast.py_docs.md)

### `transformers.models.llama.tokenization_llama_fast.LlamaTokenizerFast.update_post_processor`

Occurrences: 1

Context: ...  self.fill_token = fill_token      # Copied from transformers.models.llama.tokenization_llama_fast.LlamaTokenizerFast.update_post_processor     def update_post_processor(self):         """ ...

[View in documentation](tokenization_code_llama_fast.py_docs.md)

### `typing`

Occurrences: 1

Context: ...cense. import os from shutil import copyfile from typing import Optional  from tokenizers import normalize...

[View in documentation](tokenization_code_llama_fast.py_docs.md)

### `unk_token`

Occurrences: 4

Context: ... artifacts like extra             spaces.         unk_token (`str`, *optional*, defaults to `"<unk>"`):      ...

[View in documentation](tokenization_code_llama_fast.py_docs.md)

### `update_post_processor`

Occurrences: 7

Context: ...en initializing the model, or     call `tokenizer.update_post_processor()` to make sure that the post-processing is corre...

[View in documentation](tokenization_code_llama_fast.py_docs.md)

### `use_default_system_prompt`

Occurrences: 6

Context: ...f sequence token at the end of sequences.         use_default_system_prompt (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](tokenization_code_llama_fast.py_docs.md)

### `vocab_file`

Occurrences: 10

Context: ...ogging.get_logger(__name__) VOCAB_FILES_NAMES = {"vocab_file": "tokenizer.model", "tokenizer_file": "tokenizer...

[View in documentation](tokenization_code_llama_fast.py_docs.md)

### `vocab_files_names`

Occurrences: 1

Context: ...tem prompt for Llama should be used.     """      vocab_files_names = VOCAB_FILES_NAMES     slow_tokenizer_class = Co...

[View in documentation](tokenization_code_llama_fast.py_docs.md)

