# Keywords: selective_scan_with_ln_interface.py

**File**: `src/transformers/kernels/falcon_mamba/selective_scan_with_ln_interface.py`
**Keywords extracted**: 63

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...Albert Gu, Technological Innovation Institute and HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](selective_scan_with_ln_interface.py_docs.md)

### `ImportError`

Occurrences: 1

Context: ...m_fwd   try:     import causal_conv1d_cuda except ImportError:     causal_conv1d_cuda = None  import mamba_ssm ...

[View in documentation](selective_scan_with_ln_interface.py_docs.md)

### `MambaInnerFn`

Occurrences: 2

Context: ... return_last_state else (out, last_state)   class MambaInnerFn(torch.autograd.Function):     @staticmethod     @...

[View in documentation](selective_scan_with_ln_interface.py_docs.md)

### `SelectiveScanFn`

Occurrences: 2

Context: ....triton.layer_norm import _layer_norm_fwd   class SelectiveScanFn(torch.autograd.Function):     @staticmethod     d...

[View in documentation](selective_scan_with_ln_interface.py_docs.md)

### `_layer_norm_fwd`

Occurrences: 3

Context: ...):     from mamba_ssm.ops.triton.layernorm import _layer_norm_fwd else:     from mamba_ssm.ops.triton.layer_norm im...

[View in documentation](selective_scan_with_ln_interface.py_docs.md)

### `b_c_dt_rms_eps`

Occurrences: 12

Context: ..._weight=None,         dt_rms_weight=None,         b_c_dt_rms_eps=1e-6,     ):         """         xz: (batch, dim,...

[View in documentation](selective_scan_with_ln_interface.py_docs.md)

### `b_rms_weight`

Occurrences: 12

Context: ..._softplus=True,         checkpoint_lvl=1,         b_rms_weight=None,         c_rms_weight=None,         dt_rms_w...

[View in documentation](selective_scan_with_ln_interface.py_docs.md)

### `backward`

Occurrences: 10

Context: ...se (out_z, last_state)      @staticmethod     def backward(ctx, dout, *args):         if not ctx.has_z:     ...

[View in documentation](selective_scan_with_ln_interface.py_docs.md)

### `c_rms_weight`

Occurrences: 12

Context: ...ckpoint_lvl=1,         b_rms_weight=None,         c_rms_weight=None,         dt_rms_weight=None,         b_c_dt_...

[View in documentation](selective_scan_with_ln_interface.py_docs.md)

### `causal_conv1d_cuda`

Occurrences: 9

Context: ...p import custom_bwd, custom_fwd   try:     import causal_conv1d_cuda except ImportError:     causal_conv1d_cuda = None...

[View in documentation](selective_scan_with_ln_interface.py_docs.md)

### `checkpoint_lvl`

Occurrences: 9

Context: ...j_bias=None,         delta_softplus=True,         checkpoint_lvl=1,         b_rms_weight=None,         c_rms_weigh...

[View in documentation](selective_scan_with_ln_interface.py_docs.md)

### `custom_bwd`

Occurrences: 2

Context: ...port rearrange, repeat from torch.cuda.amp import custom_bwd, custom_fwd   try:     import causal_conv1d_cuda ...

[View in documentation](selective_scan_with_ln_interface.py_docs.md)

### `custom_fwd`

Occurrences: 2

Context: ...ge, repeat from torch.cuda.amp import custom_bwd, custom_fwd   try:     import causal_conv1d_cuda except Impor...

[View in documentation](selective_scan_with_ln_interface.py_docs.md)

### `d_state`

Occurrences: 6

Context: ...  delta_rank = delta_proj_weight.shape[1]         d_state = A.shape[-1] * (1 if not A.is_complex() else 2) ...

[View in documentation](selective_scan_with_ln_interface.py_docs.md)

### `ddelta_bias`

Occurrences: 4

Context: ...the C++ code.         du, ddelta, dA, dB, dC, dD, ddelta_bias, *rest = selective_scan_cuda.bwd(             u, ...

[View in documentation](selective_scan_with_ln_interface.py_docs.md)

### `ddelta_proj_weight`

Occurrences: 2

Context: ...a = rearrange(ddelta, "b d l -> d (b l)")         ddelta_proj_weight = torch.einsum("dB,Br->dr", ddelta, x_dbl[:, :del...

[View in documentation](selective_scan_with_ln_interface.py_docs.md)

### `delta_bias`

Occurrences: 22

Context: ...(         ctx, u, delta, A, B, C, D=None, z=None, delta_bias=None, delta_softplus=False, return_last_state=Fal...

[View in documentation](selective_scan_with_ln_interface.py_docs.md)

### `delta_proj_weight`

Occurrences: 12

Context: ...      conv1d_bias,         x_proj_weight,         delta_proj_weight,         out_proj_weight,         out_proj_bias, ...

[View in documentation](selective_scan_with_ln_interface.py_docs.md)

### `delta_rank`

Occurrences: 10

Context: ...nt_lvl in [0, 1]         L = xz.shape[-1]         delta_rank = delta_proj_weight.shape[1]         d_state = A....

[View in documentation](selective_scan_with_ln_interface.py_docs.md)

### `delta_softplus`

Occurrences: 17

Context: ... delta, A, B, C, D=None, z=None, delta_bias=None, delta_softplus=False, return_last_state=False     ):         if ...

[View in documentation](selective_scan_with_ln_interface.py_docs.md)

### `dout_proj_bias`

Occurrences: 2

Context: ...ut, rearrange(out_z, "b d l -> d (b l)"))         dout_proj_bias = dout.sum(dim=(0, 1)) if not ctx.out_proj_bias_i...

[View in documentation](selective_scan_with_ln_interface.py_docs.md)

### `dout_proj_weight`

Occurrences: 2

Context: ...e,  # option to recompute out_z         )         dout_proj_weight = torch.einsum("eB,dB->ed", dout, rearrange(out_z...

[View in documentation](selective_scan_with_ln_interface.py_docs.md)

### `dout_y`

Occurrences: 2

Context: ...out = rearrange(dout, "b l e -> e (b l)")         dout_y = rearrange(out_proj_weight.t() @ dout, "d (b l) ...

[View in documentation](selective_scan_with_ln_interface.py_docs.md)

### `dt_rms_weight`

Occurrences: 12

Context: ...s_weight=None,         c_rms_weight=None,         dt_rms_weight=None,         b_c_dt_rms_eps=1e-6,     ):        ...

[View in documentation](selective_scan_with_ln_interface.py_docs.md)

### `dtype_in`

Occurrences: 2

Context: ...onal): r(B D dstate) or c(B D dstate)     """     dtype_in = u.dtype     u = u.float()     delta = delta.flo...

