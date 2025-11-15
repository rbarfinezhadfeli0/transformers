# Keywords: cache.py

**File**: `src/transformers/generation/continuous_batching/cache.py`
**Keywords extracted**: 142

---

## Keyword Index

### `CacheAllocator`

Occurrences: 2

Context: ... attach_tracer, traced from .cache_manager import CacheAllocator, FullAttentionCacheAllocator, SlidingAttentionCac...

[View in documentation](cache.py_docs.md)

### `FullAttentionCacheAllocator`

Occurrences: 2

Context: ...traced from .cache_manager import CacheAllocator, FullAttentionCacheAllocator, SlidingAttentionCacheAllocator from .requests im...

[View in documentation](cache.py_docs.md)

### `GenerationConfig`

Occurrences: 2

Context: ...fig from ...generation.configuration_utils import GenerationConfig from ...utils.metrics import attach_tracer, trace...

[View in documentation](cache.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](cache.py_docs.md)

### `MemoryError`

Occurrences: 1

Context: ...y_footprint > available_memory:             raise MemoryError(f"Memory footprint {memory_footprint} is more tha...

[View in documentation](cache.py_docs.md)

### `Optional`

Occurrences: 6

Context: ...m math import floor, gcd, sqrt from typing import Optional  import torch  from ...configuration_utils import...

[View in documentation](cache.py_docs.md)

### `PagedAttentionCache`

Occurrences: 2

Context: ...ayer_groups, group_types   @attach_tracer() class PagedAttentionCache:     """     Manages the cache for a paged attent...

[View in documentation](cache.py_docs.md)

### `PagedAttentionMemoryHandler`

Occurrences: 2

Context: ..." in group_types else 1          memory_handler = PagedAttentionMemoryHandler(             block_size=self.block_size,         ...

[View in documentation](cache.py_docs.md)

### `PreTrainedConfig`

Occurrences: 3

Context: ... import torch  from ...configuration_utils import PreTrainedConfig from ...generation.configuration_utils import Gen...

[View in documentation](cache.py_docs.md)

### `SlidingAttentionCacheAllocator`

Occurrences: 2

Context: ...port CacheAllocator, FullAttentionCacheAllocator, SlidingAttentionCacheAllocator from .requests import get_device_and_memory_break...

[View in documentation](cache.py_docs.md)

### `ValueError`

Occurrences: 4

Context: ...value_heads % tp_size != 0:                 raise ValueError(                     f"Number of key value heads ...

[View in documentation](cache.py_docs.md)

### `__init__`

Occurrences: 2

Context: ... quite long, maybe a refactor is in order     def __init__(         self,         config: PreTrainedConfig, ...

[View in documentation](cache.py_docs.md)

### `activation_dtype`

Occurrences: 4

Context: ...up),             M * (peak_activation_per_token * activation_dtype + 28 + 4 * num_group),         ])          where ...

[View in documentation](cache.py_docs.md)

### `activation_dtype_size`

Occurrences: 7

Context: ...eak_activation_per_token * max_tokens_per_batch * activation_dtype_size     - Static tensors: the space taken by the inpu...

[View in documentation](cache.py_docs.md)

### `activation_memory_footprint`

Occurrences: 3

Context: ... * self.page_size * cache_dtype.itemsize          activation_memory_footprint = self.peak_activation_per_token * self._activati...

[View in documentation](cache.py_docs.md)

### `allocate_blocks`

Occurrences: 2

Context: ...up_cache_managers.append(cm)      @traced     def allocate_blocks(self, n_blocks: int, request_id: str) -> int:    ...

[View in documentation](cache.py_docs.md)

### `attach_tracer`

Occurrences: 2

Context: ...ort GenerationConfig from ...utils.metrics import attach_tracer, traced from .cache_manager import CacheAllocator...

[View in documentation](cache.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ...: 4 * max_tokens_per_batch * int32_size         - attention_mask: num_attention_masks * num_pages * max_tokens_per...

[View in documentation](cache.py_docs.md)

### `attention_memory_footprint`

Occurrences: 3

Context: ...tokens * 4  # second 4 is for int32 size          attention_memory_footprint = self.num_attention_masks * self._activation_dty...

[View in documentation](cache.py_docs.md)

### `attn_type`

Occurrences: 4

Context: ...types", None)     if layer_types is None:         attn_type = "sliding_attention" if getattr(config, "sliding...

[View in documentation](cache.py_docs.md)

### `available_memory`

Occurrences: 12

Context: ...cated = get_device_and_memory_breakdown()         available_memory = total - max(allocated, reserved)         availa...

[View in documentation](cache.py_docs.md)

### `block_size`

Occurrences: 19

Context: ...blocks:     - Blocks: A block is a collection of `block_size` pages, serving as the allocation unit to reduce ...

[View in documentation](cache.py_docs.md)

### `cache`

Occurrences: 56

Context: ...lass PagedAttentionCache:     """     Manages the cache for a paged attention mechanism, inspired by VLLM...

[View in documentation](cache.py_docs.md)

### `cache_dtype`

Occurrences: 21

Context: ...ch caused OOMs in our benchmarking CI             cache_dtype=self.dtype,         )          # Add the inferred...

