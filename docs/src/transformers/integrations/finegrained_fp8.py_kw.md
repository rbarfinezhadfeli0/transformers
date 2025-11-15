# Keywords: finegrained_fp8.py

**File**: `src/transformers/integrations/finegrained_fp8.py`
**Keywords extracted**: 189

---

## Keyword Index

### `ACT2FN`

Occurrences: 3

Context: ...r().__init__()          from ..activations import ACT2FN          self.block_size = block_size         sel...

[View in documentation](finegrained_fp8.py_docs.md)

### `AttributeError`

Occurrences: 1

Context: ...fo(_FP8_DTYPE).max     _FP8_IS_INT = False except AttributeError:     _FP8_DTYPE = torch.int8     _FP8_MIN, _FP8_M...

[View in documentation](finegrained_fp8.py_docs.md)

### `ConversionOps`

Occurrences: 3

Context: ...Optional, Union  from ..core_model_loading import ConversionOps from ..utils import is_accelerate_available, is_t...

[View in documentation](finegrained_fp8.py_docs.md)

### `DeepSeek`

Occurrences: 1

Context: ... # Copied from https://huggingface.co/deepseek-ai/DeepSeek-V3/blob/main/inference/kernel.py @triton.jit def ...

[View in documentation](finegrained_fp8.py_docs.md)

### `FP8Expert`

Occurrences: 4

Context: ...il_div(a, b):     return (a + b - 1) // b   class FP8Expert(nn.Module):     dtype = torch.float8_e4m3fn      ...

[View in documentation](finegrained_fp8.py_docs.md)

### `FP8Linear`

Occurrences: 5

Context: ...ures)      return output.to(output_dtype)   class FP8Linear(nn.Linear):     dtype = torch.float8_e4m3fn      ...

[View in documentation](finegrained_fp8.py_docs.md)

### `Fp8Dequantize`

Occurrences: 4

