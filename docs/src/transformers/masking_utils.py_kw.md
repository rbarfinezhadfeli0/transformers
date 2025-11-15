# Keywords: masking_utils.py

**File**: `src/transformers/masking_utils.py`
**Keywords extracted**: 180

---

## Keyword Index

### `AttentionMask`

Occurrences: 5

Context: ...append(row)      return "\n".join(result)   class AttentionMask(torch.Tensor):     def __new__(cls, data, style=N...

[View in documentation](masking_utils.py_docs.md)

### `AttentionMaskInterface`

Occurrences: 4

Context: ...ual_than_2_6,     )     return block_mask   class AttentionMaskInterface(GeneralInterface):     # Class instance object, s...

[View in documentation](masking_utils.py_docs.md)

### `BlockMask`

Occurrences: 12

Context: ...    from torch.nn.attention.flex_attention import BlockMask, create_block_mask else:     # Register a fake ty...

[View in documentation](masking_utils.py_docs.md)

### `Cache`

Occurrences: 11

Context: ...orch.nn.functional as F  from .cache_utils import Cache from .configuration_utils import PreTrainedConfig...

[View in documentation](masking_utils.py_docs.md)

### `Callable`

Occurrences: 43

Context: ...nse. import itertools from collections.abc import Callable from typing import Optional, Union  import torch ...

[View in documentation](masking_utils.py_docs.md)

### `GeneralInterface`

Occurrences: 2

Context: ...xpu_available, logging from .utils.generic import GeneralInterface from .utils.import_utils import is_torch_flex_att...

[View in documentation](masking_utils.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](masking_utils.py_docs.md)

### `Optional`

Occurrences: 48

Context: ...ollections.abc import Callable from typing import Optional, Union  import torch import torch.nn.functional a...

[View in documentation](masking_utils.py_docs.md)

### `PreTrainedConfig`

Occurrences: 13

Context: ...ils import Cache from .configuration_utils import PreTrainedConfig from .utils import is_torch_xpu_available, loggin...

[View in documentation](masking_utils.py_docs.md)

### `PyTorch`

Occurrences: 2

