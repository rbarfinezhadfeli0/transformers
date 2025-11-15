# Keywords: test_trainer_distributed_worker_seed.py

**File**: `tests/trainer/test_trainer_distributed_worker_seed.py`
**Keywords extracted**: 51

---

## Keyword Index

### `Dataset`

Occurrences: 2

Context: ...mport torch.nn as nn from torch.utils.data import Dataset  from transformers import (     HfArgumentParser,...

[View in documentation](test_trainer_distributed_worker_seed.py_docs.md)

### `DummyDataset`

Occurrences: 2

Context: ...er_list  # List of tensors from all ranks   class DummyDataset(Dataset):     def __init__(self):         self.le...

[View in documentation](test_trainer_distributed_worker_seed.py_docs.md)

### `DummyModel`

Occurrences: 2

Context: ...    return {"x": torch.tensor([x, y, z])}   class DummyModel(nn.Module):     def __init__(self):         super...

[View in documentation](test_trainer_distributed_worker_seed.py_docs.md)

### `HfArgumentParser`

Occurrences: 2

Context: ...ta import Dataset  from transformers import (     HfArgumentParser,     Trainer,     TrainingArguments,     set_seed...

[View in documentation](test_trainer_distributed_worker_seed.py_docs.md)

### `TestCasePlus`

Occurrences: 2

Context: ...d, ) from transformers.testing_utils import (     TestCasePlus,     backend_device_count,     execute_subprocess...

[View in documentation](test_trainer_distributed_worker_seed.py_docs.md)

### `TestTrainerDistributedWorkerSeed`

Occurrences: 1

Context: ...= self.fc(x)         return (y.mean(), y)   class TestTrainerDistributedWorkerSeed(TestCasePlus):     @run_first     @require_torch_...

[View in documentation](test_trainer_distributed_worker_seed.py_docs.md)

### `TrainingArguments`

Occurrences: 2

Context: ...s import (     HfArgumentParser,     Trainer,     TrainingArguments,     set_seed, ) from transformers.testing_utils ...

[View in documentation](test_trainer_distributed_worker_seed.py_docs.md)

### `__getitem__`

Occurrences: 1

Context: ..._len__(self):         return self.length      def __getitem__(self, i) -> int:         x = random.random()     ...

[View in documentation](test_trainer_distributed_worker_seed.py_docs.md)

### `__init__`

Occurrences: 3

Context: ... all ranks   class DummyDataset(Dataset):     def __init__(self):         self.length = 64      def __len__(...

[View in documentation](test_trainer_distributed_worker_seed.py_docs.md)

### `__len__`

Occurrences: 1

Context: ...__init__(self):         self.length = 64      def __len__(self):         return self.length      def __geti...

[View in documentation](test_trainer_distributed_worker_seed.py_docs.md)

### `all_gather`

Occurrences: 1

Context: ...like(tensor) for _ in range(world_size)]     dist.all_gather(gather_list, tensor)     return gather_list  # Li...

[View in documentation](test_trainer_distributed_worker_seed.py_docs.md)

### `backend_device_count`

Occurrences: 2

Context: ...mers.testing_utils import (     TestCasePlus,     backend_device_count,     execute_subprocess_async,     get_torch_dist...

[View in documentation](test_trainer_distributed_worker_seed.py_docs.md)

### `dataloader_num_workers`

Occurrences: 2

Context: ...yDataset()     training_args.max_steps = 10     # dataloader_num_workers must be > 0 to enable worker_init_fn     training...

[View in documentation](test_trainer_distributed_worker_seed.py_docs.md)

### `device_count`

Occurrences: 2

Context: ...i_accelerator     def test_trainer(self):         device_count = backend_device_count(torch_device)         outp...

[View in documentation](test_trainer_distributed_worker_seed.py_docs.md)

### `distributed_args`

Occurrences: 2

Context: ...tput_dir = self.get_auto_remove_tmp_dir()         distributed_args = f"""--nproc_per_node={device_count}            ...

[View in documentation](test_trainer_distributed_worker_seed.py_docs.md)

### `execute_subprocess_async`

Occurrences: 2

Context: ...(     TestCasePlus,     backend_device_count,     execute_subprocess_async,     get_torch_dist_unique_port,     require_torc...

[View in documentation](test_trainer_distributed_worker_seed.py_docs.md)

### `forward`

Occurrences: 1

Context: ...it__()         self.fc = nn.Linear(3, 1)      def forward(self, x):         local_tensor = torch.tensor(x, ...

[View in documentation](test_trainer_distributed_worker_seed.py_docs.md)

### `gather_from_all_gpus`

Occurrences: 2

Context: ...lerator,     run_first,     torch_device, )   def gather_from_all_gpus(tensor, world_size):     # Prepare a list to gath...

[View in documentation](test_trainer_distributed_worker_seed.py_docs.md)

### `gather_list`

Occurrences: 3

Context: ...e a list to gather tensors from all processes     gather_list = [torch.zeros_like(tensor) for _ in range(world_...

[View in documentation](test_trainer_distributed_worker_seed.py_docs.md)

### `get_auto_remove_tmp_dir`

Occurrences: 1

Context: ...ice_count(torch_device)         output_dir = self.get_auto_remove_tmp_dir()         distributed_args = f"""--nproc_per_node...

[View in documentation](test_trainer_distributed_worker_seed.py_docs.md)

### `get_env`

Occurrences: 1

Context: ...gs         execute_subprocess_async(cmd, env=self.get_env())   def run_distributed_training(training_args):...

[View in documentation](test_trainer_distributed_worker_seed.py_docs.md)

### `get_torch_dist_unique_port`

Occurrences: 2

Context: ...d_device_count,     execute_subprocess_async,     get_torch_dist_unique_port,     require_torch_multi_accelerator,     run_fir...

[View in documentation](test_trainer_distributed_worker_seed.py_docs.md)

### `get_world_size`

Occurrences: 1

Context: ...athered = gather_from_all_gpus(local_tensor, dist.get_world_size())         assert not all(torch.allclose(t, gathe...

[View in documentation](test_trainer_distributed_worker_seed.py_docs.md)

### `local_tensor`

Occurrences: 2

Context: ...n.Linear(3, 1)      def forward(self, x):         local_tensor = torch.tensor(x, device=torch_device)         ga...

[View in documentation](test_trainer_distributed_worker_seed.py_docs.md)

### `master_port`

Occurrences: 1

Context: ...f"""--nproc_per_node={device_count}             --master_port={get_torch_dist_unique_port()}             {self....

[View in documentation](test_trainer_distributed_worker_seed.py_docs.md)

### `max_steps`

Occurrences: 1

Context: ...()     dataset = DummyDataset()     training_args.max_steps = 10     # dataloader_num_workers must be > 0 to ...

[View in documentation](test_trainer_distributed_worker_seed.py_docs.md)

### `nproc_per_node`

Occurrences: 1

Context: ...remove_tmp_dir()         distributed_args = f"""--nproc_per_node={device_count}             --master_port={get_tor...

[View in documentation](test_trainer_distributed_worker_seed.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...import random  import numpy as np import torch import torch.distributed as di...

[View in documentation](test_trainer_distributed_worker_seed.py_docs.md)

### `output_dir`

Occurrences: 3

Context: ...ount = backend_device_count(torch_device)         output_dir = self.get_auto_remove_tmp_dir()         distribu...

[View in documentation](test_trainer_distributed_worker_seed.py_docs.md)

### `parse_args_into_dataclasses`

Occurrences: 1

Context: ...((TrainingArguments,))     training_args = parser.parse_args_into_dataclasses()[0]     run_distributed_training(training_args) ...

[View in documentation](test_trainer_distributed_worker_seed.py_docs.md)

### `random`

Occurrences: 5

Context: ...import random  import numpy as np import torch import torch.dis...

[View in documentation](test_trainer_distributed_worker_seed.py_docs.md)

### `require_torch_multi_accelerator`

Occurrences: 2

Context: ...rocess_async,     get_torch_dist_unique_port,     require_torch_multi_accelerator,     run_first,     torch_device, )   def gather_...

[View in documentation](test_trainer_distributed_worker_seed.py_docs.md)

### `run_distributed_training`

Occurrences: 2

Context: ...e_subprocess_async(cmd, env=self.get_env())   def run_distributed_training(training_args):     set_seed(42)     model = Dumm...

[View in documentation](test_trainer_distributed_worker_seed.py_docs.md)

### `run_first`

Occurrences: 2

Context: ...ue_port,     require_torch_multi_accelerator,     run_first,     torch_device, )   def gather_from_all_gpus(t...

[View in documentation](test_trainer_distributed_worker_seed.py_docs.md)

### `set_seed`

Occurrences: 2

Context: ...ntParser,     Trainer,     TrainingArguments,     set_seed, ) from transformers.testing_utils import (     T...

[View in documentation](test_trainer_distributed_worker_seed.py_docs.md)

### `test_file_dir`

Occurrences: 1

Context: ...={get_torch_dist_unique_port()}             {self.test_file_dir}/test_trainer_distributed_worker_seed.py         ...

[View in documentation](test_trainer_distributed_worker_seed.py_docs.md)

### `test_trainer`

Occurrences: 1

Context: ...irst     @require_torch_multi_accelerator     def test_trainer(self):         device_count = backend_device_coun...

[View in documentation](test_trainer_distributed_worker_seed.py_docs.md)

### `test_trainer_distributed_worker_seed`

Occurrences: 1

Context: ...t_unique_port()}             {self.test_file_dir}/test_trainer_distributed_worker_seed.py         """.split()         args = f"--output_...

[View in documentation](test_trainer_distributed_worker_seed.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...iningArguments,     set_seed, ) from transformers.testing_utils import (     TestCasePlus,     backend_device_cou...

[View in documentation](test_trainer_distributed_worker_seed.py_docs.md)

### `torch`

Occurrences: 9

Context: ...import random  import numpy as np import torch import torch.distributed as dist import torch.nn ...

[View in documentation](test_trainer_distributed_worker_seed.py_docs.md)

### `torch.distributed`

Occurrences: 1

Context: ...rt random  import numpy as np import torch import torch.distributed as dist import torch.nn as nn from torch.utils.da...

[View in documentation](test_trainer_distributed_worker_seed.py_docs.md)

### `torch.nn`

Occurrences: 1

Context: ...ort torch import torch.distributed as dist import torch.nn as nn from torch.utils.data import Dataset  from ...

[View in documentation](test_trainer_distributed_worker_seed.py_docs.md)

### `torch.utils.data`

Occurrences: 1

Context: ...ch.distributed as dist import torch.nn as nn from torch.utils.data import Dataset  from transformers import (     Hf...

[View in documentation](test_trainer_distributed_worker_seed.py_docs.md)

### `torch_device`

Occurrences: 3

Context: ...quire_torch_multi_accelerator,     run_first,     torch_device, )   def gather_from_all_gpus(tensor, world_size)...

[View in documentation](test_trainer_distributed_worker_seed.py_docs.md)

### `train_dataset`

Occurrences: 1

Context: ...er(         model,         training_args,         train_dataset=dataset,     )     trainer.train()   if __name__ ...

[View in documentation](test_trainer_distributed_worker_seed.py_docs.md)

### `training_args`

Occurrences: 6

Context: ...nv=self.get_env())   def run_distributed_training(training_args):     set_seed(42)     model = DummyModel()     d...

[View in documentation](test_trainer_distributed_worker_seed.py_docs.md)

### `transformers`

Occurrences: 2

Context: ... as nn from torch.utils.data import Dataset  from transformers import (     HfArgumentParser,     Trainer,     T...

[View in documentation](test_trainer_distributed_worker_seed.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...iner,     TrainingArguments,     set_seed, ) from transformers.testing_utils import (     TestCasePlus,     backend_device_cou...

[View in documentation](test_trainer_distributed_worker_seed.py_docs.md)

### `worker_init_fn`

Occurrences: 1

Context: ...   # dataloader_num_workers must be > 0 to enable worker_init_fn     training_args.dataloader_num_workers = 2     ...

[View in documentation](test_trainer_distributed_worker_seed.py_docs.md)

### `world_size`

Occurrences: 2

Context: ...orch_device, )   def gather_from_all_gpus(tensor, world_size):     # Prepare a list to gather tensors from all...

[View in documentation](test_trainer_distributed_worker_seed.py_docs.md)

### `zeros_like`

Occurrences: 1

Context: ...nsors from all processes     gather_list = [torch.zeros_like(tensor) for _ in range(world_size)]     dist.all_...

[View in documentation](test_trainer_distributed_worker_seed.py_docs.md)

