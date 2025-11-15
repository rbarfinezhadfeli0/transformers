# Keywords: configuration_cwm.py

**File**: `src/transformers/models/cwm/configuration_cwm.py`
**Keywords extracted**: 68

---

## Keyword Index

### `CwmConfig`

Occurrences: 2

Context: ...onfig_validation, standardize_rope_params   class CwmConfig(PreTrainedConfig):     """     Configuration for ...

[View in documentation](configuration_cwm.py_docs.md)

### `CwmModel`

Occurrences: 3

Context: ...eaved     sliding-window attention. Configures a `CwmModel`. Designed to yield a configuartion mirroring the...

[View in documentation](configuration_cwm.py_docs.md)

### `Optional`

Occurrences: 4

Context: ...imitations under the License.  from typing import Optional  from ...configuration_utils import PreTrainedCon...

[View in documentation](configuration_cwm.py_docs.md)

### `PreTrainedConfig`

Occurrences: 2

Context: ...port Optional  from ...configuration_utils import PreTrainedConfig, layer_type_validation from ...modeling_rope_util...

[View in documentation](configuration_cwm.py_docs.md)

### `RopeParameters`

Occurrences: 1

Context: ...yers in the MLP layers.         rope_parameters (`RopeParameters`, *optional*):             Dictionary containing ...

[View in documentation](configuration_cwm.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...dden_states"], ["hidden_states"]),     }      def __init__(         self,         vocab_size: int = 128256, ...

[View in documentation](configuration_cwm.py_docs.md)

### `attention_dropout`

Occurrences: 4

Context: ...         Whether to tie weight embeddings         attention_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_cwm.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ..._embeds"]),         "layers": (["hidden_states", "attention_mask"], ["hidden_states"]),         "norm": (["hidden_...

[View in documentation](configuration_cwm.py_docs.md)

### `base_model_pp_plan`

Occurrences: 1

Context: ...   "layers.*.mlp.down_proj": "rowwise",     }     base_model_pp_plan = {         "embed_tokens": (["input_ids"], ["inp...

[View in documentation](configuration_cwm.py_docs.md)

### `base_model_tp_plan`

Occurrences: 1

Context: ...ensor parallel plan for base model `CwmModel`     base_model_tp_plan = {         "layers.*.self_attn.q_proj": "colwise...

[View in documentation](configuration_cwm.py_docs.md)

### `bos_token_id`

Occurrences: 4

Context: ...to set multiple *end-of-sequence* tokens.         bos_token_id (`int`, *optional*, defaults to 128000):         ...

[View in documentation](configuration_cwm.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...he License.  from typing import Optional  from ...configuration_utils import PreTrainedConfig, layer_type_validation fr...

[View in documentation](configuration_cwm.py_docs.md)

### `down_proj`

Occurrences: 2

Context: ...`):             Whether to use a bias in up_proj, down_proj and gate_proj layers in the MLP layers.         r...

[View in documentation](configuration_cwm.py_docs.md)

### `embed_tokens`

Occurrences: 1

Context: ...wwise",     }     base_model_pp_plan = {         "embed_tokens": (["input_ids"], ["inputs_embeds"]),         "la...

[View in documentation](configuration_cwm.py_docs.md)

### `eos_token_id`

Occurrences: 4

Context: ...optional*):             Padding token id.         eos_token_id (`int` or `list[int]`, *optional*, defaults to `[...

[View in documentation](configuration_cwm.py_docs.md)

### `full_attention`

Occurrences: 3

Context: ...es for each layer. Each element should be either "full_attention" or "sliding_attention".             If not speci...

[View in documentation](configuration_cwm.py_docs.md)

### `gate_proj`

Occurrences: 2

Context: ...  Whether to use a bias in up_proj, down_proj and gate_proj layers in the MLP layers.         rope_parameters...

[View in documentation](configuration_cwm.py_docs.md)

### `head_dim`

Occurrences: 5

Context: ...d, will default to `num_attention_heads`.         head_dim (`int`, *optional*, defaults to 128):            ...

[View in documentation](configuration_cwm.py_docs.md)

### `hidden_act`

Occurrences: 4

Context: ...            The attention head dimension.         hidden_act (`str` or `function`, *optional*, defaults to `"s...

[View in documentation](configuration_cwm.py_docs.md)

### `hidden_size`

Occurrences: 5

Context: ...uts_ids` passed when calling [`CwmModel`]         hidden_size (`int`, *optional*, defaults to 6144):           ...

[View in documentation](configuration_cwm.py_docs.md)

### `hidden_states`

Occurrences: 4

Context: ...t_ids"], ["inputs_embeds"]),         "layers": (["hidden_states", "attention_mask"], ["hidden_states"]),         ...

[View in documentation](configuration_cwm.py_docs.md)

### `high_freq_factor`

Occurrences: 1

Context: ...                 "factor": 16.0,                 "high_freq_factor": 4.0,                 "low_freq_factor": 1.0,   ...

[View in documentation](configuration_cwm.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ...             lengths up to 131072 tokens.         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_cwm.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ...base_model_pp_plan = {         "embed_tokens": (["input_ids"], ["inputs_embeds"]),         "layers": (["hidde...

[View in documentation](configuration_cwm.py_docs.md)

### `inputs_embeds`

Occurrences: 1

Context: ...lan = {         "embed_tokens": (["input_ids"], ["inputs_embeds"]),         "layers": (["hidden_states", "attenti...

[View in documentation](configuration_cwm.py_docs.md)

### `inputs_ids`

Occurrences: 1

Context: ...okens that can be represented by the             `inputs_ids` passed when calling [`CwmModel`]         hidden_...

[View in documentation](configuration_cwm.py_docs.md)

### `intermediate_size`

Occurrences: 4

Context: ...  Dimension of the hidden representations         intermediate_size (`int`, *optional*, defaults to 21504):          ...

[View in documentation](configuration_cwm.py_docs.md)

### `is_decoder`

Occurrences: 1

Context: ...all models). Only             relevant if `config.is_decoder=True`.         pad_token_id (`int`, *optional*): ...

[View in documentation](configuration_cwm.py_docs.md)

### `k_proj`

Occurrences: 1

Context: ...n.q_proj": "colwise",         "layers.*.self_attn.k_proj": "colwise",         "layers.*.self_attn.v_proj":...

[View in documentation](configuration_cwm.py_docs.md)

### `key_value`

Occurrences: 1

Context: ...defaults to 8):             This is the number of key_value heads that should be used to implement Grouped Qu...

[View in documentation](configuration_cwm.py_docs.md)

### `keys_to_ignore_at_inference`

Occurrences: 1

Context: ...ndow pattern.     """      model_type = "cwm"     keys_to_ignore_at_inference = ["past_key_values"]     # Default tensor parall...

