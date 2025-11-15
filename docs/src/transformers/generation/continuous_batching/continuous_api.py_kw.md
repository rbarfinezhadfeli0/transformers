# Keywords: continuous_api.py

**File**: `src/transformers/generation/continuous_batching/continuous_api.py`
**Keywords extracted**: 257

---

## Keyword Index

### `.cache`

Occurrences: 16

Context: ...            more details.         """         self.cache = cache         self.config = config         self...

[View in documentation](continuous_api.py_docs.md)

### `.scheduler`

Occurrences: 24

Context: ...       self.model_dtype = model_dtype         self.scheduler = scheduler         self.manual_eviction = manual...

[View in documentation](continuous_api.py_docs.md)

### `ALL_ATTENTION_FUNCTIONS`

Occurrences: 2

Context: ...tion}"              from ...modeling_utils import ALL_ATTENTION_FUNCTIONS              if attn_implementation not in ALL_AT...

[View in documentation](continuous_api.py_docs.md)

### `AttributeError`

Occurrences: 1

Context: ... or not hasattr(self, "dtype"):             raise AttributeError("Model must have 'config', 'device', and 'dtype' ...

[View in documentation](continuous_api.py_docs.md)

### `ContinuousBatchProcessor`

Occurrences: 8

Context: ...Processor (Internal Logic) @attach_tracer() class ContinuousBatchProcessor:     def __init__(         self,         cache: P...

[View in documentation](continuous_api.py_docs.md)

### `ContinuousBatchProcessorMetrics`

Occurrences: 2

Context: ...gging import logging from ...utils.metrics import ContinuousBatchProcessorMetrics, attach_tracer, traced from .cache import PagedAt...

[View in documentation](continuous_api.py_docs.md)

### `ContinuousBatchingManager`

Occurrences: 4

Context: ...ger Class (User Interface) @attach_tracer() class ContinuousBatchingManager:     """Manager for handling continuous batching ...

[View in documentation](continuous_api.py_docs.md)

### `ContinuousMixin`

Occurrences: 1

Context: ...ssor.scheduler.finish_request(request_id)   class ContinuousMixin:     """Mixin class for models to add continuous ...

[View in documentation](continuous_api.py_docs.md)

### `GenerationConfig`

Occurrences: 7

Context: ...fig from ...generation.configuration_utils import GenerationConfig from ...generation.logits_process import LogitsPr...

[View in documentation](continuous_api.py_docs.md)

### `GenerationOutput`

Occurrences: 5

Context: ... import PagedAttentionCache from .requests import GenerationOutput, RequestState, RequestStatus, get_device_and_memo...

[View in documentation](continuous_api.py_docs.md)

### `Generator`

Occurrences: 2

Context: ...ueue import threading from collections.abc import Generator from dataclasses import dataclass from functools ...

[View in documentation](continuous_api.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2024 The HuggingFace Inc. team. # Copyright (c) 2020, NVIDIA CORPORATI...

[View in documentation](continuous_api.py_docs.md)

### `LogitsProcessor`

Occurrences: 4

Context: ...onConfig from ...generation.logits_process import LogitsProcessor from ...utils.logging import logging from ...util...

[View in documentation](continuous_api.py_docs.md)

### `NaNs`

Occurrences: 1

Context: ...in cumulative_seqlens_q, there are         # some NaNs in the output logits even for non-padded tokens. ...

[View in documentation](continuous_api.py_docs.md)

### `NotImplementedError`

Occurrences: 1

Context: ...   if self.log_prob_generation:             raise NotImplementedError("log_prob_generation is not supported yet")      ...

[View in documentation](continuous_api.py_docs.md)

### `OpenTelemetry`

Occurrences: 1

Context: ...aller         function to be easier to trace with OpenTelemetry."""         # with torch.no_grad():         logit...

[View in documentation](continuous_api.py_docs.md)

### `Optional`

Occurrences: 20

Context: ... from time import perf_counter from typing import Optional, Union  import torch from torch import nn from tq...

[View in documentation](continuous_api.py_docs.md)

### `PagedAttentionArgs`

Occurrences: 2

Context: ...ery_range, key_range] = masked   @dataclass class PagedAttentionArgs:     input_ids: torch.Tensor     attention_mask: ...

[View in documentation](continuous_api.py_docs.md)

### `PagedAttentionCache`

Occurrences: 6

Context: ...Metrics, attach_tracer, traced from .cache import PagedAttentionCache from .requests import GenerationOutput, RequestSt...

[View in documentation](continuous_api.py_docs.md)

### `PretrainedConfig`

Occurrences: 3

Context: ...m import tqdm  from ...configuration_utils import PretrainedConfig from ...generation.configuration_utils import Gen...

[View in documentation](continuous_api.py_docs.md)

### `RequestState`

Occurrences: 6

Context: ...tionCache from .requests import GenerationOutput, RequestState, RequestStatus, get_device_and_memory_breakdown, ...

[View in documentation](continuous_api.py_docs.md)

### `RequestStatus`

Occurrences: 6

Context: ... .requests import GenerationOutput, RequestState, RequestStatus, get_device_and_memory_breakdown, logger from .sc...

[View in documentation](continuous_api.py_docs.md)

### `RuntimeError`

Occurrences: 1

