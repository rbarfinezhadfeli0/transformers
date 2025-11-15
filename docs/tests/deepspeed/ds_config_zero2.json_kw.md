# Keywords: ds_config_zero2.json

**File**: `tests/deepspeed/ds_config_zero2.json`
**Keywords extracted**: 23

---

## Keyword Index

### `allgather_bucket_size`

Occurrences: 1

Context: ...},         "allgather_partitions": true,         "allgather_bucket_size": 2e8,         "overlap_comm": true,         "red...

[View in documentation](ds_config_zero2.json_docs.md)

### `allgather_partitions`

Occurrences: 1

Context: ...           "pin_memory": true         },         "allgather_partitions": true,         "allgather_bucket_size": 2e8,    ...

[View in documentation](ds_config_zero2.json_docs.md)

### `contiguous_gradients`

Occurrences: 1

Context: ...true,         "reduce_bucket_size": 2e8,         "contiguous_gradients": true     },      "gradient_accumulation_steps":...

[View in documentation](ds_config_zero2.json_docs.md)

### `gradient_accumulation_steps`

Occurrences: 1

Context: ...        "contiguous_gradients": true     },      "gradient_accumulation_steps": "auto",     "gradient_clipping": "auto",     "s...

[View in documentation](ds_config_zero2.json_docs.md)

### `gradient_clipping`

Occurrences: 1

Context: ...      "gradient_accumulation_steps": "auto",     "gradient_clipping": "auto",     "steps_per_print": 2000,     "train...

[View in documentation](ds_config_zero2.json_docs.md)

### `initial_scale_power`

Occurrences: 1

Context: ...": 0,         "loss_scale_window": 1000,         "initial_scale_power": 16,         "hysteresis": 2,         "min_loss_...

[View in documentation](ds_config_zero2.json_docs.md)

### `loss_scale`

Occurrences: 1

Context: ...    "fp16": {         "enabled": "auto",         "loss_scale": 0,         "loss_scale_window": 1000,         "...

[View in documentation](ds_config_zero2.json_docs.md)

### `loss_scale_window`

Occurrences: 1

Context: ...abled": "auto",         "loss_scale": 0,         "loss_scale_window": 1000,         "initial_scale_power": 16,       ...

[View in documentation](ds_config_zero2.json_docs.md)

### `min_loss_scale`

Occurrences: 1

Context: ...ale_power": 16,         "hysteresis": 2,         "min_loss_scale": 1     },      "bf16": {         "enabled": "aut...

[View in documentation](ds_config_zero2.json_docs.md)

### `offload_optimizer`

Occurrences: 1

Context: ...ero_optimization": {         "stage": 2,         "offload_optimizer": {             "device": "cpu",             "pin...

[View in documentation](ds_config_zero2.json_docs.md)

### `overlap_comm`

Occurrences: 1

Context: ...e,         "allgather_bucket_size": 2e8,         "overlap_comm": true,         "reduce_scatter": true,         "...

[View in documentation](ds_config_zero2.json_docs.md)

### `pin_memory`

Occurrences: 1

Context: ...zer": {             "device": "cpu",             "pin_memory": true         },         "allgather_partitions":...

[View in documentation](ds_config_zero2.json_docs.md)

### `reduce_bucket_size`

Occurrences: 1

Context: ...": true,         "reduce_scatter": true,         "reduce_bucket_size": 2e8,         "contiguous_gradients": true     }...

[View in documentation](ds_config_zero2.json_docs.md)

### `reduce_scatter`

Occurrences: 1

Context: ...ize": 2e8,         "overlap_comm": true,         "reduce_scatter": true,         "reduce_bucket_size": 2e8,       ...

[View in documentation](ds_config_zero2.json_docs.md)

### `steps_per_print`

Occurrences: 1

Context: ...s": "auto",     "gradient_clipping": "auto",     "steps_per_print": 2000,     "train_batch_size": "auto",     "trai...

[View in documentation](ds_config_zero2.json_docs.md)

### `train_batch_size`

Occurrences: 1

Context: ...pping": "auto",     "steps_per_print": 2000,     "train_batch_size": "auto",     "train_micro_batch_size_per_gpu": "...

[View in documentation](ds_config_zero2.json_docs.md)

### `train_micro_batch_size_per_gpu`

Occurrences: 1

Context: ...rint": 2000,     "train_batch_size": "auto",     "train_micro_batch_size_per_gpu": "auto",     "wall_clock_breakdown": false } ...

[View in documentation](ds_config_zero2.json_docs.md)

### `wall_clock_breakdown`

Occurrences: 1

Context: ...   "train_micro_batch_size_per_gpu": "auto",     "wall_clock_breakdown": false } ...

[View in documentation](ds_config_zero2.json_docs.md)

### `warmup_max_lr`

Occurrences: 1

Context: ...            "warmup_min_lr": "auto",             "warmup_max_lr": "auto",             "warmup_num_steps": "auto" ...

[View in documentation](ds_config_zero2.json_docs.md)

### `warmup_min_lr`

Occurrences: 1

Context: ...pe": "WarmupLR",         "params": {             "warmup_min_lr": "auto",             "warmup_max_lr": "auto",   ...

[View in documentation](ds_config_zero2.json_docs.md)

### `warmup_num_steps`

Occurrences: 1

Context: ...            "warmup_max_lr": "auto",             "warmup_num_steps": "auto"         }     },      "zero_optimization...

[View in documentation](ds_config_zero2.json_docs.md)

### `weight_decay`

Occurrences: 1

Context: ...: "auto",             "eps": "auto",             "weight_decay": "auto"         }     },      "scheduler": {    ...

[View in documentation](ds_config_zero2.json_docs.md)

### `zero_optimization`

Occurrences: 1

Context: ..."warmup_num_steps": "auto"         }     },      "zero_optimization": {         "stage": 2,         "offload_optimize...

[View in documentation](ds_config_zero2.json_docs.md)

