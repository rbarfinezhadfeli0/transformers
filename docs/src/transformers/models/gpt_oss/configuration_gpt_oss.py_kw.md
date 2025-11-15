# Keywords: configuration_gpt_oss.py

**File**: `src/transformers/models/gpt_oss/configuration_gpt_oss.py`
**Keywords extracted**: 65

---

## Keyword Index

### `GptOssConfig`

Occurrences: 2

Context: ...onfig_validation, standardize_rope_params   class GptOssConfig(PreTrainedConfig):     r"""     This will yield a...

[View in documentation](configuration_gpt_oss.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](configuration_gpt_oss.py_docs.md)

### `Optional`

Occurrences: 22

Context: ...openai model configuration"""  from typing import Optional  from ...configuration_utils import PreTrainedCon...

[View in documentation](configuration_gpt_oss.py_docs.md)

### `PreTrainedConfig`

Occurrences: 2

Context: ...port Optional  from ...configuration_utils import PreTrainedConfig, layer_type_validation from ...modeling_rope_util...

[View in documentation](configuration_gpt_oss.py_docs.md)

### `RopeParameters`

Occurrences: 2

Context: ...ype_validation from ...modeling_rope_utils import RopeParameters, rope_config_validation, standardize_rope_params ...

[View in documentation](configuration_gpt_oss.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...s.down_proj_bias": "grouped_gemm",     }      def __init__(         self,         num_hidden_layers: Optiona...

[View in documentation](configuration_gpt_oss.py_docs.md)

### `attention_bias`

Occurrences: 1

Context: ...ayer_types, self.num_hidden_layers)          self.attention_bias = True         self.max_position_embeddings = max...

[View in documentation](configuration_gpt_oss.py_docs.md)

### `attention_dropout`

Occurrences: 3

Context: ...ax_position_embeddings": 4096,         },         attention_dropout: Optional[float] = 0.0,         num_experts_per_t...

