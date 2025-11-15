# Keywords: utils.py

**File**: `src/transformers/data/processors/utils.py`
**Keywords extracted**: 73

---

## Keyword Index

### `DataProcessor`

Occurrences: 2

Context: ...on.dumps(dataclasses.asdict(self)) + "\n"   class DataProcessor:     """Base class for data converters for sequen...

[View in documentation](utils.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ... 2018 The Google AI Language Team Authors and The HuggingFace Inc. team. # Copyright (c) 2018, NVIDIA CORPORATI...

[View in documentation](utils.py_docs.md)

### `InputExample`

Occurrences: 5

Context: ...= logging.get_logger(__name__)   @dataclass class InputExample:     """     A single training/test example for s...

[View in documentation](utils.py_docs.md)

### `InputFeatures`

Occurrences: 4

Context: ... indent=2) + "\n"   @dataclass(frozen=True) class InputFeatures:     """     A single set of features of data. Pr...

[View in documentation](utils.py_docs.md)

### `NotImplementedError`

Occurrences: 5

Context: ...rflow_dataset examples.         """         raise NotImplementedError()      def get_train_examples(self, data_dir):   ...

[View in documentation](utils.py_docs.md)

### `Optional`

Occurrences: 10

Context: ...m dataclasses import dataclass from typing import Optional, Union  from ...utils import is_torch_available, ...

