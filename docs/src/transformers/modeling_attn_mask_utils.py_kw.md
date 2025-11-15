# Keywords: modeling_attn_mask_utils.py

**File**: `src/transformers/modeling_attn_mask_utils.py`
**Keywords extracted**: 73

---

## Keyword Index

### `AttentionMaskConverter`

Occurrences: 11

Context: ...chdynamo_compiling, is_tracing   @dataclass class AttentionMaskConverter:     """     A utility attention mask class that ...

[View in documentation](modeling_attn_mask_utils.py_docs.md)

### `BoolTensor`

Occurrences: 1

Context: ...unattended expects a float `expanded_mask`, got a BoolTensor."             )          return expanded_mask.mul...

[View in documentation](modeling_attn_mask_utils.py_docs.md)

### `FloatTensor`

Occurrences: 1

Context: ... _unmask_unattended(         expanded_mask: torch.FloatTensor,         min_dtype: float,     ):         # fmt: ...

[View in documentation](modeling_attn_mask_utils.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2023 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](modeling_attn_mask_utils.py_docs.md)

### `NotImplementedError`

Occurrences: 1

Context: ...elf.sliding_window is not None:             raise NotImplementedError("Sliding window is currently only implemented for...

[View in documentation](modeling_attn_mask_utils.py_docs.md)

### `Optional`

Occurrences: 16

Context: ...m dataclasses import dataclass from typing import Optional, Union  import torch  from .utils.import_utils im...

[View in documentation](modeling_attn_mask_utils.py_docs.md)

### `PyTorch`

Occurrences: 3

Context: ...iagonal=diagonal)             # Recent changes in PyTorch prevent mutations on tensors converted with aten:...

[View in documentation](modeling_attn_mask_utils.py_docs.md)

### `TorchDynamo`

Occurrences: 1

Context: ...sk is None:             # TODO: When tracing with TorchDynamo with fullgraph=True, the model is recompiled depe...

[View in documentation](modeling_attn_mask_utils.py_docs.md)

### `TypeError`

Occurrences: 1

Context: ...en > 1` condition for `is_causal`             # ("TypeError: scaled_dot_product_attention(): argument 'is_cau...

[View in documentation](modeling_attn_mask_utils.py_docs.md)

### `ValueError`

Occurrences: 5

Context: ...e and self.sliding_window <= 0:             raise ValueError(                 f"Make sure that when passing `s...

[View in documentation](modeling_attn_mask_utils.py_docs.md)

### `__init__`

Occurrences: 1

Context: ... is_causal: bool     sliding_window: int      def __init__(self, is_causal: bool, sliding_window: Optional[i...

[View in documentation](modeling_attn_mask_utils.py_docs.md)

### `_create_4d_causal_attention_mask`

Occurrences: 1

Context: ...sk(mask=mask, dtype=dtype, tgt_len=tgt_len)   def _create_4d_causal_attention_mask(     input_shape: Union[torch.Size, tuple, list],...

[View in documentation](modeling_attn_mask_utils.py_docs.md)

### `_expand_mask`

Occurrences: 4

Context: ...n, src_seq_len]         expanded_attn_mask = self._expand_mask(attention_mask_2d, dtype, tgt_len=input_shape[-1]...

[View in documentation](modeling_attn_mask_utils.py_docs.md)

### `_ignore_causal_mask_sdpa`

Occurrences: 2

Context: ...dim=-1, keepdim=True))      @staticmethod     def _ignore_causal_mask_sdpa(         attention_mask: Optional[torch.Tensor], ...

[View in documentation](modeling_attn_mask_utils.py_docs.md)

### `_make_causal_mask`

Occurrences: 3

Context: ...ow is not None:             causal_4d_mask = self._make_causal_mask(                 input_shape,                 dty...

[View in documentation](modeling_attn_mask_utils.py_docs.md)

### `_prepare_4d_attention_mask`

Occurrences: 1

Context: ...             )      return expanded_4d_mask   def _prepare_4d_attention_mask(mask: torch.Tensor, dtype: torch.dtype, tgt_len: ...

[View in documentation](modeling_attn_mask_utils.py_docs.md)

### `_prepare_4d_attention_mask_for_sdpa`

Occurrences: 1

Context: ...sk(mask=mask, dtype=dtype, tgt_len=tgt_len)   def _prepare_4d_attention_mask_for_sdpa(mask: torch.Tensor, dtype: torch.dtype, tgt_len: ...

[View in documentation](modeling_attn_mask_utils.py_docs.md)

### `_prepare_4d_causal_attention_mask`

Occurrences: 2

Context: ...rch 2.3.          return ignore_causal_mask   def _prepare_4d_causal_attention_mask(     attention_mask: Optional[torch.Tensor],     ...

[View in documentation](modeling_attn_mask_utils.py_docs.md)

### `_prepare_4d_causal_attention_mask_for_sdpa`

Occurrences: 1

Context: ...dapted from _prepare_4d_causal_attention_mask def _prepare_4d_causal_attention_mask_for_sdpa(     attention_mask: Optional[torch.Tensor],     ...

[View in documentation](modeling_attn_mask_utils.py_docs.md)

### `_unmask_unattended`

Occurrences: 3

Context: ...orch.finfo(dtype).min)      @staticmethod     def _unmask_unattended(         expanded_mask: torch.FloatTensor,       ...

[View in documentation](modeling_attn_mask_utils.py_docs.md)

### `attention_mask`

Occurrences: 36

Context: ...large negative bias to not-attended positions. If attention_mask is         causal, a causal mask will be added.  ...

[View in documentation](modeling_attn_mask_utils.py_docs.md)

### `attn_mask`

Occurrences: 4

Context: ...rnel (that can otherwise not be used if a custom `attn_mask` is         passed).         """          _, quer...

