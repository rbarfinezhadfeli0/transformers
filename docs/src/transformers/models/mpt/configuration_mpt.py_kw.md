# Keywords: configuration_mpt.py

**File**: `src/transformers/models/mpt/configuration_mpt.py`
**Keywords extracted**: 58

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2023 HuggingFace Inc. team and MosaicML NLP team. # # Licensed und...

[View in documentation](configuration_mpt.py_docs.md)

### `MptAttention`

Occurrences: 1

Context: ...iguration class to store the configuration of a [`MptAttention`] class. It is used to instantiate     attention ...

[View in documentation](configuration_mpt.py_docs.md)

### `MptAttentionConfig`

Occurrences: 5

Context: ...g   logger = logging.get_logger(__name__)   class MptAttentionConfig(PreTrainedConfig):     """     This is the config...

[View in documentation](configuration_mpt.py_docs.md)

### `MptConfig`

Occurrences: 4

Context: ...on`. Received: {attn_type}"             )   class MptConfig(PreTrainedConfig):     """     This is the config...

[View in documentation](configuration_mpt.py_docs.md)

### `MptModel`

Occurrences: 4

Context: ...iguration class to store the configuration of a [`MptModel`]. It is used to instantiate a Mpt model     acco...

[View in documentation](configuration_mpt.py_docs.md)

### `Optional`

Occurrences: 2

Context: ...ense. """Mpt configuration"""  from typing import Optional, Union  from ...configuration_utils import PreTra...

[View in documentation](configuration_mpt.py_docs.md)

### `PreTrainedConfig`

Occurrences: 7

Context: ...tional, Union  from ...configuration_utils import PreTrainedConfig from ...utils import logging   logger = logging.g...

