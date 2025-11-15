# Keywords: glue.py

**File**: `src/transformers/data/processors/glue.py`
**Keywords extracted**: 64

---

## Keyword Index

### `ColaProcessor`

Occurrences: 2

Context: ...est_mismatched.tsv")), "test_mismatched")   class ColaProcessor(DataProcessor):     """Processor for the CoLA dat...

[View in documentation](glue.py_docs.md)

### `DataProcessor`

Occurrences: 10

Context: ...r from ...utils import logging from .utils import DataProcessor, InputExample, InputFeatures   logger = logging.g...

[View in documentation](glue.py_docs.md)

### `Enum`

Occurrences: 2

Context: ...rs"""  import os import warnings from enum import Enum from typing import Optional, Union  from ...token...

[View in documentation](glue.py_docs.md)

### `FutureWarning`

Occurrences: 11

Context: ...ings.warn(DEPRECATION_WARNING.format("function"), FutureWarning)     return _glue_convert_examples_to_features(  ...

[View in documentation](glue.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ... 2018 The Google AI Language Team Authors and The HuggingFace Inc. team. # Copyright (c) 2018, NVIDIA CORPORATI...

[View in documentation](glue.py_docs.md)

### `IndexError`

Occurrences: 1

Context: ...None if test_mode else line[5]             except IndexError:                 continue             examples.ap...

[View in documentation](glue.py_docs.md)

### `InputExample`

Occurrences: 22

Context: ... import logging from .utils import DataProcessor, InputExample, InputFeatures   logger = logging.get_logger(__na...

[View in documentation](glue.py_docs.md)

### `InputExamples`

Occurrences: 1

Context: ...utFeatures`      Args:         examples: List of `InputExamples` containing the examples.         tokenizer: Inst...

[View in documentation](glue.py_docs.md)

### `InputFeatures`

Occurrences: 4

Context: ...g from .utils import DataProcessor, InputExample, InputFeatures   logger = logging.get_logger(__name__)  DEPRECAT...

[View in documentation](glue.py_docs.md)

### `KeyError`

Occurrences: 1

Context: ...        return float(example.label)         raise KeyError(output_mode)      labels = [label_from_example(ex...

[View in documentation](glue.py_docs.md)

### `MnliMismatchedProcessor`

Occurrences: 2

Context: ..._b, label=label))         return examples   class MnliMismatchedProcessor(MnliProcessor):     """Processor for the MultiNLI...

[View in documentation](glue.py_docs.md)

### `MnliProcessor`

Occurrences: 3

Context: ..._b, label=label))         return examples   class MnliProcessor(DataProcessor):     """Processor for the MultiNLI...

[View in documentation](glue.py_docs.md)

### `MrpcProcessor`

Occurrences: 2

Context: ...sification"     regression = "regression"   class MrpcProcessor(DataProcessor):     """Processor for the MRPC dat...

[View in documentation](glue.py_docs.md)

### `Optional`

Occurrences: 3

Context: ...warnings from enum import Enum from typing import Optional, Union  from ...tokenization_utils import PreTrai...

[View in documentation](glue.py_docs.md)

### `OutputMode`

Occurrences: 1

Context: ...res: {features[i]}")      return features   class OutputMode(Enum):     classification = "classification"     ...

[View in documentation](glue.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 3

Context: ...ptional, Union  from ...tokenization_utils import PreTrainedTokenizer from ...utils import logging from .utils import D...

[View in documentation](glue.py_docs.md)

### `QnliProcessor`

Occurrences: 2

Context: ..._b, label=label))         return examples   class QnliProcessor(DataProcessor):     """Processor for the QNLI dat...

[View in documentation](glue.py_docs.md)

### `QqpProcessor`

Occurrences: 2

Context: ..._b, label=label))         return examples   class QqpProcessor(DataProcessor):     """Processor for the QQP data...

[View in documentation](glue.py_docs.md)

### `RteProcessor`

Occurrences: 2

Context: ..._b, label=label))         return examples   class RteProcessor(DataProcessor):     """Processor for the RTE data...

[View in documentation](glue.py_docs.md)

### `Sst2Processor`

Occurrences: 2

Context: ...ne, label=label))         return examples   class Sst2Processor(DataProcessor):     """Processor for the SST-2 da...

[View in documentation](glue.py_docs.md)

### `StsbProcessor`