[View in documentation](modeling_attn_mask_utils.py_docs.md)

### `attn_mask_converter`

Occurrences: 8

Context: ...n, a sliding window should be passed.     """     attn_mask_converter = AttentionMaskConverter(is_causal=True, sliding_...

[View in documentation](modeling_attn_mask_utils.py_docs.md)

### `batch_size`

Occurrences: 16

Context: ...ded window         - Convert a 2d attention mask (batch_size, query_length) to a 4d attention mask (batch_size...

[View in documentation](modeling_attn_mask_utils.py_docs.md)

### `causal_mask`

Occurrences: 1

Context: ...   # Attend to all tokens in masked rows from the causal_mask, for example the relevant first rows when        ...

[View in documentation](modeling_attn_mask_utils.py_docs.md)

### `class`

Occurrences: 3

Context: ...ns under the License. """ IMPORTANT NOTICE: Every class and function in this file is deprecated in favor ...

[View in documentation](modeling_attn_mask_utils.py_docs.md)

### `context_mask`

Occurrences: 2

Context: ...y_values_length - sliding_window - 1              context_mask = torch.tril(torch.ones_like(mask, dtype=torch.bo...

[View in documentation](modeling_attn_mask_utils.py_docs.md)

### `dataclass`

Occurrences: 2

Context: ...moved in the future. """  from dataclasses import dataclass from typing import Optional, Union  import torch ...

[View in documentation](modeling_attn_mask_utils.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...now, and will be removed in the future. """  from dataclasses import dataclass from typing import Optional, Uni...

[View in documentation](modeling_attn_mask_utils.py_docs.md)

### `dynamo_export`

Occurrences: 1

Context: ...using             # `torch.export` or `torch.onnx.dynamo_export`, we must pass an example input, and `is_causal` ...

[View in documentation](modeling_attn_mask_utils.py_docs.md)

### `expanded_attn_mask`

Occurrences: 5

Context: ...en] -> [bsz, 1, tgt_seq_len, src_seq_len]         expanded_attn_mask = self._expand_mask(attention_mask_2d, dtype, tgt...

[View in documentation](modeling_attn_mask_utils.py_docs.md)

### `expanded_mask`

Occurrences: 11

Context: ..._len if tgt_len is not None else src_len          expanded_mask = mask[:, None, None, :].expand(bsz, 1, tgt_len, ...

[View in documentation](modeling_attn_mask_utils.py_docs.md)

### `expected_shape`

Occurrences: 3

Context: ... None and len(attention_mask.shape) == 4:         expected_shape = (input_shape[0], 1, input_shape[1], key_value_l...

[View in documentation](modeling_attn_mask_utils.py_docs.md)

### `from`

Occurrences: 11

Context: ... for now, and will be removed in the future. """  from dataclasses import dataclass from typing import O...

[View in documentation](modeling_attn_mask_utils.py_docs.md)

### `head_dim`

Occurrences: 2

Context: ...    """         Creates a causal 4D mask of (bsz, head_dim=1, query_length, key_value_length) shape and adds...

[View in documentation](modeling_attn_mask_utils.py_docs.md)

### `ignore_causal_mask`

Occurrences: 7

Context: ... is_tracing_ = is_tracing(inputs_embeds)          ignore_causal_mask = False          if attention_mask is None:      ...

[View in documentation](modeling_attn_mask_utils.py_docs.md)

### `import_utils`

Occurrences: 1

Context: ...import Optional, Union  import torch  from .utils.import_utils import is_torchdynamo_compiling, is_tracing   @da...

[View in documentation](modeling_attn_mask_utils.py_docs.md)

### `input_ids_shape`

Occurrences: 2

Context: ... @staticmethod     def _make_causal_mask(         input_ids_shape: torch.Size,         dtype: torch.dtype,         ...

[View in documentation](modeling_attn_mask_utils.py_docs.md)

### `input_shape`

Occurrences: 25

Context: ...ed, create a new causal mask and cache it         input_shape = (batch_size, query_length)         past_key_val...

[View in documentation](modeling_attn_mask_utils.py_docs.md)

### `inputs_embeds`

Occurrences: 18

Context: ...  attention_mask: Optional[torch.Tensor],         inputs_embeds: torch.Tensor,         past_key_values_length: in...

[View in documentation](modeling_attn_mask_utils.py_docs.md)

### `inverted_mask`

Occurrences: 6

Context: ...pand(bsz, 1, tgt_len, src_len).to(dtype)          inverted_mask = torch.tensor(1.0, dtype=dtype) - expanded_mask ...

[View in documentation](modeling_attn_mask_utils.py_docs.md)

### `is_causal`

Occurrences: 21

Context: ... 0.0000e+00]]]])     ```      Parameters:         is_causal (`bool`):             Whether the attention mask ...

[View in documentation](modeling_attn_mask_utils.py_docs.md)

### `is_torchdynamo_compiling`

Occurrences: 2

Context: ...on  import torch  from .utils.import_utils import is_torchdynamo_compiling, is_tracing   @dataclass class AttentionMaskConve...

[View in documentation](modeling_attn_mask_utils.py_docs.md)

### `is_tracing`

Occurrences: 4

Context: ...ils.import_utils import is_torchdynamo_compiling, is_tracing   @dataclass class AttentionMaskConverter:     ""...

[View in documentation](modeling_attn_mask_utils.py_docs.md)

### `is_tracing_`

Occurrences: 5

Context: ... = query_length + past_key_values_length          is_tracing_ = is_tracing(inputs_embeds)          ignore_causa...

[View in documentation](modeling_attn_mask_utils.py_docs.md)

### `is_training`

Occurrences: 2

Context: ...    sliding_window: Optional[int] = None,         is_training: bool = False,     ) -> bool:         """        ...

[View in documentation](modeling_attn_mask_utils.py_docs.md)

### `key_value_length`

Occurrences: 41

Context: ...tion mask (batch_size, 1, query_length,           key_value_length) that can be multiplied with attention scores    ...

[View in documentation](modeling_attn_mask_utils.py_docs.md)

### `mask_cond`

Occurrences: 3

Context: ...), torch.finfo(dtype).min, device=device)         mask_cond = torch.arange(mask.size(-1), device=device)     ...

[View in documentation](modeling_attn_mask_utils.py_docs.md)

### `masked_fill`

Occurrences: 3

Context: ...:             expanded_attn_mask = causal_4d_mask.masked_fill(expanded_attn_mask.bool(), torch.finfo(dtype).min...

[View in documentation](modeling_attn_mask_utils.py_docs.md)

### `masked_fill_`

Occurrences: 2

Context: ...arange(mask.size(-1), device=device)         mask.masked_fill_(mask_cond < (mask_cond + 1).view(mask.size(-1), 1...

[View in documentation](modeling_attn_mask_utils.py_docs.md)

### `masking_utils`

Occurrences: 1

Context: ...precated in favor of using the much more general `masking_utils.py` primitives. New code should not rely on it, i...

[View in documentation](modeling_attn_mask_utils.py_docs.md)

### `min_dtype`

Occurrences: 3

Context: ...        expanded_mask: torch.FloatTensor,         min_dtype: float,     ):         # fmt: off         """    ...

[View in documentation](modeling_attn_mask_utils.py_docs.md)

### `modeling_attn_mask_utils`

Occurrences: 1

Context: ...on     >>> import torch     >>> from transformers.modeling_attn_mask_utils import AttentionMaskConverter      >>> converter ...

[View in documentation](modeling_attn_mask_utils.py_docs.md)

### `num_masks`

Occurrences: 2

Context: ...h/issues/110213          `expanded_mask` is [bsz, num_masks, tgt_seq_len, src_seq_len] or [bsz, tgt_seq_len, ...

[View in documentation](modeling_attn_mask_utils.py_docs.md)

### `ones_like`

Occurrences: 1

Context: ... - 1              context_mask = torch.tril(torch.ones_like(mask, dtype=torch.bool), diagonal=diagonal)      ...

[View in documentation](modeling_attn_mask_utils.py_docs.md)

### `past_key_values_length`

Occurrences: 22

Context: ... input_shape = (batch_size, query_length)         past_key_values_length = key_value_length - query_length          # crea...

[View in documentation](modeling_attn_mask_utils.py_docs.md)

### `q_len`

Occurrences: 3

Context: ...     # hard-coded. If a user exports a model with q_len > 1, the exported model will hard-code `is_causal...

