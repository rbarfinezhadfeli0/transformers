# Keywords: modular_exaone4.py

**File**: `src/transformers/models/exaone4/modular_exaone4.py`
**Keywords extracted**: 160

---

## Keyword Index

### `ALL_ATTENTION_FUNCTIONS`

Occurrences: 2

Context: ...dardize_rope_params from ...modeling_utils import ALL_ATTENTION_FUNCTIONS from ...processing_utils import Unpack from ...ut...

[View in documentation](modular_exaone4.py_docs.md)

### `AutoModelForCausalLM`

Occurrences: 2

Context: ...   ```python         >>> from transformers import AutoModelForCausalLM, AutoTokenizer         >>> model = AutoModelForCa...

[View in documentation](modular_exaone4.py_docs.md)

### `AutoTokenizer`

Occurrences: 2

Context: ...>> from transformers import AutoModelForCausalLM, AutoTokenizer         >>> model = AutoModelForCausalLM.from_pre...

[View in documentation](modular_exaone4.py_docs.md)

### `BaseModelOutputWithPast`

Occurrences: 3

Context: ...causal_mask from ...modeling_outputs import (     BaseModelOutputWithPast,     CausalLMOutputWithPast, ) from ...modeling_r...

[View in documentation](modular_exaone4.py_docs.md)

### `Cache`

Occurrences: 4

Context: ...rt check_model_inputs  from ...cache_utils import Cache, DynamicCache from ...configuration_utils import ...

[View in documentation](modular_exaone4.py_docs.md)

### `Callable`

Occurrences: 2

Context: ...search EXAONE Lab"""  from collections.abc import Callable from typing import Optional, Union  import torch ...

[View in documentation](modular_exaone4.py_docs.md)

### `DynamicCache`

Occurrences: 2

Context: ...k_model_inputs  from ...cache_utils import Cache, DynamicCache from ...configuration_utils import PreTrainedConf...

[View in documentation](modular_exaone4.py_docs.md)

### `Exaone4Attention`

Occurrences: 1

Context: ...mbedding(Gemma2RotaryEmbedding):     pass   class Exaone4Attention(nn.Module):     def __init__(self, config: Exaone...

[View in documentation](modular_exaone4.py_docs.md)

### `Exaone4Config`

Occurrences: 8

Context: ...= "LGAI-EXAONE/EXAONE-4.0-32B" _CONFIG_FOR_DOC = "Exaone4Config"   class Exaone4Config(PreTrainedConfig):     r""...

[View in documentation](modular_exaone4.py_docs.md)

### `Exaone4DecoderLayer`

Occurrences: 3

Context: ...ts   class Exaone4MLP(Olmo2MLP):     pass   class Exaone4DecoderLayer(Olmo2DecoderLayer):     pass   class Exaone4PreTr...

[View in documentation](modular_exaone4.py_docs.md)

### `Exaone4ForCausalLM`

Occurrences: 2

Context: ..._values if use_cache else None,         )   class Exaone4ForCausalLM(LlamaForCausalLM):     def forward(         self,...

[View in documentation](modular_exaone4.py_docs.md)

### `Exaone4ForQuestionAnswering`

Occurrences: 2

Context: ...on(LlamaForTokenClassification):     pass   class Exaone4ForQuestionAnswering(LlamaForQuestionAnswering):     pass   __all__ = ...

[View in documentation](modular_exaone4.py_docs.md)

### `Exaone4ForSequenceClassification`

Occurrences: 2

Context: ..._to_keep,             **kwargs,         )   class Exaone4ForSequenceClassification(LlamaForSequenceClassification):     pass   class...

[View in documentation](modular_exaone4.py_docs.md)

### `Exaone4ForTokenClassification`

Occurrences: 2

Context: ...LlamaForSequenceClassification):     pass   class Exaone4ForTokenClassification(LlamaForTokenClassification):     pass   class Ex...

[View in documentation](modular_exaone4.py_docs.md)

### `Exaone4MLP`

Occurrences: 1

Context: ...         return attn_output, attn_weights   class Exaone4MLP(Olmo2MLP):     pass   class Exaone4DecoderLayer(O...

[View in documentation](modular_exaone4.py_docs.md)

### `Exaone4Model`

Occurrences: 6

Context: ...iguration class to store the configuration of a [`Exaone4Model`]. It is used to     instantiate a EXAONE 4.0 mod...

[View in documentation](modular_exaone4.py_docs.md)

### `Exaone4PreTrainedModel`

Occurrences: 3

Context: ...DecoderLayer(Olmo2DecoderLayer):     pass   class Exaone4PreTrainedModel(LlamaPreTrainedModel):     config_class = Exaone4...

[View in documentation](modular_exaone4.py_docs.md)

### `Exaone4RMSNorm`

Occurrences: 4

Context: ...s=tie_word_embeddings, **kwargs         )   class Exaone4RMSNorm(LlamaRMSNorm):     pass   class Exaone4RotaryEmbe...

[View in documentation](modular_exaone4.py_docs.md)

### `Exaone4RotaryEmbedding`

Occurrences: 1

Context: ...ss Exaone4RMSNorm(LlamaRMSNorm):     pass   class Exaone4RotaryEmbedding(Gemma2RotaryEmbedding):     pass   class Exaone4A...

[View in documentation](modular_exaone4.py_docs.md)

### `FloatTensor`

Occurrences: 2

Context: ...he] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,         use_cache: Optional[bool] = None...

[View in documentation](modular_exaone4.py_docs.md)

### `Gemma2RotaryEmbedding`

Occurrences: 2

Context: ...  logging, ) from ..gemma2.modeling_gemma2 import Gemma2RotaryEmbedding from ..llama.modeling_llama import (     LlamaFor...

[View in documentation](modular_exaone4.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...ing=utf-8 # Copyright 2025 The LG AI Research and HuggingFace Inc. team. All rights reserved. # # # Licensed un...

[View in documentation](modular_exaone4.py_docs.md)

### `LlamaForQuestionAnswering`

Occurrences: 2

Context: ...modeling_llama import (     LlamaForCausalLM,     LlamaForQuestionAnswering,     LlamaForSequenceClassification,     LlamaFor...

[View in documentation](modular_exaone4.py_docs.md)

### `LlamaForSequenceClassification`

Occurrences: 2

Context: ...maForCausalLM,     LlamaForQuestionAnswering,     LlamaForSequenceClassification,     LlamaForTokenClassification,     LlamaModel,...

[View in documentation](modular_exaone4.py_docs.md)

### `LlamaForTokenClassification`

Occurrences: 2

Context: ...nswering,     LlamaForSequenceClassification,     LlamaForTokenClassification,     LlamaModel,     LlamaPreTrainedModel,     Ll...

[View in documentation](modular_exaone4.py_docs.md)

### `LlamaModel`

Occurrences: 3

Context: ...ssification,     LlamaForTokenClassification,     LlamaModel,     LlamaPreTrainedModel,     LlamaRMSNorm,     ...

[View in documentation](modular_exaone4.py_docs.md)

### `LlamaPreTrainedModel`

Occurrences: 2

Context: ... LlamaForTokenClassification,     LlamaModel,     LlamaPreTrainedModel,     LlamaRMSNorm,     apply_rotary_pos_emb,     ...

[View in documentation](modular_exaone4.py_docs.md)

### `LongTensor`

Occurrences: 10

Context: ...e] = None,         cache_position: Optional[torch.LongTensor] = None,         position_ids: Optional[torch.Lon...

[View in documentation](modular_exaone4.py_docs.md)

### `ModuleList`

Occurrences: 1

Context: ...super().__init__(config)         self.layers = nn.ModuleList(             [Exaone4DecoderLayer(config, layer_i...

[View in documentation](modular_exaone4.py_docs.md)

### `Olmo2DecoderLayer`

Occurrences: 2

Context: ...ion_forward, ) from ..olmo2.modeling_olmo2 import Olmo2DecoderLayer, Olmo2MLP   logger = logging.get_logger(__name__)...

[View in documentation](modular_exaone4.py_docs.md)

### `Optional`

Occurrences: 41

Context: ...ollections.abc import Callable from typing import Optional, Union  import torch from torch import nn  from t...

[View in documentation](modular_exaone4.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ..., DynamicCache from ...configuration_utils import PreTrainedConfig, layer_type_validation from ...masking_utils impo...

[View in documentation](modular_exaone4.py_docs.md)

### `RopeParameters`

Occurrences: 4

Context: ...putWithPast, ) from ...modeling_rope_utils import RopeParameters, rope_config_validation, standardize_rope_params ...

[View in documentation](modular_exaone4.py_docs.md)

### `TransformersKwargs`

Occurrences: 4

Context: ...ng_utils import Unpack from ...utils import (     TransformersKwargs,     logging, ) from ..gemma2.modeling_gemma2 imp...

[View in documentation](modular_exaone4.py_docs.md)

### `Unpack`

Occurrences: 4

Context: ...TENTION_FUNCTIONS from ...processing_utils import Unpack from ...utils import (     TransformersKwargs,   ...

[View in documentation](modular_exaone4.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ... ^ (inputs_embeds is not None):             raise ValueError("You must specify exactly one of input_ids or inp...

[View in documentation](modular_exaone4.py_docs.md)

### `__init__`

Occurrences: 6

Context: ...dden_states"], ["hidden_states"]),     }      def __init__(         self,         vocab_size: Optional[int] ...

[View in documentation](modular_exaone4.py_docs.md)

### `add_generation_prompt`

Occurrences: 1

Context: ... messages,             tokenize=True,             add_generation_prompt=True,             return_tensors="pt",           ...

[View in documentation](modular_exaone4.py_docs.md)

### `apply_chat_template`

Occurrences: 1

Context: ...ompt}         ]         >>> input_ids = tokenizer.apply_chat_template(             messages,             tokenize=True,...

[View in documentation](modular_exaone4.py_docs.md)

### `apply_rotary_pos_emb`

Occurrences: 2

Context: ...,     LlamaPreTrainedModel,     LlamaRMSNorm,     apply_rotary_pos_emb,     eager_attention_forward, ) from ..olmo2.mode...

[View in documentation](modular_exaone4.py_docs.md)

### `attention_dropout`

Occurrences: 7

Context: ...   with longer `max_position_embeddings`.         attention_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](modular_exaone4.py_docs.md)

### `attention_interface`

Occurrences: 3

Context: ...ue_states, self.layer_idx, cache_kwargs)          attention_interface: Callable = eager_attention_forward         if se...

[View in documentation](modular_exaone4.py_docs.md)

### `attention_mask`

Occurrences: 11

Context: ..._embeds"]),         "layers": (["hidden_states", "attention_mask"], ["hidden_states"]),         "norm": (["hidden_...

[View in documentation](modular_exaone4.py_docs.md)

### `attn_output`

Occurrences: 6

Context: ...CTIONS[self.config._attn_implementation]          attn_output, attn_weights = attention_interface(             ...

[View in documentation](modular_exaone4.py_docs.md)

### `attn_weights`

Occurrences: 2

Context: ...onfig._attn_implementation]          attn_output, attn_weights = attention_interface(             self,         ...

[View in documentation](modular_exaone4.py_docs.md)

### `base_model_pp_plan`

Occurrences: 1

Context: ...   "layers.*.mlp.down_proj": "rowwise",     }     base_model_pp_plan = {         "embed_tokens": (["input_ids"], ["inp...

[View in documentation](modular_exaone4.py_docs.md)

### `base_model_tp_plan`

Occurrences: 1

Context: ...sor parallel plan for base model `LlamaModel`     base_model_tp_plan = {         "layers.*.self_attn.q_proj": "colwise...

[View in documentation](modular_exaone4.py_docs.md)

### `batch_size`

Occurrences: 1

Context: ..."""         labels (`torch.LongTensor` of shape `(batch_size, sequence_length)`, *optional*):             Labe...

[View in documentation](modular_exaone4.py_docs.md)

### `bos_token_id`

Occurrences: 4

Context: ...  relevant if ``config.is_decoder=True``.         bos_token_id (`int`, *optional*, defaults to 0):             B...

[View in documentation](modular_exaone4.py_docs.md)

### `cache_implementation`

Occurrences: 1

Context: ...ing_window" in self.layer_types:             self.cache_implementation = "hybrid"         layer_type_validation(self.lay...

[View in documentation](modular_exaone4.py_docs.md)

### `cache_kwargs`

Occurrences: 2

Context: ...      if past_key_values is not None:             cache_kwargs = {                 "cache_position": cache_posit...

[View in documentation](modular_exaone4.py_docs.md)

### `cache_position`

Occurrences: 14

Context: ... past_key_values: Optional[Cache] = None,         cache_position: Optional[torch.LongTensor] = None,         posit...

[View in documentation](modular_exaone4.py_docs.md)

### `cache_utils`

Occurrences: 1

Context: ....utils.generic import check_model_inputs  from ...cache_utils import Cache, DynamicCache from ...configuration_...

[View in documentation](modular_exaone4.py_docs.md)

### `causal_mask_mapping`

Occurrences: 4

Context: ...ared by e.g. `generate`         if not isinstance(causal_mask_mapping := attention_mask, dict):             # Prepare m...

[View in documentation](modular_exaone4.py_docs.md)

### `check_model_inputs`

Occurrences: 2

Context: ...import nn  from transformers.utils.generic import check_model_inputs  from ...cache_utils import Cache, DynamicCache f...

[View in documentation](modular_exaone4.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...he License. """LG AI Research EXAONE Lab"""  from collections.abc import Callable from typing import Optional, Unio...

[View in documentation](modular_exaone4.py_docs.md)

### `config_class`

Occurrences: 1

Context: ...Exaone4PreTrainedModel(LlamaPreTrainedModel):     config_class = Exaone4Config     _no_split_modules = ["Exaone4...

[View in documentation](modular_exaone4.py_docs.md)

### `configuration`

Occurrences: 11

Context: ...onfig(PreTrainedConfig):     r"""     This is the configuration class to store the configuration of a [`Exaone4Mo...

