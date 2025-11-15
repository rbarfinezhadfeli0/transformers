# Keywords: mxfp4.py

**File**: `src/transformers/integrations/mxfp4.py`
**Keywords extracted**: 147

---

## Keyword Index

### `FlexCtx`

Occurrences: 3

Context: ...Mxfp4GptOssExperts`.     """     PrecisionConfig, FlexCtx, InFlexData = (         triton_kernels_hub.matmul...

[View in documentation](mxfp4.py_docs.md)

### `FnSpecs`

Occurrences: 3

Context: ...gather_idx, scatter_idx) -> torch.Tensor:         FnSpecs, FusedActivation, matmul_ogs = (             trit...

[View in documentation](mxfp4.py_docs.md)

### `FusedActivation`

Occurrences: 3

Context: ...x, scatter_idx) -> torch.Tensor:         FnSpecs, FusedActivation, matmul_ogs = (             triton_kernels_hub.ma...

[View in documentation](mxfp4.py_docs.md)

### `GPT_OSS`

Occurrences: 4

Context: ...return     # other: CPU     yield   # Copied from GPT_OSS repo and vllm def quantize_to_mxfp4(w, triton_ker...

[View in documentation](mxfp4.py_docs.md)

### `GatherIndx`

Occurrences: 3

Context: ...   logits,     n_expts_act, ):     import os      GatherIndx, RoutingData, ScatterIndx, compute_expt_data_torc...

[View in documentation](mxfp4.py_docs.md)

### `GptOssExperts`

Occurrences: 1

Context: ...continue         if module.__class__.__name__ == "GptOssExperts" and not quantization_config.dequantize:         ...

[View in documentation](mxfp4.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2025 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](mxfp4.py_docs.md)

### `InFlexData`

Occurrences: 3

Context: ...ssExperts`.     """     PrecisionConfig, FlexCtx, InFlexData = (         triton_kernels_hub.matmul_ogs.Precisi...

[View in documentation](mxfp4.py_docs.md)

### `MethodType`

Occurrences: 2

Context: ..._config.dequantize:             from types import MethodType              module.forward = MethodType(mlp_forw...

[View in documentation](mxfp4.py_docs.md)

### `Mxfp4GptOssExperts`

Occurrences: 3

Context: ...  return out.transpose(1, 2).contiguous()   class Mxfp4GptOssExperts(nn.Module):     def __init__(self, config):      ...

[View in documentation](mxfp4.py_docs.md)

### `PrecisionConfig`

Occurrences: 3

Context: ... load them into `Mxfp4GptOssExperts`.     """     PrecisionConfig, FlexCtx, InFlexData = (         triton_kernels_h...

[View in documentation](mxfp4.py_docs.md)

### `RoutingData`

Occurrences: 3

Context: ...   n_expts_act, ):     import os      GatherIndx, RoutingData, ScatterIndx, compute_expt_data_torch = (        ...

[View in documentation](mxfp4.py_docs.md)

### `ScatterIndx`

Occurrences: 3

Context: ...t, ):     import os      GatherIndx, RoutingData, ScatterIndx, compute_expt_data_torch = (         triton_kerne...

[View in documentation](mxfp4.py_docs.md)

### `StridedLayout`

Occurrences: 3

Context: ...ut = triton_kernels_hub.tensor_details.layout     StridedLayout = triton_kernels_hub.tensor_details.layout.Stride...

[View in documentation](mxfp4.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...()   class Mxfp4GptOssExperts(nn.Module):     def __init__(self, config):         super().__init__()        ...

[View in documentation](mxfp4.py_docs.md)

### `_replace_with_mxfp4_linear`

Occurrences: 3

Context: ...ttr(module, blocks_attr)         del blocks   def _replace_with_mxfp4_linear(     model,     modules_to_not_convert=None,     ...

[View in documentation](mxfp4.py_docs.md)

### `accelerate`

Occurrences: 1

Context: ...import nn  if is_accelerate_available():     from accelerate import init_empty_weights  import re from context...

[View in documentation](mxfp4.py_docs.md)

### `batch_size`

Occurrences: 2

Context: ...routing = triton_kernels_hub.routing.routing      batch_size = hidden_states.shape[0]     hidden_states = hidd...

[View in documentation](mxfp4.py_docs.md)

### `blocks_attr`

Occurrences: 7

Context: ...       device_mesh,                 )             blocks_attr = f"{proj}_blocks"             scales_attr = f"{p...

[View in documentation](mxfp4.py_docs.md)

### `casting_dtype`

Occurrences: 6

Context: ...)     empty_param = kwargs.get("empty_param")     casting_dtype = kwargs.get("casting_dtype")     to_contiguous =...

[View in documentation](mxfp4.py_docs.md)

### `ckpt`

Occurrences: 1

Context: ...ks_attr)  # at this point values were loaded from ckpt     scales = getattr(module, scales_attr)     # C...

