# Keywords: chunk_utils.py

**File**: `src/transformers/models/esm/openfold_utils/chunk_utils.py`
**Keywords extracted**: 66

---

## Keyword Index

### `AlQuraishi`

Occurrences: 1

Context: ...# Copyright 2021 AlQuraishi Laboratory # # Licensed under the Apache License,...

[View in documentation](chunk_utils.py_docs.md)

### `Callable`

Occurrences: 4

Context: ...t logging import math from collections.abc import Callable, Iterable, Sequence from functools import partial...

[View in documentation](chunk_utils.py_docs.md)

### `ChunkSizeTuner`

Occurrences: 1

Context: ...dims + t.shape[1:]), out)      return out   class ChunkSizeTuner:     def __init__(         self,         # Heuris...

[View in documentation](chunk_utils.py_docs.md)

### `RuntimeError`

Occurrences: 1

Context: ...e)                 return True             except RuntimeError:                 return False          min_viable...

[View in documentation](chunk_utils.py_docs.md)

### `TypeError`

Occurrences: 2

Context: ...shapes.append(tree.shape)     else:         raise TypeError("Not supported")      return shapes   @torch.jit....

[View in documentation](chunk_utils.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...  """     if not (len(inputs) > 0):         raise ValueError("Must provide at least one input")      initial_d...

[View in documentation](chunk_utils.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...)      return out   class ChunkSizeTuner:     def __init__(         self,         # Heuristically, runtimes ...

[View in documentation](chunk_utils.py_docs.md)

### `_chunk_slice`

Occurrences: 2

Context: ...wer())      return slices   @torch.jit.ignore def _chunk_slice(t: torch.Tensor, flat_start: int, flat_end: int, ...

[View in documentation](chunk_utils.py_docs.md)

### `_compare_arg_caches`

Occurrences: 4

Context: ... candidates[min_viable_chunk_size_index]      def _compare_arg_caches(self, ac1: Iterable, ac2: Iterable) -> bool:     ...

[View in documentation](chunk_utils.py_docs.md)

### `_determine_favorable_chunk_size`

Occurrences: 2

Context: ....cached_arg_data: Optional[tuple] = None      def _determine_favorable_chunk_size(self, fn: Callable, args: tuple, min_chunk_size: ...

[View in documentation](chunk_utils.py_docs.md)

### `_fetch_dims`

Occurrences: 4

Context: ...nsor_utils import tensor_tree_map, tree_map   def _fetch_dims(tree: Union[dict, list, tuple, torch.Tensor]) -> ...

[View in documentation](chunk_utils.py_docs.md)

### `_flat_idx_to_idx`

Occurrences: 3

Context: ...rted")      return shapes   @torch.jit.ignore def _flat_idx_to_idx(flat_idx: int, dims: tuple[int, ...]) -> tuple[in...

[View in documentation](chunk_utils.py_docs.md)

### `_get_minimal_slice_set`

Occurrences: 5

Context: ...turn tuple(reversed(idx))   @torch.jit.ignore def _get_minimal_slice_set(     start: Sequence[int],     end: Sequence[int]...

[View in documentation](chunk_utils.py_docs.md)

### `_prep_inputs`

Occurrences: 2

Context: ...uple(max(s) for s in zip(*initial_dims))      def _prep_inputs(t: torch.Tensor) -> torch.Tensor:         if not ...

[View in documentation](chunk_utils.py_docs.md)

### `_select_chunk`

Occurrences: 2

Context: ...ize + (flat_batch_dim % chunk_size != 0)      def _select_chunk(t: torch.Tensor) -> torch.Tensor:         return ...

[View in documentation](chunk_utils.py_docs.md)

### `arg_data`

Occurrences: 4

Context: ...,     ) -> int:         consistent = True         arg_data: tuple = tree_map(lambda a: a.shape if isinstance...

[View in documentation](chunk_utils.py_docs.md)

### `assign`

Occurrences: 3

Context: ... isinstance(output_chunk, dict):              def assign(d1: dict, d2: dict) -> None:                 for ...

[View in documentation](chunk_utils.py_docs.md)

### `batch_dims`

Occurrences: 4

Context: ...d - flat_start), the chunk     size.     """      batch_dims = t.shape[:no_batch_dims]     start_idx = list(_f...

[View in documentation](chunk_utils.py_docs.md)

### `cached_arg_data`

Occurrences: 5

Context: ...hed_chunk_size: Optional[int] = None         self.cached_arg_data: Optional[tuple] = None      def _determine_favor...

[View in documentation](chunk_utils.py_docs.md)

### `cached_chunk_size`

Occurrences: 4

Context: ...self.max_chunk_size = max_chunk_size         self.cached_chunk_size: Optional[int] = None         self.cached_arg_dat...

[View in documentation](chunk_utils.py_docs.md)

### `chunk_layer`

Occurrences: 1

Context: ...[no_batch_dims:]) for s in sliced_tensors])   def chunk_layer(     layer: Callable,     inputs: dict[str, Any],...

[View in documentation](chunk_utils.py_docs.md)

### `chunk_size`

Occurrences: 16

Context: ... layer: Callable,     inputs: dict[str, Any],     chunk_size: int,     no_batch_dims: int,     low_mem: bool =...

[View in documentation](chunk_utils.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...nder the License. import logging import math from collections.abc import Callable, Iterable, Sequence from functool...

[View in documentation](chunk_utils.py_docs.md)

### `divergence_idx`

Occurrences: 29

Context: ...   path: tuple[slice, ...] = tuple(path_list)     divergence_idx = len(path)      # start == end, and we're done  ...

[View in documentation](chunk_utils.py_docs.md)

### `end_edges`

Occurrences: 13

Context: ...start_edges: Optional[Sequence[bool]] = None,     end_edges: Optional[Sequence[bool]] = None, ) -> list[tuple...

[View in documentation](chunk_utils.py_docs.md)

### `end_idx`

Occurrences: 2

Context: ...s))     # _get_minimal_slice_set is inclusive     end_idx = list(_flat_idx_to_idx(flat_end - 1, batch_dims)...

