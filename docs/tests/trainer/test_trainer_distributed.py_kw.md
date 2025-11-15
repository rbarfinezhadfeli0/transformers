# Keywords: test_trainer_distributed.py

**File**: `tests/trainer/test_trainer_distributed.py`
**Keywords extracted**: 74

---

## Keyword Index

### `Dataset`

Occurrences: 2

Context: ... torch import nn     from torch.utils.data import Dataset, IterableDataset      from transformers import Tr...

[View in documentation](test_trainer_distributed.py_docs.md)

### `DummyDataCollator`

Occurrences: 2

Context: ...(self, i) -> int:             return i      class DummyDataCollator:         def __call__(self, features):           ...

[View in documentation](test_trainer_distributed.py_docs.md)

### `DummyDataset`

Occurrences: 2

Context: ...      from transformers import Trainer      class DummyDataset(Dataset):         def __init__(self, length: int ...

[View in documentation](test_trainer_distributed.py_docs.md)

### `DummyModel`

Occurrences: 2

Context: ...es), "labels": torch.tensor(features)}      class DummyModel(nn.Module):         def __init__(self):          ...

[View in documentation](test_trainer_distributed.py_docs.md)

### `EvalPrediction`

Occurrences: 2

Context: ...e.   import numpy as np  from transformers import EvalPrediction, HfArgumentParser, TrainingArguments, is_torch_av...

[View in documentation](test_trainer_distributed.py_docs.md)

### `FiniteIterableDataset`

Occurrences: 2

Context: ...                 yield self.dataset[i]      class FiniteIterableDataset(SampleIterableDataset):         def __init__(self...

[View in documentation](test_trainer_distributed.py_docs.md)

### `HfArgumentParser`

Occurrences: 2

Context: ...y as np  from transformers import EvalPrediction, HfArgumentParser, TrainingArguments, is_torch_available from trans...

[View in documentation](test_trainer_distributed.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2020 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_trainer_distributed.py_docs.md)

### `IterableDataset`

Occurrences: 2

Context: ...port nn     from torch.utils.data import Dataset, IterableDataset      from transformers import Trainer      class ...

[View in documentation](test_trainer_distributed.py_docs.md)

### `ParallelMode`

Occurrences: 2

Context: ..._device, ) from transformers.training_args import ParallelMode from transformers.utils import logging   logger =...

[View in documentation](test_trainer_distributed.py_docs.md)

### `RegressionDataset`

Occurrences: 2

