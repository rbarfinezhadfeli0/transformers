# Keywords: glue.py

**File**: `src/transformers/data/datasets/glue.py`
**Keywords extracted**: 62

---

## Keyword Index

### `BartTokenizer`

Occurrences: 1

Context: ...,             "XLMRobertaTokenizer",             "BartTokenizer",             "BartTokenizerFast",         ):    ...

[View in documentation](glue.py_docs.md)

### `BartTokenizerFast`

Occurrences: 1

Context: ...nizer",             "BartTokenizer",             "BartTokenizerFast",         ):             # HACK(label indices are...

[View in documentation](glue.py_docs.md)

### `Dataset`

Occurrences: 2

Context: ...lock import FileLock from torch.utils.data import Dataset  from ...tokenization_utils_base import PreTraine...

[View in documentation](glue.py_docs.md)

### `Enum`

Occurrences: 2

Context: ...aclasses import dataclass, field from enum import Enum from typing import Optional, Union  import torch ...

[View in documentation](glue.py_docs.md)

### `FileLock`

Occurrences: 2

Context: ...ptional, Union  import torch from filelock import FileLock from torch.utils.data import Dataset  from ...tok...

[View in documentation](glue.py_docs.md)

### `FutureWarning`

Occurrences: 1

Context: ...rch/text-classification/run_glue.py",             FutureWarning,         )         self.args = args         self....

[View in documentation](glue.py_docs.md)

### `GlueDataTrainingArguments`

Occurrences: 3

Context: ...= logging.get_logger(__name__)   @dataclass class GlueDataTrainingArguments:     """     Arguments pertaining to what data we...

[View in documentation](glue.py_docs.md)

### `GlueDataset`

Occurrences: 1

Context: ..."train"     dev = "dev"     test = "test"   class GlueDataset(Dataset):     args: GlueDataTrainingArguments    ...

[View in documentation](glue.py_docs.md)

### `HfArgumentParser`

Occurrences: 1

Context: ...nput our model for training and eval.      Using `HfArgumentParser` we can turn this class into argparse arguments t...

[View in documentation](glue.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2020 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](glue.py_docs.md)

### `InputFeatures`

Occurrences: 3

Context: ...s, glue_processors from ..processors.utils import InputFeatures   logger = logging.get_logger(__name__)   @datacl...

[View in documentation](glue.py_docs.md)

### `KeyError`

Occurrences: 2

Context: ...            mode = Split[mode]             except KeyError:                 raise KeyError("mode is not a va...

[View in documentation](glue.py_docs.md)

### `Optional`

Occurrences: 3

Context: ...s, field from enum import Enum from typing import Optional, Union  import torch from filelock import FileLoc...

[View in documentation](glue.py_docs.md)

### `PreTrainedTokenizerBase`

Occurrences: 2

Context: ...t Dataset  from ...tokenization_utils_base import PreTrainedTokenizerBase from ...utils import check_torch_load_is_safe, lo...

[View in documentation](glue.py_docs.md)

### `RobertaTokenizer`

Occurrences: 1

Context: ...nd tokenizer.__class__.__name__ in (             "RobertaTokenizer",             "RobertaTokenizerFast",            ...

[View in documentation](glue.py_docs.md)

### `RobertaTokenizerFast`

Occurrences: 1

Context: ...in (             "RobertaTokenizer",             "RobertaTokenizerFast",             "XLMRobertaTokenizer",             ...

[View in documentation](glue.py_docs.md)

### `Split`

Occurrences: 6

Context: ...  self.task_name = self.task_name.lower()   class Split(Enum):     train = "train"     dev = "dev"     te...

[View in documentation](glue.py_docs.md)

### `__getitem__`

Occurrences: 1

Context: ...self):         return len(self.features)      def __getitem__(self, i) -> InputFeatures:         return self.fe...

[View in documentation](glue.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...e: str     features: list[InputFeatures]      def __init__(         self,         args: GlueDataTrainingArgu...

[View in documentation](glue.py_docs.md)

### `__len__`

Occurrences: 1

Context: ...ime() - start:.3f} s]"                 )      def __len__(self):         return len(self.features)      def...

[View in documentation](glue.py_docs.md)

### `__post_init__`

Occurrences: 1

Context: ...hed training and evaluation sets"}     )      def __post_init__(self):         self.task_name = self.task_name.lo...

[View in documentation](glue.py_docs.md)

### `cache`

Occurrences: 2

Context: ...id split name")         # Load data features from cache or dataset file         cached_features_file = os...

[View in documentation](glue.py_docs.md)

### `cache_dir`

Occurrences: 3

Context: ...   mode: Union[str, Split] = Split.train,         cache_dir: Optional[str] = None,     ):         warnings.wa...

[View in documentation](glue.py_docs.md)

### `cached`

Occurrences: 3

Context: ...  default=False, metadata={"help": "Overwrite the cached training and evaluation sets"}     )      def __p...

[View in documentation](glue.py_docs.md)

### `cached_features_file`

Occurrences: 7

Context: ... data features from cache or dataset file         cached_features_file = os.path.join(             cache_dir if cache_di...

[View in documentation](glue.py_docs.md)

### `check_torch_load_is_safe`

Occurrences: 2

Context: ...port PreTrainedTokenizerBase from ...utils import check_torch_load_is_safe, logging from ..processors.glue import glue_conve...

[View in documentation](glue.py_docs.md)

### `class`

Occurrences: 4

Context: ...ogger = logging.get_logger(__name__)   @dataclass class GlueDataTrainingArguments:     """     Arguments ...

