# Keywords: scheduler.py

**File**: `src/transformers/generation/continuous_batching/scheduler.py`
**Keywords extracted**: 67

---

## Keyword Index

### `.cache`

Occurrences: 10

Context: ..._requests_order: deque[str] = deque()         self.cache = cache         self.retain_cache_on_finish = ret...

[View in documentation](scheduler.py_docs.md)

### `CacheAllocator`

Occurrences: 1

Context: ...e processed. The allocation itself is done by the CacheAllocator         objects. Returns a boolean indicating if ...

[View in documentation](scheduler.py_docs.md)

### `FIFOScheduler`

Occurrences: 2

Context: ...st_tokens[:token_budget]   @attach_tracer() class FIFOScheduler(Scheduler):     """This scheduler processes reque...

[View in documentation](scheduler.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 The HuggingFace Inc. team # # Licensed under the Apache License, ...

[View in documentation](scheduler.py_docs.md)

### `PagedAttentionCache`

Occurrences: 3

Context: ...s import attach_tracer, traced from .cache import PagedAttentionCache from .requests import RequestState, RequestStatus...

[View in documentation](scheduler.py_docs.md)

### `PrefillFirstScheduler`

Occurrences: 2

Context: ...when cache space allows it @attach_tracer() class PrefillFirstScheduler(Scheduler):     """Scheduler that prioritizes spl...

[View in documentation](scheduler.py_docs.md)

### `RequestState`

Occurrences: 17

Context: ... import PagedAttentionCache from .requests import RequestState, RequestStatus   class Scheduler(ABC):     """   ...

[View in documentation](scheduler.py_docs.md)

### `RequestStatus`

Occurrences: 18

Context: ...ttentionCache from .requests import RequestState, RequestStatus   class Scheduler(ABC):     """     Abstract base...

[View in documentation](scheduler.py_docs.md)

### `Scheduler`

Occurrences: 4

Context: ...quests import RequestState, RequestStatus   class Scheduler(ABC):     """     Abstract base class for schedul...

[View in documentation](scheduler.py_docs.md)

### `__init__`

Occurrences: 3

Context: ...oritizing and batching requests.     """      def __init__(self, cache: PagedAttentionCache, retain_cache_on...

[View in documentation](scheduler.py_docs.md)

### `_add_to_scheduled_requests`

Occurrences: 4

Context: ...    continue              @traced             def _add_to_scheduled_requests(state: RequestState):                 scheduled_r...

[View in documentation](scheduler.py_docs.md)

### `_allocate_blocks_if_needed`

Occurrences: 3

Context: ...f.waiting_requests         )      @traced     def _allocate_blocks_if_needed(self, state: RequestState, len_next_tokens: int) ...

[View in documentation](scheduler.py_docs.md)

### `_prepare_request_for_processing`

Occurrences: 3

Context: ...     @traced(span_name="prepare_request")     def _prepare_request_for_processing(         self, state: RequestState, token_budget:...

[View in documentation](scheduler.py_docs.md)

### `_remove_from_waiting_requests`

Occurrences: 4

Context: ... request_len              @traced             def _remove_from_waiting_requests(state: RequestState):                 req_id = st...

[View in documentation](scheduler.py_docs.md)

### `active`

Occurrences: 3

Context: ...ist[int]:         """Gets generated tokens for an active request."""         if request_id in self.active_...

[View in documentation](scheduler.py_docs.md)

### `active_requests`

Occurrences: 15

Context: ...tain_cache_on_finish: bool = False):         self.active_requests: dict[str, RequestState] = {}         self.waitin...

[View in documentation](scheduler.py_docs.md)

### `add_waiting_request`

Occurrences: 1

Context: ..._to_cancel: set[str] = set()      @traced     def add_waiting_request(self, state: RequestState):         """Adds a req...

[View in documentation](scheduler.py_docs.md)

### `allocate_blocks`

Occurrences: 1

Context: ...lock_size) + 1             allocated = self.cache.allocate_blocks(blocks_needed, state.request_id)             if a...

[View in documentation](scheduler.py_docs.md)

### `allocated_blocks`

Occurrences: 5

Context: ... XXX: check for indexing error?             state.allocated_blocks = old_state.allocated_blocks             state.po...

[View in documentation](scheduler.py_docs.md)

### `attach_tracer`

Occurrences: 3

Context: ...ctions import deque  from ...utils.metrics import attach_tracer, traced from .cache import PagedAttentionCache fr...

[View in documentation](scheduler.py_docs.md)

### `block_size`

Occurrences: 2

Context: ...  occupancy = state.allocated_blocks * self.cache.block_size - current_len         if occupancy < len_next_tok...

[View in documentation](scheduler.py_docs.md)

### `blocks_needed`

Occurrences: 2

Context: ...okens or state.allocated_blocks == 0:             blocks_needed = ((len_next_tokens - occupancy + 1) // self.cach...

[View in documentation](scheduler.py_docs.md)

### `clear_cancelled_requests`

Occurrences: 1

Context: ...ts_to_cancel.add(request_id)      @traced     def clear_cancelled_requests(self):         """Remove all cancelled requests f...

