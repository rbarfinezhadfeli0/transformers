# Keywords: activations.py

**File**: `src/transformers/activations.py`
**Keywords extracted**: 72

---

## Keyword Index

### `AccurateGELUActivation`

Occurrences: 2

Context: ...n torch.clip(gelu(x), self.min, self.max)   class AccurateGELUActivation(nn.Module):     """     Applies GELU approximatio...

[View in documentation](activations.py_docs.md)

### `ClassInstantier`

Occurrences: 2

Context: ...uare(relu_applied)         return squared   class ClassInstantier(OrderedDict):     def __getitem__(self, key):    ...

[View in documentation](activations.py_docs.md)

### `ClippedGELUActivation`

Occurrences: 2

Context: ...turn input * torch.sigmoid(1.702 * input)   class ClippedGELUActivation(nn.Module):     """     Clip the range of possibl...

[View in documentation](activations.py_docs.md)

### `FastGELUActivation`

Occurrences: 2

Context: ...   @use_kernel_forward_from_hub("FastGELU") class FastGELUActivation(nn.Module):     """     Applies GELU approximatio...

[View in documentation](activations.py_docs.md)

### `GELUActivation`

Occurrences: 3

Context: ...))))   @use_kernel_forward_from_hub("GeLU") class GELUActivation(nn.Module):     """     Original Implementation o...

[View in documentation](activations.py_docs.md)

### `GELUTanh`

Occurrences: 4

Context: ...   @use_kernel_forward_from_hub("GeluTanh") class GELUTanh(nn.Module):     """     A fast C implementation o...

[View in documentation](activations.py_docs.md)

### `GeluTanh`

Occurrences: 1

Context: ..._logger(__name__)   @use_kernel_forward_from_hub("GeluTanh") class GELUTanh(nn.Module):     """     A fast C...

[View in documentation](activations.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2020 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](activations.py_docs.md)

### `KeyError`

Occurrences: 1

Context: ...ACT2FN[activation_string]     else:         raise KeyError(f"function {activation_string} not found in ACT2F...

[View in documentation](activations.py_docs.md)

### `LaplaceActivation`

Occurrences: 2

Context: ...: Tensor) -> Tensor:         return input   class LaplaceActivation(nn.Module):     """     Applies elementwise activ...

[View in documentation](activations.py_docs.md)

### `LinearActivation`

Occurrences: 2

Context: ...-> Tensor:         return self.act(input)   class LinearActivation(nn.Module):     """     Applies the linear activa...

[View in documentation](activations.py_docs.md)

### `MishActivation`

Occurrences: 2

Context: ...input + 0.044715 * torch.pow(input, 3))))   class MishActivation(nn.Module):     """     See Mish: A Self-Regulari...

[View in documentation](activations.py_docs.md)

### `NewGELUActivation`

Occurrences: 2

Context: ...h   @use_kernel_forward_from_hub("NewGELU") class NewGELUActivation(nn.Module):     """     Implementation of the GEL...

[View in documentation](activations.py_docs.md)

### `OrderedDict`

Occurrences: 2

Context: ...ort functools import math from collections import OrderedDict  import torch from torch import Tensor, nn  from ...

[View in documentation](activations.py_docs.md)

### `QuickGELUActivation`

Occurrences: 2

Context: ...  @use_kernel_forward_from_hub("QuickGELU") class QuickGELUActivation(nn.Module):     """     Applies GELU approximatio...

[View in documentation](activations.py_docs.md)

### `ReLUSquaredActivation`

Occurrences: 2

Context: ...    return 0.5 * (1.0 + torch.erf(input))   class ReLUSquaredActivation(nn.Module):     """     Applies the relu^2 activa...

[View in documentation](activations.py_docs.md)

### `SiLUActivation`

Occurrences: 2

Context: ...put)   @use_kernel_forward_from_hub("SiLU") class SiLUActivation(nn.Module):     """     See Gaussian Error Linear...

[View in documentation](activations.py_docs.md)

### `Tensor`

Occurrences: 33

Context: ...mport OrderedDict  import torch from torch import Tensor, nn  from .integrations.hub_kernels import use_ke...

[View in documentation](activations.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...: float):         if min > max:             raise ValueError(f"min should be < max (got min: {min}, max: {max}...

[View in documentation](activations.py_docs.md)

### `XIELUActivation`

Occurrences: 2

Context: ...content, {})         return cls(**kwargs)   class XIELUActivation(nn.Module):     """     Applies the xIELU activat...

[View in documentation](activations.py_docs.md)

### `__getitem__`

Occurrences: 2

Context: ...red   class ClassInstantier(OrderedDict):     def __getitem__(self, key):         content = super().__getitem__...

[View in documentation](activations.py_docs.md)

### `__init__`

Occurrences: 12

