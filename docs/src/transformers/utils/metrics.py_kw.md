# Keywords: metrics.py

**File**: `src/transformers/utils/metrics.py`
**Keywords extracted**: 114

---

## Keyword Index

### `Callable`

Occurrences: 2

Context: ...t logging import time from collections.abc import Callable from enum import Enum from typing import Any  fro...

[View in documentation](metrics.py_docs.md)

### `ContinuousBatchProcessor`

Occurrences: 1

Context: ...chProcessorMetrics:     """Metrics collection for ContinuousBatchProcessor."""      def __init__(self, max_batch_tokens: int...

[View in documentation](metrics.py_docs.md)

### `ContinuousBatchProcessorMetrics`

Occurrences: 1

Context: ...ging.getLogger(__name__)   @attach_tracer() class ContinuousBatchProcessorMetrics:     """Metrics collection for ContinuousBatchPro...

[View in documentation](metrics.py_docs.md)

### `Enum`

Occurrences: 2

Context: ... collections.abc import Callable from enum import Enum from typing import Any  from .import_utils import...

[View in documentation](metrics.py_docs.md)

### `OpenTelemetry`

Occurrences: 4

Context: ... decorator should be applied to classes that need OpenTelemetry tracing.     It adds a tracer attribute to the cl...

[View in documentation](metrics.py_docs.md)

### `PagedAttentionCache`

Occurrences: 4

Context: ...tes",             description="Free memory of the PagedAttentionCache in bytes",             unit="bytes",         )   ...

[View in documentation](metrics.py_docs.md)

### `RequestStatus`

Occurrences: 4

Context: ...t_utils import is_opentelemetry_available   class RequestStatus(Enum):     """Status of a generation request thro...

[View in documentation](metrics.py_docs.md)

### `Status`

Occurrences: 3

Context: ...try_available   class RequestStatus(Enum):     """Status of a generation request through its lifecycle."""...

[View in documentation](metrics.py_docs.md)

### `StatusCode`

Occurrences: 2

Context: ...trics     from opentelemetry.trace import Status, StatusCode, get_tracer      _has_opentelemetry = True else: ...

[View in documentation](metrics.py_docs.md)

### `__init__`

Occurrences: 3

Context: ...  def decorator(cls):         original_init = cls.__init__          @functools.wraps(original_init)         ...

[View in documentation](metrics.py_docs.md)

### `_setup_metrics`

Occurrences: 2

Context: ...max_batch_tokens = max_batch_tokens          self._setup_metrics()      def _setup_metrics(self):         """Initi...

[View in documentation](metrics.py_docs.md)

### `active_requests`

Occurrences: 4

Context: ...)      @traced     def record_queue_metrics(self, active_requests: int, waiting_requests: int) -> None:         """...

[View in documentation](metrics.py_docs.md)

### `active_requests_count`

Occurrences: 1

Context: ...auge = self.meter.create_gauge(             name="active_requests_count",             description="Number of active reque...

[View in documentation](metrics.py_docs.md)

### `active_requests_gauge`

Occurrences: 2

Context: ...es_advisory=ttft_buckets,         )          self.active_requests_gauge = self.meter.create_gauge(             name="acti...

[View in documentation](metrics.py_docs.md)

### `additional_attributes`

Occurrences: 4

Context: ... *,     span_name=None,     standalone=False,     additional_attributes: list[tuple[str, str, Any | Callable[[Any], Any]]...

[View in documentation](metrics.py_docs.md)

### `attach_tracer`

Occurrences: 2

Context: ...= True else:     _has_opentelemetry = False   def attach_tracer(tracer_name_template=None):     """     Decorator...

[View in documentation](metrics.py_docs.md)

### `attr_config`

Occurrences: 2

Context: ...attributes and is_method:                     for attr_config in additional_attributes:                        ...

[View in documentation](metrics.py_docs.md)

### `attribute_value`

Occurrences: 2

Context: ...ance_attribute_name):                             attribute_value = getattr(instance, instance_attribute_name)     ...

[View in documentation](metrics.py_docs.md)

### `batch_fill_buckets`

Occurrences: 2

Context: ...uckets for batch fill percentage (0-100%)         batch_fill_buckets = [5, 10, 20, 30, 40, 50, 60, 70, 80, 90, 95, 98,...

[View in documentation](metrics.py_docs.md)

### `batch_fill_percentage`

Occurrences: 1

Context: ... = self.meter.create_histogram(             name="batch_fill_percentage",             description="Percentage of max_batc...

[View in documentation](metrics.py_docs.md)

### `batch_fill_percentage_histogram`

Occurrences: 2

Context: ...0, 50, 60, 70, 80, 90, 95, 98, 100]          self.batch_fill_percentage_histogram = self.meter.create_histogram(             name="...

[View in documentation](metrics.py_docs.md)

### `block_mem_in_bytes`

Occurrences: 3

Context: ...e nb of tensors: len(cache.key_cache)             block_mem_in_bytes = 2 * len(cache.key_cache) * cache.block_size * p...

[View in documentation](metrics.py_docs.md)

### `block_size`

Occurrences: 1

Context: ...k_mem_in_bytes = 2 * len(cache.key_cache) * cache.block_size * page_mem_in_bytes              # Retrieve the n...

[View in documentation](metrics.py_docs.md)

### `class_name`

Occurrences: 6

Context: ...ith the class's full module path             and {class_name} for the class name.             If None, a defau...

[View in documentation](metrics.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...import functools import logging import time from collections.abc import Callable from enum import Enum from typing...

[View in documentation](metrics.py_docs.md)

### `continuous_batch_processor`

Occurrences: 1

Context: ...eter = metrics.get_meter("transformers.generation.continuous_batch_processor")          # Define appropriate buckets for TTFT ...

[View in documentation](metrics.py_docs.md)

### `create_counter`

Occurrences: 2

Context: ...         self.prefill_tokens_counter = self.meter.create_counter(             name="prefill_tokens_processed",    ...

[View in documentation](metrics.py_docs.md)

### `create_gauge`

Occurrences: 5

Context: ...          self.active_requests_gauge = self.meter.create_gauge(             name="active_requests_count",       ...

[View in documentation](metrics.py_docs.md)

### `create_histogram`

Occurrences: 3

Context: ... 10000]          self.ttft_histogram = self.meter.create_histogram(             name="ttft_milliseconds",           ...

[View in documentation](metrics.py_docs.md)

### `created_time`

Occurrences: 6

Context: ...  )      @traced     def record_ttft_metric(self, created_time: float, request_id: str) -> None:         """Reco...

[View in documentation](metrics.py_docs.md)

### `custom_name`

Occurrences: 1

Context: ...     Can be used as @traced or @traced(span_name="custom_name")      Args:         func: The function to trace ...

[View in documentation](metrics.py_docs.md)

### `decode_prefill_ratio`

Occurrences: 1

Context: ...auge = self.meter.create_gauge(             name="decode_prefill_ratio",             description="Ratio of decode tokens...

[View in documentation](metrics.py_docs.md)

### `decode_prefill_ratio_gauge`

Occurrences: 2

Context: ...advisory=latency_buckets,         )          self.decode_prefill_ratio_gauge = self.meter.create_gauge(             name="deco...

[View in documentation](metrics.py_docs.md)

### `decode_tokens`

Occurrences: 7

Context: ...ot requests_in_batch:             return          decode_tokens = 0         prefill_tokens = 0          for state...

[View in documentation](metrics.py_docs.md)

### `decode_tokens_counter`

Occurrences: 2

Context: ...           unit="tokens",         )          self.decode_tokens_counter = self.meter.create_counter(             name="de...

[View in documentation](metrics.py_docs.md)

### `decode_tokens_processed`

Occurrences: 1

Context: ...er = self.meter.create_counter(             name="decode_tokens_processed",             description="Number of decode token...

[View in documentation](metrics.py_docs.md)

### `decorator`

Occurrences: 8

Context: ...ator that attaches a tracer to a class.      This decorator should be applied to classes that need OpenTeleme...

[View in documentation](metrics.py_docs.md)

### `enum`

Occurrences: 1

Context: ...rt time from collections.abc import Callable from enum import Enum from typing import Any  from .import_...

[View in documentation](metrics.py_docs.md)

### `explicit_bucket_boundaries_advisory`

Occurrences: 3

Context: ...milliseconds",             unit="ms",             explicit_bucket_boundaries_advisory=ttft_buckets,         )          self.active_requ...

[View in documentation](metrics.py_docs.md)

### `fill_percentage`

Occurrences: 3

Context: ...ecode_prefill_ratio_gauge.set(ratio)              fill_percentage = (total_batch_tokens / self.max_batch_tokens) * ...

[View in documentation](metrics.py_docs.md)

### `free_blocks`

Occurrences: 3

Context: ...ve the number of used and free blocks             free_blocks = cache.get_num_free_blocks()             used_bl...

[View in documentation](metrics.py_docs.md)

### `free_memory_bytes`

Occurrences: 2

Context: ...es = used_blocks * block_mem_in_bytes             free_memory_bytes = free_blocks * block_mem_in_bytes              #...

[View in documentation](metrics.py_docs.md)

### `functools`

Occurrences: 3

Context: ...import functools import logging import time from collections.abc i...

[View in documentation](metrics.py_docs.md)

### `get_meter`

Occurrences: 1

Context: ...             return          self.meter = metrics.get_meter("transformers.generation.continuous_batch_process...

[View in documentation](metrics.py_docs.md)

### `get_num_free_blocks`

Occurrences: 1

Context: ...d and free blocks             free_blocks = cache.get_num_free_blocks()             used_blocks = cache.num_blocks - fr...

[View in documentation](metrics.py_docs.md)

### `get_tracer`

Occurrences: 3

Context: ...om opentelemetry.trace import Status, StatusCode, get_tracer      _has_opentelemetry = True else:     _has_ope...

[View in documentation](metrics.py_docs.md)

### `head_dim`

Occurrences: 1

Context: ...tprint of the cache             page_size = cache.head_dim * cache.num_key_value_heads             page_mem_...

[View in documentation](metrics.py_docs.md)

### `import_utils`

Occurrences: 1

Context: ...om enum import Enum from typing import Any  from .import_utils import is_opentelemetry_available   class Request...

[View in documentation](metrics.py_docs.md)

### `init_with_tracer`

Occurrences: 2

Context: ...      @functools.wraps(original_init)         def init_with_tracer(self, *args, **kwargs):             original_init...

[View in documentation](metrics.py_docs.md)

### `instance`

Occurrences: 8

Context: ...cing.     It adds a tracer attribute to the class instance that can be used by the traced decorator.      Ar...

[View in documentation](metrics.py_docs.md)

### `instance_attribute_name`

Occurrences: 5

Context: ...t on the span.           Each item is a tuple of (instance_attribute_name, span_attribute_key, value_or_transform_function)...

[View in documentation](metrics.py_docs.md)

### `is_method`

Occurrences: 5

Context: ... func.__self__ is not None) else None             is_method = instance is not None              if is_method ...

[View in documentation](metrics.py_docs.md)

### `is_opentelemetry_available`

Occurrences: 2

Context: ...from typing import Any  from .import_utils import is_opentelemetry_available   class RequestStatus(Enum):     """Status of a g...

[View in documentation](metrics.py_docs.md)

### `key_cache`

Occurrences: 2

Context: ...s, so we multiply by the nb of tensors: len(cache.key_cache)             block_mem_in_bytes = 2 * len(cache.k...

[View in documentation](metrics.py_docs.md)

### `kv_cache_free_memory_bytes`

Occurrences: 1

Context: ...auge = self.meter.create_gauge(             name="kv_cache_free_memory_bytes",             description="Free memory of the Pag...

[View in documentation](metrics.py_docs.md)

### `kv_cache_free_memory_gauge`

Occurrences: 2

Context: ...isory=batch_fill_buckets,         )          self.kv_cache_free_memory_gauge = self.meter.create_gauge(             name="kv_c...

[View in documentation](metrics.py_docs.md)

### `kv_cache_memory_bytes`

Occurrences: 1

Context: ...auge = self.meter.create_gauge(             name="kv_cache_memory_bytes",             description="Memory usage of the Pa...

[View in documentation](metrics.py_docs.md)

### `kv_cache_memory_gauge`

Occurrences: 2

Context: ...            unit="bytes",         )          self.kv_cache_memory_gauge = self.meter.create_gauge(             name="kv_c...

[View in documentation](metrics.py_docs.md)

### `latency_buckets`

Occurrences: 2

Context: ...lar to TTFT but with higher upper bounds)         latency_buckets = [50, 100, 250, 500, 1000, 2000, 5000, 10000, 20...

[View in documentation](metrics.py_docs.md)

### `latency_ms`

Occurrences: 3

Context: ...t _has_opentelemetry:             return          latency_ms = (time.time() - created_time) * 1000.0          ...

[View in documentation](metrics.py_docs.md)

### `logging`

Occurrences: 2

Context: ...import functools import logging import time from collections.abc import Callable ...

[View in documentation](metrics.py_docs.md)

### `max_batch_tokens`

Occurrences: 7

Context: ...tinuousBatchProcessor."""      def __init__(self, max_batch_tokens: int):         """Initialize metrics for continuo...

[View in documentation](metrics.py_docs.md)

### `metrics`

Occurrences: 12

Context: ...emetry_available():     from opentelemetry import metrics     from opentelemetry.trace import Status, Statu...

[View in documentation](metrics.py_docs.md)

### `module_name`

Occurrences: 5

Context: ...original_init(self, *args, **kwargs)              module_name = cls.__module__             class_name = cls.__q...

[View in documentation](metrics.py_docs.md)

### `name`

Occurrences: 18

Context: ...template: Optional template string for the tracer name.             If provided, it should contain {modu...

[View in documentation](metrics.py_docs.md)

### `num_blocks`

Occurrences: 3

Context: ...num_free_blocks()             used_blocks = cache.num_blocks - free_blocks              # Convert that into us...

[View in documentation](metrics.py_docs.md)

### `num_key_value_heads`

Occurrences: 1

Context: ...he             page_size = cache.head_dim * cache.num_key_value_heads             page_mem_in_bytes = page_size * cache...

[View in documentation](metrics.py_docs.md)

### `opentelemetry`

Occurrences: 3

Context: ...iled"   if is_opentelemetry_available():     from opentelemetry import metrics     from opentelemetry.trace impor...

[View in documentation](metrics.py_docs.md)

### `opentelemetry.trace`

Occurrences: 1

Context: ...):     from opentelemetry import metrics     from opentelemetry.trace import Status, StatusCode, get_tracer      _has_o...

[View in documentation](metrics.py_docs.md)

### `original_init`

Occurrences: 3

Context: ... lambda cls: cls      def decorator(cls):         original_init = cls.__init__          @functools.wraps(original...

[View in documentation](metrics.py_docs.md)

### `page_mem_in_bytes`

Occurrences: 2

Context: ....head_dim * cache.num_key_value_heads             page_mem_in_bytes = page_size * cache.dtype.itemsize             # ...

[View in documentation](metrics.py_docs.md)

### `page_size`

Occurrences: 2

Context: ...eve the memory footprint of the cache             page_size = cache.head_dim * cache.num_key_value_heads     ...

[View in documentation](metrics.py_docs.md)

### `prefill_tokens`

Occurrences: 8

Context: ...        return          decode_tokens = 0         prefill_tokens = 0          for state in requests_in_batch:     ...

[View in documentation](metrics.py_docs.md)

### `prefill_tokens_counter`

Occurrences: 2

Context: ...            unit="ratio",         )          self.prefill_tokens_counter = self.meter.create_counter(             name="pr...

[View in documentation](metrics.py_docs.md)

### `prefill_tokens_processed`

Occurrences: 1

Context: ...er = self.meter.create_counter(             name="prefill_tokens_processed",             description="Number of prefill toke...

[View in documentation](metrics.py_docs.md)

### `prefilling_split`

Occurrences: 1

Context: ...PREFILLING = "prefilling"     PREFILLING_SPLIT = "prefilling_split"     SPLIT_PENDING_REMAINDER = "split_pending_rem...

[View in documentation](metrics.py_docs.md)

### `prompt_ids`

Occurrences: 1

Context: ...LIT]:                 prefill_tokens += len(state.prompt_ids)          total_batch_tokens = decode_tokens + pr...

[View in documentation](metrics.py_docs.md)

### `record_batch_metrics`

Occurrences: 1

Context: ...to record TTFT metric: {e}")      @traced     def record_batch_metrics(self, requests_in_batch: list) -> None:         "...

[View in documentation](metrics.py_docs.md)

### `record_exception`

Occurrences: 1

Context: ...tatus(StatusCode.ERROR))                     span.record_exception(e)                     raise          return wrap...

[View in documentation](metrics.py_docs.md)

### `record_kv_cache_memory_metrics`

Occurrences: 1

Context: ... record batch metrics: {e}")      @traced     def record_kv_cache_memory_metrics(self, cache) -> None:         """Record memory us...

[View in documentation](metrics.py_docs.md)

### `record_queue_metrics`

Occurrences: 1

Context: ... cache memory metrics: {e}")      @traced     def record_queue_metrics(self, active_requests: int, waiting_requests: int...

[View in documentation](metrics.py_docs.md)

### `record_request_completion`

Occurrences: 1

Context: ... record queue metrics: {e}")      @traced     def record_request_completion(self, created_time: float, request_id: str) -> No...

[View in documentation](metrics.py_docs.md)

### `record_ttft_metric`

Occurrences: 1

Context: ...     unit="bytes",         )      @traced     def record_ttft_metric(self, created_time: float, request_id: str) -> No...

[View in documentation](metrics.py_docs.md)

### `request_id`

Occurrences: 6

Context: ...def record_ttft_metric(self, created_time: float, request_id: str) -> None:         """Record Time to First To...

[View in documentation](metrics.py_docs.md)

### `request_latency_histogram`

Occurrences: 2

Context: ..., 5000, 10000, 20000, 30000, 60000]          self.request_latency_histogram = self.meter.create_histogram(             name="...

[View in documentation](metrics.py_docs.md)

### `request_latency_milliseconds`

Occurrences: 1

Context: ... = self.meter.create_histogram(             name="request_latency_milliseconds",             description="End-to-end latency for...

[View in documentation](metrics.py_docs.md)

### `requests_in_batch`

Occurrences: 4

Context: ...)      @traced     def record_batch_metrics(self, requests_in_batch: list) -> None:         """Record metrics about t...

[View in documentation](metrics.py_docs.md)

### `set_attribute`

Occurrences: 8

Context: ... with span_fn(name) as span:                 span.set_attribute("function.name", func.__name__)                 s...

[View in documentation](metrics.py_docs.md)

### `set_status`

Occurrences: 1

Context: ...  except Exception as e:                     span.set_status(Status(StatusCode.ERROR))                     spa...

[View in documentation](metrics.py_docs.md)

### `span_attribute_key`

Occurrences: 4

Context: ...Each item is a tuple of (instance_attribute_name, span_attribute_key, value_or_transform_function)           where:   ...

[View in documentation](metrics.py_docs.md)

### `span_fn`

Occurrences: 2

Context: ...    name = span_name or func.__name__             span_fn = tracer.start_span if standalone else tracer.sta...

[View in documentation](metrics.py_docs.md)

### `span_name`

Occurrences: 4

Context: ...decorator   def traced(     func=None,     *,     span_name=None,     standalone=False,     additional_attrib...

[View in documentation](metrics.py_docs.md)

### `split_pending_remainder`

Occurrences: 1

Context: ..."prefilling_split"     SPLIT_PENDING_REMAINDER = "split_pending_remainder"     DECODING = "decoding"     FINISHED = "finish...

[View in documentation](metrics.py_docs.md)

### `start_as_current_span`

Occurrences: 1

Context: ..._fn = tracer.start_span if standalone else tracer.start_as_current_span             with span_fn(name) as span:          ...

[View in documentation](metrics.py_docs.md)

### `start_span`

Occurrences: 1

Context: ...ame or func.__name__             span_fn = tracer.start_span if standalone else tracer.start_as_current_span  ...

[View in documentation](metrics.py_docs.md)

### `time`

Occurrences: 7

Context: ...import functools import logging import time from collections.abc import Callable from enum im...

[View in documentation](metrics.py_docs.md)

### `total_batch_tokens`

Occurrences: 3

Context: ... prefill_tokens += len(state.prompt_ids)          total_batch_tokens = decode_tokens + prefill_tokens          try:   ...

[View in documentation](metrics.py_docs.md)

### `traced`

Occurrences: 9

Context: ...ute to the class instance that can be used by the traced decorator.      Args:         tracer_name_templat...

[View in documentation](metrics.py_docs.md)

### `tracer_name`

Occurrences: 4

Context: ....startswith("transformers."):                     tracer_name = f"{module_name}.{class_name}"                 e...

[View in documentation](metrics.py_docs.md)

### `tracer_name_template`

Occurrences: 4

Context: ...   _has_opentelemetry = False   def attach_tracer(tracer_name_template=None):     """     Decorator that attaches a trac...

[View in documentation](metrics.py_docs.md)

### `transformed_value`

Occurrences: 3

Context: ...nsform_function):                                 transformed_value = value_or_transform_function(attribute_value)   ...

[View in documentation](metrics.py_docs.md)

### `ttft_buckets`

Occurrences: 2

Context: ...lly ranges from ~50ms to several seconds)         ttft_buckets = [10, 25, 50, 75, 100, 150, 200, 300, 500, 750, ...

[View in documentation](metrics.py_docs.md)

### `ttft_histogram`

Occurrences: 2

Context: ... 500, 750, 1000, 2000, 5000, 10000]          self.ttft_histogram = self.meter.create_histogram(             name="...

[View in documentation](metrics.py_docs.md)

### `ttft_milliseconds`

Occurrences: 1

Context: ... = self.meter.create_histogram(             name="ttft_milliseconds",             description="Time to first token in...

[View in documentation](metrics.py_docs.md)

### `ttft_ms`

Occurrences: 3

Context: ...t _has_opentelemetry:             return          ttft_ms = (time.time() - created_time) * 1000.0          ...

[View in documentation](metrics.py_docs.md)

### `typing`

Occurrences: 1

Context: ...ns.abc import Callable from enum import Enum from typing import Any  from .import_utils import is_opentele...

[View in documentation](metrics.py_docs.md)

### `used_blocks`

Occurrences: 4

Context: ..._blocks = cache.get_num_free_blocks()             used_blocks = cache.num_blocks - free_blocks              # C...

[View in documentation](metrics.py_docs.md)

### `used_memory_bytes`

Occurrences: 3

Context: ...at into used and free memory in bytes             used_memory_bytes = used_blocks * block_mem_in_bytes             fr...

[View in documentation](metrics.py_docs.md)

### `value_or_transform_function`

Occurrences: 6

Context: ... of (instance_attribute_name, span_attribute_key, value_or_transform_function)           where:             - instance_attribut...

[View in documentation](metrics.py_docs.md)

### `waiting_requests`

Occurrences: 4

Context: ... record_queue_metrics(self, active_requests: int, waiting_requests: int) -> None:         """Record metrics about ac...

[View in documentation](metrics.py_docs.md)

### `waiting_requests_count`

Occurrences: 1

Context: ...auge = self.meter.create_gauge(             name="waiting_requests_count",             description="Number of requests wai...

[View in documentation](metrics.py_docs.md)

### `waiting_requests_gauge`

Occurrences: 2

Context: ...         unit="requests",         )          self.waiting_requests_gauge = self.meter.create_gauge(             name="wait...

[View in documentation](metrics.py_docs.md)

### `wrapper`

Occurrences: 2

Context: ... func          @functools.wraps(func)         def wrapper(*args, **kwargs):             instance = args[0] ...

[View in documentation](metrics.py_docs.md)

