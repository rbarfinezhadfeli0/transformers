# Keywords: configuration_t5gemma.py

**File**: `src/transformers/models/t5gemma/configuration_t5gemma.py`
**Keywords extracted**: 79

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...🚨🚨🚨🚨🚨 # coding=utf-8 # Copyright 2025 Google Inc. HuggingFace Inc. team. All rights reserved. # # # Licensed un...

[View in documentation](configuration_t5gemma.py_docs.md)

### `PreTrainedConfig`

Occurrences: 8

Context: ...tional, Union  from ...configuration_utils import PreTrainedConfig, layer_type_validation from ...modeling_rope_util...

[View in documentation](configuration_t5gemma.py_docs.md)

### `RopeParameters`

Occurrences: 4

Context: ...ype_validation from ...modeling_rope_utils import RopeParameters, rope_config_validation, standardize_rope_params ...

[View in documentation](configuration_t5gemma.py_docs.md)

### `T5GemmaConfig`

Occurrences: 4

Context: ...eta)         rope_config_validation(self)   class T5GemmaConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_t5gemma.py_docs.md)

### `T5GemmaModuleConfig`

Occurrences: 17

Context: ...onfig_validation, standardize_rope_params   class T5GemmaModuleConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_t5gemma.py_docs.md)

### `T5GemmaModuleModel`

Occurrences: 4

Context: ...iguration class to store the configuration of a [`T5GemmaModuleModel`]. It is used to instantiate an T5GemmaModule    ...

[View in documentation](configuration_t5gemma.py_docs.md)

### `__init__`

Occurrences: 4

Context: ...dden_states"], ["hidden_states"]),     }      def __init__(         self,         vocab_size: Optional[int] ...

[View in documentation](configuration_t5gemma.py_docs.md)

### `__setattr__`

Occurrences: 2

Context: ...on.         self.vocab_size = vocab_size      def __setattr__(self, key, value):         shared_attr_with_submo...

[View in documentation](configuration_t5gemma.py_docs.md)

### `attention_bias`

Occurrences: 4

