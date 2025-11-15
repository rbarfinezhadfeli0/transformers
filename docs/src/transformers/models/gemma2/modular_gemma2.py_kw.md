# Keywords: modular_gemma2.py

**File**: `src/transformers/models/gemma2/modular_gemma2.py`
**Keywords extracted**: 195

---

## Keyword Index

### `ACT2FN`

Occurrences: 2

Context: ...import torch.nn as nn  from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache fr...

[View in documentation](modular_gemma2.py_docs.md)

### `ALL_ATTENTION_FUNCTIONS`

Occurrences: 2

Context: ...dize_rope_params, ) from ...modeling_utils import ALL_ATTENTION_FUNCTIONS from ...processing_utils import Unpack from ...ut...

[View in documentation](modular_gemma2.py_docs.md)

### `AutoTokenizer`

Occurrences: 2

Context: ...   ```python         >>> from transformers import AutoTokenizer, Gemma2ForCausalLM          >>> model = Gemma2For...

[View in documentation](modular_gemma2.py_docs.md)

### `BaseModelOutputWithPast`

Occurrences: 4

Context: ...heckpointingLayer from ...modeling_outputs import BaseModelOutputWithPast, CausalLMOutputWithPast from ...modeling_rope_uti...

[View in documentation](modular_gemma2.py_docs.md)

### `Cache`

Occurrences: 5

Context: ...ivations import ACT2FN from ...cache_utils import Cache, DynamicCache from ...configuration_utils import ...

[View in documentation](modular_gemma2.py_docs.md)

### `Callable`

Occurrences: 3

Context: ...ns under the License. from collections.abc import Callable from typing import Optional, Union  import torch ...

[View in documentation](modular_gemma2.py_docs.md)

### `DynamicCache`

Occurrences: 2

Context: ...s import ACT2FN from ...cache_utils import Cache, DynamicCache from ...configuration_utils import PreTrainedConf...

[View in documentation](modular_gemma2.py_docs.md)

### `FlashAttentionKwargs`

Occurrences: 2

Context: ...ask from ...modeling_flash_attention_utils import FlashAttentionKwargs from ...modeling_layers import GradientCheckpoint...

[View in documentation](modular_gemma2.py_docs.md)

### `FloatTensor`

Occurrences: 5

Context: ...r] = None,         **kwargs,     ) -> tuple[torch.FloatTensor, Optional[tuple[torch.FloatTensor, torch.FloatTen...

[View in documentation](modular_gemma2.py_docs.md)

### `Gemma2Attention`

Occurrences: 2

Context: ...us()     return attn_output, attn_weights   class Gemma2Attention(GemmaAttention):     def __init__(self, config: G...

[View in documentation](modular_gemma2.py_docs.md)

### `Gemma2Config`

Occurrences: 8

Context: ...)   logger = logging.get_logger(__name__)   class Gemma2Config(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](modular_gemma2.py_docs.md)

### `Gemma2DecoderLayer`

Occurrences: 2

Context: ...         return attn_output, attn_weights   class Gemma2DecoderLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modular_gemma2.py_docs.md)

### `Gemma2ForCausalLM`

Occurrences: 4

Context: ...     attentions=all_self_attns,         )   class Gemma2ForCausalLM(GemmaForCausalLM):     def __init__(self, config)...

[View in documentation](modular_gemma2.py_docs.md)

### `Gemma2ForSequenceClassification`

Occurrences: 2

Context: ... attentions=outputs.attentions,         )   class Gemma2ForSequenceClassification(GemmaForSequenceClassification):     pass   class...

[View in documentation](modular_gemma2.py_docs.md)

### `Gemma2ForTokenClassification`

Occurrences: 2

Context: ...GemmaForSequenceClassification):     pass   class Gemma2ForTokenClassification(GemmaForTokenClassification):     pass   __all__ ...

[View in documentation](modular_gemma2.py_docs.md)

### `Gemma2MLP`

Occurrences: 2

Context: ...ass Gemma2RMSNorm(GemmaRMSNorm):     pass   class Gemma2MLP(GemmaMLP):     def __init__(self, config):       ...

[View in documentation](modular_gemma2.py_docs.md)

### `Gemma2Model`

Occurrences: 7

Context: ...iguration class to store the configuration of a [`Gemma2Model`]. It is used to instantiate an Gemma2     model ...

[View in documentation](modular_gemma2.py_docs.md)

### `Gemma2PreTrainedModel`

Occurrences: 2

Context: ...lf_attn_weights,)          return outputs   class Gemma2PreTrainedModel(GemmaPreTrainedModel):     pass   class Gemma2Mod...

[View in documentation](modular_gemma2.py_docs.md)

### `Gemma2RMSNorm`

Occurrences: 5

Context: ...eta)         rope_config_validation(self)   class Gemma2RMSNorm(GemmaRMSNorm):     pass   class Gemma2MLP(GemmaML...

[View in documentation](modular_gemma2.py_docs.md)

### `Gemma2RotaryEmbedding`

Occurrences: 2

Context: ...act_fn = ACT2FN[config.hidden_activation]   class Gemma2RotaryEmbedding(GemmaRotaryEmbedding):     def __init__(self, con...

[View in documentation](modular_gemma2.py_docs.md)

### `GemmaAttention`

Occurrences: 2

Context: ... logging from ..gemma.modeling_gemma import (     GemmaAttention,     GemmaForCausalLM,     GemmaForSequenceClassi...

[View in documentation](modular_gemma2.py_docs.md)

### `GemmaForSequenceClassification`

Occurrences: 2

Context: ...t (     GemmaAttention,     GemmaForCausalLM,     GemmaForSequenceClassification,     GemmaForTokenClassification,     GemmaMLP,  ...

[View in documentation](modular_gemma2.py_docs.md)

### `GemmaForTokenClassification`

Occurrences: 2

Context: ...CausalLM,     GemmaForSequenceClassification,     GemmaForTokenClassification,     GemmaMLP,     GemmaModel,     GemmaPreTraine...

[View in documentation](modular_gemma2.py_docs.md)

### `GemmaModel`

Occurrences: 2

Context: ...   GemmaForTokenClassification,     GemmaMLP,     GemmaModel,     GemmaPreTrainedModel,     GemmaRMSNorm,     ...

[View in documentation](modular_gemma2.py_docs.md)

### `GemmaPreTrainedModel`

Occurrences: 2

Context: ...Classification,     GemmaMLP,     GemmaModel,     GemmaPreTrainedModel,     GemmaRMSNorm,     GemmaRotaryEmbedding,     ...

[View in documentation](modular_gemma2.py_docs.md)

### `GemmaRotaryEmbedding`

Occurrences: 2

Context: ...,     GemmaPreTrainedModel,     GemmaRMSNorm,     GemmaRotaryEmbedding,     apply_rotary_pos_emb,     repeat_kv, )   log...

[View in documentation](modular_gemma2.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ...ashAttentionKwargs from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutputWi...

[View in documentation](modular_gemma2.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2024 Google Inc. HuggingFace Inc. team. All rights reserved. # # # Licensed un...

[View in documentation](modular_gemma2.py_docs.md)

### `LongTensor`

Occurrences: 10

Context: ...e] = None,         cache_position: Optional[torch.LongTensor] = None,         **kwargs: Unpack[FlashAttentionK...

[View in documentation](modular_gemma2.py_docs.md)

### `ModuleList`

Occurrences: 1

Context: ...super().__init__(config)         self.layers = nn.ModuleList(             [Gemma2DecoderLayer(config, layer_id...

[View in documentation](modular_gemma2.py_docs.md)

### `Optional`

Occurrences: 62

Context: ...ollections.abc import Callable from typing import Optional, Union  import torch import torch.nn as nn  from ...

[View in documentation](modular_gemma2.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ..., DynamicCache from ...configuration_utils import PreTrainedConfig, layer_type_validation from ...masking_utils impo...

[View in documentation](modular_gemma2.py_docs.md)

### `RopeParameters`

Occurrences: 4

Context: ..._rope_utils import (     ROPE_INIT_FUNCTIONS,     RopeParameters,     dynamic_rope_update,     rope_config_validat...

[View in documentation](modular_gemma2.py_docs.md)

### `TransformersKwargs`

Occurrences: 2

Context: ...ocessing_utils import Unpack from ...utils import TransformersKwargs, logging from ..gemma.modeling_gemma import (    ...

[View in documentation](modular_gemma2.py_docs.md)

### `Unpack`

Occurrences: 3

Context: ...TENTION_FUNCTIONS from ...processing_utils import Unpack from ...utils import TransformersKwargs, logging ...

[View in documentation](modular_gemma2.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ... ^ (inputs_embeds is not None):             raise ValueError("You must specify exactly one of input_ids or inp...

[View in documentation](modular_gemma2.py_docs.md)

### `__init__`

Occurrences: 14

Context: ...dden_states"], ["hidden_states"]),     }      def __init__(         self,         vocab_size: Optional[int] ...

[View in documentation](modular_gemma2.py_docs.md)

### `act_fn`

Occurrences: 1

Context: ...g):         super().__init__(config)         self.act_fn = ACT2FN[config.hidden_activation]   class Gemma2...

[View in documentation](modular_gemma2.py_docs.md)

### `all_hidden_states`

Occurrences: 4

Context: ...es * normalizer          # decoder layers         all_hidden_states = () if output_hidden_states else None         al...

[View in documentation](modular_gemma2.py_docs.md)

### `all_self_attns`

Occurrences: 3

Context: ...es = () if output_hidden_states else None         all_self_attns = () if output_attentions else None          for ...

[View in documentation](modular_gemma2.py_docs.md)

### `apply_rotary_pos_emb`

Occurrences: 2

Context: ...,     GemmaRMSNorm,     GemmaRotaryEmbedding,     apply_rotary_pos_emb,     repeat_kv, )   logger = logging.get_logger(_...

[View in documentation](modular_gemma2.py_docs.md)

### `attention_bias`

Occurrences: 4

Context: ...   with longer `max_position_embeddings`.         attention_bias (`bool`, defaults to `False`, *optional*, default...

[View in documentation](modular_gemma2.py_docs.md)

### `attention_dropout`

Occurrences: 7

Context: ... projection layers during self-attention.         attention_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](modular_gemma2.py_docs.md)

### `attention_interface`

Occurrences: 3

Context: ...ue_states, self.layer_idx, cache_kwargs)          attention_interface: Callable = eager_attention_forward         if se...

[View in documentation](modular_gemma2.py_docs.md)

### `attention_mask`

Occurrences: 17

Context: ..._embeds"]),         "layers": (["hidden_states", "attention_mask"], ["hidden_states"]),         "norm": (["hidden_...

[View in documentation](modular_gemma2.py_docs.md)

### `attention_scaling`

Occurrences: 3

Context: ..._FUNCTIONS[self.rope_type]         inv_freq, self.attention_scaling = rope_init_fn(self.config, device)          self...

[View in documentation](modular_gemma2.py_docs.md)

### `attention_type`

Occurrences: 2

Context: ...en_size         self.config = config         self.attention_type = config.layer_types[layer_idx]         self.self...

[View in documentation](modular_gemma2.py_docs.md)

### `attn_logit_softcapping`

Occurrences: 7

Context: ... applying tanh softcapping on the logits.         attn_logit_softcapping (`float`, *optional*, defaults to 50.0):         ...

[View in documentation](modular_gemma2.py_docs.md)

### `attn_output`

Occurrences: 10

Context: ...weights, p=dropout, training=module.training)     attn_output = torch.matmul(attn_weights, value_states)     at...

[View in documentation](modular_gemma2.py_docs.md)

### `attn_weights`

Occurrences: 17

Context: ...epeat_kv(value, module.num_key_value_groups)      attn_weights = torch.matmul(query, key_states.transpose(2, 3))...

[View in documentation](modular_gemma2.py_docs.md)

### `base_model_pp_plan`

Occurrences: 1

Context: ...   "layers.*.mlp.down_proj": "rowwise",     }     base_model_pp_plan = {         "embed_tokens": (["input_ids"], ["inp...

[View in documentation](modular_gemma2.py_docs.md)

### `base_model_tp_plan`

Occurrences: 1

Context: ..._to_ignore_at_inference = ["past_key_values"]     base_model_tp_plan = {         "layers.*.self_attn.q_proj": "colwise...

[View in documentation](modular_gemma2.py_docs.md)

### `batch_decode`

Occurrences: 1

Context: ...s.input_ids, max_length=30)         >>> tokenizer.batch_decode(generate_ids, skip_special_tokens=True, clean_up_...

[View in documentation](modular_gemma2.py_docs.md)

### `bos_token_id`

Occurrences: 4

Context: ...o 1):             End of stream token id.         bos_token_id (`int`, *optional*, defaults to 2):             B...

[View in documentation](modular_gemma2.py_docs.md)

### `cache_kwargs`

Occurrences: 2

Context: ..._position needed for the static cache             cache_kwargs = {"sin": sin, "cos": cos, "cache_position": cach...

[View in documentation](modular_gemma2.py_docs.md)

### `cache_position`

Occurrences: 18

Context: ... past_key_values: Optional[Cache] = None,         cache_position: Optional[torch.LongTensor] = None,         **kwa...

[View in documentation](modular_gemma2.py_docs.md)

### `cache_utils`

Occurrences: 1

Context: ... as nn  from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache from ...configuration_...

[View in documentation](modular_gemma2.py_docs.md)

### `causal_mask`

Occurrences: 2

Context: ... # no matter the length, we just slice it         causal_mask = attention_mask[:, :, :, : key_states.shape[-2]]...

[View in documentation](modular_gemma2.py_docs.md)

### `causal_mask_mapping`

Occurrences: 3

Context: ...ared by e.g. `generate`         if not isinstance(causal_mask_mapping := attention_mask, dict):             # Prepare m...

[View in documentation](modular_gemma2.py_docs.md)

### `clean_up_tokenization_spaces`

Occurrences: 1

Context: ...ch_decode(generate_ids, skip_special_tokens=True, clean_up_tokenization_spaces=False)[0]         "What is your favorite condimen...

[View in documentation](modular_gemma2.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...issions and # limitations under the License. from collections.abc import Callable from typing import Optional, Unio...

[View in documentation](modular_gemma2.py_docs.md)

### `compute_default_rope_parameters`

Occurrences: 1

Context: ...rope_type"]         rope_init_fn: Callable = self.compute_default_rope_parameters         if self.rope_type != "default":          ...

[View in documentation](modular_gemma2.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ......cache_utils import Cache, DynamicCache from ...configuration_utils import PreTrainedConfig, layer_type_validation fr...

[View in documentation](modular_gemma2.py_docs.md)

### `create_causal_mask`

Occurrences: 2

Context: ...ayer_type_validation from ...masking_utils import create_causal_mask, create_sliding_window_causal_mask from ...modeli...

[View in documentation](modular_gemma2.py_docs.md)

### `create_sliding_window_causal_mask`

Occurrences: 2

Context: ... from ...masking_utils import create_causal_mask, create_sliding_window_causal_mask from ...modeling_flash_attention_utils import Fla...

[View in documentation](modular_gemma2.py_docs.md)

### `dec_attn`

Occurrences: 1

Context: ...nsists of (dec_features, layer_state, dec_hidden, dec_attn)         outputs: BaseModelOutputWithPast = self....

[View in documentation](modular_gemma2.py_docs.md)

### `dec_features`

Occurrences: 1

Context: ...         )         # decoder outputs consists of (dec_features, layer_state, dec_hidden, dec_attn)         outpu...

[View in documentation](modular_gemma2.py_docs.md)

### `dec_hidden`

Occurrences: 1

Context: ...r outputs consists of (dec_features, layer_state, dec_hidden, dec_attn)         outputs: BaseModelOutputWithPa...

[View in documentation](modular_gemma2.py_docs.md)

### `decoder_layer`

Occurrences: 3

Context: ... = () if output_attentions else None          for decoder_layer in self.layers[: self.config.num_hidden_layers]: ...

[View in documentation](modular_gemma2.py_docs.md)

### `device_type`

Occurrences: 3

Context: ...anded = position_ids[:, None, :].float()          device_type = x.device.type if isinstance(x.device.type, str)...

[View in documentation](modular_gemma2.py_docs.md)

### `down_proj`

Occurrences: 1

Context: ....*.mlp.up_proj": "colwise",         "layers.*.mlp.down_proj": "rowwise",     }     base_model_pp_plan = {    ...

[View in documentation](modular_gemma2.py_docs.md)

### `dynamic_rope_update`

Occurrences: 2

Context: ...     ROPE_INIT_FUNCTIONS,     RopeParameters,     dynamic_rope_update,     rope_config_validation,     standardize_rope...

[View in documentation](modular_gemma2.py_docs.md)

### `eager_attention_forward`

Occurrences: 2

Context: ...os.to(dtype=x.dtype), sin.to(dtype=x.dtype)   def eager_attention_forward(     module: nn.Module,     query: torch.Tensor, ...

[View in documentation](modular_gemma2.py_docs.md)

### `embed_tokens`

Occurrences: 2

Context: ...wwise",     }     base_model_pp_plan = {         "embed_tokens": (["input_ids"], ["inputs_embeds"]),         "la...

[View in documentation](modular_gemma2.py_docs.md)

### `eos_token_id`

Occurrences: 4

Context: ...ults to 0):             Padding token id.         eos_token_id (`int`, *optional*, defaults to 1):             E...

[View in documentation](modular_gemma2.py_docs.md)

### `final_logit_softcapping`

Occurrences: 7

Context: ...        Attention pattern for each layer.         final_logit_softcapping (`float`, *optional*, defaults to 30.0):         ...

[View in documentation](modular_gemma2.py_docs.md)

### `forward`

Occurrences: 5

Context: ...h advanced RoPE types (e.g. dynamic rope)     def forward(self, x, position_ids):         inv_freq_expanded...

[View in documentation](modular_gemma2.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...orCausalLM          >>> model = Gemma2ForCausalLM.from_pretrained("google/gemma-2-9b")         >>> tokenizer = Auto...

[View in documentation](modular_gemma2.py_docs.md)

### `full_attention`

Occurrences: 2

Context: ...   "sliding_attention" if bool((i + 1) % 2) else "full_attention" for i in range(self.num_hidden_layers)          ...

[View in documentation](modular_gemma2.py_docs.md)

### `gate_proj`

Occurrences: 1

Context: ...lf_attn.o_proj": "rowwise",         "layers.*.mlp.gate_proj": "colwise",         "layers.*.mlp.up_proj": "col...

[View in documentation](modular_gemma2.py_docs.md)

### `gelu_pytorch_tanh`

Occurrences: 4

Context: ...n (`str` or `function`, *optional*, defaults to `"gelu_pytorch_tanh"`):             The non-linear activation functio...

[View in documentation](modular_gemma2.py_docs.md)

### `generate_ids`

Occurrences: 2

Context: ...tensors="pt")          >>> # Generate         >>> generate_ids = model.generate(inputs.input_ids, max_length=30)...

[View in documentation](modular_gemma2.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...tary_pos_emb,     repeat_kv, )   logger = logging.get_logger(__name__)   class Gemma2Config(PreTrainedConfig):...

[View in documentation](modular_gemma2.py_docs.md)

### `get_seq_length`

Occurrences: 1

Context: ...e:             past_seen_tokens = past_key_values.get_seq_length() if past_key_values is not None else 0          ...

[View in documentation](modular_gemma2.py_docs.md)

### `gradient_checkpointing`

Occurrences: 1

Context: ... of input_ids or inputs_embeds")          if self.gradient_checkpointing and self.training and use_cache:             logg...

[View in documentation](modular_gemma2.py_docs.md)

### `head_dim`

Occurrences: 6

Context: ...ult to             `num_attention_heads`.         head_dim (`int`, *optional*, defaults to 256):            ...

[View in documentation](modular_gemma2.py_docs.md)

### `hidden_activation`

Occurrences: 5

Context: ...            The attention head dimension.         hidden_activation (`str` or `function`, *optional*, defaults to `"g...

