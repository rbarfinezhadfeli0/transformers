# Keywords: trainer_pt_utils.py

**File**: `src/transformers/trainer_pt_utils.py`
**Keywords extracted**: 264

---

## Keyword Index

### `.utils`

Occurrences: 12

Context: ...istributed as dist from torch import nn from torch.utils.data import Dataset, IterableDataset, RandomSampl...

[View in documentation](trainer_pt_utils.py_docs.md)

### `AcceleratorConfig`

Occurrences: 1

Context: ...tensor.detach().concat().cpu()   @dataclass class AcceleratorConfig:     """     A subset of arguments relating to th...

[View in documentation](trainer_pt_utils.py_docs.md)

### `AcceleratorState`

Occurrences: 2

Context: ...          Whether or not to use a pre-configured `AcceleratorState` or `PartialState` defined             before cal...

[View in documentation](trainer_pt_utils.py_docs.md)

### `AssertionError`

Occurrences: 5

Context: ..._total_examples]         return concat     except AssertionError:         raise AssertionError("Not currently usin...

[View in documentation](trainer_pt_utils.py_docs.md)

### `BatchEncoding`

Occurrences: 3

Context: ...ero3_enabled from .tokenization_utils_base import BatchEncoding from .utils import (     is_sagemaker_mp_enabled,...

[View in documentation](trainer_pt_utils.py_docs.md)

### `CommGroup`

Occurrences: 1

Context: ...)         all_tensors = smp.allgather(tensor, smp.CommGroup.DP_GROUP)         all_tensors = [atleast_1d(t) fo...

[View in documentation](trainer_pt_utils.py_docs.md)

### `DataLoader`

Occurrences: 4

Context: ...cast to each process. Will default to `True` for `DataLoader` whose             underlying dataset is an `Iter...

[View in documentation](trainer_pt_utils.py_docs.md)

### `DataParallel`

Occurrences: 1

Context: ...nt of gpu memory. This is also not the same under DataParallel where gpu0 may require much more     memory than ...

[View in documentation](trainer_pt_utils.py_docs.md)

### `Dataset`

Occurrences: 7

Context: ...from torch import nn from torch.utils.data import Dataset, IterableDataset, RandomSampler, Sampler from tor...

[View in documentation](trainer_pt_utils.py_docs.md)

### `DistributedLengthGroupedSampler`

Occurrences: 2

Context: ...f.generator)         return iter(indices)   class DistributedLengthGroupedSampler(DistributedSampler):     r"""     Distributed Sam...

[View in documentation](trainer_pt_utils.py_docs.md)

### `DistributedSampler`

Occurrences: 8

Context: ... Sampler from torch.utils.data.distributed import DistributedSampler  from .integrations.deepspeed import is_deepspeed...

[View in documentation](trainer_pt_utils.py_docs.md)

### `DistributedSamplerWithLoop`

Occurrences: 1

Context: ...f local_rank == 0:         dist.barrier()   class DistributedSamplerWithLoop(DistributedSampler):     """     Like a torch.uti...

[View in documentation](trainer_pt_utils.py_docs.md)

### `EvalLoopContainer`

Occurrences: 1

Context: ...+ remainder]         return iter(indices)   class EvalLoopContainer:     """     Container to store intermediate resu...

[View in documentation](trainer_pt_utils.py_docs.md)

### `GradientAccumulationPlugin`

Occurrences: 6

Context: ...ure gradient accumulation, see [`accelerate.utils.GradientAccumulationPlugin`].             Any of the following (optional) ke...

[View in documentation](trainer_pt_utils.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2020-present the HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](trainer_pt_utils.py_docs.md)

### `ImportError`

Occurrences: 1

