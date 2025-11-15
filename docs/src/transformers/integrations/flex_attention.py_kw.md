# Keywords: flex_attention.py

**File**: `src/transformers/integrations/flex_attention.py`
**Keywords extracted**: 89

---

## Keyword Index

### `BlockMask`

Occurrences: 7

Context: ...    from torch.nn.attention.flex_attention import BlockMask, create_block_mask, flex_attention   logger = log...

[View in documentation](flex_attention.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ... {2024} } """ # coding=utf-8 # Copyright 2025 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](flex_attention.py_docs.md)

### `Optional`

Occurrences: 8

Context: ...imitations under the License.  from typing import Optional, Union  import torch from packaging import versio...

[View in documentation](flex_attention.py_docs.md)

### `PyTorch`

Occurrences: 5

Context: ...ation: @software{torchtune,   title = {torchtune: PyTorch's finetuning library},   author = {torchtune main...

[View in documentation](flex_attention.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ... if kwargs.get("dropout", 0.0) > 0:         raise ValueError(             "`flex_attention` does not support `...

[View in documentation](flex_attention.py_docs.md)

### `WrappedFlexAttention`

Occurrences: 2

Context: ...n   logger = logging.get_logger(__name__)   class WrappedFlexAttention:     """     We are doing a singleton class so th...

[View in documentation](flex_attention.py_docs.md)

### `_DEFAULT_SPARSE_BLOCK_SIZE`

Occurrences: 1

Context: ...    from torch.nn.attention.flex_attention import _DEFAULT_SPARSE_BLOCK_SIZE as flex_default_block_size     from torch.nn.atte...

[View in documentation](flex_attention.py_docs.md)

### `__call__`

Occurrences: 1

Context: ...           self._is_flex_compiled = True      def __call__(self):         return self._compiled_flex_attenti...

[View in documentation](flex_attention.py_docs.md)

### `__init__`

Occurrences: 1

Context: ... @torch.compiler.disable(recursive=False)     def __init__(self, training):         """         Initialize o...

[View in documentation](flex_attention.py_docs.md)

### `__new__`

Occurrences: 2

Context: ...alse     _compiled_flex_attention = None      def __new__(cls, *args, **kwargs):         if cls._instance i...

[View in documentation](flex_attention.py_docs.md)

### `attention_chunk_size`

Occurrences: 4

Context: ...al_mask(     attention_mask_2d: torch.Tensor,     attention_chunk_size: Optional[int] = None,     query_length=None,    ...

[View in documentation](flex_attention.py_docs.md)

### `attention_mask`

Occurrences: 4

Context: ...  key: torch.Tensor,     value: torch.Tensor,     attention_mask: Union[torch.Tensor, "BlockMask"],     scaling: O...

[View in documentation](flex_attention.py_docs.md)

### `attention_output`

Occurrences: 8

Context: ...is returned in float32     if return_lse:         attention_output, lse = flex_attention_output  # type: ignore[misc...

[View in documentation](flex_attention.py_docs.md)

### `attention_utils`

Occurrences: 1

Context: ...ument mask.         See :func:`~torchtune.modules.attention_utils.create_block_causal_mask`         for an illustra...

[View in documentation](flex_attention.py_docs.md)

### `base_version`

Occurrences: 1

Context: ...          elif version.parse(get_torch_version()).base_version == "2.6.0" and training:                 self._co...

[View in documentation](flex_attention.py_docs.md)

### `batch_idx`

Occurrences: 16

Context: .../flexattention/#mask-mods     def causal_mask_mod(batch_idx, head_idx, q_idx, kv_idx):         """         De...

[View in documentation](flex_attention.py_docs.md)

### `batch_size`

Occurrences: 5

Context: ...for packed and padded sequences         of shape (batch_size, total_seq_len). e.g.          For unpacked seque...

[View in documentation](flex_attention.py_docs.md)

### `block_mask`

Occurrences: 4

Context: ...dropout in the respective config."         )      block_mask = None     score_mask = None     if isinstance(at...

[View in documentation](flex_attention.py_docs.md)

### `causal_doc_mask`

