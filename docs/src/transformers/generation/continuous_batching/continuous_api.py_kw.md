# Keyword Map for `src/transformers/generation/continuous_batching/continuous_api.py`

## File Path and Links

- **Original File**: `../../src/transformers/generation/continuous_batching/continuous_api.py`
- **Documentation**: [`continuous_api.py_docs.md`](./continuous_api.py_docs.md)
- **Parent Folder**: `src/transformers/generation/continuous_batching`

## Keywords

This file contains 92 identified keywords and concepts:


### .

- **`...configuration_utils`**: Python module import: ...configuration_utils
  - [View in documentation](./continuous_api.py_docs.md#...configuration_utils)
- **`...generation.configuration_utils`**: Python module import: ...generation.configuration_utils
  - [View in documentation](./continuous_api.py_docs.md#...generation.configuration_utils)
- **`...generation.logits_process`**: Python module import: ...generation.logits_process
  - [View in documentation](./continuous_api.py_docs.md#...generation.logits_process)
- **`...integrations.flash_paged`**: Python module import: ...integrations.flash_paged
  - [View in documentation](./continuous_api.py_docs.md#...integrations.flash_paged)
- **`...integrations.hub_kernels`**: Python module import: ...integrations.hub_kernels
  - [View in documentation](./continuous_api.py_docs.md#...integrations.hub_kernels)
- **`...modeling_utils`**: Python module import: ...modeling_utils
  - [View in documentation](./continuous_api.py_docs.md#...modeling_utils)
- **`...utils.logging`**: Python module import: ...utils.logging
  - [View in documentation](./continuous_api.py_docs.md#...utils.logging)
- **`...utils.metrics`**: Python module import: ...utils.metrics
  - [View in documentation](./continuous_api.py_docs.md#...utils.metrics)
- **`.cache`**: Python module import: .cache
  - [View in documentation](./continuous_api.py_docs.md#.cache)
- **`.requests`**: Python module import: .requests
  - [View in documentation](./continuous_api.py_docs.md#.requests)
- **`.scheduler`**: Python module import: .scheduler
  - [View in documentation](./continuous_api.py_docs.md#.scheduler)

### _

- **`__init__`**: Python function: __init__
  - [View in documentation](./continuous_api.py_docs.md#__init__)
- **`__iter__`**: Python function: __iter__
  - [View in documentation](./continuous_api.py_docs.md#__iter__)
- **`__repr__`**: Python function: __repr__
  - [View in documentation](./continuous_api.py_docs.md#__repr__)
- **`_build_tensors`**: Python function: _build_tensors
  - [View in documentation](./continuous_api.py_docs.md#_build_tensors)
- **`_forward_process_and_sample`**: Python function: _forward_process_and_sample
  - [View in documentation](./continuous_api.py_docs.md#_forward_process_and_sample)
- **`_generation_step`**: Python function: _generation_step
  - [View in documentation](./continuous_api.py_docs.md#_generation_step)
- **`_get_new_requests`**: Python function: _get_new_requests
  - [View in documentation](./continuous_api.py_docs.md#_get_new_requests)
- **`_handle_critical_error`**: Python function: _handle_critical_error
  - [View in documentation](./continuous_api.py_docs.md#_handle_critical_error)
- **`_handle_request_error`**: Python function: _handle_request_error
  - [View in documentation](./continuous_api.py_docs.md#_handle_request_error)
- **`_inner_generation_loop`**: Python function: _inner_generation_loop
  - [View in documentation](./continuous_api.py_docs.md#_inner_generation_loop)
- **`_maybe_send_output`**: Python function: _maybe_send_output
  - [View in documentation](./continuous_api.py_docs.md#_maybe_send_output)
- **`_model_forward`**: Python function: _model_forward
  - [View in documentation](./continuous_api.py_docs.md#_model_forward)
- **`_process_logit`**: Python function: _process_logit
  - [View in documentation](./continuous_api.py_docs.md#_process_logit)
- **`_run_generation_loop`**: Python function: _run_generation_loop
  - [View in documentation](./continuous_api.py_docs.md#_run_generation_loop)
- **`_sample`**: Python function: _sample
  - [View in documentation](./continuous_api.py_docs.md#_sample)
- **`_sync`**: Python function: _sync
  - [View in documentation](./continuous_api.py_docs.md#_sync)

### A

- **`add_request`**: Python function: add_request
  - [View in documentation](./continuous_api.py_docs.md#add_request)
- **`add_requests`**: Python function: add_requests
  - [View in documentation](./continuous_api.py_docs.md#add_requests)
- **`ALL_ATTENTION_FUNCTIONS`**: Python module import: ALL_ATTENTION_FUNCTIONS
  - [View in documentation](./continuous_api.py_docs.md#all_attention_functions)
- **`attn_mask_is_needed`**: Python function: attn_mask_is_needed
  - [View in documentation](./continuous_api.py_docs.md#attn_mask_is_needed)

### B

- **`build_attention_mask`**: Python function: build_attention_mask
  - [View in documentation](./continuous_api.py_docs.md#build_attention_mask)

### C

- **`cancel_request`**: Python function: cancel_request
  - [View in documentation](./continuous_api.py_docs.md#cancel_request)
- **`ceil`**: Python module import: ceil
  - [View in documentation](./continuous_api.py_docs.md#ceil)
- **`class`**: Python class: class
  - [View in documentation](./continuous_api.py_docs.md#class)
- **`collections.abc`**: Python module import: collections.abc
  - [View in documentation](./continuous_api.py_docs.md#collections.abc)
- **`ContinuousBatchingManager`**: Python class: ContinuousBatchingManager
  - [View in documentation](./continuous_api.py_docs.md#continuousbatchingmanager)
- **`ContinuousBatchProcessor`**: Python class: ContinuousBatchProcessor
  - [View in documentation](./continuous_api.py_docs.md#continuousbatchprocessor)
- **`ContinuousBatchProcessorMetrics`**: Python module import: ContinuousBatchProcessorMetrics
  - [View in documentation](./continuous_api.py_docs.md#continuousbatchprocessormetrics)
- **`ContinuousMixin`**: Python class: ContinuousMixin
  - [View in documentation](./continuous_api.py_docs.md#continuousmixin)
- **`count`**: Python module import: count
  - [View in documentation](./continuous_api.py_docs.md#count)

### D

- **`dataclass`**: Python module import: dataclass
  - [View in documentation](./continuous_api.py_docs.md#dataclass)
- **`dataclasses`**: Python module import: dataclasses
  - [View in documentation](./continuous_api.py_docs.md#dataclasses)

### E

- **`evict_request_from_cache`**: Python function: evict_request_from_cache
  - [View in documentation](./continuous_api.py_docs.md#evict_request_from_cache)

### F

- **`fail_all_requests`**: Python function: fail_all_requests
  - [View in documentation](./continuous_api.py_docs.md#fail_all_requests)
- **`for`**: Python class: for
  - [View in documentation](./continuous_api.py_docs.md#for)
- **`from`**: Python class: from
  - [View in documentation](./continuous_api.py_docs.md#from)
- **`functools`**: Python module import: functools
  - [View in documentation](./continuous_api.py_docs.md#functools)

### G

- **`generate_batch`**: Python function: generate_batch
  - [View in documentation](./continuous_api.py_docs.md#generate_batch)
- **`GenerationConfig`**: Python module import: GenerationConfig
  - [View in documentation](./continuous_api.py_docs.md#generationconfig)
- **`GenerationOutput`**: Python module import: GenerationOutput
  - [View in documentation](./continuous_api.py_docs.md#generationoutput)
- **`Generator`**: Python module import: Generator
  - [View in documentation](./continuous_api.py_docs.md#generator)
- **`get_model_kwargs`**: Python function: get_model_kwargs
  - [View in documentation](./continuous_api.py_docs.md#get_model_kwargs)
- **`get_result`**: Python function: get_result
  - [View in documentation](./continuous_api.py_docs.md#get_result)

### H

- **`handle_batch_error`**: Python function: handle_batch_error
  - [View in documentation](./continuous_api.py_docs.md#handle_batch_error)
- **`has_pending_requests`**: Python function: has_pending_requests
  - [View in documentation](./continuous_api.py_docs.md#has_pending_requests)

### I

- **`init_continuous_batching`**: Python function: init_continuous_batching
  - [View in documentation](./continuous_api.py_docs.md#init_continuous_batching)
- **`is_running`**: Python function: is_running
  - [View in documentation](./continuous_api.py_docs.md#is_running)
- **`itertools`**: Python module import: itertools
  - [View in documentation](./continuous_api.py_docs.md#itertools)

### J

- **`join`**: Python function: join
  - [View in documentation](./continuous_api.py_docs.md#join)

### L

- **`load_and_register_attn_kernel`**: Python module import: load_and_register_attn_kernel
  - [View in documentation](./continuous_api.py_docs.md#load_and_register_attn_kernel)
- **`logging`**: Python module import: logging
  - [View in documentation](./continuous_api.py_docs.md#logging)
- **`logging_redirect_tqdm`**: Python module import: logging_redirect_tqdm
  - [View in documentation](./continuous_api.py_docs.md#logging_redirect_tqdm)
- **`LogitsProcessor`**: Python module import: LogitsProcessor
  - [View in documentation](./continuous_api.py_docs.md#logitsprocessor)

### M

- **`math`**: Python module import: math
  - [View in documentation](./continuous_api.py_docs.md#math)

### N

- **`nn`**: Python module import: nn
  - [View in documentation](./continuous_api.py_docs.md#nn)

### O

- **`Optional`**: Python module import: Optional
  - [View in documentation](./continuous_api.py_docs.md#optional)

### P

- **`pad_by_intervals`**: Python function: pad_by_intervals
  - [View in documentation](./continuous_api.py_docs.md#pad_by_intervals)
- **`paged_attention_forward`**: Python module import: paged_attention_forward
  - [View in documentation](./continuous_api.py_docs.md#paged_attention_forward)
- **`PagedAttentionCache`**: Python module import: PagedAttentionCache
  - [View in documentation](./continuous_api.py_docs.md#pagedattentioncache)
- **`partial`**: Python module import: partial
  - [View in documentation](./continuous_api.py_docs.md#partial)
- **`perf_counter`**: Python module import: perf_counter
  - [View in documentation](./continuous_api.py_docs.md#perf_counter)
- **`prepare_next_batch`**: Python function: prepare_next_batch
  - [View in documentation](./continuous_api.py_docs.md#prepare_next_batch)
- **`PretrainedConfig`**: Python module import: PretrainedConfig
  - [View in documentation](./continuous_api.py_docs.md#pretrainedconfig)
- **`provides`**: Python class: provides
  - [View in documentation](./continuous_api.py_docs.md#provides)

### Q

- **`queue`**: Python module import: queue
  - [View in documentation](./continuous_api.py_docs.md#queue)

### R

- **`request_id_iter`**: Python function: request_id_iter
  - [View in documentation](./continuous_api.py_docs.md#request_id_iter)
- **`reset_static_tensors`**: Python function: reset_static_tensors
  - [View in documentation](./continuous_api.py_docs.md#reset_static_tensors)

### S

- **`SCHEDULER_MAPPING`**: Python module import: SCHEDULER_MAPPING
  - [View in documentation](./continuous_api.py_docs.md#scheduler_mapping)
- **`setup_static_tensors`**: Python function: setup_static_tensors
  - [View in documentation](./continuous_api.py_docs.md#setup_static_tensors)
- **`start`**: Python function: start
  - [View in documentation](./continuous_api.py_docs.md#start)
- **`stop`**: Python function: stop
  - [View in documentation](./continuous_api.py_docs.md#stop)

### T

- **`threading`**: Python module import: threading
  - [View in documentation](./continuous_api.py_docs.md#threading)
- **`time`**: Python module import: time
  - [View in documentation](./continuous_api.py_docs.md#time)
- **`TODO`**: Action item: is there another way to avoid this? It has a very 
  - [View in documentation](./continuous_api.py_docs.md#todo)
- **`torch`**: Python module import: torch
  - [View in documentation](./continuous_api.py_docs.md#torch)
- **`tqdm`**: Python module import: tqdm
  - [View in documentation](./continuous_api.py_docs.md#tqdm)
- **`tqdm.contrib.logging`**: Python module import: tqdm.contrib.logging
  - [View in documentation](./continuous_api.py_docs.md#tqdm.contrib.logging)
- **`typing`**: Python module import: typing
  - [View in documentation](./continuous_api.py_docs.md#typing)

### U

- **`update_batch`**: Python function: update_batch
  - [View in documentation](./continuous_api.py_docs.md#update_batch)
- **`URL`**: Referenced URL: http://www.apache.org/licenses/LICENSE-2.0
  - [View in documentation](./continuous_api.py_docs.md#url)

### W

- **`warmup`**: Python function: warmup
  - [View in documentation](./continuous_api.py_docs.md#warmup)


## File Type Keywords

- **Extension**: `.py`
- **Category**: Python Source Code
- **Location**: `src/transformers/generation/continuous_batching`

## Keyword → Section Map

Links to relevant sections in the documentation:

- [File Metadata](./continuous_api.py_docs.md#file-metadata)
- [Original Source](./continuous_api.py_docs.md#original-source)
- [High-Level Overview](./continuous_api.py_docs.md#high-level-overview)
- [Detailed Walkthrough](./continuous_api.py_docs.md#detailed-walkthrough)
- [Design & Architecture](./continuous_api.py_docs.md#design--architecture)
- [Performance & Complexity](./continuous_api.py_docs.md#performance--complexity)
- [Security & Safety](./continuous_api.py_docs.md#security--safety-considerations)
- [Testing & Usage](./continuous_api.py_docs.md#testing--usage-notes)

---

*This keyword index was automatically generated as part of a comprehensive repository documentation system.*