Occurrences: 2

Context: ...ne, label=label))         return examples   class StsbProcessor(DataProcessor):     """Processor for the STS-B da...

[View in documentation](glue.py_docs.md)

### `WnliProcessor`

Occurrences: 2

Context: ..._b, label=label))         return examples   class WnliProcessor(DataProcessor):     """Processor for the WNLI dat...

[View in documentation](glue.py_docs.md)

### `__init__`

Occurrences: 20

Context: ...for the MRPC data set (GLUE version)."""      def __init__(self, *args, **kwargs):         super().__init__(...

[View in documentation](glue.py_docs.md)

### `_create_examples`

Occurrences: 38

Context: ...oin(data_dir, 'train.tsv')}")         return self._create_examples(self._read_tsv(os.path.join(data_dir, "train.tsv"...

[View in documentation](glue.py_docs.md)

### `_glue_convert_examples_to_features`

Occurrences: 2

Context: ...ING.format("function"), FutureWarning)     return _glue_convert_examples_to_features(         examples, tokenizer, max_length=max_leng...

[View in documentation](glue.py_docs.md)

### `batch_encoding`

Occurrences: 3

Context: ...om_example(example) for example in examples]      batch_encoding = tokenizer(         [(example.text_a, example.te...

[View in documentation](glue.py_docs.md)

### `data_dir`

Occurrences: 59

Context: ...y()),         )      def get_train_examples(self, data_dir):         """See base class."""         logger.in...

[View in documentation](glue.py_docs.md)

### `dev_matched`

Occurrences: 2

Context: ...e_examples(self._read_tsv(os.path.join(data_dir, "dev_matched.tsv")), "dev_matched")      def get_test_examples...

[View in documentation](glue.py_docs.md)

### `dev_mismatched`

Occurrences: 2

Context: ...e_examples(self._read_tsv(os.path.join(data_dir, "dev_mismatched.tsv")), "dev_mismatched")      def get_test_examp...

[View in documentation](glue.py_docs.md)

### `enum`

Occurrences: 1

Context: ...rs and helpers"""  import os import warnings from enum import Enum from typing import Optional, Union  f...

[View in documentation](glue.py_docs.md)

### `get_dev_examples`

Occurrences: 10

Context: ...h.join(data_dir, "train.tsv")), "train")      def get_dev_examples(self, data_dir):         """See base class."""   ...

[View in documentation](glue.py_docs.md)

### `get_example_from_tensor_dict`

Occurrences: 9

Context: ...NING.format("processor"), FutureWarning)      def get_example_from_tensor_dict(self, tensor_dict):         """See base class."""...

[View in documentation](glue.py_docs.md)

### `get_labels`

Occurrences: 11

Context: ... obtained from the processor using the `processor.get_labels()` method         output_mode: String indicating ...

[View in documentation](glue.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...r, InputExample, InputFeatures   logger = logging.get_logger(__name__)  DEPRECATION_WARNING = (     "This {0} ...

[View in documentation](glue.py_docs.md)

### `get_test_examples`

Occurrences: 10

Context: ....path.join(data_dir, "dev.tsv")), "dev")      def get_test_examples(self, data_dir):         """See base class."""   ...

[View in documentation](glue.py_docs.md)

### `get_train_examples`

Occurrences: 9

Context: ...tensor_dict["label"].numpy()),         )      def get_train_examples(self, data_dir):         """See base class."""   ...

[View in documentation](glue.py_docs.md)

### `glue_convert_examples_to_features`

Occurrences: 1

Context: .../pytorch/text-classification/run_glue.py" )   def glue_convert_examples_to_features(     examples: list[InputExample],     tokenizer:...

[View in documentation](glue.py_docs.md)

### `glue_output_modes`

Occurrences: 2

Context: ...if output_mode is None:             output_mode = glue_output_modes[task]             logger.info(f"Using output mode...

[View in documentation](glue.py_docs.md)

### `glue_processors`

Occurrences: 2

Context: ...gth      if task is not None:         processor = glue_processors[task]()         if label_list is None:           ...

[View in documentation](glue.py_docs.md)

### `glue_tasks_num_labels`

Occurrences: 1

Context: ...b=text_b, label=label))         return examples   glue_tasks_num_labels = {     "cola": 2,     "mnli": 3,     "mrpc": 2, ...

[View in documentation](glue.py_docs.md)

### `label_from_example`

Occurrences: 2

Context: ...i for i, label in enumerate(label_list)}      def label_from_example(example: InputExample) -> Union[int, float, None]...