Context: ...   if not self.manual_eviction:             raise RuntimeError("Manual eviction is not enabled for this manager....

[View in documentation](continuous_api.py_docs.md)

### `SCHEDULER_MAPPING`

Occurrences: 2

Context: ...d_memory_breakdown, logger from .scheduler import SCHEDULER_MAPPING, FIFOScheduler, Scheduler   """ To enable cuda gr...

[View in documentation](continuous_api.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...che.get_num_free_blocks() == 0:             raise ValueError("No more free blocks")      @traced     def has_p...

[View in documentation](continuous_api.py_docs.md)

### `__init__`

Occurrences: 2

Context: ..._tracer() class ContinuousBatchProcessor:     def __init__(         self,         cache: PagedAttentionCache...

[View in documentation](continuous_api.py_docs.md)

### `__iter__`

Occurrences: 1

Context: ...ept queue.Empty:             return None      def __iter__(self):         """Iterate over results as they be...

[View in documentation](continuous_api.py_docs.md)

### `__repr__`

Occurrences: 2

Context: ...tion_mask"] = None         return kwargs      def __repr__(self) -> str:         return (             f"Cont...

[View in documentation](continuous_api.py_docs.md)

### `_build_tensors`

Occurrences: 2

Context: ...one, we can build the actual tensors         self._build_tensors(             input_ids,             position_ids,...

[View in documentation](continuous_api.py_docs.md)

### `_forward_process_and_sample`

Occurrences: 4

Context: ...h_data = self.get_model_kwargs()             self._forward_process_and_sample(model, batch_data, logit_processor, do_sample)   ...

[View in documentation](continuous_api.py_docs.md)

### `_generation_step`

Occurrences: 6

Context: ...r.clear()      @traced     @torch.no_grad     def _generation_step(self, model: nn.Module, logit_processor: LogitsPr...

[View in documentation](continuous_api.py_docs.md)

### `_get_new_requests`

Occurrences: 2

Context: ...wargs().__repr__()         )      @traced     def _get_new_requests(self) -> None:         """Pull new requests from ...

[View in documentation](continuous_api.py_docs.md)

### `_handle_critical_error`

Occurrences: 2

Context: ...ation loop: {e}", exc_info=True)             self._handle_critical_error(e, batch_processor)         finally:             ...

[View in documentation](continuous_api.py_docs.md)

### `_handle_request_error`

Occurrences: 6

Context: ...   if state is not None:                     self._handle_request_error(e, state)      @traced     def _handle_request_er...

[View in documentation](continuous_api.py_docs.md)

### `_inner_generation_loop`

Occurrences: 2

Context: ...ssor.has_pending_requests():                 self._inner_generation_loop(batch_processor)                 self.current_bat...

[View in documentation](continuous_api.py_docs.md)

### `_maybe_send_output`

Occurrences: 2

Context: ...[0, 1]         return [0, 0]      @traced     def _maybe_send_output(self, state: RequestState) -> None:         """Se...

[View in documentation](continuous_api.py_docs.md)

### `_model_forward`

Occurrences: 2

Context: ...    # with torch.no_grad():         logits = self._model_forward(model, batch_data)         # if self.log_prob_gen...

[View in documentation](continuous_api.py_docs.md)

### `_process_logit`

Occurrences: 2

Context: ..._probs.copy_(logits)  # TODO         probs = self._process_logit(batch_data, logits, logit_processor)         self...

[View in documentation](continuous_api.py_docs.md)

### `_run_generation_loop`

Occurrences: 2

Context: ..._generation_thread = threading.Thread(target=self._run_generation_loop)         self._generation_thread.start()      def...

[View in documentation](continuous_api.py_docs.md)

### `_sample`

Occurrences: 2

Context: ...batch_data, logits, logit_processor)         self._sample(probs, do_sample)      @traced(span_name="model_f...

[View in documentation](continuous_api.py_docs.md)

### `_sync`

Occurrences: 2

Context: ...), len(group_write_indices))      @traced     def _sync(self) -> list[int]:         if self.output_ids is...

[View in documentation](continuous_api.py_docs.md)

### `active_requests`

Occurrences: 5

Context: ...output_queue={self.output_queue}, "             f"active_requests={self.scheduler.active_requests}, waiting_request...

[View in documentation](continuous_api.py_docs.md)

### `actual_batch_size`

Occurrences: 6

Context: ...r of keys/values tokens in the batch         self.actual_batch_size = 0  # This is the actual number of requests in t...

[View in documentation](continuous_api.py_docs.md)

### `actual_index_sizes`

Occurrences: 4

Context: ...tual number of requests in the batch         self.actual_index_sizes = [(0, 0) for _ in range(cache.num_groups)]      ...

[View in documentation](continuous_api.py_docs.md)

### `actual_key_length`

Occurrences: 4

Context: ...umber of queries tokens in the batch         self.actual_key_length = 0  # This is the actual number of keys/values t...

[View in documentation](continuous_api.py_docs.md)

### `actual_query_length`

Occurrences: 6

Context: ...ens)          # Setup static tensors         self.actual_query_length = 0  # This is the actual number of queries token...

[View in documentation](continuous_api.py_docs.md)

### `add_request`

Occurrences: 2

