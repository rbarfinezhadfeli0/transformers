# Keywords: cache_utils.py

**File**: `src/transformers/cache_utils.py`
**Keywords extracted**: 168

---

## Keyword Index

### `.utils`

Occurrences: 1

Context: ... by         `_split_model_inputs()` in `generation.utils`         """         self.check_dynamic_cache(sel...

[View in documentation](cache_utils.py_docs.md)

### `AutoProcessor`

Occurrences: 2

Context: ...:      ```python     >>> from transformers import AutoProcessor, AutoModelForCausalLM, DynamicCache, EncoderDecod...

[View in documentation](cache_utils.py_docs.md)

### `AutoTokenizer`

Occurrences: 4

Context: ...:      ```python     >>> from transformers import AutoTokenizer, AutoModelForCausalLM, DynamicCache      >>> mode...

[View in documentation](cache_utils.py_docs.md)

### `Cache`

Occurrences: 29

Context: ..., one can call `early_initialization(...)` on the Cache directly, which will call this         function a...

[View in documentation](cache_utils.py_docs.md)

### `CacheLayer`

Occurrences: 3

Context: ...ither from a list `layers` of all the predefined `CacheLayer`, or from a "                 "`layer_class_to_re...

[View in documentation](cache_utils.py_docs.md)

### `CacheLayerMixin`

Occurrences: 8

Context: ...)   logger = logging.get_logger(__name__)   class CacheLayerMixin(ABC):     """Base, abstract class for a single la...

[View in documentation](cache_utils.py_docs.md)

### `ChunkedSlidingLayer`

Occurrences: 2