[View in documentation](mxfp4.py_docs.md)

### `compute_expt_data_torch`

Occurrences: 3

Context: ...ort os      GatherIndx, RoutingData, ScatterIndx, compute_expt_data_torch = (         triton_kernels_hub.routing.GatherIndx...

[View in documentation](mxfp4.py_docs.md)

### `contextlib`

Occurrences: 1

Context: ...elerate import init_empty_weights  import re from contextlib import contextmanager   logger = logging.get_logg...

[View in documentation](mxfp4.py_docs.md)

### `contextmanager`

Occurrences: 2

Context: ...t_empty_weights  import re from contextlib import contextmanager   logger = logging.get_logger(__name__)  FP4_VALU...

[View in documentation](mxfp4.py_docs.md)

### `convert_gpt_oss`

Occurrences: 1

Context: ..."     This transforms the weights obtained using `convert_gpt_oss.py` to load them into `Mxfp4GptOssExperts`.     "...

[View in documentation](mxfp4.py_docs.md)

### `convert_layout`

Occurrences: 4

Context: ...ensors depending on the hardware     """     FP4, convert_layout, wrap_torch_tensor = (         triton_kernels_hub...

[View in documentation](mxfp4.py_docs.md)

### `convert_moe_packed_tensors`

Occurrences: 2

Context: ...DO: Add absolute link when the repo is public def convert_moe_packed_tensors(     blocks,     scales,     *,     dtype: torch....

[View in documentation](mxfp4.py_docs.md)

### `current_accelerator`

Occurrences: 1

Context: ...u":             target_device = torch.accelerator.current_accelerator().type if hasattr(torch, "accelerator") else "cud...

[View in documentation](mxfp4.py_docs.md)

### `current_key_name`

Occurrences: 12

Context: ...ed_out, router_logits   def should_convert_module(current_key_name, patterns):     current_key_name_str = ".".join(c...

[View in documentation](mxfp4.py_docs.md)

### `current_key_name_str`

Occurrences: 3

Context: ...d_convert_module(current_key_name, patterns):     current_key_name_str = ".".join(current_key_name)     if not any(     ...

[View in documentation](mxfp4.py_docs.md)

### `dequantize`

Occurrences: 4

Context: ...    ):         return True     return False   def dequantize(module, param_name, param_value, target_device, d...

[View in documentation](mxfp4.py_docs.md)

### `dev_type`

Occurrences: 3

Context: ...str):             dev = torch.device(dev)         dev_type = getattr(dev, "type", None)         if dev_type ...

[View in documentation](mxfp4.py_docs.md)

### `device_mesh`

Occurrences: 8

Context: ...to_contiguous")     rank = kwargs.get("rank")     device_mesh = kwargs.get("device_mesh")      for proj in ["ga...

[View in documentation](mxfp4.py_docs.md)

### `down_proj`

Occurrences: 2

Context: ...        intermediate_cache1,                 self.down_proj,                 self.down_proj_bias.to(torch.flo...

[View in documentation](mxfp4.py_docs.md)

### `down_proj_bias`

Occurrences: 2

Context: ...      requires_grad=False,         )         self.down_proj_bias = nn.Parameter(             torch.zeros(self.num_...

[View in documentation](mxfp4.py_docs.md)

### `down_proj_blocks`

Occurrences: 1

Context: ...t32), requires_grad=False         )          self.down_proj_blocks = nn.Parameter(             torch.zeros((self.num...

[View in documentation](mxfp4.py_docs.md)

### `down_proj_precision_config`

Occurrences: 2

Context: ...gate_up_proj_precision_config = None         self.down_proj_precision_config = None         self.limit = getattr(config, "swig...

[View in documentation](mxfp4.py_docs.md)

### `down_proj_scales`

Occurrences: 1

Context: ...      requires_grad=False,         )         self.down_proj_scales = nn.Parameter(             torch.zeros(self.num_...

[View in documentation](mxfp4.py_docs.md)

### `downcast_to_mxfp_torch`

Occurrences: 3

Context: ...def quantize_to_mxfp4(w, triton_kernels_hub):     downcast_to_mxfp_torch = triton_kernels_hub.numerics_details.mxfp.downca...

[View in documentation](mxfp4.py_docs.md)

### `dq_param_name`

Occurrences: 2

Context: ...e(module, param_name, param_value, target_device, dq_param_name, **kwargs):     from ..integrations.tensor_parall...

[View in documentation](mxfp4.py_docs.md)

### `dst_indx`

Occurrences: 2

Context: ...ather_indx = GatherIndx(src_indx=topk_indx.int(), dst_indx=gate_indx.int())         scatter_indx = ScatterIn...

[View in documentation](mxfp4.py_docs.md)

### `empty_cache`

Occurrences: 2

Context: ...da.is_available():                     torch.cuda.empty_cache()                 elif target_device == "cpu" and...

[View in documentation](mxfp4.py_docs.md)

### `empty_param`

Occurrences: 6

Context: ...ibute_module      model = kwargs.get("model")     empty_param = kwargs.get("empty_param")     casting_dtype = k...

[View in documentation](mxfp4.py_docs.md)

### `expt_data`

Occurrences: 2

Context: ...te_indx.int(), dst_indx=topk_indx.int())          expt_data = compute_expt_data_torch(hist, n_local_experts, ...

[View in documentation](mxfp4.py_docs.md)

### `expt_indx`

Occurrences: 17

Context: ... return tk_val, tk_indx.int()          expt_scal, expt_indx = topk(logits, n_expts_act)         expt_scal = t...

[View in documentation](mxfp4.py_docs.md)

### `expt_scal`

Occurrences: 8

Context: ...            return tk_val, tk_indx.int()          expt_scal, expt_indx = topk(logits, n_expts_act)         ex...

[View in documentation](mxfp4.py_docs.md)

### `flex_ctx`

Occurrences: 1

Context: ...       PrecisionConfig(weight_scale=weight_scale, flex_ctx=FlexCtx(rhs_data=InFlexData())),         )       ...

[View in documentation](mxfp4.py_docs.md)

### `forward`

Occurrences: 3

Context: ..., dequantizing and makes them compatible with the forward     pass of GPT_OSS.     """     import math     ...

[View in documentation](mxfp4.py_docs.md)

### `fused_activation`

Occurrences: 1

Context: ...fig,                 gammas=None,                 fused_activation=act,             )              intermediate_cach...