Context: ...          self._generation_thread = None      def add_request(         self,         input_ids: list[int],     ...

[View in documentation](continuous_api.py_docs.md)

### `add_requests`

Occurrences: 2

Context: ...out as fn arg?         return request_id      def add_requests(         self, inputs: list[list[int]], max_new_t...

[View in documentation](continuous_api.py_docs.md)

### `add_waiting_request`

Occurrences: 1

Context: ...          continue                 self.scheduler.add_waiting_request(state)              except queue.Empty:          ...

[View in documentation](continuous_api.py_docs.md)

### `attach_tracer`

Occurrences: 3

Context: ...s.metrics import ContinuousBatchProcessorMetrics, attach_tracer, traced from .cache import PagedAttentionCache fr...

[View in documentation](continuous_api.py_docs.md)

### `attention_mask`

Occurrences: 23

Context: ...r", "paged|sdpa"]   def build_attention_mask(     attention_mask: torch.Tensor,     cumulative_seqlens_q: list[int...

[View in documentation](continuous_api.py_docs.md)

### `attn_implementation`

Occurrences: 4

Context: ...in model.config._attn_implementation:             attn_implementation = f"paged|{model.config._attn_implementation}"   ...

[View in documentation](continuous_api.py_docs.md)

### `attn_mask_is_needed`

Occurrences: 3

Context: ...rval_size     return min(padded, max_value)   def attn_mask_is_needed(config: PretrainedConfig) -> bool:     """Checks ...

[View in documentation](continuous_api.py_docs.md)

### `attn_mask_kwargs`

Occurrences: 2

Context: ... if attn_mask_is_needed(self.config):             attn_mask_kwargs = {                 "size": (1, 1, self.max_batch...

[View in documentation](continuous_api.py_docs.md)

### `b_size`

Occurrences: 9

Context: ...if full_reset else self.actual_key_length         b_size = self.write_index_storage[0].size(0) if full_res...

[View in documentation](continuous_api.py_docs.md)

### `batch`

Occurrences: 22

Context: ...number of queries tokens (Q), which can vary from batch to batch - the number of keys/values tokens (KV),...

[View in documentation](continuous_api.py_docs.md)

### `batch_data`

Occurrences: 14

Context: ...size         if self._graphs is None:             batch_data = self.get_model_kwargs()             self._forwa...

[View in documentation](continuous_api.py_docs.md)

### `batch_processor`

Occurrences: 29

Context: ...h_data)         # if self.log_prob_generation:    batch_processor.output_probs.copy_(logits)  # TODO         probs ...

[View in documentation](continuous_api.py_docs.md)

### `batch_size`

Occurrences: 6

Context: ...ompatibility: logit processors expect 2D tensors [batch_size, vocab_size]         # but continuous batching al...

[View in documentation](continuous_api.py_docs.md)

### `block_size`

Occurrences: 2

Context: ...   num_pages = self.cache.num_blocks * self.cache.block_size         self.tensor_metadata = {"dtype": torch.in...

[View in documentation](continuous_api.py_docs.md)

### `build_attention_mask`

Occurrences: 2

Context: ...ementation in ["paged|eager", "paged|sdpa"]   def build_attention_mask(     attention_mask: torch.Tensor,     cumulative...

[View in documentation](continuous_api.py_docs.md)

### `cancel_request`

Occurrences: 1

Context: ...ens=max_new_tokens, streaming=streaming)      def cancel_request(self, request_id: str) -> None:         """Cancel...

[View in documentation](continuous_api.py_docs.md)

### `causal_diagonal`

Occurrences: 3

Context: ...eqlen_q < seqlen_k and seqlen_q >= 1:             causal_diagonal = seqlen_k - seqlen_q + 1         else:          ...

[View in documentation](continuous_api.py_docs.md)

### `ceil`

Occurrences: 2

Context: ...tial from itertools import count from math import ceil from time import perf_counter from typing import ...

[View in documentation](continuous_api.py_docs.md)

### `class`

Occurrences: 6

Context: ....., query_range, key_range] = masked   @dataclass class PagedAttentionArgs:     input_ids: torch.Tensor  ...

[View in documentation](continuous_api.py_docs.md)

### `clear_cancelled_requests`

Occurrences: 1

Context: ...  self._get_new_requests()         self.scheduler.clear_cancelled_requests()         if not self.scheduler.has_pending_reque...

[View in documentation](continuous_api.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...r the License. import queue import threading from collections.abc import Generator from dataclasses import dataclas...

[View in documentation](continuous_api.py_docs.md)

### `configuration_utils`

Occurrences: 2

Context: ...om torch import nn from tqdm import tqdm  from ...configuration_utils import PretrainedConfig from ...generation.config...

[View in documentation](continuous_api.py_docs.md)

### `count`

Occurrences: 2

Context: ...om functools import partial from itertools import count from math import ceil from time import perf_count...

[View in documentation](continuous_api.py_docs.md)

### `created_time`

Occurrences: 3

Context: ...     self.metrics.record_request_completion(state.created_time, state.request_id)         self.output_queue.put(...

[View in documentation](continuous_api.py_docs.md)

### `cu_seq_lens_k`

Occurrences: 3

Context: ...dices": self.logits_indices[:q_len],             "cu_seq_lens_k": {},             "max_seqlen_k": {},            ...

[View in documentation](continuous_api.py_docs.md)

### `cu_seq_lens_q`

Occurrences: 2

Context: ..._ids": self.position_ids[:, :q_len],             "cu_seq_lens_q": self.cumulative_seqlens_q[: b_size + 1],       ...

[View in documentation](continuous_api.py_docs.md)

### `cumulative_seqlens_k`

Occurrences: 28

Context: ....Tensor,     cumulative_seqlens_q: list[int],     cumulative_seqlens_k: list[int],     sliding_window: int = 1, ) -> Non...

[View in documentation](continuous_api.py_docs.md)

### `cumulative_seqlens_q`

Occurrences: 25

Context: ...ntion_mask(     attention_mask: torch.Tensor,     cumulative_seqlens_q: list[int],     cumulative_seqlens_k: list[int], ...

[View in documentation](continuous_api.py_docs.md)

### `current_batch`

Occurrences: 2

Context: ...atch_processor = batch_processor             self.current_batch = 0             logger.debug(f"batch_processor cr...

[View in documentation](continuous_api.py_docs.md)

### `current_stream`

Occurrences: 4

Context: ...del.device)         stream.wait_stream(torch.cuda.current_stream())         # Warmup         with torch.cuda.strea...

[View in documentation](continuous_api.py_docs.md)

### `dataclass`

Occurrences: 2

Context: ...ions.abc import Generator from dataclasses import dataclass from functools import partial from itertools impo...

[View in documentation](continuous_api.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...eading from collections.abc import Generator from dataclasses import dataclass from functools import partial fr...

[View in documentation](continuous_api.py_docs.md)

### `do_sample`

Occurrences: 11

Context: ...del: nn.Module, logit_processor: LogitsProcessor, do_sample: bool) -> None:         """Perform a single gener...

[View in documentation](continuous_api.py_docs.md)

### `eos_token_id`

Occurrences: 5

Context: ...       max_new_tokens=max_new_tokens,             eos_token_id=self.generation_config.eos_token_id,             ...

[View in documentation](continuous_api.py_docs.md)

### `evict_from_cache`

Occurrences: 1

Context: ...  self.scheduler.finish_request(state.request_id, evict_from_cache=(not self.manual_eviction))                 self....

[View in documentation](continuous_api.py_docs.md)

### `evict_request_from_cache`

Occurrences: 1

Context: ...sor.fail_all_requests(error)      @traced     def evict_request_from_cache(self, request_id: str) -> None:         """Evict ...

[View in documentation](continuous_api.py_docs.md)

### `exc_info`

Occurrences: 3

Context: ...ogger.error(f"Error processing new request: {e}", exc_info=True)                 state: RequestState = local...

[View in documentation](continuous_api.py_docs.md)

### `extend_read_indices`

Occurrences: 1

Context: ...pe], layer_type_seqlen_k)              self.cache.extend_read_indices(state.request_id, past_length, query_length, read...

[View in documentation](continuous_api.py_docs.md)

### `extend_write_indices`

Occurrences: 1

Context: ... query_length, read_index)             self.cache.extend_write_indices(state.request_id, past_length, query_length, writ...

[View in documentation](continuous_api.py_docs.md)

### `fail_all_requests`

Occurrences: 2

Context: ...nish_request(req.request_id)      @traced     def fail_all_requests(self, error: Exception) -> None:         """Fail ...

[View in documentation](continuous_api.py_docs.md)

### `failed_reqs`

Occurrences: 2

Context: ...Handle errors during batch processing."""         failed_reqs = self.requests_in_batch         for req in faile...

[View in documentation](continuous_api.py_docs.md)

### `finish_request`

Occurrences: 4

Context: ...te.request_id)                     self.scheduler.finish_request(state.request_id, evict_from_cache=(not self.manu...

[View in documentation](continuous_api.py_docs.md)

### `finished_count`

Occurrences: 3

Context: ...kwargs.get("max_new_tokens"))                     finished_count = 0                     while finished_count < nu...

[View in documentation](continuous_api.py_docs.md)

### `flash_paged`

Occurrences: 1

Context: ...id CUDA init                 from ...integrations.flash_paged import paged_attention_forward                 fr...

[View in documentation](continuous_api.py_docs.md)

### `from`

Occurrences: 30

Context: ... under the License. import queue import threading from collections.abc import Generator from dataclasses...

[View in documentation](continuous_api.py_docs.md)

### `full_attention`

Occurrences: 1

Context: ... "sliding_window", 1)             layer_types = ["full_attention"] if sliding_window in [1, None] else ["sliding_a...

[View in documentation](continuous_api.py_docs.md)

### `full_prompt_ids`

Occurrences: 1

Context: ...          prompt_ids=list(input_ids),             full_prompt_ids=list(input_ids),             max_new_tokens=max_n...

[View in documentation](continuous_api.py_docs.md)

### `full_reset`

Occurrences: 6

Context: ...the right value         self.reset_static_tensors(full_reset=True)      @traced     @torch.no_grad()     def r...

[View in documentation](continuous_api.py_docs.md)

### `functools`

Occurrences: 1

Context: ... Generator from dataclasses import dataclass from functools import partial from itertools import count from m...

[View in documentation](continuous_api.py_docs.md)

### `gen_config`

Occurrences: 5

Context: ...ig', 'device', and 'dtype' attributes.")          gen_config = generation_config if generation_config is not N...

[View in documentation](continuous_api.py_docs.md)

### `generate_batch`

Occurrences: 1

Context: ...g     @traced     @torch.inference_mode()     def generate_batch(         self,         inputs: list[list[int]],  ...

[View in documentation](continuous_api.py_docs.md)

### `generation_config`

Occurrences: 35

Context: ...nCache,         config: PretrainedConfig,         generation_config: GenerationConfig,         input_queue: queue.Que...

[View in documentation](continuous_api.py_docs.md)

### `generation_loop`

Occurrences: 1

Context: ...neration loop finished.")      @traced(span_name="generation_loop")     def _inner_generation_loop(self, batch_proc...

[View in documentation](continuous_api.py_docs.md)

### `get_active_request_static_outputs`

Occurrences: 1

Context: ...            state.static_outputs = self.scheduler.get_active_request_static_outputs(state.request_id)         else:             state...

[View in documentation](continuous_api.py_docs.md)

### `get_device_and_memory_breakdown`

Occurrences: 2

Context: ...rt GenerationOutput, RequestState, RequestStatus, get_device_and_memory_breakdown, logger from .scheduler import SCHEDULER_MAPPING,...

[View in documentation](continuous_api.py_docs.md)

### `get_model_kwargs`

Occurrences: 4

Context: ...ge[i][: q_len + k_len].fill_(-2)  # same      def get_model_kwargs(self, padded_q_size: int = 0, padded_kv_cache_siz...

[View in documentation](continuous_api.py_docs.md)

### `get_nowait`

Occurrences: 2

Context: ...    try:                 state = self.input_queue.get_nowait()                 if state is None:  # Sentinel v...

[View in documentation](continuous_api.py_docs.md)

### `get_num_free_blocks`

Occurrences: 2

Context: ...         f"cum KV: {ck}, free blocks: {self.cache.get_num_free_blocks()}"             )         return True      @trace...

[View in documentation](continuous_api.py_docs.md)

### `get_result`

Occurrences: 4

Context: ... when updating / fixing the requeue logic     def get_result(         self, request_id: Optional[str] = None, ...

[View in documentation](continuous_api.py_docs.md)

### `get_seqlens_k`

Occurrences: 1

Context: ...te.prompt_ids)             seqlens_k = self.cache.get_seqlens_k(state.request_id, past_length, query_length)     ...

[View in documentation](continuous_api.py_docs.md)

### `group_read_indices`

Occurrences: 4

Context: ...= []         self.write_index = []         for i, group_read_indices, group_write_indices in zip(count(), read_index, ...

[View in documentation](continuous_api.py_docs.md)

### `group_write_indices`

Occurrences: 4

Context: ...ite_index = []         for i, group_read_indices, group_write_indices in zip(count(), read_index, write_index):        ...

[View in documentation](continuous_api.py_docs.md)

### `handle_batch_error`

Occurrences: 1

Context: ...duler.has_pending_requests()      @traced     def handle_batch_error(self, error):         """Handle errors during bat...

[View in documentation](continuous_api.py_docs.md)

### `has_pending_requests`

Occurrences: 4

Context: ...ancelled_requests()         if not self.scheduler.has_pending_requests():             return False         self.metrics....

[View in documentation](continuous_api.py_docs.md)

### `hub_kernels`

Occurrences: 1

Context: ...tion_forward                 from ...integrations.hub_kernels import load_and_register_attn_kernel             ...

[View in documentation](continuous_api.py_docs.md)

### `inference_mode`

Occurrences: 1

Context: ... # TODO: support streaming     @traced     @torch.inference_mode()     def generate_batch(         self,         i...

[View in documentation](continuous_api.py_docs.md)

### `init_continuous_batching`

Occurrences: 2

Context: ...add continuous batching capabilities."""      def init_continuous_batching(         self,         generation_config: Optiona...

[View in documentation](continuous_api.py_docs.md)

### `input_ids`

Occurrences: 19

Context: ...masked   @dataclass class PagedAttentionArgs:     input_ids: torch.Tensor     attention_mask: Optional[torch....

[View in documentation](continuous_api.py_docs.md)

### `input_queue`

Occurrences: 13

Context: ...     generation_config: GenerationConfig,         input_queue: queue.Queue,         output_queue: queue.Queue, ...

[View in documentation](continuous_api.py_docs.md)

### `interval_size`

Occurrences: 4

Context: ...ue) // (nb_intervals) greater than (size)."""     interval_size = max_value // nb_intervals     if interval_size ...

[View in documentation](continuous_api.py_docs.md)

### `is_alive`

Occurrences: 5

Context: ...on_thread is not None and self._generation_thread.is_alive():             logger.warning("Manager thread is ...

[View in documentation](continuous_api.py_docs.md)

### `is_available`

Occurrences: 2

Context: ... # Pre-loop synchronization         if torch.cuda.is_available():             torch.cuda.synchronize()         #...

[View in documentation](continuous_api.py_docs.md)

### `is_finished`

Occurrences: 1

Context: ....request_id                             if result.is_finished():                                 results[req_id...

[View in documentation](continuous_api.py_docs.md)

### `is_running`

Occurrences: 2

Context: ...         self._generation_thread.start()      def is_running(self) -> bool:         """Check if the background...

[View in documentation](continuous_api.py_docs.md)

### `is_set`

Occurrences: 2

Context: ...e = perf_counter()         if not self.stop_event.is_set():             self.stop_event.set()             ...

[View in documentation](continuous_api.py_docs.md)

### `itertools`

Occurrences: 1

Context: ...port dataclass from functools import partial from itertools import count from math import ceil from time impo...

[View in documentation](continuous_api.py_docs.md)

### `join`

Occurrences: 4

Context: ... manager...")          if block:             self.join(stop_trigger_time, timeout)          self.batch_p...

[View in documentation](continuous_api.py_docs.md)

### `k_len`

Occurrences: 7

Context: ... full_reset else self.actual_query_length         k_len = self.read_index_storage[0].size(-1) if full_res...

[View in documentation](continuous_api.py_docs.md)

### `key_range`

Occurrences: 3

Context: ...eqlens_q[i], cumulative_seqlens_q[i + 1])         key_range = slice(cumulative_seqlens_k[i], cumulative_seqle...

[View in documentation](continuous_api.py_docs.md)

### `l_type`

Occurrences: 2

Context: ...        self.cumulative_seqlens_k = {             l_type: torch.empty((self.max_batch_tokens + 1), **self....

[View in documentation](continuous_api.py_docs.md)

### `layer_type`

Occurrences: 30

Context: ...             }             self.attention_mask = {layer_type: torch.empty(**attn_mask_kwargs) for layer_type i...

[View in documentation](continuous_api.py_docs.md)

### `layer_type_seqlen_k`

Occurrences: 3

Context: ...e_seqlens_q[-1] - 1)              for layer_type, layer_type_seqlen_k in seqlens_k.items():                 cumulative_...

[View in documentation](continuous_api.py_docs.md)

### `layer_type_seqlens_k`

Occurrences: 4

Context: ...need to handle both cases         for layer_type, layer_type_seqlens_k in cumulative_seqlens_k.items():             self...

[View in documentation](continuous_api.py_docs.md)

### `layer_types`

Occurrences: 12

Context: ...s many items as there are attention types         layer_types = getattr(self.config, "layer_types", None)      ...

[View in documentation](continuous_api.py_docs.md)

### `load_and_register_attn_kernel`

Occurrences: 3

Context: ...l_mapping:  # when its a kernel                 # load_and_register_attn_kernel is imported here to avoid CUDA init              ...

[View in documentation](continuous_api.py_docs.md)

### `log_prob_generation`

Occurrences: 5

Context: ...odel_forward(model, batch_data)         # if self.log_prob_generation:    batch_processor.output_probs.copy_(logits)  #...

[View in documentation](continuous_api.py_docs.md)

### `logging`

Occurrences: 7

Context: ...gits_process import LogitsProcessor from ...utils.logging import logging from ...utils.metrics import Conti...

[View in documentation](continuous_api.py_docs.md)

### `logging_redirect_tqdm`

Occurrences: 2

Context: ...try:             from tqdm.contrib.logging import logging_redirect_tqdm              with logging_redirect_tqdm([logger])...

[View in documentation](continuous_api.py_docs.md)

### `logit_processing`

Occurrences: 1

Context: ...odel(**batch_data).logits      @traced(span_name="logit_processing")     def _process_logit(self, batch_data: dict, ...

[View in documentation](continuous_api.py_docs.md)

### `logit_processor`

Occurrences: 12

Context: ...     def _generation_step(self, model: nn.Module, logit_processor: LogitsProcessor, do_sample: bool) -> None:      ...

[View in documentation](continuous_api.py_docs.md)

### `logits_indices`

Occurrences: 14

Context: ...ch.Tensor]     read_index: list[torch.Tensor]     logits_indices: torch.Tensor     cache: PagedAttentionCache     ...

[View in documentation](continuous_api.py_docs.md)

### `logits_process`

Occurrences: 1

Context: ..._utils import GenerationConfig from ...generation.logits_process import LogitsProcessor from ...utils.logging impo...

[View in documentation](continuous_api.py_docs.md)

### `manual_eviction`

Occurrences: 16

Context: ...orch.dtype,         scheduler: Scheduler,         manual_eviction: bool,         use_cuda_graph: bool,     ) -> Non...

[View in documentation](continuous_api.py_docs.md)

### `math`

Occurrences: 1

Context: ...s import partial from itertools import count from math import ceil from time import perf_counter from ty...

[View in documentation](continuous_api.py_docs.md)

### `max_batch_tokens`

Occurrences: 16

Context: ...          # Set up metrics collector         self.max_batch_tokens = cache.max_batch_tokens         self.metrics = C...

[View in documentation](continuous_api.py_docs.md)

### `max_new_tokens`

Occurrences: 12

Context: ...        request_id: Optional[str] = None,         max_new_tokens: Optional[int] = None,         streaming: bool = ...

[View in documentation](continuous_api.py_docs.md)

### `max_queue_size`

Occurrences: 7

Context: ...g,         manual_eviction: bool = False,         max_queue_size: int = 0,         num_q_cuda_graphs: int = 0,    ...

[View in documentation](continuous_api.py_docs.md)

### `max_read_index_size`

Occurrences: 2

Context: ...elf.max_batch_tokens, NUM_Q_CUDA_GRAPHS)          max_read_index_size = max(self.actual_index_sizes[i][0] for i in rang...

[View in documentation](continuous_api.py_docs.md)

### `max_seqlen_k`

Occurrences: 10

Context: ...seqlens_k: torch.Tensor     max_seqlen_q: int     max_seqlen_k: int     write_index: list[torch.Tensor]     read...

[View in documentation](continuous_api.py_docs.md)

### `max_seqlen_q`

Occurrences: 9

Context: ...Tensor     cumulative_seqlens_k: torch.Tensor     max_seqlen_q: int     max_seqlen_k: int     write_index: list[...

[View in documentation](continuous_api.py_docs.md)

### `max_value`

Occurrences: 5

Context: ...CUDA_GRAPHS = 8   def pad_by_intervals(size: int, max_value: int, nb_intervals: int) -> int:     """Return th...

[View in documentation](continuous_api.py_docs.md)

### `min_value`

Occurrences: 2

Context: ...      ░ ░ █ █ ░            ░ ░ ░ █ █      """     min_value = torch.finfo(attention_mask.dtype).min     for i...

[View in documentation](continuous_api.py_docs.md)

### `minus_inf`

Occurrences: 3

Context: ...ens_k[i + 1])         # Apply causal mask         minus_inf = torch.full(             attention_mask[..., que...

[View in documentation](continuous_api.py_docs.md)

### `model_device`

Occurrences: 7

Context: ...eue,         stop_event: threading.Event,         model_device: torch.device,         model_dtype: torch.dtype, ...

[View in documentation](continuous_api.py_docs.md)

### `model_dtype`

Occurrences: 7

Context: ...vent,         model_device: torch.device,         model_dtype: torch.dtype,         scheduler: Scheduler,      ...

[View in documentation](continuous_api.py_docs.md)

### `model_forward`

Occurrences: 1

Context: ..._sample(probs, do_sample)      @traced(span_name="model_forward")     def _model_forward(self, model: nn.Module, ...

[View in documentation](continuous_api.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...onfig._attn_implementation}"              from ...modeling_utils import ALL_ATTENTION_FUNCTIONS              if at...

[View in documentation](continuous_api.py_docs.md)

### `nb_intervals`

Occurrences: 3

Context: ...  def pad_by_intervals(size: int, max_value: int, nb_intervals: int) -> int:     """Return the smallest multiple...

[View in documentation](continuous_api.py_docs.md)

### `next_tokens`

Occurrences: 6

Context: ...ze], multinomial returns [seq_len, 1]             next_tokens = torch.multinomial(probs[0], num_samples=1).sque...

[View in documentation](continuous_api.py_docs.md)

### `no_grad`

Occurrences: 3

Context: ..._tensors(full_reset=True)      @traced     @torch.no_grad()     def reset_static_tensors(self, full_reset: ...

[View in documentation](continuous_api.py_docs.md)

### `num_blocks`

Occurrences: 2

Context: ...eneration step."""         num_pages = self.cache.num_blocks * self.cache.block_size         self.tensor_metad...

[View in documentation](continuous_api.py_docs.md)

### `num_groups`

Occurrences: 9

Context: ...actual_index_sizes = [(0, 0) for _ in range(cache.num_groups)]         self.setup_static_tensors(cache.num_gro...

[View in documentation](continuous_api.py_docs.md)

### `num_kv_cuda_graphs`

Occurrences: 14

Context: ... = 0,         num_q_cuda_graphs: int = 0,         num_kv_cuda_graphs: int = 0,     ) -> None:         """Initialize th...

[View in documentation](continuous_api.py_docs.md)

### `num_pages`

Occurrences: 3

Context: ...or the outputs of the generation step."""         num_pages = self.cache.num_blocks * self.cache.block_size  ...

[View in documentation](continuous_api.py_docs.md)

### `num_q_cuda_graphs`

Occurrences: 14

Context: ...= False,         max_queue_size: int = 0,         num_q_cuda_graphs: int = 0,         num_kv_cuda_graphs: int = 0,   ...

[View in documentation](continuous_api.py_docs.md)

### `num_requests`

Occurrences: 4

Context: ...     manager.start()         results = {}         num_requests = len(inputs)         try:             from tqdm....

[View in documentation](continuous_api.py_docs.md)

### `num_samples`

Occurrences: 1

Context: ...        next_tokens = torch.multinomial(probs[0], num_samples=1).squeeze(-1)  # Now [seq_len]             # Add...

[View in documentation](continuous_api.py_docs.md)

### `out_tokens`

Occurrences: 2

Context: ...uest states based on generated tokens."""         out_tokens = self._sync()         for i, state in enumerate(...

[View in documentation](continuous_api.py_docs.md)

### `output_ids`

Occurrences: 5

Context: ...ch_tokens,), **self.tensor_metadata)         self.output_ids = torch.empty((1, self.max_batch_tokens), **self....

[View in documentation](continuous_api.py_docs.md)

### `output_probs`

Occurrences: 1

Context: ...# if self.log_prob_generation:    batch_processor.output_probs.copy_(logits)  # TODO         probs = self._proce...

[View in documentation](continuous_api.py_docs.md)

### `output_queue`

Occurrences: 15

Context: ...Config,         input_queue: queue.Queue,         output_queue: queue.Queue,         stop_event: threading.Event...

[View in documentation](continuous_api.py_docs.md)

### `pad_by_intervals`

Occurrences: 3

Context: ...UM_Q_CUDA_GRAPHS = 4 NUM_KV_CUDA_GRAPHS = 8   def pad_by_intervals(size: int, max_value: int, nb_intervals: int) -> ...

[View in documentation](continuous_api.py_docs.md)

### `padded_kv_cache_size`

Occurrences: 4

Context: ...ef get_model_kwargs(self, padded_q_size: int = 0, padded_kv_cache_size: int = 0) -> PagedAttentionArgs:         """Get m...

[View in documentation](continuous_api.py_docs.md)

### `padded_kv_size`

Occurrences: 4

Context: ... + the size padded of the padded KV cache         padded_kv_size = padded_q_size + padded_kv_cache_size          #...

[View in documentation](continuous_api.py_docs.md)

### `padded_q`

Occurrences: 5

Context: ...added size of the queries and keys/values         padded_q = pad_by_intervals(self.actual_query_length, self...

[View in documentation](continuous_api.py_docs.md)

### `padded_q_size`

Occurrences: 7

Context: ...fill_(-2)  # same      def get_model_kwargs(self, padded_q_size: int = 0, padded_kv_cache_size: int = 0) -> Paged...

[View in documentation](continuous_api.py_docs.md)

### `padded_read_index_size`

Occurrences: 5

Context: ...0] for i in range(self.cache.num_groups))         padded_read_index_size = pad_by_intervals(             max_read_index_si...

[View in documentation](continuous_api.py_docs.md)

### `paged_attention_cache`

Occurrences: 3

Context: ... try:             t0 = perf_counter()             paged_attention_cache = PagedAttentionCache(                 self.model...

[View in documentation](continuous_api.py_docs.md)

### `paged_attention_forward`

Occurrences: 2

Context: ...          from ...integrations.flash_paged import paged_attention_forward                 from ...integrations.hub_kernels ...

[View in documentation](continuous_api.py_docs.md)

### `partial`

Occurrences: 2

Context: ...ataclasses import dataclass from functools import partial from itertools import count from math import ceil...

[View in documentation](continuous_api.py_docs.md)

### `past_length`

Occurrences: 6

Context: ...ve the lengths related to the request             past_length = state.position_offset             query_length ...

[View in documentation](continuous_api.py_docs.md)

### `perf_counter`

Occurrences: 7

Context: ...port count from math import ceil from time import perf_counter from typing import Optional, Union  import torch ...

[View in documentation](continuous_api.py_docs.md)

### `position_ids`

Occurrences: 12

Context: ...or     attention_mask: Optional[torch.Tensor]     position_ids: torch.Tensor     cumulative_seqlens_q: torch.Ten...

[View in documentation](continuous_api.py_docs.md)

### `position_offset`

Occurrences: 2

Context: ...ed to the request             past_length = state.position_offset             query_length = len(state.prompt_ids) ...

[View in documentation](continuous_api.py_docs.md)

### `prepare_next_batch`

Occurrences: 2

Context: ...tate.to_generation_output())      @traced     def prepare_next_batch(self) -> bool:         """Prepare tensors and met...

[View in documentation](continuous_api.py_docs.md)

### `progress_bar`

Occurrences: 3

Context: ...onfig: Optional[GenerationConfig] = None,         progress_bar: bool = True,         num_q_cuda_graphs: int = 0,...

[View in documentation](continuous_api.py_docs.md)

### `prompt_ids`

Occurrences: 4

Context: ...ition_offset             query_length = len(state.prompt_ids)             seqlens_k = self.cache.get_seqlens_k...

[View in documentation](continuous_api.py_docs.md)

### `provides`

Occurrences: 1

Context: ... batching of generation requests.      This class provides the user interface for submitting generation requ...

[View in documentation](continuous_api.py_docs.md)

### `q_len`

Occurrences: 16

Context: ...."""         # Compute the slice to reset         q_len = self.write_index_storage[0].size(-1) if full_re...

[View in documentation](continuous_api.py_docs.md)

### `query_length`

Occurrences: 9

Context: ...  past_length = state.position_offset             query_length = len(state.prompt_ids)             seqlens_k = s...

[View in documentation](continuous_api.py_docs.md)

### `query_range`

Occurrences: 3

Context: ...    else:             causal_diagonal = 1         query_range = slice(cumulative_seqlens_q[i], cumulative_seqle...

[View in documentation](continuous_api.py_docs.md)

### `queue`

Occurrences: 20

Context: ...sions and # limitations under the License. import queue import threading from collections.abc import Gene...

[View in documentation](continuous_api.py_docs.md)

### `read_index`

Occurrences: 9

Context: ...en_k: int     write_index: list[torch.Tensor]     read_index: list[torch.Tensor]     logits_indices: torch.Ten...

[View in documentation](continuous_api.py_docs.md)

### `read_index_size`

Occurrences: 4

Context: ...nstruct list of tensor references         for i, (read_index_size, write_index_size) in enumerate(self.actual_index...

[View in documentation](continuous_api.py_docs.md)

### `read_index_storage`

Occurrences: 5

Context: ...for _ in range(num_groups)         ]         self.read_index_storage = [             torch.empty((num_pages + self.max...

[View in documentation](continuous_api.py_docs.md)

### `record_batch_metrics`

Occurrences: 1

Context: ...ch:             return False         self.metrics.record_batch_metrics(self.requests_in_batch)          # Reset the stat...

[View in documentation](continuous_api.py_docs.md)

### `record_kv_cache_memory_metrics`

Occurrences: 1

Context: ...   logits_indices,         )         self.metrics.record_kv_cache_memory_metrics(self.cache)          if logger.isEnabledFor(loggi...

[View in documentation](continuous_api.py_docs.md)

### `record_queue_metrics`

Occurrences: 1

Context: ...():             return False         self.metrics.record_queue_metrics(len(self.scheduler.active_requests), len(self.sch...

[View in documentation](continuous_api.py_docs.md)

### `record_request_completion`

Occurrences: 2

Context: ...  state.static_outputs = []          self.metrics.record_request_completion(state.created_time, state.request_id)         sel...

[View in documentation](continuous_api.py_docs.md)

### `record_ttft_metric`

Occurrences: 1

Context: ...ng_prompt_ids) == 0:                 self.metrics.record_ttft_metric(state.created_time, state.request_id)            ...

[View in documentation](continuous_api.py_docs.md)

### `remaining_prompt_ids`

Occurrences: 2

Context: ...seqlen_q, query_length)              if not state.remaining_prompt_ids:                 logits_indices.append(cumulative...

[View in documentation](continuous_api.py_docs.md)

### `req_data`

Occurrences: 2

Context: ...     try:             while True:                 req_data = self.input_queue.get_nowait()                 i...

[View in documentation](continuous_api.py_docs.md)

### `req_id`

Occurrences: 4

Context: ...ail any requests in the waiting queue         for req_id in list(self.scheduler.waiting_requests.keys()): ...

[View in documentation](continuous_api.py_docs.md)

### `request_cancelled`

Occurrences: 3

Context: ...c request id as they become available."""         request_cancelled = False         while self._generation_thread is ...

[View in documentation](continuous_api.py_docs.md)

### `request_id`

Occurrences: 32

Context: ... is an active request         if isinstance(state.request_id, str):             state.static_outputs = self.sc...

[View in documentation](continuous_api.py_docs.md)

### `request_id_iter`

Occurrences: 1

Context: ...teration when request status is finished?     def request_id_iter(self, request_id: str) -> Generator[GenerationOut...

[View in documentation](continuous_api.py_docs.md)

### `request_is_cancelled`

Occurrences: 1

Context: ...equest_cancelled = self.batch_processor.scheduler.request_is_cancelled(request_id)      @traced     def warmup(self, bat...

[View in documentation](continuous_api.py_docs.md)

### `requests_in_batch`

Occurrences: 8

Context: ...  # Accumulator for batch scheduling         self.requests_in_batch: list[RequestState] = []         # Cuda graphs fo...

[View in documentation](continuous_api.py_docs.md)

### `reset_static_tensors`

Occurrences: 3

Context: ...rs, we reset them to the right value         self.reset_static_tensors(full_reset=True)      @traced     @torch.no_grad(...

[View in documentation](continuous_api.py_docs.md)

### `schedule_batch`

Occurrences: 1

Context: ...h         self.requests_in_batch = self.scheduler.schedule_batch(self.max_batch_tokens)         if not self.reques...

[View in documentation](continuous_api.py_docs.md)

### `seq_len`

Occurrences: 11

Context: ... batching always produces 3D tensors [batch_size, seq_len, vocab_size]         batch_size, seq_len, vocab_s...

[View in documentation](continuous_api.py_docs.md)

### `seqlen_k`

Occurrences: 8

Context: ... mask.      An example is represented below, with seqlen_k = 8, seqlen_q = 4 and sliding_window = 6:      CA...

[View in documentation](continuous_api.py_docs.md)

### `seqlen_q`

Occurrences: 10

Context: ... example is represented below, with seqlen_k = 8, seqlen_q = 4 and sliding_window = 6:      CAUSAL MASK:    ...

[View in documentation](continuous_api.py_docs.md)

### `seqlens_k`

Occurrences: 6

Context: ...len(layer_types) > 1:             for layer_type, seqlens_k in self.cumulative_seqlens_k.items():            ...

[View in documentation](continuous_api.py_docs.md)

### `set_continuous_batching_context`

Occurrences: 2

Context: ...supports it.         if hasattr(logit_processor, "set_continuous_batching_context"):             logit_processor.set_continuous_bat...

[View in documentation](continuous_api.py_docs.md)

### `set_request_cancellation`

Occurrences: 1

Context: ... None:             self.batch_processor.scheduler.set_request_cancellation(request_id)      # TODO:handle benchmarking prope...

[View in documentation](continuous_api.py_docs.md)

### `setup_static_tensors`

Occurrences: 2

Context: ...0) for _ in range(cache.num_groups)]         self.setup_static_tensors(cache.num_groups)      @traced(standalone=True)  ...

[View in documentation](continuous_api.py_docs.md)

### `sliding_attention`

Occurrences: 2

Context: ...attention"] if sliding_window in [1, None] else ["sliding_attention"]         layer_types = list(set(layer_types))   ...

[View in documentation](continuous_api.py_docs.md)

### `sliding_diagonal`

Occurrences: 2

Context: ...needed         if sliding_window > 1:             sliding_diagonal = seqlen_k - seqlen_q - sliding_window           ...

[View in documentation](continuous_api.py_docs.md)

### `sliding_window`

Occurrences: 15

Context: ...st[int],     cumulative_seqlens_k: list[int],     sliding_window: int = 1, ) -> None:     """Builds an attention m...

[View in documentation](continuous_api.py_docs.md)

### `span_name`

Occurrences: 4

Context: ...      self._sample(probs, do_sample)      @traced(span_name="model_forward")     def _model_forward(self, mod...

[View in documentation](continuous_api.py_docs.md)

### `start`

Occurrences: 3

Context: ...ation is not supported yet")      @traced     def start(self) -> None:         """Start the background ge...

[View in documentation](continuous_api.py_docs.md)

### `static_outputs`

Occurrences: 2

Context: ...nstance(state.request_id, str):             state.static_outputs = self.scheduler.get_active_request_static_output...

[View in documentation](continuous_api.py_docs.md)

### `stop`

Occurrences: 11

Context: ...    stop_event: Event to signal processing should stop             model_device: Device for model inputs...

[View in documentation](continuous_api.py_docs.md)

### `stop_event`

Occurrences: 11

Context: ...Queue,         output_queue: queue.Queue,         stop_event: threading.Event,         model_device: torch.dev...

[View in documentation](continuous_api.py_docs.md)

### `stop_trigger_time`

Occurrences: 4

Context: ...anager not started.")             return          stop_trigger_time = perf_counter()         if not self.stop_event.i...

[View in documentation](continuous_api.py_docs.md)

### `tensor_metadata`

Occurrences: 10

Context: ...e.num_blocks * self.cache.block_size         self.tensor_metadata = {"dtype": torch.int32, "device": self.model_dev...

[View in documentation](continuous_api.py_docs.md)

### `threading`

Occurrences: 5

Context: ...imitations under the License. import queue import threading from collections.abc import Generator from datacl...

[View in documentation](continuous_api.py_docs.md)

### `time`

Occurrences: 5

Context: ...itertools import count from math import ceil from time import perf_counter from typing import Optional, ...

[View in documentation](continuous_api.py_docs.md)

### `to_generation_output`

Occurrences: 3

Context: ...e.request_id)         self.output_queue.put(state.to_generation_output())      @traced     def prepare_next_batch(self) ...

[View in documentation](continuous_api.py_docs.md)

### `to_tensor`

Occurrences: 8

Context: ...he already allocated tensors in place."""         to_tensor = partial(torch.tensor, **self.tensor_metadata)  ...

[View in documentation](continuous_api.py_docs.md)

### `top_p`

Occurrences: 1

Context: ...ading.Lock()         self.model.generation_config.top_p = None         self.do_sample = getattr(generatio...

[View in documentation](continuous_api.py_docs.md)

### `torch`

Occurrences: 57

Context: ...ounter from typing import Optional, Union  import torch from torch import nn from tqdm import tqdm  from ...

[View in documentation](continuous_api.py_docs.md)

### `total_key_length`

Occurrences: 1

Context: ...actual_query_length += query_length             # total_key_length is used to slice the keys so we need to take the ...

[View in documentation](continuous_api.py_docs.md)

### `total_seqlen_q`

Occurrences: 2

Context: ...ax_seqlen_q = max(self.max_seqlen_q, q_len - self.total_seqlen_q)             self.cumulative_seqlens_q[self.actua...

[View in documentation](continuous_api.py_docs.md)

### `tp_size`

Occurrences: 1

Context: ...                self.model.dtype,                 tp_size=getattr(self.model, "_tp_size", None),  # Use mod...

[View in documentation](continuous_api.py_docs.md)

### `tqdm`

Occurrences: 4

Context: ...al, Union  import torch from torch import nn from tqdm import tqdm  from ...configuration_utils import P...

[View in documentation](continuous_api.py_docs.md)

### `tqdm.contrib.logging`

Occurrences: 1

Context: ...uests = len(inputs)         try:             from tqdm.contrib.logging import logging_redirect_tqdm              with lo...

[View in documentation](continuous_api.py_docs.md)

### `typing`

Occurrences: 1

Context: ...th import ceil from time import perf_counter from typing import Optional, Union  import torch from torch i...

[View in documentation](continuous_api.py_docs.md)

### `update_batch`

Occurrences: 2

Context: ...tate.to_generation_output())      @traced     def update_batch(self) -> None:         """Update request states b...

[View in documentation](continuous_api.py_docs.md)

### `update_with_token`

Occurrences: 1

Context: ...ate.prompt_ids = [token]                 if state.update_with_token(token):                     self.metrics.record_r...

[View in documentation](continuous_api.py_docs.md)

### `use_cache`

Occurrences: 2

Context: ...: torch.Tensor     cache: PagedAttentionCache     use_cache: bool = False   # Continuous Batch Processor (Int...

[View in documentation](continuous_api.py_docs.md)

### `use_cuda_graph`

Occurrences: 16

Context: ...Scheduler,         manual_eviction: bool,         use_cuda_graph: bool,     ) -> None:         """Initialize the c...

[View in documentation](continuous_api.py_docs.md)

### `use_padding`

Occurrences: 8

Context: ...given padding if we are using cuda graphs         use_padding = padded_q_size > 0 and padded_kv_cache_size > 0 ...

[View in documentation](continuous_api.py_docs.md)

### `vocab_size`

Occurrences: 6

Context: ...: logit processors expect 2D tensors [batch_size, vocab_size]         # but continuous batching always produce...

[View in documentation](continuous_api.py_docs.md)

### `wait_stream`

Occurrences: 4

Context: ...h.cuda.Stream(device=model.device)         stream.wait_stream(torch.cuda.current_stream())         # Warmup    ...

[View in documentation](continuous_api.py_docs.md)

### `waiting_requests`

Occurrences: 6

Context: ...active_requests={self.scheduler.active_requests}, waiting_requests={self.scheduler.waiting_requests})"             +...

[View in documentation](continuous_api.py_docs.md)

### `waiting_requests_order`

Occurrences: 1

Context: ...# Clear the ordering queue         self.scheduler.waiting_requests_order.clear()      @traced     @torch.no_grad     def _...

[View in documentation](continuous_api.py_docs.md)

### `warmup`

Occurrences: 1

Context: ...est_is_cancelled(request_id)      @traced     def warmup(self, batch_processor: ContinuousBatchProcessor) ...

[View in documentation](continuous_api.py_docs.md)

### `write_index`

Occurrences: 9

Context: ...r     max_seqlen_q: int     max_seqlen_k: int     write_index: list[torch.Tensor]     read_index: list[torch.Te...

[View in documentation](continuous_api.py_docs.md)

### `write_index_size`

Occurrences: 4

Context: ...ensor references         for i, (read_index_size, write_index_size) in enumerate(self.actual_index_sizes):          ...

[View in documentation](continuous_api.py_docs.md)

### `write_index_storage`

Occurrences: 6

Context: ... as many tensors as there are groups         self.write_index_storage = [             torch.empty((self.max_batch_token...

[View in documentation](continuous_api.py_docs.md)