[View in documentation](modular_exaone4.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ......cache_utils import Cache, DynamicCache from ...configuration_utils import PreTrainedConfig, layer_type_validation fr...

[View in documentation](modular_exaone4.py_docs.md)

### `create_causal_mask`

Occurrences: 2

Context: ...ayer_type_validation from ...masking_utils import create_causal_mask, create_sliding_window_causal_mask from ...modeli...

[View in documentation](modular_exaone4.py_docs.md)

### `create_sliding_window_causal_mask`

Occurrences: 2

Context: ... from ...masking_utils import create_causal_mask, create_sliding_window_causal_mask from ...modeling_outputs import (     BaseModelOu...

[View in documentation](modular_exaone4.py_docs.md)

### `decoder_layer`

Occurrences: 2

Context: ..._emb(hidden_states, position_ids)          for i, decoder_layer in enumerate(self.layers):             layer_type...

[View in documentation](modular_exaone4.py_docs.md)

### `down_proj`

Occurrences: 1

Context: ....*.mlp.up_proj": "colwise",         "layers.*.mlp.down_proj": "rowwise",     }     base_model_pp_plan = {    ...

[View in documentation](modular_exaone4.py_docs.md)

### `eager_attention_forward`

Occurrences: 2

Context: ...,     LlamaRMSNorm,     apply_rotary_pos_emb,     eager_attention_forward, ) from ..olmo2.modeling_olmo2 import Olmo2Decode...

[View in documentation](modular_exaone4.py_docs.md)

### `embed_tokens`

Occurrences: 2

Context: ...wwise",     }     base_model_pp_plan = {         "embed_tokens": (["input_ids"], ["inputs_embeds"]),         "la...

[View in documentation](modular_exaone4.py_docs.md)

### `enable_thinking`

Occurrences: 1

Context: ...rue,             return_tensors="pt",             enable_thinking=False,         )          >>> output = model.gene...

