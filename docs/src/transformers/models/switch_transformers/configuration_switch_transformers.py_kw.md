# Keywords: configuration_switch_transformers.py

**File**: `src/transformers/models/switch_transformers/configuration_switch_transformers.py`
**Keywords extracted**: 54

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2022, Google and HuggingFace Inc. # # Licensed under the Apache License, Versi...

[View in documentation](configuration_switch_transformers.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ...figuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logging   logger = logging.g...

[View in documentation](configuration_switch_transformers.py_docs.md)

### `SwitchTransformer`

Occurrences: 1

Context: ...lts to 8):             Number of experts for each SwitchTransformer layer.         router_bias (`bool`, *optional*, d...

[View in documentation](configuration_switch_transformers.py_docs.md)

### `SwitchTransformers`

Occurrences: 4

Context: ...nsformersModel`]. It is used to     instantiate a SwitchTransformers model according to the specified arguments, defin...

[View in documentation](configuration_switch_transformers.py_docs.md)

### `SwitchTransformersBlock`

Occurrences: 1

Context: ...e of the intermediate feed forward layer in each `SwitchTransformersBlock`.         expert_capacity (`int`, *optional*, def...

[View in documentation](configuration_switch_transformers.py_docs.md)

### `SwitchTransformersConfig`

Occurrences: 2

Context: ...g   logger = logging.get_logger(__name__)   class SwitchTransformersConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_switch_transformers.py_docs.md)

### `SwitchTransformersModel`

Occurrences: 2

Context: ...iguration class to store the configuration of a [`SwitchTransformersModel`]. It is used to     instantiate a SwitchTransfor...

[View in documentation](configuration_switch_transformers.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...oat32", "float16", "bfloat16"]:             raise ValueError(f"`router_dtype` must be one of 'float32', 'float...

[View in documentation](configuration_switch_transformers.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...ads", "num_hidden_layers": "num_layers"}      def __init__(         self,         vocab_size=32128,         ...

[View in documentation](configuration_switch_transformers.py_docs.md)

### `add_router_probs`

Occurrences: 4

Context: ...riginal SwitchTransformers uses `"relu"`.         add_router_probs (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_switch_transformers.py_docs.md)

### `attribute_map`

Occurrences: 1

Context: ..._to_ignore_at_inference = ["past_key_values"]     attribute_map = {"hidden_size": "d_model", "num_attention_heads...

[View in documentation](configuration_switch_transformers.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...itch Transformers model configuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logg...

[View in documentation](configuration_switch_transformers.py_docs.md)

### `d_ff`

Occurrences: 4

Context: ...al to `d_model //             num_heads`.         d_ff (`int`, *optional*, defaults to 2048):           ...

[View in documentation](configuration_switch_transformers.py_docs.md)

### `d_kv`

Occurrences: 5

Context: ... the encoder layers and the pooler layer.         d_kv (`int`, *optional*, defaults to 64):             ...

[View in documentation](configuration_switch_transformers.py_docs.md)

### `d_model`

Occurrences: 6

Context: ...when calling [`SwitchTransformersModel`].         d_model (`int`, *optional*, defaults to 768):            ...

[View in documentation](configuration_switch_transformers.py_docs.md)

### `decoder_sparse_step`

Occurrences: 2

Context: ...f.num_sparse_decoder_layers > 0:             self.decoder_sparse_step = self.num_decoder_layers // self.num_sparse_deco...

[View in documentation](configuration_switch_transformers.py_docs.md)

### `dense_act_fn`

Occurrences: 4

Context: ... for initialization             testing).         dense_act_fn (`string`, *optional*, defaults to `"relu"`):    ...

[View in documentation](configuration_switch_transformers.py_docs.md)

### `dropout_rate`

Occurrences: 4

Context: ...nger sequences for the bucket separation.         dropout_rate (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_switch_transformers.py_docs.md)

### `encoder_sparse_step`

Occurrences: 2

