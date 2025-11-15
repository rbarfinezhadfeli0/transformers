# Keywords: configuration_pix2struct.py

**File**: `src/transformers/models/pix2struct/configuration_pix2struct.py`
**Keywords extracted**: 56

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2023 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](configuration_pix2struct.py_docs.md)

### `Pix2StructConfig`

Occurrences: 8

Context: ...ion_max_distance         self.d_kv = d_kv   class Pix2StructConfig(PreTrainedConfig):     r"""     [`Pix2StructConfi...

[View in documentation](configuration_pix2struct.py_docs.md)

### `Pix2StructTextConfig`

Occurrences: 12

Context: ...g   logger = logging.get_logger(__name__)   class Pix2StructTextConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_pix2struct.py_docs.md)

### `Pix2StructVisionConfig`

Occurrences: 12

Context: ..._decoder,             **kwargs,         )   class Pix2StructVisionConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_pix2struct.py_docs.md)

### `PreTrainedConfig`

Occurrences: 10

Context: ...figuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logging   logger = logging.g...

[View in documentation](configuration_pix2struct.py_docs.md)

### `__init__`

Occurrences: 6

Context: ...   "decoder_layers": "num_layers",     }      def __init__(         self,         vocab_size=50244,         ...

[View in documentation](configuration_pix2struct.py_docs.md)

### `attention_dropout`

Occurrences: 4

Context: ...s in the embeddings, encoder, and pooler.         attention_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_pix2struct.py_docs.md)

### `attribute_map`

Occurrences: 1

Context: ..._to_ignore_at_inference = ["past_key_values"]     attribute_map = {         "hidden_size": "hidden_size",        ...

[View in documentation](configuration_pix2struct.py_docs.md)

### `config_text`

Occurrences: 2

Context: ... text and Pix2Struct vision configuration     >>> config_text = Pix2StructTextConfig()     >>> config_vision = ...

[View in documentation](configuration_pix2struct.py_docs.md)

### `config_vision`

Occurrences: 2

Context: ... >>> config_text = Pix2StructTextConfig()     >>> config_vision = Pix2StructVisionConfig()      >>> config = Pix2...

[View in documentation](configuration_pix2struct.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...se. """Pix2Struct model configuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logg...

[View in documentation](configuration_pix2struct.py_docs.md)

### `d_ff`

Occurrences: 8

Context: ...value projections in each attention head.         d_ff (`int`, *optional*, defaults to 2048):           ...

[View in documentation](configuration_pix2struct.py_docs.md)

### `d_kv`

Occurrences: 8

Context: ... the encoder layers and the pooler layer.         d_kv (`int`, *optional*, defaults to 64):             ...

[View in documentation](configuration_pix2struct.py_docs.md)

### `decoder_attention_heads`

Occurrences: 1

Context: ...      "num_hidden_layers": "num_layers",         "decoder_attention_heads": "num_heads",         "encoder_attention_heads":...

[View in documentation](configuration_pix2struct.py_docs.md)

### `decoder_layers`

Occurrences: 1

Context: ...         "encoder_layers": "num_layers",         "decoder_layers": "num_layers",     }      def __init__(         ...

[View in documentation](configuration_pix2struct.py_docs.md)

### `decoder_start_token_id`

Occurrences: 9

Context: ...activation function (function or string).         decoder_start_token_id (`int`, *optional*, defaults to 0):             T...

[View in documentation](configuration_pix2struct.py_docs.md)

### `dense_act_fn`

Occurrences: 8

Context: ... for initialization             testing).         dense_act_fn (`Union[Callable, str]`, *optional*, defaults to ...

[View in documentation](configuration_pix2struct.py_docs.md)

### `dropout_rate`

Occurrences: 8

Context: ...nger sequences for the bucket separation.         dropout_rate (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_pix2struct.py_docs.md)

### `encoder_attention_heads`

Occurrences: 1

Context: ... "decoder_attention_heads": "num_heads",         "encoder_attention_heads": "num_heads",         "encoder_layers": "num_lay...

[View in documentation](configuration_pix2struct.py_docs.md)

### `encoder_layers`

Occurrences: 1

Context: ... "encoder_attention_heads": "num_heads",         "encoder_layers": "num_layers",         "decoder_layers": "num_la...

[View in documentation](configuration_pix2struct.py_docs.md)

### `eos_token_id`

Occurrences: 8

Context: ...           The id of the `padding` token.         eos_token_id (`int`, *optional*, defaults to 1):             T...

[View in documentation](configuration_pix2struct.py_docs.md)

### `gelu_new`

Occurrences: 5

Context: ...`Union[Callable, str]`, *optional*, defaults to `"gelu_new"`):             The non-linear activation functio...