[View in documentation](scheduler.py_docs.md)

### `collections`

Occurrences: 1

Context: ...hreading from abc import ABC, abstractmethod from collections import deque  from ...utils.metrics import attach...

[View in documentation](scheduler.py_docs.md)

### `current_len`

Occurrences: 3

Context: ...ough blocks to cover the requested length         current_len = state.current_len()         occupancy = state.a...

[View in documentation](scheduler.py_docs.md)

### `deque`

Occurrences: 5

Context: ...mport ABC, abstractmethod from collections import deque  from ...utils.metrics import attach_tracer, trac...

[View in documentation](scheduler.py_docs.md)

### `evict_from_cache`

Occurrences: 2

Context: ...ced     def finish_request(self, request_id: str, evict_from_cache: bool = True):         """Completes processing of...

[View in documentation](scheduler.py_docs.md)

### `finish_request`

Occurrences: 1

Context: ...r len(self.waiting_requests)      @traced     def finish_request(self, request_id: str, evict_from_cache: bool = T...

[View in documentation](scheduler.py_docs.md)

### `free_blocks`

Occurrences: 2

Context: ...      if evict_from_cache:             self.cache.free_blocks(request_id)             if request_id in self.act...

[View in documentation](scheduler.py_docs.md)

### `full_prompt_ids`

Occurrences: 1

Context: ...state.prompt_ids = state.prompt_ids[len(old_state.full_prompt_ids) :]  # XXX: check for indexing error?            ...

[View in documentation](scheduler.py_docs.md)

### `get_active_request_static_outputs`

Occurrences: 1

Context: ....active_requests[request_id]      @traced     def get_active_request_static_outputs(self, request_id: str) -> list[int]:         """G...

[View in documentation](scheduler.py_docs.md)

### `get_num_free_blocks`

Occurrences: 1

Context: ... request             num_free_blocks = self.cache.get_num_free_blocks()             outside_safety_margin = num_free_bl...

[View in documentation](scheduler.py_docs.md)

### `has_pending_requests`

Occurrences: 1

Context: ... processed in this batch."""      @traced     def has_pending_requests(self) -> bool:         """Checks if there are req...

[View in documentation](scheduler.py_docs.md)

### `len_next_tokens`

Occurrences: 3

Context: ...ocate_blocks_if_needed(self, state: RequestState, len_next_tokens: int) -> bool:         """Allocate additional cac...

[View in documentation](scheduler.py_docs.md)

### `num_blocks`

Occurrences: 1

Context: ... safety_margins = self.safety_margin * self.cache.num_blocks          for state in candidates:             # I...

[View in documentation](scheduler.py_docs.md)

### `num_free_blocks`

Occurrences: 2

Context: ...requests or the first prefill request             num_free_blocks = self.cache.get_num_free_blocks()             ou...

[View in documentation](scheduler.py_docs.md)

### `old_state`

Occurrences: 4

Context: ...e.request_id in self.active_requests:             old_state = self.active_requests.pop(state.request_id)     ...

[View in documentation](scheduler.py_docs.md)

### `outside_safety_margin`

Occurrences: 2

Context: ...ks = self.cache.get_num_free_blocks()             outside_safety_margin = num_free_blocks < safety_margins             if...

[View in documentation](scheduler.py_docs.md)

### `position_offset`

Occurrences: 2

Context: ...ks = old_state.allocated_blocks             state.position_offset = old_state.position_offset         self.waiting_...

[View in documentation](scheduler.py_docs.md)

### `prefill_first`

Occurrences: 1

Context: ...DULER_MAPPING = {     "fifo": FIFOScheduler,     "prefill_first": PrefillFirstScheduler, } ...

[View in documentation](scheduler.py_docs.md)

### `prepare_request`

Occurrences: 1

Context: ...cated         return True      @traced(span_name="prepare_request")     def _prepare_request_for_processing(       ...

[View in documentation](scheduler.py_docs.md)

### `priority_states`

Occurrences: 6

Context: ...token_budget: int) -> list[RequestState]:         priority_states: list[RequestState] = []         second_priority_...

[View in documentation](scheduler.py_docs.md)

### `prompt_ids`

Occurrences: 9

Context: ..._requests.pop(state.request_id)             state.prompt_ids = state.prompt_ids[len(old_state.full_prompt_ids)...

[View in documentation](scheduler.py_docs.md)

### `remaining_prompt_ids`

Occurrences: 4

Context: ...."""         request_tokens = (             state.remaining_prompt_ids if state.status == RequestStatus.SPLIT_PENDING_RE...

[View in documentation](scheduler.py_docs.md)

### `req_id`

Occurrences: 18

Context: ...d waiting requests to second priority         for req_id in self.waiting_requests_order:             secon...

[View in documentation](scheduler.py_docs.md)

### `request_id`

Occurrences: 32

Context: ...         if self.retain_cache_on_finish and state.request_id in self.active_requests:             old_state = ...

[View in documentation](scheduler.py_docs.md)

### `request_ids_to_remove_from_waiting`

Occurrences: 11

Context: ...    self, state: RequestState, token_budget: int, request_ids_to_remove_from_waiting: set[str]     ):         """Prepares a request fo...

[View in documentation](scheduler.py_docs.md)

### `request_is_cancelled`

Occurrences: 1

Context: ...._requests_to_cancel = set()      @traced     def request_is_cancelled(self, request_id: str) -> bool:         """Checks...