[View in documentation](glue.py_docs.md)

### `label_list`

Occurrences: 9

Context: ..._length: Optional[int] = None,     task=None,     label_list=None,     output_mode=None, ):     """     Loads ...

[View in documentation](glue.py_docs.md)

### `label_map`

Occurrences: 2

Context: ... output mode {output_mode} for task {task}")      label_map = {label: i for i, label in enumerate(label_list)...

[View in documentation](glue.py_docs.md)

### `logging`

Occurrences: 2

Context: ...s import PreTrainedTokenizer from ...utils import logging from .utils import DataProcessor, InputExample, I...

[View in documentation](glue.py_docs.md)

### `max_len`

Occurrences: 1

Context: ...ximum example length. Defaults to the tokenizer's max_len         task: GLUE task         label_list: List ...

[View in documentation](glue.py_docs.md)

### `max_length`

Occurrences: 10

Context: ...Example],     tokenizer: PreTrainedTokenizer,     max_length: Optional[int] = None,     task=None,     label_l...

[View in documentation](glue.py_docs.md)

### `model_max_length`

Occurrences: 1

Context: ...ax_length is None:         max_length = tokenizer.model_max_length      if task is not None:         processor = glu...

[View in documentation](glue.py_docs.md)

### `not_entailment`

Occurrences: 2

Context: ...See base class."""         return ["entailment", "not_entailment"]      def _create_examples(self, lines, set_type...

[View in documentation](glue.py_docs.md)

### `output_mode`

Occurrences: 11

Context: ...] = None,     task=None,     label_list=None,     output_mode=None, ):     """     Loads a data file into a lis...

[View in documentation](glue.py_docs.md)

### `run_glue`

Occurrences: 1

Context: ...rs/blob/main/examples/pytorch/text-classification/run_glue.py" )   def glue_convert_examples_to_features(   ...

[View in documentation](glue.py_docs.md)

### `set_type`

Occurrences: 28

Context: ...["0", "1"]      def _create_examples(self, lines, set_type):         """Creates examples for the training, d...

[View in documentation](glue.py_docs.md)

### `tensor_dict`

Occurrences: 43

Context: ...ning)      def get_example_from_tensor_dict(self, tensor_dict):         """See base class."""         return In...

[View in documentation](glue.py_docs.md)

### `test_matched`

Occurrences: 2

Context: ...e_examples(self._read_tsv(os.path.join(data_dir, "test_matched.tsv")), "test_matched")      def get_labels(self)...

[View in documentation](glue.py_docs.md)

### `test_mismatched`

Occurrences: 2

Context: ...e_examples(self._read_tsv(os.path.join(data_dir, "test_mismatched.tsv")), "test_mismatched")   class ColaProcessor(...

[View in documentation](glue.py_docs.md)

### `test_mode`

Occurrences: 8

Context: ...s for the training, dev and test sets."""         test_mode = set_type == "test"         if test_mode:       ...

[View in documentation](glue.py_docs.md)

### `text_a`

Occurrences: 28

Context: ...    batch_encoding = tokenizer(         [(example.text_a, example.text_b) for example in examples],       ...

[View in documentation](glue.py_docs.md)

### `text_b`

Occurrences: 24

Context: ...ng = tokenizer(         [(example.text_a, example.text_b) for example in examples],         max_length=max...

[View in documentation](glue.py_docs.md)

### `text_index`

Occurrences: 4

Context: ... test_mode:             lines = lines[1:]         text_index = 1 if test_mode else 3         examples = []    ...

[View in documentation](glue.py_docs.md)

### `tokenization_utils`

Occurrences: 1

Context: ... Enum from typing import Optional, Union  from ...tokenization_utils import PreTrainedTokenizer from ...utils import l...

[View in documentation](glue.py_docs.md)

### `typing`

Occurrences: 1

Context: ...ort os import warnings from enum import Enum from typing import Optional, Union  from ...tokenization_util...

[View in documentation](glue.py_docs.md)

### `warnings`

Occurrences: 12

Context: ..."GLUE processors and helpers"""  import os import warnings from enum import Enum from typing import Optional...

[View in documentation](glue.py_docs.md)