[View in documentation](configuration_gpt_oss.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ..._embeds"]),         "layers": (["hidden_states", "attention_mask"], ["hidden_states"]),         "norm": (["hidden_...

[View in documentation](configuration_gpt_oss.py_docs.md)

### `base_model_pp_plan`

Occurrences: 1

Context: ...tecture.      """      model_type = "gpt_oss"     base_model_pp_plan = {         "embed_tokens": (["input_ids"], ["inp...

[View in documentation](configuration_gpt_oss.py_docs.md)

### `base_model_tp_plan`

Occurrences: 1

Context: ...(["hidden_states"], ["hidden_states"]),     }     base_model_tp_plan = {         "layers.*.self_attn.q_proj": "colwise...

[View in documentation](configuration_gpt_oss.py_docs.md)

### `beta_fast`

Occurrences: 1

Context: ... "yarn",             "factor": 32.0,             "beta_fast": 32.0,             "beta_slow": 1.0,            ...

[View in documentation](configuration_gpt_oss.py_docs.md)

### `beta_slow`

Occurrences: 1

Context: ...32.0,             "beta_fast": 32.0,             "beta_slow": 1.0,             "truncate": False,            ...

[View in documentation](configuration_gpt_oss.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...guration"""  from typing import Optional  from ...configuration_utils import PreTrainedConfig, layer_type_validation fr...

[View in documentation](configuration_gpt_oss.py_docs.md)

### `down_proj`

Occurrences: 1

Context: ...s": "grouped_gemm",         "layers.*.mlp.experts.down_proj": "grouped_gemm",         "layers.*.mlp.experts.d...

[View in documentation](configuration_gpt_oss.py_docs.md)

### `down_proj_bias`

Occurrences: 1

Context: ...j": "grouped_gemm",         "layers.*.mlp.experts.down_proj_bias": "grouped_gemm",     }      def __init__(       ...

[View in documentation](configuration_gpt_oss.py_docs.md)

### `embed_tokens`

Occurrences: 1

Context: ...e = "gpt_oss"     base_model_pp_plan = {         "embed_tokens": (["input_ids"], ["inputs_embeds"]),         "la...

[View in documentation](configuration_gpt_oss.py_docs.md)

### `ep_router`

Occurrences: 1

Context: ...perts": "gather",         "layers.*.mlp.router": "ep_router",         "layers.*.mlp.experts.gate_up_proj": "g...

[View in documentation](configuration_gpt_oss.py_docs.md)

### `full_attention`

Occurrences: 1

Context: ...   "sliding_attention" if bool((i + 1) % 2) else "full_attention" for i in range(self.num_hidden_layers)          ...

[View in documentation](configuration_gpt_oss.py_docs.md)

### `gate_up_proj`

Occurrences: 1

Context: ...uter": "ep_router",         "layers.*.mlp.experts.gate_up_proj": "grouped_gemm",         "layers.*.mlp.experts.g...

[View in documentation](configuration_gpt_oss.py_docs.md)

### `gate_up_proj_bias`

Occurrences: 1

Context: ...j": "grouped_gemm",         "layers.*.mlp.experts.gate_up_proj_bias": "grouped_gemm",         "layers.*.mlp.experts.d...

[View in documentation](configuration_gpt_oss.py_docs.md)

### `gpt_oss`

Occurrences: 1

Context: ...ncased) architecture.      """      model_type = "gpt_oss"     base_model_pp_plan = {         "embed_tokens...

[View in documentation](configuration_gpt_oss.py_docs.md)

### `grouped_gemm`

Occurrences: 4

Context: ...r",         "layers.*.mlp.experts.gate_up_proj": "grouped_gemm",         "layers.*.mlp.experts.gate_up_proj_bias...

[View in documentation](configuration_gpt_oss.py_docs.md)

### `head_dim`

Occurrences: 4

Context: ... intermediate_size: Optional[int] = 2880,         head_dim: Optional[int] = 64,         num_attention_heads:...

[View in documentation](configuration_gpt_oss.py_docs.md)

### `hidden_act`

Occurrences: 3

Context: ..._word_embeddings: Optional[bool] = False,         hidden_act: Optional[str] = "silu",         initializer_rang...

[View in documentation](configuration_gpt_oss.py_docs.md)

### `hidden_size`

Occurrences: 4

Context: ...      vocab_size: Optional[int] = 201088,         hidden_size: Optional[int] = 2880,         intermediate_size:...

[View in documentation](configuration_gpt_oss.py_docs.md)

### `hidden_states`

Occurrences: 4

Context: ...t_ids"], ["inputs_embeds"]),         "layers": (["hidden_states", "attention_mask"], ["hidden_states"]),         ...

[View in documentation](configuration_gpt_oss.py_docs.md)

### `initializer_range`

Occurrences: 3

Context: ...      hidden_act: Optional[str] = "silu",         initializer_range: Optional[float] = 0.02,         max_position_emb...

[View in documentation](configuration_gpt_oss.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ...base_model_pp_plan = {         "embed_tokens": (["input_ids"], ["inputs_embeds"]),         "layers": (["hidde...

[View in documentation](configuration_gpt_oss.py_docs.md)

### `inputs_embeds`

Occurrences: 1

Context: ...lan = {         "embed_tokens": (["input_ids"], ["inputs_embeds"]),         "layers": (["hidden_states", "attenti...

[View in documentation](configuration_gpt_oss.py_docs.md)

### `intermediate_size`

Occurrences: 3

Context: ...       hidden_size: Optional[int] = 2880,         intermediate_size: Optional[int] = 2880,         head_dim: Optional...

[View in documentation](configuration_gpt_oss.py_docs.md)

### `k_proj`

Occurrences: 1

Context: ...n.q_proj": "colwise",         "layers.*.self_attn.k_proj": "colwise",         "layers.*.self_attn.v_proj":...

[View in documentation](configuration_gpt_oss.py_docs.md)

### `layer_type_validation`

Occurrences: 2

Context: ...m ...configuration_utils import PreTrainedConfig, layer_type_validation from ...modeling_rope_utils import RopeParameters...

[View in documentation](configuration_gpt_oss.py_docs.md)

### `layer_types`

Occurrences: 6

Context: ...        use_cache: Optional[bool] = True,         layer_types: Optional[list[str]] = None,         **kwargs,   ...

[View in documentation](configuration_gpt_oss.py_docs.md)

### `local_rowwise`

Occurrences: 1

Context: ...: "rowwise",         "layers.*.self_attn.sinks": "local_rowwise",         "layers.*.mlp.experts": "gather",      ...

[View in documentation](configuration_gpt_oss.py_docs.md)

### `max_position_embeddings`

Occurrences: 3

Context: ...nitializer_range: Optional[float] = 0.02,         max_position_embeddings: Optional[int] = 131072,         rms_norm_eps: Op...

[View in documentation](configuration_gpt_oss.py_docs.md)

### `model_type`

Occurrences: 1

Context: ...rt/bert-base-uncased) architecture.      """      model_type = "gpt_oss"     base_model_pp_plan = {         "e...

[View in documentation](configuration_gpt_oss.py_docs.md)

### `modeling_rope_utils`

Occurrences: 1

Context: ...t PreTrainedConfig, layer_type_validation from ...modeling_rope_utils import RopeParameters, rope_config_validation, st...

[View in documentation](configuration_gpt_oss.py_docs.md)

### `num_attention_heads`

Occurrences: 5

Context: ...80,         head_dim: Optional[int] = 64,         num_attention_heads: Optional[int] = 64,         num_key_value_heads:...

[View in documentation](configuration_gpt_oss.py_docs.md)

### `num_experts_per_tok`

Occurrences: 3

Context: ...attention_dropout: Optional[float] = 0.0,         num_experts_per_tok: Optional[int] = 4,         router_aux_loss_coef:...

[View in documentation](configuration_gpt_oss.py_docs.md)

### `num_hidden_layers`

Occurrences: 5

Context: ...",     }      def __init__(         self,         num_hidden_layers: Optional[int] = 36,         num_local_experts: O...

[View in documentation](configuration_gpt_oss.py_docs.md)

### `num_key_value_heads`

Occurrences: 5

Context: ... num_attention_heads: Optional[int] = 64,         num_key_value_heads: Optional[int] = 8,         sliding_window: Optio...

[View in documentation](configuration_gpt_oss.py_docs.md)

### `num_local_experts`

Occurrences: 3

Context: ...   num_hidden_layers: Optional[int] = 36,         num_local_experts: Optional[int] = 128,         vocab_size: Optiona...

[View in documentation](configuration_gpt_oss.py_docs.md)

### `o_proj`

Occurrences: 1

Context: ...n.v_proj": "colwise",         "layers.*.self_attn.o_proj": "rowwise",         "layers.*.self_attn.sinks": ...

[View in documentation](configuration_gpt_oss.py_docs.md)

### `original_max_position_embeddings`

Occurrences: 1

Context: ... 1.0,             "truncate": False,             "original_max_position_embeddings": 4096,         },         attention_dropout: Opt...

[View in documentation](configuration_gpt_oss.py_docs.md)

### `output_router_logits`

Occurrences: 3

Context: ...ter_aux_loss_coef: Optional[float] = 0.9,         output_router_logits: Optional[bool] = False,         use_cache: Optio...

[View in documentation](configuration_gpt_oss.py_docs.md)

### `q_proj`

Occurrences: 1

Context: ...ase_model_tp_plan = {         "layers.*.self_attn.q_proj": "colwise",         "layers.*.self_attn.k_proj":...

[View in documentation](configuration_gpt_oss.py_docs.md)

### `rms_norm_eps`

Occurrences: 3

Context: ...ition_embeddings: Optional[int] = 131072,         rms_norm_eps: Optional[float] = 1e-5,         rope_parameters:...

[View in documentation](configuration_gpt_oss.py_docs.md)

### `rope_config_validation`

Occurrences: 2

Context: ...rom ...modeling_rope_utils import RopeParameters, rope_config_validation, standardize_rope_params   class GptOssConfig(Pre...

[View in documentation](configuration_gpt_oss.py_docs.md)

### `rope_parameters`

Occurrences: 4

Context: ...    rms_norm_eps: Optional[float] = 1e-5,         rope_parameters: Optional[RopeParameters] = {             "rope_t...

[View in documentation](configuration_gpt_oss.py_docs.md)

### `rope_scaling`

Occurrences: 4

Context: ... self.use_cache = use_cache         # Try to set `rope_scaling` if available, otherwise use `rope_parameters`   ...

[View in documentation](configuration_gpt_oss.py_docs.md)

### `rope_theta`

Occurrences: 4

Context: ... of rotary position embeddings parameters         rope_theta = kwargs.get("rope_theta", 150000.0)         stan...

[View in documentation](configuration_gpt_oss.py_docs.md)

### `rope_type`

Occurrences: 1

Context: ...meters: Optional[RopeParameters] = {             "rope_type": "yarn",             "factor": 32.0,            ...

[View in documentation](configuration_gpt_oss.py_docs.md)

### `router_aux_loss_coef`

Occurrences: 3

Context: ...  num_experts_per_tok: Optional[int] = 4,         router_aux_loss_coef: Optional[float] = 0.9,         output_router_log...

[View in documentation](configuration_gpt_oss.py_docs.md)

### `self_attn`

Occurrences: 5

Context: ...   }     base_model_tp_plan = {         "layers.*.self_attn.q_proj": "colwise",         "layers.*.self_attn.k...

[View in documentation](configuration_gpt_oss.py_docs.md)

### `sliding_attention`

Occurrences: 1

Context: ...            self.layer_types = [                 "sliding_attention" if bool((i + 1) % 2) else "full_attention" for i...

[View in documentation](configuration_gpt_oss.py_docs.md)

### `sliding_window`

Occurrences: 3

Context: ...  num_key_value_heads: Optional[int] = 8,         sliding_window: Optional[int] = 128,         tie_word_embeddings...

[View in documentation](configuration_gpt_oss.py_docs.md)

### `standardize_rope_params`

Occurrences: 2

Context: ...ls import RopeParameters, rope_config_validation, standardize_rope_params   class GptOssConfig(PreTrainedConfig):     r""" ...

[View in documentation](configuration_gpt_oss.py_docs.md)

### `tie_word_embeddings`

Occurrences: 3

Context: ...     sliding_window: Optional[int] = 128,         tie_word_embeddings: Optional[bool] = False,         hidden_act: Opti...

[View in documentation](configuration_gpt_oss.py_docs.md)

### `typing`

Occurrences: 1

Context: ...e License. """openai model configuration"""  from typing import Optional  from ...configuration_utils impo...

[View in documentation](configuration_gpt_oss.py_docs.md)

### `use_cache`

Occurrences: 3

Context: ...ut_router_logits: Optional[bool] = False,         use_cache: Optional[bool] = True,         layer_types: Opti...

[View in documentation](configuration_gpt_oss.py_docs.md)

### `v_proj`

Occurrences: 1

Context: ...n.k_proj": "colwise",         "layers.*.self_attn.v_proj": "colwise",         "layers.*.self_attn.o_proj":...

[View in documentation](configuration_gpt_oss.py_docs.md)

### `vocab_size`

Occurrences: 3

Context: ...  num_local_experts: Optional[int] = 128,         vocab_size: Optional[int] = 201088,         hidden_size: Opt...

[View in documentation](configuration_gpt_oss.py_docs.md)

