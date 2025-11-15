# Keywords: requests.py

**File**: `src/transformers/generation/continuous_batching/requests.py`
**Keywords extracted**: 68

---

## Keyword Index

### `ContinuousBatchingLogger`

Occurrences: 1

Context: ...ging and progress bar logger = logging.getLogger("ContinuousBatchingLogger")   def get_device_and_memory_breakdown() -> tupl...

[View in documentation](requests.py_docs.md)

### `Enum`

Occurrences: 2

Context: ...aclasses import dataclass, field from enum import Enum from typing import Optional  import torch  from ....

[View in documentation](requests.py_docs.md)

### `GenerationOutput`

Occurrences: 3

Context: ...inished"     FAILED = "failed"   @dataclass class GenerationOutput:     """Tracks the output of a generation request...

[View in documentation](requests.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 The HuggingFace Inc. team # # Licensed under the Apache License, ...

[View in documentation](requests.py_docs.md)

### `Optional`

Occurrences: 7

Context: ...s, field from enum import Enum from typing import Optional  import torch  from ...utils import is_torch_xpu_...

[View in documentation](requests.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rch.device("mps")         # MPS memory reporting (PyTorch 2.0+)         total_memory = torch.mps.driver_all...

[View in documentation](requests.py_docs.md)

### `RequestState`

Occurrences: 2

Context: ...atus == RequestStatus.FINISHED   @dataclass class RequestState:     """Tracks the state of a generation request ...

[View in documentation](requests.py_docs.md)

### `RequestStatus`

Occurrences: 14

Context: ...memory, reserved_memory, allocated_memory   class RequestStatus(Enum):     """Status of a generation request thro...

[View in documentation](requests.py_docs.md)

### `__repr__`

Occurrences: 1

Context: ...        return True         return False      def __repr__(self):         msg = [             f"request_id={...

[View in documentation](requests.py_docs.md)

### `allocated_blocks`

Occurrences: 4

Context: ...utputs (list[int]): The generated tokens.         allocated_blocks (int): The number of blocks allocated to the requ...

[View in documentation](requests.py_docs.md)

### `allocated_memory`

Occurrences: 5

Context: ...mory = torch.cuda.memory_reserved(device)         allocated_memory = torch.cuda.memory_allocated(device)     elif is...

[View in documentation](requests.py_docs.md)

### `class`

Occurrences: 3

Context: ...total_memory, reserved_memory, allocated_memory   class RequestStatus(Enum):     """Status of a generatio...

[View in documentation](requests.py_docs.md)

### `created_time`

Occurrences: 6

Context: ...equestStatus): The status of the request.         created_time (float): The time the request was created.     ""...

[View in documentation](requests.py_docs.md)

### `current_len`

Occurrences: 1

Context: ...{start_time = } {end_time = }"         )      def current_len(self) -> int:         """Get the current length o...

[View in documentation](requests.py_docs.md)

### `dataclass`

Occurrences: 3

Context: ... the License. import time from dataclasses import dataclass, field from enum import Enum from typing import O...

[View in documentation](requests.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...# limitations under the License. import time from dataclasses import dataclass, field from enum import Enum fro...

[View in documentation](requests.py_docs.md)

### `decode_len`

Occurrences: 2

Context: ...  prefill_len = len(self.full_prompt_ids)         decode_len = self.generated_len()         start_time = self....

[View in documentation](requests.py_docs.md)

### `default_factory`

Occurrences: 7

Context: ...request_id: str     prompt_ids: list[int] = field(default_factory=list)     generated_tokens: list[int] = field(def...

[View in documentation](requests.py_docs.md)

### `driver_allocated_memory`

Occurrences: 1

Context: ...g (PyTorch 2.0+)         total_memory = torch.mps.driver_allocated_memory()         allocated_memory = total_memory - torch...

[View in documentation](requests.py_docs.md)

### `empty_cache`

Occurrences: 2

Context: ... device = torch.device("cuda")         torch.cuda.empty_cache()         torch.cuda.synchronize()         total_...

[View in documentation](requests.py_docs.md)

### `end_time`

Occurrences: 2

Context: ...me = self.lifespan[0] - self.created_time         end_time = self.lifespan[1] - self.created_time         lo...

[View in documentation](requests.py_docs.md)

### `enum`

Occurrences: 1

Context: ...ime from dataclasses import dataclass, field from enum import Enum from typing import Optional  import t...

[View in documentation](requests.py_docs.md)

### `eos_token_id`

Occurrences: 4

Context: ...maximum number of new tokens to generate.         eos_token_id (int): The ID of the end-of-sequence token.      ...

[View in documentation](requests.py_docs.md)

### `full_prompt_ids`

Occurrences: 5

Context: ... (str): The ID of the generation request.         full_prompt_ids (list[int] | None): The tokens IDs of the full pr...

[View in documentation](requests.py_docs.md)

### `full_prompt_length`

Occurrences: 1

Context: ..."kv_length={self.position_offset}",             f"full_prompt_length={len(self.full_prompt_ids)}",             f"alloc...

[View in documentation](requests.py_docs.md)

### `generated_len`

Occurrences: 4

Context: ...n(self.full_prompt_ids)         decode_len = self.generated_len()         start_time = self.lifespan[0] - self.cr...

[View in documentation](requests.py_docs.md)

### `generated_tokens`

Occurrences: 4

Context: ...list[int]): The IDs of the prompt tokens.         generated_tokens (list[int]): The generated tokens.         logpro...

[View in documentation](requests.py_docs.md)

### `get_device_and_memory_breakdown`

Occurrences: 1

Context: ...gging.getLogger("ContinuousBatchingLogger")   def get_device_and_memory_breakdown() -> tuple[torch.device, int, int, int]:     if t...

[View in documentation](requests.py_docs.md)

### `get_device_properties`

Occurrences: 2

Context: ...a.synchronize()         total_memory = torch.cuda.get_device_properties(device).total_memory         reserved_memory = to...

[View in documentation](requests.py_docs.md)

### `is_available`

Occurrences: 2

Context: ...e[torch.device, int, int, int]:     if torch.cuda.is_available():         device = torch.device("cuda")         ...

[View in documentation](requests.py_docs.md)

### `is_built`

Occurrences: 1

Context: ...ackends.mps.is_available() and torch.backends.mps.is_built():         device = torch.device("mps")         #...

[View in documentation](requests.py_docs.md)

### `is_eos`

Occurrences: 3

Context: ...tatus.DECODING:             return False          is_eos = token_id == self.eos_token_id and self.eos_toke...

[View in documentation](requests.py_docs.md)

### `is_finished`

Occurrences: 1

Context: ...float = field(default_factory=time.time)      def is_finished(self) -> bool:         return self.status == Requ...

[View in documentation](requests.py_docs.md)

### `is_max_len`

Occurrences: 3

Context: ....eos_token_id and self.eos_token_id != -1         is_max_len = self.generated_len() >= self.max_new_tokens    ...

[View in documentation](requests.py_docs.md)

### `is_torch_xpu_available`

Occurrences: 2

Context: ...port Optional  import torch  from ...utils import is_torch_xpu_available from ...utils.logging import logging from ...util...

[View in documentation](requests.py_docs.md)

### `kv_length`

Occurrences: 1

Context: ...={len(self.remaining_prompt_ids)}",             f"kv_length={self.position_offset}",             f"full_promp...

[View in documentation](requests.py_docs.md)

### `log_end_of_request`

Occurrences: 2

Context: ... (self.lifespan[0], time.time())             self.log_end_of_request()         self._status = value      def log_end_o...

[View in documentation](requests.py_docs.md)

### `logging`

Occurrences: 4

Context: ...utils import is_torch_xpu_available from ...utils.logging import logging from ...utils.metrics import trace...

[View in documentation](requests.py_docs.md)

### `max_new_tokens`

Occurrences: 3

Context: ...ING_REMAINDER, DECODING, FINISHED, FAILED         max_new_tokens (int): The maximum number of new tokens to genera...

[View in documentation](requests.py_docs.md)

### `memory_allocated`

Occurrences: 2

Context: ...ved(device)         allocated_memory = torch.cuda.memory_allocated(device)     elif is_torch_xpu_available():       ...

[View in documentation](requests.py_docs.md)

### `memory_reserved`

Occurrences: 2

Context: ...total_memory         reserved_memory = torch.cuda.memory_reserved(device)         allocated_memory = torch.cuda.mem...

[View in documentation](requests.py_docs.md)

### `out_tokens`

Occurrences: 1

Context: ...          f"status={self._status}",             f"out_tokens={self.generated_len()}",             f"query_leng...

[View in documentation](requests.py_docs.md)

### `position_ids`

Occurrences: 2

Context: ...t (int): The current position in the sequence for position_ids.         status (RequestStatus): The status of th...

[View in documentation](requests.py_docs.md)

### `position_offset`

Occurrences: 4

Context: ...umber of blocks allocated to the request.         position_offset (int): The current position in the sequence for p...

[View in documentation](requests.py_docs.md)

### `prefill_len`

Occurrences: 2

Context: ... value      def log_end_of_request(self):         prefill_len = len(self.full_prompt_ids)         decode_len = ...

[View in documentation](requests.py_docs.md)

### `prefilling_split`

Occurrences: 1

Context: ...PREFILLING = "prefilling"     PREFILLING_SPLIT = "prefilling_split"     SPLIT_PENDING_REMAINDER = "split_pending_rem...

[View in documentation](requests.py_docs.md)

### `prompt_ids`

Occurrences: 6

Context: ... (str): The ID of the generation request.         prompt_ids (list[int]): The IDs of the prompt tokens.       ...

[View in documentation](requests.py_docs.md)

### `query_length`

Occurrences: 1

Context: ...out_tokens={self.generated_len()}",             f"query_length={len(self.prompt_ids)}",             f"remaining_...

[View in documentation](requests.py_docs.md)

### `recommended_max_memory`

Occurrences: 1

Context: ...      allocated_memory = total_memory - torch.mps.recommended_max_memory()         reserved_memory = 0  # MPS does not tra...

[View in documentation](requests.py_docs.md)

### `remaining_prompt_ids`

Occurrences: 3

Context: ...The tokens IDs currently being processed.         remaining_prompt_ids (list[int]): The tokens IDs remaining to be proce...

[View in documentation](requests.py_docs.md)

### `remaining_tokens`

Occurrences: 1

Context: ...ery_length={len(self.prompt_ids)}",             f"remaining_tokens={len(self.remaining_prompt_ids)}",             f"...

[View in documentation](requests.py_docs.md)

### `request_id`

Occurrences: 9

Context: ...of a generation request.      Attributes:         request_id (str): The ID of the generation request.         ...

[View in documentation](requests.py_docs.md)

### `reserved_memory`

Occurrences: 5

Context: ...et_device_properties(device).total_memory         reserved_memory = torch.cuda.memory_reserved(device)         allo...

[View in documentation](requests.py_docs.md)

### `split_pending_remainder`

Occurrences: 1

Context: ..."prefilling_split"     SPLIT_PENDING_REMAINDER = "split_pending_remainder"     DECODING = "decoding"     FINISHED = "finish...

[View in documentation](requests.py_docs.md)

### `start_time`

Occurrences: 2

Context: ...        decode_len = self.generated_len()         start_time = self.lifespan[0] - self.created_time         en...

[View in documentation](requests.py_docs.md)

### `static_outputs`

Occurrences: 6

Context: ...ing to be processed (for split requests).         static_outputs (list[int]): The generated tokens.         alloca...

[View in documentation](requests.py_docs.md)

### `status`

Occurrences: 14

Context: ...t. When None, the request was successful.         status (RequestStatus): The status of the request.      ...

[View in documentation](requests.py_docs.md)

### `time`

Occurrences: 13

Context: ...sions and # limitations under the License. import time from dataclasses import dataclass, field from enu...

[View in documentation](requests.py_docs.md)

### `to_generation_output`

Occurrences: 1

Context: ...tState(\n\t" + ",\n\t".join(msg) + "\n)"      def to_generation_output(self):         """Convert the request state to a ...

[View in documentation](requests.py_docs.md)

### `token_id`

Occurrences: 4

Context: ...t out     @traced     def update_with_token(self, token_id: int) -> bool:         """Update the request with...

[View in documentation](requests.py_docs.md)

### `torch`

Occurrences: 21

Context: ...m import Enum from typing import Optional  import torch  from ...utils import is_torch_xpu_available from...

[View in documentation](requests.py_docs.md)

### `total_memory`

Occurrences: 8

Context: ..._cache()         torch.cuda.synchronize()         total_memory = torch.cuda.get_device_properties(device).total_...

[View in documentation](requests.py_docs.md)

### `traced`

Occurrences: 2

Context: ...gging import logging from ...utils.metrics import traced   # We centralize the logger here to coordinate b...

[View in documentation](requests.py_docs.md)

### `typing`

Occurrences: 1

Context: ...mport dataclass, field from enum import Enum from typing import Optional  import torch  from ...utils impo...

[View in documentation](requests.py_docs.md)

### `update_with_token`

Occurrences: 1

Context: ...s one token off, check it out     @traced     def update_with_token(self, token_id: int) -> bool:         """Update t...

[View in documentation](requests.py_docs.md)

