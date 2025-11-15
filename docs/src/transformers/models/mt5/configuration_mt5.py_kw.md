# Keywords: configuration_mt5.py

**File**: `src/transformers/models/mt5/configuration_mt5.py`
**Keywords extracted**: 47

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...coding=utf-8 # Copyright 2020, The T5 Authors and HuggingFace Inc. # # Licensed under the Apache License, Versi...

[View in documentation](configuration_mt5.py_docs.md)

### `MT5Config`

Occurrences: 2

Context: ...g   logger = logging.get_logger(__name__)   class MT5Config(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_mt5.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ...figuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logging   logger = logging.g...

[View in documentation](configuration_mt5.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...= "gated" or len(act_info) > 2:             raise ValueError(                 f"`feed_forward_proj`: {feed_for...

[View in documentation](configuration_mt5.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...yers",         "head_dim": "d_kv",     }      def __init__(         self,         vocab_size=250112,        ...

[View in documentation](configuration_mt5.py_docs.md)

### `act_info`

Occurrences: 6

Context: ...d_proj         self.use_cache = use_cache         act_info = self.feed_forward_proj.split("-")         self....

[View in documentation](configuration_mt5.py_docs.md)

### `attribute_map`

Occurrences: 1

Context: ..._to_ignore_at_inference = ["past_key_values"]     attribute_map = {         "hidden_size": "d_model",         "nu...

[View in documentation](configuration_mt5.py_docs.md)

### `classifier_dropout`

Occurrences: 4

Context: ...        The ratio for all dropout layers.         classifier_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_mt5.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...e License. """mT5 model configuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logg...

[View in documentation](configuration_mt5.py_docs.md)

### `d_ff`

Occurrences: 4

Context: ...er will be defined as `num_heads * d_kv`.         d_ff (`int`, *optional*, defaults to 1024):           ...

[View in documentation](configuration_mt5.py_docs.md)

### `d_kv`

Occurrences: 8

Context: ... the encoder layers and the pooler layer.         d_kv (`int`, *optional*, defaults to 64):             ...

[View in documentation](configuration_mt5.py_docs.md)

### `d_model`

Occurrences: 7

Context: ...hen calling [`T5Model`] or [`TFT5Model`].         d_model (`int`, *optional*, defaults to 512):            ...

[View in documentation](configuration_mt5.py_docs.md)

### `decoder_start_token_id`

Occurrences: 3

Context: ...  pad_token_id=0,         eos_token_id=1,         decoder_start_token_id=0,         classifier_dropout=0.0,         **kwar...

[View in documentation](configuration_mt5.py_docs.md)

### `dense_act_fn`

Occurrences: 2

Context: ... = self.feed_forward_proj.split("-")         self.dense_act_fn = act_info[-1]         self.is_gated_act = act_in...

[View in documentation](configuration_mt5.py_docs.md)

### `dropout_rate`

Occurrences: 4

Context: ...nger sequences for the bucket separation.         dropout_rate (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_mt5.py_docs.md)

### `eos_token_id`

Occurrences: 3

Context: ...embeddings=False,         pad_token_id=0,         eos_token_id=1,         decoder_start_token_id=0,         clas...

[View in documentation](configuration_mt5.py_docs.md)

### `feed_forward_proj`

Occurrences: 9

Context: ... for initialization             testing).         feed_forward_proj (`string`, *optional*, defaults to `"gated-gelu"`...

[View in documentation](configuration_mt5.py_docs.md)

### `gelu_new`

Occurrences: 1

Context: ...== "gated-gelu":             self.dense_act_fn = "gelu_new"          super().__init__(             is_encode...

[View in documentation](configuration_mt5.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g from ...utils import logging   logger = logging.get_logger(__name__)   class MT5Config(PreTrainedConfig):   ...

[View in documentation](configuration_mt5.py_docs.md)

### `head_dim`

Occurrences: 1

Context: ...      "num_hidden_layers": "num_layers",         "head_dim": "d_kv",     }      def __init__(         self, ...

[View in documentation](configuration_mt5.py_docs.md)

### `hidden_size`

Occurrences: 1

Context: ..."past_key_values"]     attribute_map = {         "hidden_size": "d_model",         "num_attention_heads": "num_...

[View in documentation](configuration_mt5.py_docs.md)

### `initializer_factor`

Occurrences: 4

Context: ...n used by the layer normalization layers.         initializer_factor (`float`, *optional*, defaults to 1):            ...

[View in documentation](configuration_mt5.py_docs.md)

### `inner_dim`

Occurrences: 1

Context: ...d_kv` is not equal to `d_model //num_heads`. The `inner_dim` of the projection layer will be defined as `num_...

[View in documentation](configuration_mt5.py_docs.md)

### `inputs_ids`

Occurrences: 1

Context: ...okens that can be represented by the             `inputs_ids` passed when calling [`T5Model`] or [`TFT5Model`]...

[View in documentation](configuration_mt5.py_docs.md)

### `is_encoder_decoder`

Occurrences: 3

Context: ...,         feed_forward_proj="gated-gelu",         is_encoder_decoder=True,         use_cache=True,         tokenizer_c...

[View in documentation](configuration_mt5.py_docs.md)

### `is_gated_act`

Occurrences: 1

Context: ...    self.dense_act_fn = act_info[-1]         self.is_gated_act = act_info[0] == "gated"          if len(act_info...

[View in documentation](configuration_mt5.py_docs.md)

### `keys_to_ignore_at_inference`

Occurrences: 1

Context: ... all models).     """      model_type = "mt5"     keys_to_ignore_at_inference = ["past_key_values"]     attribute_map = {      ...

[View in documentation](configuration_mt5.py_docs.md)

### `layer_norm_eps`

Occurrences: 1

Context: ...        The dropout ratio for classifier.         layer_norm_eps (`float`, *optional*, defaults to 1e-6):         ...

[View in documentation](configuration_mt5.py_docs.md)

### `layer_norm_epsilon`

Occurrences: 3

Context: ...x_distance=128,         dropout_rate=0.1,         layer_norm_epsilon=1e-6,         initializer_factor=1.0,         fee...

[View in documentation](configuration_mt5.py_docs.md)

### `logging`

Occurrences: 2

Context: ...tils import PreTrainedConfig from ...utils import logging   logger = logging.get_logger(__name__)   class M...

[View in documentation](configuration_mt5.py_docs.md)

### `model_type`

Occurrences: 1

Context: ...attentions (not used by all models).     """      model_type = "mt5"     keys_to_ignore_at_inference = ["past_...

[View in documentation](configuration_mt5.py_docs.md)

### `num_attention_heads`

Occurrences: 1

Context: ...ap = {         "hidden_size": "d_model",         "num_attention_heads": "num_heads",         "num_hidden_layers": "num_...

[View in documentation](configuration_mt5.py_docs.md)

### `num_decoder_layers`

Occurrences: 5

Context: ...hidden layers in the Transformer encoder.         num_decoder_layers (`int`, *optional*):             Number of hidden...

[View in documentation](configuration_mt5.py_docs.md)

### `num_heads`

Occurrences: 8

Context: ...pected that `d_kv` has to be equal to `d_model // num_heads`.             But in the architecture of mt5-smal...

[View in documentation](configuration_mt5.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...     "num_attention_heads": "num_heads",         "num_hidden_layers": "num_layers",         "head_dim": "d_kv",     }...

[View in documentation](configuration_mt5.py_docs.md)

### `num_layers`

Occurrences: 7

Context: ...ate feed forward layer in each `T5Block`.         num_layers (`int`, *optional*, defaults to 8):             N...

[View in documentation](configuration_mt5.py_docs.md)

### `pad_token_id`

Occurrences: 3

Context: ...izer",         tie_word_embeddings=False,         pad_token_id=0,         eos_token_id=1,         decoder_start_...

[View in documentation](configuration_mt5.py_docs.md)

### `past_key_values`

Occurrences: 1

Context: ..._type = "mt5"     keys_to_ignore_at_inference = ["past_key_values"]     attribute_map = {         "hidden_size": "d...

[View in documentation](configuration_mt5.py_docs.md)

### `relative_attention_max_distance`

Occurrences: 4

Context: ... buckets to use for each attention layer.         relative_attention_max_distance (`int`, *optional*, defaults to 128):            ...

[View in documentation](configuration_mt5.py_docs.md)

### `relative_attention_num_buckets`

Occurrences: 4

Context: ...tention layer in the Transformer encoder.         relative_attention_num_buckets (`int`, *optional*, defaults to 32):             ...

[View in documentation](configuration_mt5.py_docs.md)

### `tie_encoder_decoder`

Occurrences: 1

Context: ...oder decoder so this has to be true.         self.tie_encoder_decoder = True   __all__ = ["MT5Config"] ...

[View in documentation](configuration_mt5.py_docs.md)

### `tie_word_embeddings`

Occurrences: 3

Context: ...e,         tokenizer_class="T5Tokenizer",         tie_word_embeddings=False,         pad_token_id=0,         eos_token_...

[View in documentation](configuration_mt5.py_docs.md)

### `tokenizer_class`

Occurrences: 3

Context: ...der_decoder=True,         use_cache=True,         tokenizer_class="T5Tokenizer",         tie_word_embeddings=False,...

[View in documentation](configuration_mt5.py_docs.md)

### `use_cache`

Occurrences: 4

Context: ...uld be one of `"relu"` or `"gated-gelu"`.         use_cache (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_mt5.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...g`] for more information.      Arguments:         vocab_size (`int`, *optional*, defaults to 250112):         ...

[View in documentation](configuration_mt5.py_docs.md)

