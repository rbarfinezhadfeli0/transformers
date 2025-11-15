# Keywords: squad.py

**File**: `src/transformers/data/datasets/squad.py`
**Keywords extracted**: 71

---

## Keyword Index

### `Dataset`

Occurrences: 2

Context: ...lock import FileLock from torch.utils.data import Dataset  from ...models.auto.modeling_auto import MODEL_F...

[View in documentation](squad.py_docs.md)

### `Enum`

Occurrences: 2

Context: ...aclasses import dataclass, field from enum import Enum from typing import Optional, Union  import torch ...

[View in documentation](squad.py_docs.md)

### `FileLock`

Occurrences: 2

Context: ...ptional, Union  import torch from filelock import FileLock from torch.utils.data import Dataset  from ...mod...

[View in documentation](squad.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2020 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](squad.py_docs.md)

### `KeyError`

Occurrences: 2

Context: ...            mode = Split[mode]             except KeyError:                 raise KeyError("mode is not a va...

[View in documentation](squad.py_docs.md)

### `MODEL_FOR_QUESTION_ANSWERING_MAPPING`

Occurrences: 2

Context: ...Dataset  from ...models.auto.modeling_auto import MODEL_FOR_QUESTION_ANSWERING_MAPPING from ...tokenization_utils import PreTrainedToken...

[View in documentation](squad.py_docs.md)

### `Optional`

Occurrences: 3

Context: ...s, field from enum import Enum from typing import Optional, Union  import torch from filelock import FileLoc...

[View in documentation](squad.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 2

Context: ...SWERING_MAPPING from ...tokenization_utils import PreTrainedTokenizer from ...utils import check_torch_load_is_safe, lo...

[View in documentation](squad.py_docs.md)

### `Split`

Occurrences: 8

Context: ...ads for converting example to features"})   class Split(Enum):     train = "train"     dev = "dev"   clas...

[View in documentation](squad.py_docs.md)

### `SquadDataTrainingArguments`

Occurrences: 3

Context: ... conf in MODEL_CONFIG_CLASSES)   @dataclass class SquadDataTrainingArguments:     """     Arguments pertaining to what data we...

[View in documentation](squad.py_docs.md)

### `SquadDataset`

Occurrences: 1

Context: ...num):     train = "train"     dev = "dev"   class SquadDataset(Dataset):     args: SquadDataTrainingArguments   ...

[View in documentation](squad.py_docs.md)

### `SquadFeatures`

Occurrences: 2

Context: ...d_is_safe, logging from ..processors.squad import SquadFeatures, SquadV1Processor, SquadV2Processor, squad_conver...

[View in documentation](squad.py_docs.md)

### `__getitem__`

Occurrences: 1

Context: ...self):         return len(self.features)      def __getitem__(self, i) -> dict[str, torch.Tensor]:         # Co...

[View in documentation](squad.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...e: Split     is_language_sensitive: bool      def __init__(         self,         args: SquadDataTrainingArg...

[View in documentation](squad.py_docs.md)

### `__len__`

Occurrences: 1

Context: ...ime() - start:.3f} s]"                 )      def __len__(self):         return len(self.features)      def...

[View in documentation](squad.py_docs.md)

### `attention_mask`

Occurrences: 4

Context: ...nsor(feature.input_ids, dtype=torch.long)         attention_mask = torch.tensor(feature.attention_mask, dtype=torc...

[View in documentation](squad.py_docs.md)

### `best_non_null`

Occurrences: 2

Context: ...  default=0.0, metadata={"help": "If null_score - best_non_null is greater than the threshold predict null."}    ...

[View in documentation](squad.py_docs.md)

### `cache`

Occurrences: 4

Context: ...elf.mode = mode         # Load data features from cache or dataset file         version_tag = "v2" if arg...

[View in documentation](squad.py_docs.md)

### `cache_dir`

Occurrences: 3

Context: ...     is_language_sensitive: bool = False,         cache_dir: Optional[str] = None,         dataset_format: st...

[View in documentation](squad.py_docs.md)

### `cached`

Occurrences: 5

Context: ...  default=False, metadata={"help": "Overwrite the cached training and evaluation sets"}     )     version_...

[View in documentation](squad.py_docs.md)

### `cached_features_file`

Occurrences: 8

Context: ...if args.version_2_with_negative else "v1"         cached_features_file = os.path.join(             cache_dir if cache_di...

[View in documentation](squad.py_docs.md)

### `check_torch_load_is_safe`

Occurrences: 2

Context: ...s import PreTrainedTokenizer from ...utils import check_torch_load_is_safe, logging from ..processors.squad import SquadFeat...

[View in documentation](squad.py_docs.md)

### `class`

Occurrences: 3

Context: ...pe for conf in MODEL_CONFIG_CLASSES)   @dataclass class SquadDataTrainingArguments:     """     Arguments...

[View in documentation](squad.py_docs.md)

### `cls_index`

Occurrences: 4

Context: ...feature.token_type_ids, dtype=torch.long)         cls_index = torch.tensor(feature.cls_index, dtype=torch.lon...

[View in documentation](squad.py_docs.md)

### `data_dir`

Occurrences: 4

Context: ...n the list: " + ", ".join(MODEL_TYPES)}     )     data_dir: str = field(         default=None, metadata={"he...

[View in documentation](squad.py_docs.md)

### `dataclass`

Occurrences: 2

Context: ...e.  import os import time from dataclasses import dataclass, field from enum import Enum from typing import O...

[View in documentation](squad.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...ns under the License.  import os import time from dataclasses import dataclass, field from enum import Enum fro...

[View in documentation](squad.py_docs.md)

### `dataset_format`

Occurrences: 2

Context: ...         cache_dir: Optional[str] = None,         dataset_format: str = "pt",     ):         self.args = args     ...

[View in documentation](squad.py_docs.md)

### `doc_stride`

Occurrences: 3

Context: ...ll be padded."             )         },     )     doc_stride: int = field(         default=128,         metada...

[View in documentation](squad.py_docs.md)

### `end_position`

Occurrences: 1

Context: ...             end_positions = torch.tensor(feature.end_position, dtype=torch.long)             inputs.update({"st...

[View in documentation](squad.py_docs.md)

### `end_positions`

Occurrences: 3

Context: ...ure.start_position, dtype=torch.long)             end_positions = torch.tensor(feature.end_position, dtype=torch....

[View in documentation](squad.py_docs.md)

### `enum`

Occurrences: 1

Context: ...ime from dataclasses import dataclass, field from enum import Enum from typing import Optional, Union  i...

[View in documentation](squad.py_docs.md)

### `filelock`

Occurrences: 1

Context: ... typing import Optional, Union  import torch from filelock import FileLock from torch.utils.data import Data...

[View in documentation](squad.py_docs.md)

### `get_dev_examples`

Occurrences: 1

Context: ...                   self.examples = self.processor.get_dev_examples(args.data_dir)                 else:             ...

[View in documentation](squad.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...d_convert_examples_to_features   logger = logging.get_logger(__name__)  MODEL_CONFIG_CLASSES = list(MODEL_FOR_...

[View in documentation](squad.py_docs.md)

### `get_train_examples`

Occurrences: 1

Context: ...                   self.examples = self.processor.get_train_examples(args.data_dir)                  self.features, se...

[View in documentation](squad.py_docs.md)

### `input_ids`

Occurrences: 5

Context: ...taset         feature = self.features[i]          input_ids = torch.tensor(feature.input_ids, dtype=torch.lon...

[View in documentation](squad.py_docs.md)

### `is_impossible`

Occurrences: 4

Context: ...tensor(feature.p_mask, dtype=torch.float)         is_impossible = torch.tensor(feature.is_impossible, dtype=torch...

[View in documentation](squad.py_docs.md)

### `is_language_sensitive`

Occurrences: 5

Context: ...features: list[SquadFeatures]     mode: Split     is_language_sensitive: bool      def __init__(         self,         ar...

[View in documentation](squad.py_docs.md)

### `is_training`

Occurrences: 1

Context: ...length=args.max_query_length,                     is_training=mode == Split.train,                     threads=...

[View in documentation](squad.py_docs.md)

### `lang_id`

Occurrences: 2

Context: ...ater than the threshold predict null."}     )     lang_id: int = field(         default=0,         metadata...

[View in documentation](squad.py_docs.md)

### `limit_length`

Occurrences: 1

Context: ...,         tokenizer: PreTrainedTokenizer,         limit_length: Optional[int] = None,         mode: Union[str, S...

[View in documentation](squad.py_docs.md)

### `lock_path`

Occurrences: 2

Context: ...     # and the others will use the cache.         lock_path = cached_features_file + ".lock"         with Fil...

[View in documentation](squad.py_docs.md)

### `max_answer_length`

Occurrences: 1

Context: ... this length."             )         },     )     max_answer_length: int = field(         default=30,         metadat...

[View in documentation](squad.py_docs.md)

### `max_query_length`

Occurrences: 3

Context: ... much stride to take between chunks."},     )     max_query_length: int = field(         default=64,         metadat...

[View in documentation](squad.py_docs.md)

### `max_seq_length`

Occurrences: 4

Context: ...n the .json files for the SQuAD task."}     )     max_seq_length: int = field(         default=128,         metada...

[View in documentation](squad.py_docs.md)

### `model_type`

Occurrences: 4

Context: ...NSWERING_MAPPING.keys()) MODEL_TYPES = tuple(conf.model_type for conf in MODEL_CONFIG_CLASSES)   @dataclass cl...

[View in documentation](squad.py_docs.md)

### `modeling_auto`

Occurrences: 1

Context: ...ch.utils.data import Dataset  from ...models.auto.modeling_auto import MODEL_FOR_QUESTION_ANSWERING_MAPPING from ...

[View in documentation](squad.py_docs.md)

### `n_best_size`

Occurrences: 1

Context: ...ater than the threshold predict null."}     )     n_best_size: int = field(         default=20, metadata={"help...

[View in documentation](squad.py_docs.md)

### `null_score`

Occurrences: 2

Context: ...field(         default=0.0, metadata={"help": "If null_score - best_non_null is greater than the threshold pre...

[View in documentation](squad.py_docs.md)

### `null_score_diff_threshold`

Occurrences: 1

Context: ...tain some that do not have an answer."}     )     null_score_diff_threshold: float = field(         default=0.0, metadata={"h...

[View in documentation](squad.py_docs.md)

### `old_features`

Occurrences: 4

Context: ...  check_torch_load_is_safe()                 self.old_features = torch.load(cached_features_file, weights_only=T...

[View in documentation](squad.py_docs.md)

### `overwrite_cache`

Occurrences: 2

Context: ... one another."             )         },     )     overwrite_cache: bool = field(         default=False, metadata={"...

[View in documentation](squad.py_docs.md)

### `p_mask`

Occurrences: 4

Context: ...nsor(feature.cls_index, dtype=torch.long)         p_mask = torch.tensor(feature.p_mask, dtype=torch.float)...

[View in documentation](squad.py_docs.md)

### `return_dataset`

Occurrences: 1

Context: ...        threads=args.threads,                     return_dataset=dataset_format,                 )                ...

[View in documentation](squad.py_docs.md)

### `squad_convert_examples_to_features`

Occurrences: 2

Context: ...quadFeatures, SquadV1Processor, SquadV2Processor, squad_convert_examples_to_features   logger = logging.get_logger(__name__)  MODEL_CO...

[View in documentation](squad.py_docs.md)

### `start_position`

Occurrences: 1

Context: ...           start_positions = torch.tensor(feature.start_position, dtype=torch.long)             end_positions = to...

[View in documentation](squad.py_docs.md)

### `start_positions`

Occurrences: 3

Context: ...         if self.mode == Split.train:             start_positions = torch.tensor(feature.start_position, dtype=torc...

[View in documentation](squad.py_docs.md)

### `time`

Occurrences: 10

Context: ... limitations under the License.  import os import time from dataclasses import dataclass, field from enu...

[View in documentation](squad.py_docs.md)

### `token_type_ids`

Occurrences: 5

Context: ...feature.attention_mask, dtype=torch.long)         token_type_ids = torch.tensor(feature.token_type_ids, dtype=torc...

[View in documentation](squad.py_docs.md)

### `tokenization_utils`

Occurrences: 1

Context: ...port MODEL_FOR_QUESTION_ANSWERING_MAPPING from ...tokenization_utils import PreTrainedTokenizer from ...utils import c...

[View in documentation](squad.py_docs.md)

### `tokenization_xlm`

Occurrences: 1

Context: ...guage-specific xlm models (see"                 " tokenization_xlm.PRETRAINED_INIT_CONFIGURATION)"             )    ...

[View in documentation](squad.py_docs.md)

### `torch`

Occurrences: 23

Context: ...t Enum from typing import Optional, Union  import torch from filelock import FileLock from torch.utils.da...

[View in documentation](squad.py_docs.md)

### `torch.utils.data`

Occurrences: 1

Context: ...  import torch from filelock import FileLock from torch.utils.data import Dataset  from ...models.auto.modeling_auto...

[View in documentation](squad.py_docs.md)

### `typing`

Occurrences: 1

Context: ...mport dataclass, field from enum import Enum from typing import Optional, Union  import torch from fileloc...

[View in documentation](squad.py_docs.md)

### `version_tag`

Occurrences: 2

Context: ... data features from cache or dataset file         version_tag = "v2" if args.version_2_with_negative else "v1" ...

[View in documentation](squad.py_docs.md)

### `weights_only`

Occurrences: 1

Context: ...f.old_features = torch.load(cached_features_file, weights_only=True)                  # Legacy cache files have ...

[View in documentation](squad.py_docs.md)

