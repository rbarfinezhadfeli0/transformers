# Keywords: modeling_flash_attention_utils.py

**File**: `src/transformers/modeling_flash_attention_utils.py`
**Keywords extracted**: 127

---

## Keyword Index

### `FlashAttentionKwargs`

Occurrences: 2

Context: ...e), v.to(target_dtype)     return q, k, v   class FlashAttentionKwargs(TypedDict, total=False):     """     Keyword argu...

[View in documentation](modeling_flash_attention_utils.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2025 The Fairseq Authors and the HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modeling_flash_attention_utils.py_docs.md)

### `ImportError`

Occurrences: 1

Context: ...n` is unavailable on Ascend NPU, which will cause ImportError         # Flash-Attention2 related apis for Ascen...

[View in documentation](modeling_flash_attention_utils.py_docs.md)

### `LayerNorms`

Occurrences: 1

Context: ... & inference so it is recommended to not cast the LayerNorms!     """     if target_dtype and q.dtype == torch...

[View in documentation](modeling_flash_attention_utils.py_docs.md)

### `LongTensor`

Occurrences: 6

Context: ...e.      Attributes:         cu_seq_lens_q (`torch.LongTensor`, *optional*)             Gets cumulative sequenc...

[View in documentation](modeling_flash_attention_utils.py_docs.md)

### `Optional`

Occurrences: 28

Context: ... from functools import partial from typing import Optional, TypedDict  import torch import torch.nn.function...

[View in documentation](modeling_flash_attention_utils.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...dices):     """     A local implementation of the PyTorch indexing operation `tensor[indices]` on the first...

[View in documentation](modeling_flash_attention_utils.py_docs.md)

### `TypedDict`

Occurrences: 2

Context: ...tools import partial from typing import Optional, TypedDict  import torch import torch.nn.functional as F  fr...

[View in documentation](modeling_flash_attention_utils.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...or flash_attn_func is None:                 raise ValueError(                     f"Could not find the current...

[View in documentation](modeling_flash_attention_utils.py_docs.md)

### `_flash_attention_forward`

Occurrences: 1

Context: ...s["s_aux"] = s_aux      return flash_kwargs   def _flash_attention_forward(     query_states: torch.Tensor,     key_states: ...

[View in documentation](modeling_flash_attention_utils.py_docs.md)

### `_get_unpad_data`

Occurrences: 2

Context: ...    return output.view(batch, seqlen, *dim)   def _get_unpad_data(attention_mask: torch.Tensor) -> tuple[torch.Tens...

[View in documentation](modeling_flash_attention_utils.py_docs.md)

### `_index_first_axis`

Occurrences: 5

Context: ...ad_fn, _unpad_fn), _process_flash_kwargs_fn   def _index_first_axis(tensor, indices):     """     A local implementat...

[View in documentation](modeling_flash_attention_utils.py_docs.md)

### `_is_packed_sequence`

Occurrences: 3

Context: ..._seq_lens_k), (max_length_q, max_length_k))   def _is_packed_sequence(position_ids, batch_size):     """     Check the ...

[View in documentation](modeling_flash_attention_utils.py_docs.md)

### `_lazy_define_process_function`

Occurrences: 3

Context: ...sh_attn_varlen_func, pad_input, unpad_input   def _lazy_define_process_function(flash_function):     """     Depending on the ver...

[View in documentation](modeling_flash_attention_utils.py_docs.md)

### `_lazy_imports`

Occurrences: 2

Context: ..._p",     "sliding_window": "window_size", }   def _lazy_imports(implementation: Optional[str]):     """     Lazy ...

[View in documentation](modeling_flash_attention_utils.py_docs.md)

### `_pad_input`

Occurrences: 2