[View in documentation](mxfp4.py_docs.md)

### `gate_indx`

Occurrences: 6

Context: ...t(expt_indx, stable=True).to(torch.int32)         gate_indx = torch.argsort(topk_indx).to(torch.int32)       ...

[View in documentation](mxfp4.py_docs.md)

### `gate_scal`

Occurrences: 3

Context: ...ision_config,                 gammas=routing_data.gate_scal,             )         return intermediate_cache3...

[View in documentation](mxfp4.py_docs.md)

### `gate_up_proj`

Occurrences: 4

Context: ...              hidden_states,                 self.gate_up_proj,                 self.gate_up_proj_bias.to(torch....

[View in documentation](mxfp4.py_docs.md)

### `gate_up_proj_bias`

Occurrences: 2

Context: ...      requires_grad=False,         )         self.gate_up_proj_bias = nn.Parameter(             torch.zeros(self.num_...

[View in documentation](mxfp4.py_docs.md)

### `gate_up_proj_blocks`

Occurrences: 1

Context: ...lf.hidden_size = config.hidden_size          self.gate_up_proj_blocks = nn.Parameter(             torch.zeros(self.num_...

[View in documentation](mxfp4.py_docs.md)

### `gate_up_proj_precision_config`

Occurrences: 2

Context: ...getattr(config, "swiglu_limit", 7.0)         self.gate_up_proj_precision_config = None         self.down_proj_precision_config = ...

[View in documentation](mxfp4.py_docs.md)

### `gate_up_proj_scales`

Occurrences: 1

Context: ...      requires_grad=False,         )         self.gate_up_proj_scales = nn.Parameter(             torch.zeros(self.num_...

[View in documentation](mxfp4.py_docs.md)

### `gather_idx`

Occurrences: 4

Context: ...(self, hidden_states: torch.Tensor, routing_data, gather_idx, scatter_idx) -> torch.Tensor:         FnSpecs, F...

[View in documentation](mxfp4.py_docs.md)

### `gather_indx`

Occurrences: 3

Context: ...2),                 routing_data,                 gather_indx=gather_idx,                 precision_config=self...

[View in documentation](mxfp4.py_docs.md)

### `get_kernel`

Occurrences: 2

Context: ...eturn model     else:         from kernels import get_kernel          global triton_kernels_hub         triton...

[View in documentation](mxfp4.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...ntextlib import contextmanager   logger = logging.get_logger(__name__)  FP4_VALUES = [     +0.0,     +0.5,    ...

[View in documentation](mxfp4.py_docs.md)

### `get_world_size`

Occurrences: 1

Context: ...s.device):         world_size = torch.distributed.get_world_size()         rank = int(os.environ.get("LOCAL_RANK",...

[View in documentation](mxfp4.py_docs.md)

### `has_been_replaced`

Occurrences: 8

Context: ..._key_name=None,     quantization_config=None,     has_been_replaced=False,     config=None, ):     if current_key_nam...

[View in documentation](mxfp4.py_docs.md)

### `hidden_dim`

Occurrences: 2

Context: ...en_states = hidden_states.reshape(-1, self.router.hidden_dim)     router_logits = nn.functional.linear(hidden_...

[View in documentation](mxfp4.py_docs.md)

### `hidden_size`

Occurrences: 9

Context: ...iate_size = config.intermediate_size         self.hidden_size = config.hidden_size          self.gate_up_proj_b...

[View in documentation](mxfp4.py_docs.md)

### `hidden_states`

Occurrences: 9

Context: ...nfig, "swiglu_limit", 7.0)      def forward(self, hidden_states: torch.Tensor, routing_data, gather_idx, scatter_...

[View in documentation](mxfp4.py_docs.md)

### `hit_experts`

Occurrences: 2

Context: ...orch(hist, n_local_experts, n_gates_pad)          hit_experts = n_expts_act     return RoutingData(gate_scal, h...

[View in documentation](mxfp4.py_docs.md)

### `idx_hi`

Occurrences: 3

Context: ...     idx_lo = (blk & 0x0F).to(torch.long)         idx_hi = (blk >> 4).to(torch.long)          sub = out[r0...

[View in documentation](mxfp4.py_docs.md)

### `idx_lo`

Occurrences: 3

Context: ...r0:r1]          # nibble indices -> int64         idx_lo = (blk & 0x0F).to(torch.long)         idx_hi = (b...

[View in documentation](mxfp4.py_docs.md)

### `init_empty_weights`

Occurrences: 2

Context: ...ccelerate_available():     from accelerate import init_empty_weights  import re from contextlib import contextmanager ...

[View in documentation](mxfp4.py_docs.md)

### `intermediate_size`

Occurrences: 11

Context: ...m_experts = config.num_local_experts         self.intermediate_size = config.intermediate_size         self.hidden_si...

[View in documentation](mxfp4.py_docs.md)

### `is_accelerate_available`

Occurrences: 2

Context: ...mitations under the License.  from ..utils import is_accelerate_available, is_torch_available, is_torch_xpu_available, logg...

[View in documentation](mxfp4.py_docs.md)

### `is_available`

Occurrences: 3

Context: ...PU if so     if not blocks.is_cuda and torch.cuda.is_available():         blocks = blocks.cuda()         scales ...

[View in documentation](mxfp4.py_docs.md)

### `is_cuda`

Occurrences: 1

Context: ...e on CPU, and move to GPU if so     if not blocks.is_cuda and torch.cuda.is_available():         blocks = b...

[View in documentation](mxfp4.py_docs.md)

### `is_initialized`

Occurrences: 1

Context: ...uted as dist      if dist.is_available() and dist.is_initialized() and hasattr(self, "_is_hooked"):         routin...

[View in documentation](mxfp4.py_docs.md)

### `is_torch_available`

Occurrences: 3

Context: ...se.  from ..utils import is_accelerate_available, is_torch_available, is_torch_xpu_available, logging   if is_torch_av...

[View in documentation](mxfp4.py_docs.md)

### `is_torch_xpu_available`

Occurrences: 3

Context: ...port is_accelerate_available, is_torch_available, is_torch_xpu_available, logging   if is_torch_available():     import to...

[View in documentation](mxfp4.py_docs.md)

### `kernels`

Occurrences: 4

Context: ...)          # need to overwrite the shapes for the kernels         if proj == "gate_up_proj":             tr...

[View in documentation](mxfp4.py_docs.md)

### `lm_head`

Occurrences: 1

Context: .../triton_kernels")      modules_to_not_convert = ["lm_head"] if modules_to_not_convert is None else modules_...

[View in documentation](mxfp4.py_docs.md)

### `load_and_swizzle_mxfp4`

Occurrences: 1

Context: ...               delattr(module, scales_attr)   def load_and_swizzle_mxfp4(module, param_name, param_value, target_device, t...

[View in documentation](mxfp4.py_docs.md)

### `local_expert_end`

Occurrences: 3

Context: ...cal_expert_start = rank * n_local_experts         local_expert_end = (rank + 1) * n_local_experts          n_gates_p...

[View in documentation](mxfp4.py_docs.md)

### `local_expert_start`

Occurrences: 4

Context: ...local_experts = n_expts_tot // world_size         local_expert_start = rank * n_local_experts         local_expert_end...

[View in documentation](mxfp4.py_docs.md)

### `local_experts`

Occurrences: 5

Context: ... "meta" and scales.device.type != "meta":         local_experts = blocks.size(0)         if proj == "gate_up_proj...

[View in documentation](mxfp4.py_docs.md)

### `math`

Occurrences: 2

Context: ...e forward     pass of GPT_OSS.     """     import math      # Check if blocks and scales are on CPU, and...

[View in documentation](mxfp4.py_docs.md)

### `matmul_ogs`

Occurrences: 10

Context: ...> torch.Tensor:         FnSpecs, FusedActivation, matmul_ogs = (             triton_kernels_hub.matmul_ogs.FnS...

[View in documentation](mxfp4.py_docs.md)

### `mlp_forward`

Occurrences: 2

Context: ...erts, expt_data), gather_indx, scatter_indx   def mlp_forward(self, hidden_states):     import torch.distribute...

[View in documentation](mxfp4.py_docs.md)

### `modules_to_not_convert`

Occurrences: 13

Context: ...   def _replace_with_mxfp4_linear(     model,     modules_to_not_convert=None,     current_key_name=None,     quantization...

[View in documentation](mxfp4.py_docs.md)

### `mx_axis`

Occurrences: 1

Context: ..._opts = layout.make_default_matmul_mxfp4_w_layout(mx_axis=1)     w = convert_layout(wrap_torch_tensor(w, dt...

[View in documentation](mxfp4.py_docs.md)

### `n_expts_act`

Occurrences: 4

Context: ...is public def routing_torch_dist(     logits,     n_expts_act, ):     import os      GatherIndx, RoutingData, S...

[View in documentation](mxfp4.py_docs.md)

### `n_expts_tot`

Occurrences: 4

Context: ... = -1          n_tokens = logits.shape[0]         n_expts_tot = logits.shape[1]          n_local_experts = n_ex...

[View in documentation](mxfp4.py_docs.md)

### `n_gates_pad`

Occurrences: 2

Context: ...xpert_end = (rank + 1) * n_local_experts          n_gates_pad = n_tokens * n_expts_act          def topk(vals, ...

[View in documentation](mxfp4.py_docs.md)

### `n_local_experts`

Occurrences: 5

Context: ...0]         n_expts_tot = logits.shape[1]          n_local_experts = n_expts_tot // world_size         local_expert_...

[View in documentation](mxfp4.py_docs.md)

### `n_tokens`

Occurrences: 2

Context: ..._RANK", "0"))         replace_value = -1          n_tokens = logits.shape[0]         n_expts_tot = logits.sh...

[View in documentation](mxfp4.py_docs.md)

### `named_children`

Occurrences: 1

Context: ...rent_key_name = []      for name, module in model.named_children():         current_key_name.append(name)         ...

[View in documentation](mxfp4.py_docs.md)

### `num_experts`

Occurrences: 7

Context: ...config):         super().__init__()          self.num_experts = config.num_local_experts         self.intermedi...

[View in documentation](mxfp4.py_docs.md)

### `num_local_experts`

Occurrences: 1

Context: ...r().__init__()          self.num_experts = config.num_local_experts         self.intermediate_size = config.intermedi...

[View in documentation](mxfp4.py_docs.md)

### `numerics_details`

Occurrences: 1

Context: ...:     downcast_to_mxfp_torch = triton_kernels_hub.numerics_details.mxfp.downcast_to_mxfp_torch     w, w_scale = down...

[View in documentation](mxfp4.py_docs.md)

### `on_device`

Occurrences: 5

Context: ...-3.0,     -4.0,     -6.0, ]   @contextmanager def on_device(dev):     if is_torch_available():         import...

[View in documentation](mxfp4.py_docs.md)

### `param_name`

Occurrences: 10

Context: ...rn True     return False   def dequantize(module, param_name, param_value, target_device, dq_param_name, **kwa...

[View in documentation](mxfp4.py_docs.md)

### `param_value`

Occurrences: 7

Context: ...return False   def dequantize(module, param_name, param_value, target_device, dq_param_name, **kwargs):     fro...

[View in documentation](mxfp4.py_docs.md)

### `precision_config`

Occurrences: 2

Context: ...          gather_indx=gather_idx,                 precision_config=self.gate_up_proj_precision_config,              ...

[View in documentation](mxfp4.py_docs.md)

### `prefix_shape`

Occurrences: 4

Context: ..._VALUES, dtype=dtype, device=blocks.device)      *prefix_shape, G, B = blocks.shape     rows_total = math.prod(p...

[View in documentation](mxfp4.py_docs.md)

### `quantization_config`

Occurrences: 9

Context: ..._not_convert=None,     current_key_name=None,     quantization_config=None,     has_been_replaced=False,     config=Non...

[View in documentation](mxfp4.py_docs.md)

### `quantize_to_mxfp4`

Occurrences: 1

Context: ...  yield   # Copied from GPT_OSS repo and vllm def quantize_to_mxfp4(w, triton_kernels_hub):     downcast_to_mxfp_torc...

[View in documentation](mxfp4.py_docs.md)

### `replace_value`

Occurrences: 7

Context: ... = int(os.environ.get("LOCAL_RANK", "0"))         replace_value = -1          n_tokens = logits.shape[0]         ...

[View in documentation](mxfp4.py_docs.md)

### `replace_with_mxfp4_linear`

Occurrences: 1

Context: ...pop(-1)     return model, has_been_replaced   def replace_with_mxfp4_linear(     model,     modules_to_not_convert=None,     ...

[View in documentation](mxfp4.py_docs.md)

### `requires_grad`

Occurrences: 7

Context: ...n_size // 32, 16, dtype=torch.uint8),             requires_grad=False,         )         self.gate_up_proj_scales...

[View in documentation](mxfp4.py_docs.md)

### `rhs_data`

Occurrences: 1

Context: ...onfig(weight_scale=weight_scale, flex_ctx=FlexCtx(rhs_data=InFlexData())),         )          # delete block...

[View in documentation](mxfp4.py_docs.md)

### `routed_out`

Occurrences: 4

Context: ... = routing(router_logits, self.router.top_k)      routed_out = self.experts(hidden_states, routing_data, gathe...

[View in documentation](mxfp4.py_docs.md)

### `router_logits`

Occurrences: 4

Context: ...en_states.reshape(-1, self.router.hidden_dim)     router_logits = nn.functional.linear(hidden_states, self.router...

[View in documentation](mxfp4.py_docs.md)

### `routing_data`

Occurrences: 6

Context: ...   def forward(self, hidden_states: torch.Tensor, routing_data, gather_idx, scatter_idx) -> torch.Tensor:       ...

[View in documentation](mxfp4.py_docs.md)

### `routing_torch_dist`

Occurrences: 2

Context: ...DO: Add absolute link when the repo is public def routing_torch_dist(     logits,     n_expts_act, ):     import os   ...

[View in documentation](mxfp4.py_docs.md)

### `rows_per_chunk`

Occurrences: 3

Context: ...  *,     dtype: torch.dtype = torch.bfloat16,     rows_per_chunk: int = 32768 * 1024,  # TODO these values are not...

[View in documentation](mxfp4.py_docs.md)

### `rows_total`

Occurrences: 6

Context: ...vice)      *prefix_shape, G, B = blocks.shape     rows_total = math.prod(prefix_shape) * G      blocks = block...

[View in documentation](mxfp4.py_docs.md)

### `scales_attr`

Occurrences: 7

Context: ...       blocks_attr = f"{proj}_blocks"             scales_attr = f"{proj}_scales"             setattr(module, pa...

[View in documentation](mxfp4.py_docs.md)

### `scatter_idx`

Occurrences: 4

Context: ...n_states: torch.Tensor, routing_data, gather_idx, scatter_idx) -> torch.Tensor:         FnSpecs, FusedActivatio...

[View in documentation](mxfp4.py_docs.md)

### `scatter_indx`

Occurrences: 3

Context: ...2),                 routing_data,                 scatter_indx=scatter_idx,                 precision_config=sel...

[View in documentation](mxfp4.py_docs.md)

### `shard_and_distribute_module`

Occurrences: 4

Context: ...):     from ..integrations.tensor_parallel import shard_and_distribute_module      model = kwargs.get("model")     empty_param ...

[View in documentation](mxfp4.py_docs.md)

### `should_convert_module`

Occurrences: 2

Context: ...n_dim)     return routed_out, router_logits   def should_convert_module(current_key_name, patterns):     current_key_name...

[View in documentation](mxfp4.py_docs.md)

### `sort_indices`

Occurrences: 2

Context: ...rch.softmax(expt_scal, dim=-1)         expt_indx, sort_indices = torch.sort(expt_indx, dim=1)         expt_scal ...

[View in documentation](mxfp4.py_docs.md)

### `src_indx`

Occurrences: 2

Context: ...pert computation         gather_indx = GatherIndx(src_indx=topk_indx.int(), dst_indx=gate_indx.int())       ...

[View in documentation](mxfp4.py_docs.md)

### `swiglu_fn`

Occurrences: 3

Context: ...nels_hub.matmul_ogs.matmul_ogs,         )         swiglu_fn = triton_kernels_hub.swiglu.swiglu_fn          wi...

[View in documentation](mxfp4.py_docs.md)

### `swiglu_limit`

Occurrences: 2

Context: ...pha = 1.702         self.limit = getattr(config, "swiglu_limit", 7.0)         self.gate_up_proj_precision_config...

[View in documentation](mxfp4.py_docs.md)

### `swizzle_mxfp4`

Occurrences: 2

Context: ... torch.uint8, axis=1)     return w, w_scale   def swizzle_mxfp4(w, w_scale, triton_kernels_hub):     """     Chan...

[View in documentation](mxfp4.py_docs.md)

### `take_along_dim`

Occurrences: 1

Context: ..._indx = tk_indx.long()             tk_val = torch.take_along_dim(vals, tk_indx, dim=1)             return tk_val, ...

[View in documentation](mxfp4.py_docs.md)

### `target_device`

Occurrences: 11

Context: ...  def dequantize(module, param_name, param_value, target_device, dq_param_name, **kwargs):     from ..integration...

[View in documentation](mxfp4.py_docs.md)

### `tensor_details`

Occurrences: 2

Context: ...rch_tensor,     )     layout = triton_kernels_hub.tensor_details.layout     StridedLayout = triton_kernels_hub.ten...

[View in documentation](mxfp4.py_docs.md)

### `tensor_parallel`

Occurrences: 2

Context: ...dq_param_name, **kwargs):     from ..integrations.tensor_parallel import shard_and_distribute_module      model = k...

[View in documentation](mxfp4.py_docs.md)

### `tk_indx`

Occurrences: 5

Context: ...expts_act          def topk(vals, k):             tk_indx = torch.argsort(-vals, dim=1, stable=True)[:, :k]...

[View in documentation](mxfp4.py_docs.md)

### `tk_val`

Occurrences: 2

Context: ...             tk_indx = tk_indx.long()             tk_val = torch.take_along_dim(vals, tk_indx, dim=1)     ...

[View in documentation](mxfp4.py_docs.md)

### `to_contiguous`

Occurrences: 6

Context: ...  casting_dtype = kwargs.get("casting_dtype")     to_contiguous = kwargs.get("to_contiguous")     rank = kwargs.g...

[View in documentation](mxfp4.py_docs.md)

### `top_k`

Occurrences: 1

Context: ... scatter_idx = routing(router_logits, self.router.top_k)      routed_out = self.experts(hidden_states, ro...

[View in documentation](mxfp4.py_docs.md)

### `topk`

Occurrences: 2

Context: ...n_gates_pad = n_tokens * n_expts_act          def topk(vals, k):             tk_indx = torch.argsort(-va...

[View in documentation](mxfp4.py_docs.md)

### `topk_indx`

Occurrences: 8

Context: ...ndx < local_expert_start, var, expt_indx)         topk_indx = torch.argsort(expt_indx, stable=True).to(torch....

[View in documentation](mxfp4.py_docs.md)

### `torch`

Occurrences: 63

Context: ...le, logging   if is_torch_available():     import torch     from torch import nn  if is_accelerate_availa...

[View in documentation](mxfp4.py_docs.md)

### `torch.distributed`

Occurrences: 2

Context: ...th on_device(logits.device):         world_size = torch.distributed.get_world_size()         rank = int(os.environ.ge...

[View in documentation](mxfp4.py_docs.md)

### `triton_kernels`

Occurrences: 1

Context: ...riton_kernels_hub = get_kernel("kernels-community/triton_kernels")      modules_to_not_convert = ["lm_head"] if mo...

[View in documentation](mxfp4.py_docs.md)

### `triton_kernels_hub`

Occurrences: 24

Context: ...om GPT_OSS repo and vllm def quantize_to_mxfp4(w, triton_kernels_hub):     downcast_to_mxfp_torch = triton_kernels_hub...

[View in documentation](mxfp4.py_docs.md)

### `triton_weight_tensor`

Occurrences: 5

Context: ...       with on_device(target_device):             triton_weight_tensor, weight_scale = swizzle_mxfp4(                 bl...

[View in documentation](mxfp4.py_docs.md)

### `types`

Occurrences: 1

Context: ... quantization_config.dequantize:             from types import MethodType              module.forward = M...

[View in documentation](mxfp4.py_docs.md)

### `value_layout`

Occurrences: 2

Context: ...nels_hub.tensor_details.layout.StridedLayout      value_layout, value_layout_opts = layout.make_default_matmul_m...

[View in documentation](mxfp4.py_docs.md)

### `value_layout_opts`

Occurrences: 2

Context: ...r_details.layout.StridedLayout      value_layout, value_layout_opts = layout.make_default_matmul_mxfp4_w_layout(mx_ax...

[View in documentation](mxfp4.py_docs.md)

### `w_scale`

Occurrences: 6

Context: ...merics_details.mxfp.downcast_to_mxfp_torch     w, w_scale = downcast_to_mxfp_torch(w.to(torch.bfloat16), to...

[View in documentation](mxfp4.py_docs.md)

### `weight_scale`

Occurrences: 3

Context: ...target_device):             triton_weight_tensor, weight_scale = swizzle_mxfp4(                 blocks.transpose...

[View in documentation](mxfp4.py_docs.md)

### `world_size`

Occurrences: 2

Context: ...    )      with on_device(logits.device):         world_size = torch.distributed.get_world_size()         rank...

[View in documentation](mxfp4.py_docs.md)

### `wrap_torch_tensor`

Occurrences: 4

Context: ... on the hardware     """     FP4, convert_layout, wrap_torch_tensor = (         triton_kernels_hub.tensor.FP4,       ...

[View in documentation](mxfp4.py_docs.md)