Context: ...).__init__(max_cache_len, sliding_window)   class ChunkedSlidingLayer(StaticSlidingWindowLayer):     def __init__(self,...

[View in documentation](cache_utils.py_docs.md)

### `DynamicCache`

Occurrences: 18

Context: ...atterns for each layer.         """         # For DynamicCache, where the layers are created at runtime -> if it...

[View in documentation](cache_utils.py_docs.md)

### `DynamicLayer`

Occurrences: 9

Context: ...elect(0, beam_idx.to(self.values.device))   class DynamicLayer(CacheLayerMixin):     """     A cache layer that ...

[View in documentation](cache_utils.py_docs.md)

### `DynamicSlidingWindowLayer`

Occurrences: 4

Context: ...  self.values = self.values[indices, ...]   class DynamicSlidingWindowLayer(DynamicLayer):     """     A cache layer that gro...

[View in documentation](cache_utils.py_docs.md)

### `EncoderDecoderCache`

Occurrences: 6

Context: ...]         super().__init__(layers=layers)   class EncoderDecoderCache(Cache):     """     Base, abstract class for all ...

[View in documentation](cache_utils.py_docs.md)

### `HQQQuantizedCache`

Occurrences: 2

Context: ...xis_value, q_group_size, residual_length)   class HQQQuantizedCache(QuantizedCache):     def __init__(         self, ...

[View in documentation](cache_utils.py_docs.md)

### `HQQQuantizedLayer`

Occurrences: 3

Context: ...sor):         return qtensor.dequantize()   class HQQQuantizedLayer(QuantizedLayer):     def __init__(         self, ...

[View in documentation](cache_utils.py_docs.md)

### `HybridCache`

Occurrences: 2

Context: ...nfig=config, max_cache_len=max_cache_len)   class HybridCache(StaticCache):     def __init__(self, config: PreT...

[View in documentation](cache_utils.py_docs.md)

### `HybridChunkedCache`

Occurrences: 2

Context: ...nfig=config, max_cache_len=max_cache_len)   class HybridChunkedCache(StaticCache):     def __init__(self, config: PreT...

[View in documentation](cache_utils.py_docs.md)

### `ImportError`

Occurrences: 2

Context: ...zer, qint2, qint4         else:             raise ImportError(                 "You need optimum-quanto package...

[View in documentation](cache_utils.py_docs.md)

### `Iterable`

Occurrences: 4

Context: ...t ABC, abstractmethod from collections.abc import Iterable from typing import Any, Optional  import torch  f...

[View in documentation](cache_utils.py_docs.md)

### `LongTensor`

Occurrences: 3

Context: ... = 0      def reorder_cache(self, beam_idx: torch.LongTensor) -> None:         """Reorders this layer's cache ...

[View in documentation](cache_utils.py_docs.md)

### `MaxOptimizer`

Occurrences: 2

Context: ...dev=True):             from optimum.quanto import MaxOptimizer, qint2, qint4         else:             raise Imp...

[View in documentation](cache_utils.py_docs.md)

### `NotImplementedError`

Occurrences: 2

Context: ..._(2, cache_position, value_states)         except NotImplementedError:             # Fallback for devices like MPS wher...

[View in documentation](cache_utils.py_docs.md)

### `OffloadedCache`

Occurrences: 2

Context: ...).__init__(max_cache_len, sliding_window)   class OffloadedCache(DynamicCache):     def __init__(self) -> None:   ...

[View in documentation](cache_utils.py_docs.md)

### `OffloadedHybridCache`

Occurrences: 2

Context: ...nfig=config, max_cache_len=max_cache_len)   class OffloadedHybridCache(StaticCache):     def __init__(self, config: PreT...

[View in documentation](cache_utils.py_docs.md)

### `OffloadedStaticCache`

Occurrences: 2

Context: ...        super().__init__(offloading=True)   class OffloadedStaticCache(StaticCache):     def __init__(self, config: PreT...

[View in documentation](cache_utils.py_docs.md)

### `PreTrainedConfig`

Occurrences: 14

Context: ...l  import torch  from .configuration_utils import PreTrainedConfig from .utils import (     is_hqq_available,     is...

[View in documentation](cache_utils.py_docs.md)

### `QuantizedCache`

Occurrences: 5

Context: ...nly_non_sliding=offload_only_non_sliding)   class QuantizedCache(Cache):     """     A quantizer cache similar to ...

[View in documentation](cache_utils.py_docs.md)

### `QuantizedLayer`

Occurrences: 3

Context: ..."""         return self.cumulative_length   class QuantizedLayer(DynamicLayer):     """     A quantized layer simi...

[View in documentation](cache_utils.py_docs.md)

### `Quantizer`

Occurrences: 1

Context: ...qq_available():     from hqq.core.quantize import Quantizer as HQQQuantizer  _is_torch_greater_or_equal_than_...

[View in documentation](cache_utils.py_docs.md)

### `QuantoQuantizedCache`

Occurrences: 3

Context: ...version to be greater or equal than 0.2.5 to use `QuantoQuantizedCache`. "             )          if self.nbits not in [...

[View in documentation](cache_utils.py_docs.md)

### `QuantoQuantizedLayer`

Occurrences: 2

Context: ..."""         return self.cumulative_length   class QuantoQuantizedLayer(QuantizedLayer):     def __init__(         self, ...

[View in documentation](cache_utils.py_docs.md)

### `SlidingWindowCache`

Occurrences: 2

Context: ...cache_len=max_cache_len, offloading=True)   class SlidingWindowCache(StaticCache):     def __init__(self, config: PreT...

[View in documentation](cache_utils.py_docs.md)

### `SlidingWindowLayer`

Occurrences: 2

Context: ...e.is_compileable   ### Deprecated classes   class SlidingWindowLayer(StaticSlidingWindowLayer):     def __init__(self,...

[View in documentation](cache_utils.py_docs.md)

### `StaticCache`

Occurrences: 14

Context: ...tr(layer, "_sliding_window_tensor", None)   class StaticCache(Cache):     """     Static Cache class to be used...

[View in documentation](cache_utils.py_docs.md)

### `StaticLayer`

Occurrences: 3

Context: ...f.cumulative_length = self.keys.shape[-2]   class StaticLayer(CacheLayerMixin):     """     A static cache laye...

[View in documentation](cache_utils.py_docs.md)

### `StaticSlidingWindowLayer`

Occurrences: 7

Context: ...ache"""         return self.max_cache_len   class StaticSlidingWindowLayer(StaticLayer):     """     A static cache layer th...

[View in documentation](cache_utils.py_docs.md)

### `TypeError`

Occurrences: 2

Context: ...instance(caches[1], Cache):                 raise TypeError(f"One of the two arguments is not a Cache: {type(...

[View in documentation](cache_utils.py_docs.md)

### `ValueError`

Occurrences: 14

Context: ...ength() >= self.sliding_window:             raise ValueError(                 "Cannot `crop` a `DynamicSliding...

[View in documentation](cache_utils.py_docs.md)

### `__init__`

Occurrences: 42

Context: ...'s cache."""      is_compileable = False      def __init__(self):         self.keys: Optional[torch.Tensor] ...

[View in documentation](cache_utils.py_docs.md)

### `__iter__`

Occurrences: 2

Context: ...ly_non_sliding=offload_only_non_sliding)      def __iter__(self):         for layer in self.layers:         ...

[View in documentation](cache_utils.py_docs.md)

### `__len__`

Occurrences: 2

Context: ...iding", False) for layer in self.layers]      def __len__(self):         """         This value corresponds...

[View in documentation](cache_utils.py_docs.md)

### `__repr__`

Occurrences: 3

Context: ...None         self.is_initialized = False      def __repr__(self):         return f"{self.__class__.__name__}...

[View in documentation](cache_utils.py_docs.md)

### `_dequantize`

Occurrences: 5

Context: ...states, value_states          dequant_keys = self._dequantize(self._quantized_keys)         dequant_values = se...

[View in documentation](cache_utils.py_docs.md)

### `_quantize`

Occurrences: 7

Context: ...y_states)             self._quantized_keys = self._quantize(key_states.contiguous(), axis=self.axis_key)     ...