Context: ..._attn_3_available()      pad_input, unpad_input = _pad_input, _unpad_input      if (implementation == "flash_a...

[View in documentation](modeling_flash_attention_utils.py_docs.md)

### `_prepare_from_posids`

Occurrences: 2

Context: ...u_seq_lens_k), (max_length_q, max_length_k)   def _prepare_from_posids(query, key, value, position_ids):     """     Thi...

[View in documentation](modeling_flash_attention_utils.py_docs.md)

### `_process_flash_attention_kwargs`

Occurrences: 5

Context: ...ional) kwarg parameters are supported     within `_process_flash_attention_kwargs`.      NOTE: While all supported kwargs are marke...

[View in documentation](modeling_flash_attention_utils.py_docs.md)

### `_unpad_input`

Occurrences: 2

Context: ...lable()      pad_input, unpad_input = _pad_input, _unpad_input      if (implementation == "flash_attention_2" an...

[View in documentation](modeling_flash_attention_utils.py_docs.md)

### `_upad_input`

Occurrences: 2

Context: ...seqlens,         max_seqlen_in_batch,     )   def _upad_input(     query_layer: torch.Tensor,     key_layer: to...

[View in documentation](modeling_flash_attention_utils.py_docs.md)

### `all_masks`

Occurrences: 3

Context: ...cted in attention_mask + unused_mask.     """     all_masks = (attention_mask + unused_mask) if unused_mask i...

[View in documentation](modeling_flash_attention_utils.py_docs.md)

### `as_tuple`

Occurrences: 2

Context: ...     indices = torch.nonzero(all_masks.flatten(), as_tuple=False).flatten()     max_seqlen_in_batch = seqlen...

[View in documentation](modeling_flash_attention_utils.py_docs.md)

### `attention_mask`

Occurrences: 23

Context: ...tensor[indices]   def _unpad_input(hidden_states, attention_mask, unused_mask=None):     """     unpad_input funct...

[View in documentation](modeling_flash_attention_utils.py_docs.md)

### `attn_implementation`

Occurrences: 3

Context: ...  target_dtype: Optional[torch.dtype] = None,     attn_implementation: Optional[str] = None,     **kwargs, ):     """  ...

[View in documentation](modeling_flash_attention_utils.py_docs.md)

### `batch_size`

Occurrences: 20