[View in documentation](glue.py_docs.md)

### `data_dir`

Occurrences: 6

Context: ...n on: " + ", ".join(glue_processors.keys())})     data_dir: str = field(         metadata={"help": "The inpu...

[View in documentation](glue.py_docs.md)

### `dataclass`

Occurrences: 2

Context: ...port time import warnings from dataclasses import dataclass, field from enum import Enum from typing import O...

[View in documentation](glue.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...ense.  import os import time import warnings from dataclasses import dataclass, field from enum import Enum fro...

[View in documentation](glue.py_docs.md)

### `dataset`

Occurrences: 4

Context: ...,     ):         warnings.warn(             "This dataset will be removed from the library soon, preprocess...

[View in documentation](glue.py_docs.md)

### `enum`

Occurrences: 1

Context: ...ngs from dataclasses import dataclass, field from enum import Enum from typing import Optional, Union  i...

[View in documentation](glue.py_docs.md)

### `filelock`

Occurrences: 1

Context: ... typing import Optional, Union  import torch from filelock import FileLock from torch.utils.data import Data...

[View in documentation](glue.py_docs.md)

### `get_dev_examples`

Occurrences: 1

Context: ...ev:                     examples = self.processor.get_dev_examples(args.data_dir)                 elif mode == Split...

[View in documentation](glue.py_docs.md)

### `get_labels`

Occurrences: 2

Context: ...}",         )         label_list = self.processor.get_labels()         if args.task_name in ["mnli", "mnli-mm"...

