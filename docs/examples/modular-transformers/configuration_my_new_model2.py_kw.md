# Keywords: configuration_my_new_model2.py

**File**: `examples/modular-transformers/configuration_my_new_model2.py`
**Keywords extracted**: 58

---

## Keyword Index

### `GemmaConfig`

Occurrences: 2

Context: ...thon     >>> from transformers import GemmaModel, GemmaConfig     >>> # Initializing a Gemma gemma-7b style con...

[View in documentation](configuration_my_new_model2.py_docs.md)

### `GemmaModel`

Occurrences: 4

Context: ...iguration class to store the configuration of a [`GemmaModel`]. It is used to instantiate an Gemma     model a...

[View in documentation](configuration_my_new_model2.py_docs.md)

### `MyNewModel2Config`

Occurrences: 1

Context: ...onfig_validation, standardize_rope_params   class MyNewModel2Config(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_my_new_model2.py_docs.md)

### `Optional`

Occurrences: 22

Context: ...🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨 from typing import Optional  from ...configuration_utils import PreTrainedCon...

[View in documentation](configuration_my_new_model2.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ...port Optional  from ...configuration_utils import PreTrainedConfig from ...modeling_rope_utils import RopeParameters...

[View in documentation](configuration_my_new_model2.py_docs.md)

### `RopeParameters`

Occurrences: 3

Context: ...eTrainedConfig from ...modeling_rope_utils import RopeParameters, rope_config_validation, standardize_rope_params ...

[View in documentation](configuration_my_new_model2.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...dden_states"], ["hidden_states"]),     }      def __init__(         self,         vocab_size: Optional[int] ...

[View in documentation](configuration_my_new_model2.py_docs.md)

### `attention_bias`

Occurrences: 3

Context: ...arameters | dict[RopeParameters]] = None,         attention_bias: Optional[bool] = False,         attention_dropou...

[View in documentation](configuration_my_new_model2.py_docs.md)

### `attention_dropout`

Occurrences: 3

Context: ...  attention_bias: Optional[bool] = False,         attention_dropout: Optional[float] = 0.0,         mlp_bias: Optiona...

[View in documentation](configuration_my_new_model2.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ..._embeds"]),         "layers": (["hidden_states", "attention_mask"], ["hidden_states"]),         "norm": (["hidden_...

[View in documentation](configuration_my_new_model2.py_docs.md)

### `base_model_pp_plan`

Occurrences: 1

Context: ...   "layers.*.mlp.down_proj": "rowwise",     }     base_model_pp_plan = {         "embed_tokens": (["input_ids"], ["inp...

[View in documentation](configuration_my_new_model2.py_docs.md)

### `base_model_tp_plan`

Occurrences: 1

Context: ...rallel plan for base model `MyNewModel2Model`     base_model_tp_plan = {         "layers.*.self_attn.q_proj": "colwise...

[View in documentation](configuration_my_new_model2.py_docs.md)

### `bos_token_id`

Occurrences: 3

Context: ...      pad_token_id: Optional[int] = None,         bos_token_id: Optional[int] = 1,         eos_token_id: Optiona...

[View in documentation](configuration_my_new_model2.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨 from typing import Optional  from ...configuration_utils import PreTrainedConfig from ...modeling_rope_uti...

[View in documentation](configuration_my_new_model2.py_docs.md)

### `down_proj`

Occurrences: 1

Context: ....*.mlp.up_proj": "colwise",         "layers.*.mlp.down_proj": "rowwise",     }     base_model_pp_plan = {    ...

[View in documentation](configuration_my_new_model2.py_docs.md)

### `embed_tokens`

Occurrences: 1

Context: ...wwise",     }     base_model_pp_plan = {         "embed_tokens": (["input_ids"], ["inputs_embeds"]),         "la...

[View in documentation](configuration_my_new_model2.py_docs.md)

### `eos_token_id`

Occurrences: 3

Context: ...         bos_token_id: Optional[int] = 1,         eos_token_id: Optional[int] = 2,         pretraining_tp: Optio...

[View in documentation](configuration_my_new_model2.py_docs.md)

### `examples`

Occurrences: 1

Context: ...       This file was automatically generated from examples/modular-transformers/modular_my_new_model2.py. # ...

[View in documentation](configuration_my_new_model2.py_docs.md)

### `gate_proj`

Occurrences: 1

Context: ...lf_attn.o_proj": "rowwise",         "layers.*.mlp.gate_proj": "colwise",         "layers.*.mlp.up_proj": "col...

[View in documentation](configuration_my_new_model2.py_docs.md)

### `head_dim`

Occurrences: 4

Context: ...        mlp_bias: Optional[bool] = False,         head_dim: Optional[int] = None,         **kwargs,     ):  ...

[View in documentation](configuration_my_new_model2.py_docs.md)

### `hidden_act`

Occurrences: 3

Context: ...um_key_value_heads: Optional[int] = None,         hidden_act: Optional[str] = "silu",         max_position_emb...

[View in documentation](configuration_my_new_model2.py_docs.md)

### `hidden_size`

Occurrences: 4

Context: ...       vocab_size: Optional[int] = 32000,         hidden_size: Optional[int] = 4096,         intermediate_size:...

[View in documentation](configuration_my_new_model2.py_docs.md)

### `hidden_states`

Occurrences: 4

Context: ...t_ids"], ["inputs_embeds"]),         "layers": (["hidden_states", "attention_mask"], ["hidden_states"]),         ...

[View in documentation](configuration_my_new_model2.py_docs.md)

### `initializer_range`

Occurrences: 3

Context: ...osition_embeddings: Optional[int] = 2048,         initializer_range: Optional[float] = 0.02,         rms_norm_eps: Op...

[View in documentation](configuration_my_new_model2.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ...base_model_pp_plan = {         "embed_tokens": (["input_ids"], ["inputs_embeds"]),         "layers": (["hidde...

[View in documentation](configuration_my_new_model2.py_docs.md)

### `inputs_embeds`

Occurrences: 1

Context: ...lan = {         "embed_tokens": (["input_ids"], ["inputs_embeds"]),         "layers": (["hidden_states", "attenti...

[View in documentation](configuration_my_new_model2.py_docs.md)

### `inputs_ids`

Occurrences: 1

Context: ...okens that can be represented by the             `inputs_ids` passed when calling [`GemmaModel`]     ```python...

[View in documentation](configuration_my_new_model2.py_docs.md)

### `intermediate_size`

Occurrences: 3

Context: ...       hidden_size: Optional[int] = 4096,         intermediate_size: Optional[int] = 11008,         num_hidden_layers...

[View in documentation](configuration_my_new_model2.py_docs.md)

### `k_proj`

Occurrences: 1

Context: ...n.q_proj": "colwise",         "layers.*.self_attn.k_proj": "colwise",         "layers.*.self_attn.v_proj":...

[View in documentation](configuration_my_new_model2.py_docs.md)

### `keys_to_ignore_at_inference`

Occurrences: 1

Context: ...     ```"""      model_type = "my_new_model2"     keys_to_ignore_at_inference = ["past_key_values"]     # Default tensor parall...

[View in documentation](configuration_my_new_model2.py_docs.md)

### `max_position_embeddings`

Occurrences: 3

Context: ...      hidden_act: Optional[str] = "silu",         max_position_embeddings: Optional[int] = 2048,         initializer_range:...

[View in documentation](configuration_my_new_model2.py_docs.md)

### `mlp_bias`

Occurrences: 3

Context: ...attention_dropout: Optional[float] = 0.0,         mlp_bias: Optional[bool] = False,         head_dim: Option...

[View in documentation](configuration_my_new_model2.py_docs.md)

### `model_type`

Occurrences: 1

Context: ... >>> configuration = model.config     ```"""      model_type = "my_new_model2"     keys_to_ignore_at_inference...

[View in documentation](configuration_my_new_model2.py_docs.md)

### `modeling_rope_utils`

Occurrences: 1

Context: ...nfiguration_utils import PreTrainedConfig from ...modeling_rope_utils import RopeParameters, rope_config_validation, st...

[View in documentation](configuration_my_new_model2.py_docs.md)

### `num_attention_heads`

Occurrences: 5

Context: ...   num_hidden_layers: Optional[int] = 32,         num_attention_heads: Optional[int] = 32,         num_key_value_heads:...

[View in documentation](configuration_my_new_model2.py_docs.md)

### `num_hidden_layers`

Occurrences: 3

Context: ...intermediate_size: Optional[int] = 11008,         num_hidden_layers: Optional[int] = 32,         num_attention_heads:...

[View in documentation](configuration_my_new_model2.py_docs.md)

### `num_key_value_heads`

Occurrences: 5

Context: ... num_attention_heads: Optional[int] = 32,         num_key_value_heads: Optional[int] = None,         hidden_act: Option...

[View in documentation](configuration_my_new_model2.py_docs.md)

### `o_proj`

Occurrences: 1

Context: ...n.v_proj": "colwise",         "layers.*.self_attn.o_proj": "rowwise",         "layers.*.mlp.gate_proj": "c...

[View in documentation](configuration_my_new_model2.py_docs.md)

### `pad_token_id`

Occurrences: 3

Context: ...        use_cache: Optional[bool] = True,         pad_token_id: Optional[int] = None,         bos_token_id: Opti...

[View in documentation](configuration_my_new_model2.py_docs.md)

### `past_key_values`

Occurrences: 1

Context: ...y_new_model2"     keys_to_ignore_at_inference = ["past_key_values"]     # Default tensor parallel plan for base mod...

[View in documentation](configuration_my_new_model2.py_docs.md)

### `pretraining_tp`

Occurrences: 3

Context: ...         eos_token_id: Optional[int] = 2,         pretraining_tp: Optional[int] = 1,         tie_word_embeddings: ...

[View in documentation](configuration_my_new_model2.py_docs.md)

### `q_proj`

Occurrences: 1

Context: ...ase_model_tp_plan = {         "layers.*.self_attn.q_proj": "colwise",         "layers.*.self_attn.k_proj":...

[View in documentation](configuration_my_new_model2.py_docs.md)

### `rms_norm_eps`

Occurrences: 3

Context: ...nitializer_range: Optional[float] = 0.02,         rms_norm_eps: Optional[int] = 1e-6,         use_cache: Optiona...

[View in documentation](configuration_my_new_model2.py_docs.md)

### `rope_config_validation`

Occurrences: 2

Context: ...rom ...modeling_rope_utils import RopeParameters, rope_config_validation, standardize_rope_params   class MyNewModel2Confi...

[View in documentation](configuration_my_new_model2.py_docs.md)

### `rope_parameters`

Occurrences: 4

Context: ..._word_embeddings: Optional[bool] = False,         rope_parameters: Optional[RopeParameters | dict[RopeParameters]] ...

[View in documentation](configuration_my_new_model2.py_docs.md)

### `rope_scaling`

Occurrences: 4

Context: ...// self.num_attention_heads         # Try to set `rope_scaling` if available, otherwise use `rope_parameters`   ...

[View in documentation](configuration_my_new_model2.py_docs.md)

### `rope_theta`

Occurrences: 4

Context: ... of rotary position embeddings parameters         rope_theta = kwargs.get("rope_theta", 10000.0)         stand...

[View in documentation](configuration_my_new_model2.py_docs.md)

### `self_attn`

Occurrences: 4

Context: ...del`     base_model_tp_plan = {         "layers.*.self_attn.q_proj": "colwise",         "layers.*.self_attn.k...

[View in documentation](configuration_my_new_model2.py_docs.md)

### `standardize_rope_params`

Occurrences: 2

Context: ...ls import RopeParameters, rope_config_validation, standardize_rope_params   class MyNewModel2Config(PreTrainedConfig):     ...

[View in documentation](configuration_my_new_model2.py_docs.md)

### `tie_word_embeddings`

Occurrences: 3

Context: ...       pretraining_tp: Optional[int] = 1,         tie_word_embeddings: Optional[bool] = False,         rope_parameters:...

[View in documentation](configuration_my_new_model2.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...was automatically generated from examples/modular-transformers/modular_my_new_model2.py. #               Do NOT ...

[View in documentation](configuration_my_new_model2.py_docs.md)

### `typing`

Occurrences: 1

Context: ...🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨 from typing import Optional  from ...configuration_utils impo...

[View in documentation](configuration_my_new_model2.py_docs.md)

### `up_proj`

Occurrences: 1

Context: ....mlp.gate_proj": "colwise",         "layers.*.mlp.up_proj": "colwise",         "layers.*.mlp.down_proj": "r...

[View in documentation](configuration_my_new_model2.py_docs.md)

### `use_cache`

Occurrences: 3

Context: ...      rms_norm_eps: Optional[int] = 1e-6,         use_cache: Optional[bool] = True,         pad_token_id: Opt...

[View in documentation](configuration_my_new_model2.py_docs.md)

### `v_proj`

Occurrences: 1

Context: ...n.k_proj": "colwise",         "layers.*.self_attn.v_proj": "colwise",         "layers.*.self_attn.o_proj":...

[View in documentation](configuration_my_new_model2.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...dConfig`] for more information.     Args:         vocab_size (`int`, *optional*, defaults to 256000):         ...

[View in documentation](configuration_my_new_model2.py_docs.md)

