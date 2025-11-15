# Keywords: fbgemm_fp8.py

**File**: `src/transformers/integrations/fbgemm_fp8.py`
**Keywords extracted**: 70

---

## Keyword Index

### `ACT2FN`

Occurrences: 2

Context: ...ons under the License.  from ..activations import ACT2FN from ..utils import is_accelerate_available, is_f...

[View in documentation](fbgemm_fp8.py_docs.md)

### `FBGEMM`

Occurrences: 2

Context: ...is an issue.         # https://github.com/pytorch/FBGEMM/blob/e08af8539c391437f447173863df0f3f6f6f1855/fbg...

[View in documentation](fbgemm_fp8.py_docs.md)

### `FbgemmFp8Linear`

Occurrences: 3

Context: ...01  logger = logging.get_logger(__name__)   class FbgemmFp8Linear(torch.nn.Linear):     def __init__(self, in_featu...

[View in documentation](fbgemm_fp8.py_docs.md)

### `FbgemmFp8Llama4TextExperts`

Occurrences: 2

Context: ..._quantized, x_scale         return output   class FbgemmFp8Llama4TextExperts(nn.Module):     def __init__(self, config, dtype=...

[View in documentation](fbgemm_fp8.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](fbgemm_fp8.py_docs.md)

### `__init__`

Occurrences: 4

Context: ...  class FbgemmFp8Linear(torch.nn.Linear):     def __init__(self, in_features, out_features, bias, weight_dty...

[View in documentation](fbgemm_fp8.py_docs.md)

### `_replace_with_fbgemm_fp8_linear`

Occurrences: 3

Context: ...turn next_states.view(-1, self.hidden_size)   def _replace_with_fbgemm_fp8_linear(     model,     modules_to_not_convert=None,     ...

[View in documentation](fbgemm_fp8.py_docs.md)

### `accelerate`

Occurrences: 1

Context: ...import nn  if is_accelerate_available():     from accelerate import init_empty_weights  if is_fbgemm_gpu_avail...

[View in documentation](fbgemm_fp8.py_docs.md)

### `act_fn`

Occurrences: 2

Context: ....expert_dim = self.intermediate_size         self.act_fn = ACT2FN[config.hidden_act]         # Register FP...

[View in documentation](fbgemm_fp8.py_docs.md)

### `activated_quantized`

Occurrences: 2

Context: ...  activated = up * self.act_fn(gate)              activated_quantized, activated_scale = torch.ops.fbgemm.quantize_fp8_...

[View in documentation](fbgemm_fp8.py_docs.md)

### `activated_scale`

Occurrences: 2

Context: ...lf.act_fn(gate)              activated_quantized, activated_scale = torch.ops.fbgemm.quantize_fp8_per_row(         ...

[View in documentation](fbgemm_fp8.py_docs.md)

### `activation_scale_ub`

Occurrences: 2

Context: ....tensor(                     [quantization_config.activation_scale_ub],                     dtype=torch.float,         ...

[View in documentation](fbgemm_fp8.py_docs.md)

### `batch_size`

Occurrences: 2

Context: ... Args:             hidden_states (torch.Tensor): (batch_size * token_num, hidden_size)         Returns:       ...

[View in documentation](fbgemm_fp8.py_docs.md)

### `current_key_name`

Occurrences: 11

Context: ...(     model,     modules_to_not_convert=None,     current_key_name=None,     quantization_config=None,     has_been_...

[View in documentation](fbgemm_fp8.py_docs.md)

### `current_key_name_str`

Occurrences: 7

Context: ...s not in the `modules_to_not_convert`             current_key_name_str = ".".join(current_key_name)             if not a...

[View in documentation](fbgemm_fp8.py_docs.md)

### `down_proj`

Occurrences: 3

Context: ...t32)         )         # Register FP8 buffers for down_proj         self.down_proj = torch.nn.Parameter(     ...

[View in documentation](fbgemm_fp8.py_docs.md)

### `down_proj_scale`

Occurrences: 3

Context: ...dtype=torch.float8_e4m3fn)         )         self.down_proj_scale = torch.nn.Parameter(             torch.zeros((se...

[View in documentation](fbgemm_fp8.py_docs.md)

### `empty_like`

Occurrences: 1

Context: ...hape as hidden_states         next_states = torch.empty_like(hidden_states)          for i in range(self.num_e...

[View in documentation](fbgemm_fp8.py_docs.md)

### `expert_dim`

Occurrences: 4

Context: ...elf.hidden_size = config.hidden_size         self.expert_dim = self.intermediate_size         self.act_fn = AC...

[View in documentation](fbgemm_fp8.py_docs.md)

### `expert_hidden`

Occurrences: 2

Context: ...     # Extract expert's hidden states             expert_hidden = hidden_states[i]             expert_hidden_resh...

[View in documentation](fbgemm_fp8.py_docs.md)

### `expert_hidden_reshaped`

Occurrences: 2

Context: ...     expert_hidden = hidden_states[i]             expert_hidden_reshaped = expert_hidden.reshape(-1, self.hidden_size)    ...

[View in documentation](fbgemm_fp8.py_docs.md)

### `expert_output`

Occurrences: 2

Context: ...elf.down_proj_scale.to(torch.float32)             expert_output = torch.ops.fbgemm.f8f8bf16_rowwise(             ...

[View in documentation](fbgemm_fp8.py_docs.md)

### `expert_quantized`

Occurrences: 3

Context: ...           # Quantize for this expert             expert_quantized, expert_scale = torch.ops.fbgemm.quantize_fp8_per...

[View in documentation](fbgemm_fp8.py_docs.md)

### `expert_scale`

Occurrences: 3

Context: ...ize for this expert             expert_quantized, expert_scale = torch.ops.fbgemm.quantize_fp8_per_row(         ...

[View in documentation](fbgemm_fp8.py_docs.md)

### `fbgemm_gpu`

Occurrences: 2

Context: ...weights  if is_fbgemm_gpu_available():     import fbgemm_gpu.experimental.gen_ai  # noqa: F401  logger = loggi...

[View in documentation](fbgemm_fp8.py_docs.md)

### `fbgemm_gpu.experimental.gen_ai`

Occurrences: 1

Context: ...weights  if is_fbgemm_gpu_available():     import fbgemm_gpu.experimental.gen_ai  # noqa: F401  logger = logging.get_logger(__name...

[View in documentation](fbgemm_fp8.py_docs.md)

### `forward`

Occurrences: 2

Context: ...      else:             self.bias = None      def forward(self, x):         # quantize_fp8_per_row will squ...

[View in documentation](fbgemm_fp8.py_docs.md)

### `gate_up_proj`

Occurrences: 5

Context: ...ig.hidden_act]         # Register FP8 buffers for gate_up_proj         self.gate_up_proj = torch.nn.Parameter(  ...

[View in documentation](fbgemm_fp8.py_docs.md)

### `gate_up_proj_scale`

Occurrences: 2

Context: ...dtype=torch.float8_e4m3fn)         )         self.gate_up_proj_scale = torch.nn.Parameter(             torch.zeros((se...

[View in documentation](fbgemm_fp8.py_docs.md)

### `gen_ai`

Occurrences: 2

Context: ...u_available():     import fbgemm_gpu.experimental.gen_ai  # noqa: F401  logger = logging.get_logger(__name...

[View in documentation](fbgemm_fp8.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...perimental.gen_ai  # noqa: F401  logger = logging.get_logger(__name__)   class FbgemmFp8Linear(torch.nn.Linear...

[View in documentation](fbgemm_fp8.py_docs.md)

### `has_been_replaced`

Occurrences: 8

Context: ..._key_name=None,     quantization_config=None,     has_been_replaced=False,     pre_quantized=False,     config=None, ...

[View in documentation](fbgemm_fp8.py_docs.md)

### `hidden_act`

Occurrences: 1

Context: ...rmediate_size         self.act_fn = ACT2FN[config.hidden_act]         # Register FP8 buffers for gate_up_proj ...

[View in documentation](fbgemm_fp8.py_docs.md)

### `hidden_size`

Occurrences: 10

Context: ...iate_size = config.intermediate_size         self.hidden_size = config.hidden_size         self.expert_dim = se...

[View in documentation](fbgemm_fp8.py_docs.md)

### `hidden_states`

Occurrences: 8

Context: ....float), persistent=False)      def forward(self, hidden_states):         """         Args:             hidden_st...

[View in documentation](fbgemm_fp8.py_docs.md)

### `in_features`

Occurrences: 8

Context: ...p8Linear(torch.nn.Linear):     def __init__(self, in_features, out_features, bias, weight_dtype=torch.float32):...

[View in documentation](fbgemm_fp8.py_docs.md)

### `include_buffers`

Occurrences: 2

Context: ...       ):                 with init_empty_weights(include_buffers=True):                     in_features = module.i...

[View in documentation](fbgemm_fp8.py_docs.md)

### `init_empty_weights`

Occurrences: 5

Context: ...ccelerate_available():     from accelerate import init_empty_weights  if is_fbgemm_gpu_available():     import fbgemm_...

[View in documentation](fbgemm_fp8.py_docs.md)

### `input_scale_ub`

Occurrences: 7

Context: ...type=weight_dtype))         self.register_buffer("input_scale_ub", torch.zeros([1], dtype=torch.float), persistent...

[View in documentation](fbgemm_fp8.py_docs.md)

### `intermediate_size`

Occurrences: 3

Context: ...m_experts = config.num_local_experts         self.intermediate_size = config.intermediate_size         self.hidden_si...

[View in documentation](fbgemm_fp8.py_docs.md)

### `is_accelerate_available`

Occurrences: 2

Context: ...m ..activations import ACT2FN from ..utils import is_accelerate_available, is_fbgemm_gpu_available, is_torch_available, log...

[View in documentation](fbgemm_fp8.py_docs.md)

### `is_fbgemm_gpu_available`

Occurrences: 2

Context: ...T2FN from ..utils import is_accelerate_available, is_fbgemm_gpu_available, is_torch_available, logging   if is_torch_availa...

[View in documentation](fbgemm_fp8.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...is_accelerate_available, is_fbgemm_gpu_available, is_torch_available, logging   if is_torch_available():     import to...

[View in documentation](fbgemm_fp8.py_docs.md)

### `lm_head`

Occurrences: 4

Context: ...ace all `torch.nn.Linear` modules except for the `lm_head` that should     be kept as a `torch.nn.Linear` m...

[View in documentation](fbgemm_fp8.py_docs.md)

### `modules_to_not_convert`

Occurrences: 18

Context: ...f _replace_with_fbgemm_fp8_linear(     model,     modules_to_not_convert=None,     current_key_name=None,     quantization...

[View in documentation](fbgemm_fp8.py_docs.md)

### `named_children`

Occurrences: 1

Context: ...rent_key_name = []      for name, module in model.named_children():         current_key_name.append(name)         ...

[View in documentation](fbgemm_fp8.py_docs.md)

### `next_states`

Occurrences: 5

Context: ... outputs with same shape as hidden_states         next_states = torch.empty_like(hidden_states)          for i ...

[View in documentation](fbgemm_fp8.py_docs.md)

### `num_experts`

Occurrences: 7

Context: ...float32):         super().__init__()         self.num_experts = config.num_local_experts         self.intermedi...

[View in documentation](fbgemm_fp8.py_docs.md)

### `num_local_experts`

Occurrences: 1

Context: ...er().__init__()         self.num_experts = config.num_local_experts         self.intermediate_size = config.intermedi...

[View in documentation](fbgemm_fp8.py_docs.md)

### `num_tokens`

Occurrences: 3

Context: ...w(self.num_experts, -1, self.hidden_size)         num_tokens = None          # Pre-allocate tensor for all exp...

[View in documentation](fbgemm_fp8.py_docs.md)

### `out_features`

Occurrences: 10

Context: ...h.nn.Linear):     def __init__(self, in_features, out_features, bias, weight_dtype=torch.float32):         super...

[View in documentation](fbgemm_fp8.py_docs.md)

### `output_shape`

Occurrences: 2

Context: ...imensions, so save the desired shape here         output_shape = (*x.shape[:-1], -1)         # x_quantized and x...

[View in documentation](fbgemm_fp8.py_docs.md)

### `pre_quantized`

Occurrences: 6

Context: ...ion_config=None,     has_been_replaced=False,     pre_quantized=False,     config=None,     tp_plan=None, ):     ...

[View in documentation](fbgemm_fp8.py_docs.md)

### `quantization_config`

Occurrences: 8

Context: ..._not_convert=None,     current_key_name=None,     quantization_config=None,     has_been_replaced=False,     pre_quanti...

[View in documentation](fbgemm_fp8.py_docs.md)

### `register_buffer`

Occurrences: 2

Context: ...t_features, 1), dtype=weight_dtype))         self.register_buffer("input_scale_ub", torch.zeros([1], dtype=torch.fl...

[View in documentation](fbgemm_fp8.py_docs.md)

### `replace_with_fbgemm_fp8_linear`

Occurrences: 1

Context: ...pop(-1)     return model, has_been_replaced   def replace_with_fbgemm_fp8_linear(     model,     modules_to_not_convert=None,     ...

[View in documentation](fbgemm_fp8.py_docs.md)

### `requires_grad_`

Occurrences: 1

Context: ...d errors                     model._modules[name].requires_grad_(False)                 # set non persistent buffe...

[View in documentation](fbgemm_fp8.py_docs.md)

### `scale_ub`

Occurrences: 1

Context: ...            x.view(-1, x.shape[-1]).contiguous(), scale_ub=self.input_scale_ub         )         # moving x_...

[View in documentation](fbgemm_fp8.py_docs.md)

### `sharded_expert_dim`

Occurrences: 5

Context: ...ns, self.input_scale_ub             )             sharded_expert_dim = self.gate_up_proj.shape[-1] // 2             ga...

[View in documentation](fbgemm_fp8.py_docs.md)

### `text_config`

Occurrences: 1

Context: ...Llama4TextExperts(                         config.text_config,                     )                 model._mod...

[View in documentation](fbgemm_fp8.py_docs.md)

### `token_num`

Occurrences: 2

Context: ...      hidden_states (torch.Tensor): (batch_size * token_num, hidden_size)         Returns:             torch....

[View in documentation](fbgemm_fp8.py_docs.md)

### `torch`

Occurrences: 50

Context: ...le, logging   if is_torch_available():     import torch     from torch import nn  if is_accelerate_availa...

[View in documentation](fbgemm_fp8.py_docs.md)

### `tp_plan`

Occurrences: 7

Context: ...se,     pre_quantized=False,     config=None,     tp_plan=None, ):     """     Private method that wraps th...

[View in documentation](fbgemm_fp8.py_docs.md)

### `use_fast_accum`

Occurrences: 4

Context: ...ized, self.weight, x_scale, weight_scale_float32, use_fast_accum=True         )         output = output + self.bia...

[View in documentation](fbgemm_fp8.py_docs.md)

### `weight_dtype`

Occurrences: 3

Context: ...f __init__(self, in_features, out_features, bias, weight_dtype=torch.float32):         super().__init__(in_featu...

[View in documentation](fbgemm_fp8.py_docs.md)

### `weight_scale`

Occurrences: 2

Context: ...atures), dtype=torch.float8_e4m3fn))         self.weight_scale = torch.nn.Parameter(torch.zeros((out_features, 1...

[View in documentation](fbgemm_fp8.py_docs.md)

### `x_quantized`

Occurrences: 8

Context: ...     output_shape = (*x.shape[:-1], -1)         # x_quantized and x_scale are not necessarily on the same devic...

[View in documentation](fbgemm_fp8.py_docs.md)

### `x_scale`

Occurrences: 7

Context: ...e = (*x.shape[:-1], -1)         # x_quantized and x_scale are not necessarily on the same device as x, this...

[View in documentation](fbgemm_fp8.py_docs.md)