[View in documentation](modular_gemma2.py_docs.md)

### `hidden_shape`

Occurrences: 4

Context: ...   input_shape = hidden_states.shape[:-1]         hidden_shape = (*input_shape, -1, self.head_dim)          quer...

[View in documentation](modular_gemma2.py_docs.md)

### `hidden_size`

Occurrences: 11

Context: ..._ids` passed when calling [`Gemma2Model`]         hidden_size (`int`, *optional*, defaults to 2304):           ...

[View in documentation](modular_gemma2.py_docs.md)

### `hidden_states`

Occurrences: 47

Context: ...t_ids"], ["inputs_embeds"]),         "layers": (["hidden_states", "attention_mask"], ["hidden_states"]),         ...

[View in documentation](modular_gemma2.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ... that this model might ever be used with.         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](modular_gemma2.py_docs.md)

### `input_embeds`

Occurrences: 1

Context: ...          "config": self.config,                 "input_embeds": inputs_embeds,                 "attention_mask"...

[View in documentation](modular_gemma2.py_docs.md)

### `input_ids`

Occurrences: 9

Context: ...base_model_pp_plan = {         "embed_tokens": (["input_ids"], ["inputs_embeds"]),         "layers": (["hidde...

[View in documentation](modular_gemma2.py_docs.md)

### `input_layernorm`

Occurrences: 2

Context: ...        self.mlp = Gemma2MLP(config)         self.input_layernorm = Gemma2RMSNorm(config.hidden_size, eps=config.rm...

[View in documentation](modular_gemma2.py_docs.md)

### `input_shape`

Occurrences: 3

Context: ....Tensor], Optional[tuple[torch.Tensor]]]:         input_shape = hidden_states.shape[:-1]         hidden_shape =...

[View in documentation](modular_gemma2.py_docs.md)

### `inputs_embeds`

Occurrences: 13

Context: ...lan = {         "embed_tokens": (["input_ids"], ["inputs_embeds"]),         "layers": (["hidden_states", "attenti...

[View in documentation](modular_gemma2.py_docs.md)

### `inputs_ids`

Occurrences: 1

Context: ...okens that can be represented by the             `inputs_ids` passed when calling [`Gemma2Model`]         hidd...

[View in documentation](modular_gemma2.py_docs.md)

### `intermediate_size`

Occurrences: 4

Context: ... Dimension of the hidden representations.         intermediate_size (`int`, *optional*, defaults to 9216):           ...

[View in documentation](modular_gemma2.py_docs.md)

### `inv_freq`

Occurrences: 5

Context: ..._fn = ROPE_INIT_FUNCTIONS[self.rope_type]         inv_freq, self.attention_scaling = rope_init_fn(self.confi...

[View in documentation](modular_gemma2.py_docs.md)

### `inv_freq_expanded`

Occurrences: 2

Context: ...)     def forward(self, x, position_ids):         inv_freq_expanded = self.inv_freq[None, :, None].float().expand(pos...

[View in documentation](modular_gemma2.py_docs.md)

### `is_causal`

Occurrences: 1

Context: ...pout = self.config.attention_dropout         self.is_causal = not getattr(config, "use_bidirectional_attentio...

[View in documentation](modular_gemma2.py_docs.md)

### `is_decoder`

Occurrences: 1

Context: ...all models). Only             relevant if `config.is_decoder=True`.         pad_token_id (`int`, *optional*, d...

[View in documentation](modular_gemma2.py_docs.md)

### `k_proj`

Occurrences: 2

Context: ...n.q_proj": "colwise",         "layers.*.self_attn.k_proj": "colwise",         "layers.*.self_attn.v_proj":...

[View in documentation](modular_gemma2.py_docs.md)

### `key_states`

Occurrences: 9

Context: ...one:         scaling = module.head_dim**-0.5      key_states = repeat_kv(key, module.num_key_value_groups)    ...

[View in documentation](modular_gemma2.py_docs.md)

### `key_value`

Occurrences: 1

Context: ...defaults to 4):             This is the number of key_value heads that should be used to implement Grouped Qu...

[View in documentation](modular_gemma2.py_docs.md)

### `keys_to_ignore_at_inference`

Occurrences: 1

Context: ....config     ```"""      model_type = "gemma2"     keys_to_ignore_at_inference = ["past_key_values"]     base_model_tp_plan = { ...

[View in documentation](modular_gemma2.py_docs.md)

### `last_hidden_state`

Occurrences: 2

Context: ...      return BaseModelOutputWithPast(             last_hidden_state=hidden_states,             past_key_values=past_k...

[View in documentation](modular_gemma2.py_docs.md)

### `layer_idx`

Occurrences: 10

Context: ...on):     def __init__(self, config: Gemma2Config, layer_idx: int):         self.layer_type = config.layer_typ...

[View in documentation](modular_gemma2.py_docs.md)

### `layer_outputs`

Occurrences: 3

Context: ...ll_hidden_states += (hidden_states,)              layer_outputs = decoder_layer(                 hidden_states,  ...

[View in documentation](modular_gemma2.py_docs.md)

### `layer_state`

Occurrences: 1

Context: ...     # decoder outputs consists of (dec_features, layer_state, dec_hidden, dec_attn)         outputs: BaseModel...

[View in documentation](modular_gemma2.py_docs.md)

### `layer_type`

Occurrences: 2

Context: ...nfig: Gemma2Config, layer_idx: int):         self.layer_type = config.layer_types[layer_idx] if hasattr(config...

[View in documentation](modular_gemma2.py_docs.md)

### `layer_type_validation`

Occurrences: 2

Context: ...m ...configuration_utils import PreTrainedConfig, layer_type_validation from ...masking_utils import create_causal_mask, ...

[View in documentation](modular_gemma2.py_docs.md)

### `layer_types`

Occurrences: 10

Context: .... This is the size of the sliding window.         layer_types (`list`, *optional*):             Attention patte...

[View in documentation](modular_gemma2.py_docs.md)

### `lm_head`

Occurrences: 1

Context: ...p, int) else logits_to_keep         logits = self.lm_head(hidden_states[:, slice_indices, :])         if se...

[View in documentation](modular_gemma2.py_docs.md)

### `logits_to_keep`

Occurrences: 4

Context: ...ition: Optional[torch.LongTensor] = None,         logits_to_keep: Union[int, torch.Tensor] = 0,         **kwargs, ...

[View in documentation](modular_gemma2.py_docs.md)

### `loss_function`

Occurrences: 1

Context: ...   if labels is not None:             loss = self.loss_function(logits, labels, self.vocab_size, **kwargs)       ...

[View in documentation](modular_gemma2.py_docs.md)

### `mask_kwargs`

Occurrences: 3

Context: ...             # Prepare mask arguments             mask_kwargs = {                 "config": self.config,       ...

[View in documentation](modular_gemma2.py_docs.md)

### `masking_utils`

Occurrences: 1

Context: ...t PreTrainedConfig, layer_type_validation from ...masking_utils import create_causal_mask, create_sliding_window_...

[View in documentation](modular_gemma2.py_docs.md)

### `max_length`

Occurrences: 1

Context: ...> generate_ids = model.generate(inputs.input_ids, max_length=30)         >>> tokenizer.batch_decode(generate_i...

[View in documentation](modular_gemma2.py_docs.md)

### `max_position_embeddings`

Occurrences: 7

Context: ...tion of the `"gelu"` activation function.         max_position_embeddings (`int`, *optional*, defaults to 8192):           ...

[View in documentation](modular_gemma2.py_docs.md)

### `max_seq_len_cached`

Occurrences: 1

Context: ...=None):         nn.Module.__init__()         self.max_seq_len_cached = config.max_position_embeddings         self.ori...

[View in documentation](modular_gemma2.py_docs.md)

### `model_type`

Occurrences: 1

Context: ... >>> configuration = model.config     ```"""      model_type = "gemma2"     keys_to_ignore_at_inference = ["pa...

[View in documentation](modular_gemma2.py_docs.md)

### `modeling_flash_attention_utils`

Occurrences: 1

Context: ...l_mask, create_sliding_window_causal_mask from ...modeling_flash_attention_utils import FlashAttentionKwargs from ...modeling_laye...

[View in documentation](modular_gemma2.py_docs.md)

### `modeling_gemma`

Occurrences: 1

Context: ...s import TransformersKwargs, logging from ..gemma.modeling_gemma import (     GemmaAttention,     GemmaForCausalLM...

[View in documentation](modular_gemma2.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...tention_utils import FlashAttentionKwargs from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modular_gemma2.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutputWithPast, CausalLMOutputWit...

[View in documentation](modular_gemma2.py_docs.md)

### `modeling_rope_utils`

Occurrences: 1

Context: ...delOutputWithPast, CausalLMOutputWithPast from ...modeling_rope_utils import (     ROPE_INIT_FUNCTIONS,     RopeParamet...

[View in documentation](modular_gemma2.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...alidation,     standardize_rope_params, ) from ...modeling_utils import ALL_ATTENTION_FUNCTIONS from ...processing...

[View in documentation](modular_gemma2.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...    self.original_inv_freq = inv_freq      @torch.no_grad()     @dynamic_rope_update  # power user: used wi...

[View in documentation](modular_gemma2.py_docs.md)

### `num_attention_heads`

Occurrences: 6

Context: ...hidden layers in the Transformer decoder.         num_attention_heads (`int`, *optional*, defaults to 8):             N...

[View in documentation](modular_gemma2.py_docs.md)

### `num_hidden_layers`

Occurrences: 8

Context: ...    Dimension of the MLP representations.         num_hidden_layers (`int`, *optional*, defaults to 26):             ...

[View in documentation](modular_gemma2.py_docs.md)

### `num_key_value_groups`

Occurrences: 2

Context: ...dim**-0.5      key_states = repeat_kv(key, module.num_key_value_groups)     value_states = repeat_kv(value, module.num_k...

[View in documentation](modular_gemma2.py_docs.md)

### `num_key_value_heads`

Occurrences: 6

Context: ...tention layer in the Transformer decoder.         num_key_value_heads (`int`, *optional*, defaults to 4):             T...

[View in documentation](modular_gemma2.py_docs.md)

### `o_proj`

Occurrences: 2

Context: ...n.v_proj": "colwise",         "layers.*.self_attn.o_proj": "rowwise",         "layers.*.mlp.gate_proj": "c...

[View in documentation](modular_gemma2.py_docs.md)

### `original_inv_freq`

Occurrences: 1

Context: ...v_freq", inv_freq, persistent=False)         self.original_inv_freq = inv_freq      @torch.no_grad()     @dynamic_rop...

[View in documentation](modular_gemma2.py_docs.md)

### `original_max_seq_len`

Occurrences: 1

Context: ...hed = config.max_position_embeddings         self.original_max_seq_len = config.max_position_embeddings          self.co...

[View in documentation](modular_gemma2.py_docs.md)

### `output_attentions`

Occurrences: 20

Context: ... past_key_values: Optional[Cache] = None,         output_attentions: Optional[bool] = False,         use_cache: Optio...

[View in documentation](modular_gemma2.py_docs.md)

### `output_hidden_states`

Occurrences: 15

Context: ...output_attentions: Optional[bool] = None,         output_hidden_states: Optional[bool] = None,         cache_position: O...

[View in documentation](modular_gemma2.py_docs.md)

### `pad_token_id`

Occurrences: 4

Context: ...    relevant if `config.is_decoder=True`.         pad_token_id (`int`, *optional*, defaults to 0):             P...

[View in documentation](modular_gemma2.py_docs.md)

### `past_key_values`

Occurrences: 23

Context: ...pe = "gemma2"     keys_to_ignore_at_inference = ["past_key_values"]     base_model_tp_plan = {         "layers.*.se...

[View in documentation](modular_gemma2.py_docs.md)

### `past_seen_tokens`

Occurrences: 3

Context: ...)          if cache_position is None:             past_seen_tokens = past_key_values.get_seq_length() if past_key_va...

[View in documentation](modular_gemma2.py_docs.md)

### `position_embeddings`

Occurrences: 8

Context: ...elf,         hidden_states: torch.Tensor,         position_embeddings: Optional[tuple[torch.Tensor, torch.Tensor]] = No...

[View in documentation](modular_gemma2.py_docs.md)

### `position_ids`

Occurrences: 17

Context: ...ypes (e.g. dynamic rope)     def forward(self, x, position_ids):         inv_freq_expanded = self.inv_freq[None,...

[View in documentation](modular_gemma2.py_docs.md)

### `position_ids_expanded`

Occurrences: 2

Context: ...osition_ids.shape[0], -1, 1).to(x.device)         position_ids_expanded = position_ids[:, None, :].float()          devic...

[View in documentation](modular_gemma2.py_docs.md)

### `post_attention_layernorm`

Occurrences: 2

Context: ...idden_size, eps=config.rms_norm_eps)         self.post_attention_layernorm = Gemma2RMSNorm(config.hidden_size, eps=config.rm...

[View in documentation](modular_gemma2.py_docs.md)

### `post_feedforward_layernorm`

Occurrences: 2

Context: ...idden_size, eps=config.rms_norm_eps)         self.post_feedforward_layernorm = Gemma2RMSNorm(config.hidden_size, eps=config.rm...

[View in documentation](modular_gemma2.py_docs.md)

### `post_init`

Occurrences: 1

Context: ...    self.model = Gemma2Model(config)         self.post_init()      def forward(         self,         input_i...

[View in documentation](modular_gemma2.py_docs.md)

### `pre_feedforward_layernorm`

Occurrences: 2

Context: ...dden_size, eps=config.rms_norm_eps)          self.pre_feedforward_layernorm = Gemma2RMSNorm(config.hidden_size, eps=config.rm...

[View in documentation](modular_gemma2.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...ling_utils import ALL_ATTENTION_FUNCTIONS from ...processing_utils import Unpack from ...utils import TransformersKw...

[View in documentation](modular_gemma2.py_docs.md)

### `q_proj`

Occurrences: 2

Context: ...ase_model_tp_plan = {         "layers.*.self_attn.q_proj": "colwise",         "layers.*.self_attn.k_proj":...

[View in documentation](modular_gemma2.py_docs.md)

### `query_pre_attn_scalar`

Occurrences: 5

Context: ...ut ratio for the attention probabilities.         query_pre_attn_scalar (`float`, *optional*, defaults to 256):          ...

[View in documentation](modular_gemma2.py_docs.md)

### `query_states`

Occurrences: 4

Context: ...hape = (*input_shape, -1, self.head_dim)          query_states = self.q_proj(hidden_states).view(hidden_shape).t...

[View in documentation](modular_gemma2.py_docs.md)

### `register_buffer`

Occurrences: 1

Context: ...= rope_init_fn(self.config, device)          self.register_buffer("inv_freq", inv_freq, persistent=False)         s...

[View in documentation](modular_gemma2.py_docs.md)

### `repeat_kv`

Occurrences: 3

Context: ...mmaRotaryEmbedding,     apply_rotary_pos_emb,     repeat_kv, )   logger = logging.get_logger(__name__)   clas...

[View in documentation](modular_gemma2.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...ondiment?"         >>> inputs = tokenizer(prompt, return_tensors="pt")          >>> # Generate         >>> generat...

[View in documentation](modular_gemma2.py_docs.md)

### `rms_norm_eps`

Occurrences: 8

Context: ...zer for initializing all weight matrices.         rms_norm_eps (`float`, *optional*, defaults to 1e-06):        ...

[View in documentation](modular_gemma2.py_docs.md)

### `rope_config_validation`

Occurrences: 2

Context: ...     RopeParameters,     dynamic_rope_update,     rope_config_validation,     standardize_rope_params, ) from ...modeling_...

[View in documentation](modular_gemma2.py_docs.md)

### `rope_init_fn`

Occurrences: 3

Context: ... self.config.rope_parameters["rope_type"]         rope_init_fn: Callable = self.compute_default_rope_parameters ...

[View in documentation](modular_gemma2.py_docs.md)

### `rope_parameters`

Occurrences: 6

Context: ...         Whether to tie weight embeddings         rope_parameters (`RopeParameters`, *optional*):             Dicti...

[View in documentation](modular_gemma2.py_docs.md)

### `rope_scaling`

Occurrences: 4

Context: ...use_bidirectional_attention         # Try to set `rope_scaling` if available, otherwise use `rope_parameters`   ...

[View in documentation](modular_gemma2.py_docs.md)

### `rope_theta`

Occurrences: 5

Context: ...ictionaty should contain             a value for `rope_theta` and optionally parameters used for scaling in ca...

[View in documentation](modular_gemma2.py_docs.md)

### `rope_type`

Occurrences: 4

Context: ...dings          self.config = config          self.rope_type = self.config.rope_parameters["rope_type"]       ...

[View in documentation](modular_gemma2.py_docs.md)

### `rotary_emb`

Occurrences: 2

Context: ...config.num_hidden_layers)]         )         self.rotary_emb = Gemma2RotaryEmbedding(config)      def forward(...

[View in documentation](modular_gemma2.py_docs.md)

### `self_attn`

Occurrences: 6

Context: ...es"]     base_model_tp_plan = {         "layers.*.self_attn.q_proj": "colwise",         "layers.*.self_attn.k...

[View in documentation](modular_gemma2.py_docs.md)

### `self_attn_weights`

Occurrences: 2

Context: ...          # Self Attention         hidden_states, self_attn_weights = self.self_attn(             hidden_states=hidde...

[View in documentation](modular_gemma2.py_docs.md)

### `skip_special_tokens`

Occurrences: 1

Context: ...         >>> tokenizer.batch_decode(generate_ids, skip_special_tokens=True, clean_up_tokenization_spaces=False)[0]     ...

[View in documentation](modular_gemma2.py_docs.md)

### `slice_indices`

Occurrences: 2

Context: ...to float if we are not computing the loss         slice_indices = slice(-logits_to_keep, None) if isinstance(logi...

[View in documentation](modular_gemma2.py_docs.md)

### `sliding_attention`

Occurrences: 3

Context: ...            self.layer_types = [                 "sliding_attention" if bool((i + 1) % 2) else "full_attention" for i...

[View in documentation](modular_gemma2.py_docs.md)

### `sliding_window`

Occurrences: 8

Context: ...aling factor used on the attention scores         sliding_window (`int`, *optional*, defaults to 4096):           ...

[View in documentation](modular_gemma2.py_docs.md)

### `standardize_rope_params`

Occurrences: 2

Context: ...amic_rope_update,     rope_config_validation,     standardize_rope_params, ) from ...modeling_utils import ALL_ATTENTION_FU...

[View in documentation](modular_gemma2.py_docs.md)

### `tie_word_embeddings`

Occurrences: 4

Context: ...            Beginning of stream token id.         tie_word_embeddings (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](modular_gemma2.py_docs.md)

### `torch`

Occurrences: 47

Context: ...llable from typing import Optional, Union  import torch import torch.nn as nn  from ...activations import...

[View in documentation](modular_gemma2.py_docs.md)

### `torch.nn`

Occurrences: 1

Context: ...yping import Optional, Union  import torch import torch.nn as nn  from ...activations import ACT2FN from ......

[View in documentation](modular_gemma2.py_docs.md)

### `transformers`

Occurrences: 3

Context: ... using a causal mask.      ```python     >>> from transformers import Gemma2Model, Gemma2Config     >>> # Initia...

[View in documentation](modular_gemma2.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         rms...

[View in documentation](modular_gemma2.py_docs.md)

### `typing`

Occurrences: 1

Context: ...icense. from collections.abc import Callable from typing import Optional, Union  import torch import torch...

[View in documentation](modular_gemma2.py_docs.md)

### `up_proj`

Occurrences: 1

Context: ....mlp.gate_proj": "colwise",         "layers.*.mlp.up_proj": "colwise",         "layers.*.mlp.down_proj": "r...

[View in documentation](modular_gemma2.py_docs.md)

### `use_bidirectional_attention`

Occurrences: 5

Context: ...tanh softcapping on the attention scores.         use_bidirectional_attention (`bool`, *optional*):             If True, the mo...

[View in documentation](modular_gemma2.py_docs.md)

### `use_cache`

Occurrences: 22

Context: ...lon used by the rms normalization layers.         use_cache (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](modular_gemma2.py_docs.md)

### `v_proj`

Occurrences: 2

Context: ...n.k_proj": "colwise",         "layers.*.self_attn.v_proj": "colwise",         "layers.*.self_attn.o_proj":...

[View in documentation](modular_gemma2.py_docs.md)

### `value_states`

Occurrences: 6

Context: ...= repeat_kv(key, module.num_key_value_groups)     value_states = repeat_kv(value, module.num_key_value_groups)  ...

[View in documentation](modular_gemma2.py_docs.md)

### `vocab_size`

Occurrences: 5

Context: ...Config`] for more information.      Args:         vocab_size (`int`, *optional*, defaults to 256000):         ...

[View in documentation](modular_gemma2.py_docs.md)

### `warning_once`

Occurrences: 1

Context: ...d self.training and use_cache:             logger.warning_once(                 "`use_cache=True` is incompatibl...

[View in documentation](modular_gemma2.py_docs.md)