[View in documentation](cache.py_docs.md)

### `cache_manager`

Occurrences: 1

Context: ....utils.metrics import attach_tracer, traced from .cache_manager import CacheAllocator, FullAttentionCacheAllocato...

[View in documentation](cache.py_docs.md)

### `cache_memory`

Occurrences: 7

Context: ... + 4 * num_group),         ])         """         cache_memory = self.get_available_memory(max_memory_percent)  ...

[View in documentation](cache.py_docs.md)

### `cache_memory_footprint`

Occurrences: 2

Context: ...num_pages = num_blocks * self.block_size          cache_memory_footprint = 2 * self.group_size * num_pages * self.page_siz...

[View in documentation](cache.py_docs.md)

### `cache_shape`

Occurrences: 4

Context: ...nd generally discard unwanted tokens         self.cache_shape = (num_blocks * self.block_size + 2, self.num_key...

[View in documentation](cache.py_docs.md)

### `collections`

Occurrences: 1

Context: ...issions and # limitations under the License. from collections import deque from math import floor, gcd, sqrt fr...

[View in documentation](cache.py_docs.md)

### `compute_max_batch_tokens`

Occurrences: 2

Context: ...kens is None:             max_batch_tokens = self.compute_max_batch_tokens(num_blocks, max_memory_percent, cache_dtype)     ...

[View in documentation](cache.py_docs.md)

### `compute_memory_footprint`

Occurrences: 2

Context: ...x_memory_percent)         memory_footprint = self.compute_memory_footprint(             max_batch_tokens=max_batch_tokens,  ...

[View in documentation](cache.py_docs.md)

### `compute_num_blocks`

Occurrences: 2

Context: ...num_blocks is None:             num_blocks = self.compute_num_blocks(max_batch_tokens, max_memory_percent, cache_dtype...

[View in documentation](cache.py_docs.md)

### `compute_num_blocks_and_max_batch_tokens`

Occurrences: 2

Context: ...:             num_blocks, max_batch_tokens = self.compute_num_blocks_and_max_batch_tokens(                 max_memory_percent, cache_dtype ...

[View in documentation](cache.py_docs.md)

### `configuration_utils`

Occurrences: 2

Context: ...rom typing import Optional  import torch  from ...configuration_utils import PreTrainedConfig from ...generation.config...

[View in documentation](cache.py_docs.md)

### `cumulative_seqlens_k`

Occurrences: 1

Context: ...ation_dtype_size         - cumulative_seqlens_q + cumulative_seqlens_k: (1 + 2) * max_tokens_per_batch * int32_size     ...

[View in documentation](cache.py_docs.md)

### `cumulative_seqlens_memory_footprint`

Occurrences: 2

Context: ...ootprint *= num_pages * max_batch_tokens          cumulative_seqlens_memory_footprint = 3 * max_batch_tokens * 4  # 4 is for int32 size...

[View in documentation](cache.py_docs.md)

### `cumulative_seqlens_q`

Occurrences: 1

Context: ...okens_per_batch * activation_dtype_size         - cumulative_seqlens_q + cumulative_seqlens_k: (1 + 2) * max_tokens_per_...

[View in documentation](cache.py_docs.md)

### `deque`

Occurrences: 2

Context: ...ations under the License. from collections import deque from math import floor, gcd, sqrt from typing imp...

[View in documentation](cache.py_docs.md)

### `docstring`

Occurrences: 1

Context: ...e memory and         constraints. Check the class docstring for more details. Naming the number of pages as N...

[View in documentation](cache.py_docs.md)

### `extend_read_indices`

Occurrences: 1

Context: ...eturn len(self._free_blocks)      @traced     def extend_read_indices(         self, request_id: str, past_length: int,...

[View in documentation](cache.py_docs.md)

### `extend_write_indices`

Occurrences: 1

Context: ...read_indices.extend(indices)      @traced     def extend_write_indices(         self, request_id: str, past_length: int,...

[View in documentation](cache.py_docs.md)

### `floor`

Occurrences: 4

Context: ...e. from collections import deque from math import floor, gcd, sqrt from typing import Optional  import to...

[View in documentation](cache.py_docs.md)

### `free_blocks`

Occurrences: 2

Context: ...        return max_allocated      @traced     def free_blocks(self, request_id: str) -> None:         """Free a...