Context: ...or`):             Boolean or int tensor of shape (batch_size, sequence_length), 1 means valid and 0 means not ...

[View in documentation](modeling_flash_attention_utils.py_docs.md)

### `bert_padding`

Occurrences: 2

Context: ...c, flash_attn_varlen_func         from flash_attn.bert_padding import pad_input, unpad_input     elif is_torch_n...

[View in documentation](modeling_flash_attention_utils.py_docs.md)

### `capture_scalar_outputs`

Occurrences: 1

Context: ...e environment or call     # `torch._dynamo.config.capture_scalar_outputs = True` before doing the forward pass.     # This...

[View in documentation](modeling_flash_attention_utils.py_docs.md)

### `cu_seq_lens`

Occurrences: 1

Context: ...attn_interface.py#L1423-L1424     # We should use cu_seq_lens instead of position_ids to get the max length sin...

[View in documentation](modeling_flash_attention_utils.py_docs.md)

### `cu_seq_lens_k`

Occurrences: 17

Context: ...ids.size(), **tensor_kwargs),         )     )     cu_seq_lens_k = cu_seq_lens_q      # https://github.com/Dao-AIL...

[View in documentation](modeling_flash_attention_utils.py_docs.md)

### `cu_seq_lens_q`

Occurrences: 15

Context: ...s_q = (position_ids == 0).nonzero().view(-1)      cu_seq_lens_q = torch.cat(         (             indices_q.to(*...

[View in documentation](modeling_flash_attention_utils.py_docs.md)

### `cu_seqlens`

Occurrences: 11

Context: ...tokens from the flattened input sequence.         cu_seqlens: (batch + 1), the cumulative sequence lengths, us...

[View in documentation](modeling_flash_attention_utils.py_docs.md)

### `cu_seqlens_k`

Occurrences: 8

Context: ...ned input target sequence.         (cu_seqlens_q, cu_seqlens_k) (`tuple[int]`):             The cumulative seque...

[View in documentation](modeling_flash_attention_utils.py_docs.md)

### `cu_seqlens_q`

Occurrences: 10

Context: ...rom the flattened input target sequence.         (cu_seqlens_q, cu_seqlens_k) (`tuple[int]`):             The cu...

[View in documentation](modeling_flash_attention_utils.py_docs.md)

### `dropout_p`

Occurrences: 3

Context: ... API _hf_api_to_flash_mapping = {     "dropout": "dropout_p",     "sliding_window": "window_size", }   def _l...

[View in documentation](modeling_flash_attention_utils.py_docs.md)

### `fa_param`

Occurrences: 3

Context: ...= {}     for param in process_parameters:         fa_param = _hf_api_to_flash_mapping.get(param, param)     ...

[View in documentation](modeling_flash_attention_utils.py_docs.md)

### `fa_peft_integration_check`

Occurrences: 2

Context: ...equences - position_ids).abs().sum().bool()   def fa_peft_integration_check(     q: torch.Tensor,     k: torch.Tensor,     v:...

[View in documentation](modeling_flash_attention_utils.py_docs.md)

### `flash`

Occurrences: 19

Context: ...xceptions where hf API doesn't match the original flash attention API _hf_api_to_flash_mapping = {     "d...

[View in documentation](modeling_flash_attention_utils.py_docs.md)

### `flash_attn`

Occurrences: 5

Context: ... is None and is_fa2 and not is_fa3):         from flash_attn import flash_attn_func, flash_attn_varlen_func   ...

[View in documentation](modeling_flash_attention_utils.py_docs.md)

### `flash_attn.bert_padding`

Occurrences: 2

Context: ...sh_attn_func, flash_attn_varlen_func         from flash_attn.bert_padding import pad_input, unpad_input     elif is_torch_n...

[View in documentation](modeling_flash_attention_utils.py_docs.md)

### `flash_attn_func`

Occurrences: 8

Context: ...h attention implementations.      Return:         flash_attn_func: The base flash attention function.         flash...

[View in documentation](modeling_flash_attention_utils.py_docs.md)

### `flash_attn_interface`

Occurrences: 2

Context: ...lementation is None and is_fa3):             from flash_attn_interface import flash_attn_func, flash_attn_varlen_func   ...

[View in documentation](modeling_flash_attention_utils.py_docs.md)

### `flash_attn_supports_top_left_mask`

Occurrences: 1

Context: ... when all models have the attention interface def flash_attn_supports_top_left_mask():     if is_flash_attn_3_available():         re...

[View in documentation](modeling_flash_attention_utils.py_docs.md)

### `flash_attn_varlen_func`

Occurrences: 11

Context: ..._func: The base flash attention function.         flash_attn_varlen_func: The flash attention function supporting variable...

[View in documentation](modeling_flash_attention_utils.py_docs.md)

### `flash_fn`

Occurrences: 2

Context: ...to the one based on the environment.     """     (flash_fn, flash_varlen_fn, pad_fn, unpad_fn), process_flas...

[View in documentation](modeling_flash_attention_utils.py_docs.md)

### `flash_function`

Occurrences: 2

Context: ..., unpad_input   def _lazy_define_process_function(flash_function):     """     Depending on the version and kernel...

[View in documentation](modeling_flash_attention_utils.py_docs.md)

### `flash_kwargs`

Occurrences: 12

Context: ...ation via an additional head.     Return:         flash_kwargs (`dict`):             A dict of kwargs that are r...

[View in documentation](modeling_flash_attention_utils.py_docs.md)

### `flash_parameters`

Occurrences: 2

Context: ...e use in any case, e.g. `is_causal`.     """      flash_parameters = inspect.signature(flash_function).parameters   ...

[View in documentation](modeling_flash_attention_utils.py_docs.md)

### `flash_varlen_fn`

Occurrences: 5

Context: ... based on the environment.     """     (flash_fn, flash_varlen_fn, pad_fn, unpad_fn), process_flash_kwargs_fn = laz...

[View in documentation](modeling_flash_attention_utils.py_docs.md)

### `force_import`

Occurrences: 3

Context: ...rt_flash_attention(implementation: Optional[str], force_import: Optional[bool] = False):     """     Lazily impo...

[View in documentation](modeling_flash_attention_utils.py_docs.md)

### `functools`

Occurrences: 1

Context: ... under the License. import inspect import os from functools import partial from typing import Optional, Typed...

[View in documentation](modeling_flash_attention_utils.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ..._npu_available,     logging, )   logger = logging.get_logger(__name__)   # TODO Deprecate when all models have...

[View in documentation](modeling_flash_attention_utils.py_docs.md)

### `head_dim`

Occurrences: 14

Context: ...ing. Shape: (batch_size, query_length, num_heads, head_dim).         key_layer (`torch.Tensor`):            ...

[View in documentation](modeling_flash_attention_utils.py_docs.md)

### `hidden_states`

Occurrences: 12

Context: ...eturn reshaped_tensor[indices]   def _unpad_input(hidden_states, attention_mask, unused_mask=None):     """     u...

[View in documentation](modeling_flash_attention_utils.py_docs.md)

### `hub_kernels`

Occurrences: 1

Context: ... `load_and_register_attn_kernel` in `integrations.hub_kernels`.     """     global _flash_fn, _flash_varlen_fn,...

[View in documentation](modeling_flash_attention_utils.py_docs.md)

### `increasing_position_sequences`

Occurrences: 2

Context: ...f position_ids is None:         return False      increasing_position_sequences = (         torch.arange(position_ids.shape[1], d...

[View in documentation](modeling_flash_attention_utils.py_docs.md)

### `index_first_axis`

Occurrences: 1

Context: ...or. This is functionally equivalent to     FA2's `index_first_axis` and replaces the need to import it.     """     ...

[View in documentation](modeling_flash_attention_utils.py_docs.md)

### `indices_k`

Occurrences: 5

Context: ... the source sequence i.e. key/value).     """     indices_k, cu_seqlens_k, max_seqlen_in_batch_k = _get_unpad...

[View in documentation](modeling_flash_attention_utils.py_docs.md)

### `indices_q`

Occurrences: 9

Context: ...e_length, num_key_value_heads, head_dim).         indices_q (`torch.Tensor`):             The indices of non-...

[View in documentation](modeling_flash_attention_utils.py_docs.md)

### `inspect`

Occurrences: 3

Context: ...sions and # limitations under the License. import inspect import os from functools import partial from typi...

[View in documentation](modeling_flash_attention_utils.py_docs.md)

### `is_causal`

Occurrences: 7

Context: ...nfusing for kwargs that we use in any case, e.g. `is_causal`.     """      flash_parameters = inspect.signatu...

[View in documentation](modeling_flash_attention_utils.py_docs.md)

### `is_fa_with_position_ids`

Occurrences: 2

Context: ...model.     # See #39121 for more information.     is_fa_with_position_ids = _is_packed_sequence(position_ids, batch_size=qu...

[View in documentation](modeling_flash_attention_utils.py_docs.md)

### `is_fa_with_varlen_kwargs`

Occurrences: 2

Context: ...osition_ids, batch_size=query_states.size(0))     is_fa_with_varlen_kwargs = all(         kwarg is not None for kwarg in (cu...

[View in documentation](modeling_flash_attention_utils.py_docs.md)

### `is_flash_attn_available`

Occurrences: 1

Context: ... when all models have the attention interface def is_flash_attn_available():     return is_flash_attn_3_available() or is_f...

[View in documentation](modeling_flash_attention_utils.py_docs.md)

### `is_npu_fa2_top_left_aligned_causal_mask`

Occurrences: 2

Context: ...    from .integrations.npu_flash_attention import is_npu_fa2_top_left_aligned_causal_mask      return is_npu_fa2_top_left_aligned_causal_ma...

[View in documentation](modeling_flash_attention_utils.py_docs.md)

### `is_torch_npu_available`

Occurrences: 3

Context: ...ble,     is_flash_attn_greater_or_equal_2_10,     is_torch_npu_available,     logging, )   logger = logging.get_logger(__n...

[View in documentation](modeling_flash_attention_utils.py_docs.md)

### `key_layer`

Occurrences: 10

Context: ...f _upad_input(     query_layer: torch.Tensor,     key_layer: torch.Tensor,     value_layer: torch.Tensor,    ...

[View in documentation](modeling_flash_attention_utils.py_docs.md)

### `key_length`

Occurrences: 4

Context: ...lash_attention_kwargs(     query_length: int,     key_length: int,     is_causal: bool,     dropout: float = 0...

[View in documentation](modeling_flash_attention_utils.py_docs.md)

### `key_states`

Occurrences: 11

Context: ...tion_forward(     query_states: torch.Tensor,     key_states: torch.Tensor,     value_states: torch.Tensor,   ...

[View in documentation](modeling_flash_attention_utils.py_docs.md)

### `kv_seq_len`

Occurrences: 6

Context: ...      Key state with padding. Shape: (batch_size, kv_seq_len, num_key_value_heads, head_dim).         value_la...

[View in documentation](modeling_flash_attention_utils.py_docs.md)

### `lazy_import_flash_attention`

Occurrences: 3

Context: ..._kwargs, supports_mapping=supports_mapping)   def lazy_import_flash_attention(implementation: Optional[str], force_import: Opti...

[View in documentation](modeling_flash_attention_utils.py_docs.md)

### `load_and_register_attn_kernel`

Occurrences: 1

Context: ...o fullgraph can     work without preloading. See `load_and_register_attn_kernel` in `integrations.hub_kernels`.     """     globa...

[View in documentation](modeling_flash_attention_utils.py_docs.md)

### `max_length_k`

Occurrences: 13

Context: ...attn_varlen_func`     # requires `max_length_q`, `max_length_k` to be passed as `int` and not `torch.Tensor`.   ...

