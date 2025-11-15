# Keywords: modular_doge.py

**File**: `src/transformers/models/doge/modular_doge.py`
**Keywords extracted**: 233

---

## Keyword Index

### `ACT2FN`

Occurrences: 2

Context: ...initialization as init from ...activations import ACT2FN from ...cache_utils import Cache from ...configur...

[View in documentation](modular_doge.py_docs.md)

### `AttentionInterface`

Occurrences: 2

Context: ...dardize_rope_params from ...modeling_utils import AttentionInterface, PreTrainedModel from ...processing_utils import ...

[View in documentation](modular_doge.py_docs.md)

### `AutoTokenizer`

Occurrences: 2

Context: ...   ```python         >>> from transformers import AutoTokenizer, DogeForCausalLM          >>> model = DogeForCaus...

[View in documentation](modular_doge.py_docs.md)

### `BlockMask`

Occurrences: 4

Context: ...    from torch.nn.attention.flex_attention import BlockMask   class DogeConfig(PreTrainedConfig):     r"""   ...

[View in documentation](modular_doge.py_docs.md)

### `Cache`

Occurrences: 4

Context: ...ivations import ACT2FN from ...cache_utils import Cache from ...configuration_utils import PreTrainedConf...

[View in documentation](modular_doge.py_docs.md)

### `Callable`

Occurrences: 2

Context: ...odel."""  import math from collections.abc import Callable from typing import Optional, Union  import torch ...

[View in documentation](modular_doge.py_docs.md)

### `DogeAttention`

Occurrences: 4

Context: ...flex_attention"] = flex_attention_forward   class DogeAttention(nn.Module):     def __init__(self, config: DogeCo...

[View in documentation](modular_doge.py_docs.md)

### `DogeCDMoE`

Occurrences: 3

Context: ..._mask   class DogeMLP(LlamaMLP):     pass   class DogeCDMoE(nn.Module):     def __init__(self, config: DogeCo...

[View in documentation](modular_doge.py_docs.md)

### `DogeConfig`

Occurrences: 7

Context: ...attention.flex_attention import BlockMask   class DogeConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](modular_doge.py_docs.md)

### `DogeDecoderLayer`

Occurrences: 3

Context: ...      return hidden_states, router_logits   class DogeDecoderLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modular_doge.py_docs.md)

### `DogeForCausalLM`

Occurrences: 4

Context: ...rt)     return overall_loss * num_experts   class DogeForCausalLM(MixtralForCausalLM):     def __init__(self, confi...

[View in documentation](modular_doge.py_docs.md)

### `DogeForSequenceClassification`

Occurrences: 2

Context: ...r_logits=outputs.router_logits,         )   class DogeForSequenceClassification(LlamaForSequenceClassification):     pass   __all...

[View in documentation](modular_doge.py_docs.md)

### `DogeMLP`

Occurrences: 2

Context: ... 0.0, min_dtype)         return attn_mask   class DogeMLP(LlamaMLP):     pass   class DogeCDMoE(nn.Module):...

[View in documentation](modular_doge.py_docs.md)

### `DogeModel`

Occurrences: 8

Context: ...iguration class to store the configuration of a [`DogeModel`]. It is used to instantiate an Doge     model ac...

[View in documentation](modular_doge.py_docs.md)

### `DogePreTrainedModel`

Occurrences: 2

Context: ...dden_states          return hidden_states   class DogePreTrainedModel(LlamaPreTrainedModel):     _supports_flash_attn =...

[View in documentation](modular_doge.py_docs.md)

### `DogeRMSNorm`

Occurrences: 5

Context: ...beddings,             **kwargs,         )   class DogeRMSNorm(LlamaRMSNorm):     pass   class DogeRotaryEmbeddi...

[View in documentation](modular_doge.py_docs.md)

### `DogeRotaryEmbedding`

Occurrences: 1

Context: ...class DogeRMSNorm(LlamaRMSNorm):     pass   class DogeRotaryEmbedding(LlamaRotaryEmbedding):     pass   def flex_attent...

[View in documentation](modular_doge.py_docs.md)

### `FloatTensor`

Occurrences: 4

Context: ... Unpack[TransformersKwargs],     ) -> tuple[torch.FloatTensor, Optional[tuple[torch.FloatTensor, torch.FloatTen...

[View in documentation](modular_doge.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ...dly_flex_attention from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import MoeCausalLMOutput...

[View in documentation](modular_doge.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ... coding=utf-8 # Copyright 2025 Jingze Shi and the HuggingFace Inc. team. All rights reserved. # # The Doge fami...

[View in documentation](modular_doge.py_docs.md)

### `LlamaForSequenceClassification`

Occurrences: 2

Context: ...Recorder from ..llama.modeling_llama import (     LlamaForSequenceClassification,     LlamaMLP,     LlamaPreTrainedModel,     Llam...

[View in documentation](modular_doge.py_docs.md)

### `LlamaPreTrainedModel`

Occurrences: 2

Context: ...LlamaForSequenceClassification,     LlamaMLP,     LlamaPreTrainedModel,     LlamaRMSNorm,     LlamaRotaryEmbedding,     ...

[View in documentation](modular_doge.py_docs.md)

### `LlamaRotaryEmbedding`

Occurrences: 2

Context: ...,     LlamaPreTrainedModel,     LlamaRMSNorm,     LlamaRotaryEmbedding,     apply_rotary_pos_emb,     eager_attention_fo...

[View in documentation](modular_doge.py_docs.md)

### `LongTensor`

Occurrences: 9

Context: ...e] = None,         cache_position: Optional[torch.LongTensor] = None,         position_ids: Optional[torch.Lon...

[View in documentation](modular_doge.py_docs.md)

### `MixtralForCausalLM`

Occurrences: 2

Context: ...peat_kv, ) from ..mixtral.modeling_mixtral import MixtralForCausalLM, MixtralModel   logger = logging.get_logger(__nam...

[View in documentation](modular_doge.py_docs.md)

### `MixtralModel`

Occurrences: 2

Context: ...xtral.modeling_mixtral import MixtralForCausalLM, MixtralModel   logger = logging.get_logger(__name__)  if is_to...

[View in documentation](modular_doge.py_docs.md)

### `MoeCausalLMOutputWithPast`

Occurrences: 3

Context: ...heckpointingLayer from ...modeling_outputs import MoeCausalLMOutputWithPast, MoeModelOutputWithPast from ...modeling_rope_uti...

[View in documentation](modular_doge.py_docs.md)

### `MoeModelOutputWithPast`

Occurrences: 2

Context: ...odeling_outputs import MoeCausalLMOutputWithPast, MoeModelOutputWithPast from ...modeling_rope_utils import RopeParameters...

[View in documentation](modular_doge.py_docs.md)

### `Optional`

Occurrences: 56

Context: ...ollections.abc import Callable from typing import Optional, Union  import torch import torch.nn.functional a...

[View in documentation](modular_doge.py_docs.md)

### `OutputRecorder`

Occurrences: 2

Context: ...n_available, logging from ...utils.generic import OutputRecorder from ..llama.modeling_llama import (     LlamaFor...

[View in documentation](modular_doge.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ...s import Cache from ...configuration_utils import PreTrainedConfig from ...integrations.flex_attention import compil...

[View in documentation](modular_doge.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ...from ...modeling_utils import AttentionInterface, PreTrainedModel from ...processing_utils import Unpack from ...ut...

[View in documentation](modular_doge.py_docs.md)

### `PyTorch`

Occurrences: 2

Context: ...rmissions and # limitations under the License. """PyTorch Doge model."""  import math from collections.abc ...

[View in documentation](modular_doge.py_docs.md)

### `RopeParameters`

Occurrences: 4

Context: ...OutputWithPast from ...modeling_rope_utils import RopeParameters, rope_config_validation, standardize_rope_params ...

[View in documentation](modular_doge.py_docs.md)

### `SmallDoge`

Occurrences: 5

Context: ...oge family of small language models is trained by SmallDoge Team. # # Licensed under the Apache License, Vers...

[View in documentation](modular_doge.py_docs.md)

### `TransformersKwargs`

Occurrences: 3

Context: ...ocessing_utils import Unpack from ...utils import TransformersKwargs, is_torch_flex_attn_available, logging from ...ut...

[View in documentation](modular_doge.py_docs.md)

### `Unpack`

Occurrences: 3

Context: ..., PreTrainedModel from ...processing_utils import Unpack from ...utils import TransformersKwargs, is_torch...

[View in documentation](modular_doge.py_docs.md)

### `__init__`

Occurrences: 10

Context: ...dden_states"], ["hidden_states"]),     }      def __init__(         self,         vocab_size: Optional[int] ...

[View in documentation](modular_doge.py_docs.md)

### `_init_weights`

Occurrences: 2

Context: ...ogeAttention,     }      @torch.no_grad()     def _init_weights(self, module):         """Initialize the weights"...

[View in documentation](modular_doge.py_docs.md)

### `act_fn`

Occurrences: 3

Context: ...iate_size = config.intermediate_size         self.act_fn = ACT2FN[config.hidden_act]          self.num_exp...

[View in documentation](modular_doge.py_docs.md)

### `active_mask`

Occurrences: 4

Context: ...tn_mask.shape[-1] > keep_window_size:             active_mask = torch.zeros_like(attn_mask, dtype=dtype, device...

[View in documentation](modular_doge.py_docs.md)

### `all_expert_indices`

Occurrences: 13

Context: ...pe     compute_device = gate_logits[0].device     all_expert_indices = []     all_routing_weights = []      for layer_...

[View in documentation](modular_doge.py_docs.md)

### `all_indices`

Occurrences: 10

Context: ..._x.unsqueeze(-1) + scores_y.unsqueeze(-2)         all_indices = indices_x.unsqueeze(-1) * self.num_keys + indic...

[View in documentation](modular_doge.py_docs.md)

### `all_routing_weights`

Occurrences: 6

Context: ..._logits[0].device     all_expert_indices = []     all_routing_weights = []      for layer_gate_logits in gate_logits:  ...

[View in documentation](modular_doge.py_docs.md)

### `all_scores`

Occurrences: 11

Context: ...router_logits.topk(self.num_keys, dim=-1)         all_scores = scores_x.unsqueeze(-1) + scores_y.unsqueeze(-2)...

[View in documentation](modular_doge.py_docs.md)

### `apply_rotary_pos_emb`

Occurrences: 2

Context: ...,     LlamaRMSNorm,     LlamaRotaryEmbedding,     apply_rotary_pos_emb,     eager_attention_forward,     repeat_kv, ) fr...

[View in documentation](modular_doge.py_docs.md)

### `attention_bias`

Occurrences: 9

Context: ...d, will default to `num_attention_heads`.         attention_bias (`bool`, defaults to `False`, *optional*, default...

[View in documentation](modular_doge.py_docs.md)

### `attention_dropout`

Occurrences: 7

Context: ... projection layers during self-attention.         attention_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](modular_doge.py_docs.md)

### `attention_interface`

Occurrences: 3

Context: ...kv(attn_mask, self.num_key_value_groups)          attention_interface: Callable = eager_attention_forward         if se...

[View in documentation](modular_doge.py_docs.md)

### `attention_mask`

Occurrences: 33

Context: ..._embeds"]),         "layers": (["hidden_states", "attention_mask"], ["hidden_states"]),         "norm": (["hidden_...

[View in documentation](modular_doge.py_docs.md)

### `attention_weights`

Occurrences: 4

Context: ...x][kv_idx]         return score      attn_output, attention_weights = compile_friendly_flex_attention(         query,...

[View in documentation](modular_doge.py_docs.md)

### `attn_mask`

Occurrences: 16

Context: ... F.softplus(dt_states)).transpose(-1, -2)         attn_mask = self.prepare_dynamic_mask(             hidden_s...

[View in documentation](modular_doge.py_docs.md)

### `attn_output`

Occurrences: 10

Context: ...ead_idx][q_idx][kv_idx]         return score      attn_output, attention_weights = compile_friendly_flex_attent...

[View in documentation](modular_doge.py_docs.md)

### `attn_weights`

Occurrences: 2

Context: ...onfig._attn_implementation]          attn_output, attn_weights = attention_interface(             self,         ...

[View in documentation](modular_doge.py_docs.md)

### `aux_loss`

Occurrences: 5

Context: ...gits, labels, self.vocab_size, **kwargs)          aux_loss = None         if output_router_logits:          ...

[View in documentation](modular_doge.py_docs.md)

### `base_model_pp_plan`

Occurrences: 1

Context: ..."layers.*.mlp.up_embed": "rowwise_rep",     }     base_model_pp_plan = {         "embed_tokens": (["input_ids"], ["inp...

[View in documentation](modular_doge.py_docs.md)

### `base_model_tp_plan`

Occurrences: 1

Context: ...nsor parallel plan for base model `DogeModel`     base_model_tp_plan = {         "layers.*.self_attn.q_proj": "colwise...

[View in documentation](modular_doge.py_docs.md)

### `batch_decode`

Occurrences: 1

Context: ...s.input_ids, max_length=30)         >>> tokenizer.batch_decode(generate_ids, skip_special_tokens=True, clean_up_...

[View in documentation](modular_doge.py_docs.md)

### `batch_idx`

Occurrences: 2

Context: ... :, :, : key.shape[-2]]      def score_mod(score, batch_idx, head_idx, q_idx, kv_idx):         if softcap is ...

[View in documentation](modular_doge.py_docs.md)

### `batch_size`

Occurrences: 9

Context: ... dt_states (`torch.Tensor`): dt_states of shape `(batch_size, num_heads, key_sequence_length)`.             ke...

[View in documentation](modular_doge.py_docs.md)

### `block_mask`

Occurrences: 4

Context: ...args, ) -> tuple[torch.Tensor, torch.Tensor]:     block_mask = None     causal_mask = None     if isinstance(a...

[View in documentation](modular_doge.py_docs.md)

### `cache_kwargs`

Occurrences: 2

Context: ..._position needed for the static cache             cache_kwargs = {"sin": sin, "cos": cos, "cache_position": cach...

[View in documentation](modular_doge.py_docs.md)

### `cache_position`

Occurrences: 10

Context: ... past_key_values: Optional[Cache] = None,         cache_position: Optional[torch.LongTensor] = None,         posit...

[View in documentation](modular_doge.py_docs.md)

### `cache_utils`

Occurrences: 1

Context: ...as init from ...activations import ACT2FN from ...cache_utils import Cache from ...configuration_utils import P...

[View in documentation](modular_doge.py_docs.md)

### `causal_mask`

Occurrences: 7

Context: ....Tensor, torch.Tensor]:     block_mask = None     causal_mask = None     if isinstance(attention_mask, BlockMas...

[View in documentation](modular_doge.py_docs.md)

### `clean_up_tokenization_spaces`

Occurrences: 1

Context: ...ch_decode(generate_ids, skip_special_tokens=True, clean_up_tokenization_spaces=False)[0]         "Hey, are you conscious? Can yo...

[View in documentation](modular_doge.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...ense. """PyTorch Doge model."""  import math from collections.abc import Callable from typing import Optional, Unio...

[View in documentation](modular_doge.py_docs.md)

### `colwise_rep`

Occurrences: 1

Context: ...: "rowwise",         "layers.*.mlp.router_gate": "colwise_rep",         "layers.*.mlp.down_embed": "rowwise_rep...

[View in documentation](modular_doge.py_docs.md)

### `compile_friendly_flex_attention`

Occurrences: 2

Context: ...Config from ...integrations.flex_attention import compile_friendly_flex_attention from ...modeling_layers import GradientCheckpoint...

[View in documentation](modular_doge.py_docs.md)

### `compute_device`

Occurrences: 8

Context: ...n 0      compute_dtype = gate_logits[0].dtype     compute_device = gate_logits[0].device     all_expert_indices = ...

[View in documentation](modular_doge.py_docs.md)

### `compute_dtype`

Occurrences: 5

Context: ...stance(gate_logits, tuple):         return 0      compute_dtype = gate_logits[0].dtype     compute_device = gate_...

[View in documentation](modular_doge.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...t ACT2FN from ...cache_utils import Cache from ...configuration_utils import PreTrainedConfig from ...integrations.flex...

[View in documentation](modular_doge.py_docs.md)

### `dec_attn`

Occurrences: 1

Context: ...nsists of (dec_features, layer_state, dec_hidden, dec_attn)         outputs: MoeModelOutputWithPast = self.m...

[View in documentation](modular_doge.py_docs.md)

### `dec_features`

Occurrences: 1

Context: ...        )          # decoder outputs consists of (dec_features, layer_state, dec_hidden, dec_attn)         outpu...

[View in documentation](modular_doge.py_docs.md)

### `dec_hidden`

Occurrences: 1

Context: ...r outputs consists of (dec_features, layer_state, dec_hidden, dec_attn)         outputs: MoeModelOutputWithPas...

[View in documentation](modular_doge.py_docs.md)

### `doge_flex_attention`

Occurrences: 1

Context: ...S = AttentionInterface() ALL_ATTENTION_FUNCTIONS["doge_flex_attention"] = flex_attention_forward   class DogeAttention(...

[View in documentation](modular_doge.py_docs.md)

### `down_embed`

Occurrences: 5

Context: ...outer_gate": "colwise_rep",         "layers.*.mlp.down_embed": "rowwise_rep",         "layers.*.mlp.up_embed":...

[View in documentation](modular_doge.py_docs.md)

### `down_proj`

Occurrences: 4

Context: ...`):             Whether to use a bias in up_proj, down_proj and gate_proj layers in the MLP layers.         s...