[View in documentation](cache.py_docs.md)

### `full_attention`

Occurrences: 2

Context: ...config, "sliding_window", None) is not None else "full_attention"         layer_types = [attn_type for _ in range(...

[View in documentation](cache.py_docs.md)

### `generation_config`

Occurrences: 6

Context: ...  self,         config: PreTrainedConfig,         generation_config: GenerationConfig,         device: torch.device, ...

[View in documentation](cache.py_docs.md)

### `get_available_memory`

Occurrences: 5

Context: ... = num_attention_masks      @staticmethod     def get_available_memory(max_memory_percent: float = 1.0) -> int:         ...

[View in documentation](cache.py_docs.md)

### `get_device_and_memory_breakdown`

Occurrences: 2

Context: ...dingAttentionCacheAllocator from .requests import get_device_and_memory_breakdown, logger   def group_layers_by_attn_type(config: P...

[View in documentation](cache.py_docs.md)

### `get_num_free_blocks`

Occurrences: 1

Context: ...ee_blocks(request_id, self._free_blocks)      def get_num_free_blocks(self) -> int:         """Get the current number o...

[View in documentation](cache.py_docs.md)

### `get_read_indices`

Occurrences: 1

Context: ...e_managers, read_index):             indices = cm.get_read_indices(request_id, past_length, query_length)           ...

[View in documentation](cache.py_docs.md)

### `get_seqlens_k`

Occurrences: 2

Context: ...rite_indices.extend(indices)      @traced     def get_seqlens_k(self, request_id: str, past_length: int, query_le...

[View in documentation](cache.py_docs.md)

### `get_write_indices`

Occurrences: 1

Context: ..._managers, write_index):             indices = cm.get_write_indices(request_id, past_length, query_length)           ...

[View in documentation](cache.py_docs.md)

### `greatest_solution`

Occurrences: 5

Context: ...riminant is negative: {discriminant = }")         greatest_solution = (-b + sqrt(discriminant)) / (2 * a)         if ...

[View in documentation](cache.py_docs.md)

### `group_cache_managers`

Occurrences: 7

Context: ...ee_blocks = deque(range(num_blocks))         self.group_cache_managers: list[CacheAllocator] = []         for i, group_t...

[View in documentation](cache.py_docs.md)

### `group_idx`

Occurrences: 3

Context: ...indices, and if there is a sliding window         group_idx, layer_idx_in_group = self.layer_index_to_group_i...

[View in documentation](cache.py_docs.md)

### `group_layers_by_attn_type`

Occurrences: 2

Context: ...ort get_device_and_memory_breakdown, logger   def group_layers_by_attn_type(config: PreTrainedConfig) -> tuple[list[list[int]...

[View in documentation](cache.py_docs.md)

### `group_size`

Occurrences: 15

Context: ... divisor of the number of layers of each type     group_size = gcd(*[len(indices) for indices in layer_counts....

[View in documentation](cache.py_docs.md)

### `group_type`

Occurrences: 4

Context: ...anagers: list[CacheAllocator] = []         for i, group_type in enumerate(group_types):             if group_t...

[View in documentation](cache.py_docs.md)

### `group_types`

Occurrences: 7

Context: ...+ group_size])     # And note the layer types     group_types = [layer_types[lg[0]] for lg in layer_groups]    ...

[View in documentation](cache.py_docs.md)

### `head_dim`

Occurrences: 11

Context: ... not None else config.num_attention_heads         head_dim = getattr(config, "head_dim", None)         self....

[View in documentation](cache.py_docs.md)

### `head_size`

Occurrences: 2

Context: ...t unit of cache, a page has a size of [num_heads, head_size], which is the space needed to         store the ...

[View in documentation](cache.py_docs.md)

### `hidden_size`

Occurrences: 3

Context: ...nt = head_dim if head_dim is not None else config.hidden_size // config.num_attention_heads          # Extract ...

[View in documentation](cache.py_docs.md)

### `infer_num_blocks_and_max_batch_tokens`

Occurrences: 2

Context: ...    num_blocks, max_batch_tokens = memory_handler.infer_num_blocks_and_max_batch_tokens(             num_blocks=getattr(generation_config...

[View in documentation](cache.py_docs.md)

### `inputs_ids`

Occurrences: 1

Context: ...a tensors for batch processing, sum of:         - inputs_ids + outputs_ids + position_ids + logits_indices: 4 ...

[View in documentation](cache.py_docs.md)

### `inputs_outputs_positions_and_logits_memory_footprint`

Occurrences: 2

Context: ...ion_memory_footprint *= max_batch_tokens          inputs_outputs_positions_and_logits_memory_footprint = 4 * max_batch_tokens * 4  # second 4 is for int...

[View in documentation](cache.py_docs.md)

### `k_cache`

Occurrences: 5

Context: ...p_idx]         # Select the correct cache         k_cache = self.key_cache[layer_idx_in_group]         v_ca...

[View in documentation](cache.py_docs.md)

### `key_cache`

Occurrences: 5

Context: ...   )          # Initialize the cache         self.key_cache: list[torch.Tensor] = []         self.value_cache...

[View in documentation](cache.py_docs.md)

### `key_states`

Occurrences: 6

Context: ...    @traced     def update(         self,         key_states: torch.Tensor,  # shape [1, num_kv_heads, seqlen_...

[View in documentation](cache.py_docs.md)

### `key_states_with_cache`

Occurrences: 4

Context: ...yer_write_index, :, :] = value_states             key_states_with_cache = k_cache[layer_read_index, :, :]             val...

[View in documentation](cache.py_docs.md)

### `kv_heads`

Occurrences: 3

Context: ...evice          # Extract model dimensions         kv_heads = getattr(config, "num_key_value_heads", None)   ...

[View in documentation](cache.py_docs.md)

### `layer_counts`

Occurrences: 5

Context: ... then count the number of layers of each type     layer_counts = {}     for i, layer_type in enumerate(layer_typ...

[View in documentation](cache.py_docs.md)

### `layer_group_size`

Occurrences: 6

Context: ...ce needed to store the cache tensors:         2 * layer_group_size * [num_pages, page_size] * cache_dtype     - Acti...

[View in documentation](cache.py_docs.md)

### `layer_groups`

Occurrences: 8

Context: ...s()])      # We then group the layers by type     layer_groups = []     for layer_type, indices in layer_counts....

[View in documentation](cache.py_docs.md)

### `layer_idx`

Occurrences: 3

Context: ...pe [1, num_kv_heads, seqlen_kv, head_dim]         layer_idx: int,         read_index: list[torch.Tensor],  # ...

[View in documentation](cache.py_docs.md)

### `layer_idx_in_group`

Occurrences: 3

Context: ...d if there is a sliding window         group_idx, layer_idx_in_group = self.layer_index_to_group_indices[layer_idx]   ...

[View in documentation](cache.py_docs.md)

### `layer_index_to_group_indices`

Occurrences: 3

Context: ...)          self.sliding_windows = {}         self.layer_index_to_group_indices = {}         for i, group in enumerate(layer_grou...

[View in documentation](cache.py_docs.md)

### `layer_read_index`

Occurrences: 6

Context: ...f.layer_index_to_group_indices[layer_idx]         layer_read_index = read_index[group_idx]         layer_write_index...

[View in documentation](cache.py_docs.md)

### `layer_type`

Occurrences: 5

Context: ... [4,5], [6,7].     """     # If the config has no layer_type attribute, it means all layers are the same atten...

[View in documentation](cache.py_docs.md)

### `layer_types`

Occurrences: 6

Context: ... means all layers are the same attention type     layer_types = getattr(config, "layer_types", None)     if lay...

[View in documentation](cache.py_docs.md)

### `layer_write_index`

Occurrences: 5

Context: ... layer_read_index = read_index[group_idx]         layer_write_index = write_index[group_idx]         # Select the cor...

[View in documentation](cache.py_docs.md)

### `logits_indices`

Occurrences: 1

Context: ...      - inputs_ids + outputs_ids + position_ids + logits_indices: 4 * max_tokens_per_batch * int32_size         - ...

[View in documentation](cache.py_docs.md)

### `mark_static_address`

Occurrences: 2

Context: ...pe, device=self.device)             torch._dynamo.mark_static_address(new_layer_key_cache)             torch._dynamo.ma...

[View in documentation](cache.py_docs.md)

### `masked_scatter_`

Occurrences: 2

Context: ...ad_index, :, :]             key_states_with_cache.masked_scatter_(mask, key_states)             value_states_with_c...

[View in documentation](cache.py_docs.md)

### `math`

Occurrences: 1

Context: ...r the License. from collections import deque from math import floor, gcd, sqrt from typing import Option...

[View in documentation](cache.py_docs.md)

### `max_allocated`

Occurrences: 4

Context: ...ctually allocated across all managers."""         max_allocated = 0         for cm in self.group_cache_managers: ...

[View in documentation](cache.py_docs.md)

### `max_batch_tokens`

Occurrences: 41

Context: ...um_attention_masks,         )         num_blocks, max_batch_tokens = memory_handler.infer_num_blocks_and_max_batch_t...

[View in documentation](cache.py_docs.md)

### `max_memory`

Occurrences: 1

Context: ...cent=getattr(                 generation_config, "max_memory", 0.8             ),  # FIXME: it seems we overco...

[View in documentation](cache.py_docs.md)

### `max_memory_percent`

Occurrences: 15

Context: ...on_config, "max_batch_tokens", None),             max_memory_percent=getattr(                 generation_config, "max_...

[View in documentation](cache.py_docs.md)

### `max_tokens_per_batch`

Occurrences: 6

Context: ...forward pass:         peak_activation_per_token * max_tokens_per_batch * activation_dtype_size     - Static tensors: the...

[View in documentation](cache.py_docs.md)

### `memory_footprint`

Occurrences: 3

Context: ....get_available_memory(max_memory_percent)         memory_footprint = self.compute_memory_footprint(             max_...

[View in documentation](cache.py_docs.md)

### `memory_handler`

Occurrences: 2

Context: ...sliding_attention" in group_types else 1          memory_handler = PagedAttentionMemoryHandler(             block_...

[View in documentation](cache.py_docs.md)

### `n_blocks`

Occurrences: 2

Context: ...nd(cm)      @traced     def allocate_blocks(self, n_blocks: int, request_id: str) -> int:         """Allocat...

[View in documentation](cache.py_docs.md)

### `new_layer_key_cache`

Occurrences: 3

Context: ...)         for _ in range(group_size):             new_layer_key_cache = torch.empty(self.cache_shape, dtype=self.dtype,...

[View in documentation](cache.py_docs.md)

### `new_layer_value_cache`

Occurrences: 3

Context: ...dtype=self.dtype, device=self.device)             new_layer_value_cache = torch.empty(self.cache_shape, dtype=self.dtype,...

[View in documentation](cache.py_docs.md)

### `num_attention_heads`

Occurrences: 2

Context: ...nt = kv_heads if kv_heads is not None else config.num_attention_heads         head_dim = getattr(config, "head_dim", No...

[View in documentation](cache.py_docs.md)

### `num_attention_masks`

Occurrences: 20

Context: ... in self.config._attn_implementation:             num_attention_masks = 1  # only used to compute the default meme args...

[View in documentation](cache.py_docs.md)

### `num_blocks`

Occurrences: 37

Context: ...yer group, and the shape of the cache tensor is `[num_blocks * block_size, num_heads, head_size]`.      Groupi...

[View in documentation](cache.py_docs.md)

### `num_group`

Occurrences: 10

Context: ...(layer_group_size * page_size * cache_dtype + 2 * num_group),             M * (peak_activation_per_token * ac...

[View in documentation](cache.py_docs.md)

### `num_groups`

Occurrences: 17

Context: ...   group_size = len(layer_groups[0])         self.num_groups = len(layer_groups)          self.sliding_windows...

[View in documentation](cache.py_docs.md)

### `num_heads`

Occurrences: 2

Context: ...The smallest unit of cache, a page has a size of [num_heads, head_size], which is the space needed to        ...

[View in documentation](cache.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...   layer_types = [attn_type for _ in range(config.num_hidden_layers)]      # We then count the number of layers of ea...

[View in documentation](cache.py_docs.md)

### `num_key_value_heads`

Occurrences: 7

Context: ...el dimensions         kv_heads = getattr(config, "num_key_value_heads", None)         self.num_key_value_heads: int = k...

[View in documentation](cache.py_docs.md)

### `num_kv_heads`

Occurrences: 4

Context: ...f,         key_states: torch.Tensor,  # shape [1, num_kv_heads, seqlen_kv, head_dim]         value_states: torch...

[View in documentation](cache.py_docs.md)

### `num_layer_groups`

Occurrences: 2

Context: ...        read_index: list[torch.Tensor],  # shape [num_layer_groups, seqlen_kv + past_length]         write_index: li...

[View in documentation](cache.py_docs.md)

### `num_layers`

Occurrences: 2

Context: ...e         the KV cache of one token, we need `2 * num_layers` pages: key and values each take `num_layers` pag...

[View in documentation](cache.py_docs.md)

### `num_pages`

Occurrences: 15

Context: ... to the number of blocks by:         num_blocks = num_pages // block_size      The memory footprint consists ...

[View in documentation](cache.py_docs.md)

### `outputs_ids`

Occurrences: 1

Context: ... batch processing, sum of:         - inputs_ids + outputs_ids + position_ids + logits_indices: 4 * max_tokens_p...

[View in documentation](cache.py_docs.md)

### `page_size`

Occurrences: 18

Context: ...fer number of blocks and max batch tokens         page_size = self.head_dim * self.num_key_value_heads       ...

[View in documentation](cache.py_docs.md)

### `past_length`

Occurrences: 8

Context: ...tend_read_indices(         self, request_id: str, past_length: int, query_length: int, read_index: list[list[in...

[View in documentation](cache.py_docs.md)

### `peak_activation_per_token`

Occurrences: 15

Context: ...s,             group_size=group_size,             peak_activation_per_token=(config.hidden_size + config.vocab_size),        ...

[View in documentation](cache.py_docs.md)

### `position_ids`

Occurrences: 1

Context: ...ing, sum of:         - inputs_ids + outputs_ids + position_ids + logits_indices: 4 * max_tokens_per_batch * int3...

[View in documentation](cache.py_docs.md)

### `query_length`

Occurrences: 6

Context: ...         self, request_id: str, past_length: int, query_length: int, read_index: list[list[int]]     ) -> None: ...

[View in documentation](cache.py_docs.md)

### `read_index`

Occurrences: 4

Context: ...est_id: str, past_length: int, query_length: int, read_index: list[list[int]]     ) -> None:         """Retrie...

[View in documentation](cache.py_docs.md)

### `read_index_memory_footprint`

Occurrences: 2

Context: ...x_batch_tokens * 4  # 4 is for int32 size         read_index_memory_footprint = self.num_groups * (num_pages + max_batch_tokens...

[View in documentation](cache.py_docs.md)

### `read_index_tensor`

Occurrences: 1

Context: ...ups * max_tokens_per_batch * int32_size         - read_index_tensor: num_groups * (num_pages + max_tokens_per_batch) ...

[View in documentation](cache.py_docs.md)

### `read_indices`

Occurrences: 2

Context: ...ttention computation.         """         for cm, read_indices in zip(self.group_cache_managers, read_index):   ...

[View in documentation](cache.py_docs.md)

### `request_id`

Occurrences: 11

Context: ...aced     def allocate_blocks(self, n_blocks: int, request_id: str) -> int:         """Allocate cache blocks ac...

[View in documentation](cache.py_docs.md)

### `seqlen_k`

Occurrences: 2

Context: ...self.group_cache_managers:             attn_type, seqlen_k = cm.get_seqlens_k(request_id, past_length, query...

[View in documentation](cache.py_docs.md)

### `seqlen_kv`

Occurrences: 5

Context: ..._states: torch.Tensor,  # shape [1, num_kv_heads, seqlen_kv, head_dim]         value_states: torch.Tensor,  #...

[View in documentation](cache.py_docs.md)

### `seqlen_q`

Occurrences: 1

Context: ...: list[torch.Tensor],  # shape [num_layer_groups, seqlen_q]     ) -> tuple[torch.Tensor, torch.Tensor]:  # s...

[View in documentation](cache.py_docs.md)

### `seqlens_k`

Occurrences: 3

Context: ...ir corresponding key sequence lengths."""         seqlens_k = {}         for cm in self.group_cache_managers:...

[View in documentation](cache.py_docs.md)

### `sliding_attention`

Occurrences: 4

Context: ...     if layer_types is None:         attn_type = "sliding_attention" if getattr(config, "sliding_window", None) is no...

[View in documentation](cache.py_docs.md)

### `sliding_window`

Occurrences: 7

Context: ...tn_type = "sliding_attention" if getattr(config, "sliding_window", None) is not None else "full_attention"        ...

[View in documentation](cache.py_docs.md)

### `sliding_windows`

Occurrences: 3

Context: ...self.num_groups = len(layer_groups)          self.sliding_windows = {}         self.layer_index_to_group_indices = ...

[View in documentation](cache.py_docs.md)

### `torch`

Occurrences: 28

Context: ...or, gcd, sqrt from typing import Optional  import torch  from ...configuration_utils import PreTrainedCon...

[View in documentation](cache.py_docs.md)

### `total_memory_footprint`

Occurrences: 2

Context: ...batch_tokens) * 4  # 4 is for int32 size          total_memory_footprint = sum(             [                 cache_memory...

[View in documentation](cache.py_docs.md)

### `tp_size`

Occurrences: 7

Context: ...      dtype: torch.dtype = torch.float16,         tp_size: Optional[int] = None,     ) -> None:         """...

[View in documentation](cache.py_docs.md)

### `typing`

Occurrences: 1

Context: ...port deque from math import floor, gcd, sqrt from typing import Optional  import torch  from ...configurat...

[View in documentation](cache.py_docs.md)

### `update`

Occurrences: 1

Context: ...n_k         return seqlens_k      @traced     def update(         self,         key_states: torch.Tensor, ...

[View in documentation](cache.py_docs.md)

### `v_cache`

Occurrences: 5

Context: ...ache = self.key_cache[layer_idx_in_group]         v_cache = self.value_cache[layer_idx_in_group]         # ...

[View in documentation](cache.py_docs.md)

### `value_cache`

Occurrences: 3

Context: ...f.key_cache: list[torch.Tensor] = []         self.value_cache: list[torch.Tensor] = []         # We add two ext...

[View in documentation](cache.py_docs.md)

### `value_states`

Occurrences: 6

Context: ...pe [1, num_kv_heads, seqlen_kv, head_dim]         value_states: torch.Tensor,  # shape [1, num_kv_heads, seqlen_...

[View in documentation](cache.py_docs.md)

### `value_states_with_cache`

Occurrences: 4

Context: ...che = k_cache[layer_read_index, :, :]             value_states_with_cache = v_cache[layer_read_index, :, :]          # Case...

[View in documentation](cache.py_docs.md)

### `vocab_size`

Occurrences: 2

Context: ...activation_per_token=(config.hidden_size + config.vocab_size),             num_attention_masks=num_attention_m...

[View in documentation](cache.py_docs.md)

### `write_index`

Occurrences: 4

Context: ...est_id: str, past_length: int, query_length: int, write_index: list[list[int]]     ) -> None:         """Retrie...

[View in documentation](cache.py_docs.md)

### `write_index_memory_footprint`

Occurrences: 2

Context: ..._batch_tokens * 4  # 4 is for int32 size          write_index_memory_footprint = self.num_groups * max_batch_tokens * 4  # 4 is ...

[View in documentation](cache.py_docs.md)

### `write_index_tensor`

Occurrences: 1

Context: ... 2) * max_tokens_per_batch * int32_size         - write_index_tensor: num_groups * max_tokens_per_batch * int32_size  ...

[View in documentation](cache.py_docs.md)

### `write_indices`

Occurrences: 2

Context: ...re computed KV         states."""         for cm, write_indices in zip(self.group_cache_managers, write_index):  ...

[View in documentation](cache.py_docs.md)