Context: ...f.num_sparse_encoder_layers > 0:             self.encoder_sparse_step = self.num_layers // self.num_sparse_encoder_laye...

[View in documentation](configuration_switch_transformers.py_docs.md)

### `eos_token_id`

Occurrences: 3

Context: ...  use_cache=True,         pad_token_id=0,         eos_token_id=1,         **kwargs,     ):         self.vocab_si...

[View in documentation](configuration_switch_transformers.py_docs.md)

### `expert_capacity`

Occurrences: 4

Context: ... layer in each `SwitchTransformersBlock`.         expert_capacity (`int`, *optional*, defaults to 64):             ...

[View in documentation](configuration_switch_transformers.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g from ...utils import logging   logger = logging.get_logger(__name__)   class SwitchTransformersConfig(PreTra...

[View in documentation](configuration_switch_transformers.py_docs.md)

### `hidden_size`

Occurrences: 1

Context: ...rence = ["past_key_values"]     attribute_map = {"hidden_size": "d_model", "num_attention_heads": "num_heads", ...

[View in documentation](configuration_switch_transformers.py_docs.md)

### `initializer_factor`

Occurrences: 4

Context: ...  The aux loss factor for the total loss.         initializer_factor (`float`, *optional*, defaults to 1.0):          ...

[View in documentation](configuration_switch_transformers.py_docs.md)

### `inputs_ids`

Occurrences: 1

Context: ...okens that can be             represented by the `inputs_ids` passed when calling [`SwitchTransformersModel`]....

[View in documentation](configuration_switch_transformers.py_docs.md)

### `is_encoder_decoder`

Occurrences: 3

Context: ..._factor=1.0,         dense_act_fn="relu",         is_encoder_decoder=True,         add_router_probs=False,         use...

[View in documentation](configuration_switch_transformers.py_docs.md)

### `keys_to_ignore_at_inference`

Occurrences: 1

Context: ...  """      model_type = "switch_transformers"     keys_to_ignore_at_inference = ["past_key_values"]     attribute_map = {"hidde...

[View in documentation](configuration_switch_transformers.py_docs.md)

### `layer_norm_eps`

Occurrences: 1

Context: ...        The ratio for all dropout layers.         layer_norm_eps (`float`, *optional*, defaults to 1e-6):         ...

[View in documentation](configuration_switch_transformers.py_docs.md)

### `layer_norm_epsilon`

Occurrences: 3

Context: ...x_distance=128,         dropout_rate=0.1,         layer_norm_epsilon=1e-6,         router_z_loss_coef=0.001,         r...

[View in documentation](configuration_switch_transformers.py_docs.md)

### `logging`

Occurrences: 2

Context: ...tils import PreTrainedConfig from ...utils import logging   logger = logging.get_logger(__name__)   class S...

[View in documentation](configuration_switch_transformers.py_docs.md)

### `model_type`

Occurrences: 1

Context: ...attentions (not used by all models).     """      model_type = "switch_transformers"     keys_to_ignore_at_inf...

[View in documentation](configuration_switch_transformers.py_docs.md)

### `num_attention_heads`

Occurrences: 1

Context: ...]     attribute_map = {"hidden_size": "d_model", "num_attention_heads": "num_heads", "num_hidden_layers": "num_layers"}...

[View in documentation](configuration_switch_transformers.py_docs.md)

### `num_decoder_layers`

Occurrences: 7

Context: ... layers in the Transformer encoder layer.         num_decoder_layers (`int`, *optional*, defaults to 12):             ...

[View in documentation](configuration_switch_transformers.py_docs.md)

### `num_experts`

Occurrences: 4

Context: ...tention layer in the Transformer encoder.         num_experts (`int`, *optional*, defaults to 8):             N...

[View in documentation](configuration_switch_transformers.py_docs.md)

### `num_heads`

Occurrences: 6

Context: ...`d_kv` has to be equal to `d_model //             num_heads`.         d_ff (`int`, *optional*, defaults to 20...

[View in documentation](configuration_switch_transformers.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...: "d_model", "num_attention_heads": "num_heads", "num_hidden_layers": "num_layers"}      def __init__(         self, ...

[View in documentation](configuration_switch_transformers.py_docs.md)

### `num_layers`

Occurrences: 9

Context: ...e like a regular             Transformer.         num_layers (`int`, *optional*, defaults to 12):             ...

[View in documentation](configuration_switch_transformers.py_docs.md)

### `num_sparse_decoder_layers`

Occurrences: 6

Context: ...he same value as `num_layers` if not set.         num_sparse_decoder_layers (`int`, *optional*, defaults to 3):             N...

[View in documentation](configuration_switch_transformers.py_docs.md)

### `num_sparse_encoder_layers`

Occurrences: 6

Context: ... layers in the Transformer encoder layer.         num_sparse_encoder_layers (`int`, *optional*, defaults to 3):             N...

[View in documentation](configuration_switch_transformers.py_docs.md)

### `pad_token_id`

Occurrences: 3

Context: ...uter_probs=False,         use_cache=True,         pad_token_id=0,         eos_token_id=1,         **kwargs,     ...

[View in documentation](configuration_switch_transformers.py_docs.md)

### `past_key_values`

Occurrences: 1

Context: ...transformers"     keys_to_ignore_at_inference = ["past_key_values"]     attribute_map = {"hidden_size": "d_model", ...

[View in documentation](configuration_switch_transformers.py_docs.md)

### `relative_attention_max_distance`

Occurrences: 4

Context: ... buckets to use for each attention layer.         relative_attention_max_distance (`int`, *optional*, defaults to 128):            ...

[View in documentation](configuration_switch_transformers.py_docs.md)

### `relative_attention_num_buckets`

Occurrences: 4

Context: ...er to ignore padding tokens when routing.         relative_attention_num_buckets (`int`, *optional*, defaults to 32):             ...

[View in documentation](configuration_switch_transformers.py_docs.md)

### `router_aux_loss_coef`

Occurrences: 4

Context: ...    The z loss factor for the total loss.         router_aux_loss_coef (`float`, *optional*, defaults to 0.001):        ...

[View in documentation](configuration_switch_transformers.py_docs.md)

### `router_bias`

Occurrences: 4

Context: ...experts for each SwitchTransformer layer.         router_bias (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_switch_transformers.py_docs.md)

### `router_dtype`

Occurrences: 7

Context: ...    Amount of noise to add to the router.         router_dtype (`str`, *optional*, default to `"float32"`):     ...

[View in documentation](configuration_switch_transformers.py_docs.md)

### `router_ignore_padding_tokens`

Occurrences: 4

Context: ...ttps://huggingface.co/papers/2101.03961).         router_ignore_padding_tokens (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_switch_transformers.py_docs.md)

### `router_jitter_noise`

Occurrences: 4

Context: ...     Whether to add a bias to the router.         router_jitter_noise (`float`, *optional*, defaults to 0.01):         ...

[View in documentation](configuration_switch_transformers.py_docs.md)

### `router_z_loss_coef`

Occurrences: 4

Context: ...n used by the layer normalization layers.         router_z_loss_coef (`float`, *optional*, defaults to 0.001):        ...

[View in documentation](configuration_switch_transformers.py_docs.md)

### `switch_transformers`

Occurrences: 1

Context: ...t used by all models).     """      model_type = "switch_transformers"     keys_to_ignore_at_inference = ["past_key_val...

[View in documentation](configuration_switch_transformers.py_docs.md)

### `use_cache`

Occurrences: 4

Context: ...ilities to compute router auxiliary loss.         use_cache (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_switch_transformers.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...g`] for more information.      Arguments:         vocab_size (`int`, *optional*, defaults to 32128):          ...

[View in documentation](configuration_switch_transformers.py_docs.md)

