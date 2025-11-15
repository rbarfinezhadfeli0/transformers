# Keywords: bitnet.py

**File**: `src/transformers/integrations/bitnet.py`
**Keywords extracted**: 59

---

## Keyword Index

### `ActQuant`

Occurrences: 2

Context: ..._output.clone()         return grad_input   class ActQuant(torch.autograd.Function):     """     Implements ...

[View in documentation](bitnet.py_docs.md)

### `AutoBitLinear`

Occurrences: 2

Context: ..._output.clone()         return grad_input   class AutoBitLinear(nn.Linear):     def __init__(         self,      ...

[View in documentation](bitnet.py_docs.md)

### `BitLinear`

Occurrences: 3

Context: ...2 * i)      return unpacked.to(dtype) - 1   class BitLinear(nn.Module):     def __init__(         self,      ...

[View in documentation](bitnet.py_docs.md)

### `LlamaRMSNorm`

Occurrences: 4

Context: ...        from ..models.llama.modeling_llama import LlamaRMSNorm              self.rms_norm = LlamaRMSNorm(in_feat...

[View in documentation](bitnet.py_docs.md)

### `WeightQuant`

Occurrences: 2

Context: ...view(1, -1).expand_as(y)         return y   class WeightQuant(torch.autograd.Function):     """     Implements ...

[View in documentation](bitnet.py_docs.md)

### `__init__`

Occurrences: 4

