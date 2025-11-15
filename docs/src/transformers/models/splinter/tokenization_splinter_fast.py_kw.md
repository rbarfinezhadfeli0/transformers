# Keywords: tokenization_splinter_fast.py

**File**: `src/transformers/models/splinter/tokenization_splinter_fast.py`
**Keywords extracted**: 52

---

## Keyword Index

### `HuggingFace`

Occurrences: 2

Context: ...pyright 2021 Tel AViv University, AllenAI and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](tokenization_splinter_fast.py_docs.md)

### `Optional`

Occurrences: 5

Context: ... for Splinter."""  import json from typing import Optional  from tokenizers import normalizers  from ...toke...

[View in documentation](tokenization_splinter_fast.py_docs.md)

### `PreTrainedTokenizerFast`

Occurrences: 3

Context: ...rmalizers  from ...tokenization_utils_fast import PreTrainedTokenizerFast from ...utils import logging from .tokenization_s...

[View in documentation](tokenization_splinter_fast.py_docs.md)

### `SplinterTokenizer`

Occurrences: 2

Context: ...import logging from .tokenization_splinter import SplinterTokenizer   logger = logging.get_logger(__name__)  VOCAB_FI...

[View in documentation](tokenization_splinter_fast.py_docs.md)

### `SplinterTokenizerFast`

Occurrences: 2

Context: ...FILES_NAMES = {"vocab_file": "vocab.txt"}   class SplinterTokenizerFast(PreTrainedTokenizerFast):     r"""     Construct ...

[View in documentation](tokenization_splinter_fast.py_docs.md)

### `WordPiece`

Occurrences: 1

Context: ... by HuggingFace's *tokenizers* library). Based on WordPiece.      This tokenizer inherits from [`PreTrainedTo...