[View in documentation](chunk_utils.py_docs.md)

### `flat_batch_dim`

Occurrences: 6

Context: ...[-1] + list(t.shape[no_batch_dims:])), _out)      flat_batch_dim = 1     for d in orig_batch_dims:         flat_ba...

[View in documentation](chunk_utils.py_docs.md)

### `flat_end`

Occurrences: 5

Context: ...ef _chunk_slice(t: torch.Tensor, flat_start: int, flat_end: int, no_batch_dims: int) -> torch.Tensor:     ""...

[View in documentation](chunk_utils.py_docs.md)

### `flat_idx`

Occurrences: 4

Context: ...n shapes   @torch.jit.ignore def _flat_idx_to_idx(flat_idx: int, dims: tuple[int, ...]) -> tuple[int, ...]: ...

[View in documentation](chunk_utils.py_docs.md)

### `flat_start`

Occurrences: 5

Context: ...orch.jit.ignore def _chunk_slice(t: torch.Tensor, flat_start: int, flat_end: int, no_batch_dims: int) -> torch...

[View in documentation](chunk_utils.py_docs.md)

### `functools`

Occurrences: 1

Context: ...ions.abc import Callable, Iterable, Sequence from functools import partial from typing import Any, Optional, ...

[View in documentation](chunk_utils.py_docs.md)

### `initial_dims`

Occurrences: 2

Context: ...alueError("Must provide at least one input")      initial_dims = [shape[:no_batch_dims] for shape in _fetch_dims...

[View in documentation](chunk_utils.py_docs.md)

### `logging`

Occurrences: 2

Context: ...sions and # limitations under the License. import logging import math from collections.abc import Callable,...

[View in documentation](chunk_utils.py_docs.md)

### `low_mem`

Occurrences: 4

Context: ...     chunk_size: int,     no_batch_dims: int,     low_mem: bool = False,     _out: Any = None,     _add_int...

[View in documentation](chunk_utils.py_docs.md)

### `lower`

Occurrences: 3

Context: ...nce_idx + 1 :]],             )         )      def lower() -> tuple[tuple[slice, ...], ...]:         asser...

[View in documentation](chunk_utils.py_docs.md)

### `math`

Occurrences: 2

Context: ...itations under the License. import logging import math from collections.abc import Callable, Iterable, S...

[View in documentation](chunk_utils.py_docs.md)

### `max_chunk_size`

Occurrences: 5

Context: ...n this on all GPUs I've run the model on.         max_chunk_size: int = 512,     ):         self.max_chunk_size = ...

[View in documentation](chunk_utils.py_docs.md)

### `middle_ground`

Occurrences: 2

Context: ...     else:         slices.extend(upper())         middle_ground = end[divergence_idx] - start[divergence_idx]    ...

[View in documentation](chunk_utils.py_docs.md)

### `min_chunk_size`

Occurrences: 7