Context: ...block_size = block_size         self.reverse_op = Fp8Dequantize      def convert(self, input_dict: torch.Tensor, ...

[View in documentation](finegrained_fp8.py_docs.md)

### `Fp8Quantize`

Occurrences: 4

Context: ...not available; falling back to int8 emulation for Fp8Quantize operations."     )   # Copied from https://huggin...

[View in documentation](finegrained_fp8.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](finegrained_fp8.py_docs.md)

### `MoEs`

Occurrences: 1

Context: ...          # (Optional) bias per projection — many MoEs omit bias; keep None to match your FP8Linear defa...

[View in documentation](finegrained_fp8.py_docs.md)

### `QuantizationOp`

Occurrences: 3

Context: ...rchitecture."         )      return model   class QuantizationOp(ConversionOps):     """Base class for quantizatio...

[View in documentation](finegrained_fp8.py_docs.md)

### `Sequence`

Occurrences: 3

Context: ...e License.  import re from collections.abc import Sequence from typing import Any, Optional, Union  from ..c...

[View in documentation](finegrained_fp8.py_docs.md)

### `TypeError`

Occurrences: 1

Context: ...instance(scales, torch.Tensor):             raise TypeError("Fp8Dequantize expects tensors as inputs.")      ...

[View in documentation](finegrained_fp8.py_docs.md)

### `ValueError`

Occurrences: 3

Context: ..._m != 0 or cols % block_n != 0:             raise ValueError(                 f"Matrix dimensions ({rows}, {co...

[View in documentation](finegrained_fp8.py_docs.md)

### `__init__`

Occurrences: 6

Context: ...Linear):     dtype = torch.float8_e4m3fn      def __init__(         self,         in_features: int,         ...

[View in documentation](finegrained_fp8.py_docs.md)

### `_ceil_div`

Occurrences: 5

Context: ...        return output.to(dtype=input.dtype)   def _ceil_div(a, b):     return (a + b - 1) // b   class FP8Exp...

[View in documentation](finegrained_fp8.py_docs.md)

### `_replace_with_fp8_linear`

Occurrences: 2

Context: ...ODO: we do need this.... but not recursive... def _replace_with_fp8_linear(     model,     tp_plan=None,     modules_to_not_...

[View in documentation](finegrained_fp8.py_docs.md)

### `_w8a8_block_fp8_matmul`

Occurrences: 2

Context: ...layers/quantization/fp8_kernel.py @triton.jit def _w8a8_block_fp8_matmul(     # Pointers to inputs and output     A,     B...

[View in documentation](finegrained_fp8.py_docs.md)

### `a_ptrs`

Occurrences: 3

Context: ...) % N     offs_k = tl.arange(0, BLOCK_SIZE_K)     a_ptrs = A + (offs_am[:, None] * stride_am + offs_k[None...

[View in documentation](finegrained_fp8.py_docs.md)

### `accelerate`

Occurrences: 1

Context: ...onal as F  if is_accelerate_available():     from accelerate import init_empty_weights   logger = logging.get_...

[View in documentation](finegrained_fp8.py_docs.md)

### `act_fn`

Occurrences: 2

Context: ...happens in forward of your MoE block         self.act_fn = ACT2FN[config.hidden_act]      def forward(    ...

[View in documentation](finegrained_fp8.py_docs.md)

### `act_quant`

Occurrences: 3

Context: ...ptr + offs, y)     tl.store(s_ptr + pid, s)   def act_quant(x: torch.Tensor, block_size: int = 128) -> tuple[...

[View in documentation](finegrained_fp8.py_docs.md)

### `act_quant_kernel`

Occurrences: 2

Context: ...-V3/blob/main/inference/kernel.py @triton.jit def act_quant_kernel(x_ptr, y_ptr, s_ptr, BLOCK_SIZE: tl.constexpr):  ...

[View in documentation](finegrained_fp8.py_docs.md)

### `activation_scheme`

Occurrences: 5

Context: ...e[int, int]] = None,         device=None,         activation_scheme="dynamic",     ):         super().__init__(in_fea...

[View in documentation](finegrained_fp8.py_docs.md)

### `b_ptrs`

Occurrences: 3

Context: ...e] * stride_am + offs_k[None, :] * stride_ak)     b_ptrs = B + (offs_k[:, None] * stride_bk + offs_bn[None...

[View in documentation](finegrained_fp8.py_docs.md)

### `batch_size`

Occurrences: 3

Context: ...   output_dtype: Desired output dtype     """     batch_size, seq_len, hidden_dim = input_q.shape if input_q.n...

[View in documentation](finegrained_fp8.py_docs.md)

### `block_k`

Occurrences: 6

Context: ... """     assert len(block_size) == 2     block_n, block_k = block_size[0], block_size[1]      assert A.shap...

[View in documentation](finegrained_fp8.py_docs.md)

### `block_m`

Occurrences: 13

Context: ...ize = (value.shape[-2], value.shape[-1])          block_m, block_n = block_size         rows, cols = value....

[View in documentation](finegrained_fp8.py_docs.md)

### `block_n`

Occurrences: 17

Context: ...tmul.     """     assert len(block_size) == 2     block_n, block_k = block_size[0], block_size[1]      asse...

[View in documentation](finegrained_fp8.py_docs.md)

### `block_result`

Occurrences: 2

Context: ...scale = weight_scale[i, j]  # scalar              block_result = (                 torch._scaled_mm(            ...

[View in documentation](finegrained_fp8.py_docs.md)

### `block_size`

Occurrences: 53

Context: ...(s_ptr + pid, s)   def act_quant(x: torch.Tensor, block_size: int = 128) -> tuple[torch.Tensor, torch.Tensor]:...

[View in documentation](finegrained_fp8.py_docs.md)

### `c_mask`

Occurrences: 2

Context: ...fs_cm[:, None] + stride_cn * offs_cn[None, :]     c_mask = (offs_cm[:, None] < M) & (offs_cn[None, :] < N)...

[View in documentation](finegrained_fp8.py_docs.md)

### `c_ptrs`

Occurrences: 2

Context: ...n * BLOCK_SIZE_N + tl.arange(0, BLOCK_SIZE_N)     c_ptrs = C + stride_cm * offs_cm[:, None] + stride_cn * ...

[View in documentation](finegrained_fp8.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ... # limitations under the License.  import re from collections.abc import Sequence from typing import Any, Optional,...

[View in documentation](finegrained_fp8.py_docs.md)

### `cols_tiles`

Occurrences: 6

Context: ...:-2]         rows_tiles = rows // block_m         cols_tiles = cols // block_n          original_shape = value...

[View in documentation](finegrained_fp8.py_docs.md)

### `convert`

Occurrences: 2

Context: ...         self.reverse_op = Fp8Dequantize      def convert(self, input_dict: torch.Tensor, *, quant_config: ...

[View in documentation](finegrained_fp8.py_docs.md)

### `core_model_loading`

Occurrences: 1

Context: ...e from typing import Any, Optional, Union  from ..core_model_loading import ConversionOps from ..utils import is_accel...

[View in documentation](finegrained_fp8.py_docs.md)

### `curr_input_scale`

Occurrences: 2

Context: ...           # Get corresponding scales             curr_input_scale = input_scale_reshaped[:, j : j + 1]  # [batch*se...

[View in documentation](finegrained_fp8.py_docs.md)

### `curr_weight_scale`

Occurrences: 2

Context: ...d[:, j : j + 1]  # [batch*seq_len, 1]             curr_weight_scale = weight_scale[i, j]  # scalar              block...

[View in documentation](finegrained_fp8.py_docs.md)

### `current_accelerator`

Occurrences: 2

Context: ...ators             device_type = torch.accelerator.current_accelerator().type if is_torch_accelerator_available() else "...

[View in documentation](finegrained_fp8.py_docs.md)

### `current_hidden_states`

Occurrences: 7

Context: ...t_idx]             ).chunk(2, dim=-1)             current_hidden_states = self.act_fn(gate) * up             current_hidd...

[View in documentation](finegrained_fp8.py_docs.md)

### `current_key_name`

Occurrences: 6

Context: ...p_plan=None,     modules_to_not_convert=None,     current_key_name=None,     quantization_config=None,     has_been_...

[View in documentation](finegrained_fp8.py_docs.md)

### `current_key_name_str`

Occurrences: 2

Context: ...      module = model.get_submodule(name)          current_key_name_str = re.sub(r"\d+", "*", current_key_name)         i...

[View in documentation](finegrained_fp8.py_docs.md)

### `current_state`

Occurrences: 2

Context: ... torch.where(expert_mask[expert_idx])             current_state = hidden_states.index_select(0, token_idx)       ...

[View in documentation](finegrained_fp8.py_docs.md)

### `device_type`

Occurrences: 4

Context: ...itch among the available accelerators             device_type = torch.accelerator.current_accelerator().type if...

[View in documentation](finegrained_fp8.py_docs.md)

### `down_bias`

Occurrences: 1

Context: ..._up_bias", None)         self.register_parameter("down_bias", None)          # Activation used in the MLP (sa...

[View in documentation](finegrained_fp8.py_docs.md)

### `down_proj`

Occurrences: 3

Context: ...pert.dtype, device=device)         )         self.down_proj = nn.Parameter(             torch.zeros(self.num_...

[View in documentation](finegrained_fp8.py_docs.md)

### `down_proj_scale_inv`

Occurrences: 1

Context: ..._inv", None)             self.register_parameter("down_proj_scale_inv", None)          # (Optional) bias per projection...

[View in documentation](finegrained_fp8.py_docs.md)

### `down_proj_scales_inv`

Occurrences: 2

Context: ...p_scale_i = _ceil_div(Wd_in, bi)             self.down_proj_scales_inv = nn.Parameter(                 torch.zeros(self....

[View in documentation](finegrained_fp8.py_docs.md)

### `dp_scale_i`

Occurrences: 2

Context: ...   dp_scale_o = _ceil_div(Wd_out, bo)             dp_scale_i = _ceil_div(Wd_in, bi)             self.down_proj...

[View in documentation](finegrained_fp8.py_docs.md)

### `dp_scale_o`

Occurrences: 2

Context: ...les: ceil(Wd_out/bo) x ceil(Wd_in/bi)             dp_scale_o = _ceil_div(Wd_out, bo)             dp_scale_i = ...

[View in documentation](finegrained_fp8.py_docs.md)

### `element_size`

Occurrences: 4

Context: ...ar.dtype, device=device))          if self.weight.element_size() == 1:             scale_out_features = (out_fea...

[View in documentation](finegrained_fp8.py_docs.md)

### `element_ty`

Occurrences: 3

Context: ...)) / 448.0     y = x / s     y = y.to(y_ptr.dtype.element_ty)     tl.store(y_ptr + offs, y)     tl.store(s_ptr...

[View in documentation](finegrained_fp8.py_docs.md)

### `empty_like`

Occurrences: 1

Context: ...ssert x.shape[-1] % block_size == 0     y = torch.empty_like(x, dtype=torch.float8_e4m3fn)     s = x.new_empty...

[View in documentation](finegrained_fp8.py_docs.md)

### `empty_tensor`

Occurrences: 4

Context: ...st(model.named_parameters()).copy()     for name, empty_tensor in iterator:         current_key_name = name     ...

[View in documentation](finegrained_fp8.py_docs.md)

### `expanded_scales`

Occurrences: 4

Context: ...ock_m, block_m, cols // block_n, block_n)         expanded_scales = scales.to(torch.float32).reshape(-1, rows // bl...

[View in documentation](finegrained_fp8.py_docs.md)

### `expert_hit`

Occurrences: 2

Context: ...t_mask = expert_mask.permute(2, 1, 0)             expert_hit = torch.greater(expert_mask.sum(dim=(-1, -2)), 0)...

[View in documentation](finegrained_fp8.py_docs.md)

### `expert_idx`

Occurrences: 10

Context: ...mask.sum(dim=(-1, -2)), 0).nonzero()          for expert_idx in expert_hit:             expert_idx = expert_id...

[View in documentation](finegrained_fp8.py_docs.md)

### `expert_mask`

Occurrences: 5

Context: ...hape[1]         with torch.no_grad():             expert_mask = torch.nn.functional.one_hot(top_k_index, num_cl...

[View in documentation](finegrained_fp8.py_docs.md)

### `final_hidden_states`

Occurrences: 4

Context: ...hts: torch.Tensor,     ) -> torch.Tensor:         final_hidden_states = torch.zeros_like(hidden_states)         num_exp...

[View in documentation](finegrained_fp8.py_docs.md)

### `first_pid_m`

Occurrences: 3

Context: ..._pid_n     group_id = pid // num_pid_in_group     first_pid_m = group_id * GROUP_SIZE_M     group_size_m = min(...

[View in documentation](finegrained_fp8.py_docs.md)

### `forward`

Occurrences: 3

Context: ...   self.register_parameter("bias", None)      def forward(self, input: torch.Tensor) -> torch.Tensor:      ...

[View in documentation](finegrained_fp8.py_docs.md)

### `functional`

Occurrences: 2

Context: ...rt triton.language as tl     from torch.nn import functional as F  if is_accelerate_available():     from acce...

[View in documentation](finegrained_fp8.py_docs.md)

### `gate_up`

Occurrences: 1

Context: ...          bo, bi = self.block_size              # gate_up tiles: ceil(Wg_out/bo) x ceil(Wg_in/bi)          ...

[View in documentation](finegrained_fp8.py_docs.md)

### `gate_up_bias`

Occurrences: 1

Context: ...P8Linear default         self.register_parameter("gate_up_bias", None)         self.register_parameter("down_bia...

[View in documentation](finegrained_fp8.py_docs.md)

### `gate_up_proj`

Occurrences: 4

Context: ...f.hidden_dim, self.intermediate_dim          self.gate_up_proj = nn.Parameter(             torch.zeros(self.num_...

[View in documentation](finegrained_fp8.py_docs.md)

### `gate_up_proj_scale_inv`

Occurrences: 1

Context: ...byte weights             self.register_parameter("gate_up_proj_scale_inv", None)             self.register_parameter("down...

[View in documentation](finegrained_fp8.py_docs.md)

### `gate_up_proj_scales_inv`

Occurrences: 2

Context: ...u_scale_i = _ceil_div(Wg_in, bi)             self.gate_up_proj_scales_inv = nn.Parameter(                 torch.zeros(self....

[View in documentation](finegrained_fp8.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...rate import init_empty_weights   logger = logging.get_logger(__name__) try:     _FP8_DTYPE = torch.float8_e4m3...

[View in documentation](finegrained_fp8.py_docs.md)

### `get_submodule`

Occurrences: 1

Context: ...] if "." in name else name         module = model.get_submodule(name)          current_key_name_str = re.sub(r"\d...

[View in documentation](finegrained_fp8.py_docs.md)

### `grid`

Occurrences: 4

Context: ...(-1) // block_size, dtype=torch.float32)      def grid(meta):         return (triton.cdiv(x.numel(), met...

[View in documentation](finegrained_fp8.py_docs.md)

### `group_id`

Occurrences: 2

Context: ...  num_pid_in_group = GROUP_SIZE_M * num_pid_n     group_id = pid // num_pid_in_group     first_pid_m = group...

[View in documentation](finegrained_fp8.py_docs.md)

### `group_k`

Occurrences: 2

Context: ...size for block-wise quantization     group_n,     group_k,     # Stride for inputs and output     stride_am...

[View in documentation](finegrained_fp8.py_docs.md)

### `group_n`

Occurrences: 2

Context: ...     # Block size for block-wise quantization     group_n,     group_k,     # Stride for inputs and output ...

[View in documentation](finegrained_fp8.py_docs.md)

### `group_size_m`

Occurrences: 3

Context: ...oup     first_pid_m = group_id * GROUP_SIZE_M     group_size_m = min(num_pid_m - first_pid_m, GROUP_SIZE_M)     ...

[View in documentation](finegrained_fp8.py_docs.md)

### `gu_scale_i`

Occurrences: 2

Context: ...   gu_scale_o = _ceil_div(Wg_out, bo)             gu_scale_i = _ceil_div(Wg_in, bi)             self.gate_up_p...

[View in documentation](finegrained_fp8.py_docs.md)

### `gu_scale_o`

Occurrences: 2

Context: ...les: ceil(Wg_out/bo) x ceil(Wg_in/bi)             gu_scale_o = _ceil_div(Wg_out, bo)             gu_scale_i = ...

[View in documentation](finegrained_fp8.py_docs.md)

### `has_been_replaced`

Occurrences: 5

Context: ..._key_name=None,     quantization_config=None,     has_been_replaced=False, ):     iterator = list(model.named_paramet...

[View in documentation](finegrained_fp8.py_docs.md)

### `hidden_act`

Occurrences: 1

Context: ...our MoE block         self.act_fn = ACT2FN[config.hidden_act]      def forward(         self,         hidden_s...

[View in documentation](finegrained_fp8.py_docs.md)

### `hidden_dim`

Occurrences: 9

Context: ...e(     input_q: torch.Tensor,  # [batch, seq_len, hidden_dim]     weight_q: torch.Tensor,  # [out_features, hi...

[View in documentation](finegrained_fp8.py_docs.md)

### `hidden_size`

Occurrences: 1

Context: ...um_local_experts         self.hidden_dim = config.hidden_size         self.intermediate_dim = config.intermedia...

[View in documentation](finegrained_fp8.py_docs.md)

### `hidden_states`

Occurrences: 3

Context: ...dden_act]      def forward(         self,         hidden_states: torch.Tensor,         top_k_index: torch.Tensor,...

[View in documentation](finegrained_fp8.py_docs.md)

### `https`

Occurrences: 2

Context: ...or Fp8Quantize operations."     )   # Copied from https://huggingface.co/deepseek-ai/DeepSeek-V3/blob/mai...

[View in documentation](finegrained_fp8.py_docs.md)

### `in_features`

Occurrences: 11

Context: ...8_e4m3fn      def __init__(         self,         in_features: int,         out_features: int,         bias: bo...

[View in documentation](finegrained_fp8.py_docs.md)

### `index_add_`

Occurrences: 1

Context: ...den_states.dtype)             final_hidden_states.index_add_(0, token_idx, current_hidden_states.to(final_hidd...

[View in documentation](finegrained_fp8.py_docs.md)

### `index_select`

Occurrences: 1

Context: ...t_idx])             current_state = hidden_states.index_select(0, token_idx)             gate, up = self.linear(...

[View in documentation](finegrained_fp8.py_docs.md)

### `init_empty_weights`

Occurrences: 2

Context: ...ccelerate_available():     from accelerate import init_empty_weights   logger = logging.get_logger(__name__) try:     ...

[View in documentation](finegrained_fp8.py_docs.md)

### `input_block`

Occurrences: 2

Context: ...             # Extract current blocks             input_block = input_reshaped[:, n_start:n_end]             we...

[View in documentation](finegrained_fp8.py_docs.md)

### `input_dict`

Occurrences: 2

Context: ...reverse_op = Fp8Dequantize      def convert(self, input_dict: torch.Tensor, *, quant_config: dict[str, Any]) -...

[View in documentation](finegrained_fp8.py_docs.md)

### `input_q`

Occurrences: 9

Context: ...ch.compile def w8a8_block_fp8_matmul_compile(     input_q: torch.Tensor,  # [batch, seq_len, hidden_dim]   ...

[View in documentation](finegrained_fp8.py_docs.md)

### `input_reshaped`

Occurrences: 2

Context: ...pe[0]      # Reshape input for batched matmul     input_reshaped = input_q.view(-1, hidden_dim)  # [batch*seq_len,...

[View in documentation](finegrained_fp8.py_docs.md)

### `input_scale`

Occurrences: 4

Context: ...: torch.Tensor,  # [out_features, hidden_dim]     input_scale: torch.Tensor,  # [batch * seq_len, num_input_gro...

[View in documentation](finegrained_fp8.py_docs.md)

### `input_scale_reshaped`

Occurrences: 2

Context: ...1, hidden_dim)  # [batch*seq_len, hidden_dim]     input_scale_reshaped = input_scale.view(input_scale.shape[0], -1)  # [...

[View in documentation](finegrained_fp8.py_docs.md)

### `intermediate_dim`

Occurrences: 3

Context: ...self.hidden_dim = config.hidden_size         self.intermediate_dim = config.intermediate_size          Wg_out, Wg_in...

[View in documentation](finegrained_fp8.py_docs.md)

### `intermediate_size`

Occurrences: 1

Context: ...idden_size         self.intermediate_dim = config.intermediate_size          Wg_out, Wg_in = 2 * self.intermediate_di...

[View in documentation](finegrained_fp8.py_docs.md)

### `inv_scales`

Occurrences: 2

Context: ...ized = quantized.reshape(original_shape)          inv_scales = (1.0 / scales).to(torch.float32)  # shape: (*le...

[View in documentation](finegrained_fp8.py_docs.md)

### `is_accelerate_available`

Occurrences: 2

Context: ..._loading import ConversionOps from ..utils import is_accelerate_available, is_torch_accelerator_available, is_torch_availab...

[View in documentation](finegrained_fp8.py_docs.md)

### `is_contiguous`

Occurrences: 3

Context: ...> tuple[torch.Tensor, torch.Tensor]:     assert x.is_contiguous()     assert x.shape[-1] % block_size == 0     y ...

[View in documentation](finegrained_fp8.py_docs.md)

### `is_torch_accelerator_available`

Occurrences: 3

Context: ...nOps from ..utils import is_accelerate_available, is_torch_accelerator_available, is_torch_available, logging   if is_torch_availa...

[View in documentation](finegrained_fp8.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...lerate_available, is_torch_accelerator_available, is_torch_available, logging   if is_torch_available():     import to...

[View in documentation](finegrained_fp8.py_docs.md)

### `k_start`

Occurrences: 2

Context: ...None] < K - k * BLOCK_SIZE_K, other=0.0)          k_start = k * BLOCK_SIZE_K         offs_ks = k_start // g...

[View in documentation](finegrained_fp8.py_docs.md)

### `leading_shape`

Occurrences: 2

Context: ...pty (2D) or include num_experts/... (3D+)         leading_shape = value.shape[:-2]         rows_tiles = rows // b...

[View in documentation](finegrained_fp8.py_docs.md)

### `linear`

Occurrences: 7

Context: ...   """Triton-accelerated function used to perform linear operations (dot     product) on input tensors `A`...

[View in documentation](finegrained_fp8.py_docs.md)

### `lm_head`

Occurrences: 1

Context: ... FP8 versions."""     modules_to_not_convert += ["lm_head"]      if quantization_config.modules_to_not_conv...

[View in documentation](finegrained_fp8.py_docs.md)

### `m_end`

Occurrences: 3

Context: ...s_m):         m_start = i * block_size[0]         m_end = m_start + block_size[0]          for j in range...

[View in documentation](finegrained_fp8.py_docs.md)

### `m_start`

Occurrences: 4

Context: ...     for i in range(num_weight_blocks_m):         m_start = i * block_size[0]         m_end = m_start + blo...

[View in documentation](finegrained_fp8.py_docs.md)

### `max_abs`

Occurrences: 6

Context: ...at -3, block_n is at -1 after the reshape         max_abs = reshaped.abs().amax(dim=(-3, -1))         safe_...

[View in documentation](finegrained_fp8.py_docs.md)

### `modules_to_not_convert`

Occurrences: 11

Context: ...with_fp8_linear(     model,     tp_plan=None,     modules_to_not_convert=None,     current_key_name=None,     quantization...

[View in documentation](finegrained_fp8.py_docs.md)

### `n_end`

Occurrences: 3

Context: ...          n_start = j * block_size[1]             n_end = n_start + block_size[1]              # Extract ...

[View in documentation](finegrained_fp8.py_docs.md)

### `n_start`

Occurrences: 4

Context: ... for j in range(num_weight_blocks_n):             n_start = j * block_size[1]             n_end = n_start +...

[View in documentation](finegrained_fp8.py_docs.md)

### `named_parameters`

Occurrences: 1

Context: ...been_replaced=False, ):     iterator = list(model.named_parameters()).copy()     for name, empty_tensor in iterator:...

[View in documentation](finegrained_fp8.py_docs.md)

### `nan_to_num`

Occurrences: 1

Context: ...t = output + self.bias             output = torch.nan_to_num(output, nan=0.0)             return output.to(dty...

[View in documentation](finegrained_fp8.py_docs.md)

### `new_empty`

Occurrences: 2

Context: ...mpty_like(x, dtype=torch.float8_e4m3fn)     s = x.new_empty(*x.size()[:-1], x.size(-1) // block_size, dtype=t...

[View in documentation](finegrained_fp8.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...perts = top_k_weights.shape[1]         with torch.no_grad():             expert_mask = torch.nn.functional....

[View in documentation](finegrained_fp8.py_docs.md)

### `num_classes`

Occurrences: 1

Context: ...t_mask = torch.nn.functional.one_hot(top_k_index, num_classes=num_experts + 1)             expert_mask = expert...

[View in documentation](finegrained_fp8.py_docs.md)

### `num_experts`

Occurrences: 10

Context: ...        self.block_size = block_size         self.num_experts = config.num_local_experts         self.hidden_di...

[View in documentation](finegrained_fp8.py_docs.md)

### `num_input_groups`

Occurrences: 1

Context: ...  input_scale: torch.Tensor,  # [batch * seq_len, num_input_groups]     weight_scale: torch.Tensor,  # [num_weight_b...

[View in documentation](finegrained_fp8.py_docs.md)

### `num_local_experts`

Occurrences: 1

Context: ...ze = block_size         self.num_experts = config.num_local_experts         self.hidden_dim = config.hidden_size     ...

[View in documentation](finegrained_fp8.py_docs.md)

### `num_pid_in_group`

Occurrences: 3

Context: ...E_M)     num_pid_n = tl.cdiv(N, BLOCK_SIZE_N)     num_pid_in_group = GROUP_SIZE_M * num_pid_n     group_id = pid // ...

[View in documentation](finegrained_fp8.py_docs.md)

### `num_pid_m`

Occurrences: 2

Context: ...`C`.     """      pid = tl.program_id(axis=0)     num_pid_m = tl.cdiv(M, BLOCK_SIZE_M)     num_pid_n = tl.cdi...

[View in documentation](finegrained_fp8.py_docs.md)

### `num_pid_n`

Occurrences: 2

Context: ...s=0)     num_pid_m = tl.cdiv(M, BLOCK_SIZE_M)     num_pid_n = tl.cdiv(N, BLOCK_SIZE_N)     num_pid_in_group =...

[View in documentation](finegrained_fp8.py_docs.md)

### `num_weight_blocks_m`

Occurrences: 3

Context: ...input_groups]     weight_scale: torch.Tensor,  # [num_weight_blocks_m, num_weight_blocks_n]     block_size: Optional[tu...

[View in documentation](finegrained_fp8.py_docs.md)

### `num_weight_blocks_n`

Occurrences: 3

Context: ...ght_scale: torch.Tensor,  # [num_weight_blocks_m, num_weight_blocks_n]     block_size: Optional[tuple[int, int]] = None...

[View in documentation](finegrained_fp8.py_docs.md)

### `offs_am`

Occurrences: 3

Context: ...n = (pid % num_pid_in_group) // group_size_m      offs_am = (pid_m * BLOCK_SIZE_M + tl.arange(0, BLOCK_SIZE...

[View in documentation](finegrained_fp8.py_docs.md)

### `offs_bn`

Occurrences: 3

Context: ...LOCK_SIZE_M + tl.arange(0, BLOCK_SIZE_M)) % M     offs_bn = (pid_n * BLOCK_SIZE_N + tl.arange(0, BLOCK_SIZE...

[View in documentation](finegrained_fp8.py_docs.md)

### `offs_bsn`

Occurrences: 2

Context: ...bn)      As_ptrs = As + offs_am * stride_As_m     offs_bsn = offs_bn // group_n     Bs_ptrs = Bs + offs_bsn ...

[View in documentation](finegrained_fp8.py_docs.md)

### `offs_cm`

Occurrences: 3

Context: ...else:         c = accumulator.to(tl.float32)      offs_cm = pid_m * BLOCK_SIZE_M + tl.arange(0, BLOCK_SIZE_...

[View in documentation](finegrained_fp8.py_docs.md)

### `offs_cn`

Occurrences: 3

Context: ...m * BLOCK_SIZE_M + tl.arange(0, BLOCK_SIZE_M)     offs_cn = pid_n * BLOCK_SIZE_N + tl.arange(0, BLOCK_SIZE_...

[View in documentation](finegrained_fp8.py_docs.md)

### `offs_k`

Occurrences: 5

Context: ...LOCK_SIZE_N + tl.arange(0, BLOCK_SIZE_N)) % N     offs_k = tl.arange(0, BLOCK_SIZE_K)     a_ptrs = A + (of...

[View in documentation](finegrained_fp8.py_docs.md)

### `offs_ks`

Occurrences: 3

Context: ...=0.0)          k_start = k * BLOCK_SIZE_K         offs_ks = k_start // group_k         a_s = tl.load(As_ptr...

[View in documentation](finegrained_fp8.py_docs.md)

### `one_hot`

Occurrences: 1

Context: ...():             expert_mask = torch.nn.functional.one_hot(top_k_index, num_classes=num_experts + 1)        ...

[View in documentation](finegrained_fp8.py_docs.md)

### `ones_like`

Occurrences: 2

Context: ...max_abs = torch.where(max_abs > 0, max_abs, torch.ones_like(max_abs))          # Tile scale (we store inverse...

[View in documentation](finegrained_fp8.py_docs.md)

### `original_shape`

Occurrences: 2

Context: ...k_m         cols_tiles = cols // block_n          original_shape = value.shape         value_fp32 = value.to(torch...

[View in documentation](finegrained_fp8.py_docs.md)

### `out_dtype`

Occurrences: 1

Context: ...   scale_b=curr_weight_scale,                     out_dtype=output_dtype,                 )                 *...

[View in documentation](finegrained_fp8.py_docs.md)

### `out_features`

Occurrences: 17

Context: ..._len, hidden_dim]     weight_q: torch.Tensor,  # [out_features, hidden_dim]     input_scale: torch.Tensor,  # [b...

[View in documentation](finegrained_fp8.py_docs.md)

### `output_dtype`

Occurrences: 9

Context: ... Bs: torch.Tensor,     block_size: list[int],     output_dtype: torch.dtype = torch.float32, ) -> torch.Tensor: ...

[View in documentation](finegrained_fp8.py_docs.md)

### `output_dytpe`

Occurrences: 1

Context: ...hould         be 2-dim, e.g., [128, 128].         output_dytpe: The dtype of the returned tensor.     Returns:  ...

[View in documentation](finegrained_fp8.py_docs.md)

### `pid_m`

Occurrences: 3

Context: ... = min(num_pid_m - first_pid_m, GROUP_SIZE_M)     pid_m = first_pid_m + (pid % group_size_m)     pid_n = ...

[View in documentation](finegrained_fp8.py_docs.md)

### `pid_n`

Occurrences: 3

Context: ...   pid_m = first_pid_m + (pid % group_size_m)     pid_n = (pid % num_pid_in_group) // group_size_m      o...

[View in documentation](finegrained_fp8.py_docs.md)

### `program_id`

Occurrences: 2

Context: ...r, s_ptr, BLOCK_SIZE: tl.constexpr):     pid = tl.program_id(axis=0)     offs = pid * BLOCK_SIZE + tl.arange(0...

[View in documentation](finegrained_fp8.py_docs.md)

### `quant_config`

Occurrences: 8

Context: ...   def convert(self, input_dict: torch.Tensor, *, quant_config: dict[str, Any]) -> dict[str, torch.Tensor]:     ...

[View in documentation](finegrained_fp8.py_docs.md)

### `quantization_config`

Occurrences: 10

Context: ..._not_convert=None,     current_key_name=None,     quantization_config=None,     has_been_replaced=False, ):     iterato...

