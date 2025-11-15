# Keywords: modular_flex_olmo.py

**File**: `src/transformers/models/flex_olmo/modular_flex_olmo.py`
**Keywords extracted**: 126

---

## Keyword Index

### `Cache`

Occurrences: 3

Context: ... from torch import nn  from ...cache_utils import Cache, DynamicCache from ...masking_utils import create...

[View in documentation](modular_flex_olmo.py_docs.md)

### `DynamicCache`

Occurrences: 2

Context: ...orch import nn  from ...cache_utils import Cache, DynamicCache from ...masking_utils import create_causal_mask f...

[View in documentation](modular_flex_olmo.py_docs.md)

### `FlexOlmo`

Occurrences: 14

Context: ...a [`FlexOlmoModel`]. It is used to instantiate an FlexOlmo     model according to the specified arguments, d...

[View in documentation](modular_flex_olmo.py_docs.md)

### `FlexOlmoAttention`

Occurrences: 3

Context: ...ision more faithfully to the Olmo codebase. class FlexOlmoAttention(Olmo2Attention):     pass   class FlexOlmoSparseM...

[View in documentation](modular_flex_olmo.py_docs.md)

### `FlexOlmoConfig`

Occurrences: 5

Context: ...     OlmoeMLP,     OlmoeSparseMoeBlock, )   class FlexOlmoConfig(OlmoeConfig):     r"""     This is the configurat...

[View in documentation](modular_flex_olmo.py_docs.md)

### `FlexOlmoDecoderLayer`

Occurrences: 2

Context: ...r attention/feedforward rather than before. class FlexOlmoDecoderLayer(OlmoeDecoderLayer):     def __init__(self, config...

[View in documentation](modular_flex_olmo.py_docs.md)

### `FlexOlmoForCausalLM`

Occurrences: 2

Context: ...ast_key_values=past_key_values,         )   class FlexOlmoForCausalLM(OlmoeForCausalLM):     pass   __all__ = [     "Fl...

[View in documentation](modular_flex_olmo.py_docs.md)

### `FlexOlmoMLP`

Occurrences: 1

Context: ...Embedding(Olmo2RotaryEmbedding):     pass   class FlexOlmoMLP(OlmoeMLP):     pass   # FlexOlmo uses Olmo2 atten...

[View in documentation](modular_flex_olmo.py_docs.md)

### `FlexOlmoModel`

Occurrences: 6

Context: ...iguration class to store the configuration of a [`FlexOlmoModel`]. It is used to instantiate an FlexOlmo     mode...

[View in documentation](modular_flex_olmo.py_docs.md)

### `FlexOlmoPreTrainedModel`

Occurrences: 2

Context: ... mechanisms of recording submodule outputs. class FlexOlmoPreTrainedModel(MixtralPreTrainedModel):     _can_record_outputs ...

[View in documentation](modular_flex_olmo.py_docs.md)

### `FlexOlmoRMSNorm`

Occurrences: 3

Context: ...ightly differently than the original Olmoe. class FlexOlmoRMSNorm(Olmo2RMSNorm):     pass   # FlexOlmo RMS norm reu...

[View in documentation](modular_flex_olmo.py_docs.md)

### `FlexOlmoRotaryEmbedding`

Occurrences: 1

Context: ...ed # as float32 rather than the input type. class FlexOlmoRotaryEmbedding(Olmo2RotaryEmbedding):     pass   class FlexOlmoM...

[View in documentation](modular_flex_olmo.py_docs.md)

### `FlexOlmoSparseMoeBlock`

Occurrences: 1

Context: ...exOlmoAttention(Olmo2Attention):     pass   class FlexOlmoSparseMoeBlock(OlmoeSparseMoeBlock):     pass   # FlexOlmo decod...

[View in documentation](modular_flex_olmo.py_docs.md)

### `FloatTensor`

Occurrences: 2

Context: ...Tensor]] = None,         **kwargs,     ) -> torch.FloatTensor:         residual = hidden_states          # Self...

[View in documentation](modular_flex_olmo.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 the HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](modular_flex_olmo.py_docs.md)

### `LongTensor`

Occurrences: 5

Context: ...sor] = None,         position_ids: Optional[torch.LongTensor] = None,         past_key_values: Optional[Cache]...

[View in documentation](modular_flex_olmo.py_docs.md)

### `MixtralModel`

Occurrences: 2

Context: ...del_inputs from ..mixtral.modeling_mixtral import MixtralModel, MixtralPreTrainedModel from ..olmo2.modeling_olm...

[View in documentation](modular_flex_olmo.py_docs.md)

### `MixtralPreTrainedModel`

Occurrences: 2

Context: ...m ..mixtral.modeling_mixtral import MixtralModel, MixtralPreTrainedModel from ..olmo2.modeling_olmo2 import Olmo2Attention...

[View in documentation](modular_flex_olmo.py_docs.md)

### `MoeModelOutputWithPast`

Occurrences: 3

Context: ...reate_causal_mask from ...modeling_outputs import MoeModelOutputWithPast from ...modeling_rope_utils import RopeParameters...

[View in documentation](modular_flex_olmo.py_docs.md)

### `Olmo2Attention`

Occurrences: 2

Context: ...reTrainedModel from ..olmo2.modeling_olmo2 import Olmo2Attention, Olmo2RMSNorm, Olmo2RotaryEmbedding from ..olmoe....

[View in documentation](modular_flex_olmo.py_docs.md)

### `OlmoeConfig`

Occurrences: 2

Context: ...Embedding from ..olmoe.configuration_olmoe import OlmoeConfig from ..olmoe.modeling_olmoe import (     OlmoeDec...

[View in documentation](modular_flex_olmo.py_docs.md)

### `OlmoeDecoderLayer`

Occurrences: 2

Context: ...oeConfig from ..olmoe.modeling_olmoe import (     OlmoeDecoderLayer,     OlmoeForCausalLM,     OlmoeMLP,     OlmoeSpa...

[View in documentation](modular_flex_olmo.py_docs.md)

### `OlmoeSparseMoeBlock`

Occurrences: 2

Context: ...derLayer,     OlmoeForCausalLM,     OlmoeMLP,     OlmoeSparseMoeBlock, )   class FlexOlmoConfig(OlmoeConfig):     r""" ...

