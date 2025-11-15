# Keywords: configuration_udop.py

**File**: `src/transformers/models/udop/configuration_udop.py`
**Keywords extracted**: 46

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2024 HuggingFace Inc. # # Licensed under the Apache License, Versi...

[View in documentation](configuration_udop.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ...figuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logging   logger = logging.g...

[View in documentation](configuration_udop.py_docs.md)

### `TypeError`

Occurrences: 1

Context: ...ance(relative_bias_args, list):             raise TypeError("`relative_bias_args` should be a list of diction...

[View in documentation](configuration_udop.py_docs.md)

### `UdopBlock`

Occurrences: 1

Context: ...e of the intermediate feed forward layer in each `UdopBlock`.         num_layers (`int`, *optional*, defaults...

[View in documentation](configuration_udop.py_docs.md)

### `UdopConfig`

Occurrences: 2

Context: ...g   logger = logging.get_logger(__name__)   class UdopConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_udop.py_docs.md)

### `UdopForConditionalGeneration`

Occurrences: 2

Context: ...iguration class to store the configuration of a [`UdopForConditionalGeneration`]. It is used to     instantiate a UDOP model acc...

[View in documentation](configuration_udop.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...= "gated" or len(act_info) > 2:             raise ValueError(                 f"`feed_forward_proj`: {feed_for...

[View in documentation](configuration_udop.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...ads", "num_hidden_layers": "num_layers"}      def __init__(         self,         vocab_size=33201,         ...

[View in documentation](configuration_udop.py_docs.md)

### `act_info`

Occurrences: 6

Context: ....relative_bias_args = relative_bias_args          act_info = self.feed_forward_proj.split("-")         self....

[View in documentation](configuration_udop.py_docs.md)

### `attribute_map`

Occurrences: 1

Context: ..._to_ignore_at_inference = ["past_key_values"]     attribute_map = {"hidden_size": "d_model", "num_attention_heads...

[View in documentation](configuration_udop.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ... License. """UDOP model configuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logg...

[View in documentation](configuration_udop.py_docs.md)

### `d_ff`

Occurrences: 4

Context: ...        be defined as `num_heads * d_kv`.         d_ff (`int`, *optional*, defaults to 4096):           ...

[View in documentation](configuration_udop.py_docs.md)

### `d_kv`

Occurrences: 5

Context: ... the encoder layers and the pooler layer.         d_kv (`int`, *optional*, defaults to 64):             ...

[View in documentation](configuration_udop.py_docs.md)

### `d_model`

Occurrences: 5

Context: ...calling [`UdopForConditionalGeneration`].         d_model (`int`, *optional*, defaults to 1024):           ...

[View in documentation](configuration_udop.py_docs.md)

### `dense_act_fn`

Occurrences: 1

Context: ... = self.feed_forward_proj.split("-")         self.dense_act_fn = act_info[-1]         self.is_gated_act = act_in...

[View in documentation](configuration_udop.py_docs.md)

### `dropout_rate`

Occurrences: 4

Context: ...e arguments for the relative bias layers.         dropout_rate (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_udop.py_docs.md)

### `eos_token_id`

Occurrences: 4

Context: ...d of the padding token in the vocabulary.         eos_token_id (`int`, *optional*, defaults to 1):             T...

[View in documentation](configuration_udop.py_docs.md)

### `feed_forward_proj`

Occurrences: 8

Context: ... for initialization             testing).         feed_forward_proj (`string`, *optional*, defaults to `"relu"`):    ...

[View in documentation](configuration_udop.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g from ...utils import logging   logger = logging.get_logger(__name__)   class UdopConfig(PreTrainedConfig):  ...

[View in documentation](configuration_udop.py_docs.md)

### `hidden_size`

Occurrences: 1

Context: ...rence = ["past_key_values"]     attribute_map = {"hidden_size": "d_model", "num_attention_heads": "num_heads", ...

[View in documentation](configuration_udop.py_docs.md)

### `image_size`

Occurrences: 4

Context: ...mbeddings for relative position encoding.         image_size (`int`, *optional*, defaults to 224):            ...

[View in documentation](configuration_udop.py_docs.md)

### `initializer_factor`

Occurrences: 4

Context: ...n used by the layer normalization layers.         initializer_factor (`float`, *optional*, defaults to 1.0):          ...

[View in documentation](configuration_udop.py_docs.md)

### `inner_dim`

Occurrences: 1

Context: ...query, value projections per attention head. The `inner_dim` of the projection layer will             be defi...

[View in documentation](configuration_udop.py_docs.md)

### `inputs_ids`

Occurrences: 1

Context: ...okens that can be represented by the             `inputs_ids` passed when calling [`UdopForConditionalGenerati...

[View in documentation](configuration_udop.py_docs.md)

### `is_encoder_decoder`

Occurrences: 4

Context: ... projection. Original Udop uses `"relu"`.         is_encoder_decoder (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_udop.py_docs.md)

### `is_gated_act`

Occurrences: 1

Context: ...    self.dense_act_fn = act_info[-1]         self.is_gated_act = act_info[0] == "gated"          if len(act_info...

[View in documentation](configuration_udop.py_docs.md)

### `keys_to_ignore_at_inference`

Occurrences: 1

Context: ...nput images.     """      model_type = "udop"     keys_to_ignore_at_inference = ["past_key_values"]     attribute_map = {"hidde...

[View in documentation](configuration_udop.py_docs.md)

### `layer_norm_epsilon`

Occurrences: 4

Context: ...        The ratio for all dropout layers.         layer_norm_epsilon (`float`, *optional*, defaults to 1e-06):        ...

[View in documentation](configuration_udop.py_docs.md)

### `logging`

Occurrences: 2

Context: ...tils import PreTrainedConfig from ...utils import logging   logger = logging.get_logger(__name__)   class U...

[View in documentation](configuration_udop.py_docs.md)

### `model_type`

Occurrences: 1

Context: ...ber of channels in the input images.     """      model_type = "udop"     keys_to_ignore_at_inference = ["past...

[View in documentation](configuration_udop.py_docs.md)

### `num_attention_heads`

Occurrences: 1

Context: ...]     attribute_map = {"hidden_size": "d_model", "num_attention_heads": "num_heads", "num_hidden_layers": "num_layers"}...

[View in documentation](configuration_udop.py_docs.md)

### `num_channels`

Occurrences: 4

Context: ...he patch size used by the vision encoder.         num_channels (`int`, *optional*, defaults to 3):             T...

[View in documentation](configuration_udop.py_docs.md)

### `num_decoder_layers`

Occurrences: 5

Context: ...s in the Transformer encoder and decoder.         num_decoder_layers (`int`, *optional*):             Number of hidden...

[View in documentation](configuration_udop.py_docs.md)

### `num_heads`

Occurrences: 6

Context: ... projection layer will             be defined as `num_heads * d_kv`.         d_ff (`int`, *optional*, default...

[View in documentation](configuration_udop.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...: "d_model", "num_attention_heads": "num_heads", "num_hidden_layers": "num_layers"}      def __init__(         self, ...

[View in documentation](configuration_udop.py_docs.md)

### `num_layers`

Occurrences: 7

Context: ...e feed forward layer in each `UdopBlock`.         num_layers (`int`, *optional*, defaults to 24):             ...

[View in documentation](configuration_udop.py_docs.md)

### `pad_token_id`

Occurrences: 4

Context: ...lues attentions (not used by all models).         pad_token_id (`int`, *optional*, defaults to 0):             T...

[View in documentation](configuration_udop.py_docs.md)

### `past_key_values`

Occurrences: 1

Context: ...type = "udop"     keys_to_ignore_at_inference = ["past_key_values"]     attribute_map = {"hidden_size": "d_model", ...

[View in documentation](configuration_udop.py_docs.md)

### `patch_size`

Occurrences: 4

Context: ...            The size of the input images.         patch_size (`int`, *optional*, defaults to 16):             ...

[View in documentation](configuration_udop.py_docs.md)

### `relative_attention_max_distance`

Occurrences: 4

Context: ... buckets to use for each attention layer.         relative_attention_max_distance (`int`, *optional*, defaults to 128):            ...

[View in documentation](configuration_udop.py_docs.md)

### `relative_attention_num_buckets`

Occurrences: 4

Context: ...r in the Transformer encoder and decoder.         relative_attention_num_buckets (`int`, *optional*, defaults to 32):             ...

[View in documentation](configuration_udop.py_docs.md)

### `relative_bias_args`

Occurrences: 6

Context: ...nger sequences for the bucket separation.         relative_bias_args (`list[dict]`, *optional*, defaults to `[{'type':...

[View in documentation](configuration_udop.py_docs.md)

### `use_cache`

Occurrences: 4

Context: ...ould behave as an encoder/decoder or not.         use_cache (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_udop.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...g`] for more information.      Arguments:         vocab_size (`int`, *optional*, defaults to 33201):          ...

[View in documentation](configuration_udop.py_docs.md)