Context: ...   match due to rounding errors.     """      def __init__(self, use_gelu_tanh_python: bool = False):       ...

[View in documentation](activations.py_docs.md)

### `_gelu_python`

Occurrences: 2

Context: ...  if use_gelu_python:             self.act = self._gelu_python         else:             self.act = nn.functiona...

[View in documentation](activations.py_docs.md)

### `_gelu_tanh_python`

Occurrences: 2

Context: ...use_gelu_tanh_python:             self.act = self._gelu_tanh_python         else:             self.act = functools.pa...

[View in documentation](activations.py_docs.md)

### `_mish_python`

Occurrences: 1

Context: ...()         self.act = nn.functional.mish      def _mish_python(self, input: Tensor) -> Tensor:         return in...

[View in documentation](activations.py_docs.md)

### `_xielu_cuda`

Occurrences: 3

Context: ...        self._xielu_cuda_fn = allow_in_graph(self._xielu_cuda)                 msg += " Enabled torch._dynamo f...

[View in documentation](activations.py_docs.md)

### `_xielu_python`

Occurrences: 2

Context: ...                 str(err),             )      def _xielu_python(self, x: Tensor) -> Tensor:         alpha_p = nn....

[View in documentation](activations.py_docs.md)

### `activation_string`

Occurrences: 4

Context: ...N = ClassInstantier(ACT2CLS)   def get_activation(activation_string):     if activation_string in ACT2FN:         ret...

[View in documentation](activations.py_docs.md)

### `activations`

Occurrences: 2

Context: ... is archived now and imports PytorchGELUTanh from activations.py PytorchGELUTanh = GELUTanh   @use_kernel_forwa...

[View in documentation](activations.py_docs.md)

### `activations.py`

Occurrences: 1

Context: ... is archived now and imports PytorchGELUTanh from activations.py PytorchGELUTanh = GELUTanh   @use_kernel_forward_...

[View in documentation](activations.py_docs.md)

### `allow_in_graph`

Occurrences: 2

Context: ...   try:                 from torch._dynamo import allow_in_graph                  self._xielu_cuda_fn = allow_in_g...

[View in documentation](activations.py_docs.md)

### `alpha_n`

Occurrences: 5

Context: ...p_init, dtype=dtype))).unsqueeze(0))         self.alpha_n = nn.Parameter(             torch.log(torch.expm1...

[View in documentation](activations.py_docs.md)

### `alpha_n_init`

Occurrences: 2

Context: ...(         self,         alpha_p_init=0.8,         alpha_n_init=0.8,         beta=0.5,         eps=-1e-6,        ...

[View in documentation](activations.py_docs.md)

### `alpha_p`

Occurrences: 5

Context: ...e,     ):         super().__init__()         self.alpha_p = nn.Parameter(torch.log(torch.expm1(torch.tensor...

[View in documentation](activations.py_docs.md)

### `alpha_p_init`

Occurrences: 2

Context: ...     """      def __init__(         self,         alpha_p_init=0.8,         alpha_n_init=0.8,         beta=0.5, ...

[View in documentation](activations.py_docs.md)

### `collections`

Occurrences: 1

Context: ...r the License.  import functools import math from collections import OrderedDict  import torch from torch impor...

[View in documentation](activations.py_docs.md)

### `forward`

Occurrences: 14

Context: ...ut + 0.044715 * torch.pow(input, 3.0))))      def forward(self, input: Tensor) -> Tensor:         return se...

[View in documentation](activations.py_docs.md)

### `functools`

Occurrences: 2

Context: ...ions and # limitations under the License.  import functools import math from collections import OrderedDict  ...

[View in documentation](activations.py_docs.md)

### `gelu_accurate`

Occurrences: 1

Context: ... (GELUTanh, {"use_gelu_tanh_python": True}),     "gelu_accurate": AccurateGELUActivation,     "laplace": LaplaceA...

[View in documentation](activations.py_docs.md)

### `gelu_fast`

Occurrences: 3

Context: ...pedGELUActivation, {"min": -10, "max": 10}),     "gelu_fast": FastGELUActivation,     "gelu_new": NewGELUActi...

[View in documentation](activations.py_docs.md)

### `gelu_new`

Occurrences: 3

Context: ...: 10}),     "gelu_fast": FastGELUActivation,     "gelu_new": NewGELUActivation,     "gelu_python": (GELUActi...

[View in documentation](activations.py_docs.md)

### `gelu_python`

Occurrences: 4

Context: ...tivation,     "gelu_new": NewGELUActivation,     "gelu_python": (GELUActivation, {"use_gelu_python": True}),   ...

[View in documentation](activations.py_docs.md)

### `gelu_python_tanh`

Occurrences: 1

Context: ...: True}),     "gelu_pytorch_tanh": GELUTanh,     "gelu_python_tanh": (GELUTanh, {"use_gelu_tanh_python": True}),    ...

[View in documentation](activations.py_docs.md)

### `gelu_pytorch_tanh`

Occurrences: 1