[View in documentation](modular_flex_olmo.py_docs.md)

### `Optional`

Occurrences: 36

Context: ...imitations under the License.  from typing import Optional  import torch from torch import nn  from ...cache...

[View in documentation](modular_flex_olmo.py_docs.md)

### `OutputRecorder`

Occurrences: 2

Context: ...args, auto_docstring from ...utils.generic import OutputRecorder, check_model_inputs from ..mixtral.modeling_mixtr...

[View in documentation](modular_flex_olmo.py_docs.md)

### `PreTrainedConfig`

Occurrences: 2

Context: ...7B-1T).      Configuration objects inherit from [`PreTrainedConfig`] and can be used to control the model outputs. R...

[View in documentation](modular_flex_olmo.py_docs.md)

### `RopeParameters`

Occurrences: 4

Context: ...OutputWithPast from ...modeling_rope_utils import RopeParameters, rope_config_validation, standardize_rope_params ...

[View in documentation](modular_flex_olmo.py_docs.md)

### `TransformersKwargs`

Occurrences: 2

Context: ...ocessing_utils import Unpack from ...utils import TransformersKwargs, auto_docstring from ...utils.generic import Outp...

[View in documentation](modular_flex_olmo.py_docs.md)

### `Unpack`

Occurrences: 2

Context: ...rdize_rope_params from ...processing_utils import Unpack from ...utils import TransformersKwargs, auto_doc...