[View in documentation](modular_exaone4.py_docs.md)

### `eos_token_id`

Occurrences: 4

Context: ...            Beginning of stream token id.         eos_token_id (`int`, *optional*, defaults to 2):             E...

[View in documentation](modular_exaone4.py_docs.md)

### `forward`

Occurrences: 4

Context: ...(self.head_dim, eps=config.rms_norm_eps)      def forward(         self,         hidden_states: torch.Tenso...

[View in documentation](modular_exaone4.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...okenizer         >>> model = AutoModelForCausalLM.from_pretrained("LGAI-EXAONE/EXAONE-4.0-32B")         >>> tokeniz...

[View in documentation](modular_exaone4.py_docs.md)

### `full_attention`

Occurrences: 2

Context: ...i < self.num_hidden_layers)                 else "full_attention"                 for i in range(self.num_hidden_l...

[View in documentation](modular_exaone4.py_docs.md)

### `gate_proj`

Occurrences: 1

Context: ...lf_attn.o_proj": "rowwise",         "layers.*.mlp.gate_proj": "colwise",         "layers.*.mlp.up_proj": "col...

[View in documentation](modular_exaone4.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...rt Olmo2DecoderLayer, Olmo2MLP   logger = logging.get_logger(__name__)  _CHECKPOINT_FOR_DOC = "LGAI-EXAONE/EXA...

[View in documentation](modular_exaone4.py_docs.md)

### `get_seq_length`

Occurrences: 1

Context: ...e:             past_seen_tokens = past_key_values.get_seq_length() if past_key_values is not None else 0          ...

[View in documentation](modular_exaone4.py_docs.md)

### `head_dim`

Occurrences: 10

Context: ...elf.hidden_size = config.hidden_size         self.head_dim = getattr(config, "head_dim", config.hidden_size ...

[View in documentation](modular_exaone4.py_docs.md)

### `hidden_act`

Occurrences: 4

Context: ...ult to             `num_attention_heads`.         hidden_act (`str` or `function`, *optional*, defaults to `"s...

[View in documentation](modular_exaone4.py_docs.md)

### `hidden_shape`

Occurrences: 4

Context: ...   input_shape = hidden_states.shape[:-1]         hidden_shape = (*input_shape, -1, self.head_dim)          quer...

[View in documentation](modular_exaone4.py_docs.md)

### `hidden_size`

Occurrences: 13

Context: ...ds` passed when calling [`Exaone4Model`].         hidden_size (`int`, *optional*, defaults to 4096):           ...

[View in documentation](modular_exaone4.py_docs.md)

### `hidden_states`

Occurrences: 16

Context: ...t_ids"], ["inputs_embeds"]),         "layers": (["hidden_states", "attention_mask"], ["hidden_states"]),         ...

[View in documentation](modular_exaone4.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ...ust in case (e.g., 32768 for EXAONE 3.5).         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](modular_exaone4.py_docs.md)

### `input_embeds`

Occurrences: 1

Context: ...          "config": self.config,                 "input_embeds": inputs_embeds,                 "attention_mask"...

[View in documentation](modular_exaone4.py_docs.md)

### `input_ids`

Occurrences: 11

Context: ...base_model_pp_plan = {         "embed_tokens": (["input_ids"], ["inputs_embeds"]),         "layers": (["hidde...

[View in documentation](modular_exaone4.py_docs.md)

### `input_shape`

Occurrences: 3

Context: ....Tensor], Optional[tuple[torch.Tensor]]]:         input_shape = hidden_states.shape[:-1]         hidden_shape =...

[View in documentation](modular_exaone4.py_docs.md)

### `inputs_embeds`

Occurrences: 13

Context: ...lan = {         "embed_tokens": (["input_ids"], ["inputs_embeds"]),         "layers": (["hidden_states", "attenti...

[View in documentation](modular_exaone4.py_docs.md)

### `inputs_ids`

Occurrences: 1

Context: ...okens that can be represented by the             `inputs_ids` passed when calling [`Exaone4Model`].         hi...

[View in documentation](modular_exaone4.py_docs.md)

### `intermediate_size`

Occurrences: 4

Context: ... Dimension of the hidden representations.         intermediate_size (`int`, *optional*, defaults to `hidden_size * 4`...

[View in documentation](modular_exaone4.py_docs.md)

### `is_causal`

Occurrences: 1

Context: ...n_dropout = config.attention_dropout         self.is_causal = True         self.scaling = self.head_dim**-0.5...

[View in documentation](modular_exaone4.py_docs.md)

### `is_decoder`

Occurrences: 1

Context: ...ll models). Only             relevant if ``config.is_decoder=True``.         bos_token_id (`int`, *optional*, ...

[View in documentation](modular_exaone4.py_docs.md)

### `is_sliding`

Occurrences: 3

Context: ...ttr(config, "layer_types") else None         self.is_sliding = layer_type == "sliding_attention"          self...

[View in documentation](modular_exaone4.py_docs.md)

### `k_norm`

Occurrences: 2

Context: ...f.head_dim, eps=config.rms_norm_eps)         self.k_norm = Exaone4RMSNorm(self.head_dim, eps=config.rms_no...

[View in documentation](modular_exaone4.py_docs.md)

### `k_proj`

Occurrences: 3

Context: ...n.q_proj": "colwise",         "layers.*.self_attn.k_proj": "colwise",         "layers.*.self_attn.v_proj":...

[View in documentation](modular_exaone4.py_docs.md)

### `key_states`

Occurrences: 8

Context: ...tates).view(hidden_shape).transpose(1, 2)         key_states = self.k_proj(hidden_states).view(hidden_shape).t...

[View in documentation](modular_exaone4.py_docs.md)

### `key_value`

Occurrences: 1

Context: ...`, *optional*):             This is the number of key_value heads that should be used to implement Grouped Qu...

[View in documentation](modular_exaone4.py_docs.md)

### `keys_to_ignore_at_inference`

Occurrences: 1

Context: ...config     ```"""      model_type = "exaone4"     keys_to_ignore_at_inference = ["past_key_values"]     # Default tensor parall...

[View in documentation](modular_exaone4.py_docs.md)

### `last_hidden_state`

Occurrences: 1

Context: ...      return BaseModelOutputWithPast(             last_hidden_state=hidden_states,             past_key_values=past_k...

[View in documentation](modular_exaone4.py_docs.md)

### `layer`

Occurrences: 5

Context: ...     Number of attention heads for each attention layer in the Transformer decoder.         num_key_value...

[View in documentation](modular_exaone4.py_docs.md)

### `layer_idx`

Occurrences: 7

Context: ...e):     def __init__(self, config: Exaone4Config, layer_idx: int):         super().__init__()         self.co...

[View in documentation](modular_exaone4.py_docs.md)

### `layer_type`

Occurrences: 4

Context: ...w_pattern = config.sliding_window_pattern         layer_type = config.layer_types[layer_idx] if hasattr(config...

[View in documentation](modular_exaone4.py_docs.md)

### `layer_type_validation`

Occurrences: 2

Context: ...m ...configuration_utils import PreTrainedConfig, layer_type_validation from ...masking_utils import create_causal_mask, ...

[View in documentation](modular_exaone4.py_docs.md)

### `layer_types`

Occurrences: 12

Context: ... attention,                 ...(repeated)         layer_types (`list`, *optional*):             Attention patte...

[View in documentation](modular_exaone4.py_docs.md)

### `logits_to_keep`

Occurrences: 3

Context: ...ition: Optional[torch.LongTensor] = None,         logits_to_keep: Union[int, torch.Tensor] = 0,         **kwargs: ...

[View in documentation](modular_exaone4.py_docs.md)

### `mask_kwargs`

Occurrences: 3

Context: ...             # Prepare mask arguments             mask_kwargs = {                 "config": self.config,       ...

[View in documentation](modular_exaone4.py_docs.md)

### `masking_utils`

Occurrences: 1

Context: ...t PreTrainedConfig, layer_type_validation from ...masking_utils import create_causal_mask, create_sliding_window_...

[View in documentation](modular_exaone4.py_docs.md)

### `max_new_tokens`

Occurrences: 1

Context: ...)          >>> output = model.generate(input_ids, max_new_tokens=128)         >>> tokenizer.decode(output[0], skip...

[View in documentation](modular_exaone4.py_docs.md)

### `max_position_embeddings`

Occurrences: 5

Context: ...tion (function or string) in the decoder.         max_position_embeddings (`int`, *optional*, defaults to 2048):           ...

[View in documentation](modular_exaone4.py_docs.md)

### `model_type`

Occurrences: 1

Context: ... >>> configuration = model.config     ```"""      model_type = "exaone4"     keys_to_ignore_at_inference = ["p...

[View in documentation](modular_exaone4.py_docs.md)

### `modeling_llama`

Occurrences: 1

Context: ..._gemma2 import Gemma2RotaryEmbedding from ..llama.modeling_llama import (     LlamaForCausalLM,     LlamaForQuesti...

[View in documentation](modular_exaone4.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ...l_mask, create_sliding_window_causal_mask from ...modeling_outputs import (     BaseModelOutputWithPast,     CausalL...

[View in documentation](modular_exaone4.py_docs.md)

### `modeling_rope_utils`

Occurrences: 1

Context: ...utWithPast,     CausalLMOutputWithPast, ) from ...modeling_rope_utils import RopeParameters, rope_config_validation, st...

[View in documentation](modular_exaone4.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...onfig_validation, standardize_rope_params from ...modeling_utils import ALL_ATTENTION_FUNCTIONS from ...processing...

[View in documentation](modular_exaone4.py_docs.md)

### `num_attention_heads`

Occurrences: 12

Context: ...hidden layers in the Transformer encoder.         num_attention_heads (`int`, *optional*, defaults to 32):             ...

[View in documentation](modular_exaone4.py_docs.md)

### `num_hidden_layers`

Occurrences: 8

Context: ...imensionality of the MLP representations.         num_hidden_layers (`int`, *optional*, defaults to 32):             ...

[View in documentation](modular_exaone4.py_docs.md)

### `num_key_value_groups`

Occurrences: 1

Context: ..._size // config.num_attention_heads)         self.num_key_value_groups = config.num_attention_heads // config.num_key_va...

[View in documentation](modular_exaone4.py_docs.md)

### `num_key_value_heads`

Occurrences: 11

Context: ...tention layer in the Transformer decoder.         num_key_value_heads (`int`, *optional*):             This is the numb...

[View in documentation](modular_exaone4.py_docs.md)

### `o_proj`

Occurrences: 3

Context: ...n.v_proj": "colwise",         "layers.*.self_attn.o_proj": "rowwise",         "layers.*.mlp.gate_proj": "c...

[View in documentation](modular_exaone4.py_docs.md)

### `past_key_values`

Occurrences: 18

Context: ...e = "exaone4"     keys_to_ignore_at_inference = ["past_key_values"]     # Default tensor parallel plan for base mod...

[View in documentation](modular_exaone4.py_docs.md)

### `past_seen_tokens`

Occurrences: 3

Context: ...)          if cache_position is None:             past_seen_tokens = past_key_values.get_seq_length() if past_key_va...

[View in documentation](modular_exaone4.py_docs.md)

### `position_embeddings`

Occurrences: 5

Context: ...elf,         hidden_states: torch.Tensor,         position_embeddings: tuple[torch.Tensor, torch.Tensor],         atten...

[View in documentation](modular_exaone4.py_docs.md)

### `position_ids`

Occurrences: 12

Context: ...ition: Optional[torch.LongTensor] = None,         position_ids: Optional[torch.LongTensor] = None,         **kwa...

[View in documentation](modular_exaone4.py_docs.md)

### `post_init`

Occurrences: 1

Context: ...e weights and apply final processing         self.post_init()      @check_model_inputs()     def forward(    ...

[View in documentation](modular_exaone4.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...ling_utils import ALL_ATTENTION_FUNCTIONS from ...processing_utils import Unpack from ...utils import (     Transfor...

[View in documentation](modular_exaone4.py_docs.md)

### `q_norm`

Occurrences: 2

Context: ..._dim, self.hidden_size, bias=False)          self.q_norm = Exaone4RMSNorm(self.head_dim, eps=config.rms_no...

[View in documentation](modular_exaone4.py_docs.md)

### `q_proj`

Occurrences: 3

Context: ...ase_model_tp_plan = {         "layers.*.self_attn.q_proj": "colwise",         "layers.*.self_attn.k_proj":...

[View in documentation](modular_exaone4.py_docs.md)

### `quantum`

Occurrences: 1

Context: ...\n\n✨ **Learning** – I can explain anything, from quantum physics to baking the perfect cake!  \n💡 **Creati...

[View in documentation](modular_exaone4.py_docs.md)

### `query_states`

Occurrences: 6

Context: ...hape = (*input_shape, -1, self.head_dim)          query_states = self.q_proj(hidden_states).view(hidden_shape).t...

[View in documentation](modular_exaone4.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...          add_generation_prompt=True,             return_tensors="pt",             enable_thinking=False,         ...

[View in documentation](modular_exaone4.py_docs.md)

### `rms_norm_eps`

Occurrences: 7

Context: ...zer for initializing all weight matrices.         rms_norm_eps (`float`, *optional*, defaults to 1e-05):        ...

[View in documentation](modular_exaone4.py_docs.md)

### `rope_config_validation`

Occurrences: 2

Context: ...rom ...modeling_rope_utils import RopeParameters, rope_config_validation, standardize_rope_params from ...modeling_utils i...

[View in documentation](modular_exaone4.py_docs.md)

### `rope_parameters`

Occurrences: 5

Context: ...         Whether to tie weight embeddings         rope_parameters (`RopeParameters`, *optional*):             Dicti...

[View in documentation](modular_exaone4.py_docs.md)

### `rope_scaling`

Occurrences: 4

Context: ...rn = sliding_window_pattern         # Try to set `rope_scaling` if available, otherwise use `rope_parameters`   ...

[View in documentation](modular_exaone4.py_docs.md)

### `rope_theta`

Occurrences: 5

Context: ...ictionaty should contain             a value for `rope_theta` and optionally parameters used for scaling in ca...

[View in documentation](modular_exaone4.py_docs.md)

### `rotary_emb`

Occurrences: 1

Context: ... inputs_embeds         position_embeddings = self.rotary_emb(hidden_states, position_ids)          for i, deco...

[View in documentation](modular_exaone4.py_docs.md)

### `self_attn`

Occurrences: 4

Context: ...del`     base_model_tp_plan = {         "layers.*.self_attn.q_proj": "colwise",         "layers.*.self_attn.k...

[View in documentation](modular_exaone4.py_docs.md)

### `sequence_length`

Occurrences: 1

Context: ...labels (`torch.LongTensor` of shape `(batch_size, sequence_length)`, *optional*):             Labels for computing ...

[View in documentation](modular_exaone4.py_docs.md)

### `skip_special_tokens`

Occurrences: 1

Context: ...kens=128)         >>> tokenizer.decode(output[0], skip_special_tokens=False)         "[|system|]\nYou are a helpful ass...

[View in documentation](modular_exaone4.py_docs.md)

### `sliding_attention`

Occurrences: 4

Context: ...            self.layer_types = [                 "sliding_attention"                 if ((i + 1) % (sliding_window_pa...

[View in documentation](modular_exaone4.py_docs.md)

### `sliding_window`

Occurrences: 14

Context: ...ut ratio for the attention probabilities.         sliding_window (`int`, *optional*):             The size of the ...

[View in documentation](modular_exaone4.py_docs.md)

### `sliding_window_pattern`

Occurrences: 10

Context: ... window for the sliding window attention.         sliding_window_pattern (`str`, *optional*):             The pattern to u...

[View in documentation](modular_exaone4.py_docs.md)

### `standardize_rope_params`

Occurrences: 2

Context: ...ls import RopeParameters, rope_config_validation, standardize_rope_params from ...modeling_utils import ALL_ATTENTION_FUNCT...

[View in documentation](modular_exaone4.py_docs.md)

### `tie_word_embeddings`

Occurrences: 4

Context: ...o 2):             End of stream token id.         tie_word_embeddings (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](modular_exaone4.py_docs.md)

### `torch`

Occurrences: 25

Context: ...llable from typing import Optional, Union  import torch from torch import nn  from transformers.utils.gen...

[View in documentation](modular_exaone4.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...l, Union  import torch from torch import nn  from transformers.utils.generic import check_model_inputs  from ......

[View in documentation](modular_exaone4.py_docs.md)

### `transformers.utils.generic`

Occurrences: 1

Context: ...l, Union  import torch from torch import nn  from transformers.utils.generic import check_model_inputs  from ...cache_utils im...

[View in documentation](modular_exaone4.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         rms...

[View in documentation](modular_exaone4.py_docs.md)

### `typing`

Occurrences: 1

Context: ...Lab"""  from collections.abc import Callable from typing import Optional, Union  import torch from torch i...

[View in documentation](modular_exaone4.py_docs.md)

### `up_proj`

Occurrences: 1

Context: ....mlp.gate_proj": "colwise",         "layers.*.mlp.up_proj": "colwise",         "layers.*.mlp.down_proj": "r...

[View in documentation](modular_exaone4.py_docs.md)

### `use_cache`

Occurrences: 12

Context: ...n used by the layer normalization layers.         use_cache (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](modular_exaone4.py_docs.md)

### `v_proj`

Occurrences: 3

Context: ...n.k_proj": "colwise",         "layers.*.self_attn.v_proj": "colwise",         "layers.*.self_attn.o_proj":...

[View in documentation](modular_exaone4.py_docs.md)

### `value_states`

Occurrences: 4

Context: ...tates).view(hidden_shape).transpose(1, 2)         value_states = self.v_proj(hidden_states).view(hidden_shape).t...

[View in documentation](modular_exaone4.py_docs.md)

### `vocab_size`

Occurrences: 6

Context: ...Config`] for more information.      Args:         vocab_size (`int`, *optional*, defaults to 102400):         ...

[View in documentation](modular_exaone4.py_docs.md)

