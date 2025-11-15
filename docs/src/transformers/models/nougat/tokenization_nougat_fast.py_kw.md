# Keywords: tokenization_nougat_fast.py

**File**: `src/transformers/models/nougat/tokenization_nougat_fast.py`
**Keywords extracted**: 75

---

## Keyword Index

### `HuggingFace`

Occurrences: 2

Context: ...# coding=utf-8 # Copyright 2023 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](tokenization_nougat_fast.py_docs.md)

### `Levenshtein`

Occurrences: 2

Context: ...ackends   if is_levenshtein_available():     from Levenshtein import ratio  if is_nltk_available():     import ...

[View in documentation](tokenization_nougat_fast.py_docs.md)

### `LookupError`

Occurrences: 1

Context: ...             generation += " "             except LookupError:                 # add space just in case. Will s...

[View in documentation](tokenization_nougat_fast.py_docs.md)

### `NougatTokenizerFast`

Occurrences: 2

Context: ...       pass      return to_delete.strip()   class NougatTokenizerFast(PreTrainedTokenizerFast):     """     Fast tokeni...

[View in documentation](tokenization_nougat_fast.py_docs.md)

### `Optional`

Occurrences: 3

Context: ...om multiprocessing import Pool from typing import Optional, Union  import numpy as np  from transformers.tok...

[View in documentation](tokenization_nougat_fast.py_docs.md)

### `Pool`

Occurrences: 2

Context: ...ctools import partial from multiprocessing import Pool from typing import Optional, Union  import numpy ...

[View in documentation](tokenization_nougat_fast.py_docs.md)

### `PreTrainedTokenizerFast`

Occurrences: 3

Context: ... from transformers.tokenization_utils_fast import PreTrainedTokenizerFast  from ...utils import is_levenshtein_available, i...

[View in documentation](tokenization_nougat_fast.py_docs.md)

### `SentencePiece`

Occurrences: 1

Context: ...     vocab_file (`str`, *optional*):             [SentencePiece](https://github.com/google/sentencepiece) file (g...

[View in documentation](tokenization_nougat_fast.py_docs.md)

### `StopIteration`

Occurrences: 1

Context: ...  if a != b:                 break         except StopIteration:             break     if check_start_flag and "*...

[View in documentation](tokenization_nougat_fast.py_docs.md)

### `UnboundLocalError`

Occurrences: 1

Context: ...        to_delete = to_delete[:-delta]     except UnboundLocalError:         pass      return to_delete.strip()   cla...

[View in documentation](tokenization_nougat_fast.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...n_mask"]     slow_tokenizer_class = None      def __init__(         self,         vocab_file=None,         t...

[View in documentation](tokenization_nougat_fast.py_docs.md)

### `_clean`

Occurrences: 3

Context: ...urn text_out   def remove_numbers(lines):     def _clean(s):         return re.sub(r"(?:[\d_]|\*\*)", "", ...

[View in documentation](tokenization_nougat_fast.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ...ILES_NAMES     model_input_names = ["input_ids", "attention_mask"]     slow_tokenizer_class = None      def __init...

[View in documentation](tokenization_nougat_fast.py_docs.md)

### `bos_token`

Occurrences: 4

Context: ...et to be this             token instead.          bos_token (`str`, *optional*, defaults to `"<s>"`):        ...

[View in documentation](tokenization_nougat_fast.py_docs.md)

### `check_start_flag`

Occurrences: 3

Context: ...lean_text[slice[0]]     section = list(slice)     check_start_flag = False     # backwards pass, at most 5 lines    ...

[View in documentation](tokenization_nougat_fast.py_docs.md)

### `clean_lines`

Occurrences: 15

Context: ..._clean(l))     return out   def get_slices(lines, clean_lines):     """     Get slices of text based on specifi...

[View in documentation](tokenization_nougat_fast.py_docs.md)

### `clean_text`

Occurrences: 3

Context: ...sli[0] > 15]   def remove_slice_from_lines(lines, clean_text, slice) -> str:     """     Remove a slice of tex...

[View in documentation](tokenization_nougat_fast.py_docs.md)

### `clean_up_tokenization_spaces`

Occurrences: 4

Context: ...everything needed to load the tokenizer.          clean_up_tokenization_spaces (`str`, *optional*, defaults to `False`):        ...

[View in documentation](tokenization_nougat_fast.py_docs.md)

### `correct_tables`

Occurrences: 3

Context: ...     text,         )         return text      def correct_tables(self, generation: str) -> str:         """       ...