[View in documentation](selective_scan_with_ln_interface.py_docs.md)

### `dx_dbl`

Occurrences: 6

Context: ...       dD = dD if D is not None else None         dx_dbl = torch.empty_like(x_dbl)         dB_proj_bias = ...

[View in documentation](selective_scan_with_ln_interface.py_docs.md)

### `dx_proj_weight`

Occurrences: 2

Context: ...earrange(dconv1d_out, "b d l -> d (b l)")         dx_proj_weight = torch.einsum("Br,Bd->rd", dx_dbl, rearrange(con...

[View in documentation](selective_scan_with_ln_interface.py_docs.md)

### `einops`

Occurrences: 1

Context: ...import torch import torch.nn.functional as F from einops import rearrange, repeat from torch.cuda.amp impo...

[View in documentation](selective_scan_with_ln_interface.py_docs.md)

### `empty_like`

Occurrences: 2

Context: ... with the backward of chunk).         dxz = torch.empty_like(xz)  # (batch, dim, seqlen)         dx, dz = dxz....

[View in documentation](selective_scan_with_ln_interface.py_docs.md)

### `forward`

Occurrences: 2

Context: ...rch.autograd.Function):     @staticmethod     def forward(         ctx, u, delta, A, B, C, D=None, z=None, ...

[View in documentation](selective_scan_with_ln_interface.py_docs.md)

### `get_autocast_gpu_dtype`

Occurrences: 4

Context: ...     x_proj_weight = x_proj_weight.to(dtype=torch.get_autocast_gpu_dtype())             delta_proj_weight = delta_proj_wei...

[View in documentation](selective_scan_with_ln_interface.py_docs.md)

### `has_z`

Occurrences: 4

Context: ...  ctx.delta_softplus = delta_softplus         ctx.has_z = z is not None         last_state = x[:, :, -1, ...

[View in documentation](selective_scan_with_ln_interface.py_docs.md)

### `is_autocast_enabled`

Occurrences: 1

Context: ...(1 if not A.is_complex() else 2)         if torch.is_autocast_enabled():             x_proj_weight = x_proj_weight.to(d...

[View in documentation](selective_scan_with_ln_interface.py_docs.md)

### `is_complex`

Occurrences: 8

Context: ...() >= 3     is_variable_C = C.dim() >= 3     if A.is_complex():         if is_variable_B:             B = torc...

[View in documentation](selective_scan_with_ln_interface.py_docs.md)

### `is_rms_norm`

Occurrences: 3

Context: ...d(     x,     weight,     bias,     eps=1e-6,     is_rms_norm=True, ):     # x (b l) d     if x.stride(-1) != 1...

[View in documentation](selective_scan_with_ln_interface.py_docs.md)

### `last_state`

Occurrences: 9

Context: ...oftplus         ctx.has_z = z is not None         last_state = x[:, :, -1, 1::2]  # (batch, dim, dstate)      ...

[View in documentation](selective_scan_with_ln_interface.py_docs.md)

### `layer_norm`

Occurrences: 1

Context: ...ayer_norm_fwd else:     from mamba_ssm.ops.triton.layer_norm import _layer_norm_fwd   class SelectiveScanFn(to...

[View in documentation](selective_scan_with_ln_interface.py_docs.md)

### `mamba_inner_fn`

Occurrences: 1

Context: ...          None,             None,         )   def mamba_inner_fn(     xz,     conv1d_weight,     conv1d_bias,     ...

[View in documentation](selective_scan_with_ln_interface.py_docs.md)

### `mamba_ssm`

Occurrences: 5

Context: ...: https://github.com/state-spaces/mamba/blob/main/mamba_ssm/ops/selective_scan_interface.py  import torch imp...

[View in documentation](selective_scan_with_ln_interface.py_docs.md)

### `mamba_ssm.ops.triton.layer_norm`

Occurrences: 1

Context: ...n.layernorm import _layer_norm_fwd else:     from mamba_ssm.ops.triton.layer_norm import _layer_norm_fwd   class SelectiveScanFn(to...

[View in documentation](selective_scan_with_ln_interface.py_docs.md)

### `mamba_ssm.ops.triton.layernorm`

Occurrences: 1

Context: ...attr(mamba_ssm.ops.triton, "layernorm"):     from mamba_ssm.ops.triton.layernorm import _layer_norm_fwd else:     from mamba_ssm.o...

[View in documentation](selective_scan_with_ln_interface.py_docs.md)

### `new_zeros`

Occurrences: 1

Context: ...    B = B.float()         C = C.float()     x = A.new_zeros((batch, dim, dstate))     ys = []     deltaA = to...

[View in documentation](selective_scan_with_ln_interface.py_docs.md)

### `out_proj_bias`

Occurrences: 8

Context: ...lta_proj_weight,         out_proj_weight,         out_proj_bias,         A,         B=None,         C=None,      ...

[View in documentation](selective_scan_with_ln_interface.py_docs.md)

### `out_proj_weight`

Occurrences: 9

Context: ...x_proj_weight,         delta_proj_weight,         out_proj_weight,         out_proj_bias,         A,         B=None...

[View in documentation](selective_scan_with_ln_interface.py_docs.md)

### `out_z`

Occurrences: 9

Context: ...a, A, B, C, D, z, delta_bias, x, out)             out_z = rest[0]             return out_z if not return_...

[View in documentation](selective_scan_with_ln_interface.py_docs.md)

### `rearrange`

Occurrences: 41

Context: ...mport torch.nn.functional as F from einops import rearrange, repeat from torch.cuda.amp import custom_bwd, cu...

[View in documentation](selective_scan_with_ln_interface.py_docs.md)

### `residual_dtype`

Occurrences: 1

Context: ...  y = _layer_norm_fwd(x, weight, bias, eps, None, residual_dtype=None, is_rms_norm=is_rms_norm)[0]     # y (b l) d...

[View in documentation](selective_scan_with_ln_interface.py_docs.md)

### `return_last_state`

Occurrences: 8

Context: ...e, z=None, delta_bias=None, delta_softplus=False, return_last_state=False     ):         if u.stride(-1) != 1:       ...

[View in documentation](selective_scan_with_ln_interface.py_docs.md)

### `rms_norm_forward`

Occurrences: 7

Context: ...          None,             None,         )   def rms_norm_forward(     x,     weight,     bias,     eps=1e-6,     i...

[View in documentation](selective_scan_with_ln_interface.py_docs.md)

### `save_for_backward`

Occurrences: 3

Context: ...dstate)         if not ctx.has_z:             ctx.save_for_backward(u, delta, A, B, C, D, delta_bias, x)             ...

[View in documentation](selective_scan_with_ln_interface.py_docs.md)

### `saved_tensors`

Occurrences: 3

Context: ...        u, delta, A, B, C, D, delta_bias, x = ctx.saved_tensors             z = None             out = None      ...

[View in documentation](selective_scan_with_ln_interface.py_docs.md)

### `scan_intermediates`

Occurrences: 4

Context: ...b l) d -> b d l", l=L).contiguous()          out, scan_intermediates, out_z = selective_scan_cuda.fwd(             con...

[View in documentation](selective_scan_with_ln_interface.py_docs.md)

### `selective_scan_cuda`

Occurrences: 7

Context: ...ausal_conv1d_cuda = None  import mamba_ssm import selective_scan_cuda   # For BC for old mamba-ssm versions: https://gi...

[View in documentation](selective_scan_with_ln_interface.py_docs.md)

### `selective_scan_fn`

Occurrences: 1

Context: ...s_rms_norm)[0]     # y (b l) d     return y   def selective_scan_fn(     u, delta, A, B, C, D=None, z=None, delta_bia...