Occurrences: 2

Context: ..., q_idx] == chunk_idxs[batch_idx, kv_idx]         causal_doc_mask = causal_mask_mod(batch_idx, head_idx, q_idx, kv_...

[View in documentation](flex_attention.py_docs.md)

### `causal_mask`

Occurrences: 2

Context: ...         for an illustration.         """         causal_mask = q_idx >= kv_idx  # not valid when decoding     ...

[View in documentation](flex_attention.py_docs.md)

### `causal_mask_mod`

Occurrences: 3

Context: ...pytorch.org/blog/flexattention/#mask-mods     def causal_mask_mod(batch_idx, head_idx, q_idx, kv_idx):         """ ...

[View in documentation](flex_attention.py_docs.md)

### `chunk_causal_mask_mod`

Occurrences: 2

Context: ... document_mask         return final_mask      def chunk_causal_mask_mod(batch_idx, head_idx, q_idx, kv_idx):         """ ...

[View in documentation](flex_attention.py_docs.md)

### `chunk_idxs`

Occurrences: 3

Context: ... get [0, 0, 0, 1, 1, 1, 2, 2, 2, 3, 3, 3]         chunk_idxs = (document_ids.clone().fill_(1).cumsum(-1) - 1) ...

[View in documentation](flex_attention.py_docs.md)

### `chunk_mask`

Occurrences: 2

Context: ...l mask for chunked attention.         """         chunk_mask = chunk_idxs[batch_idx, q_idx] == chunk_idxs[batc...

[View in documentation](flex_attention.py_docs.md)

### `combined_lse`

Occurrences: 3

Context: ...-1)  # [batch, num_heads, seq_len, 1]             combined_lse = torch.logsumexp(torch.cat([lse_expanded, sinks]...

[View in documentation](flex_attention.py_docs.md)

### `compile_friendly_flex_attention`

Occurrences: 2

Context: ...       return self._compiled_flex_attention   def compile_friendly_flex_attention(     query: torch.Tensor,     key: torch.Tensor, ...

[View in documentation](flex_attention.py_docs.md)

### `create_block_causal_mask`

Occurrences: 1

Context: ...    See :func:`~torchtune.modules.attention_utils.create_block_causal_mask`         for an illustration.         """        ...

[View in documentation](flex_attention.py_docs.md)

### `create_block_mask`

Occurrences: 3

Context: ...rch.nn.attention.flex_attention import BlockMask, create_block_mask, flex_attention   logger = logging.get_logger(__n...

[View in documentation](flex_attention.py_docs.md)

### `default_mask_mod`

Occurrences: 2

Context: ...     return chunk_mask & causal_doc_mask      def default_mask_mod(batch_idx, head_idx, q_idx, kv_idx):         """ ...

[View in documentation](flex_attention.py_docs.md)

### `document_ids`

Occurrences: 6

Context: ...ength))     device = attention_mask_2d.device     document_ids = attention_mask_2d.clone()      if attention_chu...

[View in documentation](flex_attention.py_docs.md)

### `document_mask`

Occurrences: 4

Context: ..._idx >= kv_idx  # not valid when decoding         document_mask = document_ids[batch_idx, q_idx] == document_ids[...

[View in documentation](flex_attention.py_docs.md)

### `enable_gqa`

Occurrences: 4

Context: ...ne after flex attention         return score      enable_gqa = True     num_local_query_heads = query.shape[1]...

[View in documentation](flex_attention.py_docs.md)

### `final_mask`

Occurrences: 4

Context: ...= attention_mask_2d[batch_idx, q_idx] > 0         final_mask = causal_mask & padding_mask & document_mask     ...

[View in documentation](flex_attention.py_docs.md)

### `flex_attention`

Occurrences: 9

Context: ...lex_attn_available():     from torch.nn.attention.flex_attention import _DEFAULT_SPARSE_BLOCK_SIZE as flex_default...

[View in documentation](flex_attention.py_docs.md)

### `flex_attention_compiled`

Occurrences: 2

Context: ... already compiling forward (it raises issues)     flex_attention_compiled = WrappedFlexAttention(training)() if not is_torc...