Context: ...ts whether the causal mask can be ignored in case PyTorch's SDPA is used, rather relying on SDPA's `is_caus...

[View in documentation](masking_utils.py_docs.md)

### `RuntimeError`

Occurrences: 2

Context: ...le(arg) for arg in mask_functions):         raise RuntimeError(f"All inputs should be callable mask_functions: {...

[View in documentation](masking_utils.py_docs.md)

### `TransformGetItemToIndex`

Occurrences: 2

Context: ...rch._dynamo._trace_wrapped_higher_order_op import TransformGetItemToIndex   logger = logging.get_logger(__name__)   def and...

[View in documentation](masking_utils.py_docs.md)

### `ValueError`

Occurrences: 12

Context: ...houldn't have (torch<2.6)     else:         raise ValueError(             "The vmap functionality for mask cre...

[View in documentation](masking_utils.py_docs.md)

### `_DEFAULT_SPARSE_BLOCK_SIZE`

Occurrences: 1

Context: ...    from torch.nn.attention.flex_attention import _DEFAULT_SPARSE_BLOCK_SIZE as flex_default_block_size     from torch.nn.atte...

[View in documentation](masking_utils.py_docs.md)

### `__init__`

Occurrences: 1

Context: ..._subclass(cls, data, require_grad=False)      def __init__(self, data):         # You can initialize any add...

[View in documentation](masking_utils.py_docs.md)

### `__new__`

Occurrences: 1

Context: ...ult)   class AttentionMask(torch.Tensor):     def __new__(cls, data, style=None):         # Create a new in...

[View in documentation](masking_utils.py_docs.md)

### `__repr__`

Occurrences: 1

Context: ...})")         return "\n".join(total_vis)      def __repr__(self):         return self.to_string()      def _...

[View in documentation](masking_utils.py_docs.md)

### `__str__`

Occurrences: 1

Context: ..._(self):         return self.to_string()      def __str__(self):         return self.to_string()      @clas...

[View in documentation](masking_utils.py_docs.md)

### `_can_skip_causal_mask_xpu`

Occurrences: 2

Context: ...ding_length))     return local_padding_mask   def _can_skip_causal_mask_xpu(     padding_mask: Optional[torch.Tensor],     qu...

[View in documentation](masking_utils.py_docs.md)

### `_ignore_bidirectional_mask_sdpa`

Occurrences: 2

Context: ...   ):         return True      return False   def _ignore_bidirectional_mask_sdpa(padding_mask: Optional[torch.Tensor]) -> bool:   ...

[View in documentation](masking_utils.py_docs.md)

### `_ignore_causal_mask_sdpa`

Occurrences: 2

Context: ...nd not padding_mask[:, query_length:].any()   def _ignore_causal_mask_sdpa(     padding_mask: Optional[torch.Tensor],     qu...

[View in documentation](masking_utils.py_docs.md)

### `_non_vmap_expansion_sdpa`

Occurrences: 2

Context: ...=dims, out_dims=0)     return mask_function   def _non_vmap_expansion_sdpa(     batch_indices: torch.Tensor, head_indices: t...

[View in documentation](masking_utils.py_docs.md)

### `_preprocess_mask_arguments`

Occurrences: 5

Context: ...with export     return packed_sequence_mask   def _preprocess_mask_arguments(     config: PreTrainedConfig,     input_embeds: ...

[View in documentation](masking_utils.py_docs.md)

### `_vmap_expansion_sdpa`

Occurrences: 2

Context: ...l()):         return True      return False   def _vmap_expansion_sdpa(mask_function: Callable) -> Callable:     """    ...

[View in documentation](masking_utils.py_docs.md)

### `accept_dev`

Occurrences: 2

Context: ...equal_than_2_5 = is_torch_greater_or_equal("2.5", accept_dev=True) _is_torch_greater_or_equal_than_2_6 = is_to...

[View in documentation](masking_utils.py_docs.md)

### `add_offsets_to_mask_function`

Occurrences: 2

Context: ...k[batch_idx, kv_idx]      return inner_mask   def add_offsets_to_mask_function(mask_function: Callable, q_offset: int, kv_offset...

[View in documentation](masking_utils.py_docs.md)

### `allow_is_bidirectional_skip`

Occurrences: 10

Context: ... None,     allow_is_causal_skip: bool = True,     allow_is_bidirectional_skip: bool = False,     allow_torch_fix: bool = True, ...

[View in documentation](masking_utils.py_docs.md)

### `allow_is_causal_skip`

Occurrences: 26

Context: ...= None,     local_size: Optional[int] = None,     allow_is_causal_skip: bool = True,     allow_is_bidirectional_skip: bo...

[View in documentation](masking_utils.py_docs.md)

### `allow_torch_fix`

Occurrences: 6

Context: ...   allow_is_bidirectional_skip: bool = False,     allow_torch_fix: bool = True,     use_vmap: bool = False,     **k...

[View in documentation](masking_utils.py_docs.md)

### `and_mask`

Occurrences: 2

Context: ...lable mask_functions: {mask_functions}")      def and_mask(batch_idx, head_idx, q_idx, kv_idx):         resu...

[View in documentation](masking_utils.py_docs.md)

### `and_mask_function`

Occurrences: 28

Context: ... or_mask_function: Optional[Callable] = None,     and_mask_function: Optional[Callable] = None, ) -> Optional[Union[t...

[View in documentation](masking_utils.py_docs.md)

### `and_masks`

Occurrences: 12

Context: ...dex   logger = logging.get_logger(__name__)   def and_masks(*mask_functions: Callable) -> Callable:     """Re...

[View in documentation](masking_utils.py_docs.md)

### `aspect_ratio`

Occurrences: 4

Context: ...reserve aspect ratio within max grid size         aspect_ratio = 2 * w / h         if aspect_ratio > 1:         ...

[View in documentation](masking_utils.py_docs.md)

### `attention_chunk_size`

Occurrences: 3

Context: ...attention_mask      chunk_size = getattr(config, "attention_chunk_size", None)     if chunk_size is None:         raise ...

[View in documentation](masking_utils.py_docs.md)

### `attention_mask`

Occurrences: 88

Context: ...return inner_mask   def prepare_padding_mask(     attention_mask: Optional[torch.Tensor], kv_length: int, kv_offse...

[View in documentation](masking_utils.py_docs.md)

### `attn_implementation`

Occurrences: 1

Context: ...tern cannot be respected. You should use another `attn_implementation` when instantiating the model"         )      bat...

[View in documentation](masking_utils.py_docs.md)

### `attn_mask`

Occurrences: 1

Context: ...rnel (that can otherwise not be used if a custom `attn_mask` is     passed).     """     if padding_mask is n...

[View in documentation](masking_utils.py_docs.md)

### `b_idx`

Occurrences: 3

Context: ...map our mask_functions over the all 4 dimensions (b_idx, h_idx, q_idx, kv_idx) of the inputs.     Using v...

[View in documentation](masking_utils.py_docs.md)

### `batch_arange`

Occurrences: 3

Context: ...nction, padding_mask_function(padding_mask))      batch_arange = torch.arange(batch_size, device=cache_position....

[View in documentation](masking_utils.py_docs.md)

### `batch_dims`

Occurrences: 2

Context: ...block mask."""         dense_mask = self         *batch_dims, num_rows, num_cols = dense_mask.shape         to...

[View in documentation](masking_utils.py_docs.md)

### `batch_idx`

Occurrences: 19

Context: ...k_functions: {mask_functions}")      def and_mask(batch_idx, head_idx, q_idx, kv_idx):         result = q_idx...

[View in documentation](masking_utils.py_docs.md)

### `batch_indices`

Occurrences: 4

Context: ...mask_function   def _non_vmap_expansion_sdpa(     batch_indices: torch.Tensor, head_indices: torch.Tensor, q_indi...

[View in documentation](masking_utils.py_docs.md)

### `batch_size`

Occurrences: 58

Context: ...dices, q_indices, kv_indices   def sdpa_mask(     batch_size: int,     cache_position: torch.Tensor,     kv_le...

[View in documentation](masking_utils.py_docs.md)

### `bidirectional_mask_function`

Occurrences: 2

Context: ...al mask.     """     return kv_idx <= q_idx   def bidirectional_mask_function(batch_idx: int, head_idx: int, q_idx: int, kv_idx...

[View in documentation](masking_utils.py_docs.md)

### `block_mask`

Occurrences: 2

Context: ..._offset)      # Finally create the block mask     block_mask = create_block_mask(         mask_mod=mask_functi...

[View in documentation](masking_utils.py_docs.md)

### `block_vis`

Occurrences: 2

Context: ...batch or head")                 break             block_vis = tensor_to_mask_visual(dense_mask[batch_idx], gr...

[View in documentation](masking_utils.py_docs.md)

### `cache_position`

Occurrences: 53

Context: ...indices   def sdpa_mask(     batch_size: int,     cache_position: torch.Tensor,     kv_length: int,     kv_offset:...

[View in documentation](masking_utils.py_docs.md)

### `cache_utils`

Occurrences: 1

Context: ...port torch import torch.nn.functional as F  from .cache_utils import Cache from .configuration_utils import Pre...

[View in documentation](masking_utils.py_docs.md)

### `causal`

Occurrences: 33

Context: ...:     """     This creates a basic lower-diagonal causal mask.     """     return kv_idx <= q_idx   def bi...

[View in documentation](masking_utils.py_docs.md)

### `causal_mask`

Occurrences: 6

Context: ...al_skip = False      # We now create the mask     causal_mask = mask_interface(         batch_size=batch_size, ...

[View in documentation](masking_utils.py_docs.md)

### `causal_mask_function`

Occurrences: 8

Context: ...)         return result      return or_mask   def causal_mask_function(batch_idx: int, head_idx: int, q_idx: int, kv_idx...

[View in documentation](masking_utils.py_docs.md)

### `causal_masks`

Occurrences: 3

Context: ...hasattr(effective_config, "layer_types"):         causal_masks = {}         for layer_pattern in set(effective_c...

[View in documentation](masking_utils.py_docs.md)

### `chunk_size`

Occurrences: 11

Context: ...ndow      return inner_mask   def chunked_overlay(chunk_size: int, left_padding: torch.Tensor) -> Callable:   ...

[View in documentation](masking_utils.py_docs.md)

### `chunked_attention`

Occurrences: 2

Context: ...will return the mask corresponding to one of the "chunked_attention" layers (to align to what is needed in the     `m...