Context: ...name, tensors, torch.cat)     else:         raise ImportError("Torch xla must be installed to use `nested_xla_m...

[View in documentation](trainer_pt_utils.py_docs.md)

### `IterableDataset`

Occurrences: 7

Context: ...h import nn from torch.utils.data import Dataset, IterableDataset, RandomSampler, Sampler from torch.utils.data.dis...

[View in documentation](trainer_pt_utils.py_docs.md)

### `IterableDatasetShard`

Occurrences: 3

Context: ...f.total_num_samples // self.num_processes   class IterableDatasetShard(IterableDataset):     """     Wraps a PyTorch `It...

[View in documentation](trainer_pt_utils.py_docs.md)

### `IterableDataslet`

Occurrences: 1

Context: ...r` whose"             " underlying dataset is an `IterableDataslet`, `False` otherwise."         },     )     even_b...

[View in documentation](trainer_pt_utils.py_docs.md)

### `Iterator`

Occurrences: 2

Context: ...t sys import warnings from collections.abc import Iterator, Mapping from contextlib import contextmanager fr...

[View in documentation](trainer_pt_utils.py_docs.md)

### `LRScheduler`

Occurrences: 2

Context: ...lable():     from torch.optim.lr_scheduler import LRScheduler   logger = logging.get_logger(__name__)   def get...

[View in documentation](trainer_pt_utils.py_docs.md)

### `LabelSmoother`

Occurrences: 1

Context: ...})      return tensors[:limit]   @dataclass class LabelSmoother:     """     Adds label-smoothing on a pre-comput...

[View in documentation](trainer_pt_utils.py_docs.md)

### `LayerWiseDummyOptimizer`

Occurrences: 3

Context: ...   return self.__dict__.pop(key, default)   class LayerWiseDummyOptimizer(torch.optim.Optimizer):     """     For Layer-wis...

[View in documentation](trainer_pt_utils.py_docs.md)

### `LayerWiseDummyScheduler`

Occurrences: 1

Context: ...re=None) -> Optional[float]:         pass   class LayerWiseDummyScheduler(LRScheduler):     """     For Layer-wise optimize...

[View in documentation](trainer_pt_utils.py_docs.md)

### `LengthGroupedSampler`

Occurrences: 2

Context: ...abatch in megabatches for i in megabatch]   class LengthGroupedSampler(Sampler):     r"""     Sampler that samples indic...

[View in documentation](trainer_pt_utils.py_docs.md)

### `NumPy`

Occurrences: 1

Context: ... == torch.bfloat16:         # As of Numpy 1.21.4, NumPy does not support bfloat16 (see         # https://...

[View in documentation](trainer_pt_utils.py_docs.md)

### `PartialState`

Occurrences: 4

Context: ...ot to use a pre-configured `AcceleratorState` or `PartialState` defined             before calling `TrainingArgu...

[View in documentation](trainer_pt_utils.py_docs.md)

### `PyTorch`

Occurrences: 2

Context: ...andomness.     """      # Copied and adapted from PyTorch DistributedSampler.     def __init__(         sel...

[View in documentation](trainer_pt_utils.py_docs.md)

### `RandomSampler`

Occurrences: 2

Context: ...torch.utils.data import Dataset, IterableDataset, RandomSampler, Sampler from torch.utils.data.distributed import...

[View in documentation](trainer_pt_utils.py_docs.md)

### `RuntimeError`

Occurrences: 2

Context: ...if not dist.is_available():                 raise RuntimeError("Requires distributed package to be available")  ...

[View in documentation](trainer_pt_utils.py_docs.md)

### `SeedableRandomSampler`

Occurrences: 2

Context: ...seedable random sampler ([`accelerate.data_loader.SeedableRandomSampler`]). Ensures             training results are full...

[View in documentation](trainer_pt_utils.py_docs.md)

### `SequentialDistributedSampler`

Occurrences: 2

Context: ...)          # truncate the dummy elements added by SequentialDistributedSampler         if num_total_examples is not None:       ...

[View in documentation](trainer_pt_utils.py_docs.md)

### `ShardSampler`

Occurrences: 1

Context: ...num_samples          return iter(indices)   class ShardSampler(Sampler):     """     Sampler that shards batches...

[View in documentation](trainer_pt_utils.py_docs.md)

### `StepOutput`

Occurrences: 2

Context: ...sn't seem possible to check here if `tensor` is a StepOutput because StepOutput lives in `smp.step`         # ...

[View in documentation](trainer_pt_utils.py_docs.md)

### `StreamHandler`

Occurrences: 2

Context: ...d from itertools import chain from logging import StreamHandler from typing import Any, Optional, Union  import n...

[View in documentation](trainer_pt_utils.py_docs.md)

### `TrainingArguments`

Occurrences: 8

Context: ... num_steps (`int`): Will take precedence over [`~.TrainingArguments.gradient_accumulation_steps`] if                 ...

[View in documentation](trainer_pt_utils.py_docs.md)

### `TypeError`

Occurrences: 2

Context: ...ding_index=padding_index)     else:         raise TypeError(f"Unsupported type for concatenation: got {type(t...

[View in documentation](trainer_pt_utils.py_docs.md)

### `UserWarning`

Occurrences: 1

Context: ...caught_warnings:             if w.category is not UserWarning:                 warnings.warn(w.message, w.categ...

[View in documentation](trainer_pt_utils.py_docs.md)

### `ValueError`

Occurrences: 5

Context: ...et is None and lengths is None:             raise ValueError("One of dataset and lengths must be provided.")  ...

[View in documentation](trainer_pt_utils.py_docs.md)

### `__call__`

Occurrences: 1

Context: ...float = 0.1     ignore_index: int = -100      def __call__(self, model_output, labels, shift_labels=False): ...

[View in documentation](trainer_pt_utils.py_docs.md)

### `__init__`

Occurrences: 13

Context: ... passed to `DistributedSampler`.     """      def __init__(self, dataset, batch_size, **kwargs):         sup...

[View in documentation](trainer_pt_utils.py_docs.md)

### `__iter__`

Occurrences: 6

Context: ...gs)         self.batch_size = batch_size      def __iter__(self):         indices = list(super().__iter__())...

[View in documentation](trainer_pt_utils.py_docs.md)

### `__len__`

Occurrences: 3

Context: ...ngths         self.generator = generator      def __len__(self):         return len(self.lengths)      def ...

[View in documentation](trainer_pt_utils.py_docs.md)

### `_get_closed_form_lr`

Occurrences: 1

Context: ...in(*param_wise_lrs))          return lrs      def _get_closed_form_lr(self):         return self.base_lrs   def set_rng...

[View in documentation](trainer_pt_utils.py_docs.md)

### `_get_learning_rate`

Occurrences: 1

Context: ... secondary PT Trainer # helper methods here   def _get_learning_rate(self):     if self.is_deepspeed_enabled:         ...

[View in documentation](trainer_pt_utils.py_docs.md)

### `_secs2timedelta`

Occurrences: 2

Context: ...last_lr = last_lr.item()     return last_lr   def _secs2timedelta(secs):     """     Convert seconds to hh:mm:ss.ms...

[View in documentation](trainer_pt_utils.py_docs.md)

### `add_handler`

Occurrences: 1

Context: ...   if is_training_run_on_sagemaker():     logging.add_handler(StreamHandler(sys.stdout))  if is_torch_xla_avail...

[View in documentation](trainer_pt_utils.py_docs.md)

### `adjust_scheduler`

Occurrences: 2

Context: ...erwise an exception will be raised.               adjust_scheduler (`bool`): Whether to adjust the scheduler steps t...

[View in documentation](trainer_pt_utils.py_docs.md)

### `all_gather`

Occurrences: 2

Context: ...r _ in range(dist.get_world_size())]         dist.all_gather(output_tensors, tensor)         concat = torch.ca...

[View in documentation](trainer_pt_utils.py_docs.md)

### `all_metrics`

Occurrences: 4

Context: ...            with open(path) as f:                 all_metrics = json.load(f)         else:             all_metr...

[View in documentation](trainer_pt_utils.py_docs.md)

### `all_results`

Occurrences: 2

Context: ...            Creates combined metrics by updating `all_results.json` with metrics of this call      To understan...

[View in documentation](trainer_pt_utils.py_docs.md)

### `all_tensors`

Occurrences: 4

Context: ...st/tuple/dicts of tensors."             )         all_tensors = smp.allgather(tensor, smp.CommGroup.DP_GROUP)  ...

[View in documentation](trainer_pt_utils.py_docs.md)

### `alloc_delta`

Occurrences: 1

Context: ... you look at the metrics of any stage you add up `alloc_delta` +         `peaked_delta` and you know how much m...

[View in documentation](trainer_pt_utils.py_docs.md)

### `atleast_1d`

Occurrences: 11

Context: ...ampler"):         return dataloader.sampler   def atleast_1d(tensor_or_array: Union[torch.Tensor, np.ndarray])...

[View in documentation](trainer_pt_utils.py_docs.md)

### `base_lrs`

Occurrences: 1

Context: ...ef _get_closed_form_lr(self):         return self.base_lrs   def set_rng_state_for_device(device_name, devic...

[View in documentation](trainer_pt_utils.py_docs.md)

### `batch_sampler`

Occurrences: 3

Context: ..._sampler(dataloader):     if hasattr(dataloader, "batch_sampler") and dataloader.batch_sampler is not None:      ...

[View in documentation](trainer_pt_utils.py_docs.md)

### `batch_size`

Occurrences: 41

Context: ...les to make each process have a round multiple of batch_size samples.      Args:         dataset (`torch.utils...

[View in documentation](trainer_pt_utils.py_docs.md)

### `batch_start`

Occurrences: 3

Context: ...- len(indices))]          result = []         for batch_start in range(self.batch_size * self.process_index, se...

[View in documentation](trainer_pt_utils.py_docs.md)

### `caught_warnings`

Occurrences: 3

Context: ... distributed training")   def reissue_pt_warnings(caught_warnings):     # Reissue warnings     if len(caught_warnin...

[View in documentation](trainer_pt_utils.py_docs.md)

### `chain`

Occurrences: 2

Context: ...ses import dataclass, field from itertools import chain from logging import StreamHandler from typing imp...

[View in documentation](trainer_pt_utils.py_docs.md)

### `checkpoint_rng_state`

Occurrences: 3

Context: ..._rng_state_for_device(device_name, device_module, checkpoint_rng_state, is_distributed):     """Helper to set RNG state ...

[View in documentation](trainer_pt_utils.py_docs.md)

### `child_module`

Occurrences: 2

Context: ...ldren) == 0:         return     else:         for child_module in modules_children:             module_class = g...

[View in documentation](trainer_pt_utils.py_docs.md)

### `child_params`

Occurrences: 2

Context: ...or name, child in model.named_children():         child_params = get_parameter_names(child, forbidden_layer_type...

[View in documentation](trainer_pt_utils.py_docs.md)

### `class`

Occurrences: 16

Context: ... the License. """ Torch utilities for the Trainer class. """  import copy import datetime import io impor...

[View in documentation](trainer_pt_utils.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...port os import re import sys import warnings from collections.abc import Iterator, Mapping from contextlib import c...

[View in documentation](trainer_pt_utils.py_docs.md)

### `config_dict`

Occurrences: 3

Context: ...on_file, "r", encoding="utf-8") as f:             config_dict = json.load(f)         # Check for keys and load ...

[View in documentation](trainer_pt_utils.py_docs.md)

### `contextlib`

Occurrences: 1

Context: ...rom collections.abc import Iterator, Mapping from contextlib import contextmanager from dataclasses import dat...

[View in documentation](trainer_pt_utils.py_docs.md)

### `contextmanager`

Occurrences: 2

Context: ...c import Iterator, Mapping from contextlib import contextmanager from dataclasses import dataclass, field from ite...

[View in documentation](trainer_pt_utils.py_docs.md)

### `copy`

Occurrences: 6

Context: ...n compliance with the License. # You may obtain a copy of the License at # #     http://www.apache.org/l...

[View in documentation](trainer_pt_utils.py_docs.md)

### `current_batch`

Occurrences: 11

Context: ...f.batch_size)          first_batch = None         current_batch = []         for element in self.dataset:        ...

[View in documentation](trainer_pt_utils.py_docs.md)

### `data_loader`

Occurrences: 2

Context: ...use a fully seedable random sampler ([`accelerate.data_loader.SeedableRandomSampler`]). Ensures             tra...

[View in documentation](trainer_pt_utils.py_docs.md)

### `dataclass`

Occurrences: 3

Context: ...lib import contextmanager from dataclasses import dataclass, field from itertools import chain from logging i...

[View in documentation](trainer_pt_utils.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...apping from contextlib import contextmanager from dataclasses import dataclass, field from itertools import cha...

[View in documentation](trainer_pt_utils.py_docs.md)

### `datetime`

Occurrences: 2

Context: ...es for the Trainer class. """  import copy import datetime import io import json import math import os impor...

[View in documentation](trainer_pt_utils.py_docs.md)

### `default_lr`

Occurrences: 2

Context: ...def __init__(self, *args, **kwargs):         self.default_lr = kwargs["lr"]         optimizer = LayerWiseDummy...

[View in documentation](trainer_pt_utils.py_docs.md)

### `device_module`

Occurrences: 3

Context: ...e_lrs   def set_rng_state_for_device(device_name, device_module, checkpoint_rng_state, is_distributed):     """He...

[View in documentation](trainer_pt_utils.py_docs.md)

### `device_name`

Occurrences: 3

Context: ...turn self.base_lrs   def set_rng_state_for_device(device_name, device_module, checkpoint_rng_state, is_distribu...

[View in documentation](trainer_pt_utils.py_docs.md)

### `device_state_key`

Occurrences: 3

Context: ...pecific device type (CUDA, NPU, MLU, MUSA)"""     device_state_key = device_name.lower()     err_template = "Didn't ...

[View in documentation](trainer_pt_utils.py_docs.md)

### `dispatch_batches`

Occurrences: 2

Context: ...pt multiplied by the number of processes.         dispatch_batches (`bool`, *optional*):             If set to `True...

[View in documentation](trainer_pt_utils.py_docs.md)

### `distributed_broadcast_scalars`

Occurrences: 1

Context: ..."Not currently using distributed training")   def distributed_broadcast_scalars(     scalars: list[Union[int, float]],     num_to...

[View in documentation](trainer_pt_utils.py_docs.md)

### `distributed_concat`

Occurrences: 3

Context: ...installed to use `nested_xla_mesh_reduce`")   def distributed_concat(tensor: Any, num_total_examples: Optional[int] = ...

[View in documentation](trainer_pt_utils.py_docs.md)

### `do_nested_concat`

Occurrences: 9

Context: ...te results of evaluation loop.      Args:         do_nested_concat (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](trainer_pt_utils.py_docs.md)

### `drop_last`

Occurrences: 17

Context: ...ional[int] = None,         seed: int = 0,         drop_last: bool = False,         lengths: Optional[list[int...

[View in documentation](trainer_pt_utils.py_docs.md)

### `ds_numel`

Occurrences: 2

Context: ...ed():          def numel(p):             return p.ds_numel if hasattr(p, "ds_numel") else p.numel()      els...

[View in documentation](trainer_pt_utils.py_docs.md)

### `dummy_tensor`

Occurrences: 2

Context: ...t__(self, optimizer_dict=None, **kwargs):         dummy_tensor = torch.randn(1, 1)         self.optimizer_dict =...

[View in documentation](trainer_pt_utils.py_docs.md)

### `err_template`

Occurrences: 2

Context: ...""     device_state_key = device_name.lower()     err_template = "Didn't manage to set back the RNG states of th...

[View in documentation](trainer_pt_utils.py_docs.md)

### `even_batches`

Occurrences: 2

Context: ... an `IterableDataset`, `False` otherwise.         even_batches (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](trainer_pt_utils.py_docs.md)

### `expand_like`

Occurrences: 1

Context: ...ex, shape=(num_samples, *arrays.shape[1:]))   def expand_like(arrays, new_seq_length, padding_index=-100):     ...

[View in documentation](trainer_pt_utils.py_docs.md)

### `extra_keys`

Occurrences: 3

Context: ...Check for keys and load sensible defaults         extra_keys = sorted(key for key in config_dict if key not in...

[View in documentation](trainer_pt_utils.py_docs.md)

### `find_batch_size`

Occurrences: 3

Context: ...pe for concatenation: got {type(tensors)}")   def find_batch_size(tensors):     """     Find the first dimension of...

[View in documentation](trainer_pt_utils.py_docs.md)

### `first_batch`

Occurrences: 6

Context: ...lf.process_index + 1) * self.batch_size)          first_batch = None         current_batch = []         for ele...

[View in documentation](trainer_pt_utils.py_docs.md)

### `forbidden_layer_names`

Occurrences: 4

Context: ...get_parameter_names(model, forbidden_layer_types, forbidden_layer_names=None):     """     Returns the names of the model...

[View in documentation](trainer_pt_utils.py_docs.md)

### `forbidden_layer_patterns`

Occurrences: 3

Context: ...hat are not inside a forbidden layer.     """     forbidden_layer_patterns = (         [re.compile(pattern) for pattern in f...

[View in documentation](trainer_pt_utils.py_docs.md)

### `forbidden_layer_types`

Occurrences: 3

Context: ...p.requires_grad)   def get_parameter_names(model, forbidden_layer_types, forbidden_layer_names=None):     """     Returns...

[View in documentation](trainer_pt_utils.py_docs.md)

### `from`

Occurrences: 27

Context: ...th import os import re import sys import warnings from collections.abc import Iterator, Mapping from con...

[View in documentation](trainer_pt_utils.py_docs.md)

### `from_json_file`

Occurrences: 1

Context: ...ning."         },     )      @classmethod     def from_json_file(cls, json_file):         # Check if exists       ...

[View in documentation](trainer_pt_utils.py_docs.md)

### `full_like`

Occurrences: 3

Context: ... Now let's fill the result tensor     result = np.full_like(array1, padding_index, shape=new_shape)     resul...

[View in documentation](trainer_pt_utils.py_docs.md)

### `get_arrays`

Occurrences: 1

Context: ...dding to cpu         self.tensors = None      def get_arrays(self):         """Returns the numpified and moved...

[View in documentation](trainer_pt_utils.py_docs.md)

### `get_dataloader_sampler`

Occurrences: 2

Context: ...ler   logger = logging.get_logger(__name__)   def get_dataloader_sampler(dataloader):     if hasattr(dataloader, "batch_sa...

[View in documentation](trainer_pt_utils.py_docs.md)

### `get_last_lr`

Occurrences: 3

Context: ...s too large, and thus during         # that time `get_last_lr` will fail if called during that warm up stage, s...

[View in documentation](trainer_pt_utils.py_docs.md)

### `get_length_grouped_indices`

Occurrences: 3

Context: ...) * nll_loss + self.epsilon * smoothed_loss   def get_length_grouped_indices(lengths, batch_size, mega_batch_mult=None, genera...

[View in documentation](trainer_pt_utils.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...r_scheduler import LRScheduler   logger = logging.get_logger(__name__)   def get_dataloader_sampler(dataloader...

[View in documentation](trainer_pt_utils.py_docs.md)

### `get_lr`

Occurrences: 1

Context: ... super().__init__(optimizer, last_epoch)      def get_lr(self):         # default value         lrs = [sel...

[View in documentation](trainer_pt_utils.py_docs.md)

### `get_model_param_count`

Occurrences: 1

Context: ...te.json")     self.state.save_to_json(path)   def get_model_param_count(model, trainable_only=False):     """     Calcula...

[View in documentation](trainer_pt_utils.py_docs.md)

### `get_module_class_from_name`

Occurrences: 2

Context: ...en_layer_patterns)     ]      return result   def get_module_class_from_name(module, name):     """     Gets a class from a mo...

[View in documentation](trainer_pt_utils.py_docs.md)

### `get_parameter_names`

Occurrences: 2

Context: ...) if not trainable_only or p.requires_grad)   def get_parameter_names(model, forbidden_layer_types, forbidden_layer_nam...

[View in documentation](trainer_pt_utils.py_docs.md)

### `get_rank`

Occurrences: 1

Context: ...package to be available")             rank = dist.get_rank()          self.batch_size = batch_size         s...

[View in documentation](trainer_pt_utils.py_docs.md)

### `get_tpu_sampler`

Occurrences: 1

Context: ..._cpu_and_numpy()         return self.arrays   def get_tpu_sampler(dataset: torch.utils.data.Dataset, batch_size: in...

[View in documentation](trainer_pt_utils.py_docs.md)

### `get_world_size`

Occurrences: 3

Context: ...put_tensors = [tensor.clone() for _ in range(dist.get_world_size())]         dist.all_gather(output_tensors, tenso...

[View in documentation](trainer_pt_utils.py_docs.md)

### `global_ordinal`

Occurrences: 1

Context: ...er(dataset, num_replicas=xr.world_size(), rank=xr.global_ordinal())   def nested_new_like(arrays, num_samples, pad...

[View in documentation](trainer_pt_utils.py_docs.md)

### `gradient_accumulation_kwargs`

Occurrences: 2

Context: ...[`~utils.set_seed`] for the best results.         gradient_accumulation_kwargs (`dict`, *optional*):             Additional kwar...

[View in documentation](trainer_pt_utils.py_docs.md)

### `gradient_accumulation_steps`

Occurrences: 6

Context: ...tep()     def smp_forward_backward(model, inputs, gradient_accumulation_steps=1):         outputs = model(**inputs)         los...

[View in documentation](trainer_pt_utils.py_docs.md)

### `ignore_index`

Occurrences: 4

Context: ...:             The label smoothing factor.         ignore_index (`int`, *optional*, defaults to -100):           ...

[View in documentation](trainer_pt_utils.py_docs.md)

### `init_mem_cpu_alloc_delta`

Occurrences: 1

Context: ...will see a report that will include:      ```     init_mem_cpu_alloc_delta   =     1301MB     init_mem_cpu_peaked_delta  =  ...

[View in documentation](trainer_pt_utils.py_docs.md)

### `init_mem_cpu_peaked_delta`

Occurrences: 1

Context: ...`     init_mem_cpu_alloc_delta   =     1301MB     init_mem_cpu_peaked_delta  =      154MB     init_mem_gpu_alloc_delta   =   ...

[View in documentation](trainer_pt_utils.py_docs.md)

### `init_mem_gpu_alloc_delta`

Occurrences: 1

Context: ...B     init_mem_cpu_peaked_delta  =      154MB     init_mem_gpu_alloc_delta   =      230MB     init_mem_gpu_peaked_delta  =  ...

[View in documentation](trainer_pt_utils.py_docs.md)

### `init_mem_gpu_peaked_delta`

Occurrences: 1

Context: ...B     init_mem_gpu_alloc_delta   =      230MB     init_mem_gpu_peaked_delta  =        0MB     train_mem_cpu_alloc_delta  =   ...

[View in documentation](trainer_pt_utils.py_docs.md)

### `input_ids`

Occurrences: 2

Context: ..._input_name if model_input_name is not None else "input_ids"             if not isinstance(dataset[0], (dict,...

[View in documentation](trainer_pt_utils.py_docs.md)

### `is_available`

Occurrences: 2

Context: ... if num_replicas is None:             if not dist.is_available():                 raise RuntimeError("Requires d...

[View in documentation](trainer_pt_utils.py_docs.md)

### `is_deepspeed_enabled`

Occurrences: 1

Context: ... here   def _get_learning_rate(self):     if self.is_deepspeed_enabled:         # with deepspeed's fp16 and dynamic loss...

[View in documentation](trainer_pt_utils.py_docs.md)

### `is_deepspeed_zero3_enabled`

Occurrences: 2

Context: ...butedSampler  from .integrations.deepspeed import is_deepspeed_zero3_enabled from .tokenization_utils_base import BatchEncodin...

[View in documentation](trainer_pt_utils.py_docs.md)

### `is_distributed`

Occurrences: 2

Context: ...device_name, device_module, checkpoint_rng_state, is_distributed):     """Helper to set RNG state for a specific d...

[View in documentation](trainer_pt_utils.py_docs.md)

### `is_main_process`

Occurrences: 2

Context: ...return module_class   def remove_dummy_checkpoint(is_main_process, output_dir, filenames):     if is_main_process: ...

[View in documentation](trainer_pt_utils.py_docs.md)

### `is_sagemaker_mp_enabled`

Occurrences: 2

Context: ...ase import BatchEncoding from .utils import (     is_sagemaker_mp_enabled,     is_torch_available,     is_torch_xla_availab...

[View in documentation](trainer_pt_utils.py_docs.md)

### `is_tensor`

Occurrences: 1

Context: ... self.lr_scheduler.get_last_lr()[0]      if torch.is_tensor(last_lr):         last_lr = last_lr.item()     re...

[View in documentation](trainer_pt_utils.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ... .utils import (     is_sagemaker_mp_enabled,     is_torch_available,     is_torch_xla_available,     is_training_run_...

[View in documentation](trainer_pt_utils.py_docs.md)

### `is_torch_xla_available`

Occurrences: 3

Context: ...sagemaker_mp_enabled,     is_torch_available,     is_torch_xla_available,     is_training_run_on_sagemaker,     logging, )...

[View in documentation](trainer_pt_utils.py_docs.md)

### `is_training_run_on_sagemaker`

Occurrences: 2

Context: ..._torch_available,     is_torch_xla_available,     is_training_run_on_sagemaker,     logging, )   if is_training_run_on_sagemaker...

[View in documentation](trainer_pt_utils.py_docs.md)

### `is_world_process_zero`

Occurrences: 3

Context: ... off for production runs.     """     if not self.is_world_process_zero():         return      print(f"***** {split} metr...

[View in documentation](trainer_pt_utils.py_docs.md)

### `itertools`

Occurrences: 1

Context: ...ger from dataclasses import dataclass, field from itertools import chain from logging import StreamHandler fr...

[View in documentation](trainer_pt_utils.py_docs.md)

### `json`

Occurrences: 11

Context: ..."""  import copy import datetime import io import json import math import os import re import sys import...

[View in documentation](trainer_pt_utils.py_docs.md)

### `json_file`

Occurrences: 4

Context: ...  )      @classmethod     def from_json_file(cls, json_file):         # Check if exists         open_file = i...

[View in documentation](trainer_pt_utils.py_docs.md)

### `k_width`

Occurrences: 2

Context: ...  metrics_formatted = metrics_format(metrics)     k_width = max(len(str(x)) for x in metrics_formatted)    ...

[View in documentation](trainer_pt_utils.py_docs.md)

### `last_epoch`

Occurrences: 2

Context: ...mizer = LayerWiseDummyOptimizer(**kwargs)         last_epoch = -1         super().__init__(optimizer, last_epo...

[View in documentation](trainer_pt_utils.py_docs.md)

### `last_lr`

Occurrences: 8

Context: ...tage, so work around it:         try:             last_lr = self.lr_scheduler.get_last_lr()[0]         exce...

[View in documentation](trainer_pt_utils.py_docs.md)

### `local_master`

Occurrences: 1

Context: ...l processes in distributed training wait for each local_master to do something.      Args:         local_rank (`...

[View in documentation](trainer_pt_utils.py_docs.md)

### `local_rank`

Occurrences: 4

Context: ... @contextmanager def torch_distributed_zero_first(local_rank: int):     """     Decorator to make all processe...

[View in documentation](trainer_pt_utils.py_docs.md)

### `log_metrics`

Occurrences: 2

Context: ...y[k] = round(v, 4)      return metrics_copy   def log_metrics(self, split, metrics):     """     Log metrics in...

[View in documentation](trainer_pt_utils.py_docs.md)

### `log_probs`

Occurrences: 5

Context: ...   labels = labels[..., 1:].contiguous()          log_probs = -nn.functional.log_softmax(logits, dim=-1)     ...

[View in documentation](trainer_pt_utils.py_docs.md)

### `log_softmax`

Occurrences: 1

Context: ....contiguous()          log_probs = -nn.functional.log_softmax(logits, dim=-1)         if labels.dim() == log_pr...

[View in documentation](trainer_pt_utils.py_docs.md)

### `logging`

Occurrences: 4

Context: ...dataclass, field from itertools import chain from logging import StreamHandler from typing import Any, Opti...

[View in documentation](trainer_pt_utils.py_docs.md)

### `lr_scheduler`

Occurrences: 5

Context: ...xr  if is_torch_available():     from torch.optim.lr_scheduler import LRScheduler   logger = logging.get_logger(...

[View in documentation](trainer_pt_utils.py_docs.md)

### `manual_seed`

Occurrences: 2

Context: ... and seed         g = torch.Generator()         g.manual_seed(self.seed + self.epoch)         indices = get_len...

[View in documentation](trainer_pt_utils.py_docs.md)

### `masked_fill_`

Occurrences: 2

Context: ...pdim=True, dtype=torch.float32)          nll_loss.masked_fill_(padding_mask, 0.0)         smoothed_loss.masked_f...

[View in documentation](trainer_pt_utils.py_docs.md)

### `math`

Occurrences: 5

Context: ...copy import datetime import io import json import math import os import re import sys import warnings fr...

[View in documentation](trainer_pt_utils.py_docs.md)

### `max_idx`

Occurrences: 3

Context: ...s[megabatch[0]] for megabatch in megabatches]     max_idx = torch.argmax(torch.tensor(megabatch_maximums))....

[View in documentation](trainer_pt_utils.py_docs.md)

### `max_memory_allocated`

Occurrences: 2

Context: ...orch.cuda.memory_allocated()` and     `torch.cuda.max_memory_allocated()`. This metric reports only "deltas" for pytorch...

[View in documentation](trainer_pt_utils.py_docs.md)

### `mega_batch_mult`

Occurrences: 8

Context: ...f get_length_grouped_indices(lengths, batch_size, mega_batch_mult=None, generator=None):     """     Return a list ...

[View in documentation](trainer_pt_utils.py_docs.md)

### `megabatch_maximums`

Occurrences: 2

Context: ...ding length, the longest element is the first     megabatch_maximums = [lengths[megabatch[0]] for megabatch in megabat...

[View in documentation](trainer_pt_utils.py_docs.md)

### `megabatch_size`

Occurrences: 3

Context: ...h.randperm(len(lengths), generator=generator)     megabatch_size = mega_batch_mult * batch_size     megabatches = ...

[View in documentation](trainer_pt_utils.py_docs.md)

### `memory_allocated`

Occurrences: 1

Context: ...nd peak memory reporting is done with `torch.cuda.memory_allocated()` and     `torch.cuda.max_memory_allocated()`. T...

[View in documentation](trainer_pt_utils.py_docs.md)

### `mesh_reduce`

Occurrences: 1

Context: ...  tensors = atleast_1d(tensors)         return xm.mesh_reduce(name, tensors, torch.cat)     else:         raise...

[View in documentation](trainer_pt_utils.py_docs.md)

### `metrics_copy`

Occurrences: 8

Context: ...r, float]`): The reformatted metrics     """      metrics_copy = metrics.copy()     for k, v in metrics_copy.ite...

[View in documentation](trainer_pt_utils.py_docs.md)

### `metrics_format`

Occurrences: 2

Context: ...e.timedelta(seconds=int(secs))}.{msec:02d}"   def metrics_format(metrics: dict[str, float]) -> dict[str, float]:  ...

[View in documentation](trainer_pt_utils.py_docs.md)

### `metrics_formatted`

Occurrences: 5

Context: ...rn      print(f"***** {split} metrics *****")     metrics_formatted = metrics_format(metrics)     k_width = max(len(s...

[View in documentation](trainer_pt_utils.py_docs.md)

### `model_input_name`

Occurrences: 14

Context: ...     lengths: Optional[list[int]] = None,         model_input_name: Optional[str] = None,         generator=None,   ...

[View in documentation](trainer_pt_utils.py_docs.md)

### `model_output`

Occurrences: 4

Context: ... ignore_index: int = -100      def __call__(self, model_output, labels, shift_labels=False):         logits = mo...

[View in documentation](trainer_pt_utils.py_docs.md)

### `module_class`

Occurrences: 3

Context: ...for child_module in modules_children:             module_class = get_module_class_from_name(child_module, name) ...

[View in documentation](trainer_pt_utils.py_docs.md)

### `modules_children`

Occurrences: 3

Context: ... name (`str`): The name of the class.     """     modules_children = list(module.children())     if module.__class__...

[View in documentation](trainer_pt_utils.py_docs.md)

### `named_children`

Occurrences: 1

Context: ...   )     result = []     for name, child in model.named_children():         child_params = get_parameter_names(chi...

[View in documentation](trainer_pt_utils.py_docs.md)

### `nested_concat`

Occurrences: 5

Context: ...array2.shape[1]] = array2     return result   def nested_concat(tensors, new_tensors, padding_index=-100):     ""...

[View in documentation](trainer_pt_utils.py_docs.md)

### `nested_detach`

Occurrences: 3

Context: ... = t.to(torch.float32)     return t.numpy()   def nested_detach(tensors):     "Detach `tensors` (even if it's a n...

[View in documentation](trainer_pt_utils.py_docs.md)

### `nested_new_like`

Occurrences: 2

Context: ...=xr.world_size(), rank=xr.global_ordinal())   def nested_new_like(arrays, num_samples, padding_index=-100):     """...

[View in documentation](trainer_pt_utils.py_docs.md)

### `nested_numpify`

Occurrences: 4

Context: ...ape[0] if len(tensors.shape) >= 1 else None   def nested_numpify(tensors):     "Numpify `tensors` (even if it's a ...

[View in documentation](trainer_pt_utils.py_docs.md)

### `nested_truncate`

Occurrences: 3

Context: ...arrays.shape[1]] = arrays     return result   def nested_truncate(tensors, limit):     "Truncate `tensors` at `limi...

[View in documentation](trainer_pt_utils.py_docs.md)

### `nested_xla_mesh_reduce`

Occurrences: 4

Context: ...nstance(tensors, torch.Tensor) else tensors   def nested_xla_mesh_reduce(tensors, name):     if is_torch_xla_available(): ...

[View in documentation](trainer_pt_utils.py_docs.md)

### `new_arrays`

Occurrences: 4

Context: ...self.tensors is None:             return          new_arrays = nested_numpify(self.tensors)         if self.ar...

[View in documentation](trainer_pt_utils.py_docs.md)

### `new_full`

Occurrences: 1

Context: ...let's fill the result tensor     result = tensor1.new_full(new_shape, padding_index)     result[: tensor1.sh...

[View in documentation](trainer_pt_utils.py_docs.md)

### `new_seq_length`

Occurrences: 3

Context: ...es, *arrays.shape[1:]))   def expand_like(arrays, new_seq_length, padding_index=-100):     """Expand the `arrays` ...

[View in documentation](trainer_pt_utils.py_docs.md)

### `new_shape`

Occurrences: 4

Context: ... dim=0)      # Let's figure out the new shape     new_shape = (tensor1.shape[0] + tensor2.shape[0], max(tenso...

[View in documentation](trainer_pt_utils.py_docs.md)

### `new_tensors`

Occurrences: 10

Context: ...y2     return result   def nested_concat(tensors, new_tensors, padding_index=-100):     """     Concat the `new...

[View in documentation](trainer_pt_utils.py_docs.md)

### `nll_loss`

Occurrences: 5

Context: ...      labels = torch.clamp(labels, min=0)         nll_loss = log_probs.gather(dim=-1, index=labels)         ...

[View in documentation](trainer_pt_utils.py_docs.md)

### `non_blocking`

Occurrences: 2

Context: ...tAccumulationPlugin`] default is `False`.         non_blocking (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](trainer_pt_utils.py_docs.md)

### `num_active_elements`

Occurrences: 3

Context: ...ber of active elements (i.e. not-padded):         num_active_elements = padding_mask.numel() - padding_mask.long().sum(...

[View in documentation](trainer_pt_utils.py_docs.md)

### `num_batches`

Occurrences: 2

Context: ..._batch_size = batch_size * num_processes          num_batches = len(dataset) // total_batch_size if drop_last e...

[View in documentation](trainer_pt_utils.py_docs.md)

### `num_examples`

Occurrences: 3

Context: ...f.seed = seed         self.epoch = 0         self.num_examples = 0      def set_epoch(self, epoch):         self...

[View in documentation](trainer_pt_utils.py_docs.md)

### `num_processes`

Occurrences: 15

Context: ...int = 1,         drop_last: bool = False,         num_processes: int = 1,         process_index: int = 0,     ): ...

[View in documentation](trainer_pt_utils.py_docs.md)

### `num_replicas`

Occurrences: 13

Context: ...inder = 1 if self.rank < len(self.dataset) % self.num_replicas else 0         indices += indices[start_remainder...

[View in documentation](trainer_pt_utils.py_docs.md)

### `num_samples`

Occurrences: 8

Context: ...r.global_ordinal())   def nested_new_like(arrays, num_samples, padding_index=-100):     """Create the same nest...

[View in documentation](trainer_pt_utils.py_docs.md)

### `num_steps`

Occurrences: 2

Context: ...ing (optional) keys are acceptable:               num_steps (`int`): Will take precedence over [`~.TrainingAr...

[View in documentation](trainer_pt_utils.py_docs.md)

### `num_total_examples`

Occurrences: 8

Context: ...h_reduce`")   def distributed_concat(tensor: Any, num_total_examples: Optional[int] = None) -> Any:     try:         i...

[View in documentation](trainer_pt_utils.py_docs.md)

### `numel`

Occurrences: 6

Context: ...dded):         num_active_elements = padding_mask.numel() - padding_mask.long().sum()         nll_loss = ...

[View in documentation](trainer_pt_utils.py_docs.md)

### `numpy`

Occurrences: 5

Context: ...r from typing import Any, Optional, Union  import numpy as np import torch import torch.distributed as di...

[View in documentation](trainer_pt_utils.py_docs.md)

### `numpy_pad_and_concatenate`

Occurrences: 2

Context: ...nsor2.shape[1]] = tensor2     return result   def numpy_pad_and_concatenate(array1, array2, padding_index=-100):     """Conca...

[View in documentation](trainer_pt_utils.py_docs.md)

### `open_file`

Occurrences: 2

Context: ...ls, json_file):         # Check if exists         open_file = io.open if os.path.exists(json_file) else open ...

[View in documentation](trainer_pt_utils.py_docs.md)

### `optimizer_dict`

Occurrences: 4

Context: ...15b74c4e3e06fe3ba     """      def __init__(self, optimizer_dict=None, **kwargs):         dummy_tensor = torch.ran...

[View in documentation](trainer_pt_utils.py_docs.md)

### `output_dir`

Occurrences: 5

Context: ...        return      path = os.path.join(self.args.output_dir, f"{split}_results.json")     with open(path, "w"...

[View in documentation](trainer_pt_utils.py_docs.md)

### `output_tensors`

Occurrences: 6

Context: ... tensor = atleast_1d(tensor).contiguous()         output_tensors = [tensor.clone() for _ in range(dist.get_world_s...

[View in documentation](trainer_pt_utils.py_docs.md)

### `padding_index`

Occurrences: 26

Context: ...  def torch_pad_and_concatenate(tensor1, tensor2, padding_index=-100):     """Concatenates `tensor1` and `tensor2...

[View in documentation](trainer_pt_utils.py_docs.md)

### `padding_mask`

Occurrences: 6

Context: ...           labels = labels.unsqueeze(-1)          padding_mask = labels.eq(self.ignore_index)         # In case ...

[View in documentation](trainer_pt_utils.py_docs.md)

### `param_groups`

Occurrences: 2

Context: ...ROnPlateau):             last_lr = self.optimizer.param_groups[0]["lr"]         else:             last_lr = self...

[View in documentation](trainer_pt_utils.py_docs.md)

### `param_wise_lrs`

Occurrences: 2

Context: ...       if self.optimizer is not None:             param_wise_lrs = [                 [group["lr"] for group in opt...

[View in documentation](trainer_pt_utils.py_docs.md)

### `peaked_delta`

Occurrences: 1

Context: ... of any stage you add up `alloc_delta` +         `peaked_delta` and you know how much memory was needed to compl...

[View in documentation](trainer_pt_utils.py_docs.md)

### `pin_memory`

Occurrences: 2

Context: ...g moved to device.             Best if used with `pin_memory=True` in the `TrainingArguments`.         use_con...

[View in documentation](trainer_pt_utils.py_docs.md)

### `process_index`

Occurrences: 10

Context: ... = False,         num_processes: int = 1,         process_index: int = 0,     ):         self.dataset = dataset  ...

[View in documentation](trainer_pt_utils.py_docs.md)

### `process_slice`

Occurrences: 3

Context: ...ze = self.batch_size * self.num_processes         process_slice = range(self.process_index * self.batch_size, (se...

[View in documentation](trainer_pt_utils.py_docs.md)

### `real_batch_size`

Occurrences: 3

Context: ...rator.manual_seed(self.seed + self.epoch)         real_batch_size = self.batch_size * self.num_processes         pr...

[View in documentation](trainer_pt_utils.py_docs.md)

### `reissue_pt_warnings`

Occurrences: 1

Context: ..."Not currently using distributed training")   def reissue_pt_warnings(caught_warnings):     # Reissue warnings     if l...

[View in documentation](trainer_pt_utils.py_docs.md)

### `remove_dummy_checkpoint`

Occurrences: 1

Context: ...t None:                 return module_class   def remove_dummy_checkpoint(is_main_process, output_dir, filenames):     if i...

[View in documentation](trainer_pt_utils.py_docs.md)

### `requires_grad`

Occurrences: 1

Context: ... in model.parameters() if not trainable_only or p.requires_grad)   def get_parameter_names(model, forbidden_layer...

[View in documentation](trainer_pt_utils.py_docs.md)

### `reset_peak_memory_stats`

Occurrences: 2

Context: ... used along the [`Trainer`] calls     `torch.cuda.reset_peak_memory_stats`, the gpu peak memory stats could be invalid. And...

[View in documentation](trainer_pt_utils.py_docs.md)

### `save_metrics`

Occurrences: 1

Context: ...h}} = {metrics_formatted[key]:>{v_width}}")   def save_metrics(self, split, metrics, combined=True):     """    ...

[View in documentation](trainer_pt_utils.py_docs.md)

### `save_model`

Occurrences: 1

Context: ...   """     Saves the Trainer state, since Trainer.save_model saves only the tokenizer with the model.      Und...

[View in documentation](trainer_pt_utils.py_docs.md)

### `save_state`

Occurrences: 1

Context: ...p(all_metrics, f, indent=4, sort_keys=True)   def save_state(self):     """     Saves the Trainer state, since...

[View in documentation](trainer_pt_utils.py_docs.md)

### `save_to_json`

Occurrences: 1

Context: ....output_dir, "trainer_state.json")     self.state.save_to_json(path)   def get_model_param_count(model, trainabl...

[View in documentation](trainer_pt_utils.py_docs.md)

### `set_epoch`

Occurrences: 7

Context: ...call the [`~trainer_pt_utils.IterableDatasetShard.set_epoch`] method of this         object. It will set the ...

[View in documentation](trainer_pt_utils.py_docs.md)

### `set_rng_state`

Occurrences: 1

Context: ...])         else:             device_module.random.set_rng_state(checkpoint_rng_state[device_state_key])     excep...

[View in documentation](trainer_pt_utils.py_docs.md)

### `set_rng_state_all`

Occurrences: 1

Context: ... is_distributed:             device_module.random.set_rng_state_all(checkpoint_rng_state[device_state_key])         e...

[View in documentation](trainer_pt_utils.py_docs.md)

### `set_rng_state_for_device`

Occurrences: 1

Context: ...form_lr(self):         return self.base_lrs   def set_rng_state_for_device(device_name, device_module, checkpoint_rng_state,...

[View in documentation](trainer_pt_utils.py_docs.md)

### `set_seed`

Occurrences: 2

Context: ...are. Should             also be ran with [`~utils.set_seed`] for the best results.         gradient_accumula...

[View in documentation](trainer_pt_utils.py_docs.md)

### `set_to_none`

Occurrences: 1

Context: ...wargs.get("lr", 1e-03)})      def zero_grad(self, set_to_none: bool = True) -> None:         pass      def step...

[View in documentation](trainer_pt_utils.py_docs.md)

### `shift_labels`

Occurrences: 2

Context: ...100      def __call__(self, model_output, labels, shift_labels=False):         logits = model_output["logits"] i...

[View in documentation](trainer_pt_utils.py_docs.md)

### `smdistributed.modelparallel.torch`

Occurrences: 1

Context: ...(file)   if is_sagemaker_mp_enabled():     import smdistributed.modelparallel.torch as smp      @smp.step()     def smp_forward_backw...

[View in documentation](trainer_pt_utils.py_docs.md)

### `smoothed_loss`

Occurrences: 5

Context: ...r too, by internally upcasting it to fp32         smoothed_loss = log_probs.sum(dim=-1, keepdim=True, dtype=torch...

[View in documentation](trainer_pt_utils.py_docs.md)

### `smp_forward_backward`

Occurrences: 1

Context: ...delparallel.torch as smp      @smp.step()     def smp_forward_backward(model, inputs, gradient_accumulation_steps=1):   ...

[View in documentation](trainer_pt_utils.py_docs.md)

### `smp_forward_only`

Occurrences: 1

Context: ...oss)         return loss      @smp.step()     def smp_forward_only(model, inputs):         return model(**inputs)   ...

[View in documentation](trainer_pt_utils.py_docs.md)

### `smp_gather`

Occurrences: 3

Context: ... inputs):         return model(**inputs)      def smp_gather(tensor):         if isinstance(tensor, (list, tup...

[View in documentation](trainer_pt_utils.py_docs.md)

### `smp_nested_concat`

Occurrences: 3

Context: ...t([t.cpu() for t in all_tensors], dim=0)      def smp_nested_concat(tensor):         if isinstance(tensor, (list, tup...

[View in documentation](trainer_pt_utils.py_docs.md)

### `sort_keys`

Occurrences: 2

Context: ...w") as f:         json.dump(metrics, f, indent=4, sort_keys=True)      if combined:         path = os.path.jo...

[View in documentation](trainer_pt_utils.py_docs.md)

### `split_batches`

Occurrences: 2

Context: ...Mostly relating to data.      Parameters:         split_batches (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](trainer_pt_utils.py_docs.md)

### `start_remainder`

Occurrences: 3

Context: ...   # of the world size, so we skip those.         start_remainder = 1 if self.rank < len(self.dataset) % self.num_r...

[View in documentation](trainer_pt_utils.py_docs.md)

### `step`

Occurrences: 7

Context: ...AssertionError as e:             if "need to call step" in str(e):                 logger.warning("tried...

[View in documentation](trainer_pt_utils.py_docs.md)

### `sync_each_batch`

Occurrences: 2

Context: ...mulationPlugin`] default is `True`.               sync_each_batch (`bool`): Whether to synchronize the gradients at...

[View in documentation](trainer_pt_utils.py_docs.md)

### `tensor_or_array`

Occurrences: 10

Context: ...       return dataloader.sampler   def atleast_1d(tensor_or_array: Union[torch.Tensor, np.ndarray]):     if isinsta...

[View in documentation](trainer_pt_utils.py_docs.md)

### `tensorized_scalar`

Occurrences: 3

Context: ...vice("cuda"), ) -> torch.Tensor:     try:         tensorized_scalar = torch.tensor(scalars, device=device)         ou...

[View in documentation](trainer_pt_utils.py_docs.md)

### `to_cpu_and_numpy`

Occurrences: 2

Context: ...            self.tensors.append(tensors)      def to_cpu_and_numpy(self) -> None:         """Move tensors in stored ...

[View in documentation](trainer_pt_utils.py_docs.md)

### `to_dict`

Occurrences: 1

Context: ...     )         return cls(**config_dict)      def to_dict(self):         return copy.deepcopy(self.__dict__...

[View in documentation](trainer_pt_utils.py_docs.md)

### `tokenization_utils_base`

Occurrences: 1

Context: ...deepspeed import is_deepspeed_zero3_enabled from .tokenization_utils_base import BatchEncoding from .utils import (     is_...

[View in documentation](trainer_pt_utils.py_docs.md)

### `torch`

Occurrences: 57

Context: ...t Any, Optional, Union  import numpy as np import torch import torch.distributed as dist from torch impor...

[View in documentation](trainer_pt_utils.py_docs.md)

### `torch.distributed`

Occurrences: 1

Context: ...al, Union  import numpy as np import torch import torch.distributed as dist from torch import nn from torch.utils.dat...

[View in documentation](trainer_pt_utils.py_docs.md)

### `torch.optim.lr_scheduler`

Occurrences: 2

Context: ....runtime as xr  if is_torch_available():     from torch.optim.lr_scheduler import LRScheduler   logger = logging.get_logger(...

[View in documentation](trainer_pt_utils.py_docs.md)

### `torch.utils.data`

Occurrences: 6

Context: ...rch.distributed as dist from torch import nn from torch.utils.data import Dataset, IterableDataset, RandomSampler, S...

[View in documentation](trainer_pt_utils.py_docs.md)

### `torch.utils.data.distributed`

Occurrences: 2

Context: ...set, IterableDataset, RandomSampler, Sampler from torch.utils.data.distributed import DistributedSampler  from .integrations.dee...

[View in documentation](trainer_pt_utils.py_docs.md)

### `torch_distributed_zero_first`

Occurrences: 1

Context: ...warn(w.message, w.category)   @contextmanager def torch_distributed_zero_first(local_rank: int):     """     Decorator to make a...

[View in documentation](trainer_pt_utils.py_docs.md)

### `torch_pad_and_concatenate`

Occurrences: 2

Context: ...tensor_or_array)     return tensor_or_array   def torch_pad_and_concatenate(tensor1, tensor2, padding_index=-100):     """Con...

[View in documentation](trainer_pt_utils.py_docs.md)

### `torch_xla`

Occurrences: 2

Context: ...stdout))  if is_torch_xla_available():     import torch_xla.runtime as xr  if is_torch_available():     from ...

[View in documentation](trainer_pt_utils.py_docs.md)

### `torch_xla.core.xla_model`

Occurrences: 1

Context: ...:     if is_torch_xla_available():         import torch_xla.core.xla_model as xm          if isinstance(tensors, (list, tupl...

[View in documentation](trainer_pt_utils.py_docs.md)

### `torch_xla.runtime`

Occurrences: 1

Context: ...stdout))  if is_torch_xla_available():     import torch_xla.runtime as xr  if is_torch_available():     from torch.op...

[View in documentation](trainer_pt_utils.py_docs.md)

### `total_batch_size`

Occurrences: 6

Context: ... self.process_index = process_index          self.total_batch_size = total_batch_size = batch_size * num_processes  ...

[View in documentation](trainer_pt_utils.py_docs.md)

### `total_flos`

Occurrences: 1

Context: ...s_copy[k] = _secs2timedelta(v)         elif k == "total_flos":             metrics_copy[k] = f"{int(v) >> 30}G...

[View in documentation](trainer_pt_utils.py_docs.md)

### `total_num_samples`

Occurrences: 6

Context: ...eil(len(dataset) / total_batch_size)         self.total_num_samples = num_batches * total_batch_size      def __iter_...

[View in documentation](trainer_pt_utils.py_docs.md)

### `total_size`

Occurrences: 5

Context: ...n(self.lengths) / self.num_replicas)         self.total_size = self.num_samples * self.num_replicas         se...

[View in documentation](trainer_pt_utils.py_docs.md)

### `train`

Occurrences: 10

Context: ..., float]`):             The metrics returned from train/evaluate/predict      Returns:         metrics (`...

[View in documentation](trainer_pt_utils.py_docs.md)

### `train__`

Occurrences: 1

Context: ...g the reports:**      - the first segment, e.g., `train__`, tells you which stage the metrics are for. Repo...

[View in documentation](trainer_pt_utils.py_docs.md)

### `train_mem_cpu_alloc_delta`

Occurrences: 1

Context: ...B     init_mem_gpu_peaked_delta  =        0MB     train_mem_cpu_alloc_delta  =     1345MB     train_mem_cpu_peaked_delta =   ...

[View in documentation](trainer_pt_utils.py_docs.md)

### `train_mem_cpu_peaked_delta`

Occurrences: 1

Context: ...B     train_mem_cpu_alloc_delta  =     1345MB     train_mem_cpu_peaked_delta =        0MB     train_mem_gpu_alloc_delta  =    ...

[View in documentation](trainer_pt_utils.py_docs.md)

### `train_mem_gpu_alloc_delta`

Occurrences: 1

Context: ...B     train_mem_cpu_peaked_delta =        0MB     train_mem_gpu_alloc_delta  =      693MB     train_mem_gpu_peaked_delta =   ...

[View in documentation](trainer_pt_utils.py_docs.md)

### `train_mem_gpu_peaked_delta`

Occurrences: 1

Context: ...B     train_mem_gpu_alloc_delta  =      693MB     train_mem_gpu_peaked_delta =        7MB     ```      **Understanding the rep...

[View in documentation](trainer_pt_utils.py_docs.md)

### `train_results`

Occurrences: 1

Context: ...ve metrics into a json file for that split, e.g. `train_results.json`.      Under distributed environment this is...

[View in documentation](trainer_pt_utils.py_docs.md)

### `trainable_only`

Occurrences: 3

Context: ..._to_json(path)   def get_model_param_count(model, trainable_only=False):     """     Calculate model's total param...

