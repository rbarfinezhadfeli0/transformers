# Keywords: configuration_funnel.py

**File**: `src/transformers/models/funnel/configuration_funnel.py`
**Keywords extracted**: 39

---

## Keyword Index

### `FunnelConfig`

Occurrences: 2

Context: ...g   logger = logging.get_logger(__name__)   class FunnelConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_funnel.py_docs.md)

### `FunnelModel`

Occurrences: 2

Context: ...iguration class to store the configuration of a [`FunnelModel`] or a [`TFBertModel`]. It is used to     instant...

[View in documentation](configuration_funnel.py_docs.md)

### `NotImplementedError`

Occurrences: 2

Context: ...def num_hidden_layers(self, value):         raise NotImplementedError(             "This model does not support the set...

[View in documentation](configuration_funnel.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ...figuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logging   logger = logging.g...

[View in documentation](configuration_funnel.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...  "num_attention_heads": "n_head",     }      def __init__(         self,         vocab_size=30522,         ...

[View in documentation](configuration_funnel.py_docs.md)

### `activation_dropout`

Occurrences: 4

Context: ...bability for the attention probabilities.         activation_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_funnel.py_docs.md)

### `attention_dropout`

Occurrences: 4

Context: ...s in the embeddings, encoder, and pooler.         attention_dropout (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_funnel.py_docs.md)

### `attention_type`

Occurrences: 7

Context: ...performed at the beginning of each block.         attention_type (`str`, *optional*, defaults to `"relative_shift"...

[View in documentation](configuration_funnel.py_docs.md)

### `attribute_map`

Occurrences: 1

Context: ...on layers.     """      model_type = "funnel"     attribute_map = {         "hidden_size": "d_model",         "nu...

[View in documentation](configuration_funnel.py_docs.md)

### `block_repeats`

Occurrences: 7

Context: ...he sizes of the blocks used in the model.         block_repeats (`list[int]`, *optional*):             If passed ...

[View in documentation](configuration_funnel.py_docs.md)

### `block_sizes`

Occurrences: 11

Context: ...ing [`FunnelModel`] or [`TFFunnelModel`].         block_sizes (`list[int]`, *optional*, defaults to `[4, 4, 4]`...

[View in documentation](configuration_funnel.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...unnel Transformer model configuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logg...

[View in documentation](configuration_funnel.py_docs.md)

### `d_head`

Occurrences: 4

Context: ...tention layer in the Transformer encoder.         d_head (`int`, *optional*, defaults to 64):             ...

[View in documentation](configuration_funnel.py_docs.md)

### `d_inner`

Occurrences: 4

Context: ...     Dimensionality of the model's heads.         d_inner (`int`, *optional*, defaults to 3072):           ...

[View in documentation](configuration_funnel.py_docs.md)

### `d_model`

Occurrences: 5

Context: ... decoder (when not using the base model).         d_model (`int`, *optional*, defaults to 768):            ...

[View in documentation](configuration_funnel.py_docs.md)

### `gelu_new`

Occurrences: 3

Context: ...t (`str` or `callable`, *optional*, defaults to `"gelu_new"`):             The non-linear activation functio...

[View in documentation](configuration_funnel.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g from ...utils import logging   logger = logging.get_logger(__name__)   class FunnelConfig(PreTrainedConfig):...

[View in documentation](configuration_funnel.py_docs.md)

### `hidden_act`

Occurrences: 4

Context: ...ner dimension in the feed-forward blocks.         hidden_act (`str` or `callable`, *optional*, defaults to `"g...

[View in documentation](configuration_funnel.py_docs.md)

### `hidden_dropout`

Occurrences: 4

Context: ... `"silu"` and `"gelu_new"` are supported.         hidden_dropout (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_funnel.py_docs.md)

### `hidden_size`

Occurrences: 1

Context: ...el_type = "funnel"     attribute_map = {         "hidden_size": "d_model",         "num_attention_heads": "n_he...

[View in documentation](configuration_funnel.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ...he two layers of the feed-forward blocks.         initializer_range (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_funnel.py_docs.md)

### `initializer_std`

Occurrences: 4

Context: ... all weight matrices in attention layers.         initializer_std (`float`, *optional*):             The standard d...

[View in documentation](configuration_funnel.py_docs.md)

### `inputs_ids`

Occurrences: 1

Context: ...okens that can be represented             by the `inputs_ids` passed when calling [`FunnelModel`] or [`TFFunne...

[View in documentation](configuration_funnel.py_docs.md)

### `layer_norm_eps`

Occurrences: 4

Context: ...ialization for             linear layers.         layer_norm_eps (`float`, *optional*, defaults to 1e-09):        ...

[View in documentation](configuration_funnel.py_docs.md)

### `logging`

Occurrences: 2

Context: ...tils import PreTrainedConfig from ...utils import logging   logger = logging.get_logger(__name__)   class F...

[View in documentation](configuration_funnel.py_docs.md)

### `model_type`

Occurrences: 1

Context: ...and values for the attention layers.     """      model_type = "funnel"     attribute_map = {         "hidden_...

[View in documentation](configuration_funnel.py_docs.md)

### `n_head`

Occurrences: 5

Context: ...ensionality of the model's hidden states.         n_head (`int`, *optional*, defaults to 12):             ...

[View in documentation](configuration_funnel.py_docs.md)

### `num_attention_heads`

Occurrences: 1

Context: ...ap = {         "hidden_size": "d_model",         "num_attention_heads": "n_head",     }      def __init__(         self...

[View in documentation](configuration_funnel.py_docs.md)

### `num_blocks`

Occurrences: 4

Context: ... `block_sizes`."         )      @property     def num_blocks(self):         return len(self.block_sizes)      ...

[View in documentation](configuration_funnel.py_docs.md)

### `num_decoder_layers`

Occurrences: 4

Context: ...s repeated the number of times indicated.         num_decoder_layers (`int`, *optional*, defaults to 2):             T...

[View in documentation](configuration_funnel.py_docs.md)

### `num_hidden_layers`

Occurrences: 4

Context: ...super().__init__(**kwargs)      @property     def num_hidden_layers(self):         return sum(self.block_sizes)      ...

[View in documentation](configuration_funnel.py_docs.md)

### `pool_q_only`

Occurrences: 4

Context: ...uence length that is not a multiple of 2.         pool_q_only (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_funnel.py_docs.md)

### `pooling_type`

Occurrences: 7

Context: ...n used by the layer normalization layers.         pooling_type (`str`, *optional*, defaults to `"mean"`):       ...

[View in documentation](configuration_funnel.py_docs.md)

### `relative_shift`

Occurrences: 5

Context: ... attention_type (`str`, *optional*, defaults to `"relative_shift"`):             Possible values are `"relative_sh...

[View in documentation](configuration_funnel.py_docs.md)

### `separate_cls`

Occurrences: 5

Context: ... the latter             is faster on TPU.         separate_cls (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_funnel.py_docs.md)

### `truncate_seq`

Occurrences: 4

Context: ...rate the cls token when applying pooling.         truncate_seq (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_funnel.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...Config`] for more information.      Args:         vocab_size (`int`, *optional*, defaults to 30522):          ...

[View in documentation](configuration_funnel.py_docs.md)

