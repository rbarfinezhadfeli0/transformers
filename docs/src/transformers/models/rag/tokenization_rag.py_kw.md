# Keywords: tokenization_rag.py

**File**: `src/transformers/models/rag/tokenization_rag.py`
**Keywords extracted**: 48

---

## Keyword Index

### `AutoTokenizer`

Occurrences: 4

Context: ..._or_path, **kwargs):         # dynamically import AutoTokenizer         from ..auto.tokenization_auto import Auto...

[View in documentation](tokenization_rag.py_docs.md)

### `BatchEncoding`

Occurrences: 2

Context: ... Optional  from ...tokenization_utils_base import BatchEncoding from ...utils import logging from .configuration_...

[View in documentation](tokenization_rag.py_docs.md)

### `FutureWarning`

Occurrences: 1

Context: ...zer for more "             "details",             FutureWarning,         )         if max_length is None:        ...

[View in documentation](tokenization_rag.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...g=utf-8 # Copyright 2020, The RAG Authors and The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](tokenization_rag.py_docs.md)

### `Optional`

Occurrences: 5

Context: ..."""  import os import warnings from typing import Optional  from ...tokenization_utils_base import BatchEnco...

[View in documentation](tokenization_rag.py_docs.md)

### `RagConfig`

Occurrences: 2

Context: ...ils import logging from .configuration_rag import RagConfig   logger = logging.get_logger(__name__)   class R...

[View in documentation](tokenization_rag.py_docs.md)

### `RagTokenizer`

Occurrences: 2

Context: ...g   logger = logging.get_logger(__name__)   class RagTokenizer:     def __init__(self, question_encoder, generat...

[View in documentation](tokenization_rag.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...os.path.isfile(save_directory):             raise ValueError(f"Provided path ({save_directory}) should be a di...

[View in documentation](tokenization_rag.py_docs.md)

### `__call__`

Occurrences: 2

Context: ...r=question_encoder, generator=generator)      def __call__(self, *args, **kwargs):         return self.curre...

[View in documentation](tokenization_rag.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...et_logger(__name__)   class RagTokenizer:     def __init__(self, question_encoder, generator):         self....

[View in documentation](tokenization_rag.py_docs.md)

### `_switch_to_input_mode`

Occurrences: 1

Context: ...n self.generator.decode(*args, **kwargs)      def _switch_to_input_mode(self):         self.current_tokenizer = self.ques...

[View in documentation](tokenization_rag.py_docs.md)

### `_switch_to_target_mode`

Occurrences: 1

Context: ...urrent_tokenizer = self.question_encoder      def _switch_to_target_mode(self):         self.current_tokenizer = self.gene...

[View in documentation](tokenization_rag.py_docs.md)

### `add_special_tokens`

Occurrences: 2

Context: ...inputs = self(             src_texts,             add_special_tokens=True,             return_tensors=return_tensors, ...

[View in documentation](tokenization_rag.py_docs.md)

### `batch_decode`

Occurrences: 2

Context: ... self.current_tokenizer(*args, **kwargs)      def batch_decode(self, *args, **kwargs):         return self.gener...

[View in documentation](tokenization_rag.py_docs.md)

### `configuration_rag`

Occurrences: 1

Context: ... BatchEncoding from ...utils import logging from .configuration_rag import RagConfig   logger = logging.get_logger(__...

[View in documentation](tokenization_rag.py_docs.md)

### `current_tokenizer`

Occurrences: 6

Context: ...r         self.generator = generator         self.current_tokenizer = self.question_encoder      def save_pretrained(...

[View in documentation](tokenization_rag.py_docs.md)

### `decode`

Occurrences: 2

Context: ....generator.batch_decode(*args, **kwargs)      def decode(self, *args, **kwargs):         return self.gener...

[View in documentation](tokenization_rag.py_docs.md)

### `exist_ok`

Occurrences: 1

Context: ... not a file")         os.makedirs(save_directory, exist_ok=True)         question_encoder_path = os.path.joi...

[View in documentation](tokenization_rag.py_docs.md)

### `from_pretrained`

Occurrences: 4

Context: ...trained(generator_path)      @classmethod     def from_pretrained(cls, pretrained_model_name_or_path, **kwargs):   ...

[View in documentation](tokenization_rag.py_docs.md)

### `generator_path`

Occurrences: 2

Context: ..._directory, "question_encoder_tokenizer")         generator_path = os.path.join(save_directory, "generator_tokeniz...

[View in documentation](tokenization_rag.py_docs.md)

### `generator_tokenizer`

Occurrences: 2

Context: ...   generator_path = os.path.join(save_directory, "generator_tokenizer")         self.question_encoder.save_pretrained(q...

[View in documentation](tokenization_rag.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...iguration_rag import RagConfig   logger = logging.get_logger(__name__)   class RagTokenizer:     def __init__(...

[View in documentation](tokenization_rag.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ...       )         model_inputs["labels"] = labels["input_ids"]         return model_inputs   __all__ = ["RagTo...

[View in documentation](tokenization_rag.py_docs.md)

### `logging`

Occurrences: 2

Context: ...ls_base import BatchEncoding from ...utils import logging from .configuration_rag import RagConfig   logger...

[View in documentation](tokenization_rag.py_docs.md)

### `max_length`

Occurrences: 6

Context: ...   tgt_texts: Optional[list[str]] = None,         max_length: Optional[int] = None,         max_target_length:...

[View in documentation](tokenization_rag.py_docs.md)

### `max_target_length`

Occurrences: 4

Context: ...        max_length: Optional[int] = None,         max_target_length: Optional[int] = None,         padding: str = "lo...

[View in documentation](tokenization_rag.py_docs.md)

### `model_inputs`

Occurrences: 4

Context: ...= self.current_tokenizer.model_max_length         model_inputs = self(             src_texts,             add_sp...

[View in documentation](tokenization_rag.py_docs.md)

### `model_max_length`

Occurrences: 2

Context: ...:             max_length = self.current_tokenizer.model_max_length         model_inputs = self(             src_text...

[View in documentation](tokenization_rag.py_docs.md)

### `prepare_seq2seq_batch`

Occurrences: 2

Context: ... self.current_tokenizer = self.generator      def prepare_seq2seq_batch(         self,         src_texts: list[str],     ...

[View in documentation](tokenization_rag.py_docs.md)

### `pretrained_model_name_or_path`

Occurrences: 4

Context: ...h)      @classmethod     def from_pretrained(cls, pretrained_model_name_or_path, **kwargs):         # dynamically import AutoToke...

[View in documentation](tokenization_rag.py_docs.md)

### `question_encoder`

Occurrences: 10

Context: ...e__)   class RagTokenizer:     def __init__(self, question_encoder, generator):         self.question_encoder = ques...

[View in documentation](tokenization_rag.py_docs.md)

### `question_encoder_path`

Occurrences: 2

Context: ...s.makedirs(save_directory, exist_ok=True)         question_encoder_path = os.path.join(save_directory, "question_encoder_...

[View in documentation](tokenization_rag.py_docs.md)

### `question_encoder_tokenizer`

Occurrences: 2

Context: ...tion_encoder_path = os.path.join(save_directory, "question_encoder_tokenizer")         generator_path = os.path.join(save_dire...

[View in documentation](tokenization_rag.py_docs.md)

### `return_tensors`

Occurrences: 5

Context: ...= None,         padding: str = "longest",         return_tensors: Optional[str] = None,         truncation: bool =...

[View in documentation](tokenization_rag.py_docs.md)

### `save_directory`

Occurrences: 6

Context: ...f.question_encoder      def save_pretrained(self, save_directory):         if os.path.isfile(save_directory):     ...

[View in documentation](tokenization_rag.py_docs.md)

### `save_pretrained`

Occurrences: 3

Context: ...urrent_tokenizer = self.question_encoder      def save_pretrained(self, save_directory):         if os.path.isfile(...

[View in documentation](tokenization_rag.py_docs.md)

### `src_texts`

Occurrences: 2

Context: ... def prepare_seq2seq_batch(         self,         src_texts: list[str],         tgt_texts: Optional[list[str]...

[View in documentation](tokenization_rag.py_docs.md)

### `text_target`

Occurrences: 1

Context: ...del_max_length         labels = self(             text_target=tgt_texts,             add_special_tokens=True,  ...

[View in documentation](tokenization_rag.py_docs.md)

### `tgt_texts`

Occurrences: 4

Context: ...      self,         src_texts: list[str],         tgt_texts: Optional[list[str]] = None,         max_length: ...

[View in documentation](tokenization_rag.py_docs.md)

### `tokenization_auto`

Occurrences: 1

Context: ...amically import AutoTokenizer         from ..auto.tokenization_auto import AutoTokenizer          config = kwargs.pop...

[View in documentation](tokenization_rag.py_docs.md)

### `tokenization_utils_base`

Occurrences: 1

Context: ...ort warnings from typing import Optional  from ...tokenization_utils_base import BatchEncoding from ...utils import logging...

[View in documentation](tokenization_rag.py_docs.md)

### `typing`

Occurrences: 1

Context: ...asses for RAG."""  import os import warnings from typing import Optional  from ...tokenization_utils_base ...

[View in documentation](tokenization_rag.py_docs.md)

### `warnings`

Occurrences: 2

Context: ...okenization classes for RAG."""  import os import warnings from typing import Optional  from ...tokenization...

[View in documentation](tokenization_rag.py_docs.md)

### `with_target_tokenizer`

Occurrences: 1

Context: ... prepare your inputs and the tokenizer under the `with_target_tokenizer` "             "context manager to prepare your t...

[View in documentation](tokenization_rag.py_docs.md)