[View in documentation](flex_attention.py_docs.md)

### `flex_attention_forward`

Occurrences: 1

Context: ...um_key_value_heads * n_rep, slen, head_dim)   def flex_attention_forward(     module: torch.nn.Module,     query: torch.Te...

[View in documentation](flex_attention.py_docs.md)

### `flex_attention_output`

Occurrences: 3

Context: ... to a different device, e.g. CUDA"         )      flex_attention_output = compile_friendly_flex_attention(         query,...

[View in documentation](flex_attention.py_docs.md)

### `flex_default_block_size`

Occurrences: 3

Context: ...ex_attention import _DEFAULT_SPARSE_BLOCK_SIZE as flex_default_block_size     from torch.nn.attention.flex_attention import...

[View in documentation](flex_attention.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...ate_block_mask, flex_attention   logger = logging.get_logger(__name__)   class WrappedFlexAttention:     """  ...

[View in documentation](flex_attention.py_docs.md)

### `get_torch_version`

Occurrences: 2

Context: ...ailable, logging from ..utils.import_utils import get_torch_version, is_torch_less_or_equal, is_torchdynamo_compiling...

[View in documentation](flex_attention.py_docs.md)

### `head_dim`

Occurrences: 6

Context: ... go from (batch,     num_key_value_heads, seqlen, head_dim) to (batch, num_attention_heads, seqlen, head_dim...

[View in documentation](flex_attention.py_docs.md)

### `head_idx`

Occurrences: 7

Context: ...ion/#mask-mods     def causal_mask_mod(batch_idx, head_idx, q_idx, kv_idx):         """         Defines the ...

[View in documentation](flex_attention.py_docs.md)

### `hidden_states`

Occurrences: 6

Context: ...rch_less_or_equal("2.5.1"),     )   def repeat_kv(hidden_states: torch.Tensor, n_rep: int) -> torch.Tensor:     "...

[View in documentation](flex_attention.py_docs.md)

### `import_utils`

Occurrences: 1

Context: ...s_torch_flex_attn_available, logging from ..utils.import_utils import get_torch_version, is_torch_less_or_equal,...

[View in documentation](flex_attention.py_docs.md)

### `is_causal`

Occurrences: 2

Context: ...sets: Optional[tuple[Offset, Offset]] = None,     is_causal: Optional[bool] = True, ) -> "BlockMask":     """...

[View in documentation](flex_attention.py_docs.md)

### `is_torch_flex_attn_available`

Occurrences: 2

Context: ...rom packaging import version  from ..utils import is_torch_flex_attn_available, logging from ..utils.import_utils import get_tor...

[View in documentation](flex_attention.py_docs.md)

### `is_torch_less_or_equal`

Occurrences: 3

Context: ...om ..utils.import_utils import get_torch_version, is_torch_less_or_equal, is_torchdynamo_compiling   if is_torch_flex_attn...

[View in documentation](flex_attention.py_docs.md)

### `is_torchdynamo_compiling`

Occurrences: 2

Context: ...import get_torch_version, is_torch_less_or_equal, is_torchdynamo_compiling   if is_torch_flex_attn_available():     from tor...

[View in documentation](flex_attention.py_docs.md)

### `kernel_options`

Occurrences: 4

Context: .../ value.shape[1])         enable_gqa = False      kernel_options = kwargs.get("kernel_options")     # On CPU we mu...

[View in documentation](flex_attention.py_docs.md)

### `key_length`

Occurrences: 6

Context: ... Optional[int] = None,     query_length=None,     key_length=None,     offsets: Optional[tuple[Offset, Offset]...

[View in documentation](flex_attention.py_docs.md)

### `kv_idx`

Occurrences: 13

Context: ...  def causal_mask_mod(batch_idx, head_idx, q_idx, kv_idx):         """         Defines the logic of a bloc...

[View in documentation](flex_attention.py_docs.md)

### `kv_offset`

Occurrences: 2