[View in documentation](tokenization_splinter_fast.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...slow_tokenizer_class = SplinterTokenizer      def __init__(         self,         vocab_file=None,         t...

[View in documentation](tokenization_splinter_fast.py_docs.md)

### `additional_special_tokens`

Occurrences: 1

Context: ...         strip_accents=strip_accents,             additional_special_tokens=(question_token,),             **kwargs,         ...

[View in documentation](tokenization_splinter_fast.py_docs.md)

### `backend_tokenizer`

Occurrences: 2

Context: ...       )          pre_tok_state = json.loads(self.backend_tokenizer.normalizer.__getstate__())         if (          ...

[View in documentation](tokenization_splinter_fast.py_docs.md)

### `build_inputs_with_special_tokens`

Occurrences: 1

Context: ...nvert_tokens_to_ids(self.question_token)      def build_inputs_with_special_tokens(         self, token_ids_0: list[int], token_ids_...

[View in documentation](tokenization_splinter_fast.py_docs.md)

### `clean_text`

Occurrences: 1

Context: ...or constructing question representations.         clean_text (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](tokenization_splinter_fast.py_docs.md)

### `cls_token`

Occurrences: 4

Context: ... batching sequences of different lengths.         cls_token (`str`, *optional*, defaults to `"[CLS]"`):      ...

[View in documentation](tokenization_splinter_fast.py_docs.md)

### `cls_token_id`

Occurrences: 3

Context: ... if token_ids_1 is None:             return [self.cls_token_id] + token_ids_0 + [self.sep_token_id]          cls...

[View in documentation](tokenization_splinter_fast.py_docs.md)

### `context_tokens`

Occurrences: 1

Context: ...wering: `[CLS] question_tokens [QUESTION] . [SEP] context_tokens [SEP]`          Args:             token_ids_0 (`l...

[View in documentation](tokenization_splinter_fast.py_docs.md)

### `convert_tokens_to_ids`

Occurrences: 3

Context: ...  representation.         """         return self.convert_tokens_to_ids(self.question_token)      def build_inputs_with_s...

[View in documentation](tokenization_splinter_fast.py_docs.md)

### `create_token_type_ids_from_sequences`

Occurrences: 1

Context: ...ep + token_ids_1 + question_suffix + sep      def create_token_type_ids_from_sequences(         self, token_ids_0: list[int], token_ids_...

[View in documentation](tokenization_splinter_fast.py_docs.md)

### `do_lower_case`

Occurrences: 9

Context: ...          File containing the vocabulary.         do_lower_case (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](tokenization_splinter_fast.py_docs.md)

### `filename_prefix`

Occurrences: 2

Context: ...   def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> tuple[str]:         fil...

[View in documentation](tokenization_splinter_fast.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...inter import SplinterTokenizer   logger = logging.get_logger(__name__)  VOCAB_FILES_NAMES = {"vocab_file": "vo...

[View in documentation](tokenization_splinter_fast.py_docs.md)

### `json`

Occurrences: 2

Context: ...ast Tokenization classes for Splinter."""  import json from typing import Optional  from tokenizers impo...

[View in documentation](tokenization_splinter_fast.py_docs.md)

### `logging`

Occurrences: 2

Context: ...port PreTrainedTokenizerFast from ...utils import logging from .tokenization_splinter import SplinterTokeni...

[View in documentation](tokenization_splinter_fast.py_docs.md)

### `mask_token`

Occurrences: 4

Context: ... sequence when built with special tokens.         mask_token (`str`, *optional*, defaults to `"[MASK]"`):     ...

[View in documentation](tokenization_splinter_fast.py_docs.md)

### `multiple`

Occurrences: 1

Context: ...oken, which is used when building a sequence from multiple sequences, e.g. two sequences for             seq...

[View in documentation](tokenization_splinter_fast.py_docs.md)

### `normalizers`

Occurrences: 2

Context: ...om typing import Optional  from tokenizers import normalizers  from ...tokenization_utils_fast import PreTraine...

[View in documentation](tokenization_splinter_fast.py_docs.md)

### `pad_on_right`

Occurrences: 2

Context: ...int]`):                 The question token IDs if pad_on_right, else context tokens IDs             token_ids_1 ...

[View in documentation](tokenization_splinter_fast.py_docs.md)

### `pad_token`

Occurrences: 4

Context: ... of a sequence built with special tokens.         pad_token (`str`, *optional*, defaults to `"[PAD]"`):      ...

[View in documentation](tokenization_splinter_fast.py_docs.md)

### `padding_side`

Occurrences: 2

Context: ...[self.convert_tokens_to_ids(".")]         if self.padding_side == "right":             # Input is question-then-...

[View in documentation](tokenization_splinter_fast.py_docs.md)

### `pre_tok_class`

Occurrences: 2

Context: ..._accents) != strip_accents         ):             pre_tok_class = getattr(normalizers, pre_tok_state.pop("type"))...

[View in documentation](tokenization_splinter_fast.py_docs.md)

### `pre_tok_state`

Occurrences: 7

Context: ...token,),             **kwargs,         )          pre_tok_state = json.loads(self.backend_tokenizer.normalizer.__...

[View in documentation](tokenization_splinter_fast.py_docs.md)

### `question_suffix`

Occurrences: 6

Context: ...ken_id]         sep = [self.sep_token_id]         question_suffix = [self.question_token_id] + [self.convert_tokens...

[View in documentation](tokenization_splinter_fast.py_docs.md)

### `question_token`

Occurrences: 4

Context: ...oken which the model will try to predict.         question_token (`str`, *optional*, defaults to `"[QUESTION]"`): ...

[View in documentation](tokenization_splinter_fast.py_docs.md)

### `question_token_id`

Occurrences: 3

Context: ...lower_case = do_lower_case      @property     def question_token_id(self):         """         `Optional[int]`: Id of...

[View in documentation](tokenization_splinter_fast.py_docs.md)

### `question_tokens`

Occurrences: 1

Context: ... pair of sequences for question answering: `[CLS] question_tokens [QUESTION] . [SEP] context_tokens [SEP]`         ...

[View in documentation](tokenization_splinter_fast.py_docs.md)

### `save_directory`

Occurrences: 2

Context: ...uffix + sep) * [1]      def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> t...

[View in documentation](tokenization_splinter_fast.py_docs.md)

### `save_vocabulary`

Occurrences: 1

Context: ...ken_ids_1 + question_suffix + sep) * [1]      def save_vocabulary(self, save_directory: str, filename_prefix: Optio...

[View in documentation](tokenization_splinter_fast.py_docs.md)

### `sep_token`

Occurrences: 4

Context: ...set to be this             token instead.         sep_token (`str`, *optional*, defaults to `"[SEP]"`):      ...

[View in documentation](tokenization_splinter_fast.py_docs.md)

### `sep_token_id`

Occurrences: 3

Context: ... return [self.cls_token_id] + token_ids_0 + [self.sep_token_id]          cls = [self.cls_token_id]         sep =...

[View in documentation](tokenization_splinter_fast.py_docs.md)

### `slow_tokenizer_class`

Occurrences: 1

Context: ...""      vocab_files_names = VOCAB_FILES_NAMES     slow_tokenizer_class = SplinterTokenizer      def __init__(         se...

[View in documentation](tokenization_splinter_fast.py_docs.md)

### `strip_accents`

Occurrences: 9

Context: ...om/huggingface/transformers/issues/328)).         strip_accents (`bool`, *optional*):             Whether or not ...

[View in documentation](tokenization_splinter_fast.py_docs.md)

### `tokenization_splinter`

Occurrences: 1

Context: ...dTokenizerFast from ...utils import logging from .tokenization_splinter import SplinterTokenizer   logger = logging.get_l...

[View in documentation](tokenization_splinter_fast.py_docs.md)

### `tokenization_utils_fast`

Occurrences: 1

Context: ...onal  from tokenizers import normalizers  from ...tokenization_utils_fast import PreTrainedTokenizerFast from ...utils impo...

[View in documentation](tokenization_splinter_fast.py_docs.md)

### `tokenize_chinese_chars`

Occurrences: 4

Context: ...          whitespaces by the classic one.         tokenize_chinese_chars (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](tokenization_splinter_fast.py_docs.md)

### `tokenizer_file`

Occurrences: 3

Context: ..._(         self,         vocab_file=None,         tokenizer_file=None,         do_lower_case=True,         unk_tok...

[View in documentation](tokenization_splinter_fast.py_docs.md)

### `tokenizers`

Occurrences: 2

Context: ...""  import json from typing import Optional  from tokenizers import normalizers  from ...tokenization_utils_fa...

[View in documentation](tokenization_splinter_fast.py_docs.md)

### `typing`

Occurrences: 1

Context: ...zation classes for Splinter."""  import json from typing import Optional  from tokenizers import normalize...

[View in documentation](tokenization_splinter_fast.py_docs.md)

### `unk_token`

Occurrences: 4

Context: ...t to lowercase the input when tokenizing.         unk_token (`str`, *optional*, defaults to `"[UNK]"`):      ...

[View in documentation](tokenization_splinter_fast.py_docs.md)

### `vocab_file`

Occurrences: 4

Context: ...gging.get_logger(__name__)  VOCAB_FILES_NAMES = {"vocab_file": "vocab.txt"}   class SplinterTokenizerFast(PreT...

[View in documentation](tokenization_splinter_fast.py_docs.md)

### `vocab_files_names`

Occurrences: 1

Context: ...            The prefix for subwords.     """      vocab_files_names = VOCAB_FILES_NAMES     slow_tokenizer_class = Sp...

[View in documentation](tokenization_splinter_fast.py_docs.md)

### `wordpieces_prefix`

Occurrences: 1

Context: ...or `lowercase` (as in the original BERT).         wordpieces_prefix (`str`, *optional*, defaults to `"##"`):         ...

[View in documentation](tokenization_splinter_fast.py_docs.md)

