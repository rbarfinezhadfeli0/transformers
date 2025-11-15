# Keywords: cache_manager.py

**File**: `src/transformers/generation/continuous_batching/cache_manager.py`
**Keywords extracted**: 44

---

## Keyword Index

### `CacheAllocator`

Occurrences: 4

Context: ...rt Optional  from .requests import logger   class CacheAllocator(ABC):     """Abstract base class for cache manage...

[View in documentation](cache_manager.py_docs.md)

### `FullAttentionCacheAllocator`

Occurrences: 1

Context: ...uence length for the given request_id."""   class FullAttentionCacheAllocator(CacheAllocator):     """Cache manager for a group...

[View in documentation](cache_manager.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](cache_manager.py_docs.md)

### `Optional`

Occurrences: 4

Context: ...rt deque from math import ceil from typing import Optional  from .requests import logger   class CacheAlloca...

[View in documentation](cache_manager.py_docs.md)

### `SlidingAttentionCacheAllocator`

Occurrences: 1

Context: ...       return "full_attention", seqlens_k   class SlidingAttentionCacheAllocator(CacheAllocator):     """Cache manager for sliding...

[View in documentation](cache_manager.py_docs.md)

### `ValueError`

Occurrences: 6

Context: ...        if block_table is None:             raise ValueError(f"No block table found for request {request_id}")...

[View in documentation](cache_manager.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...for a group of full attention layers."""      def __init__(self, index: int, block_size: int) -> None:      ...

[View in documentation](cache_manager.py_docs.md)

### `actual_n_blocks`

Occurrences: 4

Context: ...+ n_blocks, self._max_blocks_per_request)         actual_n_blocks = after_allocation - already_allocated         # ...

[View in documentation](cache_manager.py_docs.md)

### `after_allocation`

Occurrences: 2

Context: ...mpute actual number of blocks to allocate         after_allocation = min(already_allocated + n_blocks, self._max_blo...

[View in documentation](cache_manager.py_docs.md)

### `allocate_blocks`

Occurrences: 3

Context: ...cated to the request      @abstractmethod     def allocate_blocks(self, n_blocks: int, request_id: str, free_blocks...

[View in documentation](cache_manager.py_docs.md)

### `already_allocated`

Occurrences: 4

Context: ...y at the max number of blocks per request         already_allocated = len(self._block_table[request_id])         if a...

[View in documentation](cache_manager.py_docs.md)

### `block_ids`

Occurrences: 1

Context: ...le: dict[str, list[int]]  # request_id -> list of block_ids allocated to the request      @abstractmethod    ...

[View in documentation](cache_manager.py_docs.md)

### `block_idx`

Occurrences: 10

Context: ...in range(past_length + query_length):             block_idx = i // self.block_size             block_offset =...

[View in documentation](cache_manager.py_docs.md)

### `block_offset`

Occurrences: 8

Context: ...     block_idx = i // self.block_size             block_offset = i % self.block_size             physical_index ...

[View in documentation](cache_manager.py_docs.md)

### `block_physical_index`

Occurrences: 2

Context: ...gth #     for block_idx in block_table: #         block_physical_index = block_idx * self.block_size #         pages_use...

[View in documentation](cache_manager.py_docs.md)

### `block_size`

Occurrences: 23

Context: ...on layers."""      def __init__(self, index: int, block_size: int) -> None:         """Initializes the cache m...

[View in documentation](cache_manager.py_docs.md)

### `block_table`

Occurrences: 16

Context: ...st and raise an error if it doesn't exist         block_table = self._block_table.get(request_id)         if bl...

[View in documentation](cache_manager.py_docs.md)

### `blocks_to_free`

Occurrences: 2

Context: ...  if request_id in self._block_table:             blocks_to_free = self._block_table.pop(request_id)             f...

[View in documentation](cache_manager.py_docs.md)

### `cache_length`

Occurrences: 5

Context: ...ow else past_length % self.sliding_window         cache_length = min(past_length, self.sliding_window - 1)      ...

[View in documentation](cache_manager.py_docs.md)

### `ceil`

Occurrences: 2

Context: ...od from collections import deque from math import ceil from typing import Optional  from .requests impor...

[View in documentation](cache_manager.py_docs.md)

### `collections`

Occurrences: 1

Context: ...License. from abc import ABC, abstractmethod from collections import deque from math import ceil from typing im...

[View in documentation](cache_manager.py_docs.md)

### `deque`

Occurrences: 5

Context: ...mport ABC, abstractmethod from collections import deque from math import ceil from typing import Optional...

[View in documentation](cache_manager.py_docs.md)

### `free_blocks`

Occurrences: 10

Context: ...cate_blocks(self, n_blocks: int, request_id: str, free_blocks: deque[int]) -> Optional[int]:         """Allocat...

[View in documentation](cache_manager.py_docs.md)

### `full_attention`

Occurrences: 1

Context: ...ns_k = past_length + query_length         return "full_attention", seqlens_k   class SlidingAttentionCacheAllocato...

[View in documentation](cache_manager.py_docs.md)

### `get_read_indices`

Occurrences: 4

Context: ...t_id}"             )      @abstractmethod     def get_read_indices(self, request_id: str, past_length: int, query_le...