[View in documentation](trainer_pt_utils.py_docs.md)

### `trainer_pt_utils`

Occurrences: 2

Context: ...     generate your random numbers and call the [`~trainer_pt_utils.IterableDatasetShard.set_epoch`] method of this  ...

[View in documentation](trainer_pt_utils.py_docs.md)

### `trainer_state`

Occurrences: 1

Context: ...n      path = os.path.join(self.args.output_dir, "trainer_state.json")     self.state.save_to_json(path)   def ge...

[View in documentation](trainer_pt_utils.py_docs.md)

### `typing`

Occurrences: 1

Context: ...port chain from logging import StreamHandler from typing import Any, Optional, Union  import numpy as np i...

[View in documentation](trainer_pt_utils.py_docs.md)

### `use_configured_state`

Occurrences: 2

Context: ..._memory=True` in the `TrainingArguments`.         use_configured_state (`bool*, *optional*, defaults to `False`):       ...

[View in documentation](trainer_pt_utils.py_docs.md)

### `use_seedable_sampler`

Occurrences: 2

Context: ...ed equally among             all workers.         use_seedable_sampler (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](trainer_pt_utils.py_docs.md)

### `v_width`

Occurrences: 2

Context: ...= max(len(str(x)) for x in metrics_formatted)     v_width = max(len(str(x)) for x in metrics_formatted.valu...

[View in documentation](trainer_pt_utils.py_docs.md)

### `warnings`

Occurrences: 3

Context: ...import math import os import re import sys import warnings from collections.abc import Iterator, Mapping fro...

[View in documentation](trainer_pt_utils.py_docs.md)

### `will`

Occurrences: 36

Context: ...e`):             If set to `True`, each iteration will recursively concatenate a new object containing t...

[View in documentation](trainer_pt_utils.py_docs.md)

### `world_size`

Occurrences: 2

Context: ...h.utils.data.Dataset, batch_size: int):     if xr.world_size() <= 1:         return RandomSampler(dataset)    ...

[View in documentation](trainer_pt_utils.py_docs.md)

### `xla_model`

Occurrences: 1

Context: ...ch_xla_available():         import torch_xla.core.xla_model as xm          if isinstance(tensors, (list, tupl...

[View in documentation](trainer_pt_utils.py_docs.md)

### `your`

Occurrences: 7

Context: ... `[10, 11]`      <Tip warning={true}>          If your IterableDataset implements some randomization tha...

[View in documentation](trainer_pt_utils.py_docs.md)

### `zero_grad`

Occurrences: 1

Context: ...ensor], {"lr": kwargs.get("lr", 1e-03)})      def zero_grad(self, set_to_none: bool = True) -> None:         ...

[View in documentation](trainer_pt_utils.py_docs.md)