[View in documentation](tokenization_nougat_fast.py_docs.md)

### `eos_token`

Occurrences: 4

Context: ...Can be used a sequence classifier token.          eos_token (`str`, *optional*, defaults to `"</s>"`):       ...

[View in documentation](tokenization_nougat_fast.py_docs.md)

### `find_next_punctuation`

Occurrences: 3

Context: ...cement)      return "\n".join(output_lines)   def find_next_punctuation(text: str, start_idx=0):     """     Find the ind...

[View in documentation](tokenization_nougat_fast.py_docs.md)

### `fix_markdown`

Occurrences: 11

Context: ...   def post_process_single(self, generation: str, fix_markdown: bool = True) -> str:         """         Postpro...

[View in documentation](tokenization_nougat_fast.py_docs.md)

### `functools`

Occurrences: 1

Context: ...t tokenizer class for Nougat. """  import re from functools import partial from multiprocessing import Pool f...

[View in documentation](tokenization_nougat_fast.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...k_available():     import nltk   logger = logging.get_logger(__name__)   VOCAB_FILES_NAMES = {"tokenizer_file"...

[View in documentation](tokenization_nougat_fast.py_docs.md)

### `get_slices`

Occurrences: 2

Context: ...       out.append(_clean(l))     return out   def get_slices(lines, clean_lines):     """     Get slices of te...