[View in documentation](modeling_flash_attention_utils.py_docs.md)

### `max_length_q`

Occurrences: 16

Context: ...easing     # for some models (e.g. qwen2-vl).     max_length_q = cu_seq_lens_q.diff().max()     # NOTE: With tor...

[View in documentation](modeling_flash_attention_utils.py_docs.md)

### `max_seqlen_in_batch`

Occurrences: 6

Context: ...engths, used to index into hidden_states.         max_seqlen_in_batch: int         seqused: (batch), returns the number...

[View in documentation](modeling_flash_attention_utils.py_docs.md)

### `max_seqlen_in_batch_k`

Occurrences: 9

Context: ...batch_size + 1,).         (max_seqlen_in_batch_q, max_seqlen_in_batch_k) (`tuple[int]`):             Maximum sequence len...

[View in documentation](modeling_flash_attention_utils.py_docs.md)

### `max_seqlen_in_batch_q`

Occurrences: 10

Context: ...`cu_seqlens` shape is (batch_size + 1,).         (max_seqlen_in_batch_q, max_seqlen_in_batch_k) (`tuple[int]`):          ...

[View in documentation](modeling_flash_attention_utils.py_docs.md)

### `max_seqlen_k`

Occurrences: 2

Context: ...           max_seqlen_q=max_length_q,             max_seqlen_k=max_length_k,             **flash_kwargs,        ...