[View in documentation](modular_flex_olmo.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ... ^ (inputs_embeds is not None):             raise ValueError("You must specify exactly one of input_ids or inp...

[View in documentation](modular_flex_olmo.py_docs.md)

### `__init__`

Occurrences: 4

Context: ...dden_states"], ["hidden_states"]),     }      def __init__(         self,         vocab_size: Optional[int] ...

[View in documentation](modular_flex_olmo.py_docs.md)

### `apply_rotary_pos_emb`

Occurrences: 1

Context: ...2 attention instead of OlmoE Attention since its `apply_rotary_pos_emb` # implementation handles lower precision more fa...

[View in documentation](modular_flex_olmo.py_docs.md)

### `attention_bias`

Occurrences: 4

Context: ...   with longer `max_position_embeddings`.         attention_bias (`bool`, defaults to `False`, *optional*, default...

[View in documentation](modular_flex_olmo.py_docs.md)

### `attention_dropout`

Occurrences: 4

Context: ... projection layers during self-attention.         attention_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](modular_flex_olmo.py_docs.md)

### `attention_mask`

Occurrences: 8

Context: ..._embeds"]),         "layers": (["hidden_states", "attention_mask"], ["hidden_states"]),         "norm": (["hidden_...

[View in documentation](modular_flex_olmo.py_docs.md)

### `auto_docstring`

Occurrences: 2

Context: ...t Unpack from ...utils import TransformersKwargs, auto_docstring from ...utils.generic import OutputRecorder, chec...

[View in documentation](modular_flex_olmo.py_docs.md)

### `base_model_pp_plan`

Occurrences: 1

Context: ....*.mlp.experts.*.down_proj": "rowwise",     }     base_model_pp_plan = {         "embed_tokens": (["input_ids"], ["inp...

[View in documentation](modular_flex_olmo.py_docs.md)

### `base_model_tp_plan`

Occurrences: 1

Context: ..._to_ignore_at_inference = ["past_key_values"]     base_model_tp_plan = {         "layers.*.self_attn.q_proj": "colwise...

[View in documentation](modular_flex_olmo.py_docs.md)

### `bos_token_id`

Occurrences: 4

Context: ...to 100277):             Padding token id.         bos_token_id (`int`, *optional*):             Beginning of str...

[View in documentation](modular_flex_olmo.py_docs.md)

### `cache_position`

Occurrences: 11

Context: ... past_key_values: Optional[Cache] = None,         cache_position: Optional[torch.LongTensor] = None,         posit...

[View in documentation](modular_flex_olmo.py_docs.md)

### `cache_utils`

Occurrences: 1

Context: ...ional  import torch from torch import nn  from ...cache_utils import Cache, DynamicCache from ...masking_utils ...

[View in documentation](modular_flex_olmo.py_docs.md)

### `causal_mask`

Occurrences: 2

Context: ...sition_ids = cache_position.unsqueeze(0)          causal_mask = create_causal_mask(             config=self.con...

[View in documentation](modular_flex_olmo.py_docs.md)

### `check_model_inputs`

Occurrences: 2

Context: ...ring from ...utils.generic import OutputRecorder, check_model_inputs from ..mixtral.modeling_mixtral import MixtralMod...

[View in documentation](modular_flex_olmo.py_docs.md)

### `clip_qkv`

Occurrences: 1

Context: ...            **kwargs,         )          del self.clip_qkv          # Validate the correctness of rotary pos...

[View in documentation](modular_flex_olmo.py_docs.md)

### `colwise_rep`

Occurrences: 3

Context: ...tp_plan = {         "layers.*.self_attn.q_proj": "colwise_rep",  # we need to replicate here due to the added n...

[View in documentation](modular_flex_olmo.py_docs.md)

### `configuration_olmoe`

Occurrences: 1

Context: ..., Olmo2RMSNorm, Olmo2RotaryEmbedding from ..olmoe.configuration_olmoe import OlmoeConfig from ..olmoe.modeling_olmoe im...

[View in documentation](modular_flex_olmo.py_docs.md)

### `create_causal_mask`

Occurrences: 2

Context: ... Cache, DynamicCache from ...masking_utils import create_causal_mask from ...modeling_outputs import MoeModelOutputWit...

[View in documentation](modular_flex_olmo.py_docs.md)

### `decoder_layer`

Occurrences: 2

Context: ...ary_emb(hidden_states, position_ids)          for decoder_layer in self.layers[: self.config.num_hidden_layers]: ...

[View in documentation](modular_flex_olmo.py_docs.md)

### `down_proj`

Occurrences: 1

Context: ...proj": "colwise",         "layers.*.mlp.experts.*.down_proj": "rowwise",     }     base_model_pp_plan = {    ...

[View in documentation](modular_flex_olmo.py_docs.md)

### `embed_tokens`

Occurrences: 2

Context: ...wwise",     }     base_model_pp_plan = {         "embed_tokens": (["input_ids"], ["inputs_embeds"]),         "la...

[View in documentation](modular_flex_olmo.py_docs.md)

### `eos_token_id`

Occurrences: 4

Context: ...            Beginning of stream token id.         eos_token_id (`int`, *optional*, defaults to 100257):         ...

[View in documentation](modular_flex_olmo.py_docs.md)

### `flex_olmo`

Occurrences: 1

Context: ...tion = model.config     ```"""      model_type = "flex_olmo"     keys_to_ignore_at_inference = ["past_key_val...

[View in documentation](modular_flex_olmo.py_docs.md)

### `forward`

Occurrences: 2

Context: ...er_idx)         del self.input_layernorm      def forward(         self,         hidden_states: torch.Tenso...

[View in documentation](modular_flex_olmo.py_docs.md)

### `gate_proj`

Occurrences: 1

Context: ...d norm on q and k         "layers.*.mlp.experts.*.gate_proj": "colwise",         "layers.*.mlp.experts.*.up_p...

[View in documentation](modular_flex_olmo.py_docs.md)

### `get_seq_length`

Occurrences: 1

Context: ...e:             past_seen_tokens = past_key_values.get_seq_length() if past_key_values is not None else 0          ...

[View in documentation](modular_flex_olmo.py_docs.md)

### `hidden_act`

Occurrences: 4

Context: ...ult to             `num_attention_heads`.         hidden_act (`str` or `function`, *optional*, defaults to `"s...

[View in documentation](modular_flex_olmo.py_docs.md)

### `hidden_size`

Occurrences: 6

Context: ...ds` passed when calling [`FlexOlmoModel`]         hidden_size (`int`, *optional*, defaults to 4096):           ...

[View in documentation](modular_flex_olmo.py_docs.md)

### `hidden_states`

Occurrences: 29

Context: ...t_ids"], ["inputs_embeds"]),         "layers": (["hidden_states", "attention_mask"], ["hidden_states"]),         ...

[View in documentation](modular_flex_olmo.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ... that this model might ever be used with.         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](modular_flex_olmo.py_docs.md)

### `input_embeds`

Occurrences: 1

Context: ...mask(             config=self.config,             input_embeds=inputs_embeds,             attention_mask=attenti...

[View in documentation](modular_flex_olmo.py_docs.md)

### `input_ids`

Occurrences: 5

Context: ...base_model_pp_plan = {         "embed_tokens": (["input_ids"], ["inputs_embeds"]),         "layers": (["hidde...

[View in documentation](modular_flex_olmo.py_docs.md)

### `input_layernorm`

Occurrences: 1

Context: ...fig=config, layer_idx=layer_idx)         del self.input_layernorm      def forward(         self,         hidden_st...

[View in documentation](modular_flex_olmo.py_docs.md)

### `inputs_embeds`

Occurrences: 10

Context: ...lan = {         "embed_tokens": (["input_ids"], ["inputs_embeds"]),         "layers": (["hidden_states", "attenti...

[View in documentation](modular_flex_olmo.py_docs.md)

### `inputs_ids`

Occurrences: 1

Context: ...okens that can be represented by the             `inputs_ids` passed when calling [`FlexOlmoModel`]         hi...

[View in documentation](modular_flex_olmo.py_docs.md)

### `intermediate_size`

Occurrences: 4

Context: ... Dimension of the hidden representations.         intermediate_size (`int`, *optional*, defaults to 11008):          ...

[View in documentation](modular_flex_olmo.py_docs.md)

### `is_decoder`

Occurrences: 1

Context: ...all models). Only             relevant if `config.is_decoder=True`.         pad_token_id (`int`, *optional*, d...

[View in documentation](modular_flex_olmo.py_docs.md)

### `k_proj`

Occurrences: 1

Context: ...added norm on q and k         "layers.*.self_attn.k_proj": "colwise_rep",  # we need to replicate here due...

[View in documentation](modular_flex_olmo.py_docs.md)

### `key_value`

Occurrences: 1

Context: ...`, *optional*):             This is the number of key_value heads that should be used to implement Grouped Qu...

[View in documentation](modular_flex_olmo.py_docs.md)

### `keys_to_ignore_at_inference`

Occurrences: 1

Context: ...nfig     ```"""      model_type = "flex_olmo"     keys_to_ignore_at_inference = ["past_key_values"]     base_model_tp_plan = { ...

[View in documentation](modular_flex_olmo.py_docs.md)

### `last_hidden_state`

Occurrences: 1

Context: ...stral is the output type, we need MoE             last_hidden_state=hidden_states,             past_key_values=past_k...

[View in documentation](modular_flex_olmo.py_docs.md)

### `layer_idx`

Occurrences: 5

Context: ...):     def __init__(self, config: FlexOlmoConfig, layer_idx: int):         super().__init__(config, layer_idx...

[View in documentation](modular_flex_olmo.py_docs.md)

### `layer_name`

Occurrences: 1

Context: ...       "router_logits": OutputRecorder(nn.Linear, layer_name="mlp.gate", index=0),         "hidden_states": Fl...

[View in documentation](modular_flex_olmo.py_docs.md)

### `masking_utils`

Occurrences: 1

Context: ......cache_utils import Cache, DynamicCache from ...masking_utils import create_causal_mask from ...modeling_output...

[View in documentation](modular_flex_olmo.py_docs.md)

### `max_position_embeddings`

Occurrences: 5

Context: ...tion (function or string) in the decoder.         max_position_embeddings (`int`, *optional*, defaults to 4096):           ...

[View in documentation](modular_flex_olmo.py_docs.md)

### `model_type`

Occurrences: 1

Context: ... >>> configuration = model.config     ```"""      model_type = "flex_olmo"     keys_to_ignore_at_inference = [...

[View in documentation](modular_flex_olmo.py_docs.md)

### `modeling_mixtral`

Occurrences: 1

Context: ...OutputRecorder, check_model_inputs from ..mixtral.modeling_mixtral import MixtralModel, MixtralPreTrainedModel from ...

[View in documentation](modular_flex_olmo.py_docs.md)

### `modeling_olmoe`

Occurrences: 1

Context: ...nfiguration_olmoe import OlmoeConfig from ..olmoe.modeling_olmoe import (     OlmoeDecoderLayer,     OlmoeForCausa...

[View in documentation](modular_flex_olmo.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: .....masking_utils import create_causal_mask from ...modeling_outputs import MoeModelOutputWithPast from ...modeling_ro...

[View in documentation](modular_flex_olmo.py_docs.md)

### `modeling_rope_utils`

Occurrences: 1

Context: ...ing_outputs import MoeModelOutputWithPast from ...modeling_rope_utils import RopeParameters, rope_config_validation, st...

[View in documentation](modular_flex_olmo.py_docs.md)

### `norm_topk_prob`

Occurrences: 4

Context: ...  The aux loss factor for the total loss.         norm_topk_prob (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](modular_flex_olmo.py_docs.md)

### `num_attention_heads`

Occurrences: 6

Context: ...hidden layers in the Transformer decoder.         num_attention_heads (`int`, *optional*, defaults to 32):             ...

[View in documentation](modular_flex_olmo.py_docs.md)

### `num_experts`

Occurrences: 4

Context: ...:             Number of selected experts.         num_experts (`int`, *optional*, defaults to 7):             N...

[View in documentation](modular_flex_olmo.py_docs.md)

### `num_experts_per_tok`

Occurrences: 4

Context: ...ut ratio for the attention probabilities.         num_experts_per_tok (`int`, *optional*, defaults to 5):             N...

[View in documentation](modular_flex_olmo.py_docs.md)

### `num_hidden_layers`

Occurrences: 5

Context: ...    Dimension of the MLP representations.         num_hidden_layers (`int`, *optional*, defaults to 32):             ...

[View in documentation](modular_flex_olmo.py_docs.md)

### `num_key_value_heads`

Occurrences: 6

Context: ...tention layer in the Transformer decoder.         num_key_value_heads (`int`, *optional*):             This is the numb...

[View in documentation](modular_flex_olmo.py_docs.md)

### `o_proj`

Occurrences: 1

Context: ...added norm on q and k         "layers.*.self_attn.o_proj": "rowwise_rep",  # we need to replicate here due...

[View in documentation](modular_flex_olmo.py_docs.md)

### `output_router_logits`

Occurrences: 4

Context: ...7):             Number of routed experts.         output_router_logits (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](modular_flex_olmo.py_docs.md)

### `pad_token_id`

Occurrences: 4

Context: ...    relevant if `config.is_decoder=True`.         pad_token_id (`int`, *optional*, defaults to 100277):         ...

[View in documentation](modular_flex_olmo.py_docs.md)

### `past_key_values`

Occurrences: 15

Context: ...= "flex_olmo"     keys_to_ignore_at_inference = ["past_key_values"]     base_model_tp_plan = {         "layers.*.se...

[View in documentation](modular_flex_olmo.py_docs.md)

### `past_seen_tokens`

Occurrences: 3

Context: ...)          if cache_position is None:             past_seen_tokens = past_key_values.get_seq_length() if past_key_va...

[View in documentation](modular_flex_olmo.py_docs.md)

### `position_embeddings`

Occurrences: 6

Context: ...ition: Optional[torch.LongTensor] = None,         position_embeddings: Optional[tuple[torch.Tensor, torch.Tensor]] = No...

[View in documentation](modular_flex_olmo.py_docs.md)

### `position_ids`

Occurrences: 11

Context: ...tion_mask: Optional[torch.Tensor] = None,         position_ids: Optional[torch.LongTensor] = None,         past_...

[View in documentation](modular_flex_olmo.py_docs.md)

### `post_attention_layernorm`

Occurrences: 2

Context: ..._init__(config, layer_idx=layer_idx)         self.post_attention_layernorm = FlexOlmoRMSNorm(config.hidden_size, eps=config....

[View in documentation](modular_flex_olmo.py_docs.md)

### `post_feedforward_layernorm`

Occurrences: 2

Context: ...idden_size, eps=config.rms_norm_eps)         self.post_feedforward_layernorm = FlexOlmoRMSNorm(config.hidden_size, eps=config....

[View in documentation](modular_flex_olmo.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...onfig_validation, standardize_rope_params from ...processing_utils import Unpack from ...utils import TransformersKw...

[View in documentation](modular_flex_olmo.py_docs.md)

### `q_proj`

Occurrences: 1

Context: ...ase_model_tp_plan = {         "layers.*.self_attn.q_proj": "colwise_rep",  # we need to replicate here due...

[View in documentation](modular_flex_olmo.py_docs.md)

### `rms_norm_eps`

Occurrences: 6

Context: ...zer for initializing all weight matrices.         rms_norm_eps (`float`, *optional*, defaults to 1e-06):        ...

[View in documentation](modular_flex_olmo.py_docs.md)

### `rope_config_validation`

Occurrences: 2

Context: ...rom ...modeling_rope_utils import RopeParameters, rope_config_validation, standardize_rope_params from ...processing_utils...

[View in documentation](modular_flex_olmo.py_docs.md)

### `rope_parameters`

Occurrences: 4

Context: ...         Whether to tie weight embeddings         rope_parameters (`RopeParameters`, *optional*):             Dicti...

[View in documentation](modular_flex_olmo.py_docs.md)

### `rope_theta`

Occurrences: 5

Context: ...ictionaty should contain             a value for `rope_theta` and optionally parameters used for scaling in ca...

[View in documentation](modular_flex_olmo.py_docs.md)

### `rotary_emb`

Occurrences: 1

Context: ...decoder layers         position_embeddings = self.rotary_emb(hidden_states, position_ids)          for decoder...

[View in documentation](modular_flex_olmo.py_docs.md)

### `router_aux_loss_coef`

Occurrences: 4

Context: ...ng load balancing loss and router z-loss.         router_aux_loss_coef (`float`, *optional*, defaults to 0.01):         ...

[View in documentation](modular_flex_olmo.py_docs.md)

### `router_logits`

Occurrences: 1

Context: ...ainedModel):     _can_record_outputs = {         "router_logits": OutputRecorder(nn.Linear, layer_name="mlp.gate"...

[View in documentation](modular_flex_olmo.py_docs.md)

### `rowwise_rep`

Occurrences: 1

Context: ... on q and k         "layers.*.self_attn.o_proj": "rowwise_rep",  # we need to replicate here due to the added n...

[View in documentation](modular_flex_olmo.py_docs.md)

### `self_attn`

Occurrences: 6

Context: ...es"]     base_model_tp_plan = {         "layers.*.self_attn.q_proj": "colwise_rep",  # we need to replicate h...

[View in documentation](modular_flex_olmo.py_docs.md)

### `standardize_rope_params`

Occurrences: 2

Context: ...ls import RopeParameters, rope_config_validation, standardize_rope_params from ...processing_utils import Unpack from ...ut...

[View in documentation](modular_flex_olmo.py_docs.md)

### `tie_word_embeddings`

Occurrences: 4

Context: ...257):             End of stream token id.         tie_word_embeddings (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](modular_flex_olmo.py_docs.md)

### `torch`

Occurrences: 15

Context: ...the License.  from typing import Optional  import torch from torch import nn  from ...cache_utils import ...

[View in documentation](modular_flex_olmo.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...e topk probabilities.      ```python     >>> from transformers import FlexOlmoModel, FlexOlmoConfig      >>> # I...

[View in documentation](modular_flex_olmo.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         rms...

[View in documentation](modular_flex_olmo.py_docs.md)

### `typing`

Occurrences: 1

Context: ...ssions and # limitations under the License.  from typing import Optional  import torch from torch import n...

[View in documentation](modular_flex_olmo.py_docs.md)

### `up_proj`

Occurrences: 1

Context: ...proj": "colwise",         "layers.*.mlp.experts.*.up_proj": "colwise",         "layers.*.mlp.experts.*.down...

[View in documentation](modular_flex_olmo.py_docs.md)

### `use_cache`

Occurrences: 8

Context: ...lon used by the rms normalization layers.         use_cache (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](modular_flex_olmo.py_docs.md)

### `v_proj`

Occurrences: 1

Context: ...added norm on q and k         "layers.*.self_attn.v_proj": "colwise_rep",  # we need to replicate here due...

[View in documentation](modular_flex_olmo.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...onfig`] for more information.       Args:         vocab_size (`int`, *optional*, defaults to 100352):         ...

[View in documentation](modular_flex_olmo.py_docs.md)