[View in documentation](selective_scan_with_ln_interface.py_docs.md)

### `selective_scan_interface`

Occurrences: 1

Context: ...ub.com/state-spaces/mamba/blob/main/mamba_ssm/ops/selective_scan_interface.py  import torch import torch.nn.functional as F ...

[View in documentation](selective_scan_with_ln_interface.py_docs.md)

### `selective_scan_ref`

Occurrences: 1

Context: ...ta_bias, delta_softplus, return_last_state)   def selective_scan_ref(     u, delta, A, B, C, D=None, z=None, delta_bia...

[View in documentation](selective_scan_with_ln_interface.py_docs.md)

### `ssm_scan`

Occurrences: 1

Context: ...astest moving dimension, since those are what the ssm_scan kernel expects.         x_dbl = F.linear(rearrang...

[View in documentation](selective_scan_with_ln_interface.py_docs.md)

### `torch`

Occurrences: 28

Context: ...mamba_ssm/ops/selective_scan_interface.py  import torch import torch.nn.functional as F from einops impor...

[View in documentation](selective_scan_with_ln_interface.py_docs.md)

### `torch.cuda.amp`

Occurrences: 1

Context: ...al as F from einops import rearrange, repeat from torch.cuda.amp import custom_bwd, custom_fwd   try:     import c...

[View in documentation](selective_scan_with_ln_interface.py_docs.md)

### `torch.nn.functional`

Occurrences: 1

Context: .../selective_scan_interface.py  import torch import torch.nn.functional as F from einops import rearrange, repeat from to...

[View in documentation](selective_scan_with_ln_interface.py_docs.md)

### `view_as_complex`

Occurrences: 2

Context: ...:         if is_variable_B:             B = torch.view_as_complex(rearrange(B.float(), "... (L two) -> ... L two", ...

[View in documentation](selective_scan_with_ln_interface.py_docs.md)

### `x_dbl`

Occurrences: 9

Context: ...ose are what the ssm_scan kernel expects.         x_dbl = F.linear(rearrange(conv1d_out, "b d l -> (b l) ...

[View in documentation](selective_scan_with_ln_interface.py_docs.md)

### `x_proj_weight`

Occurrences: 9

Context: ...      conv1d_weight,         conv1d_bias,         x_proj_weight,         delta_proj_weight,         out_proj_weig...

[View in documentation](selective_scan_with_ln_interface.py_docs.md)