[View in documentation](modeling_flash_attention_utils.py_docs.md)

### `max_seqlen_q`

Occurrences: 2

Context: ...          cu_seqlens_k=cu_seq_lens_k,             max_seqlen_q=max_length_q,             max_seqlen_k=max_length...

[View in documentation](modeling_flash_attention_utils.py_docs.md)

### `metal_flash_sdpa`

Occurrences: 2

Context: ...ls-community/metal-flash-sdpa/blob/main/torch-ext/metal_flash_sdpa/__init__.py         if "mps" in str(q.device):   ...

[View in documentation](modeling_flash_attention_utils.py_docs.md)

### `npu_flash_attention`

Occurrences: 4

Context: ...n_greater_or_equal_2_10()      from .integrations.npu_flash_attention import is_npu_fa2_top_left_aligned_causal_mask   ...

[View in documentation](modeling_flash_attention_utils.py_docs.md)

### `npu_flash_attn_func`

Occurrences: 1

Context: ...    from .integrations.npu_flash_attention import npu_flash_attn_func as flash_attn_func         from .integrations.npu...

[View in documentation](modeling_flash_attention_utils.py_docs.md)

### `npu_flash_attn_varlen_func`

Occurrences: 1

Context: ...    from .integrations.npu_flash_attention import npu_flash_attn_varlen_func as flash_attn_varlen_func     else:         if im...

