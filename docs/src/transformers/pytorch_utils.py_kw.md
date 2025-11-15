# Keywords: pytorch_utils.py

**File**: `src/transformers/pytorch_utils.py`
**Keywords extracted**: 72

---

## Keyword Index

### `Callable`

Occurrences: 3

Context: ...tions  import inspect from collections.abc import Callable from functools import lru_cache, wraps  import to...

[View in documentation](pytorch_utils.py_docs.md)

### `Conv1D`

Occurrences: 2

Context: ...requires_grad = True     return new_layer   class Conv1D(nn.Module):     """     1D-convolutional layer as...

[View in documentation](pytorch_utils.py_docs.md)

### `DTensor`

Occurrences: 2

Context: ...5"):         from torch.distributed.tensor import DTensor          if isinstance(tensor, DTensor):         ...

[View in documentation](pytorch_utils.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2022 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](pytorch_utils.py_docs.md)

### `LayerNorm`

Occurrences: 1

Context: ...ling,     logging, )   ALL_LAYERNORM_LAYERS = [nn.LayerNorm]  logger = logging.get_logger(__name__)  is_torch...

[View in documentation](pytorch_utils.py_docs.md)

### `LongTensor`

Occurrences: 2

Context: ...prune_linear_layer(layer: nn.Linear, index: torch.LongTensor, dim: int = 0) -> nn.Linear:     """     Prune a ...