Context: ...   with longer `max_position_embeddings`.         attention_bias (`bool`, defaults to `False`, *optional*, default...

[View in documentation](configuration_t5gemma.py_docs.md)

### `attention_dropout`

Occurrences: 13

Context: ... projection layers during self-attention.         attention_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_t5gemma.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ..._embeds"]),         "layers": (["hidden_states", "attention_mask"], ["hidden_states"]),         "norm": (["hidden_...

[View in documentation](configuration_t5gemma.py_docs.md)

### `attn_logit_softcapping`

Occurrences: 4

Context: ... applying tanh softcapping on the logits.         attn_logit_softcapping (`float`, *optional*, defaults to 50.0):         ...

[View in documentation](configuration_t5gemma.py_docs.md)

### `base_model_pp_plan`

Occurrences: 1

Context: ...   "layers.*.mlp.down_proj": "rowwise",     }     base_model_pp_plan = {         "embed_tokens": (["input_ids"], ["inp...

[View in documentation](configuration_t5gemma.py_docs.md)

### `base_model_tp_plan`

Occurrences: 1

Context: ..._to_ignore_at_inference = ["past_key_values"]     base_model_tp_plan = {         "layers.*.self_attn.q_proj": "colwise...

[View in documentation](configuration_t5gemma.py_docs.md)

### `bos_token_id`

Occurrences: 5

Context: ...o 1):             End of stream token id.         bos_token_id (`int`, *optional*, defaults to 2):             B...

[View in documentation](configuration_t5gemma.py_docs.md)

### `classifier_dropout_rate`

Occurrences: 4

Context: ...io for all dropout layers (following T5).         classifier_dropout_rate (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_t5gemma.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ... from typing import Any, Optional, Union  from ...configuration_utils import PreTrainedConfig, layer_type_validation fr...

[View in documentation](configuration_t5gemma.py_docs.md)

### `cross_attention_hidden_size`

Occurrences: 1

Context: ...ntion_dropout = attention_dropout         decoder.cross_attention_hidden_size = encoder.hidden_size         self.decoder = deco...

[View in documentation](configuration_t5gemma.py_docs.md)

### `down_proj`

Occurrences: 1

Context: ....*.mlp.up_proj": "colwise",         "layers.*.mlp.down_proj": "rowwise",     }     base_model_pp_plan = {    ...

[View in documentation](configuration_t5gemma.py_docs.md)

### `dropout_rate`

Occurrences: 9

Context: ...del is used as an encoder/decoder or not.         dropout_rate (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_t5gemma.py_docs.md)

### `embed_tokens`

Occurrences: 1

Context: ...wwise",     }     base_model_pp_plan = {         "embed_tokens": (["input_ids"], ["inputs_embeds"]),         "la...

[View in documentation](configuration_t5gemma.py_docs.md)

### `eos_token_id`

Occurrences: 5

Context: ...ults to 0):             Padding token id.         eos_token_id (`int`, *optional*, defaults to 1):             E...

[View in documentation](configuration_t5gemma.py_docs.md)

### `final_logit_softcapping`

Occurrences: 4

Context: ...        Attention pattern for each layer.         final_logit_softcapping (`float`, *optional*, defaults to 30.0):         ...

[View in documentation](configuration_t5gemma.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ...GemmaModel     >>> t5gemma_config = T5GemmaConfig.from_pretrained("google/t5gemma-2b-2b-prefixlm-it")     >>> model...

[View in documentation](configuration_t5gemma.py_docs.md)

### `full_attention`

Occurrences: 1

Context: ...   "sliding_attention" if bool((i + 1) % 2) else "full_attention" for i in range(self.num_hidden_layers)          ...

[View in documentation](configuration_t5gemma.py_docs.md)

### `gate_proj`

Occurrences: 1

Context: ...lf_attn.o_proj": "rowwise",         "layers.*.mlp.gate_proj": "colwise",         "layers.*.mlp.up_proj": "col...

[View in documentation](configuration_t5gemma.py_docs.md)

### `gelu_pytorch_tanh`

Occurrences: 4

Context: ...n (`str` or `function`, *optional*, defaults to `"gelu_pytorch_tanh"`):             The non-linear activation functio...

[View in documentation](configuration_t5gemma.py_docs.md)

### `head_dim`

Occurrences: 4

Context: ...ult to             `num_attention_heads`.         head_dim (`int`, *optional*, defaults to 256):            ...

[View in documentation](configuration_t5gemma.py_docs.md)

### `hidden_activation`

Occurrences: 4

Context: ...            The attention head dimension.         hidden_activation (`str` or `function`, *optional*, defaults to `"g...

[View in documentation](configuration_t5gemma.py_docs.md)

### `hidden_size`

Occurrences: 5

Context: ...assed when calling [`T5GemmaModuleModel`]         hidden_size (`int`, *optional*, defaults to 2304):           ...

[View in documentation](configuration_t5gemma.py_docs.md)

### `hidden_states`

Occurrences: 4

Context: ...t_ids"], ["inputs_embeds"]),         "layers": (["hidden_states", "attention_mask"], ["hidden_states"]),         ...

[View in documentation](configuration_t5gemma.py_docs.md)

### `initializer_range`

Occurrences: 7

Context: ... that this model might ever be used with.         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_t5gemma.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ...base_model_pp_plan = {         "embed_tokens": (["input_ids"], ["inputs_embeds"]),         "layers": (["hidde...

[View in documentation](configuration_t5gemma.py_docs.md)

### `inputs_embeds`

Occurrences: 1

Context: ...lan = {         "embed_tokens": (["input_ids"], ["inputs_embeds"]),         "layers": (["hidden_states", "attenti...

[View in documentation](configuration_t5gemma.py_docs.md)

### `inputs_ids`

Occurrences: 1

Context: ...okens that can be represented by the             `inputs_ids` passed when calling [`T5GemmaModuleModel`]      ...

[View in documentation](configuration_t5gemma.py_docs.md)

### `intermediate_size`

Occurrences: 4

Context: ... Dimension of the hidden representations.         intermediate_size (`int`, *optional*, defaults to 9216):           ...

[View in documentation](configuration_t5gemma.py_docs.md)

### `is_decoder`

Occurrences: 3

Context: ...all models). Only             relevant if `config.is_decoder=True`.         pad_token_id (`int`, *optional*, d...

[View in documentation](configuration_t5gemma.py_docs.md)

### `is_encoder_decoder`

Occurrences: 4

Context: ...           Configuration for the decoder.         is_encoder_decoder (bool, optional, *optional*, defaults to `True`):...

[View in documentation](configuration_t5gemma.py_docs.md)

### `k_proj`

Occurrences: 1

Context: ...n.q_proj": "colwise",         "layers.*.self_attn.k_proj": "colwise",         "layers.*.self_attn.v_proj":...

[View in documentation](configuration_t5gemma.py_docs.md)

### `key_value`

Occurrences: 1

Context: ...defaults to 4):             This is the number of key_value heads that should be used to implement Grouped Qu...

[View in documentation](configuration_t5gemma.py_docs.md)

### `keys_to_ignore_at_inference`

Occurrences: 2

Context: ...   ```"""      model_type = "t5_gemma_module"     keys_to_ignore_at_inference = ["past_key_values"]     base_model_tp_plan = { ...

[View in documentation](configuration_t5gemma.py_docs.md)

### `layer_type_validation`

Occurrences: 2

Context: ...m ...configuration_utils import PreTrainedConfig, layer_type_validation from ...modeling_rope_utils import RopeParameters...

[View in documentation](configuration_t5gemma.py_docs.md)

### `layer_types`

Occurrences: 7

Context: .... This is the size of the sliding window.         layer_types (`list`, *optional*):             Attention patte...

[View in documentation](configuration_t5gemma.py_docs.md)

### `max_position_embeddings`

Occurrences: 5

Context: ...tion of the `"gelu"` activation function.         max_position_embeddings (`int`, *optional*, defaults to 8192):           ...

[View in documentation](configuration_t5gemma.py_docs.md)

### `model_type`

Occurrences: 2

Context: ... >>> configuration = model.config     ```"""      model_type = "t5_gemma_module"     keys_to_ignore_at_inferen...

[View in documentation](configuration_t5gemma.py_docs.md)

### `modeling_rope_utils`

Occurrences: 1

Context: ...t PreTrainedConfig, layer_type_validation from ...modeling_rope_utils import RopeParameters, rope_config_validation, st...

[View in documentation](configuration_t5gemma.py_docs.md)

### `num_attention_heads`

Occurrences: 6

Context: ...hidden layers in the Transformer decoder.         num_attention_heads (`int`, *optional*, defaults to 8):             N...

[View in documentation](configuration_t5gemma.py_docs.md)

### `num_hidden_layers`

Occurrences: 6

Context: ...    Dimension of the MLP representations.         num_hidden_layers (`int`, *optional*, defaults to 26):             ...

[View in documentation](configuration_t5gemma.py_docs.md)

### `num_key_value_heads`

Occurrences: 6

Context: ...tention layer in the Transformer decoder.         num_key_value_heads (`int`, *optional*, defaults to 4):             T...

[View in documentation](configuration_t5gemma.py_docs.md)

### `o_proj`

Occurrences: 1

Context: ...n.v_proj": "colwise",         "layers.*.self_attn.o_proj": "rowwise",         "layers.*.mlp.gate_proj": "c...

[View in documentation](configuration_t5gemma.py_docs.md)

### `output_attentions`

Occurrences: 1

Context: ...             "output_hidden_states",             "output_attentions",             "_attn_implementation",            ...

[View in documentation](configuration_t5gemma.py_docs.md)

### `output_hidden_states`

Occurrences: 1

Context: ...     shared_attr_with_submodules = [             "output_hidden_states",             "output_attentions",             "_...

[View in documentation](configuration_t5gemma.py_docs.md)

### `pad_token_id`

Occurrences: 5

Context: ...    relevant if `config.is_decoder=True`.         pad_token_id (`int`, *optional*, defaults to 0):             P...

[View in documentation](configuration_t5gemma.py_docs.md)

### `past_key_values`

Occurrences: 2

Context: ...gemma_module"     keys_to_ignore_at_inference = ["past_key_values"]     base_model_tp_plan = {         "layers.*.se...

[View in documentation](configuration_t5gemma.py_docs.md)

### `q_proj`

Occurrences: 1

Context: ...ase_model_tp_plan = {         "layers.*.self_attn.q_proj": "colwise",         "layers.*.self_attn.k_proj":...

[View in documentation](configuration_t5gemma.py_docs.md)

### `query_pre_attn_scalar`

Occurrences: 4

Context: ...ut ratio for the attention probabilities.         query_pre_attn_scalar (`float`, *optional*, defaults to 256):          ...

[View in documentation](configuration_t5gemma.py_docs.md)

### `rms_norm_eps`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         rms_norm_eps (`float`, *optional*, defaults to 1e-06):        ...

[View in documentation](configuration_t5gemma.py_docs.md)

### `rope_config_validation`

Occurrences: 2

Context: ...rom ...modeling_rope_utils import RopeParameters, rope_config_validation, standardize_rope_params   class T5GemmaModuleCon...

[View in documentation](configuration_t5gemma.py_docs.md)

### `rope_parameters`

Occurrences: 5

Context: ...         Whether to tie weight embeddings         rope_parameters (`RopeParameters`, *optional*):             Dicti...

[View in documentation](configuration_t5gemma.py_docs.md)

### `rope_scaling`

Occurrences: 4

Context: ...f.layer_types = layer_types         # Try to set `rope_scaling` if available, otherwise use `rope_parameters`   ...

[View in documentation](configuration_t5gemma.py_docs.md)

### `rope_theta`

Occurrences: 5

Context: ...ictionaty should contain             a value for `rope_theta` and optionally parameters used for scaling in ca...

[View in documentation](configuration_t5gemma.py_docs.md)

### `self_attn`

Occurrences: 4

Context: ...es"]     base_model_tp_plan = {         "layers.*.self_attn.q_proj": "colwise",         "layers.*.self_attn.k...

[View in documentation](configuration_t5gemma.py_docs.md)

### `shared_attr_with_submodules`

Occurrences: 2

Context: ...e      def __setattr__(self, key, value):         shared_attr_with_submodules = [             "output_hidden_states",          ...

[View in documentation](configuration_t5gemma.py_docs.md)

### `sliding_attention`

Occurrences: 1

Context: ...            self.layer_types = [                 "sliding_attention" if bool((i + 1) % 2) else "full_attention" for i...

[View in documentation](configuration_t5gemma.py_docs.md)

### `sliding_window`

Occurrences: 4

Context: ...aling factor used on the attention scores         sliding_window (`int`, *optional*, defaults to 4096):           ...

[View in documentation](configuration_t5gemma.py_docs.md)

### `special_token_key`

Occurrences: 4

Context: ..._size         self.decoder = decoder          for special_token_key in ["bos_token_id", "pad_token_id", "eos_token_id...

[View in documentation](configuration_t5gemma.py_docs.md)

### `standardize_rope_params`

Occurrences: 2

Context: ...ls import RopeParameters, rope_config_validation, standardize_rope_params   class T5GemmaModuleConfig(PreTrainedConfig):   ...

[View in documentation](configuration_t5gemma.py_docs.md)

### `sub_configs`

Occurrences: 1

Context: ..._to_ignore_at_inference = ["past_key_values"]     sub_configs = {"encoder": T5GemmaModuleConfig, "decoder": T5G...

[View in documentation](configuration_t5gemma.py_docs.md)

### `tie_word_embeddings`

Occurrences: 8

Context: ...            Beginning of stream token id.         tie_word_embeddings (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_t5gemma.py_docs.md)

### `to_dict`

Occurrences: 2

Context: ...          encoder = T5GemmaModuleConfig(**encoder.to_dict())         decoder = T5GemmaModuleConfig(**decode...

[View in documentation](configuration_t5gemma.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...   This file was automatically generated from src/transformers/models/t5gemma/modular_t5gemma.py. #             ...

[View in documentation](configuration_t5gemma.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         rms...

[View in documentation](configuration_t5gemma.py_docs.md)

### `typing`

Occurrences: 1

Context: ...issions and # limitations under the License. from typing import Any, Optional, Union  from ...configuratio...

[View in documentation](configuration_t5gemma.py_docs.md)

### `up_proj`

Occurrences: 1

Context: ....mlp.gate_proj": "colwise",         "layers.*.mlp.up_proj": "colwise",         "layers.*.mlp.down_proj": "r...

[View in documentation](configuration_t5gemma.py_docs.md)

### `use_cache`

Occurrences: 8

Context: ...lon used by the rms normalization layers.         use_cache (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_t5gemma.py_docs.md)

### `v_proj`

Occurrences: 1

Context: ...n.k_proj": "colwise",         "layers.*.self_attn.v_proj": "colwise",         "layers.*.self_attn.o_proj":...

[View in documentation](configuration_t5gemma.py_docs.md)

### `vocab_size`

Occurrences: 9

Context: ...Config`] for more information.      Args:         vocab_size (`int`, *optional*, defaults to 256000):         ...

[View in documentation](configuration_t5gemma.py_docs.md)