Context: ...42, label_names=None):             self.dataset = RegressionDataset(a=a, b=b, length=length, seed=seed, label_names=l...

[View in documentation](test_trainer_distributed.py_docs.md)

### `RegressionModel`

Occurrences: 2

Context: ...else:                 return input_ids      class RegressionModel(nn.Module):         def __init__(self, a=0, b=0, ...

[View in documentation](test_trainer_distributed.py_docs.md)

### `SampleIterableDataset`

Occurrences: 2

Context: ...) if self.double_output else (loss, y)      class SampleIterableDataset(IterableDataset):         def __init__(self, a=2,...

[View in documentation](test_trainer_distributed.py_docs.md)

### `TestCasePlus`

Occurrences: 2

Context: ...able from transformers.testing_utils import (     TestCasePlus,     backend_device_count,     execute_subprocess...

[View in documentation](test_trainer_distributed.py_docs.md)

### `TestTrainerDistributed`

Occurrences: 1

Context: ...x"] = self.x[i]             return result   class TestTrainerDistributed(TestCasePlus):     @run_first     @require_torch_...

[View in documentation](test_trainer_distributed.py_docs.md)

### `Trainer`

Occurrences: 3

Context: ...et, IterableDataset      from transformers import Trainer      class DummyDataset(Dataset):         def __i...

[View in documentation](test_trainer_distributed.py_docs.md)

### `TrainingArguments`

Occurrences: 2

Context: ...sformers import EvalPrediction, HfArgumentParser, TrainingArguments, is_torch_available from transformers.testing_uti...

[View in documentation](test_trainer_distributed.py_docs.md)

### `__call__`

Occurrences: 1

Context: ...eturn i      class DummyDataCollator:         def __call__(self, features):             return {"input_ids":...

[View in documentation](test_trainer_distributed.py_docs.md)

### `__getitem__`

Occurrences: 2

Context: ...elf):             return self.length          def __getitem__(self, i) -> int:             return i      class ...

[View in documentation](test_trainer_distributed.py_docs.md)

### `__init__`

Occurrences: 9

Context: ...ner      class DummyDataset(Dataset):         def __init__(self, length: int = 101):             self.length...

[View in documentation](test_trainer_distributed.py_docs.md)

### `__iter__`

Occurrences: 2

Context: ... seed=seed, label_names=label_names)          def __iter__(self):             for i in range(len(self.datase...

[View in documentation](test_trainer_distributed.py_docs.md)

### `__len__`

Occurrences: 2

Context: ...1):             self.length = length          def __len__(self):             return self.length          de...

[View in documentation](test_trainer_distributed.py_docs.md)

### `accelerator_config`

Occurrences: 1

Context: ...    training_args.max_steps = 1     training_args.accelerator_config.dispatch_batches = False      trainer = Trainer(m...

[View in documentation](test_trainer_distributed.py_docs.md)

### `backend_device_count`

Occurrences: 2

Context: ...mers.testing_utils import (     TestCasePlus,     backend_device_count,     execute_subprocess_async,     get_torch_dist...

[View in documentation](test_trainer_distributed.py_docs.md)

### `compute_metrics`

Occurrences: 3

Context: ...taset = DummyDataset(dataset_length)          def compute_metrics(p: EvalPrediction) -> dict:             sequentia...

[View in documentation](test_trainer_distributed.py_docs.md)

### `current_sample`

Occurrences: 4

Context: ...a, b, length, seed, label_names)             self.current_sample = 0          def __iter__(self):             whil...

[View in documentation](test_trainer_distributed.py_docs.md)

### `data_collator`

Occurrences: 1

Context: ...el(),             args=training_args,             data_collator=DummyDataCollator(),             eval_dataset=dat...

[View in documentation](test_trainer_distributed.py_docs.md)

### `dataset_length`

Occurrences: 2

Context: ...s is crucial for prediction for instance)     for dataset_length in [101, 40, 7]:         dataset = DummyDataset(d...

[View in documentation](test_trainer_distributed.py_docs.md)

### `dispatch_batches`

Occurrences: 2

Context: ...eval_accumulation_steps = None      # Check that `dispatch_batches=False` will work on a finite iterable dataset    ...

[View in documentation](test_trainer_distributed.py_docs.md)

### `distributed_args`

Occurrences: 2

Context: ...i_accelerator     def test_trainer(self):         distributed_args = f"""--nproc_per_node={backend_device_count(torc...

[View in documentation](test_trainer_distributed.py_docs.md)

### `double_output`

Occurrences: 5

Context: ...(nn.Module):         def __init__(self, a=0, b=0, double_output=False):             super().__init__()           ...

[View in documentation](test_trainer_distributed.py_docs.md)

### `eval_accumulation_steps`

Occurrences: 2

Context: ...etrics)             exit(1)          trainer.args.eval_accumulation_steps = 2          metrics = trainer.evaluate()        ...

[View in documentation](test_trainer_distributed.py_docs.md)

### `eval_dataset`

Occurrences: 1

Context: ...   data_collator=DummyDataCollator(),             eval_dataset=dataset,             compute_metrics=compute_metr...

[View in documentation](test_trainer_distributed.py_docs.md)

### `eval_success`

Occurrences: 2

Context: ...         logger.info(metrics)         if metrics["eval_success"] is not True:             logger.error(metrics) ...

[View in documentation](test_trainer_distributed.py_docs.md)

### `execute_subprocess_async`

Occurrences: 2

Context: ...(     TestCasePlus,     backend_device_count,     execute_subprocess_async,     get_torch_dist_unique_port,     require_torc...

[View in documentation](test_trainer_distributed.py_docs.md)

### `forward`

Occurrences: 2

Context: ...        self.fc = nn.Linear(120, 80)          def forward(self, input_ids, labels=None):             if lab...

[View in documentation](test_trainer_distributed.py_docs.md)

### `get_auto_remove_tmp_dir`

Occurrences: 1

Context: ....py         """.split()         output_dir = self.get_auto_remove_tmp_dir()         args = f"--output_dir {output_dir} --re...

[View in documentation](test_trainer_distributed.py_docs.md)

### `get_env`

Occurrences: 1

Context: ...gs         execute_subprocess_async(cmd, env=self.get_env())         # successful return here == success - ...

[View in documentation](test_trainer_distributed.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...nsformers.utils import logging   logger = logging.get_logger(__name__)   if is_torch_available():     import t...

[View in documentation](test_trainer_distributed.py_docs.md)

### `get_torch_dist_unique_port`

Occurrences: 2

Context: ...d_device_count,     execute_subprocess_async,     get_torch_dist_unique_port,     require_torch_multi_accelerator,     run_fir...

[View in documentation](test_trainer_distributed.py_docs.md)

### `input_ids`

Occurrences: 5

Context: ...ef __call__(self, features):             return {"input_ids": torch.tensor(features), "labels": torch.tensor(...

[View in documentation](test_trainer_distributed.py_docs.md)

### `input_x`

Occurrences: 3

Context: ...    self.config = None          def forward(self, input_x, labels=None, **kwargs):             y = input_x ...

[View in documentation](test_trainer_distributed.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...lPrediction, HfArgumentParser, TrainingArguments, is_torch_available from transformers.testing_utils import (     Test...

[View in documentation](test_trainer_distributed.py_docs.md)

### `label_ids`

Occurrences: 2

Context: ...cess = p.predictions.tolist() == sequential and p.label_ids.tolist() == sequential             if not success...

[View in documentation](test_trainer_distributed.py_docs.md)

### `label_names`

Occurrences: 12

Context: ... def __init__(self, a=2, b=3, length=64, seed=42, label_names=None):             self.dataset = RegressionDatas...

[View in documentation](test_trainer_distributed.py_docs.md)

### `local_process_index`

Occurrences: 2

Context: ...r.warning(         f"Process rank: {training_args.local_process_index}, device: {training_args.device}, n_gpu: {trainin...

[View in documentation](test_trainer_distributed.py_docs.md)

### `logging`

Occurrences: 2

Context: ...mport ParallelMode from transformers.utils import logging   logger = logging.get_logger(__name__)   if is_t...

[View in documentation](test_trainer_distributed.py_docs.md)

### `master_port`

Occurrences: 1

Context: ...backend_device_count(torch_device)}             --master_port={get_torch_dist_unique_port()}             {self....

[View in documentation](test_trainer_distributed.py_docs.md)

### `max_steps`

Occurrences: 1

Context: ...per_device_train_batch_size = 1     training_args.max_steps = 1     training_args.accelerator_config.dispatch...

[View in documentation](test_trainer_distributed.py_docs.md)

### `mse_loss`

Occurrences: 1

Context: ...output else (y,)             loss = nn.functional.mse_loss(y, labels)             return (loss, y, y) if sel...

[View in documentation](test_trainer_distributed.py_docs.md)

### `n_gpu`

Occurrences: 2

Context: ...l_process_index}, device: {training_args.device}, n_gpu: {training_args.n_gpu}, "         f"distributed t...

[View in documentation](test_trainer_distributed.py_docs.md)

### `nproc_per_node`

Occurrences: 2

Context: ...t_trainer(self):         distributed_args = f"""--nproc_per_node={backend_device_count(torch_device)}             ...

[View in documentation](test_trainer_distributed.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...ons and # limitations under the License.   import numpy as np  from transformers import EvalPrediction, H...

[View in documentation](test_trainer_distributed.py_docs.md)

### `output_dir`

Occurrences: 5

Context: ...rainer_distributed.py         """.split()         output_dir = self.get_auto_remove_tmp_dir()         args = f...

[View in documentation](test_trainer_distributed.py_docs.md)

### `parallel_mode`

Occurrences: 1

Context: ... "         f"distributed training: {training_args.parallel_mode != ParallelMode.NOT_DISTRIBUTED}"     )      # Es...

[View in documentation](test_trainer_distributed.py_docs.md)

### `parse_args_into_dataclasses`

Occurrences: 1

Context: ...((TrainingArguments,))     training_args = parser.parse_args_into_dataclasses()[0]      logger.warning(         f"Process rank:...

[View in documentation](test_trainer_distributed.py_docs.md)

### `per_device_train_batch_size`

Occurrences: 1

Context: ...      model = RegressionModel()     training_args.per_device_train_batch_size = 1     training_args.max_steps = 1     training_...

[View in documentation](test_trainer_distributed.py_docs.md)

### `report_to`

Occurrences: 1

Context: ...ir()         args = f"--output_dir {output_dir} --report_to none".split()         cmd = ["torchrun"] + distri...

[View in documentation](test_trainer_distributed.py_docs.md)

### `require_torch_multi_accelerator`

Occurrences: 2

Context: ...rocess_async,     get_torch_dist_unique_port,     require_torch_multi_accelerator,     run_first,     torch_device, ) from transfor...

[View in documentation](test_trainer_distributed.py_docs.md)

### `run_first`

Occurrences: 2

Context: ...ue_port,     require_torch_multi_accelerator,     run_first,     torch_device, ) from transformers.training_a...

[View in documentation](test_trainer_distributed.py_docs.md)

### `test_file_dir`

Occurrences: 1

Context: ...={get_torch_dist_unique_port()}             {self.test_file_dir}/test_trainer_distributed.py         """.split() ...

[View in documentation](test_trainer_distributed.py_docs.md)

### `test_success`

Occurrences: 2

Context: ...     logger.info(p.metrics)         if p.metrics["test_success"] is not True:             logger.error(p.metrics...

[View in documentation](test_trainer_distributed.py_docs.md)

### `test_trainer`

Occurrences: 1

Context: ...irst     @require_torch_multi_accelerator     def test_trainer(self):         distributed_args = f"""--nproc_per...

[View in documentation](test_trainer_distributed.py_docs.md)

### `test_trainer_distributed`

Occurrences: 2

Context: ...t_unique_port()}             {self.test_file_dir}/test_trainer_distributed.py         """.split()         output_dir = self....

[View in documentation](test_trainer_distributed.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...ngArguments, is_torch_available from transformers.testing_utils import (     TestCasePlus,     backend_device_cou...

[View in documentation](test_trainer_distributed.py_docs.md)

### `torch`

Occurrences: 10

Context: ...r(__name__)   if is_torch_available():     import torch     from torch import nn     from torch.utils.dat...

[View in documentation](test_trainer_distributed.py_docs.md)

### `torch.utils.data`

Occurrences: 1

Context: ...   import torch     from torch import nn     from torch.utils.data import Dataset, IterableDataset      from transfo...

[View in documentation](test_trainer_distributed.py_docs.md)

### `torch_device`

Occurrences: 2

Context: ...quire_torch_multi_accelerator,     run_first,     torch_device, ) from transformers.training_args import Paralle...

[View in documentation](test_trainer_distributed.py_docs.md)

### `train_dataset`

Occurrences: 3

Context: ...alse` will work on a finite iterable dataset      train_dataset = FiniteIterableDataset(label_names=["labels", "e...

[View in documentation](test_trainer_distributed.py_docs.md)

### `training_args`

Occurrences: 12

Context: ... run_first,     torch_device, ) from transformers.training_args import ParallelMode from transformers.utils impor...

[View in documentation](test_trainer_distributed.py_docs.md)

### `transformers`

Occurrences: 5

Context: ...ons under the License.   import numpy as np  from transformers import EvalPrediction, HfArgumentParser, Training...

[View in documentation](test_trainer_distributed.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...arser, TrainingArguments, is_torch_available from transformers.testing_utils import (     TestCasePlus,     backend_device_cou...

[View in documentation](test_trainer_distributed.py_docs.md)

### `transformers.training_args`

Occurrences: 1

Context: ...elerator,     run_first,     torch_device, ) from transformers.training_args import ParallelMode from transformers.utils impor...

[View in documentation](test_trainer_distributed.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...ansformers.training_args import ParallelMode from transformers.utils import logging   logger = logging.get_logger(__na...

[View in documentation](test_trainer_distributed.py_docs.md)