[View in documentation](configuration_pix2struct.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g from ...utils import logging   logger = logging.get_logger(__name__)   class Pix2StructTextConfig(PreTrained...

[View in documentation](configuration_pix2struct.py_docs.md)

### `hidden_size`

Occurrences: 10

Context: ...sed when calling [`Pix2StructTextModel`].         hidden_size (`int`, *optional*, defaults to 768):            ...

[View in documentation](configuration_pix2struct.py_docs.md)

### `initializer_factor`

Occurrences: 12

Context: ...n used by the layer normalization layers.         initializer_factor (`float`, *optional*, defaults to 1.0):          ...

[View in documentation](configuration_pix2struct.py_docs.md)

### `initializer_range`

Occurrences: 12

Context: ...ut ratio for the attention probabilities.         initializer_range (`float`, *optional*, defaults to 1e-10):        ...

[View in documentation](configuration_pix2struct.py_docs.md)

### `inputs_ids`

Occurrences: 1

Context: ...okens that can be             represented by the `inputs_ids` passed when calling [`Pix2StructTextModel`].    ...

[View in documentation](configuration_pix2struct.py_docs.md)

### `is_decoder`

Occurrences: 3

Context: ..._id=1,         tie_word_embeddings=False,         is_decoder=True,         **kwargs,     ):         self.vocab...

[View in documentation](configuration_pix2struct.py_docs.md)

### `is_encoder_decoder`

Occurrences: 7

Context: ...False,         tie_word_embeddings=False,         is_encoder_decoder=True,         **kwargs,     ):         if text_co...

[View in documentation](configuration_pix2struct.py_docs.md)

### `is_vqa`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         is_vqa (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_pix2struct.py_docs.md)

### `keys_to_ignore_at_inference`

Occurrences: 1

Context: ..."""      model_type = "pix2struct_text_model"     keys_to_ignore_at_inference = ["past_key_values"]     attribute_map = {      ...

[View in documentation](configuration_pix2struct.py_docs.md)

### `layer_norm_eps`

Occurrences: 4

Context: ... and `"gelu_new"` `"gelu"` are supported.         layer_norm_eps (`float`, *optional*, defaults to 1e-06):        ...

[View in documentation](configuration_pix2struct.py_docs.md)

### `layer_norm_epsilon`

Occurrences: 4

Context: ...s in the embeddings, encoder, and pooler.         layer_norm_epsilon (`float`, *optional*, defaults to 1e-6):         ...

[View in documentation](configuration_pix2struct.py_docs.md)

### `logging`

Occurrences: 2

Context: ...tils import PreTrainedConfig from ...utils import logging   logger = logging.get_logger(__name__)   class P...

[View in documentation](configuration_pix2struct.py_docs.md)

### `model_type`

Occurrences: 3

Context: ... >>> configuration = model.config     ```"""      model_type = "pix2struct_text_model"     keys_to_ignore_at_i...

[View in documentation](configuration_pix2struct.py_docs.md)

### `num_attention_heads`

Occurrences: 5