[View in documentation](finegrained_fp8.py_docs.md)

### `register_parameter`

Occurrences: 6

Context: ...ice)             )         else:             self.register_parameter("weight_scale_inv", None)          self.block_siz...

[View in documentation](finegrained_fp8.py_docs.md)

### `replace_with_fp8_linear`

Occurrences: 1

Context: .... TODO      return model, has_been_replaced   def replace_with_fp8_linear(     model,     modules_to_not_convert=None,     ...

[View in documentation](finegrained_fp8.py_docs.md)

### `reverse_op`

Occurrences: 3

Context: ...s, weight and scale out of a weight.     """      reverse_op: type[ConversionOps]      def __init__(self, bloc...

[View in documentation](finegrained_fp8.py_docs.md)

### `routing_weights`

Occurrences: 2

Context: ...scales_inv[expert_idx]             )              routing_weights = top_k_weights[token_idx, expert_idx].unsqueeze(...

[View in documentation](finegrained_fp8.py_docs.md)

### `rows_tiles`

Occurrences: 6

Context: ...         leading_shape = value.shape[:-2]         rows_tiles = rows // block_m         cols_tiles = cols // bl...

[View in documentation](finegrained_fp8.py_docs.md)

### `s_ptr`

Occurrences: 2

Context: ...py @triton.jit def act_quant_kernel(x_ptr, y_ptr, s_ptr, BLOCK_SIZE: tl.constexpr):     pid = tl.program_...

[View in documentation](finegrained_fp8.py_docs.md)

### `safe_max_abs`

Occurrences: 2

Context: ...x_abs = reshaped.abs().amax(dim=(-3, -1))         safe_max_abs = torch.where(max_abs > 0, max_abs, torch.ones_li...

[View in documentation](finegrained_fp8.py_docs.md)

### `scale_a`

Occurrences: 1

Context: ...            weight_block.t(),                     scale_a=torch.tensor(1, dtype=torch.float32, device=input...

[View in documentation](finegrained_fp8.py_docs.md)

### `scale_b`

Occurrences: 1

Context: ...at32, device=input_q.device),                     scale_b=curr_weight_scale,                     out_dtype=...

[View in documentation](finegrained_fp8.py_docs.md)

### `scale_in_features`

Occurrences: 2

Context: ...+ block_size[0] - 1) // block_size[0]             scale_in_features = (in_features + block_size[1] - 1) // block_size...

[View in documentation](finegrained_fp8.py_docs.md)

### `scale_inv`

Occurrences: 3

Context: ...weight._local_tensor.contiguous()                 scale_inv = self.weight_scale_inv._local_tensor.contiguous(...

[View in documentation](finegrained_fp8.py_docs.md)

### `scale_key`

Occurrences: 3

Context: ...   if target_keys.endswith("weight"):             scale_key = target_keys.rsplit(".", 1)[0] + ".weight_scale_...

[View in documentation](finegrained_fp8.py_docs.md)

### `scale_out_features`

Occurrences: 2

Context: ...  if self.weight.element_size() == 1:             scale_out_features = (out_features + block_size[0] - 1) // block_siz...

[View in documentation](finegrained_fp8.py_docs.md)

### `scales_broadcast`

Occurrences: 2

Context: ...ales shape: (..., rows_tiles, cols_tiles)         scales_broadcast = scales.unsqueeze(-1).unsqueeze(-3)  # -> (..., ...

[View in documentation](finegrained_fp8.py_docs.md)

### `seq_len`

Occurrences: 8

Context: ...ul_compile(     input_q: torch.Tensor,  # [batch, seq_len, hidden_dim]     weight_q: torch.Tensor,  # [out_...

[View in documentation](finegrained_fp8.py_docs.md)

### `set_submodule`

Occurrences: 2

Context: ...= empty_tensor.size(-1)                     model.set_submodule(                         name,                   ...

[View in documentation](finegrained_fp8.py_docs.md)

### `stride_ak`

Occurrences: 3

Context: ...# Stride for inputs and output     stride_am,     stride_ak,     stride_bk,     stride_bn,     stride_cm,    ...

[View in documentation](finegrained_fp8.py_docs.md)

### `stride_am`

Occurrences: 2

Context: ...  group_k,     # Stride for inputs and output     stride_am,     stride_ak,     stride_bk,     stride_bn,    ...

[View in documentation](finegrained_fp8.py_docs.md)

### `stride_bk`

Occurrences: 3

Context: ...puts and output     stride_am,     stride_ak,     stride_bk,     stride_bn,     stride_cm,     stride_cn,    ...

[View in documentation](finegrained_fp8.py_docs.md)

### `stride_bn`

Occurrences: 2

Context: ...     stride_am,     stride_ak,     stride_bk,     stride_bn,     stride_cm,     stride_cn,     stride_As_m,  ...

[View in documentation](finegrained_fp8.py_docs.md)

### `stride_cm`

Occurrences: 2

Context: ...     stride_ak,     stride_bk,     stride_bn,     stride_cm,     stride_cn,     stride_As_m,     stride_As_k,...

[View in documentation](finegrained_fp8.py_docs.md)

### `stride_cn`

Occurrences: 2

Context: ...     stride_bk,     stride_bn,     stride_cm,     stride_cn,     stride_As_m,     stride_As_k,     stride_Bs_...

[View in documentation](finegrained_fp8.py_docs.md)

### `target_keys`

Occurrences: 6

Context: ...ey/value (value may be wrapped in a list)         target_keys, value = tuple(input_dict.items())[0]         val...

[View in documentation](finegrained_fp8.py_docs.md)

### `token_idx`

Occurrences: 4

Context: ..._experts:                 continue             _, token_idx = torch.where(expert_mask[expert_idx])           ...

[View in documentation](finegrained_fp8.py_docs.md)

### `top_k_index`

Occurrences: 2

Context: ...elf,         hidden_states: torch.Tensor,         top_k_index: torch.Tensor,         top_k_weights: torch.Tenso...

[View in documentation](finegrained_fp8.py_docs.md)

### `top_k_weights`

Occurrences: 3

Context: ...ensor,         top_k_index: torch.Tensor,         top_k_weights: torch.Tensor,     ) -> torch.Tensor:         fin...

[View in documentation](finegrained_fp8.py_docs.md)

### `torch`

Occurrences: 88

Context: ...le, logging   if is_torch_available():     import torch     import torch.nn as nn     import triton     i...

[View in documentation](finegrained_fp8.py_docs.md)

### `torch.nn`

Occurrences: 4

Context: ...is_torch_available():     import torch     import torch.nn as nn     import triton     import triton.languag...

[View in documentation](finegrained_fp8.py_docs.md)

### `torch_accelerator_module`

Occurrences: 6

Context: ...h_accelerator_available() else "cuda"             torch_accelerator_module = getattr(torch, device_type, torch.cuda)        ...

[View in documentation](finegrained_fp8.py_docs.md)

### `tp_plan`

Occurrences: 2

Context: ...e... def _replace_with_fp8_linear(     model,     tp_plan=None,     modules_to_not_convert=None,     curren...

[View in documentation](finegrained_fp8.py_docs.md)

### `triton`

Occurrences: 13

Context: ...import torch     import torch.nn as nn     import triton     import triton.language as tl     from torch.n...

[View in documentation](finegrained_fp8.py_docs.md)

### `triton.language`

Occurrences: 1

Context: ...mport torch.nn as nn     import triton     import triton.language as tl     from torch.nn import functional as F  i...

[View in documentation](finegrained_fp8.py_docs.md)

### `typing`

Occurrences: 1

Context: ...port re from collections.abc import Sequence from typing import Any, Optional, Union  from ..core_model_lo...

[View in documentation](finegrained_fp8.py_docs.md)

### `w8a8_block_fp8_matmul_compile`

Occurrences: 1

Context: ...he triton version, for testing @torch.compile def w8a8_block_fp8_matmul_compile(     input_q: torch.Tensor,  # [batch, seq_len, h...

[View in documentation](finegrained_fp8.py_docs.md)

### `w8a8_block_fp8_matmul_triton`

Occurrences: 3

Context: ...] < N)     tl.store(c_ptrs, c, mask=c_mask)   def w8a8_block_fp8_matmul_triton(     A: torch.Tensor,     B: torch.Tensor,     As...

[View in documentation](finegrained_fp8.py_docs.md)

### `warning_once`

Occurrences: 1

Context: ...MAX = -127, 127     _FP8_IS_INT = True     logger.warning_once(         "torch.float8_e4m3fn not available; fall...

[View in documentation](finegrained_fp8.py_docs.md)

### `weight_block`

Occurrences: 2

Context: ...ck = input_reshaped[:, n_start:n_end]             weight_block = weight_q[m_start:m_end, n_start:n_end]         ...

[View in documentation](finegrained_fp8.py_docs.md)

### `weight_block_size`

Occurrences: 5

Context: ...                   block_size=quantization_config.weight_block_size,                             device=empty_tensor....

[View in documentation](finegrained_fp8.py_docs.md)

### `weight_q`

Occurrences: 4

Context: ...torch.Tensor,  # [batch, seq_len, hidden_dim]     weight_q: torch.Tensor,  # [out_features, hidden_dim]     ...

[View in documentation](finegrained_fp8.py_docs.md)

### `weight_scale`

Occurrences: 3

Context: ...ensor,  # [batch * seq_len, num_input_groups]     weight_scale: torch.Tensor,  # [num_weight_blocks_m, num_weigh...

[View in documentation](finegrained_fp8.py_docs.md)

### `weight_scale_inv`

Occurrences: 8

Context: ...ck_size[1] - 1) // block_size[1]             self.weight_scale_inv = nn.Parameter(                 torch.empty(scale...

[View in documentation](finegrained_fp8.py_docs.md)

### `x_ptr`

Occurrences: 2

Context: ...erence/kernel.py @triton.jit def act_quant_kernel(x_ptr, y_ptr, s_ptr, BLOCK_SIZE: tl.constexpr):     pid...

[View in documentation](finegrained_fp8.py_docs.md)

### `y_ptr`

Occurrences: 3

Context: ...kernel.py @triton.jit def act_quant_kernel(x_ptr, y_ptr, s_ptr, BLOCK_SIZE: tl.constexpr):     pid = tl.p...

[View in documentation](finegrained_fp8.py_docs.md)

### `zeros_like`

Occurrences: 1

Context: ...torch.Tensor:         final_hidden_states = torch.zeros_like(hidden_states)         num_experts = top_k_weight...

[View in documentation](finegrained_fp8.py_docs.md)

