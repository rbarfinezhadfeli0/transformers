# Keywords: configuration_evolla.py

**File**: `src/transformers/models/evolla/configuration_evolla.py`
**Keywords extracted**: 63

---

## Keyword Index

### `EvollaConfig`

Occurrences: 4

Context: ...       self.token_dropout = token_dropout   class EvollaConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_evolla.py_docs.md)

### `EvollaModel`

Occurrences: 6

Context: ...        by the `inputs_ids` passed when calling [`EvollaModel`].         mask_token_id (`int`, *optional*, defa...

[View in documentation](configuration_evolla.py_docs.md)

### `EvollaSaProtProteinEncoder`

Occurrences: 1

Context: ...iguration class to store the configuration of a [`EvollaSaProtProteinEncoder`]. It is used to instantiate a     SaProt model a...

[View in documentation](configuration_evolla.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...tional Learning Lab (Fajie Yuan Lab) team and the HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](configuration_evolla.py_docs.md)

### `Optional`

Occurrences: 30

Context: ...Evolla model configuration"""  from typing import Optional  from ...configuration_utils import PreTrainedCon...

[View in documentation](configuration_evolla.py_docs.md)

### `PreTrainedConfig`

Occurrences: 7

Context: ...port Optional  from ...configuration_utils import PreTrainedConfig from ...modeling_rope_utils import RopeParameters...

[View in documentation](configuration_evolla.py_docs.md)

### `RopeParameters`

Occurrences: 3

Context: ...eTrainedConfig from ...modeling_rope_utils import RopeParameters, rope_config_validation, standardize_rope_params ...

[View in documentation](configuration_evolla.py_docs.md)

### `SaProt`

Occurrences: 1

Context: ...ProteinEncoder`]. It is used to instantiate a     SaProt model according to the specified arguments, defin...

[View in documentation](configuration_evolla.py_docs.md)

### `SaProtConfig`

Occurrences: 5

Context: ...g   logger = logging.get_logger(__name__)   class SaProtConfig(PreTrainedConfig):     r"""This is the configurat...

[View in documentation](configuration_evolla.py_docs.md)

### `__init__`

Occurrences: 4

Context: ...tokens in the protein sequence model."""      def __init__(         self,         vocab_size=446,         ma...

[View in documentation](configuration_evolla.py_docs.md)

### `aligner_attention_probs_dropout_prob`

Occurrences: 4

Context: ...Whether to use bias in the aligner layer.         aligner_attention_probs_dropout_prob (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_evolla.py_docs.md)

### `aligner_enable_bias`

Occurrences: 4

Context: ...The FFN multiplier for the aligner layer.         aligner_enable_bias (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_evolla.py_docs.md)

### `aligner_ffn_mult`

Occurrences: 4

Context: ...    Whether to use bias in the MLP layer.         aligner_ffn_mult (`int`, *optional*, defaults to 4):             T...

[View in documentation](configuration_evolla.py_docs.md)

### `aligner_num_add_layers`

Occurrences: 4

Context: ...ntion probabilities in the aligner layer.         aligner_num_add_layers (`int`, *optional*, defaults to 8):             T...

[View in documentation](configuration_evolla.py_docs.md)

### `attention_bias`

Occurrences: 4

Context: ...or for the RoPE layer in the llama model.         attention_bias (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_evolla.py_docs.md)

### `attention_dropout`

Occurrences: 4

Context: ...ether to use bias in the attention layer.         attention_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_evolla.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 4

Context: ...den layers in the protein sequence model.         attention_probs_dropout_prob (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_evolla.py_docs.md)

### `bos_token_id`

Occurrences: 4

Context: ...           The id of the *padding* token.         bos_token_id (`int`, *optional*, defaults to 128000):         ...

[View in documentation](configuration_evolla.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...guration"""  from typing import Optional  from ...configuration_utils import PreTrainedConfig from ...modeling_rope_uti...

[View in documentation](configuration_evolla.py_docs.md)

### `emb_layer_norm_before`

Occurrences: 4

Context: .... Currently only `"rotary"` is supported.         emb_layer_norm_before (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_evolla.py_docs.md)

### `eos_token_id`

Occurrences: 4

Context: ... id of the *beginning-of-sequence* token.         eos_token_id (`int`, *optional*, defaults to 128009):         ...

[View in documentation](configuration_evolla.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...s from ...utils import logging   logger = logging.get_logger(__name__)   class SaProtConfig(PreTrainedConfig):...

[View in documentation](configuration_evolla.py_docs.md)

### `hidden_act`

Occurrences: 4

Context: ... each attention layer in the llama model.         hidden_act (`str` or `function`, *optional*, defaults to `"s...

[View in documentation](configuration_evolla.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 4

Context: ...ate layers in the protein sequence model.         hidden_dropout_prob (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_evolla.py_docs.md)

### `hidden_size`

Occurrences: 8

Context: ...ing* token in the protein sequence model.         hidden_size (`int`, *optional*, defaults to 1280):           ...

[View in documentation](configuration_evolla.py_docs.md)

### `initializer_range`

Occurrences: 7

Context: ....1,         max_position_embeddings=1026,         initializer_range=0.02,         layer_norm_eps=1e-05,         posit...

[View in documentation](configuration_evolla.py_docs.md)

### `inputs_ids`

Occurrences: 2

Context: ...okens that can be represented             by the `inputs_ids` passed when calling [`EvollaModel`].         mas...

[View in documentation](configuration_evolla.py_docs.md)

### `intermediate_size`

Occurrences: 8

Context: ...tion layer in the protein sequence model.         intermediate_size (`int`, *optional*, defaults to 5120):           ...

[View in documentation](configuration_evolla.py_docs.md)

### `layer_norm_eps`

Occurrences: 4

Context: ...just in case (e.g., 512 or 1024 or 2048).         layer_norm_eps (`float`, *optional*, defaults to 1e-05):        ...

[View in documentation](configuration_evolla.py_docs.md)

### `logging`

Occurrences: 2

Context: ...ion, standardize_rope_params from ...utils import logging   logger = logging.get_logger(__name__)   class S...

[View in documentation](configuration_evolla.py_docs.md)

### `mask_token_id`

Occurrences: 4

Context: ...ids` passed when calling [`EvollaModel`].         mask_token_id (`int`, *optional*, defaults to 4):             T...

[View in documentation](configuration_evolla.py_docs.md)

### `max_position_embeddings`

Occurrences: 8

Context: ...babilities in the protein sequence model.         max_position_embeddings (`int`, *optional*, defaults to 1026):           ...

[View in documentation](configuration_evolla.py_docs.md)

### `mlp_bias`

Occurrences: 4

Context: ...he dropout ratio for the attention layer.         mlp_bias (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_evolla.py_docs.md)

### `model_type`

Occurrences: 1

Context: ... >>> configuration = model.config     ```"""      model_type = "EvollaModel"     sub_configs = {"protein_encod...

[View in documentation](configuration_evolla.py_docs.md)

### `modeling_rope_utils`

Occurrences: 1

Context: ...nfiguration_utils import PreTrainedConfig from ...modeling_rope_utils import RopeParameters, rope_config_validation, st...

[View in documentation](configuration_evolla.py_docs.md)

### `num_attention_heads`

Occurrences: 8

Context: ...den layers in the protein sequence model.         num_attention_heads (`int`, *optional*, defaults to 20):             ...

[View in documentation](configuration_evolla.py_docs.md)

### `num_hidden_layers`

Occurrences: 8

Context: ...quence model layers and the pooler layer.         num_hidden_layers (`int`, *optional*, defaults to 33):             ...

[View in documentation](configuration_evolla.py_docs.md)

### `num_key_value_heads`

Occurrences: 4

Context: ... each attention layer in the llama model.         num_key_value_heads (`int`, *optional*, defaults to 8):             N...

[View in documentation](configuration_evolla.py_docs.md)

### `pad_token_id`

Occurrences: 8

Context: ...ask* token in the protein sequence model.         pad_token_id (`int`, *optional*, defaults to 1):             T...

[View in documentation](configuration_evolla.py_docs.md)

### `position_embedding_type`

Occurrences: 4

Context: ...tion layer in the protein sequence model.         position_embedding_type (`str`, *optional*, defaults to `"rotary"`):     ...

[View in documentation](configuration_evolla.py_docs.md)

### `protein_encoder_config`

Occurrences: 8

Context: ...Config`] for more information.      Args:         protein_encoder_config (`dict`, *optional*):             Dictionary of c...

[View in documentation](configuration_evolla.py_docs.md)

### `resampler_depth`

Occurrences: 4

Context: ... additional layers for the aligner layer.         resampler_depth (`int`, *optional*, defaults to 6):             T...

[View in documentation](configuration_evolla.py_docs.md)

### `resampler_dim_head`

Occurrences: 4

Context: ...f the resampler layer in the llama model.         resampler_dim_head (`int`, *optional*, defaults to 64):             ...

[View in documentation](configuration_evolla.py_docs.md)

### `resampler_ff_mult`

Occurrences: 4

Context: ...n the resampler layer in the llama model.         resampler_ff_mult (`int`, *optional*, defaults to 4):             T...

[View in documentation](configuration_evolla.py_docs.md)

### `resampler_heads`

Occurrences: 4

Context: ...n the resampler layer in the llama model.         resampler_heads (`int`, *optional*, defaults to 8):             T...

[View in documentation](configuration_evolla.py_docs.md)

### `resampler_num_latents`

Occurrences: 4

Context: ...n the resampler layer in the llama model.         resampler_num_latents (`int`, *optional*, defaults to 64):             ...

[View in documentation](configuration_evolla.py_docs.md)

### `rms_norm_eps`

Occurrences: 4

Context: ...just in case (e.g., 512 or 1024 or 2048).         rms_norm_eps (`float`, *optional*, defaults to 1e-05):        ...

[View in documentation](configuration_evolla.py_docs.md)

### `rope_config_validation`

Occurrences: 2

Context: ...rom ...modeling_rope_utils import RopeParameters, rope_config_validation, standardize_rope_params from ...utils import log...

[View in documentation](configuration_evolla.py_docs.md)

### `rope_parameters`

Occurrences: 5

Context: ...or the RMS-norm layer in the llama model.         rope_parameters (`float`, *optional*):             The scaling fa...

[View in documentation](configuration_evolla.py_docs.md)

### `rope_scaling`

Occurrences: 4

Context: ...ff_mult = resampler_ff_mult         # Try to set `rope_scaling` if available, otherwise use `rope_parameters`   ...

[View in documentation](configuration_evolla.py_docs.md)

### `rope_theta`

Occurrences: 4

Context: ... of rotary position embeddings parameters         rope_theta = kwargs.get("rope_theta", 500000.0)         stan...

[View in documentation](configuration_evolla.py_docs.md)

### `standardize_rope_params`

Occurrences: 2

Context: ...ls import RopeParameters, rope_config_validation, standardize_rope_params from ...utils import logging   logger = logging.g...

[View in documentation](configuration_evolla.py_docs.md)

### `sub_configs`

Occurrences: 1

Context: ...ig     ```"""      model_type = "EvollaModel"     sub_configs = {"protein_encoder_config": SaProtConfig}      d...

[View in documentation](configuration_evolla.py_docs.md)

### `tie_word_embeddings`

Occurrences: 6

Context: ...lues attentions (not used by all models).         tie_word_embeddings (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_evolla.py_docs.md)

### `token_dropout`

Occurrences: 4

Context: ... embedding in the protein sequence model.         token_dropout (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_evolla.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...ddings.      Example:      ```python     >>> from transformers import EvollaModel, EvollaConfig      >>> # Initi...

[View in documentation](configuration_evolla.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         pad...

[View in documentation](configuration_evolla.py_docs.md)

### `typing`

Occurrences: 1

Context: ...e License. """Evolla model configuration"""  from typing import Optional  from ...configuration_utils impo...

[View in documentation](configuration_evolla.py_docs.md)

### `use_cache`

Occurrences: 4

Context: ...   The id of the *end-of-sequence* token.         use_cache (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_evolla.py_docs.md)

### `vocab_size`

Occurrences: 8

Context: ...Config`] for more information.      Args:         vocab_size (`int`, *optional*, defaults to 446):            ...

[View in documentation](configuration_evolla.py_docs.md)