Context: ...         q_offset = offsets[0].to(device)         kv_offset = offsets[1].to(device)          def mask_mod(bat...

[View in documentation](flex_attention.py_docs.md)

### `lse_expanded`

Occurrences: 3

Context: ...xp(sink)) = log(exp(lse) + exp(sink))             lse_expanded = lse.unsqueeze(-1)  # [batch, num_heads, seq_len...

[View in documentation](flex_attention.py_docs.md)

### `make_flex_block_causal_mask`

Occurrences: 1

Context: ...k for clarity as it's not only causal anymore def make_flex_block_causal_mask(     attention_mask_2d: torch.Tensor,     attenti...

[View in documentation](flex_attention.py_docs.md)

### `make_flex_block_mask`

Occurrences: 1

Context: ...orch.Tensor, int]   # TODO: deprecate / rename to make_flex_block_mask for clarity as it's not only causal anymore def m...

[View in documentation](flex_attention.py_docs.md)

### `mask_mod`

Occurrences: 5

Context: ... passing a tensor mask, flex attention requires a mask_mod function     # that determines which elements of ...

[View in documentation](flex_attention.py_docs.md)

### `mask_mod_maybe_combined`

Occurrences: 4

Context: ... return final_mask      if not is_causal:         mask_mod_maybe_combined = default_mask_mod     else:         mask_mod_may...

[View in documentation](flex_attention.py_docs.md)

### `masking_utils`

Occurrences: 1

Context: ...recated in favor of using the mask primitives in `masking_utils.py`,     and will be removed in a future version ...

[View in documentation](flex_attention.py_docs.md)

### `n_rep`

Occurrences: 5

Context: ...   )   def repeat_kv(hidden_states: torch.Tensor, n_rep: int) -> torch.Tensor:     """     This is the eq...

[View in documentation](flex_attention.py_docs.md)

### `new_norm`

Occurrences: 1

Context: ...dim=-1), dim=-1, keepdim=True)              # Use new_norm / old_norm = exp(combined_lse - lse) to compute r...

[View in documentation](flex_attention.py_docs.md)

### `num_attention_heads`

Occurrences: 1

Context: ...num_key_value_heads, seqlen, head_dim) to (batch, num_attention_heads, seqlen, head_dim)     """     batch, num_key_val...

[View in documentation](flex_attention.py_docs.md)

### `num_heads`

Occurrences: 4

Context: ...y renormalizing using LSE             batch_size, num_heads, seq_len_q, _ = attention_output.shape  # batch, ...

[View in documentation](flex_attention.py_docs.md)

### `num_key_value_heads`

Occurrences: 4

Context: ...ats=n_rep). The hidden states go from (batch,     num_key_value_heads, seqlen, head_dim) to (batch, num_attention_heads...

[View in documentation](flex_attention.py_docs.md)

### `num_local_query_heads`

Occurrences: 3

Context: ...n         return score      enable_gqa = True     num_local_query_heads = query.shape[1]      # When running TP this help...

[View in documentation](flex_attention.py_docs.md)

### `offset_kv`

Occurrences: 2

Context: ...          offset_q = q_idx + q_offset             offset_kv = kv_idx + kv_offset             return mask_mod_...

[View in documentation](flex_attention.py_docs.md)

### `offset_q`

Occurrences: 2

Context: ...(batch_idx, head_idx, q_idx, kv_idx):             offset_q = q_idx + q_offset             offset_kv = kv_idx...

[View in documentation](flex_attention.py_docs.md)

### `old_norm`

Occurrences: 1

Context: ...m=-1, keepdim=True)              # Use new_norm / old_norm = exp(combined_lse - lse) to compute renorm and a...

[View in documentation](flex_attention.py_docs.md)

### `packaging`

Occurrences: 1

Context: ... typing import Optional, Union  import torch from packaging import version  from ..utils import is_torch_flex...

[View in documentation](flex_attention.py_docs.md)

### `pad_len`

Occurrences: 2