Context: ...(dtype) - 1   class BitLinear(nn.Module):     def __init__(         self,         in_features: int,         ...

[View in documentation](bitnet.py_docs.md)

### `_replace_with_bitnet_linear`

Occurrences: 3

Context: ...t * self.weight_scale         return output   def _replace_with_bitnet_linear(     model,     modules_to_not_convert=None,     ...

[View in documentation](bitnet.py_docs.md)

### `accelerate`

Occurrences: 1

Context: ... logging   if is_accelerate_available():     from accelerate import init_empty_weights  if is_torch_available(...

[View in documentation](bitnet.py_docs.md)

### `activation_quant`

Occurrences: 2

Context: ...es, eps=rms_norm_eps)      @torch.compile     def activation_quant(self, input, num_bits=8):         """         Act...

[View in documentation](bitnet.py_docs.md)

### `backward`

Occurrences: 4

Context: ... the Straight-Through Estimator     (STE) for the backward pass.     """      @staticmethod     @torch.compi...

[View in documentation](bitnet.py_docs.md)

### `current_key_name`

Occurrences: 13

Context: ...(     model,     modules_to_not_convert=None,     current_key_name=None,     quantization_config=None,     has_been_...

[View in documentation](bitnet.py_docs.md)

### `expand_as`

Occurrences: 1

Context: ... not None:             y += self.bias.view(1, -1).expand_as(y)         return y   class WeightQuant(torch.aut...

[View in documentation](bitnet.py_docs.md)

### `forward`

Occurrences: 4

Context: ...scale * weight_scale)         return out      def forward(self, input):         # Apply RMSNorm on the inpu...

[View in documentation](bitnet.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...import torch.nn.functional as F  logger = logging.get_logger(__name__)   # the weights are ternary so can be r...

[View in documentation](bitnet.py_docs.md)

### `grad_input`

Occurrences: 4

Context: ...ethod     def backward(ctx, grad_output):         grad_input = grad_output.clone()         return grad_input  ...

[View in documentation](bitnet.py_docs.md)

### `grad_output`

Occurrences: 4

Context: ...o(dtype)      @staticmethod     def backward(ctx, grad_output):         grad_input = grad_output.clone()       ...

[View in documentation](bitnet.py_docs.md)

### `has_been_replaced`

Occurrences: 8

Context: ..._key_name=None,     quantization_config=None,     has_been_replaced=False,     pre_quantized=False, ):     """     Pr...

[View in documentation](bitnet.py_docs.md)

### `in_features`

Occurrences: 14

Context: ....Module):     def __init__(         self,         in_features: int,         out_features: int,         bias: bo...

[View in documentation](bitnet.py_docs.md)

### `init_empty_weights`

Occurrences: 3

Context: ...ccelerate_available():     from accelerate import init_empty_weights  if is_torch_available():     import torch     im...

[View in documentation](bitnet.py_docs.md)

### `input_quant`

Occurrences: 2

Context: ...ant = unpack_weights(w, dtype=self.dtype)         input_quant, input_scale = self.activation_quant(input)      ...

[View in documentation](bitnet.py_docs.md)

### `input_scale`

Occurrences: 4

Context: ...h.compile     def post_quant_process(self, input, input_scale, weight_scale):         out = input / (input_scal...

[View in documentation](bitnet.py_docs.md)

### `is_accelerate_available`

Occurrences: 2

Context: ...from ..utils import is_accelerate_available, is_torch_available, logging   if is_accelerate_a...

[View in documentation](bitnet.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...from ..utils import is_accelerate_available, is_torch_available, logging   if is_accelerate_available():     from...

[View in documentation](bitnet.py_docs.md)

### `linear_class`

Occurrences: 1

Context: ...   if quantization_config and quantization_config.linear_class == "autobitlinear":                         model...

[View in documentation](bitnet.py_docs.md)

### `lm_head`

Occurrences: 4

Context: ...ace all `torch.nn.Linear` modules except for the `lm_head` that should     be kept as a `torch.nn.Linear` m...

[View in documentation](bitnet.py_docs.md)

### `load_hook`

Occurrences: 2

Context: ...     self._register_load_state_dict_pre_hook(self.load_hook)      def load_hook(         self,         state_...

[View in documentation](bitnet.py_docs.md)

### `modeling_llama`

Occurrences: 2

Context: ... if use_rms_norm:             from ..models.llama.modeling_llama import LlamaRMSNorm              self.rms_norm = ...

[View in documentation](bitnet.py_docs.md)

### `modules_to_not_convert`

Occurrences: 17

Context: ...  def _replace_with_bitnet_linear(     model,     modules_to_not_convert=None,     current_key_name=None,     quantization...

[View in documentation](bitnet.py_docs.md)

### `named_children`

Occurrences: 1

Context: ...rent_key_name = []      for name, module in model.named_children():         if current_key_name is None:          ...

[View in documentation](bitnet.py_docs.md)

### `num_bits`

Occurrences: 4

Context: ...rch.compile     def activation_quant(self, input, num_bits=8):         """         Activation function : Per...

[View in documentation](bitnet.py_docs.md)

### `online_quant`

Occurrences: 7

Context: ...         device=None,         dtype=None,         online_quant: bool = False,         use_rms_norm: bool = False...

[View in documentation](bitnet.py_docs.md)

### `original_row_dim`

Occurrences: 4

Context: ...ked.shape      if len(packed_shape) == 1:         original_row_dim = packed_shape[0] * VALUES_PER_ITEM         unpac...

[View in documentation](bitnet.py_docs.md)

### `original_shape`

Occurrences: 6

Context: ...ch using 2 bits) in an 8-bit format.     """      original_shape = quantized_weights.shape      row_dim = (origina...

[View in documentation](bitnet.py_docs.md)

### `out_features`

Occurrences: 13

Context: ...(         self,         in_features: int,         out_features: int,         bias: bool,         device=None,   ...

[View in documentation](bitnet.py_docs.md)

### `pack_weights`

Occurrences: 1

Context: ...of values per item is 4 VALUES_PER_ITEM = 4   def pack_weights(quantized_weights: torch.Tensor) -> torch.Tensor:...

[View in documentation](bitnet.py_docs.md)

### `packed_shape`

Occurrences: 7

Context: ... restore the original ternary values.     """     packed_shape = packed.shape      if len(packed_shape) == 1:   ...

[View in documentation](bitnet.py_docs.md)

### `packed_tensor_shape`

Occurrences: 3

Context: ...ER_ITEM      if len(original_shape) == 1:         packed_tensor_shape = (row_dim,)     else:         packed_tensor_shap...

[View in documentation](bitnet.py_docs.md)

### `post_quant_process`

Occurrences: 2

Context: ...to(torch.int8), scale      @torch.compile     def post_quant_process(self, input, input_scale, weight_scale):         ...

[View in documentation](bitnet.py_docs.md)

### `pre_quantized`

Occurrences: 4

Context: ...ion_config=None,     has_been_replaced=False,     pre_quantized=False, ):     """     Private method that wraps t...

[View in documentation](bitnet.py_docs.md)

### `quantization_config`

Occurrences: 18

Context: ..._not_convert=None,     current_key_name=None,     quantization_config=None,     has_been_replaced=False,     pre_quanti...

[View in documentation](bitnet.py_docs.md)

### `quantization_mode`

Occurrences: 2

Context: ...                online_quant=(quantization_config.quantization_mode == "online"),                             use_rms...

[View in documentation](bitnet.py_docs.md)

### `quantized_weights`

Occurrences: 6

Context: ... item is 4 VALUES_PER_ITEM = 4   def pack_weights(quantized_weights: torch.Tensor) -> torch.Tensor:     """     Packs...

[View in documentation](bitnet.py_docs.md)

### `register_buffer`

Occurrences: 4

Context: ...    self.out_features = out_features         self.register_buffer(             "weight",             torch.zeros(  ...

[View in documentation](bitnet.py_docs.md)

### `replace_with_bitnet_linear`

Occurrences: 1

Context: ...pop(-1)     return model, has_been_replaced   def replace_with_bitnet_linear(     model,     modules_to_not_convert=None,     ...

[View in documentation](bitnet.py_docs.md)

### `requires_grad_`

Occurrences: 2

Context: ...                             model._modules[name].requires_grad_(False)                     else:                 ...

[View in documentation](bitnet.py_docs.md)

### `rms_norm`

Occurrences: 8

Context: ...he activations before quantization).         self.rms_norm = None         if use_rms_norm:             from ...

[View in documentation](bitnet.py_docs.md)

### `rms_norm_eps`

Occurrences: 8

Context: ...None,         use_rms_norm: bool = False,         rms_norm_eps: float = 1e-6,     ):         super().__init__() ...

[View in documentation](bitnet.py_docs.md)

### `row_dim`

Occurrences: 6

Context: ...    original_shape = quantized_weights.shape      row_dim = (original_shape[0] + VALUES_PER_ITEM - 1) // VA...

[View in documentation](bitnet.py_docs.md)

### `state_dict`

Occurrences: 6

Context: ...d_hook)      def load_hook(         self,         state_dict,         prefix,         *args,         **kwargs,...

[View in documentation](bitnet.py_docs.md)

### `torch`

Occurrences: 41

Context: ...mpty_weights  if is_torch_available():     import torch     import torch.nn as nn     import torch.nn.fun...

[View in documentation](bitnet.py_docs.md)

### `torch.nn`

Occurrences: 7

Context: ...is_torch_available():     import torch     import torch.nn as nn     import torch.nn.functional as F  logger...

[View in documentation](bitnet.py_docs.md)

### `torch.nn.functional`

Occurrences: 1

Context: ...import torch     import torch.nn as nn     import torch.nn.functional as F  logger = logging.get_logger(__name__)   # t...

[View in documentation](bitnet.py_docs.md)

### `unpack_weights`

Occurrences: 4

Context: ... << 2 * i      return packed   @torch.compile def unpack_weights(packed: torch.Tensor, dtype: torch.dtype) -> torc...

[View in documentation](bitnet.py_docs.md)

### `unpacked_shape`

Occurrences: 3

Context: ...w_dim = packed_shape[0] * VALUES_PER_ITEM         unpacked_shape = (original_row_dim,)     else:         original_...

[View in documentation](bitnet.py_docs.md)

### `use_rms_norm`

Occurrences: 8

Context: ...         device=None,         dtype=None,         use_rms_norm: bool = False,         rms_norm_eps: float = 1e-6...

[View in documentation](bitnet.py_docs.md)

### `w_quant`

Occurrences: 2

Context: ....rms_norm(input)          w = self.weight         w_quant = unpack_weights(w, dtype=self.dtype)         inp...

[View in documentation](bitnet.py_docs.md)

### `weight_scale`

Occurrences: 6

Context: ...     )         self.register_buffer(             "weight_scale",             torch.ones(                 (1),   ...

[View in documentation](bitnet.py_docs.md)

