# Keywords: configuration_new_model.py

**File**: `examples/modular-transformers/configuration_new_model.py`
**Keywords extracted**: 59

---

## Keyword Index

### `NewModel`

Occurrences: 4

Context: ...a [`NewModelModel`]. It is used to instantiate an NewModel     model according to the specified arguments, d...

[View in documentation](configuration_new_model.py_docs.md)

### `NewModelConfig`

Occurrences: 3

Context: ...t PreTrainedConfig, layer_type_validation   class NewModelConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_new_model.py_docs.md)

### `NewModelModel`

Occurrences: 4

Context: ...iguration class to store the configuration of a [`NewModelModel`]. It is used to instantiate an NewModel     mode...

[View in documentation](configuration_new_model.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ...ts of an init  from ...configuration_utils import PreTrainedConfig, layer_type_validation   class NewModelConfig(Pre...

[View in documentation](configuration_new_model.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...dden_states"], ["hidden_states"]),     }      def __init__(         self,         vocab_size=256030,        ...

[View in documentation](configuration_new_model.py_docs.md)

### `attention_bias`

Occurrences: 4

Context: ...  The base period of the RoPE embeddings.         attention_bias (`bool`, defaults to `False`, *optional*, default...

[View in documentation](configuration_new_model.py_docs.md)

### `attention_dropout`

Occurrences: 4

Context: ... projection layers during self-attention.         attention_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_new_model.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ..._embeds"]),         "layers": (["hidden_states", "attention_mask"], ["hidden_states"]),         "norm": (["hidden_...

[View in documentation](configuration_new_model.py_docs.md)

### `base_model_pp_plan`

Occurrences: 1

Context: ...   "layers.*.mlp.down_proj": "rowwise",     }     base_model_pp_plan = {         "embed_tokens": (["input_ids"], ["inp...

[View in documentation](configuration_new_model.py_docs.md)

### `base_model_tp_plan`

Occurrences: 1

Context: ..._to_ignore_at_inference = ["past_key_values"]     base_model_tp_plan = {         "layers.*.self_attn.q_proj": "colwise...

[View in documentation](configuration_new_model.py_docs.md)

### `bos_token_id`

Occurrences: 4

Context: ...o 1):             End of stream token id.         bos_token_id (`int`, *optional*, defaults to 2):             B...

[View in documentation](configuration_new_model.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...ant to overwrite the defaults of an init  from ...configuration_utils import PreTrainedConfig, layer_type_validation   ...

[View in documentation](configuration_new_model.py_docs.md)

### `down_proj`

Occurrences: 1

Context: ....*.mlp.up_proj": "colwise",         "layers.*.mlp.down_proj": "rowwise",     }     base_model_pp_plan = {    ...

[View in documentation](configuration_new_model.py_docs.md)

### `embed_tokens`

Occurrences: 1

Context: ...wwise",     }     base_model_pp_plan = {         "embed_tokens": (["input_ids"], ["inputs_embeds"]),         "la...

[View in documentation](configuration_new_model.py_docs.md)

### `eos_token_id`

Occurrences: 4

Context: ...ults to 0):             Padding token id.         eos_token_id (`int`, *optional*, defaults to 1):             E...

[View in documentation](configuration_new_model.py_docs.md)

### `examples`

Occurrences: 1

Context: ...       This file was automatically generated from examples/modular-transformers/modular_new_model.py. #     ...

[View in documentation](configuration_new_model.py_docs.md)

### `full_attention`

Occurrences: 1

Context: ...r_types is None:             self.layer_types = ["full_attention" for _ in range(self.num_hidden_layers)]         ...

[View in documentation](configuration_new_model.py_docs.md)

### `gate_proj`

Occurrences: 1

Context: ...lf_attn.o_proj": "rowwise",         "layers.*.mlp.gate_proj": "colwise",         "layers.*.mlp.up_proj": "col...

[View in documentation](configuration_new_model.py_docs.md)

### `gelu_pytorch_tanh`

Occurrences: 2

Context: ...t (`str` or `function`, *optional*, defaults to `"gelu_pytorch_tanh"`):             The legacy activation function. I...

[View in documentation](configuration_new_model.py_docs.md)

### `head_dim`

Occurrences: 4

Context: ...ult to             `num_attention_heads`.         head_dim (`int`, *optional*, defaults to 256):            ...

[View in documentation](configuration_new_model.py_docs.md)

### `hidden_act`

Occurrences: 4

Context: ...            The attention head dimension.         hidden_act (`str` or `function`, *optional*, defaults to `"g...

[View in documentation](configuration_new_model.py_docs.md)

### `hidden_activation`

Occurrences: 2

Context: ...cy activation function. It is overwritten by the `hidden_activation`.         max_position_embeddings (`int`, *option...

[View in documentation](configuration_new_model.py_docs.md)

### `hidden_size`

Occurrences: 4

Context: ...ds` passed when calling [`NewModelModel`]         hidden_size (`int`, *optional*, defaults to 3072):           ...

[View in documentation](configuration_new_model.py_docs.md)

### `hidden_states`

Occurrences: 4

Context: ...t_ids"], ["inputs_embeds"]),         "layers": (["hidden_states", "attention_mask"], ["hidden_states"]),         ...

[View in documentation](configuration_new_model.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ... that this model might ever be used with.         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_new_model.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ...base_model_pp_plan = {         "embed_tokens": (["input_ids"], ["inputs_embeds"]),         "layers": (["hidde...

[View in documentation](configuration_new_model.py_docs.md)

### `inputs_embeds`

Occurrences: 1

Context: ...lan = {         "embed_tokens": (["input_ids"], ["inputs_embeds"]),         "layers": (["hidden_states", "attenti...

[View in documentation](configuration_new_model.py_docs.md)

### `inputs_ids`

Occurrences: 1

Context: ...okens that can be represented by the             `inputs_ids` passed when calling [`NewModelModel`]         hi...

[View in documentation](configuration_new_model.py_docs.md)

### `intermediate_size`

Occurrences: 4

Context: ... Dimension of the hidden representations.         intermediate_size (`int`, *optional*, defaults to 24576):          ...

[View in documentation](configuration_new_model.py_docs.md)

### `is_decoder`

Occurrences: 1

Context: ...all models). Only             relevant if `config.is_decoder=True`.         pad_token_id (`int`, *optional*, d...

[View in documentation](configuration_new_model.py_docs.md)

### `k_proj`

Occurrences: 1

Context: ...n.q_proj": "colwise",         "layers.*.self_attn.k_proj": "colwise",         "layers.*.self_attn.v_proj":...

[View in documentation](configuration_new_model.py_docs.md)

### `key_value`

Occurrences: 1

Context: ...efaults to 16):             This is the number of key_value heads that should be used to implement Grouped Qu...

[View in documentation](configuration_new_model.py_docs.md)

### `keys_to_ignore_at_inference`

Occurrences: 1

Context: ...nfig     ```"""      model_type = "new_model"     keys_to_ignore_at_inference = ["past_key_values"]     base_model_tp_plan = { ...

[View in documentation](configuration_new_model.py_docs.md)

### `layer_type_validation`

Occurrences: 2

Context: ...m ...configuration_utils import PreTrainedConfig, layer_type_validation   class NewModelConfig(PreTrainedConfig):     r""...

[View in documentation](configuration_new_model.py_docs.md)

### `layer_types`

Occurrences: 7

Context: ...ut ratio for the attention probabilities.         layer_types (`list`, *optional*):             Attention patte...

[View in documentation](configuration_new_model.py_docs.md)

### `max_position_embeddings`

Occurrences: 4

Context: ...s overwritten by the `hidden_activation`.         max_position_embeddings (`int`, *optional*, defaults to 8192):           ...

[View in documentation](configuration_new_model.py_docs.md)

### `model_type`

Occurrences: 1

Context: ... >>> configuration = model.config     ```"""      model_type = "new_model"     keys_to_ignore_at_inference = [...

[View in documentation](configuration_new_model.py_docs.md)

### `modular_new_model`

Occurrences: 2

Context: ...ally generated from examples/modular-transformers/modular_new_model.py. #               Do NOT edit this file manuall...

[View in documentation](configuration_new_model.py_docs.md)

### `new_model`

Occurrences: 5

Context: ...tion to that of the NewModel-7B.     e.g. [google/new_model-7b](https://huggingface.co/google/new_model-7b)  ...

[View in documentation](configuration_new_model.py_docs.md)

### `num_attention_heads`

Occurrences: 7

Context: ...hidden layers in the Transformer decoder.         num_attention_heads (`int`, *optional*, defaults to 16):             ...

[View in documentation](configuration_new_model.py_docs.md)

### `num_heads`

Occurrences: 1

Context: ...s, self.num_hidden_layers)      @property     def num_heads(self):         return self.num_attention_heads ...

[View in documentation](configuration_new_model.py_docs.md)

### `num_hidden_layers`

Occurrences: 6

Context: ...    Dimension of the MLP representations.         num_hidden_layers (`int`, *optional*, defaults to 28):             ...

[View in documentation](configuration_new_model.py_docs.md)

### `num_key_value_heads`

Occurrences: 6

Context: ...tention layer in the Transformer decoder.         num_key_value_heads (`int`, *optional*, defaults to 16):             ...

[View in documentation](configuration_new_model.py_docs.md)

### `o_proj`

Occurrences: 1

Context: ...n.v_proj": "colwise",         "layers.*.self_attn.o_proj": "rowwise",         "layers.*.mlp.gate_proj": "c...

[View in documentation](configuration_new_model.py_docs.md)

### `pad_token_id`

Occurrences: 4

Context: ...    relevant if `config.is_decoder=True`.         pad_token_id (`int`, *optional*, defaults to 0):             P...

[View in documentation](configuration_new_model.py_docs.md)

### `past_key_values`

Occurrences: 1

Context: ...= "new_model"     keys_to_ignore_at_inference = ["past_key_values"]     base_model_tp_plan = {         "layers.*.se...

[View in documentation](configuration_new_model.py_docs.md)

### `q_proj`

Occurrences: 1

Context: ...ase_model_tp_plan = {         "layers.*.self_attn.q_proj": "colwise",         "layers.*.self_attn.k_proj":...

[View in documentation](configuration_new_model.py_docs.md)

### `rms_norm_eps`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         rms_norm_eps (`float`, *optional*, defaults to 1e-06):        ...

[View in documentation](configuration_new_model.py_docs.md)

### `rope_theta`

Occurrences: 4

Context: ...         Whether to tie weight embeddings         rope_theta (`float`, *optional*, defaults to 10000.0):      ...

[View in documentation](configuration_new_model.py_docs.md)

### `self_attn`

Occurrences: 4

Context: ...es"]     base_model_tp_plan = {         "layers.*.self_attn.q_proj": "colwise",         "layers.*.self_attn.k...

[View in documentation](configuration_new_model.py_docs.md)

### `tie_word_embeddings`

Occurrences: 4

Context: ...            Beginning of stream token id.         tie_word_embeddings (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_new_model.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...was automatically generated from examples/modular-transformers/modular_new_model.py. #               Do NOT edit...

[View in documentation](configuration_new_model.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         rms...

[View in documentation](configuration_new_model.py_docs.md)

### `up_proj`

Occurrences: 1

Context: ....mlp.gate_proj": "colwise",         "layers.*.mlp.up_proj": "colwise",         "layers.*.mlp.down_proj": "r...

[View in documentation](configuration_new_model.py_docs.md)

### `use_bidirectional_attention`

Occurrences: 4

Context: ...        Attention pattern for each layer.         use_bidirectional_attention (`bool`, *optional*):             If True, the mo...

[View in documentation](configuration_new_model.py_docs.md)

### `use_cache`

Occurrences: 4

Context: ...lon used by the rms normalization layers.         use_cache (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_new_model.py_docs.md)

### `v_proj`

Occurrences: 1

Context: ...n.k_proj": "colwise",         "layers.*.self_attn.v_proj": "colwise",         "layers.*.self_attn.o_proj":...

[View in documentation](configuration_new_model.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...Config`] for more information.      Args:         vocab_size (`int`, *optional*, defaults to 256000):         ...

[View in documentation](configuration_new_model.py_docs.md)