Context: ... not in multiples of 128 (default block size)     pad_len = ((key_length // flex_default_block_size) + 1) *...

[View in documentation](flex_attention.py_docs.md)

### `padding_mask`

Occurrences: 4

Context: ...q_idx] == document_ids[batch_idx, kv_idx]         padding_mask = attention_mask_2d[batch_idx, q_idx] > 0        ...

[View in documentation](flex_attention.py_docs.md)

### `q_idx`

Occurrences: 13

Context: ...mods     def causal_mask_mod(batch_idx, head_idx, q_idx, kv_idx):         """         Defines the logic o...

[View in documentation](flex_attention.py_docs.md)

### `q_offset`

Occurrences: 2

Context: ...sal_mask_mod      if offsets is not None:         q_offset = offsets[0].to(device)         kv_offset = offse...

[View in documentation](flex_attention.py_docs.md)

### `query_length`

Occurrences: 4

Context: ...  attention_chunk_size: Optional[int] = None,     query_length=None,     key_length=None,     offsets: Optional[...

[View in documentation](flex_attention.py_docs.md)

### `renorm_factor`

Occurrences: 2

Context: ...se - lse) to compute renorm and apply             renorm_factor = torch.exp(lse_expanded - combined_lse)         ...

[View in documentation](flex_attention.py_docs.md)

### `repeat_interleave`

Occurrences: 1

Context: ...nsor:     """     This is the equivalent of torch.repeat_interleave(x, dim=1, repeats=n_rep). The hidden states go fr...

[View in documentation](flex_attention.py_docs.md)

### `repeat_kv`

Occurrences: 3

Context: ...=not is_torch_less_or_equal("2.5.1"),     )   def repeat_kv(hidden_states: torch.Tensor, n_rep: int) -> torch...

[View in documentation](flex_attention.py_docs.md)

### `return_lse`

Occurrences: 5

Context: ...; elsewhere, follow PyTorch API and return it     return_lse = query.device.type != "cpu"      if not return_l...

[View in documentation](flex_attention.py_docs.md)

### `s_aux`

Occurrences: 4

Context: ... = None,     softcap: Optional[float] = None,     s_aux: Optional[torch.Tensor] = None,     **kwargs, ) -...

[View in documentation](flex_attention.py_docs.md)

### `score_mask`

Occurrences: 7

Context: ...ive config."         )      block_mask = None     score_mask = None     if isinstance(attention_mask, BlockMas...

[View in documentation](flex_attention.py_docs.md)

### `score_mod`

Occurrences: 4

Context: ...k = score_mask[:, :, :, : key.shape[-2]]      def score_mod(score, batch_idx, head_idx, q_idx, kv_idx):      ...

[View in documentation](flex_attention.py_docs.md)

### `seq_len`

Occurrences: 2

Context: ..., _ = attention_output.shape  # batch, num_heads, seq_len, head_dim             sinks = s_aux.view(1, -1, 1...

[View in documentation](flex_attention.py_docs.md)

### `seq_len_q`

Occurrences: 2

Context: ...zing using LSE             batch_size, num_heads, seq_len_q, _ = attention_output.shape  # batch, num_heads, ...

[View in documentation](flex_attention.py_docs.md)

### `torch`

Occurrences: 36

Context: ...ense.  from typing import Optional, Union  import torch from packaging import version  from ..utils impor...

[View in documentation](flex_attention.py_docs.md)

### `torch.nn.attention.flex_attention`

Occurrences: 3

Context: ...ing   if is_torch_flex_attn_available():     from torch.nn.attention.flex_attention import _DEFAULT_SPARSE_BLOCK_SIZE as flex_default...

[View in documentation](flex_attention.py_docs.md)

### `total_seq_len`

Occurrences: 4

Context: ...nd padded sequences         of shape (batch_size, total_seq_len). e.g.          For unpacked sequence:         [[...

[View in documentation](flex_attention.py_docs.md)

### `typing`

Occurrences: 1

Context: ...ssions and # limitations under the License.  from typing import Optional, Union  import torch from packagi...

[View in documentation](flex_attention.py_docs.md)

### `version`

Occurrences: 4

Context: ...tional, Union  import torch from packaging import version  from ..utils import is_torch_flex_attn_available...

[View in documentation](flex_attention.py_docs.md)