[View in documentation](tokenization_nougat_fast.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ...mes = VOCAB_FILES_NAMES     model_input_names = ["input_ids", "attention_mask"]     slow_tokenizer_class = No...

[View in documentation](tokenization_nougat_fast.py_docs.md)

### `is_levenshtein_available`

Occurrences: 2

Context: ...ort PreTrainedTokenizerFast  from ...utils import is_levenshtein_available, is_nltk_available, logging, requires_backends   ...

[View in documentation](tokenization_nougat_fast.py_docs.md)

### `is_nltk_available`

Occurrences: 2

Context: ...t  from ...utils import is_levenshtein_available, is_nltk_available, logging, requires_backends   if is_levenshtein_a...

[View in documentation](tokenization_nougat_fast.py_docs.md)

### `last_word`

Occurrences: 2

Context: ...n"         else:             try:                 last_word = generation.split(" ")[-1]                 if la...

[View in documentation](tokenization_nougat_fast.py_docs.md)

### `line_idx`

Occurrences: 11

Context: ...lse     # backwards pass, at most 5 lines     for line_idx in range(max(0, slice[0] - 1), max(0, slice[0] - ...

[View in documentation](tokenization_nougat_fast.py_docs.md)

### `line_no`

Occurrences: 3

Context: ...eration.split("\n")     output_lines = []     for line_no, line in enumerate(lines):         match = re.sea...

[View in documentation](tokenization_nougat_fast.py_docs.md)

### `mainly`

Occurrences: 1

Context: ...e information regarding those methods. This class mainly adds Nougat-specific     methods for postprocessi...

[View in documentation](tokenization_nougat_fast.py_docs.md)

### `markdown_compatible`

Occurrences: 2

Context: ...AMES = {"tokenizer_file": "tokenizer.json"}   def markdown_compatible(text: str) -> str:     """     Make text compatib...

[View in documentation](tokenization_nougat_fast.py_docs.md)

### `max_repetition_length`

Occurrences: 6

Context: ... find a length at which the tail is repeating     max_repetition_length = None     for repetition_length in range(min_len...

[View in documentation](tokenization_nougat_fast.py_docs.md)

### `min_len`

Occurrences: 4

Context: ...return None   def truncate_repetitions(text: str, min_len: int = 30) -> str:     """     Attempt to truncat...

[View in documentation](tokenization_nougat_fast.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...""      vocab_files_names = VOCAB_FILES_NAMES     model_input_names = ["input_ids", "attention_mask"]     slow_tokeni...

[View in documentation](tokenization_nougat_fast.py_docs.md)

### `multiprocessing`

Occurrences: 3

Context: ..."""  import re from functools import partial from multiprocessing import Pool from typing import Optional, Union  i...

[View in documentation](tokenization_nougat_fast.py_docs.md)

### `nltk`

Occurrences: 3

Context: ... import ratio  if is_nltk_available():     import nltk   logger = logging.get_logger(__name__)   VOCAB_F...

[View in documentation](tokenization_nougat_fast.py_docs.md)

### `normalize_list_like_lines`

Occurrences: 2

Context: ...`", text, flags=re.DOTALL)      return text   def normalize_list_like_lines(generation):     """     Normalize lines in the g...

[View in documentation](tokenization_nougat_fast.py_docs.md)

### `num_workers`

Occurrences: 5

Context: ...str]],         fix_markdown: bool = True,         num_workers: Optional[int] = None,     ) -> Union[str, list[s...

[View in documentation](tokenization_nougat_fast.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...t Pool from typing import Optional, Union  import numpy as np  from transformers.tokenization_utils_fast ...

[View in documentation](tokenization_nougat_fast.py_docs.md)

### `output_lines`

Occurrences: 4

Context: ....     """      lines = generation.split("\n")     output_lines = []     for line_no, line in enumerate(lines):  ...

[View in documentation](tokenization_nougat_fast.py_docs.md)

### `pad_token`

Occurrences: 4

Context: ...:             The end of sequence token.          pad_token (`str`, *optional*, defaults to `"<pad>"`):      ...

[View in documentation](tokenization_nougat_fast.py_docs.md)

### `partial`

Occurrences: 2

Context: ... for Nougat. """  import re from functools import partial from multiprocessing import Pool from typing impo...

[View in documentation](tokenization_nougat_fast.py_docs.md)

### `post_process_generation`

Occurrences: 1

Context: ...     else:             return generation      def post_process_generation(         self,         generation: Union[str, lis...

[View in documentation](tokenization_nougat_fast.py_docs.md)

### `post_process_single`

Occurrences: 4

Context: ...tabular}", "")         return generation      def post_process_single(self, generation: str, fix_markdown: bool = True)...

[View in documentation](tokenization_nougat_fast.py_docs.md)

### `potential_numeral`

Occurrences: 3

Context: ...merate(splits):             level = 0             potential_numeral, _, rest = item.strip().partition(" ")           ...

[View in documentation](tokenization_nougat_fast.py_docs.md)

### `potential_ref`

Occurrences: 3

Context: ...            section[0] = line_idx + 1             potential_ref = remove_numbers(lines[max(0, line_idx - 1)].part...

[View in documentation](tokenization_nougat_fast.py_docs.md)

### `ratio`

Occurrences: 6

Context: ...enshtein_available():     from Levenshtein import ratio  if is_nltk_available():     import nltk   logger...

[View in documentation](tokenization_nougat_fast.py_docs.md)

### `remove_hallucinated_references`

Occurrences: 2

Context: ...  )         self.vocab_file = vocab_file      def remove_hallucinated_references(self, text: str) -> str:         """         Remo...

[View in documentation](tokenization_nougat_fast.py_docs.md)

### `remove_numbers`

Occurrences: 5

Context: ...tuted_text_lower_out)]      return text_out   def remove_numbers(lines):     def _clean(s):         return re.sub(...

[View in documentation](tokenization_nougat_fast.py_docs.md)

### `remove_slice_from_lines`

Occurrences: 2

Context: ... for sli in slices if sli[1] - sli[0] > 15]   def remove_slice_from_lines(lines, clean_text, slice) -> str:     """     Rem...

[View in documentation](tokenization_nougat_fast.py_docs.md)

### `repeating_tail`

Occurrences: 2

Context: ...      # this is the tail with the repetitions     repeating_tail = text_lower[len(substituted_text_lower) :]      ...

[View in documentation](tokenization_nougat_fast.py_docs.md)

### `repetition_length`

Occurrences: 4

Context: ...epeating     max_repetition_length = None     for repetition_length in range(min_len, int(text_length / 2)):         ...

[View in documentation](tokenization_nougat_fast.py_docs.md)

### `requires_backends`

Occurrences: 2

Context: ...evenshtein_available, is_nltk_available, logging, requires_backends   if is_levenshtein_available():     from Levensh...

[View in documentation](tokenization_nougat_fast.py_docs.md)

### `sentence_end`

Occurrences: 4

Context: ... = substituted_text_lower     while True:         sentence_end = find_next_punctuation(text_lower, len(substitut...

[View in documentation](tokenization_nougat_fast.py_docs.md)

### `sentence_start`

Occurrences: 3

Context: ...t_lower, len(substituted_text_lower_out))         sentence_start = find_next_punctuation(text_lower[::-1], len(sub...

[View in documentation](tokenization_nougat_fast.py_docs.md)

### `slow_tokenizer_class`

Occurrences: 1

Context: ...input_names = ["input_ids", "attention_mask"]     slow_tokenizer_class = None      def __init__(         self,         v...

[View in documentation](tokenization_nougat_fast.py_docs.md)

### `start_idx`

Occurrences: 3

Context: ...put_lines)   def find_next_punctuation(text: str, start_idx=0):     """     Find the index of the next punctu...

[View in documentation](tokenization_nougat_fast.py_docs.md)

### `substituted_text`

Occurrences: 3

Context: ...h:]      # remove all but the last repetition     substituted_text = text     substituted_text_lower = text_lower   ...

[View in documentation](tokenization_nougat_fast.py_docs.md)

### `substituted_text_lower`

Occurrences: 6

Context: ...e last repetition     substituted_text = text     substituted_text_lower = text_lower     while substituted_text_lower.end...

[View in documentation](tokenization_nougat_fast.py_docs.md)

### `substituted_text_lower_out`

Occurrences: 5

Context: ... and make sure last sentence is not repeating     substituted_text_lower_out = substituted_text_lower     while True:         ...

[View in documentation](tokenization_nougat_fast.py_docs.md)

### `text_length`

Occurrences: 5

Context: ...ncated.     """     text_lower = text.lower()     text_length = len(text_lower)      if text_length < 2 * min_l...

[View in documentation](tokenization_nougat_fast.py_docs.md)

### `text_lower`

Occurrences: 11

Context: ...ing with repeated segments truncated.     """     text_lower = text.lower()     text_length = len(text_lower) ...

[View in documentation](tokenization_nougat_fast.py_docs.md)

### `text_out`

Occurrences: 2

Context: ...       break         else:             break      text_out = text[: len(substituted_text_lower_out)]      re...

[View in documentation](tokenization_nougat_fast.py_docs.md)

### `to_delete`

Occurrences: 12

Context: ...ction[1]:         section[1] = len(lines) - 1     to_delete = "\n".join(lines[section[0] : section[1] + 1])  ...

[View in documentation](tokenization_nougat_fast.py_docs.md)

### `tokenization_utils_fast`

Occurrences: 1

Context: ...nal, Union  import numpy as np  from transformers.tokenization_utils_fast import PreTrainedTokenizerFast  from ...utils imp...

[View in documentation](tokenization_nougat_fast.py_docs.md)

### `tokenizer_file`

Occurrences: 5

Context: ...ging.get_logger(__name__)   VOCAB_FILES_NAMES = {"tokenizer_file": "tokenizer.json"}   def markdown_compatible(tex...

[View in documentation](tokenization_nougat_fast.py_docs.md)

### `transformers.tokenization_utils_fast`

Occurrences: 1

Context: ... import Optional, Union  import numpy as np  from transformers.tokenization_utils_fast import PreTrainedTokenizerFast  from ...utils imp...

[View in documentation](tokenization_nougat_fast.py_docs.md)

### `truncate_repetitions`

Occurrences: 2

Context: ...\n"]:             return i      return None   def truncate_repetitions(text: str, min_len: int = 30) -> str:     """    ...

[View in documentation](tokenization_nougat_fast.py_docs.md)

### `typing`

Occurrences: 1

Context: ...ort partial from multiprocessing import Pool from typing import Optional, Union  import numpy as np  from ...

[View in documentation](tokenization_nougat_fast.py_docs.md)

### `unk_token`

Occurrences: 4

Context: ...artifacts like extra             spaces.          unk_token (`str`, *optional*, defaults to `"<unk>"`):      ...

[View in documentation](tokenization_nougat_fast.py_docs.md)

### `vocab_file`

Occurrences: 6

Context: ...processing the generated text.      Args:         vocab_file (`str`, *optional*):             [SentencePiece](...

[View in documentation](tokenization_nougat_fast.py_docs.md)

### `vocab_files_names`

Occurrences: 1

Context: ...hing sequences of different lengths.     """      vocab_files_names = VOCAB_FILES_NAMES     model_input_names = ["inp...

[View in documentation](tokenization_nougat_fast.py_docs.md)