[View in documentation](modeling_flash_attention_utils.py_docs.md)

### `num_heads`

Occurrences: 4

Context: ...e with padding. Shape: (batch_size, query_length, num_heads, head_dim).         key_layer (`torch.Tensor`):  ...

[View in documentation](modeling_flash_attention_utils.py_docs.md)

### `num_key_value_heads`

Occurrences: 9

Context: ...ate with padding. Shape: (batch_size, kv_seq_len, num_key_value_heads, head_dim).         value_layer (`torch.Tensor`):...

[View in documentation](modeling_flash_attention_utils.py_docs.md)

### `out_unpad`

Occurrences: 5

Context: ...   cu_seq_lens_k = cu_seq_lens_k.clone()          out_unpad = flash_varlen_fn(             q,             k, ...

[View in documentation](modeling_flash_attention_utils.py_docs.md)

### `pad_fn`

Occurrences: 2

Context: ...ironment.     """     (flash_fn, flash_varlen_fn, pad_fn, unpad_fn), process_flash_kwargs_fn = lazy_import...

[View in documentation](modeling_flash_attention_utils.py_docs.md)

### `pad_input`

Occurrences: 6

Context: ...          e.g. for padding-free training.         pad_input: The function to pad inputs into one sequence and...

[View in documentation](modeling_flash_attention_utils.py_docs.md)

### `partial`

Occurrences: 2

Context: ...e. import inspect import os from functools import partial from typing import Optional, TypedDict  import to...

[View in documentation](modeling_flash_attention_utils.py_docs.md)

### `position`

Occurrences: 6

Context: ...(position_ids, batch_size):     """     Check the position ids whether packed sequences are indicated or not...

[View in documentation](modeling_flash_attention_utils.py_docs.md)

### `position_ids`

Occurrences: 25

Context: ...,     )   def prepare_fa_kwargs_from_position_ids(position_ids):     """     This function returns all the neces...

[View in documentation](modeling_flash_attention_utils.py_docs.md)

### `position_ids.`

Occurrences: 6

Context: ... tensor_kwargs = {"dtype": torch.int32, "device": position_ids.device}      position_ids = position_ids.view(-1) ...

[View in documentation](modeling_flash_attention_utils.py_docs.md)

### `prepare_fa_kwargs_from_position_ids`

Occurrences: 2

Context: ...n_in_batch_q, max_seqlen_in_batch_k),     )   def prepare_fa_kwargs_from_position_ids(position_ids):     """     This function returns ...

[View in documentation](modeling_flash_attention_utils.py_docs.md)

### `process_flash_kwargs_fn`

Occurrences: 2

