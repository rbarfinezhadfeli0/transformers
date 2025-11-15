# Keywords: modular_ministral.py

**File**: `src/transformers/models/ministral/modular_ministral.py`
**Keywords extracted**: 104

---

## Keyword Index

### `BaseModelOutputWithPast`

Occurrences: 3

Context: ...indow_causal_mask from ...modeling_outputs import BaseModelOutputWithPast from ...modeling_rope_utils import RopeParameters...

[View in documentation](modular_ministral.py_docs.md)

### `Cache`

Occurrences: 2

Context: ... from torch import nn  from ...cache_utils import Cache, DynamicCache from ...configuration_utils import ...

[View in documentation](modular_ministral.py_docs.md)

### `DynamicCache`

Occurrences: 2

Context: ...orch import nn  from ...cache_utils import Cache, DynamicCache from ...configuration_utils import PreTrainedConf...

[View in documentation](modular_ministral.py_docs.md)

### `FloatTensor`

Occurrences: 1

Context: ...he] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,         use_cache: Optional[bool] = None...

[View in documentation](modular_ministral.py_docs.md)

### `LongTensor`

Occurrences: 3

Context: ...(         self,         input_ids: Optional[torch.LongTensor] = None,         attention_mask: Optional[torch.T...

[View in documentation](modular_ministral.py_docs.md)

### `MinistralAttention`

Occurrences: 1

Context: ...   class MinistralMLP(Qwen2MLP):     pass   class MinistralAttention(Qwen2Attention):     def __init__(self, config, l...

[View in documentation](modular_ministral.py_docs.md)

### `MinistralConfig`

Occurrences: 5

Context: ...Qwen2RMSNorm,     Qwen2RotaryEmbedding, )   class MinistralConfig(MistralConfig, PreTrainedConfig):     r"""     Th...

[View in documentation](modular_ministral.py_docs.md)

### `MinistralDecoderLayer`

Occurrences: 1

Context: ... MinistralRMSNorm(Qwen2RMSNorm):     pass   class MinistralDecoderLayer(Qwen2DecoderLayer):     pass   class MinistralPre...

[View in documentation](modular_ministral.py_docs.md)

### `MinistralForCausalLM`

Occurrences: 2

Context: ..._values if use_cache else None,         )   class MinistralForCausalLM(Qwen2ForCausalLM):     pass   class MinistralForS...

[View in documentation](modular_ministral.py_docs.md)

### `MinistralForQuestionAnswering`

Occurrences: 2

Context: ...on(Qwen2ForTokenClassification):     pass   class MinistralForQuestionAnswering(Qwen2ForQuestionAnswering):     pass   __all__ = ...

[View in documentation](modular_ministral.py_docs.md)

### `MinistralForSequenceClassification`

Occurrences: 2

Context: ...alForCausalLM(Qwen2ForCausalLM):     pass   class MinistralForSequenceClassification(Qwen2ForSequenceClassification):     pass   class...

[View in documentation](modular_ministral.py_docs.md)

### `MinistralForTokenClassification`

Occurrences: 2

Context: ...Qwen2ForSequenceClassification):     pass   class MinistralForTokenClassification(Qwen2ForTokenClassification):     pass   class Mi...

[View in documentation](modular_ministral.py_docs.md)

### `MinistralMLP`

Occurrences: 1

Context: ...eta)         rope_config_validation(self)   class MinistralMLP(Qwen2MLP):     pass   class MinistralAttention(Qw...

[View in documentation](modular_ministral.py_docs.md)

### `MinistralModel`

Occurrences: 6

Context: ...iguration class to store the configuration of a [`MinistralModel`]. It is used to instantiate an     Ministral mod...

[View in documentation](modular_ministral.py_docs.md)

### `MinistralPreTrainedModel`

Occurrences: 2

Context: ...DecoderLayer(Qwen2DecoderLayer):     pass   class MinistralPreTrainedModel(Qwen2PreTrainedModel):     pass   class Ministral...

[View in documentation](modular_ministral.py_docs.md)

### `MinistralRMSNorm`

Occurrences: 1

Context: ..._value_heads * self.head_dim, bias=False)   class MinistralRMSNorm(Qwen2RMSNorm):     pass   class MinistralDecoderL...

[View in documentation](modular_ministral.py_docs.md)

### `MinistralRotaryEmbedding`

Occurrences: 1

Context: ...inedModel(Qwen2PreTrainedModel):     pass   class MinistralRotaryEmbedding(Qwen2RotaryEmbedding):     pass   class Ministral...

[View in documentation](modular_ministral.py_docs.md)

### `MistralConfig`

Occurrences: 2

Context: ...nputs from ..mistral.configuration_mistral import MistralConfig from ..qwen2.modeling_qwen2 import (     Qwen2Att...

[View in documentation](modular_ministral.py_docs.md)

### `Optional`

Occurrences: 28

Context: ...from typing import Optional  import torch from torch import nn  from ...cache...

[View in documentation](modular_ministral.py_docs.md)

### `PreTrainedConfig`

Occurrences: 5

Context: ..., DynamicCache from ...configuration_utils import PreTrainedConfig from ...masking_utils import create_causal_mask, ...

[View in documentation](modular_ministral.py_docs.md)

### `RopeParameters`

Occurrences: 3

Context: ...OutputWithPast from ...modeling_rope_utils import RopeParameters, rope_config_validation, standardize_rope_params ...

[View in documentation](modular_ministral.py_docs.md)

### `TransformersKwargs`

Occurrences: 2

Context: ...ocessing_utils import Unpack from ...utils import TransformersKwargs, auto_docstring from ...utils.generic import chec...

[View in documentation](modular_ministral.py_docs.md)

### `Unpack`

Occurrences: 2

Context: ...rdize_rope_params from ...processing_utils import Unpack from ...utils import TransformersKwargs, auto_doc...

[View in documentation](modular_ministral.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ... ^ (inputs_embeds is not None):             raise ValueError("You must specify exactly one of input_ids or inp...

[View in documentation](modular_ministral.py_docs.md)

### `__init__`

Occurrences: 6

Context: ...    ```"""      model_type = "ministral"      def __init__(         self,         vocab_size: Optional[int] ...

[View in documentation](modular_ministral.py_docs.md)

### `attention_dropout`

Occurrences: 4

Context: ...If not specified, will default to `4096`.         attention_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](modular_ministral.py_docs.md)

### `attention_mask`

Occurrences: 5

Context: ...t_ids: Optional[torch.LongTensor] = None,         attention_mask: Optional[torch.Tensor] = None,         position_...

[View in documentation](modular_ministral.py_docs.md)

### `attention_type`

Occurrences: 1

Context: ... attention_mask=causal_mask_mapping[decoder_layer.attention_type],                 position_ids=position_ids,     ...

[View in documentation](modular_ministral.py_docs.md)

### `auto_docstring`

Occurrences: 2

Context: ...t Unpack from ...utils import TransformersKwargs, auto_docstring from ...utils.generic import check_model_inputs f...

[View in documentation](modular_ministral.py_docs.md)

### `bos_token_id`

Occurrences: 4

Context: ...             The id of the padding token.         bos_token_id (`int`, *optional*, defaults to 1):             T...

[View in documentation](modular_ministral.py_docs.md)

### `cache_position`

Occurrences: 8

Context: ...        use_cache: Optional[bool] = None,         cache_position: Optional[torch.LongTensor] = None,         **kwa...

[View in documentation](modular_ministral.py_docs.md)

### `cache_utils`

Occurrences: 1

Context: ...ional  import torch from torch import nn  from ...cache_utils import Cache, DynamicCache from ...configuration_...

[View in documentation](modular_ministral.py_docs.md)

### `causal_mask_mapping`

Occurrences: 3

Context: ...ared by e.g. `generate`         if not isinstance(causal_mask_mapping := attention_mask, dict):             # Prepare m...

[View in documentation](modular_ministral.py_docs.md)

### `check_model_inputs`

Occurrences: 2

Context: ...args, auto_docstring from ...utils.generic import check_model_inputs from ..mistral.configuration_mistral import Mistr...

[View in documentation](modular_ministral.py_docs.md)

### `configuration_mistral`

Occurrences: 1

Context: ....generic import check_model_inputs from ..mistral.configuration_mistral import MistralConfig from ..qwen2.modeling_qwen2 ...

[View in documentation](modular_ministral.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ......cache_utils import Cache, DynamicCache from ...configuration_utils import PreTrainedConfig from ...masking_utils imp...

[View in documentation](modular_ministral.py_docs.md)

### `create_causal_mask`

Occurrences: 2

Context: ...ort PreTrainedConfig from ...masking_utils import create_causal_mask, create_sliding_window_causal_mask from ...modeli...

[View in documentation](modular_ministral.py_docs.md)

### `create_sliding_window_causal_mask`

Occurrences: 2

Context: ... from ...masking_utils import create_causal_mask, create_sliding_window_causal_mask from ...modeling_outputs import BaseModelOutputWi...

[View in documentation](modular_ministral.py_docs.md)

### `decoder_layer`

Occurrences: 3

Context: ...ary_emb(hidden_states, position_ids)          for decoder_layer in self.layers[: self.config.num_hidden_layers]: ...

[View in documentation](modular_ministral.py_docs.md)

### `embed_tokens`

Occurrences: 1

Context: ..._embeds is None:             inputs_embeds = self.embed_tokens(input_ids)          if use_cache and past_key_val...

[View in documentation](modular_ministral.py_docs.md)

### `eos_token_id`

Occurrences: 4

Context: ... id of the "beginning-of-sequence" token.         eos_token_id (`int`, *optional*, defaults to 2):             T...

[View in documentation](modular_ministral.py_docs.md)

### `forward`

Occurrences: 1

Context: ...@check_model_inputs()     @auto_docstring     def forward(         self,         input_ids: Optional[torch....

[View in documentation](modular_ministral.py_docs.md)

### `full_attention`

Occurrences: 2

Context: ...tention" if self.sliding_window is not None else "full_attention"             ] * num_hidden_layers          # Val...

[View in documentation](modular_ministral.py_docs.md)

### `get_seq_length`

Occurrences: 1

Context: ...e:             past_seen_tokens = past_key_values.get_seq_length() if past_key_values is not None else 0          ...

[View in documentation](modular_ministral.py_docs.md)

### `has_sliding_layers`

Occurrences: 1

Context: ...        super().__init__(config)         del self.has_sliding_layers      @check_model_inputs()     @auto_docstring   ...

[View in documentation](modular_ministral.py_docs.md)

### `head_dim`

Occurrences: 7

Context: ...it is not specified, will default to `8`.         head_dim (`int`, *optional*, defaults to `hidden_size // n...

[View in documentation](modular_ministral.py_docs.md)

### `hidden_act`

Occurrences: 4

Context: ...            The attention head dimension.         hidden_act (`str` or `function`, *optional*, defaults to `"s...

[View in documentation](modular_ministral.py_docs.md)

### `hidden_size`

Occurrences: 8

Context: ...s` passed when calling [`MinistralModel`]         hidden_size (`int`, *optional*, defaults to 4096):           ...

[View in documentation](modular_ministral.py_docs.md)

### `hidden_states`

Occurrences: 7

Context: ...ausal_mask(**mask_kwargs),             }          hidden_states = inputs_embeds         position_embeddings = sel...

[View in documentation](modular_ministral.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ... allows sequence of up to 4096*32 tokens.         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](modular_ministral.py_docs.md)

### `input_embeds`

Occurrences: 1

Context: ...          "config": self.config,                 "input_embeds": inputs_embeds,                 "attention_mask"...

[View in documentation](modular_ministral.py_docs.md)

### `input_ids`

Occurrences: 4

Context: ..._docstring     def forward(         self,         input_ids: Optional[torch.LongTensor] = None,         atten...

[View in documentation](modular_ministral.py_docs.md)

### `inputs_embeds`

Occurrences: 9

Context: ... past_key_values: Optional[Cache] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,         use_...

[View in documentation](modular_ministral.py_docs.md)

### `inputs_ids`

Occurrences: 1

Context: ...okens that can be represented by the             `inputs_ids` passed when calling [`MinistralModel`]         h...

[View in documentation](modular_ministral.py_docs.md)

### `intermediate_size`

Occurrences: 4

Context: ... Dimension of the hidden representations.         intermediate_size (`int`, *optional*, defaults to 14336):          ...

[View in documentation](modular_ministral.py_docs.md)

### `is_decoder`

Occurrences: 1

Context: ...all models). Only             relevant if `config.is_decoder=True`.         pad_token_id (`int`, *optional*): ...

[View in documentation](modular_ministral.py_docs.md)

### `k_proj`

Occurrences: 1

Context: ...n_heads * self.head_dim, bias=False)         self.k_proj = nn.Linear(config.hidden_size, config.num_key_va...

[View in documentation](modular_ministral.py_docs.md)

### `key_value`

Occurrences: 1

Context: ...defaults to 8):             This is the number of key_value heads that should be used to implement Grouped Qu...

[View in documentation](modular_ministral.py_docs.md)

### `last_hidden_state`

Occurrences: 1

Context: ...      return BaseModelOutputWithPast(             last_hidden_state=hidden_states,             past_key_values=past_k...

[View in documentation](modular_ministral.py_docs.md)

### `layer_idx`

Occurrences: 2

Context: ...n(Qwen2Attention):     def __init__(self, config, layer_idx: int):         super().__init__(config, layer_idx...

[View in documentation](modular_ministral.py_docs.md)

### `layer_types`

Occurrences: 6

Context: ...ut ratio for the attention probabilities.         layer_types (`list`, *optional*):             Attention patte...

[View in documentation](modular_ministral.py_docs.md)

### `mask_kwargs`

Occurrences: 3

Context: ...             # Prepare mask arguments             mask_kwargs = {                 "config": self.config,       ...

[View in documentation](modular_ministral.py_docs.md)

### `masking_utils`

Occurrences: 1

Context: ...nfiguration_utils import PreTrainedConfig from ...masking_utils import create_causal_mask, create_sliding_window_...

[View in documentation](modular_ministral.py_docs.md)

### `max_position_embeddings`

Occurrences: 5

Context: ...tion (function or string) in the decoder.         max_position_embeddings (`int`, *optional*, defaults to `4096*32`):      ...

[View in documentation](modular_ministral.py_docs.md)

### `model_type`

Occurrences: 1

Context: ... >>> configuration = model.config     ```"""      model_type = "ministral"      def __init__(         self,   ...

[View in documentation](modular_ministral.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ...l_mask, create_sliding_window_causal_mask from ...modeling_outputs import BaseModelOutputWithPast from ...modeling_r...

[View in documentation](modular_ministral.py_docs.md)

### `modeling_rope_utils`

Occurrences: 1

Context: ...ng_outputs import BaseModelOutputWithPast from ...modeling_rope_utils import RopeParameters, rope_config_validation, st...

[View in documentation](modular_ministral.py_docs.md)

### `num_attention_heads`

Occurrences: 8

Context: ...hidden layers in the Transformer encoder.         num_attention_heads (`int`, *optional*, defaults to 32):             ...

[View in documentation](modular_ministral.py_docs.md)

### `num_hidden_layers`

Occurrences: 6

Context: ...    Dimension of the MLP representations.         num_hidden_layers (`int`, *optional*, defaults to 32):             ...

[View in documentation](modular_ministral.py_docs.md)

### `num_key_value_heads`

Occurrences: 10

Context: ...tention layer in the Transformer encoder.         num_key_value_heads (`int`, *optional*, defaults to 8):             T...

[View in documentation](modular_ministral.py_docs.md)

### `pad_token_id`

Occurrences: 4

Context: ...    relevant if `config.is_decoder=True`.         pad_token_id (`int`, *optional*):             The id of the pa...

[View in documentation](modular_ministral.py_docs.md)

### `past_key_values`

Occurrences: 11

Context: ...n_ids: Optional[torch.LongTensor] = None,         past_key_values: Optional[Cache] = None,         inputs_embeds: O...

[View in documentation](modular_ministral.py_docs.md)

### `past_seen_tokens`

Occurrences: 3

Context: ...)          if cache_position is None:             past_seen_tokens = past_key_values.get_seq_length() if past_key_va...

[View in documentation](modular_ministral.py_docs.md)

### `position_embeddings`

Occurrences: 3

Context: ... }          hidden_states = inputs_embeds         position_embeddings = self.rotary_emb(hidden_states, position_ids)   ...

[View in documentation](modular_ministral.py_docs.md)

### `position_ids`

Occurrences: 8

Context: ...tion_mask: Optional[torch.Tensor] = None,         position_ids: Optional[torch.LongTensor] = None,         past_...

[View in documentation](modular_ministral.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...onfig_validation, standardize_rope_params from ...processing_utils import Unpack from ...utils import TransformersKw...

[View in documentation](modular_ministral.py_docs.md)

### `q_proj`

Occurrences: 1

Context: ...atch Mistral: q/k/v do not have bias         self.q_proj = nn.Linear(config.hidden_size, config.num_attent...

[View in documentation](modular_ministral.py_docs.md)

### `rms_norm_eps`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         rms_norm_eps (`float`, *optional*, defaults to 1e-06):        ...

[View in documentation](modular_ministral.py_docs.md)

### `rope_config_validation`

Occurrences: 2

Context: ...rom ...modeling_rope_utils import RopeParameters, rope_config_validation, standardize_rope_params from ...processing_utils...

[View in documentation](modular_ministral.py_docs.md)

### `rope_parameters`

Occurrences: 5

Context: ...nd output word embeddings should be tied.         rope_parameters (`RopeParameters`, *optional*):             Dicti...

[View in documentation](modular_ministral.py_docs.md)

### `rope_scaling`

Occurrences: 4

Context: ...f.layer_types = layer_types         # Try to set `rope_scaling` if available, otherwise use `rope_parameters`   ...

[View in documentation](modular_ministral.py_docs.md)

### `rope_theta`

Occurrences: 5

Context: ...ictionaty should contain             a value for `rope_theta` and optionally parameters used for scaling in ca...

[View in documentation](modular_ministral.py_docs.md)

### `rotary_emb`

Occurrences: 1

Context: ... inputs_embeds         position_embeddings = self.rotary_emb(hidden_states, position_ids)          for decoder...

[View in documentation](modular_ministral.py_docs.md)

### `sliding_attention`

Occurrences: 2

Context: ...            self.layer_types = [                 "sliding_attention" if self.sliding_window is not None else "full_at...

[View in documentation](modular_ministral.py_docs.md)

### `sliding_window`

Occurrences: 5

Context: ...   with longer `max_position_embeddings`.         sliding_window (`int`, *optional*, defaults to 4096):           ...

[View in documentation](modular_ministral.py_docs.md)

### `standardize_rope_params`

Occurrences: 2

Context: ...ls import RopeParameters, rope_config_validation, standardize_rope_params from ...processing_utils import Unpack from ...ut...

[View in documentation](modular_ministral.py_docs.md)

### `tie_word_embeddings`

Occurrences: 4

Context: ...   The id of the "end-of-sequence" token.         tie_word_embeddings (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](modular_ministral.py_docs.md)

### `torch`

Occurrences: 8

Context: ...from typing import Optional  import torch from torch import nn  from ...cache_utils import ...

[View in documentation](modular_ministral.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...ttern for each layer.      ```python     >>> from transformers import MinistralModel, MinistralConfig      >>> #...

[View in documentation](modular_ministral.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         rms...

[View in documentation](modular_ministral.py_docs.md)

### `typing`

Occurrences: 1

Context: ...from typing import Optional  import torch from torch import n...

[View in documentation](modular_ministral.py_docs.md)

### `use_cache`

Occurrences: 9

Context: ...lon used by the rms normalization layers.         use_cache (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](modular_ministral.py_docs.md)

### `v_proj`

Occurrences: 1

Context: ...e_heads * self.head_dim, bias=False)         self.v_proj = nn.Linear(config.hidden_size, config.num_key_va...

[View in documentation](modular_ministral.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...onfig`] for more information.       Args:         vocab_size (`int`, *optional*, defaults to 32000):          ...

[View in documentation](modular_ministral.py_docs.md)