[View in documentation](configuration_mpt.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...tion", "multiquery_attention"]:             raise ValueError(                 f"`attn_type` has to be either `...

[View in documentation](configuration_mpt.py_docs.md)

### `__init__`

Occurrences: 4

Context: ..."""      base_config_key = "attn_config"      def __init__(         self,         attn_type="multihead_atten...

[View in documentation](configuration_mpt.py_docs.md)

### `alibi_bias_max`

Occurrences: 4

Context: ...ibi bias instead of positional embedding.         alibi_bias_max (`int`, *optional*, defaults to 8):             T...

[View in documentation](configuration_mpt.py_docs.md)

### `attn_config`

Occurrences: 11

Context: ...f the alibi bias.     """      base_config_key = "attn_config"      def __init__(         self,         attn_ty...

[View in documentation](configuration_mpt.py_docs.md)

### `attn_impl`

Occurrences: 4

Context: ...out probability for the attention layers.         attn_impl (`str`, *optional*, defaults to `"torch"`):      ...

[View in documentation](configuration_mpt.py_docs.md)

### `attn_pdrop`

Occurrences: 4

Context: ...ad_attention"`, `"multiquery_attention"`.         attn_pdrop (`float`, *optional*, defaults to `0.0`):        ...

[View in documentation](configuration_mpt.py_docs.md)

### `attn_type`

Occurrences: 7

Context: ...Config`] for more information.      Args:         attn_type (`str`, *optional*, defaults to `"multihead_atten...

[View in documentation](configuration_mpt.py_docs.md)

### `attn_uses_sequence_id`

Occurrences: 4

Context: ... queries and keys in the attention layer.         attn_uses_sequence_id (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_mpt.py_docs.md)

### `attribute_map`

Occurrences: 1

Context: ...configs = {"attn_config": MptAttentionConfig}     attribute_map = {         "num_attention_heads": "n_heads",    ...

[View in documentation](configuration_mpt.py_docs.md)

### `base_config_key`

Occurrences: 1

Context: ...The maximum value of the alibi bias.     """      base_config_key = "attn_config"      def __init__(         self, ...

[View in documentation](configuration_mpt.py_docs.md)

### `clip_qkv`

Occurrences: 4

Context: ...e of `"torch"`, `"flash"`, or `"triton"`.         clip_qkv (`float`, *optional*):             If not `None`,...

[View in documentation](configuration_mpt.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...n"""  from typing import Optional, Union  from ...configuration_utils import PreTrainedConfig from ...utils import logg...

[View in documentation](configuration_mpt.py_docs.md)

### `d_model`

Occurrences: 5

Context: ...onfig`] for more information.       Args:         d_model (`int`, *optional*, defaults to 2048):           ...

[View in documentation](configuration_mpt.py_docs.md)

### `emb_pdrop`

Occurrences: 4

Context: ...to use in the layer normalization layers.         emb_pdrop (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_mpt.py_docs.md)

### `embedding_fraction`

Occurrences: 4

Context: ... This             argument is deprecated.         embedding_fraction (`float`, *optional*, defaults to 1.0):          ...

[View in documentation](configuration_mpt.py_docs.md)

### `expansion_ratio`

Occurrences: 4

Context: ...hidden layers in the Transformer encoder.         expansion_ratio (`int`, *optional*, defaults to 4):             T...

[View in documentation](configuration_mpt.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g from ...utils import logging   logger = logging.get_logger(__name__)   class MptAttentionConfig(PreTrainedCo...

[View in documentation](configuration_mpt.py_docs.md)

### `hidden_size`

Occurrences: 2

Context: ...e. If `None`, will default to             `1/sqrt(hidden_size)`.         prefix_lm (`bool`, *optional*, default...

[View in documentation](configuration_mpt.py_docs.md)

### `init_device`

Occurrences: 4

Context: ...o configure the model's attention module.         init_device (`str`, *optional*, defaults to `"cpu"`):        ...

[View in documentation](configuration_mpt.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ...lues attentions (not used by all models).         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_mpt.py_docs.md)

### `inputs_ids`

Occurrences: 1

Context: ...okens that can be represented by             the `inputs_ids` passed when calling [`MptModel`]. Check [this   ...

[View in documentation](configuration_mpt.py_docs.md)

### `layer_norm_epsilon`

Occurrences: 4

Context: ...on output before combining with residual.         layer_norm_epsilon (`float`, *optional*, defaults to 1e-05):        ...

[View in documentation](configuration_mpt.py_docs.md)

### `learned_pos_emb`

Occurrences: 4

Context: ...pout probability for the embedding layer.         learned_pos_emb (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_mpt.py_docs.md)

### `logging`

Occurrences: 4

Context: ...tils import PreTrainedConfig from ...utils import logging   logger = logging.get_logger(__name__)   class M...

[View in documentation](configuration_mpt.py_docs.md)

### `logit_scale`

Occurrences: 4

Context: ...ation. Defined for backward compatibility         logit_scale (`float`, *optional*):             If not None, s...

[View in documentation](configuration_mpt.py_docs.md)

### `low_precision_layernorm`

Occurrences: 2

Context: ...      norm_type (`str`, *optional*, defaults to `"low_precision_layernorm"`):             Type of layer norm to use. All MP...

[View in documentation](configuration_mpt.py_docs.md)

### `max_seq_len`

Occurrences: 4

Context: ...he ratio of the up/down scale in the MLP.         max_seq_len (`int`, *optional*, defaults to 2048):           ...

[View in documentation](configuration_mpt.py_docs.md)

### `model_type`

Occurrences: 1

Context: ...configuration = model.config     ```     """      model_type = "mpt"     sub_configs = {"attn_config": MptAtte...

[View in documentation](configuration_mpt.py_docs.md)

### `multihead_attention`

Occurrences: 5

Context: ...      attn_type (`str`, *optional*, defaults to `"multihead_attention"`):             type of attention to use. Options...

[View in documentation](configuration_mpt.py_docs.md)

### `multiquery_attention`

Occurrences: 3

Context: ...ntion to use. Options: `"multihead_attention"`, `"multiquery_attention"`.         attn_pdrop (`float`, *optional*, defau...

[View in documentation](configuration_mpt.py_docs.md)

### `n_heads`

Occurrences: 5

Context: ...lity of the embeddings and hidden states.         n_heads (`int`, *optional*, defaults to 16):             ...

[View in documentation](configuration_mpt.py_docs.md)

### `n_layers`

Occurrences: 5

Context: ...tention layer in the Transformer encoder.         n_layers (`int`, *optional*, defaults to 24):             ...

[View in documentation](configuration_mpt.py_docs.md)

### `no_bias`

Occurrences: 4

Context: ...not None, scale the logits by this value.         no_bias (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_mpt.py_docs.md)

### `norm_type`

Occurrences: 4

Context: ... the gradients of the embedding layer by.         norm_type (`str`, *optional*, defaults to `"low_precision_l...

[View in documentation](configuration_mpt.py_docs.md)

### `num_attention_heads`

Occurrences: 1

Context: ...ptAttentionConfig}     attribute_map = {         "num_attention_heads": "n_heads",         "hidden_size": "d_model",   ...

[View in documentation](configuration_mpt.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...eads",         "hidden_size": "d_model",         "num_hidden_layers": "n_layers",     }      def __init__(         se...

[View in documentation](configuration_mpt.py_docs.md)

### `prefix_lm`

Occurrences: 4

Context: ...ult to             `1/sqrt(hidden_size)`.         prefix_lm (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_mpt.py_docs.md)

### `prefix_mask`

Occurrences: 1

Context: ...e as a Prefix LM. This requires passing an extra `prefix_mask` argument             which indicates which token...

[View in documentation](configuration_mpt.py_docs.md)

### `qk_ln`

Occurrences: 4

Context: ... outside the prefix use causal attention.         qk_ln (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_mpt.py_docs.md)

### `resid_pdrop`

Occurrences: 4

Context: ...           `vocab_size` has been defined.         resid_pdrop (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_mpt.py_docs.md)

### `softmax_scale`

Occurrences: 4

Context: ...ues in the attention layer to this value.         softmax_scale (`float`, *optional*):             If not `None`,...

[View in documentation](configuration_mpt.py_docs.md)

### `sub_configs`

Occurrences: 1

Context: ...onfig     ```     """      model_type = "mpt"     sub_configs = {"attn_config": MptAttentionConfig}     attribu...

[View in documentation](configuration_mpt.py_docs.md)

### `token_type_ids`

Occurrences: 3

Context: ...o restrict attention to tokens that have the same token_type_ids. When the model is in `train`             mode, t...

[View in documentation](configuration_mpt.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...trices.      Example:      ```python     >>> from transformers import MptConfig, MptModel      >>> # Initializin...

[View in documentation](configuration_mpt.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.      Exampl...

[View in documentation](configuration_mpt.py_docs.md)

### `trust_remote_code`

Occurrences: 1

Context: ...dels that are hosted on the Hub (previously with `trust_remote_code=True`).      Configuration objects inherit from [...

[View in documentation](configuration_mpt.py_docs.md)

### `typing`

Occurrences: 1

Context: ... under the License. """Mpt configuration"""  from typing import Optional, Union  from ...configuration_uti...

[View in documentation](configuration_mpt.py_docs.md)

### `use_cache`

Occurrences: 4

Context: ...d for backward             compatibility.         use_cache (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_mpt.py_docs.md)

### `vocab_size`

Occurrences: 5

Context: ...The maximum sequence length of the model.         vocab_size (`int`, *optional*, defaults to 50368):          ...

[View in documentation](configuration_mpt.py_docs.md)