Context: ... {         "hidden_size": "hidden_size",         "num_attention_heads": "num_heads",         "num_hidden_layers": "num_...

[View in documentation](configuration_pix2struct.py_docs.md)

### `num_heads`

Occurrences: 7

Context: ...hidden layers in the Transformer encoder.         num_heads (`int`, *optional*, defaults to 12):             ...

[View in documentation](configuration_pix2struct.py_docs.md)

### `num_hidden_layers`

Occurrences: 5

Context: ...     "num_attention_heads": "num_heads",         "num_hidden_layers": "num_layers",         "decoder_attention_heads"...

[View in documentation](configuration_pix2struct.py_docs.md)

### `num_layers`

Occurrences: 7

Context: ...orward) layer in the Transformer encoder.         num_layers (`int`, *optional*, defaults to 12):             ...

[View in documentation](configuration_pix2struct.py_docs.md)

### `pad_token_id`

Occurrences: 6

Context: ...lues attentions (not used by all models).         pad_token_id (`int`, *optional*, defaults to 0):             T...

[View in documentation](configuration_pix2struct.py_docs.md)

### `past_key_values`

Occurrences: 1

Context: ...t_text_model"     keys_to_ignore_at_inference = ["past_key_values"]     attribute_map = {         "hidden_size": "h...

[View in documentation](configuration_pix2struct.py_docs.md)

### `patch_embed_hidden_size`

Occurrences: 4

Context: ... the encoder layers and the pooler layer.         patch_embed_hidden_size (`int`, *optional*, defaults to 768):            ...

[View in documentation](configuration_pix2struct.py_docs.md)

### `patch_embedding`

Occurrences: 1

Context: ... to 768):             Dimensionality of the input patch_embedding layer in the Transformer encoder.         d_ff (`...

[View in documentation](configuration_pix2struct.py_docs.md)

### `relative_attention_max_distance`

Occurrences: 8

Context: ... buckets to use for each attention layer.         relative_attention_max_distance (`int`, *optional*, defaults to 128):            ...

[View in documentation](configuration_pix2struct.py_docs.md)

### `relative_attention_num_buckets`

Occurrences: 8

Context: ...tention layer in the Transformer encoder.         relative_attention_num_buckets (`int`, *optional*, defaults to 32):             ...

[View in documentation](configuration_pix2struct.py_docs.md)

### `seq_len`

Occurrences: 4

Context: ... for initialization             testing).         seq_len (`int`, *optional*, defaults to 4096):           ...

[View in documentation](configuration_pix2struct.py_docs.md)

### `sub_configs`

Occurrences: 1

Context: ...on)     ```"""      model_type = "pix2struct"     sub_configs = {"text_config": Pix2StructTextConfig, "vision_c...

[View in documentation](configuration_pix2struct.py_docs.md)

### `text_config`

Occurrences: 18

Context: ...Config`] for more information.      Args:         text_config (`dict`, *optional*):             Dictionary of c...

[View in documentation](configuration_pix2struct.py_docs.md)

### `tie_word_embeddings`

Occurrences: 10

Context: ...  pad_token_id=0,         eos_token_id=1,         tie_word_embeddings=False,         is_decoder=True,         **kwargs,...

[View in documentation](configuration_pix2struct.py_docs.md)

### `transformers`

Occurrences: 3

Context: ... token.      Example:      ```python     >>> from transformers import Pix2StructTextConfig, Pix2StructTextModel ...

[View in documentation](configuration_pix2struct.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 2

Context: ...1e-10):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         ini...

[View in documentation](configuration_pix2struct.py_docs.md)

### `use_cache`

Occurrences: 4

Context: ...id of the `decoder_start_token_id` token.         use_cache (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_pix2struct.py_docs.md)

### `vision_config`

Occurrences: 13

Context: ...d to initialize [`Pix2StructTextConfig`].         vision_config (`dict`, *optional*):             Dictionary of c...

[View in documentation](configuration_pix2struct.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...Config`] for more information.      Args:         vocab_size (`int`, *optional*, defaults to 50244):          ...

[View in documentation](configuration_pix2struct.py_docs.md)

