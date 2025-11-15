# Keywords: modular_glm4_moe.py

**File**: `src/transformers/models/glm4_moe/modular_glm4_moe.py`
**Keywords extracted**: 101

---

## Keyword Index

### `CohereAttention`

Occurrences: 2

Context: ...port logging from ..cohere.modeling_cohere import CohereAttention from ..deepseek_v3.modeling_deepseek_v3 import ( ...

[View in documentation](modular_glm4_moe.py_docs.md)

### `Glm4MoeAttention`

Occurrences: 1

Context: ...ryEmbedding(GlmRotaryEmbedding):     pass   class Glm4MoeAttention(CohereAttention):     def __init__(self, config: ...

[View in documentation](modular_glm4_moe.py_docs.md)

### `Glm4MoeConfig`

Occurrences: 6

Context: ...a   logger = logging.get_logger(__name__)   class Glm4MoeConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](modular_glm4_moe.py_docs.md)

### `Glm4MoeDecoderLayer`

Occurrences: 1

Context: ...m4MoeRMSNorm(DeepseekV3RMSNorm):     pass   class Glm4MoeDecoderLayer(DeepseekV3DecoderLayer):     pass   class Glm4Moe...

[View in documentation](modular_glm4_moe.py_docs.md)

### `Glm4MoeForCausalLM`

Occurrences: 2

Context: ...l\.layers\.92.*", r"model\.layers\.46.*"]   class Glm4MoeForCausalLM(DeepseekV3ForCausalLM):     pass   __all__ = [   ...

[View in documentation](modular_glm4_moe.py_docs.md)

### `Glm4MoeMLP`

Occurrences: 1

Context: ...m(self.head_dim, eps=config.rms_norm_eps)   class Glm4MoeMLP(DeepseekV3MLP):     pass   class Glm4MoeTopkRoute...

[View in documentation](modular_glm4_moe.py_docs.md)

### `Glm4MoeModel`

Occurrences: 6

Context: ...iguration class to store the configuration of a [`Glm4MoeModel`]. It is used to instantiate a     Glm4Moe model ...

[View in documentation](modular_glm4_moe.py_docs.md)

### `Glm4MoePreTrainedModel`

Occurrences: 2

Context: ...erLayer(DeepseekV3DecoderLayer):     pass   class Glm4MoePreTrainedModel(DeepseekV3PreTrainedModel):     _can_compile_full...

[View in documentation](modular_glm4_moe.py_docs.md)

### `Glm4MoeRMSNorm`

Occurrences: 3

Context: ...   if self.use_qk_norm:             self.q_norm = Glm4MoeRMSNorm(self.head_dim, eps=config.rms_norm_eps)          ...

[View in documentation](modular_glm4_moe.py_docs.md)

### `Glm4MoeRotaryEmbedding`

Occurrences: 1

Context: ...beddings,             **kwargs,         )   class Glm4MoeRotaryEmbedding(GlmRotaryEmbedding):     pass   class Glm4MoeAtte...

[View in documentation](modular_glm4_moe.py_docs.md)

### `Glm4MoeTopkRouter`

Occurrences: 1

Context: ...class Glm4MoeMLP(DeepseekV3MLP):     pass   class Glm4MoeTopkRouter(DeepseekV3TopkRouter):     def __init__(self, con...

[View in documentation](modular_glm4_moe.py_docs.md)

### `GlmRotaryEmbedding`

Occurrences: 2

Context: ...eekV3TopkRouter, ) from ..glm.modeling_glm import GlmRotaryEmbedding from ..gpt_neox.modeling_gpt_neox import apply_ro...