Context: ...   (flash_fn, flash_varlen_fn, pad_fn, unpad_fn), process_flash_kwargs_fn = lazy_import_flash_attention(         attn_imple...

[View in documentation](modeling_flash_attention_utils.py_docs.md)

### `process_parameters`

Occurrences: 2

Context: ... inspect.signature(flash_function).parameters     process_parameters = inspect.signature(_process_flash_attention_kwar...

[View in documentation](modeling_flash_attention_utils.py_docs.md)

### `q_len`

Occurrences: 1

Context: ...= query_layer.squeeze(1)     else:         # The -q_len: slice assumes left padding.         attention_ma...

[View in documentation](modeling_flash_attention_utils.py_docs.md)

### `query_layer`

Occurrences: 11

Context: ...max_seqlen_in_batch,     )   def _upad_input(     query_layer: torch.Tensor,     key_layer: torch.Tensor,     v...

[View in documentation](modeling_flash_attention_utils.py_docs.md)

### `query_length`

Occurrences: 15

Context: ...rch.Tensor,     attention_mask: torch.Tensor,     query_length: int,     unpad_input_func, ):     """     Unpads...

[View in documentation](modeling_flash_attention_utils.py_docs.md)

### `query_states`

Occurrences: 13

Context: ... flash_kwargs   def _flash_attention_forward(     query_states: torch.Tensor,     key_states: torch.Tensor,     ...

[View in documentation](modeling_flash_attention_utils.py_docs.md)

### `reshaped_tensor`

Occurrences: 2

Context: ...s to get (total_tokens, ...) before indexing.     reshaped_tensor = tensor.reshape(-1, *tensor.shape[2:])     retur...

[View in documentation](modeling_flash_attention_utils.py_docs.md)

### `s_aux`

Occurrences: 6

Context: ...ne,     deterministic: Optional[bool] = None,     s_aux: Optional[torch.Tensor] = None,     supports_mapp...

[View in documentation](modeling_flash_attention_utils.py_docs.md)

### `seq_len`

Occurrences: 5

Context: ...e input tensor is expected to be of shape (batch, seq_len, ...). We flatten the first     # two dimensions ...

[View in documentation](modeling_flash_attention_utils.py_docs.md)

### `seqlens_in_batch`

Occurrences: 6

Context: ...f unused_mask is not None else attention_mask     seqlens_in_batch = all_masks.sum(dim=-1, dtype=torch.int32)     us...

[View in documentation](modeling_flash_attention_utils.py_docs.md)

### `sequence_length`

Occurrences: 4

Context: ...      Boolean or int tensor of shape (batch_size, sequence_length), 1 means valid and 0 means not valid.      Retur...

[View in documentation](modeling_flash_attention_utils.py_docs.md)

### `sliding_window`

Occurrences: 12

Context: ...lash_mapping = {     "dropout": "dropout_p",     "sliding_window": "window_size", }   def _lazy_imports(implementa...

[View in documentation](modeling_flash_attention_utils.py_docs.md)

### `softmax_scale`

Occurrences: 7

Context: ...   is_causal: bool,     dropout: float = 0.0,     softmax_scale: Optional[float] = None,     sliding_window: Opti...

[View in documentation](modeling_flash_attention_utils.py_docs.md)

### `supports_mapping`

Occurrences: 11

Context: ...(_process_flash_attention_kwargs).parameters      supports_mapping = {}     for param in process_parameters:        ...

[View in documentation](modeling_flash_attention_utils.py_docs.md)

### `target_dtype`

Occurrences: 8

Context: ...or,     k: torch.Tensor,     v: torch.Tensor,     target_dtype: Optional[torch.dtype] = None, ):     """     PEF...

[View in documentation](modeling_flash_attention_utils.py_docs.md)

### `tensor_kwargs`

Occurrences: 3

Context: ... the source sequence i.e. key/value).     """     tensor_kwargs = {"dtype": torch.int32, "device": position_ids.d...

[View in documentation](modeling_flash_attention_utils.py_docs.md)

### `torch`

Occurrences: 75

Context: ...al from typing import Optional, TypedDict  import torch import torch.nn.functional as F  from .utils impo...

[View in documentation](modeling_flash_attention_utils.py_docs.md)

### `torch.nn.functional`

Occurrences: 1

Context: ...g import Optional, TypedDict  import torch import torch.nn.functional as F  from .utils import (     is_flash_attn_2_av...

[View in documentation](modeling_flash_attention_utils.py_docs.md)

### `total_nnz`

Occurrences: 6

Context: ... but unused.      Return:         hidden_states: (total_nnz, ...), where total_nnz = number of tokens selecte...

[View in documentation](modeling_flash_attention_utils.py_docs.md)

### `total_source_length`

Occurrences: 4

Context: ...or`):             Key state with padding. Shape: (total_source_length, num_key_value_heads, head_dim).         value_la...

[View in documentation](modeling_flash_attention_utils.py_docs.md)

### `total_target_length`

Occurrences: 2

Context: ...             Query state without padding. Shape: (total_target_length, num_heads, head_dim).         key_layer (`torch....

[View in documentation](modeling_flash_attention_utils.py_docs.md)

### `total_tokens`

Occurrences: 1

Context: ...We flatten the first     # two dimensions to get (total_tokens, ...) before indexing.     reshaped_tensor = tens...

[View in documentation](modeling_flash_attention_utils.py_docs.md)

### `typing`

Occurrences: 1

Context: ...pect import os from functools import partial from typing import Optional, TypedDict  import torch import t...

[View in documentation](modeling_flash_attention_utils.py_docs.md)

### `unpad_fn`

Occurrences: 2

Context: ....     """     (flash_fn, flash_varlen_fn, pad_fn, unpad_fn), process_flash_kwargs_fn = lazy_import_flash_att...

