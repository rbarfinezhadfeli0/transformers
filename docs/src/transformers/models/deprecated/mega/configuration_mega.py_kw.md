# Keywords: configuration_mega.py

**File**: `src/transformers/models/deprecated/mega/configuration_mega.py`
**Keywords extracted**: 53

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...g=utf-8 # Copyright 2023 The Mega Authors and The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](configuration_mega.py_docs.md)

### `MegaConfig`

Occurrences: 4

Context: ...g   logger = logging.get_logger(__name__)   class MegaConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_mega.py_docs.md)

### `MegaModel`

Occurrences: 5

Context: ...iguration class to store the configuration of a [`MegaModel`]. It is used to instantiate a Mega     model acc...

[View in documentation](configuration_mega.py_docs.md)

### `MegaMultiDimensionDampedEma`

Occurrences: 5

Context: ...efaults to 16):             Dimensionality of the MegaMultiDimensionDampedEma         bidirectional (`bool`, *optional*, defaul...

[View in documentation](configuration_mega.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ...iguration"""  from ....configuration_utils import PreTrainedConfig from ....utils import logging   logger = logging....

[View in documentation](configuration_mega.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...nfig     ```"""      model_type = "mega"      def __init__(         self,         vocab_size=30522,         ...

[View in documentation](configuration_mega.py_docs.md)

### `add_lm_hidden_dense_layer`

Occurrences: 4

Context: ...ropout ratio for the classification head.         add_lm_hidden_dense_layer (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_mega.py_docs.md)

### `add_token_type_embeddings`

Occurrences: 5

Context: ...trapolate to longer             sequences         add_token_type_embeddings (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_mega.py_docs.md)

### `attention_activation`

Occurrences: 4

Context: ...           `"gelu"`, or `"gelu_accurate"`         attention_activation (`str`, *optional*, defaults to `"softmax"`):    ...

[View in documentation](configuration_mega.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 4

Context: ...s in the embeddings, encoder, and pooler.         attention_probs_dropout_prob (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_mega.py_docs.md)

### `bos_token_id`

Occurrences: 3

Context: ..._omega_range=1.0,         pad_token_id=1,         bos_token_id=0,         eos_token_id=2,         relative_posit...

[View in documentation](configuration_mega.py_docs.md)

### `chunk_size`

Occurrences: 5

Context: ...ty (described as Mega-chunk in the paper)         chunk_size (`int`, *optional*, defaults to -1):             ...

[View in documentation](configuration_mega.py_docs.md)

### `classifier_dropout`

Occurrences: 4

Context: ...    relevant if `config.is_decoder=True`.         classifier_dropout (`float`, *optional*):             The dropout ra...

[View in documentation](configuration_mega.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...r the License. """MEGA configuration"""  from ....configuration_utils import PreTrainedConfig from ....utils import log...

[View in documentation](configuration_mega.py_docs.md)

### `dropout_prob`

Occurrences: 4

Context: ...   `"softmax"`, `"laplace"`, or `"relu2"`         dropout_prob (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_mega.py_docs.md)

### `ema_beta_range`

Occurrences: 4

Context: ...             MegaMultiDimensionDampedEma.         ema_beta_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_mega.py_docs.md)

### `ema_delta_alpha_range`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         ema_delta_alpha_range (`float`, *optional*, defaults to 0.2):          ...

[View in documentation](configuration_mega.py_docs.md)

### `ema_gamma_omega_range`

Occurrences: 4

Context: ...             MegaMultiDimensionDampedEma.         ema_gamma_omega_range (`float`, *optional*, defaults to 1.0):          ...

[View in documentation](configuration_mega.py_docs.md)

### `ema_projection_size`

Occurrences: 4

Context: ...value projection) within the Mega encoder         ema_projection_size (`int`, *optional*, defaults to 16):             ...

[View in documentation](configuration_mega.py_docs.md)

### `eos_token_id`

Occurrences: 3

Context: ...  pad_token_id=1,         bos_token_id=0,         eos_token_id=2,         relative_positional_bias="rotary",    ...

[View in documentation](configuration_mega.py_docs.md)

### `gelu_accurate`

Occurrences: 1

Context: ... `"relu"`, `"linear"`,             `"gelu"`, or `"gelu_accurate"`         attention_activation (`str`, *optional*...

[View in documentation](configuration_mega.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ... from ....utils import logging   logger = logging.get_logger(__name__)   class MegaConfig(PreTrainedConfig):  ...

[View in documentation](configuration_mega.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 4

Context: ...ropout probability for EMA self-attention         hidden_dropout_prob (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_mega.py_docs.md)

### `hidden_size`

Occurrences: 4

Context: ...s_ids` passed when calling [`MegaModel`].         hidden_size (`int`, *optional*, defaults to 128):            ...

[View in documentation](configuration_mega.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ...       `add_token_type_embeddings = True`         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_mega.py_docs.md)

### `inputs_ids`

Occurrences: 1

Context: ...okens that can be represented by the             `inputs_ids` passed when calling [`MegaModel`].         hidde...

[View in documentation](configuration_mega.py_docs.md)

### `intermediate_size`

Occurrences: 4

Context: ...ber of hidden layers in the Mega encoder.         intermediate_size (`int`, *optional*, defaults to 256):            ...

[View in documentation](configuration_mega.py_docs.md)

### `is_decoder`

Occurrences: 2

Context: ...ry"` extrapolates beyond `max_positions`.         is_decoder (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_mega.py_docs.md)

### `logging`

Occurrences: 2

Context: ...ils import PreTrainedConfig from ....utils import logging   logger = logging.get_logger(__name__)   class M...

[View in documentation](configuration_mega.py_docs.md)

### `max_positions`

Occurrences: 6

Context: ...The dropout ratio for the NFFN component.         max_positions (`int`, *optional*, defaults to 2048):           ...

[View in documentation](configuration_mega.py_docs.md)

### `model_type`

Occurrences: 1

Context: ... >>> configuration = model.config     ```"""      model_type = "mega"      def __init__(         self,        ...

[View in documentation](configuration_mega.py_docs.md)

### `nffn_activation_dropout_prob`

Occurrences: 4

Context: ...`False`) the feed-forward portion of NFFN         nffn_activation_dropout_prob (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_mega.py_docs.md)

### `nffn_hidden_size`

Occurrences: 4

Context: ...ncoder output             as-is (`False`)         nffn_hidden_size (`int`, *optional*, defaults to 256):            ...

[View in documentation](configuration_mega.py_docs.md)

### `norm_affine`

Occurrences: 4

Context: ...chnorm"` (GPU required for syncbatchnorm)         norm_affine (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_mega.py_docs.md)

### `normalization_type`

Occurrences: 4

Context: ...lse`) passing through Mega encoder blocks         normalization_type (`str`, *optional*, defaults to `"scalenorm"`):  ...

[View in documentation](configuration_mega.py_docs.md)

### `normalize_before_ffn`

Occurrences: 4

Context: ...           is the hidden size of the NFFN         normalize_before_ffn (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_mega.py_docs.md)

### `normalize_before_mega`

Occurrences: 4

Context: ...h to truncate MegaMultiDimensionDampedEma         normalize_before_mega (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_mega.py_docs.md)

### `num_attention_heads`

Occurrences: 1

Context: ...se_layer = add_lm_hidden_dense_layer         self.num_attention_heads = 1  # not used but required by Hugging Face   __...

[View in documentation](configuration_mega.py_docs.md)

### `num_hidden_layers`

Occurrences: 4

Context: ... the encoder layers and the pooler layer.         num_hidden_layers (`int`, *optional*, defaults to 4):             N...

[View in documentation](configuration_mega.py_docs.md)

### `pad_token_id`

Occurrences: 3

Context: ...=0.02,         ema_gamma_omega_range=1.0,         pad_token_id=1,         bos_token_id=0,         eos_token_id=2...

[View in documentation](configuration_mega.py_docs.md)

### `relative_positional_bias`

Occurrences: 4

Context: ...         parameters in MultiDimensionEMA.         relative_positional_bias (`str`, *optional*, defaults to `"rotary"`):     ...

[View in documentation](configuration_mega.py_docs.md)

### `shared_representation_size`

Occurrences: 4

Context: ...you intend to use the model as a decoder.         shared_representation_size (`int`, *optional*, defaults to 64):             ...

[View in documentation](configuration_mega.py_docs.md)

### `token_type_ids`

Occurrences: 1

Context: ...ts to 2):             The vocabulary size of the `token_type_ids` passed when calling [`MegaModel`]. Only used if ...

[View in documentation](configuration_mega.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...tation      Examples:      ```python     >>> from transformers import MegaConfig, MegaModel      >>> # Initializ...

[View in documentation](configuration_mega.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         ema...

[View in documentation](configuration_mega.py_docs.md)

### `type_vocab_size`

Occurrences: 4

Context: ...ion while adding support for token types.         type_vocab_size (`int`, *optional*, defaults to 2):             T...

[View in documentation](configuration_mega.py_docs.md)

### `use_cache`

Occurrences: 4

Context: ...`False`, the model is used as an encoder.         use_cache (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_mega.py_docs.md)

### `use_chunking`

Occurrences: 5

Context: ...tation of self-attention queries and keys         use_chunking (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_mega.py_docs.md)

### `use_feature_dropout`

Occurrences: 4

Context: ...ut ratio for the attention probabilities.         use_feature_dropout (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_mega.py_docs.md)

### `use_normalized_ffn`

Occurrences: 5

Context: ...ed (`True`) or standard dropout (`False`)         use_normalized_ffn (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_mega.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...onfig`] for more information.       Args:         vocab_size (`int`, *optional*, defaults to 30522):          ...

[View in documentation](configuration_mega.py_docs.md)