[View in documentation](scheduler.py_docs.md)

### `request_len`

Occurrences: 4

Context: ..., request_ids_to_remove_from_waiting)             request_len = len(state.prompt_ids)             if not self._...

[View in documentation](scheduler.py_docs.md)

### `request_tokens`

Occurrences: 4

Context: ...t for processing in the current batch."""         request_tokens = (             state.remaining_prompt_ids if sta...

[View in documentation](scheduler.py_docs.md)

### `retain_cache_on_finish`

Occurrences: 6

Context: ...   def __init__(self, cache: PagedAttentionCache, retain_cache_on_finish: bool = False):         self.active_requests: dic...

[View in documentation](scheduler.py_docs.md)

### `safety_margin`

Occurrences: 5

Context: ...ntionCache, retain_cache_on_finish: bool = False, safety_margin: float = 0.2):         """Initializes the FIFO sc...

[View in documentation](scheduler.py_docs.md)

### `safety_margins`

Occurrences: 2

Context: ...equest_ids_to_remove_from_waiting = set()         safety_margins = self.safety_margin * self.cache.num_blocks     ...

[View in documentation](scheduler.py_docs.md)

### `schedule_batch`

Occurrences: 3

Context: ...nd(state.request_id)      @abstractmethod     def schedule_batch(self, token_budget: int) -> list[RequestState]:  ...

[View in documentation](scheduler.py_docs.md)

### `scheduled_requests`

Occurrences: 7

Context: ..._priority_states: list[RequestState] = []         scheduled_requests = []          for state in self.active_requests.v...

[View in documentation](scheduler.py_docs.md)

### `second_priority_states`

Occurrences: 8

Context: ... priority_states: list[RequestState] = []         second_priority_states: list[RequestState] = []         scheduled_reques...

[View in documentation](scheduler.py_docs.md)

### `set_request_cancellation`

Occurrences: 1

Context: ...ic_outputs         return []      @traced     def set_request_cancellation(self, request_id: str):         """Marks a reques...

[View in documentation](scheduler.py_docs.md)

### `span_name`

Occurrences: 1

Context: ...cks += allocated         return True      @traced(span_name="prepare_request")     def _prepare_request_for_p...

[View in documentation](scheduler.py_docs.md)

### `static_outputs`

Occurrences: 1

Context: ...          return self.active_requests[request_id].static_outputs         return []      @traced     def set_reques...

[View in documentation](scheduler.py_docs.md)

### `threading`

Occurrences: 2

Context: ...sions and # limitations under the License. import threading from abc import ABC, abstractmethod from collecti...

[View in documentation](scheduler.py_docs.md)

### `token_budget`

Occurrences: 14

Context: ...     @abstractmethod     def schedule_batch(self, token_budget: int) -> list[RequestState]:         """Schedules...

[View in documentation](scheduler.py_docs.md)

### `waiting`

Occurrences: 5

Context: ...e of     requests from when they are added to the waiting queue to when they are scheduled for processing. ...

[View in documentation](scheduler.py_docs.md)

### `waiting_requests`

Occurrences: 12

Context: ...quests: dict[str, RequestState] = {}         self.waiting_requests: dict[str, RequestState] = {}         self.waitin...

[View in documentation](scheduler.py_docs.md)

### `waiting_requests_order`

Occurrences: 10

Context: ...quests: dict[str, RequestState] = {}         self.waiting_requests_order: deque[str] = deque()         self.cache = cache ...

[View in documentation](scheduler.py_docs.md)

### `when`

Occurrences: 8

Context: ...edulers manage the lifecycle of     requests from when they are added to the waiting queue to when they ...

[View in documentation](scheduler.py_docs.md)