[View in documentation](glue.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...ors.utils import InputFeatures   logger = logging.get_logger(__name__)   @dataclass class GlueDataTrainingArgu...

[View in documentation](glue.py_docs.md)

### `get_test_examples`

Occurrences: 1

Context: ...st:                     examples = self.processor.get_test_examples(args.data_dir)                 else:             ...

[View in documentation](glue.py_docs.md)

### `get_train_examples`

Occurrences: 1

Context: ...se:                     examples = self.processor.get_train_examples(args.data_dir)                 if limit_length is...

[View in documentation](glue.py_docs.md)

### `glue_convert_examples_to_features`

Occurrences: 2

Context: ...ad_is_safe, logging from ..processors.glue import glue_convert_examples_to_features, glue_output_modes, glue_processors from ..proces...

[View in documentation](glue.py_docs.md)

### `glue_output_modes`

Occurrences: 2

Context: ...rs.glue import glue_convert_examples_to_features, glue_output_modes, glue_processors from ..processors.utils import I...

[View in documentation](glue.py_docs.md)

### `glue_processors`

Occurrences: 3

Context: ..._convert_examples_to_features, glue_output_modes, glue_processors from ..processors.utils import InputFeatures   lo...

[View in documentation](glue.py_docs.md)

### `into`

Occurrences: 2

Context: ...  Using `HfArgumentParser` we can turn this class into argparse arguments to be able to specify them on ...

[View in documentation](glue.py_docs.md)

### `label_list`

Occurrences: 10

Context: ..._seq_length}_{args.task_name}",         )         label_list = self.processor.get_labels()         if args.tas...

[View in documentation](glue.py_docs.md)

### `limit_length`

Occurrences: 3

Context: ...      tokenizer: PreTrainedTokenizerBase,         limit_length: Optional[int] = None,         mode: Union[str, S...

[View in documentation](glue.py_docs.md)

### `lock_path`

Occurrences: 2

Context: ...     # and the others will use the cache.         lock_path = cached_features_file + ".lock"         with Fil...

[View in documentation](glue.py_docs.md)

### `max_length`

Occurrences: 1

Context: ...                   tokenizer,                     max_length=args.max_seq_length,                     label_li...

[View in documentation](glue.py_docs.md)

### `max_seq_length`

Occurrences: 3

Context: ...s (or other data files) for the task."}     )     max_seq_length: int = field(         default=128,         metada...

[View in documentation](glue.py_docs.md)

### `output_mode`

Occurrences: 4

Context: ...Dataset):     args: GlueDataTrainingArguments     output_mode: str     features: list[InputFeatures]      def _...

[View in documentation](glue.py_docs.md)

### `overwrite_cache`

Occurrences: 2

Context: ...ll be padded."             )         },     )     overwrite_cache: bool = field(         default=False, metadata={"...

[View in documentation](glue.py_docs.md)

### `run_glue`

Occurrences: 1

Context: ...rs/blob/main/examples/pytorch/text-classification/run_glue.py",             FutureWarning,         )        ...

[View in documentation](glue.py_docs.md)

### `task_name`

Occurrences: 7

Context: ...pecify them on the command     line.     """      task_name: str = field(metadata={"help": "The name of the t...

[View in documentation](glue.py_docs.md)

### `time`

Occurrences: 10

Context: ... limitations under the License.  import os import time import warnings from dataclasses import dataclass...

[View in documentation](glue.py_docs.md)

### `tokenization_utils_base`

Occurrences: 1

Context: ...ock from torch.utils.data import Dataset  from ...tokenization_utils_base import PreTrainedTokenizerBase from ...utils impo...

[View in documentation](glue.py_docs.md)

### `torch`

Occurrences: 4

Context: ...t Enum from typing import Optional, Union  import torch from filelock import FileLock from torch.utils.da...

[View in documentation](glue.py_docs.md)

### `torch.utils.data`

Occurrences: 1

Context: ...  import torch from filelock import FileLock from torch.utils.data import Dataset  from ...tokenization_utils_base i...

[View in documentation](glue.py_docs.md)

### `typing`

Occurrences: 1

Context: ...mport dataclass, field from enum import Enum from typing import Optional, Union  import torch from fileloc...

[View in documentation](glue.py_docs.md)

### `warnings`

Occurrences: 2

Context: ... under the License.  import os import time import warnings from dataclasses import dataclass, field from enu...

[View in documentation](glue.py_docs.md)

### `weights_only`

Occurrences: 1

Context: ... self.features = torch.load(cached_features_file, weights_only=True)                 logger.info(               ...

[View in documentation](glue.py_docs.md)