[View in documentation](utils.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...aise RuntimeError("return_tensors set to 'pt' but PyTorch can't be imported")             import torch     ...

[View in documentation](utils.py_docs.md)

### `RuntimeError`

Occurrences: 1

Context: ...f not is_torch_available():                 raise RuntimeError("return_tensors set to 'pt' but PyTorch can't be ...

[View in documentation](utils.py_docs.md)

### `SingleSentenceClassificationProcessor`

Occurrences: 2

Context: ...(f, delimiter="\t", quotechar=quotechar))   class SingleSentenceClassificationProcessor(DataProcessor):     """Generic processor for a si...

[View in documentation](utils.py_docs.md)

### `TensorDataset`

Occurrences: 2

Context: ...rt torch             from torch.utils.data import TensorDataset              all_input_ids = torch.tensor([f.inpu...

[View in documentation](utils.py_docs.md)

### `ValueError`

Occurrences: 6

Context: ...ext_and_labels) != len(labels):             raise ValueError(                 f"Text and labels have mismatche...

[View in documentation](utils.py_docs.md)

### `__getitem__`

Occurrences: 1

Context: ...self):         return len(self.examples)      def __getitem__(self, idx):         if isinstance(idx, slice):   ...

[View in documentation](utils.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...gle sentence classification data set."""      def __init__(self, labels=None, examples=None, mode="classific...

[View in documentation](utils.py_docs.md)

### `__len__`

Occurrences: 1

Context: ...de = mode         self.verbose = verbose      def __len__(self):         return len(self.examples)      def...

[View in documentation](utils.py_docs.md)

### `_read_tsv`

Occurrences: 2

Context: ...         return example      @classmethod     def _read_tsv(cls, input_file, quotechar=None):         """Read...

[View in documentation](utils.py_docs.md)

### `add_examples`

Occurrences: 3

Context: ...      processor = cls(**kwargs)         processor.add_examples(texts_or_text_and_labels, labels=labels)         ...

[View in documentation](utils.py_docs.md)

### `add_examples_from_csv`

Occurrences: 2

Context: ...      processor = cls(**kwargs)         processor.add_examples_from_csv(             file_name,             split_name=sp...

[View in documentation](utils.py_docs.md)

### `add_special_tokens`

Occurrences: 1

Context: ...(                 example.text_a,                 add_special_tokens=True,                 max_length=min(max_length, ...

[View in documentation](utils.py_docs.md)

### `added_labels`

Occurrences: 4

Context: ...or_text_and_labels)         examples = []         added_labels = set()         for text_or_text_and_label, label...

[View in documentation](utils.py_docs.md)

### `all_attention_mask`

Occurrences: 2

Context: ...for f in features], dtype=torch.long)             all_attention_mask = torch.tensor([f.attention_mask for f in feature...

[View in documentation](utils.py_docs.md)

### `all_input_ids`

Occurrences: 6

Context: ... for i, label in enumerate(self.labels)}          all_input_ids = []         for ex_index, example in enumerate(s...

[View in documentation](utils.py_docs.md)

### `all_labels`

Occurrences: 3

Context: ...if self.mode == "classification":                 all_labels = torch.tensor([f.label for f in features], dtype...

[View in documentation](utils.py_docs.md)

### `attention_mask`

Occurrences: 14

Context: ... input sequence tokens in the vocabulary.         attention_mask: Mask to avoid performing attention on padding to...

[View in documentation](utils.py_docs.md)

### `batch_length`

Occurrences: 6

Context: ...         all_input_ids.append(input_ids)          batch_length = max(len(input_ids) for input_ids in all_input_i...

[View in documentation](utils.py_docs.md)

### `class`

Occurrences: 5

Context: ...ogger = logging.get_logger(__name__)   @dataclass class InputExample:     """     A single training/test ...

[View in documentation](utils.py_docs.md)

### `column_id`

Occurrences: 6

Context: ...me, split_name="", column_label=0, column_text=1, column_id=None, skip_first_row=False, **kwargs     ):      ...

[View in documentation](utils.py_docs.md)

### `column_label`

Occurrences: 5

Context: ..._from_csv(         cls, file_name, split_name="", column_label=0, column_text=1, column_id=None, skip_first_row=...

[View in documentation](utils.py_docs.md)

### `column_text`

Occurrences: 5

Context: ...   cls, file_name, split_name="", column_label=0, column_text=1, column_id=None, skip_first_row=False, **kwargs...

[View in documentation](utils.py_docs.md)

### `create_from_csv`

Occurrences: 1

Context: ...turn self.examples[idx]      @classmethod     def create_from_csv(         cls, file_name, split_name="", column_la...

[View in documentation](utils.py_docs.md)

### `create_from_examples`

Occurrences: 1

Context: ...       return processor      @classmethod     def create_from_examples(cls, texts_or_text_and_labels, labels=None, **kwa...

[View in documentation](utils.py_docs.md)

### `data_dir`

Occurrences: 3

Context: ...lementedError()      def get_train_examples(self, data_dir):         """Gets a collection of [`InputExample`...

[View in documentation](utils.py_docs.md)

### `dataclass`

Occurrences: 3

Context: ...t dataclasses import json from dataclasses import dataclass from typing import Optional, Union  from ...utils...

[View in documentation](utils.py_docs.md)

### `dataclasses`

Occurrences: 4

Context: ...limitations under the License.  import csv import dataclasses import json from dataclasses import dataclass fro...

[View in documentation](utils.py_docs.md)

### `ex_index`

Occurrences: 7

Context: ....labels)}          all_input_ids = []         for ex_index, example in enumerate(self.examples):            ...

[View in documentation](utils.py_docs.md)

### `file_name`

Occurrences: 4

Context: ...classmethod     def create_from_csv(         cls, file_name, split_name="", column_label=0, column_text=1, co...

[View in documentation](utils.py_docs.md)

### `from`

Occurrences: 5

Context: ...cense.  import csv import dataclasses import json from dataclasses import dataclass from typing import O...

[View in documentation](utils.py_docs.md)

### `get_dev_examples`

Occurrences: 1

Context: ...."""         raise NotImplementedError()      def get_dev_examples(self, data_dir):         """Gets a collection of ...

[View in documentation](utils.py_docs.md)

### `get_example_from_tensor_dict`

Occurrences: 1

Context: ...or sequence classification data sets."""      def get_example_from_tensor_dict(self, tensor_dict):         """         Gets an e...

[View in documentation](utils.py_docs.md)

### `get_features`

Occurrences: 1

Context: ...d_labels))          return self.examples      def get_features(         self,         tokenizer,         max_len...

[View in documentation](utils.py_docs.md)

### `get_labels`

Occurrences: 3

Context: ...."""         raise NotImplementedError()      def get_labels(self):         """Gets the list of labels for thi...

[View in documentation](utils.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...rt is_torch_available, logging   logger = logging.get_logger(__name__)   @dataclass class InputExample:     ""...

[View in documentation](utils.py_docs.md)

### `get_test_examples`

Occurrences: 1

Context: ...."""         raise NotImplementedError()      def get_test_examples(self, data_dir):         """Gets a collection of ...

[View in documentation](utils.py_docs.md)

### `get_train_examples`

Occurrences: 1

Context: ... """         raise NotImplementedError()      def get_train_examples(self, data_dir):         """Gets a collection of ...

[View in documentation](utils.py_docs.md)

### `input_file`

Occurrences: 2

Context: ... example      @classmethod     def _read_tsv(cls, input_file, quotechar=None):         """Reads a tab separate...

[View in documentation](utils.py_docs.md)

### `input_ids`

Occurrences: 20

Context: ...rresponding inputs to a model.      Args:         input_ids: Indices of input sequence tokens in the vocabula...

[View in documentation](utils.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...ping import Optional, Union  from ...utils import is_torch_available, logging   logger = logging.get_logger(__name__) ...

[View in documentation](utils.py_docs.md)

### `json`

Occurrences: 3

Context: ...he License.  import csv import dataclasses import json from dataclasses import dataclass from typing imp...

[View in documentation](utils.py_docs.md)

### `label_map`

Occurrences: 2

Context: ...          max_length = tokenizer.max_len          label_map = {label: i for i, label in enumerate(self.labels...

[View in documentation](utils.py_docs.md)

### `mask_padding_with_zero`

Occurrences: 5

Context: ...  pad_on_left=False,         pad_token=0,         mask_padding_with_zero=True,         return_tensors=None,     ):        ...

[View in documentation](utils.py_docs.md)

### `max_len`

Occurrences: 2

Context: ...ength is None:             max_length = tokenizer.max_len          label_map = {label: i for i, label in en...

[View in documentation](utils.py_docs.md)

### `max_length`

Occurrences: 6

Context: ...eatures(         self,         tokenizer,         max_length=None,         pad_on_left=False,         pad_toke...

[View in documentation](utils.py_docs.md)

### `overwrite_examples`

Occurrences: 6

Context: ...w,             overwrite_labels=True,             overwrite_examples=True,         )         return processor      @cl...

[View in documentation](utils.py_docs.md)

### `overwrite_labels`

Occurrences: 6

Context: ...       skip_first_row=skip_first_row,             overwrite_labels=True,             overwrite_examples=True,       ...

[View in documentation](utils.py_docs.md)

### `pad_on_left`

Occurrences: 3

Context: ...      tokenizer,         max_length=None,         pad_on_left=False,         pad_token=0,         mask_padding_...

[View in documentation](utils.py_docs.md)

### `pad_token`

Occurrences: 4

Context: ...x_length=None,         pad_on_left=False,         pad_token=0,         mask_padding_with_zero=True,         r...

[View in documentation](utils.py_docs.md)

### `padding_length`

Occurrences: 5

Context: ...# Zero-pad up to the sequence length.             padding_length = batch_length - len(input_ids)             if pa...

[View in documentation](utils.py_docs.md)

### `return_tensors`

Occurrences: 5

Context: ...n=0,         mask_padding_with_zero=True,         return_tensors=None,     ):         """         Convert examples...

[View in documentation](utils.py_docs.md)

### `skip_first_row`

Occurrences: 5

Context: ...", column_label=0, column_text=1, column_id=None, skip_first_row=False, **kwargs     ):         processor = cls(**...

[View in documentation](utils.py_docs.md)

### `split_name`

Occurrences: 6

Context: ...     def create_from_csv(         cls, file_name, split_name="", column_label=0, column_text=1, column_id=None...

[View in documentation](utils.py_docs.md)

### `tensor_dict`

Occurrences: 2

Context: ...s."""      def get_example_from_tensor_dict(self, tensor_dict):         """         Gets an example from a dict...

[View in documentation](utils.py_docs.md)

### `tensorflow_dataset`

Occurrences: 1

Context: ...ould match the corresponding Glue                 tensorflow_dataset examples.         """         raise NotImplemente...

[View in documentation](utils.py_docs.md)

### `tensorflow_datasets`

Occurrences: 1

Context: ...tfds_map(self, example):         """         Some tensorflow_datasets datasets are not formatted the same way the GLUE ...

[View in documentation](utils.py_docs.md)

### `text_a`

Occurrences: 4

Context: ...         guid: Unique id for the example.         text_a: string. The untokenized text of the first sequen...

[View in documentation](utils.py_docs.md)

### `text_b`

Occurrences: 3

Context: ...ks, only this sequence must be specified.         text_b: (Optional) string. The untokenized text of the s...

[View in documentation](utils.py_docs.md)

### `text_or_text_and_label`

Occurrences: 4

Context: ...les = []         added_labels = set()         for text_or_text_and_label, label, guid in zip(texts_or_text_and_labels, lab...

[View in documentation](utils.py_docs.md)

### `texts_or_text_and_labels`

Occurrences: 10

Context: ...   @classmethod     def create_from_examples(cls, texts_or_text_and_labels, labels=None, **kwargs):         processor = cls(...

[View in documentation](utils.py_docs.md)

### `tfds_map`

Occurrences: 1

Context: ...."""         raise NotImplementedError()      def tfds_map(self, example):         """         Some tensorfl...

[View in documentation](utils.py_docs.md)

### `to_json_string`

Occurrences: 2

Context: ...] = None     label: Optional[str] = None      def to_json_string(self):         """Serializes this instance to a J...

[View in documentation](utils.py_docs.md)

### `token_type_ids`

Occurrences: 2

Context: ...` for MASKED (padded)             tokens.         token_type_ids: (Optional) Segment token indices to indicate fir...

[View in documentation](utils.py_docs.md)

### `torch`

Occurrences: 10

Context: ...ut PyTorch can't be imported")             import torch             from torch.utils.data import TensorDa...

[View in documentation](utils.py_docs.md)

### `torch.utils.data`

Occurrences: 1

Context: ...orted")             import torch             from torch.utils.data import TensorDataset              all_input_ids =...

[View in documentation](utils.py_docs.md)

### `typing`

Occurrences: 1

Context: ...mport json from dataclasses import dataclass from typing import Optional, Union  from ...utils import is_t...

[View in documentation](utils.py_docs.md)