[View in documentation](pytorch_utils.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ... that calls the internal `_softmax_backward_data` PyTorch method and that adjusts the arguments according  ...

[View in documentation](pytorch_utils.py_docs.md)

### `ValueError`

Occurrences: 3

Context: ...ard_chunk_fn != len(input_tensors):         raise ValueError(             f"forward_chunk_fn expects {num_args...

[View in documentation](pytorch_utils.py_docs.md)

### `__future__`

Occurrences: 1

Context: ...issions and # limitations under the License. from __future__ import annotations  import inspect from collectio...

[View in documentation](pytorch_utils.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...): The number of input features.     """      def __init__(self, nf, nx):         super().__init__()        ...

[View in documentation](pytorch_utils.py_docs.md)

### `__repr__`

Occurrences: 1

Context: ...  nn.init.normal_(self.weight, std=0.02)      def __repr__(self) -> str:         return "Conv1D(nf={nf}, nx=...

[View in documentation](pytorch_utils.py_docs.md)

### `_softmax_backward_data`

Occurrences: 3

Context: ...:     """     A function that calls the internal `_softmax_backward_data` PyTorch method and that adjusts the arguments ac...

[View in documentation](pytorch_utils.py_docs.md)

### `accept_dev`

Occurrences: 9

Context: ...equal_than_2_8 = is_torch_greater_or_equal("2.8", accept_dev=True) is_torch_greater_or_equal_than_2_6 = is_tor...

[View in documentation](pytorch_utils.py_docs.md)

### `annotations`

Occurrences: 1

Context: ...tations under the License. from __future__ import annotations  import inspect from collections.abc import Calla...

[View in documentation](pytorch_utils.py_docs.md)

### `apply_chunking_to_forward`

Occurrences: 2

Context: ...      x = x.view(size_out)         return x   def apply_chunking_to_forward(     forward_fn: Callable[..., torch.Tensor],    ...

[View in documentation](pytorch_utils.py_docs.md)

### `chunk_dim`

Occurrences: 12

Context: ...able[..., torch.Tensor],     chunk_size: int,     chunk_dim: int,     *input_tensors, ) -> torch.Tensor:     ...

[View in documentation](pytorch_utils.py_docs.md)

### `chunk_size`

Occurrences: 8

Context: ...     forward_fn: Callable[..., torch.Tensor],     chunk_size: int,     chunk_dim: int,     *input_tensors, ) -...

[View in documentation](pytorch_utils.py_docs.md)

### `chunk_size_lm_head`

Occurrences: 1

Context: ...pply_chunking_to_forward(self.forward_chunk, self.chunk_size_lm_head, self.seq_len_dim, hidden_states)     ```"""     ...

[View in documentation](pytorch_utils.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ..._future__ import annotations  import inspect from collections.abc import Callable from functools import lru_cache, ...

[View in documentation](pytorch_utils.py_docs.md)

### `compile_compatible_method_lru_cache`

Occurrences: 1

Context: ...(elements, test_elements)   @wraps(lru_cache) def compile_compatible_method_lru_cache(*lru_args, **lru_kwargs):     """     LRU cache d...

[View in documentation](pytorch_utils.py_docs.md)

### `data_ptr`

Occurrences: 1

Context: ...     return tensor.device, local_tensor.storage().data_ptr(), tensor.nbytes      if tensor.device.type == "x...

[View in documentation](pytorch_utils.py_docs.md)

### `decorator`

Occurrences: 3

Context: ...e(*lru_args, **lru_kwargs):     """     LRU cache decorator from standard functools library, but with a worka...

[View in documentation](pytorch_utils.py_docs.md)

### `forward`

Occurrences: 6

Context: ...={nf}, nx={nx})".format(**self.__dict__)      def forward(self, x):         size_out = x.size()[:-1] + (sel...

[View in documentation](pytorch_utils.py_docs.md)

### `forward_chunk`

Occurrences: 3

Context: ... ```python     # rename the usual forward() fn to forward_chunk()     def forward_chunk(self, hidden_states):    ...

[View in documentation](pytorch_utils.py_docs.md)

### `forward_chunk_fn`

Occurrences: 1

Context: ...tensors):         raise ValueError(             f"forward_chunk_fn expects {num_args_in_forward_chunk_fn} arguments,...

[View in documentation](pytorch_utils.py_docs.md)

### `forward_fn`

Occurrences: 10

Context: ...    return x   def apply_chunking_to_forward(     forward_fn: Callable[..., torch.Tensor],     chunk_size: int...

[View in documentation](pytorch_utils.py_docs.md)

### `func_with_cache`

Occurrences: 2

Context: ...ethods.     """      def decorator(func):         func_with_cache = lru_cache(*lru_args, **lru_kwargs)(func)       ...

[View in documentation](pytorch_utils.py_docs.md)

### `functools`

Occurrences: 2

Context: ...inspect from collections.abc import Callable from functools import lru_cache, wraps  import torch from safete...

[View in documentation](pytorch_utils.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...YERNORM_LAYERS = [nn.LayerNorm]  logger = logging.get_logger(__name__)  is_torch_greater_or_equal_than_2_8 = i...

[View in documentation](pytorch_utils.py_docs.md)

### `grad_output`

Occurrences: 2

Context: ...s_available()   def softmax_backward_data(parent, grad_output, output):     """     A function that calls the i...

[View in documentation](pytorch_utils.py_docs.md)

### `hidden_states`

Occurrences: 6

Context: ...fn to forward_chunk()     def forward_chunk(self, hidden_states):         hidden_states = self.decoder(hidden_sta...

[View in documentation](pytorch_utils.py_docs.md)

### `id_tensor_storage`

Occurrences: 1

Context: ...torch.meshgrid(*tensors, indexing=indexing)   def id_tensor_storage(tensor: torch.Tensor) -> tuple[torch.device, int,...

[View in documentation](pytorch_utils.py_docs.md)

### `index_select`

Occurrences: 1

Context: ...ndex.to(layer.weight.device)     W = layer.weight.index_select(dim, index).detach().clone()     if layer.bias is...

[View in documentation](pytorch_utils.py_docs.md)

### `input_tensor`

Occurrences: 5

Context: ...e = input_tensors[0].shape[chunk_dim]         for input_tensor in input_tensors:             if input_tensor.sha...

[View in documentation](pytorch_utils.py_docs.md)

### `input_tensors`

Occurrences: 17

Context: ...r],     chunk_size: int,     chunk_dim: int,     *input_tensors, ) -> torch.Tensor:     """     This function chu...

[View in documentation](pytorch_utils.py_docs.md)

### `input_tensors_chunk`

Occurrences: 2

Context: ...y tuple         output_chunks = tuple(forward_fn(*input_tensors_chunk) for input_tensors_chunk in zip(*input_tensors_ch...

[View in documentation](pytorch_utils.py_docs.md)

### `input_tensors_chunks`

Occurrences: 2

Context: ...         # chunk input tensor into tuples         input_tensors_chunks = tuple(input_tensor.chunk(num_chunks, dim=chunk_...

[View in documentation](pytorch_utils.py_docs.md)

### `inspect`

Occurrences: 3

Context: ...cense. from __future__ import annotations  import inspect from collections.abc import Callable from functoo...

[View in documentation](pytorch_utils.py_docs.md)

### `is_available`

Occurrences: 1

Context: ... _torch_distributed_available = torch.distributed.is_available()   def softmax_backward_data(parent, grad_output...

[View in documentation](pytorch_utils.py_docs.md)

### `is_torch_greater_or_equal`

Occurrences: 11

Context: ...ze from torch import nn  from .utils import (     is_torch_greater_or_equal,     is_torch_xla_available,     is_torchdynamo_c...

[View in documentation](pytorch_utils.py_docs.md)

### `is_torch_xla_available`

Occurrences: 2

Context: ...utils import (     is_torch_greater_or_equal,     is_torch_xla_available,     is_torchdynamo_compiling,     logging, )   A...

[View in documentation](pytorch_utils.py_docs.md)

### `is_torchdynamo_compiling`

Occurrences: 2

Context: ...greater_or_equal,     is_torch_xla_available,     is_torchdynamo_compiling,     logging, )   ALL_LAYERNORM_LAYERS = [nn.Laye...

[View in documentation](pytorch_utils.py_docs.md)

### `isin_mps_friendly`

Occurrences: 1

Context: ...sor.device, unique_id, storage_size(tensor)   def isin_mps_friendly(elements: torch.Tensor, test_elements: torch.Tens...

[View in documentation](pytorch_utils.py_docs.md)

### `local_tensor`

Occurrences: 2

Context: ...      if isinstance(tensor, DTensor):             local_tensor = tensor.to_local()             return tensor.dev...

[View in documentation](pytorch_utils.py_docs.md)

### `lru_args`

Occurrences: 2

Context: ...u_cache) def compile_compatible_method_lru_cache(*lru_args, **lru_kwargs):     """     LRU cache decorator f...

[View in documentation](pytorch_utils.py_docs.md)

### `lru_cache`

Occurrences: 3

Context: ...ections.abc import Callable from functools import lru_cache, wraps  import torch from safetensors.torch impor...

[View in documentation](pytorch_utils.py_docs.md)

### `lru_kwargs`

Occurrences: 2

Context: ... compile_compatible_method_lru_cache(*lru_args, **lru_kwargs):     """     LRU cache decorator from standard f...

[View in documentation](pytorch_utils.py_docs.md)

### `meshgrid`

Occurrences: 4

Context: ...dim)      return forward_fn(*input_tensors)   def meshgrid(*tensors: torch.Tensor | list[torch.Tensor], inde...

[View in documentation](pytorch_utils.py_docs.md)

### `methods`

Occurrences: 1

Context: ...hdynamo is compiling. Expected to work with class methods.     """      def decorator(func):         func_w...

[View in documentation](pytorch_utils.py_docs.md)

### `new_layer`

Occurrences: 8

Context: ...weight.size())     new_size[dim] = len(index)     new_layer = nn.Linear(new_size[1], new_size[0], bias=layer....

[View in documentation](pytorch_utils.py_docs.md)

### `new_size`

Occurrences: 4

Context: ...       b = layer.bias[index].detach().clone()     new_size = list(layer.weight.size())     new_size[dim] = l...

[View in documentation](pytorch_utils.py_docs.md)

### `num_args_in_forward_chunk_fn`

Occurrences: 3

Context: ...hod -> no problem with backward compatibility     num_args_in_forward_chunk_fn = len(inspect.signature(forward_fn).parameters)  ...

[View in documentation](pytorch_utils.py_docs.md)

### `num_chunks`

Occurrences: 3

Context: ...             The chunk size of a chunked tensor: `num_chunks = len(input_tensors[0]) / chunk_size`.         ch...

[View in documentation](pytorch_utils.py_docs.md)

### `output_chunks`

Occurrences: 2

Context: ...        # apply forward fn to every tuple         output_chunks = tuple(forward_fn(*input_tensors_chunk) for inpu...

[View in documentation](pytorch_utils.py_docs.md)

### `prune_linear_layer`

Occurrences: 1

Context: ...d_output, output, parent.dim, output.dtype)   def prune_linear_layer(layer: nn.Linear, index: torch.LongTensor, dim: i...

[View in documentation](pytorch_utils.py_docs.md)

### `requires_grad`

Occurrences: 5

Context: ...nn.Linear`: The pruned layer as a new layer with `requires_grad=True`.     """     index = index.to(layer.weight....

[View in documentation](pytorch_utils.py_docs.md)

### `safetensors.torch`

Occurrences: 1

Context: ...ctools import lru_cache, wraps  import torch from safetensors.torch import storage_ptr, storage_size from torch impor...

[View in documentation](pytorch_utils.py_docs.md)

### `seq_len_dim`

Occurrences: 1

Context: ...self.forward_chunk, self.chunk_size_lm_head, self.seq_len_dim, hidden_states)     ```"""      assert len(input_...

[View in documentation](pytorch_utils.py_docs.md)

### `size_out`

Occurrences: 2

Context: ...self.__dict__)      def forward(self, x):         size_out = x.size()[:-1] + (self.nf,)         x = torch.ad...

[View in documentation](pytorch_utils.py_docs.md)

### `softmax_backward_data`

Occurrences: 1

Context: ...vailable = torch.distributed.is_available()   def softmax_backward_data(parent, grad_output, output):     """     A funct...

[View in documentation](pytorch_utils.py_docs.md)

### `standard`

Occurrences: 1

Context: ...lru_kwargs):     """     LRU cache decorator from standard functools library, but with a workaround to disab...

[View in documentation](pytorch_utils.py_docs.md)

### `storage_ptr`

Occurrences: 2

Context: ...wraps  import torch from safetensors.torch import storage_ptr, storage_size from torch import nn  from .utils i...

[View in documentation](pytorch_utils.py_docs.md)

### `storage_size`

Occurrences: 2

Context: ... torch from safetensors.torch import storage_ptr, storage_size from torch import nn  from .utils import (     is...

[View in documentation](pytorch_utils.py_docs.md)

### `tensor_shape`

Occurrences: 3

Context: ... given"         )      if chunk_size > 0:         tensor_shape = input_tensors[0].shape[chunk_dim]         for i...

[View in documentation](pytorch_utils.py_docs.md)

### `test_elements`

Occurrences: 11

Context: ...)   def isin_mps_friendly(elements: torch.Tensor, test_elements: torch.Tensor | int) -> torch.Tensor:     """    ...

[View in documentation](pytorch_utils.py_docs.md)

### `to_local`

Occurrences: 1

Context: ...nsor, DTensor):             local_tensor = tensor.to_local()             return tensor.device, local_tensor....

[View in documentation](pytorch_utils.py_docs.md)

### `torch`

Occurrences: 39

Context: ...le from functools import lru_cache, wraps  import torch from safetensors.torch import storage_ptr, storag...

[View in documentation](pytorch_utils.py_docs.md)

### `torch.distributed.tensor`

Occurrences: 1

Context: ...nd is_torch_greater_or_equal("2.5"):         from torch.distributed.tensor import DTensor          if isinstance(tensor, DTe...

[View in documentation](pytorch_utils.py_docs.md)

### `torch_xla`

Occurrences: 3

Context: ... # this is a XLA tensor, it must be created using torch_xla's         # device. So the following import is sa...

[View in documentation](pytorch_utils.py_docs.md)

### `unique_id`

Occurrences: 3

Context: ...import is safe:         import torch_xla          unique_id = torch_xla._XLAC._xla_get_tensor_id(tensor)     ...

[View in documentation](pytorch_utils.py_docs.md)

### `wrapper`

Occurrences: 2

Context: ...u_kwargs)(func)          @wraps(func)         def wrapper(*args, **kwargs):             if is_torchdynamo_c...

[View in documentation](pytorch_utils.py_docs.md)