[View in documentation](modeling_attn_mask_utils.py_docs.md)

### `query_length`

Occurrences: 29

Context: ...       - Convert a 2d attention mask (batch_size, query_length) to a 4d attention mask (batch_size, 1, query_len...

[View in documentation](modeling_attn_mask_utils.py_docs.md)

### `scaled_dot_product_attention`

Occurrences: 4

Context: ...        using left padding. This is required by F.scaled_dot_product_attention memory-efficient attention path.         Details:...

[View in documentation](modeling_attn_mask_utils.py_docs.md)

### `seq_len`

Occurrences: 4

Context: ...gth          # create causal mask         # [bsz, seq_len] -> [bsz, 1, tgt_seq_len, src_seq_len]         ca...

[View in documentation](modeling_attn_mask_utils.py_docs.md)

### `sliding_window`

Occurrences: 38

Context: ...ctional (causal) or bi-directional mask.          sliding_window (`int`, *optional*):             Optionally, the ...

[View in documentation](modeling_attn_mask_utils.py_docs.md)

### `src_len`

Occurrences: 3

Context: ..._seq_len, src_seq_len]`.         """         bsz, src_len = mask.size()         tgt_len = tgt_len if tgt_le...

[View in documentation](modeling_attn_mask_utils.py_docs.md)

### `src_seq_len`

Occurrences: 7

Context: ...        # [bsz, seq_len] -> [bsz, 1, tgt_seq_len, src_seq_len]         causal_4d_mask = None         if input_s...

[View in documentation](modeling_attn_mask_utils.py_docs.md)

### `symbolic_trace`

Occurrences: 2

Context: ... + past_key_values_length      # torch.jit.trace, symbolic_trace and torchdynamo with fullgraph=True are unable to...

[View in documentation](modeling_attn_mask_utils.py_docs.md)

### `tgt_len`

Occurrences: 23

Context: ...ask = self._expand_mask(attention_mask_2d, dtype, tgt_len=input_shape[-1]).to(             attention_mask_2...

[View in documentation](modeling_attn_mask_utils.py_docs.md)

### `tgt_seq_len`

Occurrences: 6

Context: ... causal mask         # [bsz, seq_len] -> [bsz, 1, tgt_seq_len, src_seq_len]         causal_4d_mask = None      ...

[View in documentation](modeling_attn_mask_utils.py_docs.md)

### `that`

Occurrences: 8

Context: ...erter:     """     A utility attention mask class that allows one to:         - Create a causal 4d mask ...

[View in documentation](modeling_attn_mask_utils.py_docs.md)

### `to_4d`

Occurrences: 4

Context: ... = AttentionMaskConverter(True)     >>> converter.to_4d(torch.tensor([[0, 0, 0, 1, 1]]), 5, key_value_len...

[View in documentation](modeling_attn_mask_utils.py_docs.md)

### `to_causal_4d`

Occurrences: 5

Context: ...t `{self.sliding_window}`"             )      def to_causal_4d(         self,         batch_size: int,         q...

[View in documentation](modeling_attn_mask_utils.py_docs.md)

### `torch`

Occurrences: 71

Context: ...aclass from typing import Optional, Union  import torch  from .utils.import_utils import is_torchdynamo_c...

[View in documentation](modeling_attn_mask_utils.py_docs.md)

### `transformers.modeling_attn_mask_utils`

Occurrences: 1

Context: ...      ```python     >>> import torch     >>> from transformers.modeling_attn_mask_utils import AttentionMaskConverter      >>> converter ...

[View in documentation](modeling_attn_mask_utils.py_docs.md)

### `typing`

Occurrences: 1

Context: ...ture. """  from dataclasses import dataclass from typing import Optional, Union  import torch  from .utils...

[View in documentation](modeling_attn_mask_utils.py_docs.md)

