# Keywords: configuration_gptsan_japanese.py

**File**: `src/transformers/models/deprecated/gptsan_japanese/configuration_gptsan_japanese.py`
**Keywords extracted**: 47

---

## Keyword Index

### `GPTSanJapaneseConfig`

Occurrences: 2

Context: ...g   logger = logging.get_logger(__name__)   class GPTSanJapaneseConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_gptsan_japanese.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2023, HuggingFace Inc. # # Licensed under the Apache License, Versi...

[View in documentation](configuration_gptsan_japanese.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ...iguration"""  from ....configuration_utils import PreTrainedConfig from ....utils import logging   logger = logging....

[View in documentation](configuration_gptsan_japanese.py_docs.md)

### `SwitchTransformer`

Occurrences: 1

Context: ...ts to 16):             Number of experts for each SwitchTransformer layer.         expert_capacity (`int`, *optional*...

[View in documentation](configuration_gptsan_japanese.py_docs.md)

### `SwitchTransformersBlock`

Occurrences: 1

Context: ...e of the intermediate feed forward layer in each `SwitchTransformersBlock`.         d_ext (`int`, *optional*, defaults to 4...

[View in documentation](configuration_gptsan_japanese.py_docs.md)

### `__init__`

Occurrences: 2

Context: ..."num_hidden_layers": "num_layers",     }      def __init__(         self,         vocab_size=36000,         ...

[View in documentation](configuration_gptsan_japanese.py_docs.md)

### `attribute_map`

Occurrences: 1

Context: ...nference = [         "past_key_values",     ]     attribute_map = {         "hidden_size": "d_model",         "nu...

[View in documentation](configuration_gptsan_japanese.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ..."GPTSAN-japanese model configuration"""  from ....configuration_utils import PreTrainedConfig from ....utils import log...

[View in documentation](configuration_gptsan_japanese.py_docs.md)

### `d_ext`

Occurrences: 4

Context: ... layer in each `SwitchTransformersBlock`.         d_ext (`int`, *optional*, defaults to 4096):           ...

[View in documentation](configuration_gptsan_japanese.py_docs.md)

### `d_ff`

Occurrences: 4

Context: ... the encoder layers and the pooler layer.         d_ff (`int`, *optional*, defaults to 8192):           ...

[View in documentation](configuration_gptsan_japanese.py_docs.md)

### `d_model`

Occurrences: 5

Context: ... be used with. Defaults set this to 1280.         d_model (`int`, *optional*, defaults to 1024):           ...

[View in documentation](configuration_gptsan_japanese.py_docs.md)

### `d_spout`

Occurrences: 4

Context: ... feed forward layer in each Extra-layers.         d_spout (`int`, *optional*, defaults to 128):            ...

[View in documentation](configuration_gptsan_japanese.py_docs.md)

### `dropout_rate`

Occurrences: 4

Context: ...e like a regular             Transformer.         dropout_rate (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_gptsan_japanese.py_docs.md)

### `eos_token_id`

Occurrences: 3

Context: ...ken_id=35998,         pad_token_id=35995,         eos_token_id=35999,         **kwargs,     ):         self.voca...

[View in documentation](configuration_gptsan_japanese.py_docs.md)

### `expert_capacity`

Occurrences: 4

Context: ...experts for each SwitchTransformer layer.         expert_capacity (`int`, *optional*, defaults to 128):            ...