[View in documentation](configuration_cwm.py_docs.md)

### `layer_type_validation`

Occurrences: 2

Context: ...m ...configuration_utils import PreTrainedConfig, layer_type_validation from ...modeling_rope_utils import rope_config_va...

[View in documentation](configuration_cwm.py_docs.md)

### `layer_types`

Occurrences: 7

Context: ...    Sliding window attention window size.         layer_types (`List[str]`, *optional*):             List of la...

[View in documentation](configuration_cwm.py_docs.md)

### `low_freq_factor`

Occurrences: 1

Context: ...        "high_freq_factor": 4.0,                 "low_freq_factor": 1.0,                 "original_max_position_emb...

[View in documentation](configuration_cwm.py_docs.md)

### `max_position_embeddings`

Occurrences: 5

Context: ...tion (function or string) in the decoder.         max_position_embeddings (`int`, *optional*, defaults to 131072):         ...

[View in documentation](configuration_cwm.py_docs.md)

### `mlp_bias`

Occurrences: 4

Context: ...github.com/pytorch/pytorch/issues/76232).         mlp_bias (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_cwm.py_docs.md)

### `model_type`

Occurrences: 1

Context: ...ased on the provided window pattern.     """      model_type = "cwm"     keys_to_ignore_at_inference = ["past_...

[View in documentation](configuration_cwm.py_docs.md)

### `modeling_rope_utils`

Occurrences: 1

Context: ...t PreTrainedConfig, layer_type_validation from ...modeling_rope_utils import rope_config_validation, standardize_rope_p...

[View in documentation](configuration_cwm.py_docs.md)

### `modular_cwm`

Occurrences: 2

Context: ...ically generated from src/transformers/models/cwm/modular_cwm.py. #               Do NOT edit this file manuall...

[View in documentation](configuration_cwm.py_docs.md)

### `num_attention_heads`

Occurrences: 7

Context: ... hidden layers in the Transformer decoder         num_attention_heads (`int`, *optional*, defaults to 48):             ...

[View in documentation](configuration_cwm.py_docs.md)

### `num_hidden_layers`

Occurrences: 6

Context: ...     Dimension of the MLP representations         num_hidden_layers (`int`, *optional*, defaults to 64):             ...

[View in documentation](configuration_cwm.py_docs.md)

### `num_key_value_heads`

Occurrences: 6

Context: ...ttention layer in the Transformer decoder         num_key_value_heads (`int`, *optional*, defaults to 8):             T...

[View in documentation](configuration_cwm.py_docs.md)

### `o_proj`

Occurrences: 1

Context: ...n.v_proj": "colwise",         "layers.*.self_attn.o_proj": "rowwise",         "layers.*.mlp.gate_proj": "c...

[View in documentation](configuration_cwm.py_docs.md)

### `original_max_position_embeddings`

Occurrences: 1

Context: ...         "low_freq_factor": 1.0,                 "original_max_position_embeddings": 8192,                 "rope_type": "llama3",   ...

[View in documentation](configuration_cwm.py_docs.md)

### `pad_token_id`

Occurrences: 4

Context: ...    relevant if `config.is_decoder=True`.         pad_token_id (`int`, *optional*):             Padding token id...

[View in documentation](configuration_cwm.py_docs.md)

### `past_key_values`

Occurrences: 1

Context: ..._type = "cwm"     keys_to_ignore_at_inference = ["past_key_values"]     # Default tensor parallel plan for base mod...

[View in documentation](configuration_cwm.py_docs.md)

### `pretraining_tp`

Occurrences: 4

Context: ...ut ratio for the attention probabilities.         pretraining_tp (`int`, *optional*, defaults to 1):             T...

[View in documentation](configuration_cwm.py_docs.md)

### `q_proj`

Occurrences: 1

Context: ...ase_model_tp_plan = {         "layers.*.self_attn.q_proj": "colwise",         "layers.*.self_attn.k_proj":...

[View in documentation](configuration_cwm.py_docs.md)

### `rms_norm_eps`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         rms_norm_eps (`float`, *optional*, defaults to 1e-05):        ...

[View in documentation](configuration_cwm.py_docs.md)

### `rope_config_validation`

Occurrences: 2

Context: ...ype_validation from ...modeling_rope_utils import rope_config_validation, standardize_rope_params   class CwmConfig(PreTra...

[View in documentation](configuration_cwm.py_docs.md)

### `rope_parameters`

Occurrences: 7

Context: ...j and gate_proj layers in the MLP layers.         rope_parameters (`RopeParameters`, *optional*):             Dicti...

[View in documentation](configuration_cwm.py_docs.md)

### `rope_scaling`

Occurrences: 4

Context: ...// self.num_attention_heads         # Try to set `rope_scaling` if available, otherwise use `rope_parameters`   ...

[View in documentation](configuration_cwm.py_docs.md)

### `rope_theta`

Occurrences: 6

Context: ...ictionaty should contain             a value for `rope_theta` and optionally parameters used for scaling in ca...

[View in documentation](configuration_cwm.py_docs.md)

### `rope_type`

Occurrences: 1

Context: ..._max_position_embeddings": 8192,                 "rope_type": "llama3",             }          if layer_types...

[View in documentation](configuration_cwm.py_docs.md)

### `self_attn`

Occurrences: 4

Context: ...del`     base_model_tp_plan = {         "layers.*.self_attn.q_proj": "colwise",         "layers.*.self_attn.k...

[View in documentation](configuration_cwm.py_docs.md)

### `sliding_attention`

Occurrences: 3

Context: ...ach element should be either "full_attention" or "sliding_attention".             If not specified, will default to a...

[View in documentation](configuration_cwm.py_docs.md)

### `sliding_window`

Occurrences: 5

Context: ...   with longer `max_position_embeddings`.         sliding_window (`int`, *optional*, defaults to 8192):           ...

[View in documentation](configuration_cwm.py_docs.md)

### `standardize_rope_params`

Occurrences: 2

Context: ...odeling_rope_utils import rope_config_validation, standardize_rope_params   class CwmConfig(PreTrainedConfig):     """     ...