[View in documentation](modular_doge.py_docs.md)

### `dt_proj`

Occurrences: 3

Context: ...n.v_proj": "colwise",         "layers.*.self_attn.dt_proj": "rowwise",         "layers.*.self_attn.o_proj":...

[View in documentation](modular_doge.py_docs.md)

### `dt_states`

Occurrences: 10

Context: ... calculate dynamic mask from value_states         dt_states = self.dt_proj(             value_states.transpos...

[View in documentation](modular_doge.py_docs.md)

### `eager_attention_forward`

Occurrences: 2

Context: ...amaRotaryEmbedding,     apply_rotary_pos_emb,     eager_attention_forward,     repeat_kv, ) from ..mixtral.modeling_mixtral...

[View in documentation](modular_doge.py_docs.md)

### `embed_tokens`

Occurrences: 1

Context: ...e_rep",     }     base_model_pp_plan = {         "embed_tokens": (["input_ids"], ["inputs_embeds"]),         "la...

[View in documentation](modular_doge.py_docs.md)

### `enable_gqa`

Occurrences: 1

Context: ...score_mod,         block_mask=block_mask,         enable_gqa=True,         scale=scaling,         # Last time ...

[View in documentation](modular_doge.py_docs.md)

### `expert_attention_mask`

Occurrences: 3