[View in documentation](configuration_gptsan_japanese.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ... from ....utils import logging   logger = logging.get_logger(__name__)   class GPTSanJapaneseConfig(PreTrained...

[View in documentation](configuration_gptsan_japanese.py_docs.md)

### `hidden_size`

Occurrences: 1

Context: ...key_values",     ]     attribute_map = {         "hidden_size": "d_model",         "num_attention_heads": "num_...

[View in documentation](configuration_gptsan_japanese.py_docs.md)

### `hidden_states`

Occurrences: 1

Context: ...t to return the hidden states of all layers. See `hidden_states` under returned tensors for             more deta...

[View in documentation](configuration_gptsan_japanese.py_docs.md)

### `initializer_factor`

Occurrences: 4

Context: ...tentions tensors of all attention layers.         initializer_factor (`float`, *optional*, defaults to 0.002):        ...

[View in documentation](configuration_gptsan_japanese.py_docs.md)

### `inputs_ids`

Occurrences: 1

Context: ...okens that can be represented             by the `inputs_ids` passed when calling [`GPTSanJapaneseModel`].    ...

[View in documentation](configuration_gptsan_japanese.py_docs.md)

### `keys_to_ignore_at_inference`

Occurrences: 1

Context: ...)     """      model_type = "gptsan-japanese"     keys_to_ignore_at_inference = [         "past_key_values",     ]     attribut...

[View in documentation](configuration_gptsan_japanese.py_docs.md)

### `layer_norm_eps`

Occurrences: 1

Context: ...        The ratio for all dropout layers.         layer_norm_eps (`float`, *optional*, defaults to 1e-5):         ...

[View in documentation](configuration_gptsan_japanese.py_docs.md)

### `layer_norm_epsilon`

Occurrences: 3

Context: ...t_capacity=128,         dropout_rate=0.0,         layer_norm_epsilon=1e-5,         router_bias=False,         router_j...

[View in documentation](configuration_gptsan_japanese.py_docs.md)

### `logging`

Occurrences: 2

Context: ...ils import PreTrainedConfig from ....utils import logging   logger = logging.get_logger(__name__)   class G...

[View in documentation](configuration_gptsan_japanese.py_docs.md)

### `max_position_embeddings`

Occurrences: 4

Context: ...sed when calling [`GPTSanJapaneseModel`].         max_position_embeddings (`int`, *optional*, defaults to 1280):           ...

[View in documentation](configuration_gptsan_japanese.py_docs.md)

### `model_type`

Occurrences: 1

Context: ... attentions (not used by all models)     """      model_type = "gptsan-japanese"     keys_to_ignore_at_inferen...

[View in documentation](configuration_gptsan_japanese.py_docs.md)

### `num_attention_heads`

Occurrences: 1

Context: ...ap = {         "hidden_size": "d_model",         "num_attention_heads": "num_heads",         "num_hidden_layers": "num_...

[View in documentation](configuration_gptsan_japanese.py_docs.md)

### `num_experts`

Occurrences: 4

Context: ...tention layer in the Transformer encoder.         num_experts (`int`, *optional*, defaults to 16):             ...

[View in documentation](configuration_gptsan_japanese.py_docs.md)

### `num_ext_layers`

Occurrences: 5

Context: ...f layers in the Switch Transformer layer.         num_ext_layers (`int`, *optional*, defaults to 0):             N...

[View in documentation](configuration_gptsan_japanese.py_docs.md)

### `num_heads`

Occurrences: 5

Context: ...    Number of layers in the Extra-layers.         num_heads (`int`, *optional*, defaults to 16):             ...

[View in documentation](configuration_gptsan_japanese.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...     "num_attention_heads": "num_heads",         "num_hidden_layers": "num_layers",     }      def __init__(         ...

[View in documentation](configuration_gptsan_japanese.py_docs.md)

### `num_layers`

Occurrences: 2

Context: ...eads": "num_heads",         "num_hidden_layers": "num_layers",     }      def __init__(         self,         ...

[View in documentation](configuration_gptsan_japanese.py_docs.md)

### `num_switch_layers`

Occurrences: 5

Context: ...:             Size of the `spout` vector.         num_switch_layers (`int`, *optional*, defaults to 10):             ...

[View in documentation](configuration_gptsan_japanese.py_docs.md)

### `output_attentions`

Occurrences: 4

Context: ...rned tensors for             more detail.         output_attentions (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_gptsan_japanese.py_docs.md)

### `output_hidden_states`

Occurrences: 4

Context: ...er to ignore padding tokens when routing.         output_hidden_states (`bool`, *optional*, default to `False`):        ...

[View in documentation](configuration_gptsan_japanese.py_docs.md)

### `output_router_logits`

Occurrences: 4

Context: ...tor for initializing all weight matrices.         output_router_logits (`bool`, *optional*, default to `False`):        ...

[View in documentation](configuration_gptsan_japanese.py_docs.md)

### `pad_token_id`

Occurrences: 3

Context: ...e=True,         separator_token_id=35998,         pad_token_id=35995,         eos_token_id=35999,         **kwar...

[View in documentation](configuration_gptsan_japanese.py_docs.md)

### `past_key_values`

Occurrences: 1

Context: ...ese"     keys_to_ignore_at_inference = [         "past_key_values",     ]     attribute_map = {         "hidden_siz...

[View in documentation](configuration_gptsan_japanese.py_docs.md)

### `router_bias`

Occurrences: 4

Context: ...n used by the layer normalization layers.         router_bias (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_gptsan_japanese.py_docs.md)

### `router_dtype`

Occurrences: 4

Context: ...sually 1e-2)             during training.         router_dtype (`str`, *optional*, default to `"float32"`):     ...

[View in documentation](configuration_gptsan_japanese.py_docs.md)

### `router_ignore_padding_tokens`

Occurrences: 4

Context: ...ttps://huggingface.co/papers/2101.03961).         router_ignore_padding_tokens (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_gptsan_japanese.py_docs.md)

### `router_jitter_noise`

Occurrences: 4

Context: ...     Whether to add a bias to the router.         router_jitter_noise (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_gptsan_japanese.py_docs.md)

### `separator_token_id`

Occurrences: 3

Context: ...ter_logits=False,         use_cache=True,         separator_token_id=35998,         pad_token_id=35995,         eos_to...

[View in documentation](configuration_gptsan_japanese.py_docs.md)

### `use_cache`

Occurrences: 4

Context: ... return the router logits of all experts.         use_cache (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_gptsan_japanese.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...g`] for more information.      Arguments:         vocab_size (`int`, *optional*, defaults to 36000):          ...

[View in documentation](configuration_gptsan_japanese.py_docs.md)

