# Keywords: generation.yaml

**File**: `benchmark/config/generation.yaml`
**Keywords extracted**: 18

---

## Keyword Index

### `batch_size`

Occurrences: 1

Context: ...   fullgraph: true  scenario:   input_shapes:     batch_size: 1     sequence_length: 7   generate_kwargs:     ...

[View in documentation](generation.yaml_docs.md)

### `cache_implementation`

Occurrences: 1

Context: ...weights: true   model: meta-llama/Llama-2-7b-hf   cache_implementation: static   torch_compile: true   dtype: float16   ...

[View in documentation](generation.yaml_docs.md)

### `device_ids`

Occurrences: 1

Context: ...isolation_action: warn  backend:   device: cuda   device_ids: 0   no_weights: true   model: meta-llama/Llama-2...

[View in documentation](generation.yaml_docs.md)

### `device_isolation`

Occurrences: 1

Context: ...torch_generate  launcher:   start_method: spawn   device_isolation: true   device_isolation_action: warn  backend:  ...

[View in documentation](generation.yaml_docs.md)

### `device_isolation_action`

Occurrences: 1

Context: ...   start_method: spawn   device_isolation: true   device_isolation_action: warn  backend:   device: cuda   device_ids: 0   ...

[View in documentation](generation.yaml_docs.md)

### `do_sample`

Occurrences: 1

Context: ...  max_new_tokens: 128     min_new_tokens: 128     do_sample: false   memory: true   latency: true   iteration...

[View in documentation](generation.yaml_docs.md)

### `env_set`

Occurrences: 1

Context: ...irectory to the run directory     chdir: true     env_set:       # set environment variable OVERRIDE_BENCHM...

[View in documentation](generation.yaml_docs.md)

### `generate_kwargs`

Occurrences: 1

Context: ...hapes:     batch_size: 1     sequence_length: 7   generate_kwargs:     max_new_tokens: 128     min_new_tokens: 128 ...

[View in documentation](generation.yaml_docs.md)

### `input_shapes`

Occurrences: 1

Context: ... reduce-overhead     fullgraph: true  scenario:   input_shapes:     batch_size: 1     sequence_length: 7   gener...

[View in documentation](generation.yaml_docs.md)

### `max_new_tokens`

Occurrences: 1

Context: ...: 1     sequence_length: 7   generate_kwargs:     max_new_tokens: 128     min_new_tokens: 128     do_sample: false...

[View in documentation](generation.yaml_docs.md)

### `min_new_tokens`

Occurrences: 1

Context: ... 7   generate_kwargs:     max_new_tokens: 128     min_new_tokens: 128     do_sample: false   memory: true   latenc...

[View in documentation](generation.yaml_docs.md)

### `no_weights`

Occurrences: 1

Context: ...: warn  backend:   device: cuda   device_ids: 0   no_weights: true   model: meta-llama/Llama-2-7b-hf   cache_i...

[View in documentation](generation.yaml_docs.md)

### `override_dirname`

Occurrences: 1

Context: ... sweep:     dir: multirun     subdir: ${hydra.job.override_dirname}...

[View in documentation](generation.yaml_docs.md)

### `pytorch_generate`

Occurrences: 1

Context: ...h   - _self_ # for hydra 1.1 compatibility  name: pytorch_generate  launcher:   start_method: spawn   device_isolati...

[View in documentation](generation.yaml_docs.md)

### `sequence_length`

Occurrences: 1

Context: ...  scenario:   input_shapes:     batch_size: 1     sequence_length: 7   generate_kwargs:     max_new_tokens: 128    ...

[View in documentation](generation.yaml_docs.md)

### `start_method`

Occurrences: 1

Context: ...ompatibility  name: pytorch_generate  launcher:   start_method: spawn   device_isolation: true   device_isolatio...

[View in documentation](generation.yaml_docs.md)

### `torch_compile`

Occurrences: 1

Context: ...ma/Llama-2-7b-hf   cache_implementation: static   torch_compile: true   dtype: float16   torch_compile_config:   ...

[View in documentation](generation.yaml_docs.md)

### `torch_compile_config`

Occurrences: 1

Context: ...: static   torch_compile: true   dtype: float16   torch_compile_config:     backend: inductor     mode: reduce-overhead ...

[View in documentation](generation.yaml_docs.md)