[View in documentation](modeling_flash_attention_utils.py_docs.md)

### `unpad_input`

Occurrences: 6

Context: ...ence and returning the respective kwargs.         unpad_input: The function to unpad outputs based on the kwarg...

[View in documentation](modeling_flash_attention_utils.py_docs.md)

### `unpad_input_func`

Occurrences: 3

Context: ...on_mask: torch.Tensor,     query_length: int,     unpad_input_func, ):     """     Unpads query, key, and values ten...

[View in documentation](modeling_flash_attention_utils.py_docs.md)

### `unused_mask`

Occurrences: 6

Context: ...  def _unpad_input(hidden_states, attention_mask, unused_mask=None):     """     unpad_input function for flash...

[View in documentation](modeling_flash_attention_utils.py_docs.md)

### `use_top_left_mask`

Occurrences: 6

Context: ...ne,     sliding_window: Optional[int] = None,     use_top_left_mask: bool = False,     softcap: Optional[float] = Non...

[View in documentation](modeling_flash_attention_utils.py_docs.md)

### `used_seqlens_in_batch`

Occurrences: 2

Context: ...ch = all_masks.sum(dim=-1, dtype=torch.int32)     used_seqlens_in_batch = attention_mask.sum(dim=-1, dtype=torch.int32)  ...

[View in documentation](modeling_flash_attention_utils.py_docs.md)

### `value_layer`

Occurrences: 8

Context: ...r: torch.Tensor,     key_layer: torch.Tensor,     value_layer: torch.Tensor,     attention_mask: torch.Tensor, ...

[View in documentation](modeling_flash_attention_utils.py_docs.md)

### `value_states`

Occurrences: 10

Context: ...: torch.Tensor,     key_states: torch.Tensor,     value_states: torch.Tensor,     attention_mask: Optional[torch...

[View in documentation](modeling_flash_attention_utils.py_docs.md)

### `warning_once`

Occurrences: 1

Context: ...type and q.dtype == torch.float32:         logger.warning_once(f"Casting fp32 inputs back to {target_dtype} for ...

[View in documentation](modeling_flash_attention_utils.py_docs.md)

### `window_size`

Occurrences: 3

Context: ...   "dropout": "dropout_p",     "sliding_window": "window_size", }   def _lazy_imports(implementation: Optional[...

[View in documentation](modeling_flash_attention_utils.py_docs.md)