Context: ...(GELUActivation, {"use_gelu_python": True}),     "gelu_pytorch_tanh": GELUTanh,     "gelu_python_tanh": (GELUTanh, {"...

[View in documentation](activations.py_docs.md)

### `get_activation`

Occurrences: 9

Context: ...vation, } ACT2FN = ClassInstantier(ACT2CLS)   def get_activation(activation_string):     if activation_string in A...

[View in documentation](activations.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...mport is_torchdynamo_compiling   logger = logging.get_logger(__name__)   @use_kernel_forward_from_hub("GeluTan...

[View in documentation](activations.py_docs.md)

### `hub_kernels`

Occurrences: 1

Context: ... from torch import Tensor, nn  from .integrations.hub_kernels import use_kernel_forward_from_hub from .utils im...

[View in documentation](activations.py_docs.md)

### `import_utils`

Occurrences: 1

Context: ...d_from_hub from .utils import logging from .utils.import_utils import is_torchdynamo_compiling   logger = loggin...

[View in documentation](activations.py_docs.md)

### `is_cuda`

Occurrences: 1

Context: ...    if self._xielu_cuda_obj is not None and input.is_cuda:             if not is_torchdynamo_compiling():  ...

[View in documentation](activations.py_docs.md)

### `is_torchdynamo_compiling`

Occurrences: 2

Context: ...ls import logging from .utils.import_utils import is_torchdynamo_compiling   logger = logging.get_logger(__name__)   @use_ke...

[View in documentation](activations.py_docs.md)

### `leaky_relu`

Occurrences: 1

Context: ...ctivation,     "laplace": LaplaceActivation,     "leaky_relu": nn.LeakyReLU,     "linear": LinearActivation,  ...

[View in documentation](activations.py_docs.md)

### `linear_act`

Occurrences: 1

Context: ..._activation("silu") mish = get_activation("mish") linear_act = get_activation("linear") ...

[View in documentation](activations.py_docs.md)

### `logging`

Occurrences: 2

Context: ...rt use_kernel_forward_from_hub from .utils import logging from .utils.import_utils import is_torchdynamo_co...

[View in documentation](activations.py_docs.md)

### `math`

Occurrences: 13

Context: ...tions under the License.  import functools import math from collections import OrderedDict  import torch...

[View in documentation](activations.py_docs.md)

### `original_shape`

Occurrences: 4

Context: ...orch.compile from seeing .item() calls"""         original_shape = x.shape         # CUDA kernel expects 3D tensor...

[View in documentation](activations.py_docs.md)

### `precomputed_constant`

Occurrences: 2

Context: ...__(self):         super().__init__()         self.precomputed_constant = math.sqrt(2 / math.pi)      def forward(self, i...

[View in documentation](activations.py_docs.md)

### `quick_gelu`

Occurrences: 3

Context: ...inearActivation,     "mish": MishActivation,     "quick_gelu": QuickGELUActivation,     "relu": nn.ReLU,     "...

[View in documentation](activations.py_docs.md)

### `register_buffer`

Occurrences: 2

Context: ...type=dtype))).unsqueeze(0)         )         self.register_buffer("beta", torch.tensor(beta, dtype=dtype))         ...

[View in documentation](activations.py_docs.md)

### `relu_applied`

Occurrences: 2

Context: ...v2     """      def forward(self, input):         relu_applied = nn.functional.relu(input)         squared = tor...

[View in documentation](activations.py_docs.md)

### `seeing`

Occurrences: 1

Context: ...""Firewall function to prevent torch.compile from seeing .item() calls"""         original_shape = x.shape...

[View in documentation](activations.py_docs.md)

### `torch`

Occurrences: 37

Context: ... math from collections import OrderedDict  import torch from torch import Tensor, nn  from .integrations....

[View in documentation](activations.py_docs.md)

### `torch._dynamo`

Occurrences: 4

Context: ...IELU CUDA."             try:                 from torch._dynamo import allow_in_graph                  self._xiel...

[View in documentation](activations.py_docs.md)

### `use_gelu_python`

Occurrences: 3

Context: ...papers/1606.08415     """      def __init__(self, use_gelu_python: bool = False):         super().__init__()       ...

[View in documentation](activations.py_docs.md)

### `use_gelu_tanh_python`

Occurrences: 3

Context: ... rounding errors.     """      def __init__(self, use_gelu_tanh_python: bool = False):         super().__init__()       ...

[View in documentation](activations.py_docs.md)

### `use_kernel_forward_from_hub`

Occurrences: 7

Context: ...Tensor, nn  from .integrations.hub_kernels import use_kernel_forward_from_hub from .utils import logging from .utils.import_uti...

[View in documentation](activations.py_docs.md)

### `warning_once`

Occurrences: 4

Context: ...elu_cuda_fn = self._xielu_cuda             logger.warning_once(msg)         except Exception as err:            ...

[View in documentation](activations.py_docs.md)

### `with_vector_loads`

Occurrences: 4

Context: ... eps=-1e-6,         dtype=torch.bfloat16,         with_vector_loads=False,     ):         super().__init__()         ...

[View in documentation](activations.py_docs.md)

### `xIELU`

Occurrences: 12

Context: ...ELUActivation(nn.Module):     """     Applies the xIELU activation function introduced in https://arxiv.o...

[View in documentation](activations.py_docs.md)

### `xielu.ops`

Occurrences: 1

Context: ...u_cuda_obj = None         try:             import xielu.ops  # noqa: F401              self._xielu_cuda_obj =...

[View in documentation](activations.py_docs.md)

