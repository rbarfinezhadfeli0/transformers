# Keywords: configuration_trajectory_transformer.py

**File**: `src/transformers/models/deprecated/trajectory_transformer/configuration_trajectory_transformer.py`
**Keywords extracted**: 49

---

## Keyword Index

### `CarlCochet`

Occurrences: 4

Context: ...ion to that of the     TrajectoryTransformer     [CarlCochet/trajectory-transformer-halfcheetah-medium-v2](htt...

[View in documentation](configuration_trajectory_transformer.py_docs.md)

### `EinLinear`

Occurrences: 1

Context: ...ve slope of the kaiming initializer rectifier for EinLinear layers.         use_cache (`bool`, *optional*, de...

[View in documentation](configuration_trajectory_transformer.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...The Trajectory Transformers paper authors and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](configuration_trajectory_transformer.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ...iguration"""  from ....configuration_utils import PreTrainedConfig from ....utils import logging   logger = logging....

[View in documentation](configuration_trajectory_transformer.py_docs.md)

### `TrajectoryTransformer`

Occurrences: 5

Context: ...rmissions and # limitations under the License. """TrajectoryTransformer model configuration"""  from ....configuration_ut...

[View in documentation](configuration_trajectory_transformer.py_docs.md)

### `TrajectoryTransformerConfig`

Occurrences: 4

Context: ...g   logger = logging.get_logger(__name__)   class TrajectoryTransformerConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_trajectory_transformer.py_docs.md)

### `TrajectoryTransformerModel`

Occurrences: 4

Context: ...iguration class to store the configuration of a [`TrajectoryTransformerModel`]. It is used to     instantiate an TrajectoryTra...

[View in documentation](configuration_trajectory_transformer.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...   "num_hidden_layers": "n_layer",     }      def __init__(         self,         vocab_size=100,         ac...

[View in documentation](configuration_trajectory_transformer.py_docs.md)

### `action_dim`

Occurrences: 4

Context: ...the blocks in the trajectory transformer.         action_dim (`int`, *optional*, defaults to 6):             D...

[View in documentation](configuration_trajectory_transformer.py_docs.md)

### `action_weight`

Occurrences: 4

Context: ...en calling [`TrajectoryTransformerModel`]         action_weight (`int`, *optional*, defaults to 5):             W...

[View in documentation](configuration_trajectory_transformer.py_docs.md)

### `attn_pdrop`

Occurrences: 4

Context: ...    The dropout ratio for the embeddings.         attn_pdrop (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_trajectory_transformer.py_docs.md)

### `attribute_map`

Occurrences: 1

Context: ..._to_ignore_at_inference = ["past_key_values"]     attribute_map = {         "hidden_size": "n_embd",         "num...

[View in documentation](configuration_trajectory_transformer.py_docs.md)

### `block_size`

Occurrences: 4

Context: ... Weight of the value in the loss function         block_size (`int`, *optional*, defaults to 249):            ...

[View in documentation](configuration_trajectory_transformer.py_docs.md)

### `bos_token_id`

Occurrences: 3

Context: ...  use_cache=True,         pad_token_id=1,         bos_token_id=50256,         eos_token_id=50256,         **kwar...

[View in documentation](configuration_trajectory_transformer.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...ctoryTransformer model configuration"""  from ....configuration_utils import PreTrainedConfig from ....utils import log...

[View in documentation](configuration_trajectory_transformer.py_docs.md)

### `embd_pdrop`

Occurrences: 4

Context: ...s in the embeddings, encoder, and pooler.         embd_pdrop (`int`, *optional*, defaults to 0.1):            ...

[View in documentation](configuration_trajectory_transformer.py_docs.md)

### `eos_token_id`

Occurrences: 3

Context: ...d_token_id=1,         bos_token_id=50256,         eos_token_id=50256,         **kwargs,     ):         self.voca...

[View in documentation](configuration_trajectory_transformer.py_docs.md)

### `gelu_new`

Occurrences: 1

Context: ...g, `"gelu"`,             `"relu"`, `"selu"` and `"gelu_new"` are supported.         max_position_embeddings ...

[View in documentation](configuration_trajectory_transformer.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ... from ....utils import logging   logger = logging.get_logger(__name__)   class TrajectoryTransformerConfig(Pre...

[View in documentation](configuration_trajectory_transformer.py_docs.md)

### `hidden_act`

Occurrences: 1

Context: ...     The dropout ratio for the attention.         hidden_act (`str` or `function`, *optional*, defaults to `"g...

[View in documentation](configuration_trajectory_transformer.py_docs.md)

### `hidden_size`

Occurrences: 1

Context: ..."past_key_values"]     attribute_map = {         "hidden_size": "n_embd",         "num_attention_heads": "n_hea...

[View in documentation](configuration_trajectory_transformer.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ...just in case (e.g., 512 or 1024 or 2048).         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_trajectory_transformer.py_docs.md)

### `is_decoder`

Occurrences: 1

Context: ...all models). Only             relevant if `config.is_decoder=True`.         Example:      ```python     >>> fr...

[View in documentation](configuration_trajectory_transformer.py_docs.md)

### `kaiming_initializer_range`

Occurrences: 4

Context: ...n used by the layer normalization layers.         kaiming_initializer_range (`float, *optional*, defaults to 1):             ...

[View in documentation](configuration_trajectory_transformer.py_docs.md)

### `keys_to_ignore_at_inference`

Occurrences: 1

Context: ...""      model_type = "trajectory_transformer"     keys_to_ignore_at_inference = ["past_key_values"]     attribute_map = {      ...

[View in documentation](configuration_trajectory_transformer.py_docs.md)

### `layer_norm_eps`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         layer_norm_eps (`float`, *optional*, defaults to 1e-12):        ...

[View in documentation](configuration_trajectory_transformer.py_docs.md)

### `learning_rate`

Occurrences: 3

Context: ... attn_pdrop=0.1,         resid_pdrop=0.1,         learning_rate=0.0006,         max_position_embeddings=512,     ...

[View in documentation](configuration_trajectory_transformer.py_docs.md)

### `logging`

Occurrences: 2

Context: ...ils import PreTrainedConfig from ....utils import logging   logger = logging.get_logger(__name__)   class T...

[View in documentation](configuration_trajectory_transformer.py_docs.md)

### `max_position_embeddings`

Occurrences: 4

Context: ... `"selu"` and `"gelu_new"` are supported.         max_position_embeddings (`int`, *optional*, defaults to 512):            ...

[View in documentation](configuration_trajectory_transformer.py_docs.md)

### `model_type`

Occurrences: 1

Context: ... >>> configuration = model.config     ```"""      model_type = "trajectory_transformer"     keys_to_ignore_at_...

[View in documentation](configuration_trajectory_transformer.py_docs.md)

### `n_embd`

Occurrences: 5

Context: ...tention layer in the Transformer encoder.         n_embd (`int`, *optional*, defaults to 128):            ...

[View in documentation](configuration_trajectory_transformer.py_docs.md)

### `n_head`

Occurrences: 5

Context: ...hidden layers in the Transformer encoder.         n_head (`int`, *optional*, defaults to 4):             N...

[View in documentation](configuration_trajectory_transformer.py_docs.md)

### `n_layer`

Occurrences: 5

Context: ...       Dimension of the transition space.         n_layer (`int`, *optional*, defaults to 4):             N...

[View in documentation](configuration_trajectory_transformer.py_docs.md)

### `num_attention_heads`

Occurrences: 1

Context: ...map = {         "hidden_size": "n_embd",         "num_attention_heads": "n_head",         "num_hidden_layers": "n_layer...

[View in documentation](configuration_trajectory_transformer.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...        "num_attention_heads": "n_head",         "num_hidden_layers": "n_layer",     }      def __init__(         sel...

[View in documentation](configuration_trajectory_transformer.py_docs.md)

### `observation_dim`

Occurrences: 4

Context: ...           Dimension of the action space.         observation_dim (`int`, *optional*, defaults to 17):             ...

[View in documentation](configuration_trajectory_transformer.py_docs.md)

### `pad_token_id`

Occurrences: 3

Context: ...tializer_range=1,         use_cache=True,         pad_token_id=1,         bos_token_id=50256,         eos_token_...

[View in documentation](configuration_trajectory_transformer.py_docs.md)

### `past_key_values`

Occurrences: 1

Context: ..._transformer"     keys_to_ignore_at_inference = ["past_key_values"]     attribute_map = {         "hidden_size": "n...

[View in documentation](configuration_trajectory_transformer.py_docs.md)

### `resid_pdrop`

Occurrences: 4

Context: ...lity of the embeddings and hidden states.         resid_pdrop (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_trajectory_transformer.py_docs.md)

### `reward_weight`

Occurrences: 4

Context: ...Weight of the action in the loss function         reward_weight (`int`, *optional*, defaults to 1):             W...

[View in documentation](configuration_trajectory_transformer.py_docs.md)

### `trajectory_transformer`

Occurrences: 1

Context: ...tion = model.config     ```"""      model_type = "trajectory_transformer"     keys_to_ignore_at_inference = ["past_key_val...

[View in documentation](configuration_trajectory_transformer.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...ue`.         Example:      ```python     >>> from transformers import TrajectoryTransformerConfig, TrajectoryTra...

[View in documentation](configuration_trajectory_transformer.py_docs.md)

### `transition_dim`

Occurrences: 4

Context: ...      Dimension of the observation space.         transition_dim (`int`, *optional*, defaults to 25):             ...

[View in documentation](configuration_trajectory_transformer.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         lay...

[View in documentation](configuration_trajectory_transformer.py_docs.md)

### `use_cache`

Occurrences: 4

Context: ...itializer rectifier for EinLinear layers.         use_cache (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_trajectory_transformer.py_docs.md)

### `value_weight`

Occurrences: 4

Context: ...Weight of the reward in the loss function         value_weight (`int`, *optional*, defaults to 1):             W...

[View in documentation](configuration_trajectory_transformer.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...onfig`] for more information.       Args:         vocab_size (`int`, *optional*, defaults to 100):            ...

[View in documentation](configuration_trajectory_transformer.py_docs.md)

