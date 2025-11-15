# Keywords: configuration_prophetnet.py

**File**: `src/transformers/models/prophetnet/configuration_prophetnet.py`
**Keywords extracted**: 48

---

## Keyword Index

### `Callable`

Occurrences: 2

Context: ...del configuration"""  from collections.abc import Callable from typing import Optional, Union  from ...confi...

[View in documentation](configuration_prophetnet.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...-8 # Copyright 2020 The Microsoft Authors and The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](configuration_prophetnet.py_docs.md)

### `NotImplementedError`

Occurrences: 1

Context: ...def num_hidden_layers(self, value):         raise NotImplementedError(             "This model does not support the set...

[View in documentation](configuration_prophetnet.py_docs.md)

### `Optional`

Occurrences: 27

Context: ...ollections.abc import Callable from typing import Optional, Union  from ...configuration_utils import PreTra...

[View in documentation](configuration_prophetnet.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ...tional, Union  from ...configuration_utils import PreTrainedConfig from ...utils import logging   logger = logging.g...

[View in documentation](configuration_prophetnet.py_docs.md)

### `ProphetNet`

Occurrences: 3

Context: ...rmissions and # limitations under the License. """ProphetNet model configuration"""  from collections.abc impo...

[View in documentation](configuration_prophetnet.py_docs.md)

### `ProphetNetConfig`

Occurrences: 2

Context: ...g   logger = logging.get_logger(__name__)   class ProphetNetConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_prophetnet.py_docs.md)

### `ProphetNetModel`

Occurrences: 2

Context: ...iguration class to store the configuration of a [`ProphetNetModel`]. It is used to instantiate a     ProphetNet mod...

[View in documentation](configuration_prophetnet.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...s": "num_encoder_attention_heads",     }      def __init__(         self,         activation_dropout: Option...

[View in documentation](configuration_prophetnet.py_docs.md)

### `activation_dropout`

Occurrences: 4

Context: ...Config`] for more information.      Args:         activation_dropout (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_prophetnet.py_docs.md)

### `activation_function`

Occurrences: 4

Context: ...vations inside the fully connected layer.         activation_function (`str` or `function`, *optional*, defaults to `"g...

[View in documentation](configuration_prophetnet.py_docs.md)

### `add_cross_attention`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         add_cross_attention (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_prophetnet.py_docs.md)

### `attention_dropout`

Occurrences: 4

Context: ...tention layer in the Transformer decoder.         attention_dropout (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_prophetnet.py_docs.md)

### `attribute_map`

Occurrences: 1

Context: ..._to_ignore_at_inference = ["past_key_values"]     attribute_map = {         "num_attention_heads": "num_encoder_a...

[View in documentation](configuration_prophetnet.py_docs.md)

### `bos_token_id`

Occurrences: 4

Context: ...aults to 1)             Padding token id.         bos_token_id (`int`, *optional*, defaults to 0)             Be...

[View in documentation](configuration_prophetnet.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...cense. """ProphetNet model configuration"""  from collections.abc import Callable from typing import Optional, Unio...

[View in documentation](configuration_prophetnet.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...lable from typing import Optional, Union  from ...configuration_utils import PreTrainedConfig from ...utils import logg...

[View in documentation](configuration_prophetnet.py_docs.md)

### `decoder_ffn_dim`

Occurrences: 4

Context: ...tention layer in the Transformer encoder.         decoder_ffn_dim (`int`, *optional*, defaults to 4096):           ...

[View in documentation](configuration_prophetnet.py_docs.md)

### `decoder_start_token_id`

Occurrences: 3

Context: ...d_cross_attention: Optional[bool] = True,         decoder_start_token_id: Optional[int] = 0,         ngram: Optional[int] ...

[View in documentation](configuration_prophetnet.py_docs.md)

### `disable_ngram_loss`

Occurrences: 4

Context: ...e.co/papers/1910.10683) for more details.         disable_ngram_loss (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_prophetnet.py_docs.md)

### `encoder_ffn_dim`

Occurrences: 4

Context: ...ality of the layers and the pooler layer.         encoder_ffn_dim (`int`, *optional*, defaults to 4096):           ...

[View in documentation](configuration_prophetnet.py_docs.md)

### `eos_token_id`

Occurrences: 4

Context: ...            Beginning of stream token id.         eos_token_id (`int`, *optional*, defaults to 2)             En...

[View in documentation](configuration_prophetnet.py_docs.md)

### `gelu_new`

Occurrences: 1

Context: ...g, `"gelu"`,             `"relu"`, `"silu"` and `"gelu_new"` are supported.         vocab_size (`int`, *opti...

[View in documentation](configuration_prophetnet.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g from ...utils import logging   logger = logging.get_logger(__name__)   class ProphetNetConfig(PreTrainedConf...

[View in documentation](configuration_prophetnet.py_docs.md)

### `hidden_size`

Occurrences: 4

Context: ... passed when calling [`ProphetNetModel`].         hidden_size (`int`, *optional*, defaults to 1024):           ...

[View in documentation](configuration_prophetnet.py_docs.md)

### `init_std`

Occurrences: 4

Context: ...just in case (e.g., 512 or 1024 or 2048).         init_std (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_prophetnet.py_docs.md)

### `inputs_ids`

Occurrences: 1

Context: ...okens that can be represented by             the `inputs_ids` passed when calling [`ProphetNetModel`].        ...

[View in documentation](configuration_prophetnet.py_docs.md)

### `is_encoder_decoder`

Occurrences: 4

Context: ...tion layers should be added to the model.         is_encoder_decoder (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_prophetnet.py_docs.md)

### `keys_to_ignore_at_inference`

Occurrences: 1

Context: ...dels).     """      model_type = "prophetnet"     keys_to_ignore_at_inference = ["past_key_values"]     attribute_map = {      ...

[View in documentation](configuration_prophetnet.py_docs.md)

### `logging`

Occurrences: 2

Context: ...tils import PreTrainedConfig from ...utils import logging   logger = logging.get_logger(__name__)   class P...

[View in documentation](configuration_prophetnet.py_docs.md)

### `max_position_embeddings`

Occurrences: 4

Context: ...s in the embeddings, encoder, and pooler.         max_position_embeddings (`int`, *optional*, defaults to 512):            ...

[View in documentation](configuration_prophetnet.py_docs.md)

### `model_type`

Occurrences: 1

Context: ...attentions (not used by all models).     """      model_type = "prophetnet"     keys_to_ignore_at_inference = ...

[View in documentation](configuration_prophetnet.py_docs.md)

### `num_attention_heads`

Occurrences: 1

Context: ..."past_key_values"]     attribute_map = {         "num_attention_heads": "num_encoder_attention_heads",     }      def _...

[View in documentation](configuration_prophetnet.py_docs.md)

### `num_buckets`

Occurrences: 4

Context: ... to predict next first             token.         num_buckets (`int`, *optional*, defaults to 32)             T...

[View in documentation](configuration_prophetnet.py_docs.md)

### `num_decoder_attention_heads`

Occurrences: 4

Context: ...2):             Number of decoder layers.         num_decoder_attention_heads (`int`, *optional*, defaults to 16):             ...

[View in documentation](configuration_prophetnet.py_docs.md)

### `num_decoder_layers`

Occurrences: 5

Context: ...ten named feed-forward) layer in decoder.         num_decoder_layers (`int`, *optional*, defaults to 12):             ...

[View in documentation](configuration_prophetnet.py_docs.md)

### `num_encoder_attention_heads`

Occurrences: 5

Context: ...2):             Number of encoder layers.         num_encoder_attention_heads (`int`, *optional*, defaults to 16):             ...

[View in documentation](configuration_prophetnet.py_docs.md)

### `num_encoder_layers`

Occurrences: 6

Context: ...ten named feed-forward) layer in decoder.         num_encoder_layers (`int`, *optional*, defaults to 12):             ...

[View in documentation](configuration_prophetnet.py_docs.md)

### `num_hidden_layers`

Occurrences: 4

Context: ...       **kwargs,         )      @property     def num_hidden_layers(self) -> int:         return self.num_encoder_lay...

[View in documentation](configuration_prophetnet.py_docs.md)

### `pad_token_id`

Occurrences: 4

Context: ...Whether this is an encoder/decoder model.         pad_token_id (`int`, *optional*, defaults to 1)             Pa...

[View in documentation](configuration_prophetnet.py_docs.md)

### `past_key_values`

Occurrences: 1

Context: ... "prophetnet"     keys_to_ignore_at_inference = ["past_key_values"]     attribute_map = {         "num_attention_he...

[View in documentation](configuration_prophetnet.py_docs.md)

### `relative_max_distance`

Occurrences: 4

Context: ...e.co/papers/1910.10683) for more details.         relative_max_distance (`int`, *optional*, defaults to 128)             ...

[View in documentation](configuration_prophetnet.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         add...

[View in documentation](configuration_prophetnet.py_docs.md)

### `typing`

Occurrences: 1

Context: ...ion"""  from collections.abc import Callable from typing import Optional, Union  from ...configuration_uti...

[View in documentation](configuration_prophetnet.py_docs.md)

### `use_cache`

Occurrences: 4

Context: ...label             smoothing is performed.         use_cache (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_prophetnet.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ... `"silu"` and `"gelu_new"` are supported.         vocab_size (`int`, *optional*, defaults to 30522):          ...

[View in documentation](configuration_prophetnet.py_docs.md)

