# Keywords: modular_mixtral.py

**File**: `src/transformers/models/mixtral/modular_mixtral.py`
**Keywords extracted**: 161

---

## Keyword Index

### `ACT2FN`

Occurrences: 2

Context: ...initialization as init from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache fr...

[View in documentation](modular_mixtral.py_docs.md)

### `AutoTokenizer`

Occurrences: 2

Context: ...   ```python         >>> from transformers import AutoTokenizer, MixtralForCausalLM          >>> model = MixtralF...

[View in documentation](modular_mixtral.py_docs.md)

### `Cache`

Occurrences: 4

Context: ...ivations import ACT2FN from ...cache_utils import Cache, DynamicCache from ...masking_utils import create...

[View in documentation](modular_mixtral.py_docs.md)

### `DynamicCache`

Occurrences: 2

Context: ...s import ACT2FN from ...cache_utils import Cache, DynamicCache from ...masking_utils import create_causal_mask, ...

[View in documentation](modular_mixtral.py_docs.md)

### `FloatTensor`

Occurrences: 2

Context: ...he] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,         use_cache: Optional[bool] = None...

[View in documentation](modular_mixtral.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ...window_causal_mask from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import MoeCausalLMOutput...

[View in documentation](modular_mixtral.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ... coding=utf-8 # Copyright 2023 Mistral AI and the HuggingFace Inc. team. All rights reserved. # # This code is ...

[View in documentation](modular_mixtral.py_docs.md)

### `LongTensor`

Occurrences: 10

Context: ...sor] = None,         position_ids: Optional[torch.LongTensor] = None,         past_key_values: Optional[Cache]...

[View in documentation](modular_mixtral.py_docs.md)

### `MistralAttention`

Occurrences: 2

Context: ...rder from ..mistral.modeling_mistral import (     MistralAttention,     MistralForCausalLM,     MistralForQuestionAn...

[View in documentation](modular_mixtral.py_docs.md)

### `MistralForQuestionAnswering`

Occurrences: 2

Context: ...    MistralAttention,     MistralForCausalLM,     MistralForQuestionAnswering,     MistralForSequenceClassification,     Mistra...

[View in documentation](modular_mixtral.py_docs.md)

### `MistralForSequenceClassification`

Occurrences: 2

Context: ...ForCausalLM,     MistralForQuestionAnswering,     MistralForSequenceClassification,     MistralForTokenClassification,     MistralMo...

[View in documentation](modular_mixtral.py_docs.md)

### `MistralForTokenClassification`

Occurrences: 2

Context: ...wering,     MistralForSequenceClassification,     MistralForTokenClassification,     MistralModel,     MistralPreTrainedModel,   ...

[View in documentation](modular_mixtral.py_docs.md)

### `MistralModel`

Occurrences: 2

Context: ...ification,     MistralForTokenClassification,     MistralModel,     MistralPreTrainedModel,     MistralRMSNorm, ...

[View in documentation](modular_mixtral.py_docs.md)

### `MistralPreTrainedModel`

Occurrences: 2

Context: ...tralForTokenClassification,     MistralModel,     MistralPreTrainedModel,     MistralRMSNorm,     MistralRotaryEmbedding, ...

[View in documentation](modular_mixtral.py_docs.md)

### `MistralRotaryEmbedding`

Occurrences: 2

Context: ...  MistralPreTrainedModel,     MistralRMSNorm,     MistralRotaryEmbedding, ) from .configuration_mixtral import MixtralConf...

[View in documentation](modular_mixtral.py_docs.md)

### `MixtralAttention`

Occurrences: 3

Context: ...bedding(MistralRotaryEmbedding):     pass   class MixtralAttention(MistralAttention):     pass   class MixtralDecode...

[View in documentation](modular_mixtral.py_docs.md)

### `MixtralConfig`

Occurrences: 3

Context: ...ryEmbedding, ) from .configuration_mixtral import MixtralConfig   logger = logging.get_logger(__name__)   def loa...

[View in documentation](modular_mixtral.py_docs.md)

### `MixtralDecoderLayer`

Occurrences: 2

Context: ...tralAttention(MistralAttention):     pass   class MixtralDecoderLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modular_mixtral.py_docs.md)

### `MixtralExperts`

Occurrences: 3

Context: ...0))     return overall_loss * num_experts   class MixtralExperts(nn.Module):     """Collection of expert weights s...

[View in documentation](modular_mixtral.py_docs.md)

### `MixtralForCausalLM`

Occurrences: 4

Context: ...ast_key_values=past_key_values,         )   class MixtralForCausalLM(MistralForCausalLM):     _tied_weights_keys = {"l...

[View in documentation](modular_mixtral.py_docs.md)

### `MixtralForQuestionAnswering`

Occurrences: 2

Context: ...(MistralForTokenClassification):     pass   class MixtralForQuestionAnswering(MistralForQuestionAnswering):     pass   __all__ ...

[View in documentation](modular_mixtral.py_docs.md)

### `MixtralForSequenceClassification`

Occurrences: 2

Context: ...r_logits=outputs.router_logits,         )   class MixtralForSequenceClassification(MistralForSequenceClassification):     pass   cla...

[View in documentation](modular_mixtral.py_docs.md)

### `MixtralForTokenClassification`

Occurrences: 2

Context: ...stralForSequenceClassification):     pass   class MixtralForTokenClassification(MistralForTokenClassification):     pass   class ...

[View in documentation](modular_mixtral.py_docs.md)

### `MixtralModel`

Occurrences: 3

Context: ...normal_(module.weight, mean=0.0, std=std)   class MixtralModel(MistralModel):     def forward(         self,    ...

[View in documentation](modular_mixtral.py_docs.md)

### `MixtralPreTrainedModel`

Occurrences: 2

Context: ...idden_states         return hidden_states   class MixtralPreTrainedModel(MistralPreTrainedModel):     _can_compile_fullgra...

[View in documentation](modular_mixtral.py_docs.md)

### `MixtralRMSNorm`

Occurrences: 3

Context: ... hidden_dim)         return hidden_states   class MixtralRMSNorm(MistralRMSNorm):     pass   class MixtralRotaryEm...

[View in documentation](modular_mixtral.py_docs.md)

### `MixtralRotaryEmbedding`

Occurrences: 1

Context: ... MixtralRMSNorm(MistralRMSNorm):     pass   class MixtralRotaryEmbedding(MistralRotaryEmbedding):     pass   class Mixtral...

[View in documentation](modular_mixtral.py_docs.md)

### `MixtralSparseMoeBlock`

Occurrences: 2

Context: ...     return router_scores, router_indices   class MixtralSparseMoeBlock(nn.Module):     def __init__(self, config):      ...

[View in documentation](modular_mixtral.py_docs.md)

### `MixtralTopKRouter`

Occurrences: 4

Context: ...ype))          return final_hidden_states   class MixtralTopKRouter(nn.Module):     def __init__(self, config):      ...

[View in documentation](modular_mixtral.py_docs.md)

### `MoeCausalLMOutputWithPast`

Occurrences: 3

Context: ...heckpointingLayer from ...modeling_outputs import MoeCausalLMOutputWithPast, MoeModelOutputWithPast from ...modeling_utils im...

[View in documentation](modular_mixtral.py_docs.md)

### `MoeModelOutputWithPast`

Occurrences: 4

Context: ...odeling_outputs import MoeCausalLMOutputWithPast, MoeModelOutputWithPast from ...modeling_utils import PreTrainedModel fro...

[View in documentation](modular_mixtral.py_docs.md)

### `Optional`

Occurrences: 24

Context: ... """PyTorch Mixtral model."""  from typing import Optional, Union  import torch import torch.nn.functional a...

[View in documentation](modular_mixtral.py_docs.md)

### `OutputRecorder`

Occurrences: 2

Context: ...rmersKwargs, logging from ...utils.generic import OutputRecorder from ..mistral.modeling_mistral import (     Mist...

[View in documentation](modular_mixtral.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ...ModelOutputWithPast from ...modeling_utils import PreTrainedModel from ...processing_utils import Unpack from ...ut...

[View in documentation](modular_mixtral.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch Mixtral model."""  from typing import Optional, U...

[View in documentation](modular_mixtral.py_docs.md)

### `TransformersKwargs`

Occurrences: 4

Context: ...ocessing_utils import Unpack from ...utils import TransformersKwargs, logging from ...utils.generic import OutputRecor...

[View in documentation](modular_mixtral.py_docs.md)

### `Unpack`

Occurrences: 4

Context: ...t PreTrainedModel from ...processing_utils import Unpack from ...utils import TransformersKwargs, logging ...

[View in documentation](modular_mixtral.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ... ^ (inputs_embeds is not None):             raise ValueError("You must specify exactly one of input_ids or inp...

[View in documentation](modular_mixtral.py_docs.md)

### `__init__`

Occurrences: 10

Context: ... expert weights stored as 3D tensors."""      def __init__(self, config: MixtralConfig):         super().__i...

[View in documentation](modular_mixtral.py_docs.md)

### `_init_weights`

Occurrences: 2

Context: ...ralAttention,     }      @torch.no_grad()     def _init_weights(self, module):         PreTrainedModel._init_weig...

[View in documentation](modular_mixtral.py_docs.md)

### `act_fn`

Occurrences: 2

Context: ....hidden_dim, self.intermediate_dim))         self.act_fn = ACT2FN[config.hidden_act]      def forward(    ...

[View in documentation](modular_mixtral.py_docs.md)

### `attention_mask`

Occurrences: 18

Context: ...m_experts: Optional[int] = None,     top_k=2,     attention_mask: Optional[torch.Tensor] = None, ) -> Union[torch....

[View in documentation](modular_mixtral.py_docs.md)

### `aux_loss`

Occurrences: 5

Context: ...gits, labels, self.vocab_size, **kwargs)          aux_loss = None         if output_router_logits:          ...

[View in documentation](modular_mixtral.py_docs.md)

### `batch_decode`

Occurrences: 1

Context: ...s.input_ids, max_length=30)         >>> tokenizer.batch_decode(generate_ids, skip_special_tokens=True, clean_up_...

[View in documentation](modular_mixtral.py_docs.md)

### `batch_size`

Occurrences: 9

Context: ...g.num_hidden_layers tensors of             shape [batch_size X sequence_length, num_experts].         num_expe...

[View in documentation](modular_mixtral.py_docs.md)

### `cache_position`

Occurrences: 14

Context: ... past_key_values: Optional[Cache] = None,         cache_position: Optional[torch.LongTensor] = None,         **kwa...

[View in documentation](modular_mixtral.py_docs.md)

### `cache_utils`

Occurrences: 1

Context: ...as init from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache from ...masking_utils ...

[View in documentation](modular_mixtral.py_docs.md)

### `causal_mask`

Occurrences: 2

Context: ...ne else create_sliding_window_causal_mask         causal_mask = mask_function(             config=self.config, ...

[View in documentation](modular_mixtral.py_docs.md)

### `clean_up_tokenization_spaces`

Occurrences: 1

Context: ...ch_decode(generate_ids, skip_special_tokens=True, clean_up_tokenization_spaces=False)[0]         "Hey, are you conscious? Can yo...

[View in documentation](modular_mixtral.py_docs.md)

### `compute_device`

Occurrences: 4

Context: ...0      if isinstance(gate_logits, tuple):         compute_device = gate_logits[0].device         concatenated_gate...

[View in documentation](modular_mixtral.py_docs.md)

### `concatenated_gate_logits`

Occurrences: 3

Context: ...   compute_device = gate_logits[0].device         concatenated_gate_logits = torch.cat([layer_gate.to(compute_device) for la...

[View in documentation](modular_mixtral.py_docs.md)

### `configuration_mixtral`

Occurrences: 1

Context: ...stralRMSNorm,     MistralRotaryEmbedding, ) from .configuration_mixtral import MixtralConfig   logger = logging.get_logge...

[View in documentation](modular_mixtral.py_docs.md)

### `create_causal_mask`

Occurrences: 2

Context: ... Cache, DynamicCache from ...masking_utils import create_causal_mask, create_sliding_window_causal_mask from ...modeli...

[View in documentation](modular_mixtral.py_docs.md)

### `create_sliding_window_causal_mask`

Occurrences: 2

Context: ... from ...masking_utils import create_causal_mask, create_sliding_window_causal_mask from ...modeling_layers import GradientCheckpoint...

[View in documentation](modular_mixtral.py_docs.md)

### `current_hidden_states`

Occurrences: 6

Context: ...up_proj[expert_idx]).chunk(2, dim=-1)             current_hidden_states = self.act_fn(gate) * up             current_hidd...

[View in documentation](modular_mixtral.py_docs.md)

### `current_state`

Occurrences: 2

Context: ... torch.where(expert_mask[expert_idx])             current_state = hidden_states[token_idx]             gate, up =...

[View in documentation](modular_mixtral.py_docs.md)

### `dec_attn`

Occurrences: 1

Context: ...nsists of (dec_features, layer_state, dec_hidden, dec_attn)         outputs: MoeModelOutputWithPast = self.m...

[View in documentation](modular_mixtral.py_docs.md)

### `dec_features`

Occurrences: 1

Context: ...        )          # decoder outputs consists of (dec_features, layer_state, dec_hidden, dec_attn)         outpu...

[View in documentation](modular_mixtral.py_docs.md)

### `dec_hidden`

Occurrences: 1

Context: ...r outputs consists of (dec_features, layer_state, dec_hidden, dec_attn)         outputs: MoeModelOutputWithPas...

[View in documentation](modular_mixtral.py_docs.md)

### `decoder_layer`

Occurrences: 2

Context: ...n_states, position_ids=position_ids)          for decoder_layer in self.layers[: self.config.num_hidden_layers]: ...

[View in documentation](modular_mixtral.py_docs.md)

### `down_proj`

Occurrences: 3

Context: ....intermediate_dim, self.hidden_dim))         self.down_proj = nn.Parameter(torch.empty(self.num_experts, self...

[View in documentation](modular_mixtral.py_docs.md)

### `embed_tokens`

Occurrences: 2

Context: ..._embeds is None:             inputs_embeds = self.embed_tokens(input_ids)          if cache_position is None:   ...

[View in documentation](modular_mixtral.py_docs.md)

### `empty_like`

Occurrences: 1

Context: ...ter_noise > 0:             hidden_states *= torch.empty_like(hidden_states).uniform_(1.0 - self.jitter_noise, ...

[View in documentation](modular_mixtral.py_docs.md)

### `expert_attention_mask`

Occurrences: 3

Context: ...s as 0 with the same shape of expert_mask         expert_attention_mask = (             attention_mask[None, :, :, None, ...

[View in documentation](modular_mixtral.py_docs.md)

### `expert_hit`

Occurrences: 2

Context: ...t_mask = expert_mask.permute(2, 1, 0)             expert_hit = torch.greater(expert_mask.sum(dim=(-1, -2)), 0)...

[View in documentation](modular_mixtral.py_docs.md)

### `expert_idx`

Occurrences: 8

Context: ...mask.sum(dim=(-1, -2)), 0).nonzero()          for expert_idx in expert_hit:             expert_idx = expert_id...

[View in documentation](modular_mixtral.py_docs.md)

### `expert_mask`

Occurrences: 9

Context: ...= torch.topk(routing_weights, top_k, dim=-1)      expert_mask = torch.nn.functional.one_hot(selected_experts, n...

[View in documentation](modular_mixtral.py_docs.md)

### `final_hidden_states`

Occurrences: 4

Context: ...hts: torch.Tensor,     ) -> torch.Tensor:         final_hidden_states = torch.zeros_like(hidden_states)         num_exp...

[View in documentation](modular_mixtral.py_docs.md)

### `forward`

Occurrences: 7

Context: ...ptional*):             The attention_mask used in forward function             shape [batch_size X sequence...

[View in documentation](modular_mixtral.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...rCausalLM          >>> model = MixtralForCausalLM.from_pretrained("mistralai/Mixtral-8x7B-v0.1")         >>> tokeni...

[View in documentation](modular_mixtral.py_docs.md)

### `gate_logits`

Occurrences: 7

Context: ...ger(__name__)   def load_balancing_loss_func(     gate_logits: Union[torch.Tensor, tuple[torch.Tensor], None], ...

[View in documentation](modular_mixtral.py_docs.md)

### `gate_up_proj`

Occurrences: 3

Context: ...diate_dim = config.intermediate_size         self.gate_up_proj = nn.Parameter(torch.empty(self.num_experts, 2 * ...

[View in documentation](modular_mixtral.py_docs.md)

### `generate_ids`

Occurrences: 2

Context: ...tensors="pt")          >>> # Generate         >>> generate_ids = model.generate(inputs.input_ids, max_length=30)...

[View in documentation](modular_mixtral.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...n_mixtral import MixtralConfig   logger = logging.get_logger(__name__)   def load_balancing_loss_func(     gat...

[View in documentation](modular_mixtral.py_docs.md)

### `get_seq_length`

Occurrences: 1

Context: ...e:             past_seen_tokens = past_key_values.get_seq_length() if past_key_values is not None else 0          ...

[View in documentation](modular_mixtral.py_docs.md)

### `hidden_act`

Occurrences: 1

Context: ...mediate_dim))         self.act_fn = ACT2FN[config.hidden_act]      def forward(         self,         hidden_s...

[View in documentation](modular_mixtral.py_docs.md)

### `hidden_dim`

Occurrences: 8

Context: ...m_experts = config.num_local_experts         self.hidden_dim = config.hidden_size         self.intermediate_di...

[View in documentation](modular_mixtral.py_docs.md)

### `hidden_size`

Occurrences: 6

Context: ...um_local_experts         self.hidden_dim = config.hidden_size         self.intermediate_dim = config.intermedia...

[View in documentation](modular_mixtral.py_docs.md)

### `hidden_states`

Occurrences: 49

Context: ...dden_act]      def forward(         self,         hidden_states: torch.Tensor,         top_k_index: torch.Tensor,...

[View in documentation](modular_mixtral.py_docs.md)

### `index_add_`

Occurrences: 1

Context: ...expert_idx, None]             final_hidden_states.index_add_(0, token_idx, current_hidden_states.to(final_hidd...

[View in documentation](modular_mixtral.py_docs.md)

### `initialization`

Occurrences: 1

Context: ...tional as F from torch import nn  from ... import initialization as init from ...activations import ACT2FN from .....

[View in documentation](modular_mixtral.py_docs.md)

### `initializer_range`

Occurrences: 1

Context: ...t_weights(self, module)         std = self.config.initializer_range         if isinstance(module, MixtralExperts):   ...

[View in documentation](modular_mixtral.py_docs.md)

### `input_embeds`

Occurrences: 1

Context: ...tion(             config=self.config,             input_embeds=inputs_embeds,             attention_mask=attenti...

[View in documentation](modular_mixtral.py_docs.md)

### `input_ids`

Occurrences: 9

Context: ...ralModel):     def forward(         self,         input_ids: Optional[torch.LongTensor] = None,         atten...

[View in documentation](modular_mixtral.py_docs.md)

### `input_layernorm`

Occurrences: 2

Context: ....mlp = MixtralSparseMoeBlock(config)         self.input_layernorm = MixtralRMSNorm(config.hidden_size, eps=config.r...

[View in documentation](modular_mixtral.py_docs.md)

### `inputs_embeds`

Occurrences: 12

Context: ... past_key_values: Optional[Cache] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,         use_...

[View in documentation](modular_mixtral.py_docs.md)

### `intermediate_dim`

Occurrences: 3

Context: ...self.hidden_dim = config.hidden_size         self.intermediate_dim = config.intermediate_size         self.gate_up_p...

[View in documentation](modular_mixtral.py_docs.md)

### `intermediate_size`

Occurrences: 1

Context: ...idden_size         self.intermediate_dim = config.intermediate_size         self.gate_up_proj = nn.Parameter(torch.em...

[View in documentation](modular_mixtral.py_docs.md)

### `jitter_noise`

Occurrences: 4

Context: ...f.top_k = config.num_experts_per_tok         self.jitter_noise = config.router_jitter_noise         self.gate = ...

[View in documentation](modular_mixtral.py_docs.md)

### `last_hidden_state`

Occurrences: 2

Context: ...stral is the output type, we need MoE             last_hidden_state=hidden_states,             past_key_values=past_k...

[View in documentation](modular_mixtral.py_docs.md)

### `layer_gate`

Occurrences: 2

Context: ...ice         concatenated_gate_logits = torch.cat([layer_gate.to(compute_device) for layer_gate in gate_logits]...

[View in documentation](modular_mixtral.py_docs.md)

### `layer_idx`

Occurrences: 2

Context: ...r):     def __init__(self, config: MixtralConfig, layer_idx: int):         super().__init__()         self.hi...

[View in documentation](modular_mixtral.py_docs.md)

### `layer_state`

Occurrences: 1

Context: ...     # decoder outputs consists of (dec_features, layer_state, dec_hidden, dec_attn)         outputs: MoeModelO...

[View in documentation](modular_mixtral.py_docs.md)

### `lm_head`

Occurrences: 2

Context: ...M(MistralForCausalLM):     _tied_weights_keys = {"lm_head.weight": "model.embed_tokens.weight"}      def __...

[View in documentation](modular_mixtral.py_docs.md)

### `load_balancing_loss_func`

Occurrences: 2

Context: ...fig   logger = logging.get_logger(__name__)   def load_balancing_loss_func(     gate_logits: Union[torch.Tensor, tuple[torch...

[View in documentation](modular_mixtral.py_docs.md)

### `logits_to_keep`

Occurrences: 4

Context: ...ition: Optional[torch.LongTensor] = None,         logits_to_keep: Union[int, torch.Tensor] = 0,         **kwargs: ...

[View in documentation](modular_mixtral.py_docs.md)

### `loss_function`

Occurrences: 1

Context: ...   if labels is not None:             loss = self.loss_function(logits, labels, self.vocab_size, **kwargs)       ...

[View in documentation](modular_mixtral.py_docs.md)

### `mask_function`

Occurrences: 2

Context: ...sition_ids = cache_position.unsqueeze(0)          mask_function = create_causal_mask if self.config.sliding_windo...

[View in documentation](modular_mixtral.py_docs.md)

### `masking_utils`

Occurrences: 1

Context: ......cache_utils import Cache, DynamicCache from ...masking_utils import create_causal_mask, create_sliding_window_...

[View in documentation](modular_mixtral.py_docs.md)

### `max_length`

Occurrences: 1

Context: ...> generate_ids = model.generate(inputs.input_ids, max_length=30)         >>> tokenizer.batch_decode(generate_i...

[View in documentation](modular_mixtral.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...l_mask, create_sliding_window_causal_mask from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modular_mixtral.py_docs.md)

### `modeling_mistral`

Occurrences: 1

Context: ...tils.generic import OutputRecorder from ..mistral.modeling_mistral import (     MistralAttention,     MistralForCaus...

[View in documentation](modular_mixtral.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import MoeCausalLMOutputWithPast, MoeModelOutputW...

[View in documentation](modular_mixtral.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...lLMOutputWithPast, MoeModelOutputWithPast from ...modeling_utils import PreTrainedModel from ...processing_utils i...

[View in documentation](modular_mixtral.py_docs.md)

### `no_grad`

Occurrences: 2

Context: ...perts = top_k_weights.shape[1]         with torch.no_grad():             expert_mask = torch.nn.functional....

[View in documentation](modular_mixtral.py_docs.md)

### `num_classes`

Occurrences: 1

Context: ...t_mask = torch.nn.functional.one_hot(top_k_index, num_classes=num_experts + 1)             expert_mask = expert...

[View in documentation](modular_mixtral.py_docs.md)

### `num_experts`

Occurrences: 20

Context: ...ion[torch.Tensor, tuple[torch.Tensor], None],     num_experts: Optional[int] = None,     top_k=2,     attention...

[View in documentation](modular_mixtral.py_docs.md)

### `num_experts_per_tok`

Occurrences: 5

Context: ...   super().__init__()         self.top_k = config.num_experts_per_tok         self.num_experts = config.num_local_exper...

[View in documentation](modular_mixtral.py_docs.md)

### `num_hidden_layers`

Occurrences: 5

Context: ...rom the `gate`, should be a tuple of model.config.num_hidden_layers tensors of             shape [batch_size X sequen...

[View in documentation](modular_mixtral.py_docs.md)

### `num_local_experts`

Occurrences: 3

Context: ...er().__init__()         self.num_experts = config.num_local_experts         self.hidden_dim = config.hidden_size     ...

[View in documentation](modular_mixtral.py_docs.md)

### `one_hot`

Occurrences: 2

Context: ...k, dim=-1)      expert_mask = torch.nn.functional.one_hot(selected_experts, num_experts)      if attention_...

[View in documentation](modular_mixtral.py_docs.md)

### `output_router_logits`

Occurrences: 8

Context: ...        use_cache: Optional[bool] = None,         output_router_logits: Optional[bool] = None,         cache_position: O...

[View in documentation](modular_mixtral.py_docs.md)

### `overall_loss`

Occurrences: 2

Context: ...r_per_expert_attention_mask, dim=0         )      overall_loss = torch.sum(tokens_per_expert * router_prob_per_e...

[View in documentation](modular_mixtral.py_docs.md)

### `past_key_values`

Occurrences: 19

Context: ...n_ids: Optional[torch.LongTensor] = None,         past_key_values: Optional[Cache] = None,         cache_position: ...

[View in documentation](modular_mixtral.py_docs.md)

### `past_seen_tokens`

Occurrences: 3

Context: ...)          if cache_position is None:             past_seen_tokens = past_key_values.get_seq_length() if past_key_va...

[View in documentation](modular_mixtral.py_docs.md)

### `position_embeddings`

Occurrences: 6

Context: ...elf,         hidden_states: torch.Tensor,         position_embeddings: Optional[tuple[torch.Tensor, torch.Tensor]] = No...

[View in documentation](modular_mixtral.py_docs.md)

### `position_ids`

Occurrences: 15

Context: ...tion_mask: Optional[torch.Tensor] = None,         position_ids: Optional[torch.LongTensor] = None,         past_...

[View in documentation](modular_mixtral.py_docs.md)

### `post_attention_layernorm`

Occurrences: 2

Context: ...idden_size, eps=config.rms_norm_eps)         self.post_attention_layernorm = MixtralRMSNorm(config.hidden_size, eps=config.r...

[View in documentation](modular_mixtral.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ... ...modeling_utils import PreTrainedModel from ...processing_utils import Unpack from ...utils import TransformersKw...

[View in documentation](modular_mixtral.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...lk to me?"         >>> inputs = tokenizer(prompt, return_tensors="pt")          >>> # Generate         >>> generat...

[View in documentation](modular_mixtral.py_docs.md)

### `rms_norm_eps`

Occurrences: 2

Context: ...m = MixtralRMSNorm(config.hidden_size, eps=config.rms_norm_eps)         self.post_attention_layernorm = MixtralR...

[View in documentation](modular_mixtral.py_docs.md)

### `rotary_emb`

Occurrences: 1

Context: ... inputs_embeds         position_embeddings = self.rotary_emb(hidden_states, position_ids=position_ids)        ...

[View in documentation](modular_mixtral.py_docs.md)

### `router_aux_loss_coef`

Occurrences: 3

Context: ...   self.model = MixtralModel(config)         self.router_aux_loss_coef = config.router_aux_loss_coef         self.num_ex...

[View in documentation](modular_mixtral.py_docs.md)

### `router_indices`

Occurrences: 3

Context: ...logits.float(), dim=-1)         router_top_value, router_indices = torch.topk(router_logits, self.top_k, dim=-1)  ...

[View in documentation](modular_mixtral.py_docs.md)

### `router_jitter_noise`

Occurrences: 1

Context: ...xperts_per_tok         self.jitter_noise = config.router_jitter_noise         self.gate = MixtralTopKRouter(config)    ...

[View in documentation](modular_mixtral.py_docs.md)

### `router_logits`

Occurrences: 9

Context: ...idden_states.reshape(-1, self.hidden_dim)         router_logits = F.linear(hidden_states, self.weight)  # (seq_le...

[View in documentation](modular_mixtral.py_docs.md)

### `router_per_expert_attention_mask`

Occurrences: 3

Context: ... with the same shape of tokens_per_expert         router_per_expert_attention_mask = (             attention_mask[None, :, :, None] ...

[View in documentation](modular_mixtral.py_docs.md)

### `router_prob_per_expert`

Occurrences: 3

Context: ...e probability of routing to these experts         router_prob_per_expert = torch.mean(routing_weights, dim=0)     else:   ...

[View in documentation](modular_mixtral.py_docs.md)

### `router_scores`

Occurrences: 2

Context: ...outer_top_value.sum(dim=-1, keepdim=True)         router_scores = torch.zeros_like(router_logits).scatter_(1, rou...

[View in documentation](modular_mixtral.py_docs.md)

### `router_top_value`

Occurrences: 4

Context: ...al.softmax(router_logits.float(), dim=-1)         router_top_value, router_indices = torch.topk(router_logits, self....

[View in documentation](modular_mixtral.py_docs.md)

### `routing_weights`

Occurrences: 4

Context: ...vice) for layer_gate in gate_logits], dim=0)      routing_weights = torch.nn.functional.softmax(concatenated_gate_l...

[View in documentation](modular_mixtral.py_docs.md)

### `selected_experts`

Occurrences: 2

Context: ...softmax(concatenated_gate_logits, dim=-1)      _, selected_experts = torch.topk(routing_weights, top_k, dim=-1)     ...

[View in documentation](modular_mixtral.py_docs.md)

### `self_attn`

Occurrences: 2

Context: ...lf.hidden_size = config.hidden_size          self.self_attn = MixtralAttention(config, layer_idx)          se...

[View in documentation](modular_mixtral.py_docs.md)

### `seq_len`

Occurrences: 2

Context: ...logits = F.linear(hidden_states, self.weight)  # (seq_len, num_experts)         router_logits = torch.nn.fu...

[View in documentation](modular_mixtral.py_docs.md)

### `sequence_length`

Occurrences: 9

Context: ...layers tensors of             shape [batch_size X sequence_length, num_experts].         num_experts:             N...

[View in documentation](modular_mixtral.py_docs.md)

### `skip_special_tokens`

Occurrences: 1

Context: ...         >>> tokenizer.batch_decode(generate_ids, skip_special_tokens=True, clean_up_tokenization_spaces=False)[0]     ...

[View in documentation](modular_mixtral.py_docs.md)

### `slice_indices`

Occurrences: 2

Context: ...to float if we are not computing the loss         slice_indices = slice(-logits_to_keep, None) if isinstance(logi...

[View in documentation](modular_mixtral.py_docs.md)

### `sliding_window`

Occurrences: 1

Context: ...mask_function = create_causal_mask if self.config.sliding_window is None else create_sliding_window_causal_mask   ...

[View in documentation](modular_mixtral.py_docs.md)

### `token_idx`

Occurrences: 4

Context: ..._experts:                 continue             _, token_idx = torch.where(expert_mask[expert_idx])           ...

[View in documentation](modular_mixtral.py_docs.md)

### `tokens_per_expert`

Occurrences: 4

Context: ...rcentage of tokens routed to each experts         tokens_per_expert = torch.mean(expert_mask.float(), dim=0)         ...

[View in documentation](modular_mixtral.py_docs.md)

### `top_k`

Occurrences: 9

Context: ...None],     num_experts: Optional[int] = None,     top_k=2,     attention_mask: Optional[torch.Tensor] = N...

[View in documentation](modular_mixtral.py_docs.md)

### `top_k_index`

Occurrences: 4

Context: ...elf,         hidden_states: torch.Tensor,         top_k_index: torch.Tensor,         top_k_weights: torch.Tenso...

[View in documentation](modular_mixtral.py_docs.md)

### `top_k_weights`

Occurrences: 5

Context: ...ensor,         top_k_index: torch.Tensor,         top_k_weights: torch.Tensor,     ) -> torch.Tensor:         fin...

[View in documentation](modular_mixtral.py_docs.md)

### `torch`

Occurrences: 62

Context: ...l."""  from typing import Optional, Union  import torch import torch.nn.functional as F from torch import...

[View in documentation](modular_mixtral.py_docs.md)

### `torch.nn.functional`

Occurrences: 5

Context: ...yping import Optional, Union  import torch import torch.nn.functional as F from torch import nn  from ... import initia...

[View in documentation](modular_mixtral.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...     Example:          ```python         >>> from transformers import AutoTokenizer, MixtralForCausalLM         ...

[View in documentation](modular_mixtral.py_docs.md)

### `typing`

Occurrences: 1

Context: ...r the License. """PyTorch Mixtral model."""  from typing import Optional, Union  import torch import torch...

[View in documentation](modular_mixtral.py_docs.md)

### `use_cache`

Occurrences: 7

Context: ...beds: Optional[torch.FloatTensor] = None,         use_cache: Optional[bool] = None,         cache_position: O...

[View in documentation](modular_mixtral.py_docs.md)

### `vocab_size`

Occurrences: 3

Context: ... should either be in `[0, ...,             config.vocab_size]` or -100 (see `input_ids` docstring). Tokens wit...

[View in documentation](modular_mixtral.py_docs.md)

### `zeros_like`

Occurrences: 2

Context: ...torch.Tensor:         final_hidden_states = torch.zeros_like(hidden_states)         num_experts = top_k_weight...

[View in documentation](modular_mixtral.py_docs.md)