[View in documentation](masking_utils.py_docs.md)

### `chunked_causal_mask_function`

Occurrences: 3

Context: ...rlay(sliding_window), causal_mask_function)   def chunked_causal_mask_function(chunk_size: int, left_padding: torch.Tensor) -> C...

[View in documentation](masking_utils.py_docs.md)

### `chunked_overlay`

Occurrences: 2

Context: ...idx - sliding_window      return inner_mask   def chunked_overlay(chunk_size: int, left_padding: torch.Tensor) -> C...

[View in documentation](masking_utils.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...itations under the License. import itertools from collections.abc import Callable from typing import Optional, Unio...

[View in documentation](masking_utils.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...tional as F  from .cache_utils import Cache from .configuration_utils import PreTrainedConfig from .utils import is_tor...

[View in documentation](masking_utils.py_docs.md)

### `create_bidirectional_mask`

Occurrences: 1

Context: ...s for the mask     )     return causal_mask   def create_bidirectional_mask(     config: PreTrainedConfig,     input_embeds: ...

[View in documentation](masking_utils.py_docs.md)

### `create_block_mask`

Occurrences: 2

Context: ...rch.nn.attention.flex_attention import BlockMask, create_block_mask else:     # Register a fake type to avoid crashin...

[View in documentation](masking_utils.py_docs.md)

### `create_causal_mask`

Occurrences: 3

Context: ... packed_sequence_mask, kv_length, kv_offset   def create_causal_mask(     config: PreTrainedConfig,     input_embeds: ...

[View in documentation](masking_utils.py_docs.md)

### `create_chunked_causal_mask`

Occurrences: 3

Context: ...s for the mask     )     return causal_mask   def create_chunked_causal_mask(     config: PreTrainedConfig,     input_embeds: ...

[View in documentation](masking_utils.py_docs.md)

### `create_masks_for_generate`

Occurrences: 1

Context: ...d_attention": create_chunked_causal_mask, }   def create_masks_for_generate(     config: PreTrainedConfig,     input_embeds: ...

[View in documentation](masking_utils.py_docs.md)

### `create_sliding_window_causal_mask`

Occurrences: 3

Context: ...or the mask     )     return attention_mask   def create_sliding_window_causal_mask(     config: PreTrainedConfig,     input_embeds: ...

[View in documentation](masking_utils.py_docs.md)

### `dense_mask`

Occurrences: 3

Context: ...ring representation of the block mask."""         dense_mask = self         *batch_dims, num_rows, num_cols = ...

[View in documentation](masking_utils.py_docs.md)

### `dynamo_export`

Occurrences: 2

Context: ...e)     # When using `torch.export` or `torch.onnx.dynamo_export`, we must pass an example input, and `is_causal` ...

[View in documentation](masking_utils.py_docs.md)

### `eager_mask`

Occurrences: 2

Context: ...1, keepdim=True)      return attention_mask   def eager_mask(     batch_size: int,     cache_position: torch.T...

[View in documentation](masking_utils.py_docs.md)

### `early_exit`

Occurrences: 9

Context: ...y return different lengths.      Returns:         early_exit (`bool`):             Whether we should early exi...

[View in documentation](masking_utils.py_docs.md)

### `effective_config`

Occurrences: 6

Context: ...eside in the text config for composite models     effective_config = config.get_text_config()     # Prepare the mask...

[View in documentation](masking_utils.py_docs.md)

### `encoder_hidden_states`

Occurrences: 4

Context: ...,     attention_mask: Optional[torch.Tensor],     encoder_hidden_states: Optional[torch.Tensor] = None,     or_mask_funct...

[View in documentation](masking_utils.py_docs.md)

### `find_packed_sequence_indices`

Occurrences: 2

Context: ...ionMaskInterface = AttentionMaskInterface()   def find_packed_sequence_indices(position_ids: torch.Tensor) -> torch.Tensor:     ...

[View in documentation](masking_utils.py_docs.md)

### `first_dummy_value`

Occurrences: 2

Context: ... dim and the start of the 2nd one for example     first_dummy_value = position_ids[:, :1] - 1  # We just need the dif...

[View in documentation](masking_utils.py_docs.md)

### `flash_attention_mask`

Occurrences: 3

Context: ...e, dtype=dtype), min_dtype)     return mask   def flash_attention_mask(     batch_size: int,     cache_position: torch.T...

[View in documentation](masking_utils.py_docs.md)

### `flex_attention`

Occurrences: 3

Context: ...lex_attn_available():     from torch.nn.attention.flex_attention import _DEFAULT_SPARSE_BLOCK_SIZE as flex_default...

[View in documentation](masking_utils.py_docs.md)

### `flex_attention_mask`

Occurrences: 2

Context: ...tion_mask = None      return attention_mask   def flex_attention_mask(     batch_size: int,     cache_position: torch.T...

[View in documentation](masking_utils.py_docs.md)

### `flex_default_block_size`

Occurrences: 3

Context: ...ex_attention import _DEFAULT_SPARSE_BLOCK_SIZE as flex_default_block_size     from torch.nn.attention.flex_attention import...

[View in documentation](masking_utils.py_docs.md)

### `from_tensor`

Occurrences: 1

Context: ...return self.to_string()      @classmethod     def from_tensor(cls, tensor: torch.Tensor, style: Optional[str] =...

[View in documentation](masking_utils.py_docs.md)

### `full_attention`

Occurrences: 2

Context: ...will return the mask corresponding to one of the "full_attention" layers (to align     to what is needed in the `m...

[View in documentation](masking_utils.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...import TransformGetItemToIndex   logger = logging.get_logger(__name__)   def and_masks(*mask_functions: Callab...

[View in documentation](masking_utils.py_docs.md)

### `get_mask_sizes`

Occurrences: 1

Context: ...e:         kv_length, kv_offset = past_key_values.get_mask_sizes(cache_position, layer_idx)     # Otherwise, we in...

[View in documentation](masking_utils.py_docs.md)

### `get_style`

Occurrences: 2

Context: ..."∙" LOW_TRIANGLE = "⬕" UPPER_TRIANGLE = "⬔"   def get_style(style):     if style == "majong":         BLACK_S...

[View in documentation](masking_utils.py_docs.md)

### `get_text_config`

Occurrences: 1

Context: ...or composite models     effective_config = config.get_text_config()     # Prepare the mask args     mask_kwargs = {...

[View in documentation](masking_utils.py_docs.md)

### `grid_size`

Occurrences: 5

Context: ...sor_to_mask_visual(original_tensor: torch.Tensor, grid_size=(20, 40), style="majong") -> str:     BLACK_SQUAR...

[View in documentation](masking_utils.py_docs.md)

### `h_idx`

Occurrences: 3

Context: ... mask_functions over the all 4 dimensions (b_idx, h_idx, q_idx, kv_idx) of the inputs.     Using vmap her...

[View in documentation](masking_utils.py_docs.md)

### `head_arange`

Occurrences: 3

Context: ...nge(batch_size, device=cache_position.device)     head_arange = torch.arange(1, device=cache_position.device)  ...

[View in documentation](masking_utils.py_docs.md)

### `head_idx`

Occurrences: 12

Context: ...: {mask_functions}")      def and_mask(batch_idx, head_idx, q_idx, kv_idx):         result = q_idx.new_ones(...

[View in documentation](masking_utils.py_docs.md)

### `head_indices`

Occurrences: 4

Context: ..._expansion_sdpa(     batch_indices: torch.Tensor, head_indices: torch.Tensor, q_indices: torch.Tensor, kv_indice...

[View in documentation](masking_utils.py_docs.md)

### `hidden_dim`

Occurrences: 7

Context: ...ut embeddings of shape (batch_size, query_length, hidden_dim). This is used only to infer the             batc...

[View in documentation](masking_utils.py_docs.md)

### `ignore_causal_mask`

Occurrences: 1

Context: .../pytorch/issues/108108). Thus, we only set     # `ignore_causal_mask = True` if we are not tracing     if (         no...

[View in documentation](masking_utils.py_docs.md)

### `import_utils`

Occurrences: 1

Context: ...utils.generic import GeneralInterface from .utils.import_utils import is_torch_flex_attn_available, is_torch_gre...

[View in documentation](masking_utils.py_docs.md)

### `in_dims`

Occurrences: 1

Context: ...        mask_function = torch.vmap(mask_function, in_dims=dims, out_dims=0)     return mask_function   def ...

[View in documentation](masking_utils.py_docs.md)

### `inner_mask`

Occurrences: 10

Context: ... proper sliding     window mask.     """      def inner_mask(batch_idx: int, head_idx: int, q_idx: int, kv_idx...

[View in documentation](masking_utils.py_docs.md)

### `input_embeds`

Occurrences: 29

Context: ...mask_arguments(     config: PreTrainedConfig,     input_embeds: torch.Tensor,     attention_mask: Optional[Union...

[View in documentation](masking_utils.py_docs.md)

### `is_causal`

Occurrences: 7

Context: ...PyTorch's SDPA is used, rather relying on SDPA's `is_causal` argument.      In case no token is masked in the...

[View in documentation](masking_utils.py_docs.md)

### `is_compileable`

Occurrences: 4

Context: ...w_is_causal_skip = not (getattr(past_key_values, "is_compileable", False) and cache_position.shape[0] == 1)     el...

[View in documentation](masking_utils.py_docs.md)

### `is_sliding`

Occurrences: 9

Context: ... the full layers     if hasattr(past_key_values, "is_sliding") and False in past_key_values.is_sliding:       ...

[View in documentation](masking_utils.py_docs.md)

### `is_torch_flex_attn_available`

Occurrences: 2

Context: ... GeneralInterface from .utils.import_utils import is_torch_flex_attn_available, is_torch_greater_or_equal, is_tracing   if is_to...

[View in documentation](masking_utils.py_docs.md)

### `is_torch_greater_or_equal`

Occurrences: 3

Context: ...import_utils import is_torch_flex_attn_available, is_torch_greater_or_equal, is_tracing   if is_torch_flex_attn_available(): ...

[View in documentation](masking_utils.py_docs.md)

### `is_torch_xpu_available`

Occurrences: 2

Context: ..._utils import PreTrainedConfig from .utils import is_torch_xpu_available, logging from .utils.generic import GeneralInterf...

[View in documentation](masking_utils.py_docs.md)

### `is_tracing`

Occurrences: 4

Context: ...h_flex_attn_available, is_torch_greater_or_equal, is_tracing   if is_torch_flex_attn_available():     from tor...

[View in documentation](masking_utils.py_docs.md)

### `itertools`

Occurrences: 2

Context: ...sions and # limitations under the License. import itertools from collections.abc import Callable from typing ...

[View in documentation](masking_utils.py_docs.md)

### `key_value_length`

Occurrences: 1

Context: ...ng_mask` argument, if `query_length == 1` or     `key_value_length == query_length`, we rather rely on SDPA `is_caus...

[View in documentation](masking_utils.py_docs.md)

### `kv_arange`

Occurrences: 4

Context: ..., device=cache_position.device)     # Similar to `kv_arange = torch.arange(start=kv_offset, end=kv_offset + k...

[View in documentation](masking_utils.py_docs.md)

### `kv_idx`

Occurrences: 21

Context: ...}")      def and_mask(batch_idx, head_idx, q_idx, kv_idx):         result = q_idx.new_ones((), dtype=torch...

[View in documentation](masking_utils.py_docs.md)

### `kv_index`

Occurrences: 1

Context: ...re the mask should ALWAYS be at least of the max `kv_index` size in the dimension 1. This is because        ...

[View in documentation](masking_utils.py_docs.md)

### `kv_indices`

Occurrences: 4

Context: ...d_indices: torch.Tensor, q_indices: torch.Tensor, kv_indices: torch.Tensor ):     """     Used to broadcast ou...

[View in documentation](masking_utils.py_docs.md)

### `kv_length`

Occurrences: 55

Context: ...mask(     attention_mask: Optional[torch.Tensor], kv_length: int, kv_offset: int ) -> Optional[torch.Tensor]:...

[View in documentation](masking_utils.py_docs.md)

### `kv_offset`

Occurrences: 41

Context: ..._function(mask_function: Callable, q_offset: int, kv_offset: int) -> Callable:     """     This function adds...

[View in documentation](masking_utils.py_docs.md)

### `layer_idx`

Occurrences: 12

Context: ...e],     position_ids: Optional[torch.Tensor],     layer_idx: Optional[int], ) -> tuple[bool, Optional[Union[t...

[View in documentation](masking_utils.py_docs.md)

### `layer_pattern`

Occurrences: 3

Context: ...er_types"):         causal_masks = {}         for layer_pattern in set(effective_config.layer_types):            ...

[View in documentation](masking_utils.py_docs.md)

### `layer_types`

Occurrences: 2

Context: ...d several masks     if hasattr(effective_config, "layer_types"):         causal_masks = {}         for layer_pa...

[View in documentation](masking_utils.py_docs.md)

### `left_padding`

Occurrences: 5

Context: ...inner_mask   def chunked_overlay(chunk_size: int, left_padding: torch.Tensor) -> Callable:     """     This is a...

[View in documentation](masking_utils.py_docs.md)

### `left_padding_tokens`

Occurrences: 3

Context: ... the left padding tokens, not all of them         left_padding_tokens = (attention_mask.cumsum(dim=-1) == torch.zeros_l...

[View in documentation](masking_utils.py_docs.md)

### `local_attention_size`

Occurrences: 7

Context: ...],     query_length: int,     kv_length: int,     local_attention_size: Optional[int], ) -> bool:     """     XPU-specif...

[View in documentation](masking_utils.py_docs.md)

### `local_padding_mask`

Occurrences: 3

Context: ...ask to use by potentially padding it.     """     local_padding_mask = attention_mask     if attention_mask is not Non...

[View in documentation](masking_utils.py_docs.md)

### `local_size`

Occurrences: 5

Context: ...ttention_mask: Optional[torch.Tensor] = None,     local_size: Optional[int] = None,     allow_is_causal_skip: ...

[View in documentation](masking_utils.py_docs.md)

### `mask_factory_function`

Occurrences: 30

Context: ...e = input_embeds.shape[0], input_embeds.dtype     mask_factory_function = causal_mask_function     mask_interface = ALL_M...

[View in documentation](masking_utils.py_docs.md)

### `mask_function`

Occurrences: 37

Context: ...ow: int) -> Callable:     """     This return the mask_function function to create a sliding window mask.     """...

[View in documentation](masking_utils.py_docs.md)

### `mask_functions`

Occurrences: 12

Context: ...r = logging.get_logger(__name__)   def and_masks(*mask_functions: Callable) -> Callable:     """Returns a mask fun...

[View in documentation](masking_utils.py_docs.md)

### `mask_indices`

Occurrences: 3

Context: ...e and padding_mask.shape[-1] > kv_length:         mask_indices = torch.arange(kv_length, device=padding_mask.dev...

[View in documentation](masking_utils.py_docs.md)

### `mask_interface`

Occurrences: 12

Context: ... mask_factory_function = causal_mask_function     mask_interface = ALL_MASK_ATTENTION_FUNCTIONS[config._attn_imple...

[View in documentation](masking_utils.py_docs.md)

### `mask_kwargs`

Occurrences: 5

Context: ...get_text_config()     # Prepare the mask args     mask_kwargs = {         "config": effective_config,         "...

[View in documentation](masking_utils.py_docs.md)

### `mask_mod`

Occurrences: 1

Context: ... mask     block_mask = create_block_mask(         mask_mod=mask_function,         B=batch_size,         H=No...

[View in documentation](masking_utils.py_docs.md)

### `max_h`

Occurrences: 5

Context: ...style(style)     h, w = original_tensor.shape     max_h, max_w = grid_size     if not (h < max_h and w < ...

[View in documentation](masking_utils.py_docs.md)

### `max_w`

Occurrences: 4

Context: ...tyle)     h, w = original_tensor.shape     max_h, max_w = grid_size     if not (h < max_h and w < max_w):...

[View in documentation](masking_utils.py_docs.md)

### `min_dtype`

Occurrences: 2

Context: ...   use_vmap=use_vmap,         **kwargs,     )     min_dtype = torch.finfo(dtype).min     # we need 0s where t...

[View in documentation](masking_utils.py_docs.md)

### `model_patcher`

Occurrences: 1

Context: ...54a8e0e31ce74462bcacca576e/optimum/exporters/onnx/model_patcher.py#L362-L365     """     batch_indices = batch_in...

[View in documentation](masking_utils.py_docs.md)

### `modeling_xxx`

Occurrences: 4

Context: ...n" layers (to align     to what is needed in the `modeling_xxx.py` files).      Args:         config (`PreTraine...

[View in documentation](masking_utils.py_docs.md)

### `new_ones`

Occurrences: 1

Context: ... head_idx, q_idx, kv_idx):         result = q_idx.new_ones((), dtype=torch.bool)         for mask in mask_fu...

[View in documentation](masking_utils.py_docs.md)

### `new_zeros`

Occurrences: 1

Context: ... head_idx, q_idx, kv_idx):         result = q_idx.new_zeros((), dtype=torch.bool)         for mask in mask_fu...

[View in documentation](masking_utils.py_docs.md)

### `num_cols`

Occurrences: 1

Context: ... dense_mask = self         *batch_dims, num_rows, num_cols = dense_mask.shape         total_vis = []        ...

[View in documentation](masking_utils.py_docs.md)

### `num_rows`

Occurrences: 1

Context: ...""         dense_mask = self         *batch_dims, num_rows, num_cols = dense_mask.shape         total_vis = ...

[View in documentation](masking_utils.py_docs.md)

### `number_of_seen_tokens`

Occurrences: 9

Context: ...responding to padded tokens of shape (batch_size, number_of_seen_tokens+q_length)         local_size (`int`, optional):  ...

[View in documentation](masking_utils.py_docs.md)

### `or_mask`

Occurrences: 2

Context: ...lable mask_functions: {mask_functions}")      def or_mask(batch_idx, head_idx, q_idx, kv_idx):         resu...

[View in documentation](masking_utils.py_docs.md)

### `or_mask_function`

Occurrences: 28

Context: ... position_ids: Optional[torch.Tensor] = None,     or_mask_function: Optional[Callable] = None,     and_mask_function...

[View in documentation](masking_utils.py_docs.md)

### `or_masks`

Occurrences: 5

Context: ...         return result      return and_mask   def or_masks(*mask_functions: Callable) -> Callable:     """Re...

[View in documentation](masking_utils.py_docs.md)

### `original_tensor`

Occurrences: 4

Context: ...BLACK_SQUARE}{RESET}"   def tensor_to_mask_visual(original_tensor: torch.Tensor, grid_size=(20, 40), style="majong"...

[View in documentation](masking_utils.py_docs.md)

### `out_dims`

Occurrences: 1

Context: ...unction = torch.vmap(mask_function, in_dims=dims, out_dims=0)     return mask_function   def _non_vmap_expan...

[View in documentation](masking_utils.py_docs.md)

### `output_size`

Occurrences: 1

Context: ...ns         tensor = F.adaptive_avg_pool2d(tensor, output_size=(h, w))[0, 0]  # Remove extra dims     else:     ...

[View in documentation](masking_utils.py_docs.md)

### `packed_sequence_mask`

Occurrences: 19

Context: ...rn inner_mask   def packed_sequence_mask_function(packed_sequence_mask: torch.Tensor) -> Callable:     """     This retu...

[View in documentation](masking_utils.py_docs.md)

### `packed_sequence_mask_function`

Occurrences: 4

Context: ...k[batch_idx, kv_idx]      return inner_mask   def packed_sequence_mask_function(packed_sequence_mask: torch.Tensor) -> Callable: ...

[View in documentation](masking_utils.py_docs.md)

### `pad_len`

Occurrences: 5

Context: ...iples of this as a minimum to ensure this         pad_len = ((attention_mask.shape[1] // flex_default_block...

[View in documentation](masking_utils.py_docs.md)

### `padding_length`

Occurrences: 2

Context: ...t None:         # Pad it if necessary         if (padding_length := kv_length + kv_offset - attention_mask.shape[-...

[View in documentation](masking_utils.py_docs.md)

### `padding_mask`

Occurrences: 33

Context: ...causal_mask_function)   def padding_mask_function(padding_mask: torch.Tensor) -> Callable:     """     This retu...

[View in documentation](masking_utils.py_docs.md)

### `padding_mask_function`

Occurrences: 3

Context: ..._size, left_padding), causal_mask_function)   def padding_mask_function(padding_mask: torch.Tensor) -> Callable:     """ ...

[View in documentation](masking_utils.py_docs.md)

### `past_key_values`

Occurrences: 36

Context: ...lockMask]],     cache_position: torch.Tensor,     past_key_values: Optional[Cache],     position_ids: Optional[torc...

[View in documentation](masking_utils.py_docs.md)

### `position_diff`

Occurrences: 2

Context: ...ust need the diff on this first value to be 1     position_diff = torch.diff(position_ids, prepend=first_dummy_va...

[View in documentation](masking_utils.py_docs.md)

### `position_ids`

Occurrences: 25

Context: ...askInterface()   def find_packed_sequence_indices(position_ids: torch.Tensor) -> torch.Tensor:     """     Find ...

[View in documentation](masking_utils.py_docs.md)

### `positions_ids`

Occurrences: 1

Context: ...eparate different sequences is when 2 consecutive positions_ids are separated by more than 1. So     # taking the...

[View in documentation](masking_utils.py_docs.md)

### `prepare_padding_mask`

Occurrences: 3

Context: ... kv_idx + kv_offset)      return inner_mask   def prepare_padding_mask(     attention_mask: Optional[torch.Tensor], kv_l...

[View in documentation](masking_utils.py_docs.md)

### `q_idx`

Occurrences: 23

Context: ...nctions}")      def and_mask(batch_idx, head_idx, q_idx, kv_idx):         result = q_idx.new_ones((), dty...

[View in documentation](masking_utils.py_docs.md)

### `q_indices`

Occurrences: 4

Context: ...ndices: torch.Tensor, head_indices: torch.Tensor, q_indices: torch.Tensor, kv_indices: torch.Tensor ):     ""...

[View in documentation](masking_utils.py_docs.md)

### `q_length`

Occurrences: 14

Context: ...okens of shape (batch_size, number_of_seen_tokens+q_length)         local_size (`int`, optional):           ...

[View in documentation](masking_utils.py_docs.md)

### `q_offset`

Occurrences: 4

Context: ...offsets_to_mask_function(mask_function: Callable, q_offset: int, kv_offset: int) -> Callable:     """     Th...

[View in documentation](masking_utils.py_docs.md)

### `query_length`

Occurrences: 38

Context: ...pu(     padding_mask: Optional[torch.Tensor],     query_length: int,     kv_length: int,     local_attention_siz...

[View in documentation](masking_utils.py_docs.md)

### `require_grad`

Occurrences: 1

Context: ...    return torch.Tensor._make_subclass(cls, data, require_grad=False)      def __init__(self, data):         # Y...

[View in documentation](masking_utils.py_docs.md)

### `sdpa`

Occurrences: 10

Context: ...tween attention interfaces (i.e. between flex and sdpa/eager, FA2 being a bit different).     """     # ...

[View in documentation](masking_utils.py_docs.md)

### `sdpa_mask`

Occurrences: 6

Context: ...ndices, head_indices, q_indices, kv_indices   def sdpa_mask(     batch_size: int,     cache_position: torch.T...

[View in documentation](masking_utils.py_docs.md)

### `seq_lens`

Occurrences: 1

Context: ...he 2D mask which will then be used to extract the seq_lens.     We just slice it in case of sliding window. ...

[View in documentation](masking_utils.py_docs.md)

### `sliding_attention`

Occurrences: 2

Context: ...will return the mask corresponding to one of the "sliding_attention" layers (to align to what is needed in the     `m...

[View in documentation](masking_utils.py_docs.md)

### `sliding_window`

Occurrences: 12

Context: ...   return q_idx >= 0   def sliding_window_overlay(sliding_window: int) -> Callable:     """     This is an overlay...

[View in documentation](masking_utils.py_docs.md)

### `sliding_window_causal_mask_function`

Occurrences: 3

Context: ..._idx]) // chunk_size      return inner_mask   def sliding_window_causal_mask_function(sliding_window: int) -> Callable:     """     Thi...

[View in documentation](masking_utils.py_docs.md)

### `sliding_window_overlay`

Occurrences: 2

Context: ...ap expansion.     """     return q_idx >= 0   def sliding_window_overlay(sliding_window: int) -> Callable:     """     Thi...

[View in documentation](masking_utils.py_docs.md)

### `tensor_to_mask_visual`

Occurrences: 2

Context: ...EN_SQUARE = f"{GREEN}{BLACK_SQUARE}{RESET}"   def tensor_to_mask_visual(original_tensor: torch.Tensor, grid_size=(20, 40)...

[View in documentation](masking_utils.py_docs.md)

### `to_string`

Occurrences: 4

Context: ...nal metadata here if needed         pass      def to_string(self, grid_size=(20, 40), limit=4):         """Re...

[View in documentation](masking_utils.py_docs.md)

### `torch`

Occurrences: 153

Context: ...llable from typing import Optional, Union  import torch import torch.nn.functional as F  from .cache_util...

[View in documentation](masking_utils.py_docs.md)

### `torch._dynamo._trace_wrapped_higher_order_op`

Occurrences: 1

Context: ... if _is_torch_greater_or_equal_than_2_6:     from torch._dynamo._trace_wrapped_higher_order_op import TransformGetItemToIndex   logger = logging...

[View in documentation](masking_utils.py_docs.md)

### `torch.nn.attention.flex_attention`

Occurrences: 2

Context: ...ing   if is_torch_flex_attn_available():     from torch.nn.attention.flex_attention import _DEFAULT_SPARSE_BLOCK_SIZE as flex_default...

[View in documentation](masking_utils.py_docs.md)

### `torch.nn.functional`

Occurrences: 3

Context: ...yping import Optional, Union  import torch import torch.nn.functional as F  from .cache_utils import Cache from .config...

[View in documentation](masking_utils.py_docs.md)

### `total_vis`

Occurrences: 7

Context: ...ms, num_rows, num_cols = dense_mask.shape         total_vis = []          for idx, batch_idx in enumerate(ite...

[View in documentation](masking_utils.py_docs.md)

### `trace_rules`

Occurrences: 1

Context: ...ontains__ | __contains__, skipped     # according trace_rules.lookup SKIP_DIRS'` -- can be removed when we requ...

[View in documentation](masking_utils.py_docs.md)

### `typing`

Occurrences: 1

Context: ...ertools from collections.abc import Callable from typing import Optional, Union  import torch import torch...

[View in documentation](masking_utils.py_docs.md)

### `use_vmap`

Occurrences: 28

Context: ...ol = False,     allow_torch_fix: bool = True,     use_vmap: bool = False,     **kwargs, ) -> Optional[torch....

[View in documentation](masking_utils.py_docs.md)

### `which`

Occurrences: 19

Context: ...orted model will hard-code `is_causal=True`     # which is in general wrong (see https://github.com/pytor...

[View in documentation](masking_utils.py_docs.md)

### `zeros_like`

Occurrences: 1

Context: ..._tokens = (attention_mask.cumsum(dim=-1) == torch.zeros_like(attention_mask)).sum(dim=-1)     else:         le...

[View in documentation](masking_utils.py_docs.md)