[View in documentation](modular_glm4_moe.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...=utf-8 # Copyright 2025 The ZhipuAI Inc. team and HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modular_glm4_moe.py_docs.md)

### `Optional`

Occurrences: 28

Context: ...""PyTorch GLM-4-MOE model."""  from typing import Optional  import torch from torch import nn  from ...confi...

[View in documentation](modular_glm4_moe.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ...rch import nn  from ...configuration_utils import PreTrainedConfig from ...modeling_rope_utils import RopeParameters...

[View in documentation](modular_glm4_moe.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch GLM-4-MOE model."""  from typing import Optional ...

[View in documentation](modular_glm4_moe.py_docs.md)

### `RopeParameters`

Occurrences: 4

Context: ...eTrainedConfig from ...modeling_rope_utils import RopeParameters, rope_config_validation, standardize_rope_params ...

[View in documentation](modular_glm4_moe.py_docs.md)

### `__init__`

Occurrences: 6

Context: ...ocal_experts": "n_routed_experts",     }      def __init__(         self,         vocab_size: Optional[int] ...

[View in documentation](modular_glm4_moe.py_docs.md)

### `apply_rotary_pos_emb`

Occurrences: 1

Context: ...mbedding from ..gpt_neox.modeling_gpt_neox import apply_rotary_pos_emb  # noqa   logger = logging.get_logger(__name__)  ...

[View in documentation](modular_glm4_moe.py_docs.md)

### `attention_bias`

Occurrences: 7

Context: ...   with longer `max_position_embeddings`.         attention_bias (`bool`, defaults to `False`, *optional*, default...

[View in documentation](modular_glm4_moe.py_docs.md)

### `attention_dropout`

Occurrences: 6

Context: ... projection layers during self-attention.         attention_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](modular_glm4_moe.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ..._embeds"]),         "layers": (["hidden_states", "attention_mask"], ["hidden_states"]),         "norm": (["hidden_...

[View in documentation](modular_glm4_moe.py_docs.md)

### `attribute_map`

Occurrences: 1

Context: ...(["hidden_states"], ["hidden_states"]),     }     attribute_map = {         "num_local_experts": "n_routed_expert...

[View in documentation](modular_glm4_moe.py_docs.md)

### `base_model_pp_plan`

Occurrences: 1

Context: ...   "layers.*.mlp.down_proj": "rowwise",     }     base_model_pp_plan = {         "embed_tokens": (["input_ids"], ["inp...

[View in documentation](modular_glm4_moe.py_docs.md)

### `base_model_tp_plan`

Occurrences: 1

Context: ...tensor parallel plan for base model `Glm4Moe`     base_model_tp_plan = {         "layers.*.self_attn.q_proj": "colwise...

[View in documentation](modular_glm4_moe.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...ional  import torch from torch import nn  from ...configuration_utils import PreTrainedConfig from ...modeling_rope_uti...

[View in documentation](modular_glm4_moe.py_docs.md)

### `down_proj`

Occurrences: 2

Context: ...proj": "colwise",         "layers.*.mlp.experts.*.down_proj": "rowwise",         "layers.*.mlp.gate_proj": "c...

[View in documentation](modular_glm4_moe.py_docs.md)

### `e_score_correction_bias`

Occurrences: 1

Context: ...nfig.hidden_size)))         self.register_buffer("e_score_correction_bias", torch.zeros((self.n_routed_experts), dtype=torc...

[View in documentation](modular_glm4_moe.py_docs.md)

### `embed_tokens`

Occurrences: 1

Context: ...wwise",     }     base_model_pp_plan = {         "embed_tokens": (["input_ids"], ["inputs_embeds"]),         "la...

[View in documentation](modular_glm4_moe.py_docs.md)

### `first_k_dense_replace`

Occurrences: 4

Context: ...erts is only within `topk_group` groups).         first_k_dense_replace (`int`, *optional*, defaults to 1):             N...

[View in documentation](modular_glm4_moe.py_docs.md)

### `gate_proj`

Occurrences: 2

Context: ...proj": "rowwise",         "layers.*.mlp.experts.*.gate_proj": "colwise",         "layers.*.mlp.experts.*.up_p...

[View in documentation](modular_glm4_moe.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...t apply_rotary_pos_emb  # noqa   logger = logging.get_logger(__name__)   class Glm4MoeConfig(PreTrainedConfig)...

[View in documentation](modular_glm4_moe.py_docs.md)

### `gpt_neox`

Occurrences: 1

Context: ...glm.modeling_glm import GlmRotaryEmbedding from ..gpt_neox.modeling_gpt_neox import apply_rotary_pos_emb  # ...

[View in documentation](modular_glm4_moe.py_docs.md)

### `head_dim`

Occurrences: 9

Context: ...g         self.layer_idx = layer_idx         self.head_dim = getattr(config, "head_dim", config.hidden_size ...

[View in documentation](modular_glm4_moe.py_docs.md)

### `hidden_act`

Occurrences: 4

Context: ... is not specified, will default to `32`.          hidden_act (`str` or `function`, *optional*, defaults to `"s...

[View in documentation](modular_glm4_moe.py_docs.md)

### `hidden_size`

Occurrences: 10

Context: ...ids` passed when calling [`Glm4MoeModel`]         hidden_size (`int`, *optional*, defaults to 4096):           ...

[View in documentation](modular_glm4_moe.py_docs.md)

### `hidden_states`

Occurrences: 4

Context: ...t_ids"], ["inputs_embeds"]),         "layers": (["hidden_states", "attention_mask"], ["hidden_states"]),         ...

[View in documentation](modular_glm4_moe.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ... that this model might ever be used with.         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](modular_glm4_moe.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ...base_model_pp_plan = {         "embed_tokens": (["input_ids"], ["inputs_embeds"]),         "layers": (["hidde...

[View in documentation](modular_glm4_moe.py_docs.md)

### `inputs_embeds`

Occurrences: 1

Context: ...lan = {         "embed_tokens": (["input_ids"], ["inputs_embeds"]),         "layers": (["hidden_states", "attenti...

[View in documentation](modular_glm4_moe.py_docs.md)

### `inputs_ids`

Occurrences: 1

Context: ...okens that can be represented by the             `inputs_ids` passed when calling [`Glm4MoeModel`]         hid...

[View in documentation](modular_glm4_moe.py_docs.md)

### `intermediate_size`

Occurrences: 4

Context: ... Dimension of the hidden representations.         intermediate_size (`int`, *optional*, defaults to 10944):          ...

[View in documentation](modular_glm4_moe.py_docs.md)

### `is_causal`

Occurrences: 1

Context: ...n_dropout = config.attention_dropout         self.is_causal = True          self.q_proj = nn.Linear(         ...

[View in documentation](modular_glm4_moe.py_docs.md)

### `is_decoder`

Occurrences: 1

Context: ...all models). Only             relevant if `config.is_decoder=True`.         tie_word_embeddings (`bool`, *opti...

[View in documentation](modular_glm4_moe.py_docs.md)

### `k_norm`

Occurrences: 1

Context: ...ad_dim, eps=config.rms_norm_eps)             self.k_norm = Glm4MoeRMSNorm(self.head_dim, eps=config.rms_no...

[View in documentation](modular_glm4_moe.py_docs.md)

### `k_proj`

Occurrences: 2

Context: ...n.q_proj": "colwise",         "layers.*.self_attn.k_proj": "colwise",         "layers.*.self_attn.v_proj":...

[View in documentation](modular_glm4_moe.py_docs.md)

### `key_value`

Occurrences: 1

Context: ...defaults to 8):             This is the number of key_value heads that should be used to implement Grouped Qu...

[View in documentation](modular_glm4_moe.py_docs.md)

### `keys_to_ignore_at_inference`

Occurrences: 1

Context: ...onfig     ```"""      model_type = "glm4_moe"     keys_to_ignore_at_inference = ["past_key_values"]      # Default tensor paral...

[View in documentation](modular_glm4_moe.py_docs.md)

### `layer_idx`

Occurrences: 3

Context: ...n):     def __init__(self, config: Glm4MoeConfig, layer_idx: Optional[int] = None):         nn.Module.__init_...

[View in documentation](modular_glm4_moe.py_docs.md)

### `lm_head`

Occurrences: 1

Context: ...ers(embed->dense->dense->...->dense->moe->moe...->lm_head).                                                ...

[View in documentation](modular_glm4_moe.py_docs.md)

### `logging`

Occurrences: 2

Context: ...ion, standardize_rope_params from ...utils import logging from ..cohere.modeling_cohere import CohereAttent...

[View in documentation](modular_glm4_moe.py_docs.md)

### `max_position_embeddings`

Occurrences: 5

Context: ...tion (function or string) in the decoder.         max_position_embeddings (`int`, *optional*, defaults to 131072):         ...

[View in documentation](modular_glm4_moe.py_docs.md)

### `model_type`

Occurrences: 1

Context: ... >>> configuration = model.config     ```"""      model_type = "glm4_moe"     keys_to_ignore_at_inference = ["...

[View in documentation](modular_glm4_moe.py_docs.md)

### `modeling_cohere`

Occurrences: 1

Context: ...params from ...utils import logging from ..cohere.modeling_cohere import CohereAttention from ..deepseek_v3.modelin...

[View in documentation](modular_glm4_moe.py_docs.md)

### `modeling_glm`

Occurrences: 1

Context: ...V3RMSNorm,     DeepseekV3TopkRouter, ) from ..glm.modeling_glm import GlmRotaryEmbedding from ..gpt_neox.modelin...

[View in documentation](modular_glm4_moe.py_docs.md)

### `modeling_gpt_neox`

Occurrences: 1

Context: ...ing_glm import GlmRotaryEmbedding from ..gpt_neox.modeling_gpt_neox import apply_rotary_pos_emb  # noqa   logger = lo...

[View in documentation](modular_glm4_moe.py_docs.md)

### `modeling_rope_utils`

Occurrences: 1

Context: ...nfiguration_utils import PreTrainedConfig from ...modeling_rope_utils import RopeParameters, rope_config_validation, st...

[View in documentation](modular_glm4_moe.py_docs.md)

### `moe_intermediate_size`

Occurrences: 4

Context: ...ut ratio for the attention probabilities.         moe_intermediate_size (`int`, *optional*, defaults to 1408):           ...

[View in documentation](modular_glm4_moe.py_docs.md)

### `n_group`

Occurrences: 6

Context: ...        Scaling factor or routed experts.         n_group (`int`, *optional*, defaults to 1):             N...

[View in documentation](modular_glm4_moe.py_docs.md)

### `n_routed_experts`

Occurrences: 9

Context: ...1):             Number of shared experts.         n_routed_experts (`int`, *optional*, defaults to 128):            ...

[View in documentation](modular_glm4_moe.py_docs.md)

### `n_shared_experts`

Occurrences: 4

Context: ...             number of experts per token.         n_shared_experts (`int`, *optional*, defaults to 1):             N...

[View in documentation](modular_glm4_moe.py_docs.md)

### `norm_topk_prob`

Occurrences: 6

Context: ...                     \--k dense layers--/         norm_topk_prob (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](modular_glm4_moe.py_docs.md)

### `num_attention_heads`

Occurrences: 9

Context: ...hidden layers in the Transformer encoder.         num_attention_heads (`int`, *optional*, defaults to 96):             ...

[View in documentation](modular_glm4_moe.py_docs.md)

### `num_experts_per_tok`

Occurrences: 5

Context: ...  Intermediate size of the routed expert.         num_experts_per_tok (`int`, *optional*, defaults to 8):             n...

[View in documentation](modular_glm4_moe.py_docs.md)

### `num_hidden_layers`

Occurrences: 4

Context: ...    Dimension of the MLP representations.         num_hidden_layers (`int`, *optional*, defaults to 46):             ...

[View in documentation](modular_glm4_moe.py_docs.md)

### `num_key_value_groups`

Occurrences: 1

Context: ..._size // config.num_attention_heads)         self.num_key_value_groups = config.num_attention_heads // config.num_key_va...

[View in documentation](modular_glm4_moe.py_docs.md)

### `num_key_value_heads`

Occurrences: 9

Context: ...he factor of the partial rotary position.         num_key_value_heads (`int`, *optional*, defaults to 8):             T...

[View in documentation](modular_glm4_moe.py_docs.md)

### `num_local_experts`

Occurrences: 1

Context: ...n_states"]),     }     attribute_map = {         "num_local_experts": "n_routed_experts",     }      def __init__(   ...

[View in documentation](modular_glm4_moe.py_docs.md)

### `o_proj`

Occurrences: 2

Context: ...n.v_proj": "colwise",         "layers.*.self_attn.o_proj": "rowwise",         "layers.*.mlp.experts.*.gate...

[View in documentation](modular_glm4_moe.py_docs.md)

### `partial_rotary_factor`

Occurrences: 4

Context: ...tention layer in the Transformer encoder.         partial_rotary_factor (`float`, *optional*, defaults to 0.5):          ...

[View in documentation](modular_glm4_moe.py_docs.md)

### `past_key_values`

Occurrences: 1

Context: ... = "glm4_moe"     keys_to_ignore_at_inference = ["past_key_values"]      # Default tensor parallel plan for base mo...

[View in documentation](modular_glm4_moe.py_docs.md)

### `q_norm`

Occurrences: 1

Context: ...orm         if self.use_qk_norm:             self.q_norm = Glm4MoeRMSNorm(self.head_dim, eps=config.rms_no...

[View in documentation](modular_glm4_moe.py_docs.md)

### `q_proj`

Occurrences: 2

Context: ...ase_model_tp_plan = {         "layers.*.self_attn.q_proj": "colwise",         "layers.*.self_attn.k_proj":...

[View in documentation](modular_glm4_moe.py_docs.md)

### `register_buffer`

Occurrences: 1

Context: ...outed_experts, config.hidden_size)))         self.register_buffer("e_score_correction_bias", torch.zeros((self.n_ro...

[View in documentation](modular_glm4_moe.py_docs.md)

### `rms_norm_eps`

Occurrences: 6

Context: ...zer for initializing all weight matrices.         rms_norm_eps (`float`, *optional*, defaults to 1e-05):        ...

[View in documentation](modular_glm4_moe.py_docs.md)

### `rope_config_validation`

Occurrences: 2

Context: ...rom ...modeling_rope_utils import RopeParameters, rope_config_validation, standardize_rope_params from ...utils import log...

[View in documentation](modular_glm4_moe.py_docs.md)

### `rope_parameters`

Occurrences: 7

Context: ...nd output word embeddings should be tied.         rope_parameters (`RopeParameters`, *optional*):             Dicti...

[View in documentation](modular_glm4_moe.py_docs.md)

### `rope_scaling`

Occurrences: 4

Context: ...dropout = attention_dropout         # Try to set `rope_scaling` if available, otherwise use `rope_parameters`   ...

[View in documentation](modular_glm4_moe.py_docs.md)

### `rope_theta`

Occurrences: 5

Context: ...ictionaty should contain             a value for `rope_theta` and optionally parameters used for scaling in ca...

[View in documentation](modular_glm4_moe.py_docs.md)

### `routed_scaling_factor`

Occurrences: 6

Context: ...8):             Number of routed experts.         routed_scaling_factor (`float`, *optional*, defaults to 1.0):          ...

[View in documentation](modular_glm4_moe.py_docs.md)

### `self_attn`

Occurrences: 4

Context: ...Moe`     base_model_tp_plan = {         "layers.*.self_attn.q_proj": "colwise",         "layers.*.self_attn.k...

[View in documentation](modular_glm4_moe.py_docs.md)

### `standardize_rope_params`

Occurrences: 2

Context: ...ls import RopeParameters, rope_config_validation, standardize_rope_params from ...utils import logging from ..cohere.modeli...

[View in documentation](modular_glm4_moe.py_docs.md)

### `tie_word_embeddings`

Occurrences: 4

Context: ...    relevant if `config.is_decoder=True`.         tie_word_embeddings (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](modular_glm4_moe.py_docs.md)

### `top_k`

Occurrences: 1

Context: ..._(self)         self.config = config         self.top_k = config.num_experts_per_tok         self.n_route...

[View in documentation](modular_glm4_moe.py_docs.md)

### `topk_group`

Occurrences: 7

Context: ...     Number of groups for routed experts.         topk_group (`int`, *optional*, defaults to 1):             N...

[View in documentation](modular_glm4_moe.py_docs.md)

### `torch`

Occurrences: 5

Context: ...OE model."""  from typing import Optional  import torch from torch import nn  from ...configuration_utils...

[View in documentation](modular_glm4_moe.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...ation in the attention     ```python     >>> from transformers import Glm4MoeModel, Glm4MoeConfig      >>> # Ini...

[View in documentation](modular_glm4_moe.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         rms...

[View in documentation](modular_glm4_moe.py_docs.md)

### `typing`

Occurrences: 1

Context: ...the License. """PyTorch GLM-4-MOE model."""  from typing import Optional  import torch from torch import n...

[View in documentation](modular_glm4_moe.py_docs.md)

### `up_proj`

Occurrences: 2

Context: ...proj": "colwise",         "layers.*.mlp.experts.*.up_proj": "colwise",         "layers.*.mlp.experts.*.down...

[View in documentation](modular_glm4_moe.py_docs.md)

### `use_cache`

Occurrences: 4

Context: ...lon used by the rms normalization layers.         use_cache (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](modular_glm4_moe.py_docs.md)

### `use_qk_norm`

Occurrences: 7

Context: ...ther to normalize the topk probabilities.         use_qk_norm (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](modular_glm4_moe.py_docs.md)

### `v_proj`

Occurrences: 2

Context: ...n.k_proj": "colwise",         "layers.*.self_attn.v_proj": "colwise",         "layers.*.self_attn.o_proj":...

[View in documentation](modular_glm4_moe.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...onfig`] for more information.       Args:         vocab_size (`int`, *optional*, defaults to 151552):         ...

[View in documentation](modular_glm4_moe.py_docs.md)