Context: ...rable_chunk_size(self, fn: Callable, args: tuple, min_chunk_size: int) -> int:         logging.info("Tuning chunk ...

[View in documentation](chunk_utils.py_docs.md)

### `min_viable_chunk_size_index`

Occurrences: 5

Context: ...ntimeError:                 return False          min_viable_chunk_size_index = 0         i = len(candidates) - 1         while...

[View in documentation](chunk_utils.py_docs.md)

### `new_zeros`

Occurrences: 1

Context: ...ne:             out = tensor_tree_map(lambda t: t.new_zeros((flat_batch_dim,) + t.shape[1:]), output_chunk)  ...

[View in documentation](chunk_utils.py_docs.md)

### `no_batch_dims`

Occurrences: 14

Context: ...(t: torch.Tensor, flat_start: int, flat_end: int, no_batch_dims: int) -> torch.Tensor:     """     Equivalent to ...

[View in documentation](chunk_utils.py_docs.md)

### `no_chunks`

Occurrences: 2

Context: ...orig_batch_dims:         flat_batch_dim *= d      no_chunks = flat_batch_dim // chunk_size + (flat_batch_dim ...

[View in documentation](chunk_utils.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...bool:             try:                 with torch.no_grad():                     fn(*args, chunk_size=chunk...

[View in documentation](chunk_utils.py_docs.md)

### `orig_batch_dims`

Occurrences: 6

Context: ...batch_dims] for shape in _fetch_dims(inputs)]     orig_batch_dims = tuple(max(s) for s in zip(*initial_dims))      ...

[View in documentation](chunk_utils.py_docs.md)

### `output_chunk`

Occurrences: 9

Context: ...ts)          # Run the layer on the chunk         output_chunk = layer(**chunks)          # Allocate space for t...

[View in documentation](chunk_utils.py_docs.md)

### `partial`

Occurrences: 2

Context: ...allable, Iterable, Sequence from functools import partial from typing import Any, Optional, Union  import t...

[View in documentation](chunk_utils.py_docs.md)

### `path_list`

Occurrences: 3

Context: ...,)]      slices: list[tuple[slice, ...]] = []     path_list: list[slice] = []      # Dimensions common to sta...

[View in documentation](chunk_utils.py_docs.md)

### `prepped_inputs`

Occurrences: 2

Context: ... + t.shape[no_batch_dims:])         return t      prepped_inputs: dict[str, Any] = tensor_tree_map(_prep_inputs, i...

[View in documentation](chunk_utils.py_docs.md)

### `prepped_outputs`

Occurrences: 3

Context: ... Any] = tensor_tree_map(_prep_inputs, inputs)     prepped_outputs = None     if _out is not None:         prepped_o...

[View in documentation](chunk_utils.py_docs.md)

### `reduce_edge_list`

Occurrences: 3

Context: ...# corresponding tensor, modeled as a tree     def reduce_edge_list(l: list[bool]) -> None:         tally = True     ...

[View in documentation](chunk_utils.py_docs.md)

### `representative_fn`

Occurrences: 2

Context: ...t      def tune_chunk_size(         self,         representative_fn: Callable,         args: tuple,         min_chunk...

[View in documentation](chunk_utils.py_docs.md)

### `reversed_idx`

Occurrences: 3

Context: ... True         for i in range(len(l)):             reversed_idx = -1 * (i + 1)             l[reversed_idx] &= tal...

[View in documentation](chunk_utils.py_docs.md)

### `select_chunk`

Occurrences: 3

Context: ...unk the input         if not low_mem:             select_chunk = _select_chunk         else:             select_...

[View in documentation](chunk_utils.py_docs.md)

### `sliced_tensors`

Occurrences: 2

Context: ...,         end_idx,         batch_dims,     )      sliced_tensors = [t[s] for s in slices]      return torch.cat([s...

[View in documentation](chunk_utils.py_docs.md)

### `start_edges`

Occurrences: 13

Context: ... end: Sequence[int],     dims: Sequence[int],     start_edges: Optional[Sequence[bool]] = None,     end_edges: ...

[View in documentation](chunk_utils.py_docs.md)

### `start_idx`

Occurrences: 2

Context: ..."""      batch_dims = t.shape[:no_batch_dims]     start_idx = list(_flat_idx_to_idx(flat_start, batch_dims)) ...

[View in documentation](chunk_utils.py_docs.md)

### `tensor_tree_map`

Occurrences: 6

Context: ...l, Union  import torch  from .tensor_utils import tensor_tree_map, tree_map   def _fetch_dims(tree: Union[dict, lis...

[View in documentation](chunk_utils.py_docs.md)

### `tensor_utils`

Occurrences: 1

Context: ... import Any, Optional, Union  import torch  from .tensor_utils import tensor_tree_map, tree_map   def _fetch_dim...

[View in documentation](chunk_utils.py_docs.md)

### `test_chunk_size`

Occurrences: 2

Context: ...ndidates         candidates[-1] += 4          def test_chunk_size(chunk_size: int) -> bool:             try:       ...

[View in documentation](chunk_utils.py_docs.md)

### `torch`

Occurrences: 17

Context: ...l from typing import Any, Optional, Union  import torch  from .tensor_utils import tensor_tree_map, tree_...

[View in documentation](chunk_utils.py_docs.md)

### `tree_map`

Occurrences: 2

Context: ...torch  from .tensor_utils import tensor_tree_map, tree_map   def _fetch_dims(tree: Union[dict, list, tuple, ...

[View in documentation](chunk_utils.py_docs.md)

### `tune_chunk_size`

Occurrences: 1

Context: ...t &= a1 == a2          return consistent      def tune_chunk_size(         self,         representative_fn: Callabl...

[View in documentation](chunk_utils.py_docs.md)

### `typing`

Occurrences: 1

Context: ...able, Sequence from functools import partial from typing import Any, Optional, Union  import torch  from ....

[View in documentation](chunk_utils.py_docs.md)

### `upper`

Occurrences: 3

Context: ..._idx == len(dims):         return [path]      def upper() -> tuple[tuple[slice, ...], ...]:         asser...

[View in documentation](chunk_utils.py_docs.md)