[View in documentation](cache_utils.py_docs.md)

### `accept_dev`

Occurrences: 2

Context: ...equal_than_2_7 = is_torch_greater_or_equal("2.7", accept_dev=True)   logger = logging.get_logger(__name__)   c...

[View in documentation](cache_utils.py_docs.md)

### `attention_chunk_size`

Occurrences: 3

Context: ...one) or getattr(                 decoder_config, "attention_chunk_size", None             )             layer_types = ge...

[View in documentation](cache_utils.py_docs.md)

### `axis_key`

Occurrences: 24

Context: ...__(         self,         nbits: int = 4,         axis_key: int = 0,         axis_value: int = 0,         q_...

[View in documentation](cache_utils.py_docs.md)

### `axis_value`

Occurrences: 24

Context: ...bits: int = 4,         axis_key: int = 0,         axis_value: int = 0,         q_group_size: int = 64,        ...

[View in documentation](cache_utils.py_docs.md)

### `batch_repeat_interleave`

Occurrences: 7

Context: ...alues = self.values[..., :max_length, :]      def batch_repeat_interleave(self, repeats: int) -> None:         """Repeat th...

[View in documentation](cache_utils.py_docs.md)

### `batch_select_indices`

Occurrences: 7

Context: ...values.repeat_interleave(repeats, dim=0)      def batch_select_indices(self, indices: torch.Tensor) -> None:         """...

[View in documentation](cache_utils.py_docs.md)

### `batch_size`

Occurrences: 9

Context: ...es the key and value states as tensors of shape `[batch_size, num_heads, seq_len, head_dim]`.     """      is_...

[View in documentation](cache_utils.py_docs.md)

### `batch_split`

Occurrences: 4

Context: ...elf_attention_cache.crop(maximum_length)      def batch_split(self, full_batch_size: int, split_size: int) -> "...

[View in documentation](cache_utils.py_docs.md)

### `beam_idx`

Occurrences: 8

Context: ...umulative_length = 0      def reorder_cache(self, beam_idx: torch.LongTensor) -> None:         """Reorders t...

[View in documentation](cache_utils.py_docs.md)

### `cache_kwargs`

Occurrences: 20

Context: ...states: torch.Tensor, value_states: torch.Tensor, cache_kwargs: Optional[dict[str, Any]] = None     ) -> tuple[t...

[View in documentation](cache_utils.py_docs.md)

### `cache_position`

Occurrences: 34

Context: ...     @abstractmethod     def get_mask_sizes(self, cache_position: torch.Tensor) -> tuple[int, int]: ...      @abst...

[View in documentation](cache_utils.py_docs.md)

### `check_dynamic_cache`

Occurrences: 5

Context: ..._attention_cache.reorder_cache(beam_idx)      def check_dynamic_cache(self, method: str):         if not (             ...

[View in documentation](cache_utils.py_docs.md)

### `chunked_attention`

Occurrences: 3

Context: ...          if layer_type in ("sliding_attention", "chunked_attention"):                     layers.append(DynamicSlidi...

[View in documentation](cache_utils.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...from abc import ABC, abstractmethod from collections.abc import Iterable from typing import Any, Optional ...

[View in documentation](cache_utils.py_docs.md)

### `combined_cache_data`

Occurrences: 9

Context: ...oss_attention_cache_data = [], []             for combined_cache_data in caches[0]:                 if len(combined_cac...

[View in documentation](cache_utils.py_docs.md)

### `compute_dtype`

Occurrences: 2

Context: ...             device=self.keys.device,             compute_dtype=self.keys.dtype,             nbits=self.nbits,   ...

[View in documentation](cache_utils.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ... typing import Any, Optional  import torch  from .configuration_utils import PreTrainedConfig from .utils import (     ...

[View in documentation](cache_utils.py_docs.md)

### `crop`

Occurrences: 9

Context: ...e a maximum length."""         return -1      def crop(self, max_length: int) -> None:         """      ...

[View in documentation](cache_utils.py_docs.md)

### `cross_attention_cache`

Occurrences: 18

Context: ..._cache = DynamicCache(config=self.config)     >>> cross_attention_cache = DynamicCache(config=self.config)     >>> past_k...

[View in documentation](cache_utils.py_docs.md)

### `cross_attention_cache_data`

Occurrences: 4

Context: ...hes) == 1:             self_attention_cache_data, cross_attention_cache_data = [], []             for combined_cache_data in c...

[View in documentation](cache_utils.py_docs.md)

### `cross_attention_layer`

Occurrences: 2

Context: ...ttn_sliding)"""         for self_attention_layer, cross_attention_layer in zip(self.self_attention_cache, self.cross_atte...

[View in documentation](cache_utils.py_docs.md)

### `cross_attn`

Occurrences: 2

Context: ...it_size)          out = []         for self_attn, cross_attn in zip(self_attention_cache, cross_attention_cach...

[View in documentation](cache_utils.py_docs.md)

### `cross_attn_k`

Occurrences: 1

Context: ...yle (self_attn_k, self_attn_v, self_attn_sliding, cross_attn_k, cross_attn_v, cross_attn_sliding)"""         for...

[View in documentation](cache_utils.py_docs.md)

### `cross_attn_sliding`

Occurrences: 1

Context: ...v, self_attn_sliding, cross_attn_k, cross_attn_v, cross_attn_sliding)"""         for self_attention_layer, cross_atten...

[View in documentation](cache_utils.py_docs.md)

### `cross_attn_v`

Occurrences: 1

Context: ..._k, self_attn_v, self_attn_sliding, cross_attn_k, cross_attn_v, cross_attn_sliding)"""         for self_attentio...

[View in documentation](cache_utils.py_docs.md)

### `cumulative_length`

Occurrences: 26

Context: ...s set on several Layers         if hasattr(self, "cumulative_length"):             self.cumulative_length = 0      de...

[View in documentation](cache_utils.py_docs.md)

### `ddp_cache_data`

Occurrences: 4

Context: ...lemented by all cache classes.      Args:         ddp_cache_data (`Iterable[tuple[torch.Tensor, torch.Tensor]]`, *...

[View in documentation](cache_utils.py_docs.md)

### `ddp_data`

Occurrences: 2

Context: ...nitialize a new cache layer for each entry of the ddp_data                 if config is None:               ...

[View in documentation](cache_utils.py_docs.md)

### `decoder_config`

Occurrences: 7

Context: ...dingly         if config is not None:             decoder_config = config.get_text_config(decoder=True)           ...

[View in documentation](cache_utils.py_docs.md)

### `default_stream`

Occurrences: 1

Context: ...prefetching the next layer             torch.cuda.default_stream(key_states.device).wait_stream(self.prefetch_stre...

[View in documentation](cache_utils.py_docs.md)

### `dequant_keys`

Occurrences: 2

Context: ...         return key_states, value_states          dequant_keys = self._dequantize(self._quantized_keys)         ...

[View in documentation](cache_utils.py_docs.md)

### `dequant_values`

Occurrences: 2

Context: ... = self._dequantize(self._quantized_keys)         dequant_values = self._dequantize(self._quantized_values)       ...

[View in documentation](cache_utils.py_docs.md)

### `early_initialization`

Occurrences: 2

Context: ...ell).          If this is unwanted, one can call `early_initialization(...)` on the Cache directly, which will call this...

[View in documentation](cache_utils.py_docs.md)

### `effective_max_cache_len`

Occurrences: 2

Context: ...max_cache_len: int, sliding_window: int):         effective_max_cache_len = min(sliding_window, max_cache_len)         supe...

[View in documentation](cache_utils.py_docs.md)

### `fake_keys_tensor`

Occurrences: 2

Context: ...e), which is very efficient and practical         fake_keys_tensor = torch.zeros((batch_size, num_heads, 0, head_dim...

[View in documentation](cache_utils.py_docs.md)

### `from_pretrained`

Occurrences: 6

Context: ...ynamicCache      >>> model = AutoModelForCausalLM.from_pretrained("Qwen/Qwen2-0.5B-Instruct")     >>> tokenizer = A...

[View in documentation](cache_utils.py_docs.md)

### `full_attention`

Occurrences: 2

Context: ...ng_attention" if sliding_window is not None else "full_attention"                     for _ in range(decoder_confi...

[View in documentation](cache_utils.py_docs.md)

### `full_batch_size`

Occurrences: 3

Context: ...e.crop(maximum_length)      def batch_split(self, full_batch_size: int, split_size: int) -> "list[EncoderDecoderCac...

[View in documentation](cache_utils.py_docs.md)

### `full_key_states`

Occurrences: 8

Context: ...pe[-2]          # Compute the full states         full_key_states = torch.cat([self.keys, key_states], dim=-2)     ...

[View in documentation](cache_utils.py_docs.md)

### `full_value_states`

Occurrences: 8

Context: ...orch.cat([self.keys, key_states], dim=-2)         full_value_states = torch.cat([self.values, value_states], dim=-2) ...

[View in documentation](cache_utils.py_docs.md)

### `gather_map`

Occurrences: 1

Context: ...ted` (DDP). In a nutshell, it is             `map(gather_map, zip(*caches))`, i.e. each item in the iterable c...

[View in documentation](cache_utils.py_docs.md)

### `generation`

Occurrences: 4

Context: ...values # access cache filled with key/values from generation     ```     """      def __init__(         self, ...

[View in documentation](cache_utils.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ..._equal("2.7", accept_dev=True)   logger = logging.get_logger(__name__)   class CacheLayerMixin(ABC):     """Ba...

[View in documentation](cache_utils.py_docs.md)

### `get_mask_sizes`

Occurrences: 9

Context: ..., torch.Tensor]: ...      @abstractmethod     def get_mask_sizes(self, cache_position: torch.Tensor) -> tuple[int,...

[View in documentation](cache_utils.py_docs.md)

### `get_max_cache_shape`

Occurrences: 8

Context: ...th(self) -> int: ...      @abstractmethod     def get_max_cache_shape(self) -> int: ...      def offload(self):        ...

[View in documentation](cache_utils.py_docs.md)

### `get_seq_length`

Occurrences: 18

Context: ...tuple[int, int]: ...      @abstractmethod     def get_seq_length(self) -> int: ...      @abstractmethod     def ge...

[View in documentation](cache_utils.py_docs.md)

### `get_text_config`

Occurrences: 3

Context: ... is not None:             decoder_config = config.get_text_config(decoder=True)             sliding_window = getatt...

[View in documentation](cache_utils.py_docs.md)

### `group_size`

Occurrences: 1

Context: ....dtype,             nbits=self.nbits,             group_size=self.q_group_size,         )         meta["comput...

[View in documentation](cache_utils.py_docs.md)

### `head_dim`

Occurrences: 13

Context: ...ensors of shape `[batch_size, num_heads, seq_len, head_dim]`.     """      is_sliding = False      def lazy_...

[View in documentation](cache_utils.py_docs.md)

### `hqq.core.quantize`

Occurrences: 1

Context: ...     logging, )   if is_hqq_available():     from hqq.core.quantize import Quantizer as HQQQuantizer  _is_torch_great...

[View in documentation](cache_utils.py_docs.md)

### `index_copy_`

Occurrences: 5

Context: ...date the cache         try:             self.keys.index_copy_(2, cache_position, key_states)             self.v...

[View in documentation](cache_utils.py_docs.md)

### `index_select`

Occurrences: 2

Context: ...q_length() > 0:             self.keys = self.keys.index_select(0, beam_idx.to(self.keys.device))             sel...

[View in documentation](cache_utils.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ...to generate     >>> max_generated_length = inputs.input_ids.shape[1] + 10     >>> past_key_values = StaticCac...

[View in documentation](cache_utils.py_docs.md)

### `is_compileable`

Occurrences: 6

Context: ...bstract class for a single layer's cache."""      is_compileable = False      def __init__(self):         self.key...

[View in documentation](cache_utils.py_docs.md)

### `is_full`

Occurrences: 6

Context: ...   query_length = cache_position.shape[0]         is_full = self.cumulative_length >= self.sliding_window  ...

[View in documentation](cache_utils.py_docs.md)

### `is_hqq_available`

Occurrences: 3

Context: ... import PreTrainedConfig from .utils import (     is_hqq_available,     is_quanto_greater,     is_torch_greater_or_e...

[View in documentation](cache_utils.py_docs.md)

### `is_initialized`

Occurrences: 15

Context: ...alues: Optional[torch.Tensor] = None         self.is_initialized = False      def __repr__(self):         return f...

[View in documentation](cache_utils.py_docs.md)

### `is_quanto_greater`

Occurrences: 2

Context: ...ig from .utils import (     is_hqq_available,     is_quanto_greater,     is_torch_greater_or_equal,     is_torchdynam...

[View in documentation](cache_utils.py_docs.md)

### `is_sliding`

Occurrences: 11

Context: ...ize, num_heads, seq_len, head_dim]`.     """      is_sliding = False      def lazy_initialization(self, key_st...

[View in documentation](cache_utils.py_docs.md)

### `is_torch_greater_or_equal`

Occurrences: 2

Context: ...     is_hqq_available,     is_quanto_greater,     is_torch_greater_or_equal,     is_torchdynamo_compiling,     logging, )   i...

[View in documentation](cache_utils.py_docs.md)

### `is_torchdynamo_compiling`

Occurrences: 2

Context: ...uanto_greater,     is_torch_greater_or_equal,     is_torchdynamo_compiling,     logging, )   if is_hqq_available():     from...

[View in documentation](cache_utils.py_docs.md)

### `is_updated`

Occurrences: 4

Context: ...or 2 arguments, got {len(caches)}")          self.is_updated = {}         for layer_idx in range(len(self.cros...

[View in documentation](cache_utils.py_docs.md)

### `key_states`

Occurrences: 58

Context: ...@abstractmethod     def lazy_initialization(self, key_states: torch.Tensor): ...      @abstractmethod     def ...

[View in documentation](cache_utils.py_docs.md)

### `keys_to_return`

Occurrences: 3

Context: ... self._dequantize(self._quantized_values)         keys_to_return = torch.cat([dequant_keys, self.keys, key_states]...

[View in documentation](cache_utils.py_docs.md)

### `kv_and_optional_sliding`

Occurrences: 6

Context: ...e layers with the data             for layer_idx, kv_and_optional_sliding in enumerate(ddp_cache_data):                 # I...

[View in documentation](cache_utils.py_docs.md)

### `kv_length`

Occurrences: 13

Context: ...   query_length = cache_position.shape[0]         kv_length = self.get_seq_length() + query_length         re...

[View in documentation](cache_utils.py_docs.md)

### `kv_offset`

Occurrences: 10

Context: ...f the cache, used to generate the mask"""         kv_offset = 0         query_length = cache_position.shape[0...

[View in documentation](cache_utils.py_docs.md)

### `layer_class`

Occurrences: 3

Context: ...   ):         if backend == "quanto":             layer_class = QuantoQuantizedLayer         elif backend == "h...

[View in documentation](cache_utils.py_docs.md)

### `layer_class_to_replicate`

Occurrences: 13

Context: ...ted `CacheLayerMixin`. If omitted (`None`), then `layer_class_to_replicate` will             be used.         layer_class_to...

[View in documentation](cache_utils.py_docs.md)

### `layer_idx`

Occurrences: 56

Context: ...dded lazily as soon as `update` is called with a `layer_idx` greater than the current             list of lay...

[View in documentation](cache_utils.py_docs.md)

### `layer_type`

Occurrences: 5

Context: ...der_config.num_kv_shared_layers]              for layer_type in layer_types:                 # From a cache po...

[View in documentation](cache_utils.py_docs.md)

### `layer_types`

Occurrences: 17

Context: ...ntion_chunk_size", None             )             layer_types = getattr(decoder_config, "layer_types", None)   ...

[View in documentation](cache_utils.py_docs.md)

### `lazy_initialization`

Occurrences: 11

Context: ...__class__.__name__}"      @abstractmethod     def lazy_initialization(self, key_states: torch.Tensor): ...      @abstra...

[View in documentation](cache_utils.py_docs.md)

### `mark_static_address`

Occurrences: 3

Context: ...   device=self.device,         )         # Note: `mark_static_address` is used to tag the cache as a fixed data pointer...

[View in documentation](cache_utils.py_docs.md)

### `max_batch_size`

Occurrences: 5

Context: ...anyway for performances!         """         self.max_batch_size, self.num_heads, _, self.head_dim = key_states.sh...

[View in documentation](cache_utils.py_docs.md)

### `max_cache_len`

Occurrences: 52

Context: ... static tensors of shape `[batch_size, num_heads, max_cache_len), head_dim]`.     It lazily allocates its full ba...

[View in documentation](cache_utils.py_docs.md)

### `max_generated_length`

Occurrences: 2

Context: ... forward iteratively 10 times to generate     >>> max_generated_length = inputs.input_ids.shape[1] + 10     >>> past_key...

[View in documentation](cache_utils.py_docs.md)

### `max_length`

Occurrences: 17

Context: ... length."""         return -1      def crop(self, max_length: int) -> None:         """         Crop the past ...

[View in documentation](cache_utils.py_docs.md)

### `maximum_length`

Occurrences: 5

Context: ...functionality into `.generate`     def crop(self, maximum_length: int):         """         Crop the past key valu...

[View in documentation](cache_utils.py_docs.md)

### `new_keys`

Occurrences: 3

Context: ... values to the left by 1 position                 new_keys = self.keys.roll(-1, dims=-2)                 new...

[View in documentation](cache_utils.py_docs.md)

### `new_values`

Occurrences: 3

Context: ...eys = self.keys.roll(-1, dims=-2)                 new_values = self.values.roll(-1, dims=-2)                 #...

[View in documentation](cache_utils.py_docs.md)

### `non_blocking`

Occurrences: 4

Context: ...ized:             self.keys = self.keys.to("cpu", non_blocking=True)             self.values = self.values.to("c...

[View in documentation](cache_utils.py_docs.md)

### `num_heads`

Occurrences: 14

Context: ...nd value states as tensors of shape `[batch_size, num_heads, seq_len, head_dim]`.     """      is_sliding = F...

[View in documentation](cache_utils.py_docs.md)

### `num_hidden_layers`

Occurrences: 5

Context: ...                    for _ in range(decoder_config.num_hidden_layers)                 ]             # Some models have...

[View in documentation](cache_utils.py_docs.md)

### `num_kv_shared_layers`

Occurrences: 4

Context: ... Gemma3n)             if hasattr(decoder_config, "num_kv_shared_layers"):                 layer_types = layer_types[: -d...

[View in documentation](cache_utils.py_docs.md)

### `offload`

Occurrences: 9

Context: ...ef get_max_cache_shape(self) -> int: ...      def offload(self):         """Offload this layer's data to CP...

[View in documentation](cache_utils.py_docs.md)

### `offload_only_non_sliding`

Occurrences: 13

Context: ... the layers to `cpu`, to save GPU memory.         offload_only_non_sliding (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](cache_utils.py_docs.md)

### `only_non_sliding`

Occurrences: 9

Context: ...ding         if self.offloading:             self.only_non_sliding = offload_only_non_sliding             self.prefe...

[View in documentation](cache_utils.py_docs.md)

### `optimum.quanto`

Occurrences: 2

Context: ...eater("0.2.5", accept_dev=True):             from optimum.quanto import MaxOptimizer, qint2, qint4         else:  ...

[View in documentation](cache_utils.py_docs.md)

### `past_key_values`

Occurrences: 14

Context: ...ache class and pass it to model's forward     >>> past_key_values = DynamicCache(config=model.config)     >>> outpu...

[View in documentation](cache_utils.py_docs.md)

### `prefetch`

Occurrences: 5

Context: ...self.values.to("cpu", non_blocking=True)      def prefetch(self):         """In case of layer offloading, th...

[View in documentation](cache_utils.py_docs.md)

### `prefetch_stream`

Occurrences: 4

Context: ...iding = offload_only_non_sliding             self.prefetch_stream = torch.Stream() if _is_torch_greater_or_equal_th...

[View in documentation](cache_utils.py_docs.md)

### `q_group_size`

Occurrences: 22

Context: ... The quantization is done per-channel with a set `q_group_size`     for both Keys and Values, in contrast to wha...

[View in documentation](cache_utils.py_docs.md)

### `q_tensor`

Occurrences: 1

Context: .....      @abstractmethod     def _dequantize(self, q_tensor): ...      def get_seq_length(self) -> int:      ...

[View in documentation](cache_utils.py_docs.md)

### `quant_tensor`

Occurrences: 2

Context: ...meta      def _dequantize(self, qtensor):         quant_tensor, meta = qtensor         tensor = self.quantizer.d...

[View in documentation](cache_utils.py_docs.md)

### `quantize_weight`

Occurrences: 2

Context: ...tensor, axis):         from optimum.quanto import quantize_weight          scale, zeropoint = self.optimizer(tensor...

[View in documentation](cache_utils.py_docs.md)

### `quanto`

Occurrences: 12

Context: ...al_length,         )          # We need to import quanto here to avoid circular imports due to optimum/qua...

[View in documentation](cache_utils.py_docs.md)

### `query_length`

Occurrences: 9

Context: ...enerate the mask"""         kv_offset = 0         query_length = cache_position.shape[0]         kv_length = sel...

[View in documentation](cache_utils.py_docs.md)

### `reorder_cache`

Occurrences: 6

Context: ...:             self.cumulative_length = 0      def reorder_cache(self, beam_idx: torch.LongTensor) -> None:       ...

[View in documentation](cache_utils.py_docs.md)

### `repeat_interleave`

Occurrences: 2

Context: ...q_length() > 0:             self.keys = self.keys.repeat_interleave(repeats, dim=0)             self.values = self.va...

[View in documentation](cache_utils.py_docs.md)

### `reset`

Occurrences: 7

Context: ...alues.to(self.device, non_blocking=True)      def reset(self) -> None:         """Resets the cache values...

[View in documentation](cache_utils.py_docs.md)

### `residual_length`

Occurrences: 17

Context: ... int = 0,         q_group_size: int = 64,         residual_length: int = 128,     ):         super().__init__()    ...

[View in documentation](cache_utils.py_docs.md)

### `return_tensors`

Occurrences: 3

Context: ...  >>> inputs = tokenizer(text="My name is Qwen2", return_tensors="pt")      >>> # Prepare a cache class and pass i...

[View in documentation](cache_utils.py_docs.md)

### `self_attention_cache`

Occurrences: 23

Context: ...nd decoder and pass it to model's forward     >>> self_attention_cache = DynamicCache(config=self.config)     >>> cross_...

[View in documentation](cache_utils.py_docs.md)

### `self_attention_cache_data`

Occurrences: 4

Context: ...ddp data         if len(caches) == 1:             self_attention_cache_data, cross_attention_cache_data = [], []             ...

[View in documentation](cache_utils.py_docs.md)

### `self_attention_layer`

Occurrences: 2

Context: ... cross_attn_v, cross_attn_sliding)"""         for self_attention_layer, cross_attention_layer in zip(self.self_attention...

[View in documentation](cache_utils.py_docs.md)

### `self_attn`

Occurrences: 2

Context: ...h_size, split_size)          out = []         for self_attn, cross_attn in zip(self_attention_cache, cross_at...

[View in documentation](cache_utils.py_docs.md)

### `self_attn_k`

Occurrences: 3

Context: ...combined_cache_data) == 6:  # two tuple of style (self_attn_k, self_attn_v, self_attn_sliding)                 ...

[View in documentation](cache_utils.py_docs.md)

### `self_attn_sliding`

Occurrences: 2

Context: ...  # two tuple of style (self_attn_k, self_attn_v, self_attn_sliding)                     self_attention_cache_data.ap...

[View in documentation](cache_utils.py_docs.md)

### `self_attn_v`

Occurrences: 3

Context: ...e_data) == 6:  # two tuple of style (self_attn_k, self_attn_v, self_attn_sliding)                     self_atte...

[View in documentation](cache_utils.py_docs.md)

### `seq_len`

Occurrences: 6

Context: ...ates as tensors of shape `[batch_size, num_heads, seq_len, head_dim]`.     """      is_sliding = False     ...

[View in documentation](cache_utils.py_docs.md)

### `sliding_attention`

Occurrences: 4

Context: ...             layer_types = [                     "sliding_attention" if sliding_window is not None else "full_attenti...

[View in documentation](cache_utils.py_docs.md)

### `sliding_window`

Occurrences: 42

Context: ...rs of shape `[batch_size, num_heads, min(seq_len, sliding_window), head_dim]`.     """      is_sliding = True     ...

[View in documentation](cache_utils.py_docs.md)

### `sliding_window_tensor`

Occurrences: 3

Context: ...tional sliding window tensor.                     sliding_window_tensor = kv_and_optional_sliding[2] if len(kv_and_option...

[View in documentation](cache_utils.py_docs.md)

### `split_size`

Occurrences: 3

Context: ...      def batch_split(self, full_batch_size: int, split_size: int) -> "list[EncoderDecoderCache]":         """...

[View in documentation](cache_utils.py_docs.md)

### `torch`

Occurrences: 114

Context: ...Iterable from typing import Any, Optional  import torch  from .configuration_utils import PreTrainedConfi...

[View in documentation](cache_utils.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...aster).      Example:      ```python     >>> from transformers import AutoTokenizer, AutoModelForCausalLM, Dynam...

[View in documentation](cache_utils.py_docs.md)

### `transformers_models`

Occurrences: 1

Context: ...oid circular imports due to optimum/quanto/models/transformers_models.py         if is_quanto_greater("0.2.5", accept_d...

[View in documentation](cache_utils.py_docs.md)

### `typing`

Occurrences: 1

Context: ...tmethod from collections.abc import Iterable from typing import Any, Optional  import torch  from .configu...

[View in documentation](cache_utils.py_docs.md)

### `update`

Occurrences: 16

Context: ...: torch.Tensor): ...      @abstractmethod     def update(         self, key_states: torch.Tensor, value_st...

[View in documentation](cache_utils.py_docs.md)

### `use_cache`

Occurrences: 3

Context: ... model(**inputs, past_key_values=past_key_values, use_cache=True)     >>> outputs.past_key_values # access ca...

[View in documentation](cache_utils.py_docs.md)

### `value_states`

Occurrences: 29

Context: ...f update(         self, key_states: torch.Tensor, value_states: torch.Tensor, cache_kwargs: Optional[dict[str, A...

[View in documentation](cache_utils.py_docs.md)

### `values_to_return`

Occurrences: 3

Context: ...ant_keys, self.keys, key_states], dim=-2)         values_to_return = torch.cat([dequant_values, self.values, value_s...

[View in documentation](cache_utils.py_docs.md)

### `wait_stream`

Occurrences: 1

Context: ...     torch.cuda.default_stream(key_states.device).wait_stream(self.prefetch_stream)             self.prefetch(l...

[View in documentation](cache_utils.py_docs.md)

### `warning_once`

Occurrences: 10

Context: ...he_len: int, sliding_window: int):         logger.warning_once(             "`SlidingWindowLayer` is deprecated ...

[View in documentation](cache_utils.py_docs.md)