Context: ...s as 0 with the same shape of expert_mask         expert_attention_mask = (             attention_mask[None, :, :, None] ...

[View in documentation](modular_doge.py_docs.md)

### `expert_indices`

Occurrences: 2

Context: ..._indices = all_scores.topk(top_k, dim=-1)         expert_indices = all_indices.gather(-1, position_indices)       ...

[View in documentation](modular_doge.py_docs.md)

### `expert_mask`

Occurrences: 1

Context: ...ks all padding tokens as 0 with the same shape of expert_mask         expert_attention_mask = (             att...

[View in documentation](modular_doge.py_docs.md)

### `experts_states`

Occurrences: 2

Context: ...act_fn(experts_weights) * routing_weights         experts_states = torch.matmul(experts_weights.view(bsz * seq_len...

[View in documentation](modular_doge.py_docs.md)

### `experts_weights`

Occurrences: 4

Context: ...        up_embed = self.up_embed(indices)         experts_weights = torch.matmul(down_embed, hidden_states.view(bsz...

[View in documentation](modular_doge.py_docs.md)

### `flex_attention`

Occurrences: 2

Context: ...tils import PreTrainedConfig from ...integrations.flex_attention import compile_friendly_flex_attention from ...mo...

[View in documentation](modular_doge.py_docs.md)

### `flex_attention_forward`

Occurrences: 2

Context: ...ryEmbedding(LlamaRotaryEmbedding):     pass   def flex_attention_forward(     module: nn.Module,     query: torch.Tensor, ...

[View in documentation](modular_doge.py_docs.md)

### `forward`

Occurrences: 5

Context: ...(self.head_dim, eps=config.rms_norm_eps)      def forward(         self,         hidden_states: torch.Tenso...

[View in documentation](modular_doge.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...eForCausalLM          >>> model = DogeForCausalLM.from_pretrained("SmallDoge/Doge-320M")         >>> tokenizer = Au...

[View in documentation](modular_doge.py_docs.md)

### `gate_logits`

Occurrences: 8

Context: ...el):     pass   def load_balancing_loss_func(     gate_logits: Union[torch.Tensor, tuple[torch.Tensor], None], ...

[View in documentation](modular_doge.py_docs.md)

### `gate_proj`

Occurrences: 4

Context: ...  Whether to use a bias in up_proj, down_proj and gate_proj layers in the MLP layers.         sliding_window ...

[View in documentation](modular_doge.py_docs.md)

### `generate_ids`

Occurrences: 2

Context: ...tensors="pt")          >>> # Generate         >>> generate_ids = model.generate(inputs.input_ids, max_length=30)...

[View in documentation](modular_doge.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...xtralForCausalLM, MixtralModel   logger = logging.get_logger(__name__)  if is_torch_flex_attn_available():    ...

[View in documentation](modular_doge.py_docs.md)

### `head_dim`

Occurrences: 11

Context: ...g         self.layer_idx = layer_idx         self.head_dim = getattr(config, "head_dim", config.hidden_size ...

[View in documentation](modular_doge.py_docs.md)

### `head_idx`

Occurrences: 2

Context: ...y.shape[-2]]      def score_mod(score, batch_idx, head_idx, q_idx, kv_idx):         if softcap is not None: ...

[View in documentation](modular_doge.py_docs.md)

### `hidden_act`

Occurrences: 5

Context: ...ormation and state transformation module.         hidden_act (`str` or `function`, *optional*, defaults to `"s...

[View in documentation](modular_doge.py_docs.md)

### `hidden_dropout`

Occurrences: 8

Context: ...hidden layers in the Transformer decoder.         hidden_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](modular_doge.py_docs.md)

### `hidden_shape`

Occurrences: 4

Context: ...   input_shape = hidden_states.shape[:-1]         hidden_shape = (*input_shape, -1, self.head_dim)          quer...

[View in documentation](modular_doge.py_docs.md)

### `hidden_size`

Occurrences: 21

Context: ...ts_ids` passed when calling [`DogeModel`]         hidden_size (`int`, *optional*, defaults to 1024):           ...

[View in documentation](modular_doge.py_docs.md)

### `hidden_states`

Occurrences: 54

Context: ...t_ids"], ["inputs_embeds"]),         "layers": (["hidden_states", "attention_mask"], ["hidden_states"]),         ...

[View in documentation](modular_doge.py_docs.md)

### `indices_x`

Occurrences: 4

Context: ...est routing logits         (scores_x, scores_y), (indices_x, indices_y) = router_logits.topk(self.num_keys, d...

[View in documentation](modular_doge.py_docs.md)

### `indices_y`

Occurrences: 4

Context: ... logits         (scores_x, scores_y), (indices_x, indices_y) = router_logits.topk(self.num_keys, dim=-1)     ...

[View in documentation](modular_doge.py_docs.md)

### `initialization`

Occurrences: 1

Context: ...tional as F from torch import nn  from ... import initialization as init from ...activations import ACT2FN from .....

[View in documentation](modular_doge.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ...tion (function or string) in the decoder.         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](modular_doge.py_docs.md)

### `input_ids`

Occurrences: 6

Context: ...base_model_pp_plan = {         "embed_tokens": (["input_ids"], ["inputs_embeds"]),         "layers": (["hidde...

[View in documentation](modular_doge.py_docs.md)

### `input_layernorm`

Occurrences: 3

Context: ...*.self_attn.o_proj": "rowwise",         "layers.*.input_layernorm.weight": "sequence_parallel",         "layers.*.i...

[View in documentation](modular_doge.py_docs.md)

### `input_residual`

Occurrences: 5

Context: ...m.weight": "sequence_parallel",         "layers.*.input_residual": "sequence_parallel",         "layers.*.post_att...

[View in documentation](modular_doge.py_docs.md)

### `input_shape`

Occurrences: 3

Context: ....Tensor], Optional[tuple[torch.Tensor]]]:         input_shape = hidden_states.shape[:-1]         hidden_shape =...

[View in documentation](modular_doge.py_docs.md)

### `inputs_embeds`

Occurrences: 4

Context: ...lan = {         "embed_tokens": (["input_ids"], ["inputs_embeds"]),         "layers": (["hidden_states", "attenti...

[View in documentation](modular_doge.py_docs.md)

### `inputs_ids`

Occurrences: 1

Context: ... different tokens that can be represented by the `inputs_ids` passed when calling [`DogeModel`]         hidden...

[View in documentation](modular_doge.py_docs.md)

### `intermediate_size`

Occurrences: 9

Context: ... Dimension of the hidden representations.         intermediate_size (`int`, *optional*, defaults to 2048):           ...

[View in documentation](modular_doge.py_docs.md)

### `is_decoder`

Occurrences: 1

Context: ...all models). Only             relevant if `config.is_decoder=True`.         tie_word_embeddings (`bool`, *opti...

[View in documentation](modular_doge.py_docs.md)

### `is_moe`

Occurrences: 6

Context: ...n the sequence length exceeds this value.         is_moe (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](modular_doge.py_docs.md)

### `is_torch_flex_attn_available`

Occurrences: 2

Context: ...t Unpack from ...utils import TransformersKwargs, is_torch_flex_attn_available, logging from ...utils.generic import OutputRecor...

[View in documentation](modular_doge.py_docs.md)

### `k_norm`

Occurrences: 2

Context: ...f.head_dim, eps=config.rms_norm_eps)         self.k_norm = DogeRMSNorm(self.head_dim, eps=config.rms_norm_...

[View in documentation](modular_doge.py_docs.md)

### `k_proj`

Occurrences: 3

Context: ...n.q_proj": "colwise",         "layers.*.self_attn.k_proj": "colwise",         "layers.*.self_attn.v_proj":...

[View in documentation](modular_doge.py_docs.md)

### `keep_window_size`

Occurrences: 12

Context: ...If not specified, will default to `None`.         keep_window_size (`int`, *optional*, defaults to 2048):           ...

[View in documentation](modular_doge.py_docs.md)

### `key_len`

Occurrences: 1

Context: ...1         )  # [batch_size, num_heads, query_len, key_len]         if attention_mask is not None and not is...

[View in documentation](modular_doge.py_docs.md)

### `key_sequence_length`

Occurrences: 2

Context: ...or`): dt_states of shape `(batch_size, num_heads, key_sequence_length)`.             keep_window_size (`int`): The wind...

[View in documentation](modular_doge.py_docs.md)

### `key_states`

Occurrences: 6

Context: ...ates).view(hidden_shape)).transpose(1, 2)         key_states = self.k_norm(self.k_proj(hidden_states).view(hid...

[View in documentation](modular_doge.py_docs.md)

### `key_value`

Occurrences: 1

Context: ...`, *optional*):             This is the number of key_value heads that should be used to implement Grouped Qu...

[View in documentation](modular_doge.py_docs.md)

### `keys_to_ignore_at_inference`

Occurrences: 1

Context: ...el.config     ```"""      model_type = "doge"     keys_to_ignore_at_inference = ["past_key_values"]     # Default tensor parall...

[View in documentation](modular_doge.py_docs.md)

### `kv_idx`

Occurrences: 2

Context: ... def score_mod(score, batch_idx, head_idx, q_idx, kv_idx):         if softcap is not None:             sco...

[View in documentation](modular_doge.py_docs.md)

### `last_hidden_state`

Occurrences: 1

Context: ...wargs,         )          hidden_states = outputs.last_hidden_state         # Only compute necessary logits, and do n...

[View in documentation](modular_doge.py_docs.md)

### `layer_gate_logits`

Occurrences: 4

Context: ...ndices = []     all_routing_weights = []      for layer_gate_logits in gate_logits:         layer_gate_logits = layer...

[View in documentation](modular_doge.py_docs.md)

### `layer_idx`

Occurrences: 7

Context: ...dule):     def __init__(self, config: DogeConfig, layer_idx: Optional[int] = None):         super().__init__(...

[View in documentation](modular_doge.py_docs.md)

### `layer_state`

Occurrences: 1

Context: ...     # decoder outputs consists of (dec_features, layer_state, dec_hidden, dec_attn)         outputs: MoeModelO...

[View in documentation](modular_doge.py_docs.md)

### `lm_head`

Occurrences: 1

Context: ...p, int) else logits_to_keep         logits = self.lm_head(hidden_states[:, slice_indices, :])          loss...

[View in documentation](modular_doge.py_docs.md)

### `load_balancing_loss_func`

Occurrences: 2

Context: ...)   class DogeModel(MixtralModel):     pass   def load_balancing_loss_func(     gate_logits: Union[torch.Tensor, tuple[torch...

[View in documentation](modular_doge.py_docs.md)

### `logits_to_keep`

Occurrences: 4

Context: ...ition: Optional[torch.LongTensor] = None,         logits_to_keep: Union[int, torch.Tensor] = 0,         output_rou...

[View in documentation](modular_doge.py_docs.md)

### `loss_function`

Occurrences: 1

Context: ...   if labels is not None:             loss = self.loss_function(logits, labels, self.vocab_size, **kwargs)       ...

[View in documentation](modular_doge.py_docs.md)

### `masked_fill`

Occurrences: 2

Context: ...              )             attn_mask = attn_mask.masked_fill(attention_mask[:, :, :, : attn_mask.shape[-1]] !=...

[View in documentation](modular_doge.py_docs.md)

### `math`

Occurrences: 5

Context: ...er the License. """PyTorch Doge model."""  import math from collections.abc import Callable from typing ...

[View in documentation](modular_doge.py_docs.md)

### `max_length`

Occurrences: 1

Context: ...> generate_ids = model.generate(inputs.input_ids, max_length=30)         >>> tokenizer.batch_decode(generate_i...

[View in documentation](modular_doge.py_docs.md)

### `max_position_embeddings`

Occurrences: 5

Context: ...nd output word embeddings should be tied.         max_position_embeddings (`int`, *optional*, defaults to 2048):           ...

[View in documentation](modular_doge.py_docs.md)

### `min_dtype`

Occurrences: 4

Context: ...ength, key_sequence_length)`.         """         min_dtype = torch.finfo(hidden_states.dtype).min         dt...

[View in documentation](modular_doge.py_docs.md)

### `mlp_bias`

Occurrences: 7

Context: ...ut ratio for the attention probabilities.         mlp_bias (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](modular_doge.py_docs.md)

### `model_type`

Occurrences: 1

Context: ... >>> configuration = model.config     ```"""      model_type = "doge"     keys_to_ignore_at_inference = ["past...

[View in documentation](modular_doge.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...on import compile_friendly_flex_attention from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modular_doge.py_docs.md)

### `modeling_llama`

Occurrences: 1

Context: ....utils.generic import OutputRecorder from ..llama.modeling_llama import (     LlamaForSequenceClassification,     ...

[View in documentation](modular_doge.py_docs.md)

### `modeling_mixtral`

Occurrences: 1

Context: ...ttention_forward,     repeat_kv, ) from ..mixtral.modeling_mixtral import MixtralForCausalLM, MixtralModel   logger ...

[View in documentation](modular_doge.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import MoeCausalLMOutputWithPast, MoeModelOutputW...

[View in documentation](modular_doge.py_docs.md)

### `modeling_rope_utils`

Occurrences: 1

Context: ...lLMOutputWithPast, MoeModelOutputWithPast from ...modeling_rope_utils import RopeParameters, rope_config_validation, st...

[View in documentation](modular_doge.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...onfig_validation, standardize_rope_params from ...modeling_utils import AttentionInterface, PreTrainedModel from ....

[View in documentation](modular_doge.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...   "attentions": DogeAttention,     }      @torch.no_grad()     def _init_weights(self, module):         ""...

[View in documentation](modular_doge.py_docs.md)

### `norm_topk_prob`

Occurrences: 7

Context: ...r of selected experts to route per-token.         norm_topk_prob (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](modular_doge.py_docs.md)

### `num_attention_heads`

Occurrences: 11

Context: ...   with longer `max_position_embeddings`.         num_attention_heads (`int`, *optional*, defaults to 8):             N...

[View in documentation](modular_doge.py_docs.md)

### `num_experts`

Occurrences: 20

Context: ...e MoE will inherit the MLP to initialize.         num_experts (`int`, *optional*, defaults to 16384):          ...

[View in documentation](modular_doge.py_docs.md)

### `num_experts_per_tok`

Occurrences: 6

Context: ...el. This is only used when `is_moe=True`.         num_experts_per_tok (`int`, *optional*, defaults to 64):             ...

[View in documentation](modular_doge.py_docs.md)

### `num_heads`

Occurrences: 2

Context: ...`torch.Tensor`): dt_states of shape `(batch_size, num_heads, key_sequence_length)`.             keep_window_s...

[View in documentation](modular_doge.py_docs.md)

### `num_hidden_layers`

Occurrences: 8

Context: ...    Dimension of the MLP representations.         num_hidden_layers (`int`, *optional*, defaults to 32):             ...

[View in documentation](modular_doge.py_docs.md)

### `num_key_value_groups`

Occurrences: 2

Context: ..._size // config.num_attention_heads)         self.num_key_value_groups = config.num_attention_heads // config.num_key_va...

[View in documentation](modular_doge.py_docs.md)

### `num_key_value_heads`

Occurrences: 14

Context: ...tention layer in the Transformer decoder.         num_key_value_heads (`int`, *optional*):             This is the numb...

[View in documentation](modular_doge.py_docs.md)

### `num_keys`

Occurrences: 9

Context: ...elf.num_experts = config.num_experts         self.num_keys = math.floor(math.sqrt(self.num_experts))        ...

[View in documentation](modular_doge.py_docs.md)

### `o_proj`

Occurrences: 3

Context: ....dt_proj": "rowwise",         "layers.*.self_attn.o_proj": "rowwise",         "layers.*.input_layernorm.we...

[View in documentation](modular_doge.py_docs.md)

### `ones_like`

Occurrences: 2

Context: ...dtype, device=compute_device)         pad = torch.ones_like(all_expert_indices, dtype=compute_dtype, device=c...

[View in documentation](modular_doge.py_docs.md)

### `output_router_logits`

Occurrences: 10

Context: ...ther to normalize the topk probabilities.         output_router_logits (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](modular_doge.py_docs.md)

### `overall_loss`

Occurrences: 2

Context: ...r_per_expert_attention_mask, dim=0         )      overall_loss = torch.sum(tokens_per_expert * router_prob_per_e...

[View in documentation](modular_doge.py_docs.md)

### `past_key_values`

Occurrences: 12

Context: ...type = "doge"     keys_to_ignore_at_inference = ["past_key_values"]     # Default tensor parallel plan for base mod...

[View in documentation](modular_doge.py_docs.md)

### `position_embeddings`

Occurrences: 5

Context: ...elf,         hidden_states: torch.Tensor,         position_embeddings: tuple[torch.Tensor, torch.Tensor],         atten...

[View in documentation](modular_doge.py_docs.md)

### `position_ids`

Occurrences: 7

Context: ...ition: Optional[torch.LongTensor] = None,         position_ids: Optional[torch.LongTensor] = None,         **kwa...

[View in documentation](modular_doge.py_docs.md)

### `position_indices`

Occurrences: 4

Context: ...view(*all_indices.shape[:-2], -1)         scores, position_indices = all_scores.topk(self.top_k, dim=-1)         ind...

[View in documentation](modular_doge.py_docs.md)

### `post_attention_layernorm`

Occurrences: 3

Context: ...residual": "sequence_parallel",         "layers.*.post_attention_layernorm.weight": "sequence_parallel",         "layers.*.p...

[View in documentation](modular_doge.py_docs.md)

### `post_attention_residual`

Occurrences: 5

Context: ...m.weight": "sequence_parallel",         "layers.*.post_attention_residual": "sequence_parallel",         "norm.weight": "se...

[View in documentation](modular_doge.py_docs.md)

### `prepare_dynamic_mask`

Occurrences: 2

Context: ...ates)).transpose(-1, -2)         attn_mask = self.prepare_dynamic_mask(             hidden_states=hidden_states,        ...

[View in documentation](modular_doge.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...mport AttentionInterface, PreTrainedModel from ...processing_utils import Unpack from ...utils import TransformersKw...

[View in documentation](modular_doge.py_docs.md)

### `q_idx`

Occurrences: 2

Context: ...]]      def score_mod(score, batch_idx, head_idx, q_idx, kv_idx):         if softcap is not None:        ...

[View in documentation](modular_doge.py_docs.md)

### `q_norm`

Occurrences: 2

Context: ...bias=config.attention_bias         )         self.q_norm = DogeRMSNorm(self.head_dim, eps=config.rms_norm_...

[View in documentation](modular_doge.py_docs.md)

### `q_proj`

Occurrences: 3

Context: ...ase_model_tp_plan = {         "layers.*.self_attn.q_proj": "colwise",         "layers.*.self_attn.k_proj":...

[View in documentation](modular_doge.py_docs.md)

### `query_len`

Occurrences: 1

Context: ...shape[1], -1         )  # [batch_size, num_heads, query_len, key_len]         if attention_mask is not None a...

[View in documentation](modular_doge.py_docs.md)

### `query_sequence_length`

Occurrences: 1

Context: ...ional*): attention mask of shape `(batch_size, 1, query_sequence_length, key_sequence_length)`.         """         min_d...

[View in documentation](modular_doge.py_docs.md)

### `query_states`

Occurrences: 4

Context: ...hape = (*input_shape, -1, self.head_dim)          query_states = self.q_norm(self.q_proj(hidden_states).view(hid...

[View in documentation](modular_doge.py_docs.md)

### `repeat_kv`

Occurrences: 2

Context: ..._rotary_pos_emb,     eager_attention_forward,     repeat_kv, ) from ..mixtral.modeling_mixtral import Mixtral...

[View in documentation](modular_doge.py_docs.md)

### `return_lse`

Occurrences: 1

Context: ...o additional computations are introduced.         return_lse=True,     )     # lse is returned in float32     ...

[View in documentation](modular_doge.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...lk to me?"         >>> inputs = tokenizer(prompt, return_tensors="pt")          >>> # Generate         >>> generat...

[View in documentation](modular_doge.py_docs.md)

### `rms_norm_eps`

Occurrences: 8

Context: ...zer for initializing all weight matrices.         rms_norm_eps (`float`, *optional*, defaults to 1e-06):        ...

[View in documentation](modular_doge.py_docs.md)

### `rope_config_validation`

Occurrences: 2

Context: ...rom ...modeling_rope_utils import RopeParameters, rope_config_validation, standardize_rope_params from ...modeling_utils i...

[View in documentation](modular_doge.py_docs.md)

### `rope_parameters`

Occurrences: 5

Context: ... that this model might ever be used with.         rope_parameters (`RopeParameters`, *optional*):             Dicti...

[View in documentation](modular_doge.py_docs.md)

### `rope_scaling`

Occurrences: 4

Context: ...coef = router_aux_loss_coef         # Try to set `rope_scaling` if available, otherwise use `rope_parameters`   ...

[View in documentation](modular_doge.py_docs.md)

### `rope_theta`

Occurrences: 5

Context: ...ictionaty should contain             a value for `rope_theta` and optionally parameters used for scaling in ca...

[View in documentation](modular_doge.py_docs.md)

### `router_aux_loss_coef`

Occurrences: 5

Context: ...ng load balancing loss and router z-loss.         router_aux_loss_coef (`float`, *optional*, defaults to 0.001):        ...

[View in documentation](modular_doge.py_docs.md)

### `router_gate`

Occurrences: 4

Context: ....mlp.down_proj": "rowwise",         "layers.*.mlp.router_gate": "colwise_rep",         "layers.*.mlp.down_embed...

[View in documentation](modular_doge.py_docs.md)

### `router_logits`

Occurrences: 7

Context: ...    # get routing logits with router gate         router_logits = self.router_gate(hidden_states).view(2, bsz * s...

[View in documentation](modular_doge.py_docs.md)

### `router_per_expert_attention_mask`

Occurrences: 3

Context: ... with the same shape of tokens_per_expert         router_per_expert_attention_mask = (             attention_mask[None, :, :, None] ...

[View in documentation](modular_doge.py_docs.md)

### `router_prob_per_expert`

Occurrences: 3

Context: ...e probability of routing to these experts         router_prob_per_expert = torch.mean(all_routing_weights, dim=0)     else...

[View in documentation](modular_doge.py_docs.md)

### `routing_weights`

Occurrences: 6

Context: ... all_indices.gather(-1, position_indices)         routing_weights = F.softmax(scores, dim=-1)         if self.norm_...

[View in documentation](modular_doge.py_docs.md)

### `rowwise_rep`

Occurrences: 2

Context: ...colwise_rep",         "layers.*.mlp.down_embed": "rowwise_rep",         "layers.*.mlp.up_embed": "rowwise_rep",...

[View in documentation](modular_doge.py_docs.md)

### `scatter_add_`

Occurrences: 2

Context: ...ce)         tokens_per_expert = tokens_per_expert.scatter_add_(0, all_expert_indices, pad) / all_expert_indices....

[View in documentation](modular_doge.py_docs.md)

### `score_mod`

Occurrences: 3

Context: ... = causal_mask[:, :, :, : key.shape[-2]]      def score_mod(score, batch_idx, head_idx, q_idx, kv_idx):      ...

[View in documentation](modular_doge.py_docs.md)

### `scores_x`

Occurrences: 4

Context: ... experts with the highest routing logits         (scores_x, scores_y), (indices_x, indices_y) = router_logit...

[View in documentation](modular_doge.py_docs.md)

### `scores_y`

Occurrences: 4

Context: ...ith the highest routing logits         (scores_x, scores_y), (indices_x, indices_y) = router_logits.topk(sel...

[View in documentation](modular_doge.py_docs.md)

### `self_attn`

Occurrences: 7

Context: ...del`     base_model_tp_plan = {         "layers.*.self_attn.q_proj": "colwise",         "layers.*.self_attn.k...

[View in documentation](modular_doge.py_docs.md)

### `self_attn_weights`

Occurrences: 1

Context: ...t_layernorm(hidden_states)         hidden_states, self_attn_weights = self.self_attn(             hidden_states=hidde...

[View in documentation](modular_doge.py_docs.md)

### `seq_len`

Occurrences: 6

Context: ...    **kwargs,     ) -> torch.Tensor:         bsz, seq_len, _ = hidden_states.shape          # get routing l...

[View in documentation](modular_doge.py_docs.md)

### `sequence_length`

Occurrences: 6

Context: ...ers tensors of             shape [2, batch_size * sequence_length, num_keys].         num_experts:             Numb...

[View in documentation](modular_doge.py_docs.md)

### `sequence_parallel`

Occurrences: 5

Context: ...ise",         "layers.*.input_layernorm.weight": "sequence_parallel",         "layers.*.input_residual": "sequence_pa...

[View in documentation](modular_doge.py_docs.md)

### `skip_special_tokens`

Occurrences: 1

Context: ...         >>> tokenizer.batch_decode(generate_ids, skip_special_tokens=True, clean_up_tokenization_spaces=False)[0]     ...

[View in documentation](modular_doge.py_docs.md)

### `slice_indices`

Occurrences: 2

Context: ...to float if we are not computing the loss         slice_indices = slice(-logits_to_keep, None) if isinstance(logi...

[View in documentation](modular_doge.py_docs.md)

### `sliding_window`

Occurrences: 4

Context: ...j and gate_proj layers in the MLP layers.         sliding_window (`int`, *optional*):             Sliding window a...

[View in documentation](modular_doge.py_docs.md)

### `standardize_rope_params`

Occurrences: 2

Context: ...ls import RopeParameters, rope_config_validation, standardize_rope_params from ...modeling_utils import AttentionInterface,...

[View in documentation](modular_doge.py_docs.md)

### `tie_word_embeddings`

Occurrences: 4

Context: ...    relevant if `config.is_decoder=True`.         tie_word_embeddings (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](modular_doge.py_docs.md)

### `tokens_per_expert`

Occurrences: 8

Context: ...ert_indices = all_expert_indices.view(-1)         tokens_per_expert = torch.zeros(num_experts, dtype=compute_dtype, d...

[View in documentation](modular_doge.py_docs.md)

### `top_k`

Occurrences: 6

Context: ...h.floor(math.sqrt(self.num_experts))         self.top_k = config.num_experts_per_tok         self.norm_to...

[View in documentation](modular_doge.py_docs.md)

### `topk_indices`

Occurrences: 2

Context: ...dtype=dtype, device=attn_mask.device)             topk_indices = torch.topk(attn_mask, keep_window_size, dim=-1,...

[View in documentation](modular_doge.py_docs.md)

### `torch`

Occurrences: 74

Context: ...llable from typing import Optional, Union  import torch import torch.nn.functional as F from torch import...

[View in documentation](modular_doge.py_docs.md)

### `torch.nn.attention.flex_attention`

Occurrences: 1

Context: ...e__)  if is_torch_flex_attn_available():     from torch.nn.attention.flex_attention import BlockMask   class DogeConfig(PreTrainedCon...

[View in documentation](modular_doge.py_docs.md)

### `torch.nn.functional`

Occurrences: 1

Context: ...yping import Optional, Union  import torch import torch.nn.functional as F from torch import nn  from ... import initia...

[View in documentation](modular_doge.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...r for the total loss.      ```python     >>> from transformers import DogeConfig, DogeModel      >>> # Initializ...

[View in documentation](modular_doge.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         rms...

[View in documentation](modular_doge.py_docs.md)

### `typing`

Occurrences: 1

Context: ...rt math from collections.abc import Callable from typing import Optional, Union  import torch import torch...

[View in documentation](modular_doge.py_docs.md)

### `up_embed`

Occurrences: 5

Context: ...down_embed": "rowwise_rep",         "layers.*.mlp.up_embed": "rowwise_rep",     }     base_model_pp_plan = {...

[View in documentation](modular_doge.py_docs.md)

### `up_proj`

Occurrences: 4

Context: ...to `False`):             Whether to use a bias in up_proj, down_proj and gate_proj layers in the MLP layers...

[View in documentation](modular_doge.py_docs.md)

### `use_cache`

Occurrences: 10

Context: ...lon used by the rms normalization layers.         use_cache (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](modular_doge.py_docs.md)

### `v_proj`

Occurrences: 3

Context: ...n.k_proj": "colwise",         "layers.*.self_attn.v_proj": "colwise",         "layers.*.self_attn.dt_proj"...

[View in documentation](modular_doge.py_docs.md)

### `value_states`

Occurrences: 8

Context: ...ates).view(hidden_shape)).transpose(1, 2)         value_states = self.v_proj(hidden_states).view(hidden_shape).t...

[View in documentation](modular_doge.py_docs.md)

### `vocab_size`

Occurrences: 7

Context: ...Config`] for more information.      Args:         vocab_size (`int`, *optional*, defaults to 32768):          ...

[View in documentation](modular_doge.py_docs.md)

### `zeros_like`

Occurrences: 1

Context: ...keep_window_size:             active_mask = torch.zeros_like(attn_mask, dtype=dtype, device=attn_mask.device) ...

[View in documentation](modular_doge.py_docs.md)

