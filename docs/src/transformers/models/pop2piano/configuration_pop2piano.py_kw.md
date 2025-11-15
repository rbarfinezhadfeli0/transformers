# Keywords: configuration_pop2piano.py

**File**: `src/transformers/models/pop2piano/configuration_pop2piano.py`
**Keywords extracted**: 38

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2023 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](configuration_pop2piano.py_docs.md)

### `Pop2PianoConfig`

Occurrences: 2

Context: ...g   logger = logging.get_logger(__name__)   class Pop2PianoConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_pop2piano.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ...figuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logging   logger = logging.g...

[View in documentation](configuration_pop2piano.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...gnore_at_inference = ["past_key_values"]      def __init__(         self,         vocab_size=2400,         c...

[View in documentation](configuration_pop2piano.py_docs.md)

### `composer_vocab_size`

Occurrences: 4

Context: ...ng [`Pop2PianoForConditionalGeneration`].         composer_vocab_size (`int`, *optional*, defaults to 21):             ...

[View in documentation](configuration_pop2piano.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...nse. """Pop2Piano model configuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logg...

[View in documentation](configuration_pop2piano.py_docs.md)

### `d_ff`

Occurrences: 4

Context: ...        be defined as `num_heads * d_kv`.         d_ff (`int`, *optional*, defaults to 2048):           ...

[View in documentation](configuration_pop2piano.py_docs.md)

### `d_kv`

Occurrences: 5

Context: ... the encoder layers and the pooler layer.         d_kv (`int`, *optional*, defaults to 64):             ...

[View in documentation](configuration_pop2piano.py_docs.md)

### `d_model`

Occurrences: 5

Context: ...         Denotes the number of composers.         d_model (`int`, *optional*, defaults to 512):            ...

[View in documentation](configuration_pop2piano.py_docs.md)

### `dense_act_fn`

Occurrences: 4

Context: ...lues attentions (not used by all models).         dense_act_fn (`string`, *optional*, defaults to `"relu"`):    ...

[View in documentation](configuration_pop2piano.py_docs.md)

### `dropout_rate`

Occurrences: 4

Context: ...nger sequences for the bucket separation.         dropout_rate (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_pop2piano.py_docs.md)

### `eos_token_id`

Occurrences: 3

Context: ...  use_cache=True,         pad_token_id=0,         eos_token_id=1,         dense_act_fn="relu",         **kwargs,...

[View in documentation](configuration_pop2piano.py_docs.md)

### `feed_forward_proj`

Occurrences: 5

Context: ... for initialization             testing).         feed_forward_proj (`string`, *optional*, defaults to `"gated-gelu"`...

[View in documentation](configuration_pop2piano.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g from ...utils import logging   logger = logging.get_logger(__name__)   class Pop2PianoConfig(PreTrainedConfi...

[View in documentation](configuration_pop2piano.py_docs.md)

### `hidden_size`

Occurrences: 1

Context: ...orward_proj.split("-")[0] == "gated"         self.hidden_size = self.d_model         self.num_attention_heads =...

[View in documentation](configuration_pop2piano.py_docs.md)

### `initializer_factor`

Occurrences: 4

Context: ...n used by the layer normalization layers.         initializer_factor (`float`, *optional*, defaults to 1.0):          ...

[View in documentation](configuration_pop2piano.py_docs.md)

### `inner_dim`

Occurrences: 1

Context: ...query, value projections per attention head. The `inner_dim` of the projection layer will             be defi...

[View in documentation](configuration_pop2piano.py_docs.md)

### `inputs_ids`

Occurrences: 1

Context: ...okens             that can be represented by the `inputs_ids` passed when calling [`Pop2PianoForConditionalGen...

[View in documentation](configuration_pop2piano.py_docs.md)

### `is_encoder_decoder`

Occurrences: 3

Context: ...,         feed_forward_proj="gated-gelu",         is_encoder_decoder=True,         use_cache=True,         pad_token_i...

[View in documentation](configuration_pop2piano.py_docs.md)

### `is_gated_act`

Occurrences: 1

Context: ...    self.dense_act_fn = dense_act_fn         self.is_gated_act = self.feed_forward_proj.split("-")[0] == "gated"...

[View in documentation](configuration_pop2piano.py_docs.md)

### `keys_to_ignore_at_inference`

Occurrences: 1

Context: ...Dense`.     """      model_type = "pop2piano"     keys_to_ignore_at_inference = ["past_key_values"]      def __init__(         ...

[View in documentation](configuration_pop2piano.py_docs.md)

### `layer_norm_epsilon`

Occurrences: 4

Context: ...        The ratio for all dropout layers.         layer_norm_epsilon (`float`, *optional*, defaults to 1e-6):         ...

[View in documentation](configuration_pop2piano.py_docs.md)

### `logging`

Occurrences: 2

Context: ...tils import PreTrainedConfig from ...utils import logging   logger = logging.get_logger(__name__)   class P...

[View in documentation](configuration_pop2piano.py_docs.md)

### `model_type`

Occurrences: 1

Context: ...nd in `Pop2PianoDenseGatedActDense`.     """      model_type = "pop2piano"     keys_to_ignore_at_inference = [...

[View in documentation](configuration_pop2piano.py_docs.md)

### `num_attention_heads`

Occurrences: 1

Context: ...     self.hidden_size = self.d_model         self.num_attention_heads = num_heads         self.num_hidden_layers = num_...

[View in documentation](configuration_pop2piano.py_docs.md)

### `num_decoder_layers`

Occurrences: 5

Context: ...hidden layers in the Transformer encoder.         num_decoder_layers (`int`, *optional*):             Number of hidden...

[View in documentation](configuration_pop2piano.py_docs.md)

### `num_heads`

Occurrences: 6

Context: ... projection layer will             be defined as `num_heads * d_kv`.         d_ff (`int`, *optional*, default...

[View in documentation](configuration_pop2piano.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...self.num_attention_heads = num_heads         self.num_hidden_layers = num_layers          super().__init__(          ...

[View in documentation](configuration_pop2piano.py_docs.md)

### `num_layers`

Occurrences: 7

Context: ...d forward layer in each `Pop2PianoBlock`.         num_layers (`int`, *optional*, defaults to 6):             N...

[View in documentation](configuration_pop2piano.py_docs.md)

### `pad_token_id`

Occurrences: 3

Context: ...der_decoder=True,         use_cache=True,         pad_token_id=0,         eos_token_id=1,         dense_act_fn="...

[View in documentation](configuration_pop2piano.py_docs.md)

### `past_key_values`

Occurrences: 1

Context: ...= "pop2piano"     keys_to_ignore_at_inference = ["past_key_values"]      def __init__(         self,         vocab_...

[View in documentation](configuration_pop2piano.py_docs.md)

### `relative_attention_max_distance`

Occurrences: 4

Context: ... buckets to use for each attention layer.         relative_attention_max_distance (`int`, *optional*, defaults to 128):            ...

[View in documentation](configuration_pop2piano.py_docs.md)

### `relative_attention_num_buckets`

Occurrences: 4

Context: ...tention layer in the Transformer encoder.         relative_attention_num_buckets (`int`, *optional*, defaults to 32):             ...

[View in documentation](configuration_pop2piano.py_docs.md)

### `tie_encoder_decoder`

Occurrences: 1

Context: ...der,             **kwargs,         )         self.tie_encoder_decoder = True  # forcing it   __all__ = ["Pop2PianoConfi...

[View in documentation](configuration_pop2piano.py_docs.md)

### `use_cache`

Occurrences: 4

Context: ...uld be one of `"relu"` or `"gated-gelu"`.         use_cache (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_pop2piano.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...g`] for more information.      Arguments:         vocab_size (`int`, *optional*, defaults to 2400):           ...

[View in documentation](configuration_pop2piano.py_docs.md)

