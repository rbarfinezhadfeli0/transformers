# Keywords: tensor_utils.py

**File**: `src/transformers/models/esm/openfold_utils/tensor_utils.py`
**Keywords extracted**: 36

---

## Keyword Index

### `AlQuraishi`

Occurrences: 1

Context: ...# Copyright 2021 AlQuraishi Laboratory # Copyright 2021 DeepMind Technologies...

[View in documentation](tensor_utils.py_docs.md)

### `Callable`

Occurrences: 7

Context: ...s under the License.  from collections.abc import Callable from functools import partial from typing import ...

[View in documentation](tensor_utils.py_docs.md)

### `DeepMind`

Occurrences: 1

Context: ...right 2021 AlQuraishi Laboratory # Copyright 2021 DeepMind Technologies Limited # # Licensed under the Apach...

[View in documentation](tensor_utils.py_docs.md)

### `TypeError`

Occurrences: 1

Context: ...    else:         print(type(tree))         raise TypeError("Not supported")   tensor_tree_map = partial(tree...

[View in documentation](tensor_utils.py_docs.md)

### `TypeVar`

Occurrences: 2

Context: ... functools import partial from typing import Any, TypeVar, Union, overload  import torch import torch.nn as...

[View in documentation](tensor_utils.py_docs.md)

### `all_v`

Occurrences: 3

Context: ..._dict = {}     for k, v in first.items():         all_v = [d[k] for d in dicts]         if isinstance(v, ...

[View in documentation](tensor_utils.py_docs.md)

### `batched_gather`

Occurrences: 1

Context: ...ne_hot(am, num_classes=len(v_bins)).float()   def batched_gather(data: torch.Tensor, inds: torch.Tensor, dim: int ...

[View in documentation](tensor_utils.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...ssions and # limitations under the License.  from collections.abc import Callable from functools import partial fro...

[View in documentation](tensor_utils.py_docs.md)

### `dict_map`

Occurrences: 3

Context: ...turn data[tuple(ranges)]   T = TypeVar("T")   def dict_map(     fn: Callable[[T], Any], dic: dict[Any, Union...

[View in documentation](tensor_utils.py_docs.md)

### `dict_multimap`

Occurrences: 2

Context: ...  return torch.bucketize(dists, boundaries)   def dict_multimap(fn: Callable[[list], Any], dicts: list[dict]) -> ...

[View in documentation](tensor_utils.py_docs.md)

### `first_inds`

Occurrences: 2

Context: ...torch.Tensor:     zero_index = -1 * len(inds)     first_inds = list(range(len(tensor.shape[:zero_index])))    ...

[View in documentation](tensor_utils.py_docs.md)

### `flatten_final_dims`

Occurrences: 1

Context: ...irst_inds + [zero_index + i for i in inds])   def flatten_final_dims(t: torch.Tensor, no_dims: int) -> torch.Tensor:  ...

[View in documentation](tensor_utils.py_docs.md)

### `functools`

Occurrences: 1

Context: ...cense.  from collections.abc import Callable from functools import partial from typing import Any, TypeVar, U...

[View in documentation](tensor_utils.py_docs.md)

### `leaf_type`

Occurrences: 13

Context: ...ny], dic: dict[Any, Union[dict, list, tuple, T]], leaf_type: type[T] ) -> dict[Any, Union[dict, list, tuple, ...

[View in documentation](tensor_utils.py_docs.md)

### `masked_mean`

Occurrences: 1

Context: ...eturn t.reshape(t.shape[:-no_dims] + (-1,))   def masked_mean(mask: torch.Tensor, value: torch.Tensor, dim: int...

[View in documentation](tensor_utils.py_docs.md)

### `max_bin`

Occurrences: 2

Context: ...rch.Tensor, min_bin: torch.types.Number = 2.3125, max_bin: torch.types.Number = 21.6875, no_bins: int = 64 ...

[View in documentation](tensor_utils.py_docs.md)

### `min_bin`

Occurrences: 2

Context: ...))   def pts_to_distogram(     pts: torch.Tensor, min_bin: torch.types.Number = 2.3125, max_bin: torch.type...

[View in documentation](tensor_utils.py_docs.md)

### `new_dict`

Occurrences: 8

Context: ...ts: list[dict]) -> dict:     first = dicts[0]     new_dict = {}     for k, v in first.items():         all_v...

[View in documentation](tensor_utils.py_docs.md)

### `no_batch_dims`

Occurrences: 4

Context: ...: torch.Tensor, inds: torch.Tensor, dim: int = 0, no_batch_dims: int = 0) -> torch.Tensor:     ranges: list[Union...

[View in documentation](tensor_utils.py_docs.md)

### `no_bins`

Occurrences: 2

Context: ... = 2.3125, max_bin: torch.types.Number = 21.6875, no_bins: int = 64 ) -> torch.Tensor:     boundaries = tor...

[View in documentation](tensor_utils.py_docs.md)

### `no_dims`

Occurrences: 2

Context: ... inds])   def flatten_final_dims(t: torch.Tensor, no_dims: int) -> torch.Tensor:     return t.reshape(t.sha...

[View in documentation](tensor_utils.py_docs.md)

### `num_classes`

Occurrences: 1

Context: ...fs), dim=-1)     return nn.functional.one_hot(am, num_classes=len(v_bins)).float()   def batched_gather(data: t...

[View in documentation](tensor_utils.py_docs.md)

### `one_hot`

Occurrences: 2

Context: ...ew_dict[k] = fn(all_v)      return new_dict   def one_hot(x: torch.Tensor, v_bins: torch.Tensor) -> torch.T...

[View in documentation](tensor_utils.py_docs.md)

### `partial`

Occurrences: 2

Context: ...ections.abc import Callable from functools import partial from typing import Any, TypeVar, Union, overload ...

[View in documentation](tensor_utils.py_docs.md)

### `permute_final_dims`

Occurrences: 1

Context: ...2     else:         m1 += m2      return m1   def permute_final_dims(tensor: torch.Tensor, inds: list[int]) -> torch.T...

[View in documentation](tensor_utils.py_docs.md)

### `pts_to_distogram`

Occurrences: 1

Context: ...dim=dim) / (eps + torch.sum(mask, dim=dim))   def pts_to_distogram(     pts: torch.Tensor, min_bin: torch.types.Numb...

[View in documentation](tensor_utils.py_docs.md)

### `remaining_dims`

Occurrences: 3

Context: ....shape) - i - 1))))         ranges.append(r)      remaining_dims: list[Union[slice, torch.Tensor]] = [slice(None) ...

[View in documentation](tensor_utils.py_docs.md)

### `reshaped_bins`

Occurrences: 2

Context: ...ensor, v_bins: torch.Tensor) -> torch.Tensor:     reshaped_bins = v_bins.view(((1,) * len(x.shape)) + (len(v_bins...

[View in documentation](tensor_utils.py_docs.md)

### `tensor_tree_map`

Occurrences: 1

Context: ...tree))         raise TypeError("Not supported")   tensor_tree_map = partial(tree_map, leaf_type=torch.Tensor) ...

[View in documentation](tensor_utils.py_docs.md)

### `torch`

Occurrences: 35

Context: ...ping import Any, TypeVar, Union, overload  import torch import torch.nn as nn import torch.types   def ad...

[View in documentation](tensor_utils.py_docs.md)

### `torch.nn`

Occurrences: 1

Context: ...ny, TypeVar, Union, overload  import torch import torch.nn as nn import torch.types   def add(m1: torch.Tens...

[View in documentation](tensor_utils.py_docs.md)

### `torch.types`

Occurrences: 3

Context: ...erload  import torch import torch.nn as nn import torch.types   def add(m1: torch.Tensor, m2: torch.Tensor, inp...

[View in documentation](tensor_utils.py_docs.md)

### `tree_map`

Occurrences: 9

Context: ...eaf_type)         else:             new_dict[k] = tree_map(fn, v, leaf_type)      return new_dict   @overloa...

[View in documentation](tensor_utils.py_docs.md)

### `typing`

Occurrences: 1

Context: ...mport Callable from functools import partial from typing import Any, TypeVar, Union, overload  import torc...

[View in documentation](tensor_utils.py_docs.md)

### `v_bins`

Occurrences: 4

Context: ...   return new_dict   def one_hot(x: torch.Tensor, v_bins: torch.Tensor) -> torch.Tensor:     reshaped_bins...

[View in documentation](tensor_utils.py_docs.md)

### `zero_index`

Occurrences: 3

Context: ...rch.Tensor, inds: list[int]) -> torch.Tensor:     zero_index = -1 * len(inds)     first_inds = list(range(len(...

[View in documentation](tensor_utils.py_docs.md)