[View in documentation](cache_manager.py_docs.md)

### `get_seqlens_k`

Occurrences: 3

Context: ...the cache tensor."""      @abstractmethod     def get_seqlens_k(self, request_id: str, past_length: int, query_le...

[View in documentation](cache_manager.py_docs.md)

### `get_write_indices`

Occurrences: 3

Context: ...the cache tensor."""      @abstractmethod     def get_write_indices(self, request_id: str, past_length: int, query_le...

[View in documentation](cache_manager.py_docs.md)

### `logger`

Occurrences: 2

Context: ...rom typing import Optional  from .requests import logger   class CacheAllocator(ABC):     """Abstract base...

[View in documentation](cache_manager.py_docs.md)

### `math`

Occurrences: 1

Context: ...abstractmethod from collections import deque from math import ceil from typing import Optional  from .re...

[View in documentation](cache_manager.py_docs.md)

### `n_blocks`

Occurrences: 8

Context: ...    @abstractmethod     def allocate_blocks(self, n_blocks: int, request_id: str, free_blocks: deque[int]) -...

[View in documentation](cache_manager.py_docs.md)

### `n_left`

Occurrences: 4

Context: ...hysical indices #     physical_indices = [] #     n_left = past_length #     for block_idx in block_table:...

[View in documentation](cache_manager.py_docs.md)

### `padding_length`

Occurrences: 3

Context: ... = min(query_length, self.sliding_window)         padding_length = query_length - cache_length         # Compute t...

[View in documentation](cache_manager.py_docs.md)

### `pages_used`

Occurrences: 3

Context: ...cal_index = block_idx * self.block_size #         pages_used = min(self.block_size, n_left) #         physical...

[View in documentation](cache_manager.py_docs.md)

### `past_length`

Occurrences: 21

Context: ...d     def get_read_indices(self, request_id: str, past_length: int, query_length: int) -> list[int]:         ""...

[View in documentation](cache_manager.py_docs.md)

### `physical_index`

Occurrences: 8

Context: ...   block_offset = i % self.block_size             physical_index = block_table[block_idx] * self.block_size + bloc...

[View in documentation](cache_manager.py_docs.md)

### `physical_indices`

Occurrences: 17

Context: ...")         # Compute the physical indices         physical_indices = []         for i in range(past_length + query_l...

[View in documentation](cache_manager.py_docs.md)

### `query_length`

Occurrences: 16

Context: ..._indices(self, request_id: str, past_length: int, query_length: int) -> list[int]:         """Returns the physic...

[View in documentation](cache_manager.py_docs.md)

### `request_id`

Occurrences: 49

Context: ...ex: int     _block_table: dict[str, list[int]]  # request_id -> list of block_ids allocated to the request    ...

[View in documentation](cache_manager.py_docs.md)

### `seqlens_k`

Occurrences: 4

Context: ...uence length for the given request_id."""         seqlens_k = past_length + query_length         return "full...

[View in documentation](cache_manager.py_docs.md)

### `sliding_attention`

Occurrences: 1

Context: ..._length, self.sliding_window - 1)         return "sliding_attention", seqlens_k   # TODO: test the impact of this # d...

[View in documentation](cache_manager.py_docs.md)

### `sliding_window`

Occurrences: 14

Context: ...  def __init__(self, index: int, block_size: int, sliding_window: int) -> None:         """Initializes the cache m...

[View in documentation](cache_manager.py_docs.md)

### `start_index`

Occurrences: 6

Context: ...uest_id}")         # Apply sliding window         start_index = 0 if past_length < self.sliding_window else pas...

[View in documentation](cache_manager.py_docs.md)

### `typing`

Occurrences: 1

Context: ...llections import deque from math import ceil from typing import Optional  from .requests import logger   c...

[View in documentation](cache_manager.py_docs.md)