[View in documentation](configuration_cwm.py_docs.md)

### `tie_word_embeddings`

Occurrences: 4

Context: ... id of the *beginning-of-sequence* token.         tie_word_embeddings (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_cwm.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         rms...

[View in documentation](configuration_cwm.py_docs.md)

### `typing`

Occurrences: 1

Context: ...ssions and # limitations under the License.  from typing import Optional  from ...configuration_utils impo...

[View in documentation](configuration_cwm.py_docs.md)

### `up_proj`

Occurrences: 2

Context: ...to `False`):             Whether to use a bias in up_proj, down_proj and gate_proj layers in the MLP layers...

[View in documentation](configuration_cwm.py_docs.md)

### `use_cache`

Occurrences: 4

Context: ...lon used by the rms normalization layers.         use_cache (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_cwm.py_docs.md)

### `v_proj`

Occurrences: 1

Context: ...n.k_proj": "colwise",         "layers.*.self_attn.v_proj": "colwise",         "layers.*.self_attn.o_proj":...

[View in documentation](configuration_cwm.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...face.co/facebook/cwm-pretrain)      Args:         vocab_size (`int`, *optional*, defaults to 128256):         ...

[View in documentation](configuration_cwm.py_docs.md)

### `window_pattern`

Occurrences: 2

Context: ...tention, others use sliding attention             window_pattern = 4             layer_types = [                 (...

[View in documentation](configuration_cwm.py_docs.md)

