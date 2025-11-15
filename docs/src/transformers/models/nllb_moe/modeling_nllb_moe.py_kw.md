# Keywords: modeling_nllb_moe.py

**File**: `src/transformers/models/nllb_moe/modeling_nllb_moe.py`
**Keywords extracted**: 291

---

## Keyword Index

### `ACT2FN`

Occurrences: 3

Context: ...port CrossEntropyLoss  from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache, E...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `ALL_ATTENTION_FUNCTIONS`

Occurrences: 2

Context: ...Seq2SeqMoEOutput, ) from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import ...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `BaseModelOutputWithPastAndCrossAttentions`

Occurrences: 2

Context: ...intingLayer from ...modeling_outputs import (     BaseModelOutputWithPastAndCrossAttentions,     MoEModelOutput,     MoEModelOutputWithPastAn...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `Cache`

Occurrences: 6

Context: ...ivations import ACT2FN from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache from ...genera...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `Callable`

Occurrences: 2

Context: ...License.  import math from collections.abc import Callable from typing import Optional, Union  import torch ...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `CrossEntropyLoss`

Occurrences: 2

Context: ... torch import torch.nn as nn from torch.nn import CrossEntropyLoss  from ...activations import ACT2FN from ...cache_...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `DynamicCache`

Occurrences: 3

Context: ...s import ACT2FN from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache from ...generation import Ge...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `EncoderDecoderCache`

Occurrences: 4

Context: ...N from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache from ...generation import GenerationMixin from .....

[View in documentation](modeling_nllb_moe.py_docs.md)

### `FlashAttentionKwargs`

Occurrences: 2

Context: ...ask from ...modeling_flash_attention_utils import FlashAttentionKwargs from ...modeling_layers import GradientCheckpoint...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `FloatTensor`

Occurrences: 6

Context: ...      encoder_outputs: Optional[tuple[tuple[torch.FloatTensor]]] = None,         past_key_values: Optional[Cach...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `GenerationMixin`

Occurrences: 2

Context: ...he, EncoderDecoderCache from ...generation import GenerationMixin from ...integrations.deepspeed import is_deepspee...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 3

Context: ...ashAttentionKwargs from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import (     BaseModelOu...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...coding=utf-8 # Copyright 2023 NllbMoe Authors and HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `LayerDrop`

Occurrences: 2

Context: ...r encoder_layer in self.layers:             # add LayerDrop (see https://huggingface.co/papers/1909.11556 for...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `LayerNorm`

Occurrences: 7

Context: ...g.dropout)         self.self_attn_layer_norm = nn.LayerNorm(self.embed_dim)         if not self.is_sparse:   ...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `LongTensor`

Occurrences: 9

Context: ...rch.float32,         padding_mask: Optional[torch.LongTensor] = None,     ) -> tuple:         """         Comp...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `ModuleDict`

Occurrences: 1

Context: ...   return hidden_states   class NllbMoeExperts(nn.ModuleDict):     def __init__(self, config: NllbMoeConfig, f...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `ModuleList`

Occurrences: 2

Context: ...nfig.encoder_sparse_step         self.layers = nn.ModuleList()         for i in range(config.encoder_layers): ...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `NllbMoe`

Occurrences: 3

Context: ...# coding=utf-8 # Copyright 2023 NllbMoe Authors and HuggingFace Inc. team. # # Licensed u...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `NllbMoeAttention`

Occurrences: 7

Context: ...s()      return attn_output, attn_weights   class NllbMoeAttention(nn.Module):     """Multi-headed attention from 'A...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `NllbMoeConfig`

Occurrences: 14

Context: ..._model_inputs from .configuration_nllb_moe import NllbMoeConfig   logger = logging.get_logger(__name__)   class N...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `NllbMoeDecoder`

Occurrences: 2

Context: ...tput(last_hidden_state=last_hidden_state)   class NllbMoeDecoder(NllbMoePreTrainedModel):     """     Transformer ...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `NllbMoeDecoderLayer`

Occurrences: 5

Context: ...clamp_value)         return hidden_states   class NllbMoeDecoderLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `NllbMoeDenseActDense`

Occurrences: 4

Context: ...n top_1_mask, router_probs, router_logits   class NllbMoeDenseActDense(nn.Module):     def __init__(self, config: NllbMo...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `NllbMoeEncoder`

Occurrences: 2

Context: ...a = False     _supports_flex_attn = False   class NllbMoeEncoder(NllbMoePreTrainedModel):     _can_record_outputs ...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `NllbMoeEncoderLayer`

Occurrences: 4

Context: ...         return attn_output, attn_weights   class NllbMoeEncoderLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `NllbMoeExperts`

Occurrences: 2

Context: ...dden_states)         return hidden_states   class NllbMoeExperts(nn.ModuleDict):     def __init__(self, config: Nl...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `NllbMoeForConditionalGeneration`

Occurrences: 2

Context: ...d. Can be used for summarization.     """ ) class NllbMoeForConditionalGeneration(NllbMoePreTrainedModel, GenerationMixin):     bas...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `NllbMoeModel`

Occurrences: 3

Context: ...past_key_values         )   @auto_docstring class NllbMoeModel(NllbMoePreTrainedModel):     _tied_weights_keys =...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `NllbMoePreTrainedModel`

Occurrences: 6

Context: ...     return hidden_states   @auto_docstring class NllbMoePreTrainedModel(PreTrainedModel):     config: NllbMoeConfig     b...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `NllbMoeScaledWordEmbedding`

Occurrences: 4

Context: ...g   logger = logging.get_logger(__name__)   class NllbMoeScaledWordEmbedding(nn.Embedding):     """     This module overrides ...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `NllbMoeSinusoidalPositionalEmbedding`

Occurrences: 3

Context: ...dalPositionalEmbedding with M2M100->NllbMoe class NllbMoeSinusoidalPositionalEmbedding(nn.Module):     """This module produces sinusoida...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `NllbMoeSparseMLP`

Occurrences: 4

Context: ...type))         return final_hidden_states   class NllbMoeSparseMLP(nn.Module):     r"""     Implementation of the NL...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `NllbMoeTop2Router`

Occurrences: 5

Context: ... incremental_indices.long() + padding_idx   class NllbMoeTop2Router(nn.Module):     """     Router using tokens choos...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `Optional`

Occurrences: 63

Context: ...ollections.abc import Callable from typing import Optional, Union  import torch import torch.nn as nn from t...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `OutputRecorder`

Occurrences: 5

Context: ...o_docstring, logging from ...utils.generic import OutputRecorder, can_return_tuple, check_model_inputs from .confi...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ......modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...ut...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `RobertaEmbeddings`

Occurrences: 1

Context: ...from transformers.models.roberta.modeling_roberta.RobertaEmbeddings.create_position_ids_from_input_ids     def create...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `TransformersKwargs`

Occurrences: 8

Context: ...ocessing_utils import Unpack from ...utils import TransformersKwargs, auto_docstring, logging from ...utils.generic im...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `Unpack`

Occurrences: 9

Context: ..., PreTrainedModel from ...processing_utils import Unpack from ...utils import TransformersKwargs, auto_doc...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...* num_heads) != self.embed_dim:             raise ValueError(                 f"embed_dim must be divisible by...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `__init__`

Occurrences: 26

Context: ...ltiplying with embeddings scale.     """      def __init__(self, num_embeddings: int, embedding_dim: int, pa...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `_cast_classifier`

Occurrences: 2

Context: ... config.moe_eval_capacity_token_fraction      def _cast_classifier(self):         r"""         `bitsandbytes` `Linea...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `activation_dropout`

Occurrences: 3

Context: ...d_model)         self.dropout = nn.Dropout(config.activation_dropout)         self.act = ACT2FN[config.activation_func...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `activation_fn`

Occurrences: 1

Context: ...       self.dropout = config.dropout         self.activation_fn = ACT2FN[config.activation_function]         self...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `activation_function`

Occurrences: 2

Context: ...ivation_dropout)         self.act = ACT2FN[config.activation_function]      def forward(self, hidden_states: torch.Tens...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `attention_dropout`

Occurrences: 3

Context: ...coder_attention_heads,             dropout=config.attention_dropout,             config=config,             layer_idx...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `attention_interface`

Occurrences: 3

Context: ...values.is_updated[self.layer_idx] = True          attention_interface: Callable = eager_attention_forward         if se...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `attention_mask`

Occurrences: 45

Context: ...  key: torch.Tensor,     value: torch.Tensor,     attention_mask: Optional[torch.Tensor],     scaling: Optional[fl...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `attn_dropout`

Occurrences: 5

Context: ...      layer_idx=layer_idx,         )         self.attn_dropout = nn.Dropout(config.dropout)         self.self_at...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `attn_output`

Occurrences: 10

Context: ...eights, p=dropout, training=module.training)      attn_output = torch.matmul(attn_weights, value)     attn_outp...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `attn_weights`

Occurrences: 11

Context: ...y" and "key" to get the raw attention scores.     attn_weights = torch.matmul(query, key.transpose(2, 3)) * scal...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `auto_docstring`

Occurrences: 8

Context: ...t Unpack from ...utils import TransformersKwargs, auto_docstring, logging from ...utils.generic import OutputRecor...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `aux_loss`

Occurrences: 2

Context: ...er_logits and labels is not None:                 aux_loss = self.router_aux_loss_coef * (encoder_aux_loss +...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `base_model_prefix`

Occurrences: 2

Context: ...l(PreTrainedModel):     config: NllbMoeConfig     base_model_prefix = "model"     supports_gradient_checkpointing = T...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `batch_prioritized_routing`

Occurrences: 3

Context: ...ormalize_router_prob_before_dropping         self.batch_prioritized_routing = config.batch_prioritized_routing         self.m...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `batch_size`

Occurrences: 15

Context: ... hidden_states (`torch.Tensor`):                 (batch_size, sequence_length, hidden_dim) from which router p...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `cache`

Occurrences: 2

Context: ... can subsequently re-use all key/value_layer from cache                     curr_past_key_values = past_k...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `cache_position`

Occurrences: 23

Context: ...tion_mask: Optional[torch.Tensor] = None,         cache_position: Optional[torch.Tensor] = None,         **kwargs:...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `cache_utils`

Occurrences: 1

Context: ...pyLoss  from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache f...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `can_return_tuple`

Occurrences: 3

Context: ...ging from ...utils.generic import OutputRecorder, can_return_tuple, check_model_inputs from .configuration_nllb_moe ...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `check_model_inputs`

Occurrences: 3

Context: ....generic import OutputRecorder, can_return_tuple, check_model_inputs from .configuration_nllb_moe import NllbMoeConfig...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `clamp_value`

Occurrences: 6

Context: ...isnan(hidden_states).any()         ):             clamp_value = torch.finfo(hidden_states.dtype).max - 1000    ...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ... limitations under the License.  import math from collections.abc import Callable from typing import Optional, Unio...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `combine_weights`

Occurrences: 1

Context: ...sk, top_2_mask             )          # Calculate combine_weights and dispatch_mask         gates1 = top_1_max_prob...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `compute_device`

Occurrences: 4

Context: ...0      if isinstance(gate_logits, tuple):         compute_device = gate_logits[0].device         concatenated_gate...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `concatenated_gate_logits`

Occurrences: 3

Context: ...   compute_device = gate_logits[0].device         concatenated_gate_logits = torch.cat([layer_gate.to(compute_device) for la...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `configuration_nllb_moe`

Occurrences: 1

Context: ...order, can_return_tuple, check_model_inputs from .configuration_nllb_moe import NllbMoeConfig   logger = logging.get_logge...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `create_bidirectional_mask`

Occurrences: 3

Context: ..._fsdp_managed_module from ...masking_utils import create_bidirectional_mask, create_causal_mask from ...modeling_flash_attent...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `create_causal_mask`

Occurrences: 2

Context: .....masking_utils import create_bidirectional_mask, create_causal_mask from ...modeling_flash_attention_utils import Fla...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `create_position_ids_from_input_ids`

Occurrences: 3

Context: ...ns remain padded.             position_ids = self.create_position_ids_from_input_ids(                 input_ids, self.padding_idx, pas...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `create_position_ids_from_inputs_embeds`

Occurrences: 2

Context: ...mbeds.size()[:-1]             position_ids = self.create_position_ids_from_inputs_embeds(                 inputs_embeds, past_key_values_l...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `cross_attention`

Occurrences: 3

Context: ..._norm = nn.LayerNorm(self.embed_dim)         self.cross_attention = NllbMoeAttention(             self.embed_dim,  ...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `cross_attention_cache`

Occurrences: 1

Context: ...           curr_past_key_values = past_key_values.cross_attention_cache                 else:                     curr_pa...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `cross_attention_layer_norm`

Occurrences: 2

Context: ...      layer_idx=layer_idx,         )         self.cross_attention_layer_norm = nn.LayerNorm(self.embed_dim)         if not sel...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `cross_attentions`

Occurrences: 6

Context: ...not None and is_updated:             # reuse k,v, cross_attentions             key_states = curr_past_key_values.lay...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `curr_past_key_values`

Occurrences: 6

Context: ...ll key/value_layer from cache                     curr_past_key_values = past_key_values.cross_attention_cache          ...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `current_hidden_states`

Occurrences: 5

Context: ....reshape(-1, hidden_states.shape[-1])             current_hidden_states = self[f"expert_{expert_idx[0]}"](current_state) ...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `current_state`

Occurrences: 2

Context: ...e(expert_mask[expert_idx].squeeze(0))             current_state = hidden_states[None, top_x].reshape(-1, hidden_s...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `current_states`

Occurrences: 3

Context: ...  curr_past_key_values = past_key_values          current_states = key_value_states if is_cross_attention else hid...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `custom_intro`

Occurrences: 1

Context: ...  return shifted_input_ids   @auto_docstring(     custom_intro="""     The NllbMoe Model with a language modelin...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `d_model`

Occurrences: 15

Context: ...().__init__()         self.fc1 = nn.Linear(config.d_model, ffn_dim)         self.fc2 = nn.Linear(ffn_dim, c...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `dec_attn`

Occurrences: 1

Context: ...ts of (dec_features, past_key_values, dec_hidden, dec_attn)         decoder_outputs = self.decoder(         ...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `dec_features`

Occurrences: 1

Context: ...        )          # decoder outputs consists of (dec_features, past_key_values, dec_hidden, dec_attn)         d...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `dec_hidden`

Occurrences: 1

Context: ...tputs consists of (dec_features, past_key_values, dec_hidden, dec_attn)         decoder_outputs = self.decoder...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `decoder_attention_heads`

Occurrences: 2

Context: ..._dim=self.embed_dim,             num_heads=config.decoder_attention_heads,             dropout=config.attention_dropout,   ...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `decoder_attention_mask`

Occurrences: 6

Context: ...t_ids: Optional[torch.LongTensor] = None,         decoder_attention_mask: Optional[torch.LongTensor] = None,         encod...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `decoder_attentions`

Occurrences: 3

Context: ...ttentions=encoder_outputs.attentions,             decoder_attentions=decoder_outputs.attentions,             encoder_r...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `decoder_aux_loss`

Occurrences: 5

Context: ...ss = None         encoder_aux_loss = None         decoder_aux_loss = None          if labels is not None:           ...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `decoder_ffn_dim`

Occurrences: 2

Context: ...ffn = NllbMoeDenseActDense(config, ffn_dim=config.decoder_ffn_dim)         else:             self.ffn = NllbMoeSpar...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `decoder_hidden_states`

Occurrences: 3

Context: ...states=encoder_outputs.hidden_states,             decoder_hidden_states=decoder_outputs.hidden_states,             encode...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `decoder_input_ids`

Occurrences: 7

Context: ...tion_mask: Optional[torch.Tensor] = None,         decoder_input_ids: Optional[torch.LongTensor] = None,         decod...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `decoder_inputs_embeds`

Occurrences: 5

Context: ...beds: Optional[torch.FloatTensor] = None,         decoder_inputs_embeds: Optional[torch.FloatTensor] = None,         use_...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `decoder_layer`

Occurrences: 2

Context: ...or is_fsdp_managed_module(self)          for idx, decoder_layer in enumerate(self.layers):             # add Laye...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `decoder_layerdrop`

Occurrences: 1

Context: ... = config.dropout         self.layerdrop = config.decoder_layerdrop         self.padding_idx = config.pad_token_id   ...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `decoder_layers`

Occurrences: 2

Context: ..."""     Transformer decoder consisting of *config.decoder_layers* layers. Each layer is a [`NllbMoeDecoderLayer`] ...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `decoder_outputs`

Occurrences: 7

Context: ...s, past_key_values, dec_hidden, dec_attn)         decoder_outputs = self.decoder(             input_ids=decoder_inp...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `decoder_router_logits`

Occurrences: 6

Context: ...logits=encoder_outputs.router_logits,             decoder_router_logits=decoder_outputs.router_logits,         )   def lo...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `decoder_sparse_step`

Occurrences: 1

Context: ...ding_idx,         )          sparse_step = config.decoder_sparse_step         self.layers = nn.ModuleList()         for...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `decoder_start_token_id`

Occurrences: 3

Context: ...right(input_ids: torch.Tensor, pad_token_id: int, decoder_start_token_id: int):     """     Shift input ids one token to t...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `denom_s`

Occurrences: 3

Context: ... = (router_probs * top_2_mask).sum(dim=1)         denom_s = torch.clamp(top_1_max_probs + top_2_max_probs, ...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `dispatch_mask`

Occurrences: 2

Context: ...    ) -> tuple:         """         Computes the `dispatch_mask` and the `dispatch_weights` for each experts. The...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `dispatch_weights`

Occurrences: 1

Context: ..."""         Computes the `dispatch_mask` and the `dispatch_weights` for each experts. The masks are adapted to the e...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `dropout_probability`

Occurrences: 4

Context: ...co/papers/1909.11556 for description)             dropout_probability = torch.rand([])             if self.training and...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `eager_attention_forward`

Occurrences: 3

Context: ...opied from transformers.models.bert.modeling_bert.eager_attention_forward def eager_attention_forward(     module: nn.Modul...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `emb_weights`

Occurrences: 4

Context: ... int, padding_idx: Optional[int] = None):         emb_weights = self.get_embedding(num_embeddings, embedding_di...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `embed_dim`

Occurrences: 30

Context: ...paper"""      def __init__(         self,         embed_dim: int,         num_heads: int,         dropout: Op...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `embed_pos`

Occurrences: 4

Context: ...ts_embeds = self.embed_tokens(input_ids)          embed_pos = self.embed_positions(input_ids, inputs_embeds) ...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `embed_positions`

Occurrences: 4

Context: ..., embed_scale=embed_scale         )          self.embed_positions = NllbMoeSinusoidalPositionalEmbedding(          ...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `embed_scale`

Occurrences: 13

Context: ...dings: int, embedding_dim: int, padding_idx: int, embed_scale: Optional[float] = 1.0):         super().__init__...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `embed_tokens`

Occurrences: 9

Context: ... if config.scale_embedding else 1.0          self.embed_tokens = NllbMoeScaledWordEmbedding(             config....

[View in documentation](modeling_nllb_moe.py_docs.md)

### `embedding_dim`

Occurrences: 12

Context: ... """      def __init__(self, num_embeddings: int, embedding_dim: int, padding_idx: int, embed_scale: Optional[flo...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `encoder_attention_heads`

Occurrences: 1

Context: ..._dim=self.embed_dim,             num_heads=config.encoder_attention_heads,             dropout=config.attention_dropout,   ...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `encoder_attention_mask`

Occurrences: 8

Context: ...en_states: Optional[torch.Tensor] = None,         encoder_attention_mask: Optional[torch.Tensor] = None,         past_key_...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `encoder_attentions`

Occurrences: 3

Context: ...states=decoder_outputs.hidden_states,             encoder_attentions=encoder_outputs.attentions,             decoder_a...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `encoder_aux_loss`

Occurrences: 5

Context: ....lm_head(outputs[0])          loss = None         encoder_aux_loss = None         decoder_aux_loss = None          i...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `encoder_ffn_dim`

Occurrences: 2

Context: ...ffn = NllbMoeDenseActDense(config, ffn_dim=config.encoder_ffn_dim)         else:             self.ffn = NllbMoeSpar...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `encoder_hidden_states`

Occurrences: 11

Context: ...tion_mask: Optional[torch.Tensor] = None,         encoder_hidden_states: Optional[torch.Tensor] = None,         encoder_a...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `encoder_last_hidden_state`

Occurrences: 3

Context: ...te=decoder_outputs.last_hidden_state,             encoder_last_hidden_state=encoder_outputs.last_hidden_state,             en...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `encoder_layer`

Occurrences: 2

Context: ...ntion_mask=attention_mask,         )          for encoder_layer in self.layers:             # add LayerDrop (see ...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `encoder_layerdrop`

Occurrences: 1

Context: ... = config.dropout         self.layerdrop = config.encoder_layerdrop          embed_dim = config.d_model         self....

[View in documentation](modeling_nllb_moe.py_docs.md)

### `encoder_layers`

Occurrences: 1

Context: ...s = nn.ModuleList()         for i in range(config.encoder_layers):             is_sparse = (i + 1) % sparse_step =...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `encoder_outputs`

Occurrences: 11

Context: ..._mask: Optional[torch.LongTensor] = None,         encoder_outputs: Optional[tuple[tuple[torch.FloatTensor]]] = None...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `encoder_router_logits`

Occurrences: 6

Context: ...ttentions=decoder_outputs.attentions,             encoder_router_logits=encoder_outputs.router_logits,             decode...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `encoder_sparse_step`

Occurrences: 1

Context: ...dding_idx,         )         sparse_step = config.encoder_sparse_step         self.layers = nn.ModuleList()         for...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `expert_attention_mask`

Occurrences: 3

Context: ...s as 0 with the same shape of expert_mask         expert_attention_mask = (             attention_mask[None, :, :, None, ...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `expert_capacity`

Occurrences: 9

Context: ...uted to their choice of expert until the expert's expert_capacity is reached. **There is no guarantee     that each...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `expert_hit`

Occurrences: 2

Context: ...asses=self.num_experts).permute(2, 1, 0)          expert_hit = torch.greater(expert_mask.sum(dim=(-1, -2)), 0)...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `expert_idx`

Occurrences: 3

Context: ..._mask.sum(dim=(-1, -2)), 0).nonzero()         for expert_idx in expert_hit:             idx, top_x = torch.whe...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `expert_mask`

Occurrences: 7

Context: ..._states = torch.zeros_like(hidden_states)         expert_mask = torch.nn.functional.one_hot(router_mask, num_cl...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `fairseq`

Occurrences: 2

Context: ...ymbols         are ignored. This is modified from fairseq's `utils.make_positions`.          Args:         ...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `ff_dropout`

Occurrences: 4

Context: ..._norm = nn.LayerNorm(config.d_model)         self.ff_dropout = nn.Dropout(config.activation_dropout)      def ...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `ff_layer_norm`

Occurrences: 4

Context: ...fig, ffn_dim=config.encoder_ffn_dim)         self.ff_layer_norm = nn.LayerNorm(config.d_model)         self.ff_dr...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `ffn_dim`

Occurrences: 11

Context: ...e):     def __init__(self, config: NllbMoeConfig, ffn_dim: int):         super().__init__()         self.fc...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `final_hidden_states`

Occurrences: 3

Context: ...orch.Tensor, router_probs: torch.Tensor):         final_hidden_states = torch.zeros_like(hidden_states)         expert_...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `forward`

Occurrences: 17

Context: ...     """     This module overrides nn.Embeddings' forward by multiplying with embeddings scale.     """    ...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `gate_logits`

Occurrences: 7

Context: ...ts,         )   def load_balancing_loss_func(     gate_logits: Union[torch.Tensor, tuple[torch.Tensor], None], ...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `get_decoder`

Occurrences: 2

Context: ...         return self.model.get_encoder()      def get_decoder(self):         return self.model.get_decoder()   ...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `get_default_dtype`

Occurrences: 1

Context: ...[padding_idx, :] = 0          return emb.to(torch.get_default_dtype())      @torch.no_grad()     def forward(        ...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `get_embedding`

Occurrences: 2

Context: ...Optional[int] = None):         emb_weights = self.get_embedding(num_embeddings, embedding_dim, padding_idx)      ...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `get_encoder`

Occurrences: 3

Context: ... self.decoder.embed_tokens = self.shared      def get_encoder(self):         return self.encoder      @auto_doc...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ...inal processing         self.post_init()      def get_input_embeddings(self):         return self.shared      def set_in...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ..._nllb_moe import NllbMoeConfig   logger = logging.get_logger(__name__)   class NllbMoeScaledWordEmbedding(nn.E...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `get_seq_length`

Occurrences: 1

Context: ...         past_key_values_length = past_key_values.get_seq_length() if past_key_values is not None else 0         i...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `gradient_checkpointing`

Occurrences: 2

Context: ..._norm = nn.LayerNorm(config.d_model)         self.gradient_checkpointing = False         self.post_init()      @check_mode...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `half_dim`

Occurrences: 3

Context: ... "Attention Is All You Need".         """         half_dim = embedding_dim // 2         emb = math.log(10000...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `head_dim`

Occurrences: 5

Context: ...heads         self.dropout = dropout         self.head_dim = embed_dim // num_heads         self.config = co...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `hidden_dim`

Occurrences: 4

Context: ...`):                 (batch_size, sequence_length, hidden_dim) from which router probabilities are computed.   ...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `hidden_size`

Occurrences: 1

Context: ...pacity         self.classifier = nn.Linear(config.hidden_size, self.num_experts, bias=config.router_bias)      ...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `hidden_states`

Occurrences: 118

Context: ...n top_1_mask, router_probs      def forward(self, hidden_states: torch.Tensor, padding_mask: Optional[torch.LongT...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `ignore_index`

Occurrences: 1

Context: ...not None:             loss_fct = CrossEntropyLoss(ignore_index=-100)             # todo check in the config if r...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `importance_scores`

Occurrences: 5

Context: ...re important tokens are routed, first             importance_scores = -1 * router_probs.max(dim=1)[0]             sor...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `incremental_indices`

Occurrences: 2

Context: ...   mask = input_ids.ne(padding_idx).int()         incremental_indices = (torch.cumsum(mask, dim=1).type_as(mask) + past...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `index_add_`

Occurrences: 1

Context: ...moe_token_dropout             final_hidden_states.index_add_(0, top_x, current_hidden_states.to(hidden_states....

[View in documentation](modeling_nllb_moe.py_docs.md)

### `index_select`

Occurrences: 1

Context: ...m, self.padding_idx)          return self.weights.index_select(0, position_ids.view(-1)).view(bsz, seq_len, self...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `input_dtype`

Occurrences: 4

Context: ...elf,         router_logits: torch.Tensor,         input_dtype: torch.dtype = torch.float32,         padding_mas...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `input_embeds`

Occurrences: 3

Context: ...mask(             config=self.config,             input_embeds=inputs_embeds,             attention_mask=attenti...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `input_ids`

Occurrences: 25

Context: ....embed_scale = embed_scale      def forward(self, input_ids: torch.Tensor):         return super().forward(in...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `input_shape`

Occurrences: 5

Context: ...        Returns: torch.Tensor         """         input_shape = inputs_embeds.size()[:-1]         sequence_leng...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `inputs_embeds`

Occurrences: 31

Context: ...input_ids: Optional[torch.Tensor] = None,         inputs_embeds: Optional[torch.Tensor] = None,         past_key_...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `is_causal`

Occurrences: 3

Context: ...lse,         bias: Optional[bool] = True,         is_causal: Optional[bool] = False,         config: Optional...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `is_cross_attention`

Occurrences: 7

Context: ...  ) -> tuple[torch.Tensor, torch.Tensor]:         is_cross_attention = key_value_states is not None         bsz, tgt_l...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `is_decoder`

Occurrences: 5

Context: ...,         dropout: Optional[float] = 0.0,         is_decoder: Optional[bool] = False,         bias: Optional[b...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `is_deepspeed_zero3_enabled`

Occurrences: 2

Context: ...rationMixin from ...integrations.deepspeed import is_deepspeed_zero3_enabled from ...integrations.fsdp import is_fsdp_managed_...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `is_fsdp_managed_module`

Occurrences: 2

Context: ...ed_zero3_enabled from ...integrations.fsdp import is_fsdp_managed_module from ...masking_utils import create_bidirectional...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `is_sparse`

Occurrences: 14

Context: ...r):     def __init__(self, config: NllbMoeConfig, is_sparse: bool = False, layer_idx: int = 0):         super...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `is_updated`

Occurrences: 5

Context: ...tes).view(*q_input_shape).transpose(1, 2)         is_updated = False         if past_key_values is not None:  ...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `k_proj`

Occurrences: 2

Context: ...         self.layer_idx = layer_idx          self.k_proj = nn.Linear(embed_dim, embed_dim, bias=bias)     ...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `key_states`

Occurrences: 5

Context: ...        # reuse k,v, cross_attentions             key_states = curr_past_key_values.layers[self.layer_idx].key...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `key_value_states`

Occurrences: 5

Context: ...elf,         hidden_states: torch.Tensor,         key_value_states: Optional[torch.Tensor] = None,         past_key_...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `kv_input_shape`

Occurrences: 3

Context: ...shape = (bsz, tgt_len, -1, self.head_dim)         kv_input_shape = (bsz, src_len, -1, self.head_dim)          quer...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `last_hidden_state`

Occurrences: 8

Context: ...hidden_states, attention_mask, **kwargs)          last_hidden_state = self.layer_norm(hidden_states)         return M...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `last_hidden_states`

Occurrences: 2

Context: ...skip_the_layer:                 continue          last_hidden_states = self.layer_norm(hidden_states)          return ...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `layer_gate`

Occurrences: 2

Context: ...ice         concatenated_gate_logits = torch.cat([layer_gate.to(compute_device) for layer_gate in gate_logits]...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `layer_idx`

Occurrences: 18

Context: ...  config: Optional[NllbMoeConfig] = None,         layer_idx: Optional[int] = None,     ):         super().__i...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `layer_name`

Occurrences: 2

Context: ...   "attentions": OutputRecorder(NllbMoeAttention, layer_name="self_attn", index=1),         "router_logits": O...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `layer_norm`

Occurrences: 4

Context: ...er(config, is_sparse, layer_idx=i))          self.layer_norm = nn.LayerNorm(config.d_model)         self.gradi...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `lm_head`

Occurrences: 3

Context: ...fix = "model"     _tied_weights_keys = {         "lm_head.weight": "model.shared.weight",     }      def __...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `lm_logits`

Occurrences: 4

Context: ...position,             **kwargs,         )         lm_logits = self.lm_head(outputs[0])          loss = None  ...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `load_balancing_loss_func`

Occurrences: 3

Context: ...ts=decoder_outputs.router_logits,         )   def load_balancing_loss_func(     gate_logits: Union[torch.Tensor, tuple[torch...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `loss_fct`

Occurrences: 2

Context: ... None          if labels is not None:             loss_fct = CrossEntropyLoss(ignore_index=-100)            ...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `make_positions`

Occurrences: 1

Context: ...e ignored. This is modified from fairseq's `utils.make_positions`.          Args:             x: torch.Tensor x:  ...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `make_weights`

Occurrences: 3

Context: ...      self.padding_idx = padding_idx         self.make_weights(num_positions + self.offset, embedding_dim, paddi...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `masked_fill`

Occurrences: 1

Context: ...alues         logits_except_top_1 = router_logits.masked_fill(top_1_mask.bool(), float("-inf"))         top_2_e...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `masked_fill_`

Occurrences: 1

Context: ...in labels by `pad_token_id`     shifted_input_ids.masked_fill_(shifted_input_ids == -100, pad_token_id)      ret...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `masking_utils`

Occurrences: 1

Context: ...ations.fsdp import is_fsdp_managed_module from ...masking_utils import create_bidirectional_mask, create_causal_m...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `math`

Occurrences: 7

Context: ...ions and # limitations under the License.  import math from collections.abc import Callable from typing ...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `max_pos`

Occurrences: 3

Context: ... )          # expand embeddings if needed         max_pos = self.padding_idx + 1 + seq_len + past_key_value...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `max_position_embeddings`

Occurrences: 4

Context: ...ken_id         self.max_source_positions = config.max_position_embeddings         embed_scale = math.sqrt(embed_dim) if con...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `max_source_positions`

Occurrences: 1

Context: ...lf.padding_idx = config.pad_token_id         self.max_source_positions = config.max_position_embeddings         embed_sc...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `max_target_positions`

Occurrences: 1

Context: ...lf.padding_idx = config.pad_token_id         self.max_target_positions = config.max_position_embeddings         embed_sc...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `modeling_bert`

Occurrences: 1

Context: ...den_dim)   # Copied from transformers.models.bert.modeling_bert.eager_attention_forward def eager_attention_forwa...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `modeling_flash_attention_utils`

Occurrences: 1

Context: ...te_bidirectional_mask, create_causal_mask from ...modeling_flash_attention_utils import FlashAttentionKwargs from ...modeling_laye...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...tention_utils import FlashAttentionKwargs from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import (     BaseModelOutputWithPastAndCrossAtten...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `modeling_roberta`

Occurrences: 1

Context: ...hod     # Copied from transformers.models.roberta.modeling_roberta.RobertaEmbeddings.create_position_ids_from_input_...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...eqMoEModelOutput,     Seq2SeqMoEOutput, ) from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel f...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `moe_eval_capacity_token_fraction`

Occurrences: 4

Context: ...g = config.batch_prioritized_routing         self.moe_eval_capacity_token_fraction = config.moe_eval_capacity_token_fraction      de...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `moe_token_dropout`

Occurrences: 5

Context: ...llbMoeDenseActDense(config, ffn_dim)         self.moe_token_dropout = config.moe_token_dropout         self.token_dro...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `nb_tokens`

Occurrences: 4

Context: ... the expert         capacity.         """         nb_tokens = router_logits.shape[0]         # Apply Softmax ...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `new_zeros`

Occurrences: 1

Context: ... right.     """     shifted_input_ids = input_ids.new_zeros(input_ids.shape)     shifted_input_ids[:, 1:] = i...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...urn emb.to(torch.get_default_dtype())      @torch.no_grad()     def forward(         self,         input_id...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `non_padding`

Occurrences: 3

Context: ...:, :, -1, :].reshape(-1)[-nb_tokens:]             non_padding = ~padding_mask.bool()             top_1_mask = t...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `normalize_router_prob_before_dropping`

Occurrences: 4

Context: ...policy = config.second_expert_policy         self.normalize_router_prob_before_dropping = config.normalize_router_prob_before_dropping   ...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `normalize_router_probabilities`

Occurrences: 3

Context: ...ssifier = self.classifier.to(self.dtype)      def normalize_router_probabilities(self, router_probs, top_1_mask, top_2_mask):     ...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `num_classes`

Occurrences: 3

Context: ...= torch.nn.functional.one_hot(top_1_expert_index, num_classes=self.num_experts)          if self.second_expert_...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `num_embeddings`

Occurrences: 8

Context: ...embeddings scale.     """      def __init__(self, num_embeddings: int, embedding_dim: int, padding_idx: int, embed...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `num_experts`

Occurrences: 28

Context: ...eConfig):         super().__init__()         self.num_experts = config.num_experts         self.expert_capacity...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `num_heads`

Occurrences: 10

Context: ...__(         self,         embed_dim: int,         num_heads: int,         dropout: Optional[float] = 0.0,    ...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `num_hidden_layers`

Occurrences: 4

Context: ...rom the `gate`, should be a tuple of model.config.num_hidden_layers tensors of             shape [batch_size X sequen...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `num_positions`

Occurrences: 2

Context: ...eddings of any length."""      def __init__(self, num_positions: int, embedding_dim: int, padding_idx: Optional[i...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `nump_experts`

Occurrences: 1

Context: ...ch.Tensor` of shape (batch_size, sequence_length, nump_experts)):                 Tensor of shape (batch_size, s...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `one_hot`

Occurrences: 4

Context: ... dim=-1)         top_1_mask = torch.nn.functional.one_hot(top_1_expert_index, num_classes=self.num_experts)...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `out_proj`

Occurrences: 2

Context: ...ear(embed_dim, embed_dim, bias=bias)         self.out_proj = nn.Linear(embed_dim, embed_dim, bias=bias)     ...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `output_router_logits`

Occurrences: 9

Context: ...        use_cache: Optional[bool] = None,         output_router_logits: Optional[bool] = None,         cache_position: O...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `overall_loss`

Occurrences: 2

Context: ...r_per_expert_attention_mask, dim=0         )      overall_loss = torch.sum(tokens_per_expert * router_prob_per_e...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `pad_token_id`

Occurrences: 9

Context: ... config.d_model         self.padding_idx = config.pad_token_id         self.max_source_positions = config.max_po...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `padding_idx`

Occurrences: 30

Context: ...__(self, num_embeddings: int, embedding_dim: int, padding_idx: int, embed_scale: Optional[float] = 1.0):       ...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `padding_mask`

Occurrences: 10

Context: ...input_dtype: torch.dtype = torch.float32,         padding_mask: Optional[torch.LongTensor] = None,     ) -> tupl...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `past_key_values`

Occurrences: 39

Context: ...ue_states: Optional[torch.Tensor] = None,         past_key_values: Optional[Cache] = None,         attention_mask: ...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `past_key_values_length`

Occurrences: 12

Context: ...ts_embeds: Optional[torch.Tensor] = None,         past_key_values_length: int = 0,     ):         if input_ids is not None...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `position_ids`

Occurrences: 5

Context: ...ids. Any padded tokens remain padded.             position_ids = self.create_position_ids_from_input_ids(       ...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `post_init`

Occurrences: 4

Context: ... self.gradient_checkpointing = False         self.post_init()      @check_model_inputs()     @auto_docstring ...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ... ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...utils import TransformersKw...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `q_input_shape`

Occurrences: 2

Context: ...ape[1] if is_cross_attention else tgt_len         q_input_shape = (bsz, tgt_len, -1, self.head_dim)         kv_in...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `q_proj`

Occurrences: 2

Context: ...ear(embed_dim, embed_dim, bias=bias)         self.q_proj = nn.Linear(embed_dim, embed_dim, bias=bias)     ...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `query_states`

Occurrences: 2

Context: ...hape = (bsz, src_len, -1, self.head_dim)          query_states = self.q_proj(hidden_states).view(*q_input_shape)...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `rand_like`

Occurrences: 1

Context: ...          sampled = (2 * top_2_max_probs) > torch.rand_like(top_2_max_probs.float())             top_2_mask =...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `register_buffer`

Occurrences: 1

Context: ....dtype, device=self.weights.device)          self.register_buffer("weights", emb_weights, persistent=False)      @s...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `route_tokens`

Occurrences: 2

Context: ... return top_1_max_probs, top_2_max_probs      def route_tokens(         self,         router_logits: torch.Tenso...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `router_aux_loss_coef`

Occurrences: 3

Context: ...oss_coef = config.router_z_loss_coef         self.router_aux_loss_coef = config.router_aux_loss_coef         # Initializ...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `router_bias`

Occurrences: 1

Context: ...config.hidden_size, self.num_experts, bias=config.router_bias)         self.router_ignore_padding_tokens = conf...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `router_dtype`

Occurrences: 1

Context: ...tokens         self.dtype = getattr(torch, config.router_dtype)          self.second_expert_policy = config.seco...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `router_ignore_padding_tokens`

Occurrences: 3

Context: ...um_experts, bias=config.router_bias)         self.router_ignore_padding_tokens = config.router_ignore_padding_tokens         sel...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `router_logits`

Occurrences: 15

Context: ...robs      def route_tokens(         self,         router_logits: torch.Tensor,         input_dtype: torch.dtype =...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `router_mask`

Occurrences: 2

Context: ...   def forward(self, hidden_states: torch.Tensor, router_mask: torch.Tensor, router_probs: torch.Tensor):      ...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `router_per_expert_attention_mask`

Occurrences: 3

Context: ... with the same shape of tokens_per_expert         router_per_expert_attention_mask = (             attention_mask[None, :, :, None] ...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `router_prob_per_expert`

Occurrences: 3

Context: ...e probability of routing to these experts         router_prob_per_expert = torch.mean(routing_weights, dim=0)     else:   ...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `router_probabilities`

Occurrences: 1

Context: ...the top1 probabilities of the router.             router_probabilities (`torch.Tensor` of shape (batch_size, sequence_le...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `router_probs`

Occurrences: 19

Context: ... from the fairseq repository. Items are sorted by router_probs     and then routed to their choice of expert unt...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `router_z_loss_coef`

Occurrences: 2

Context: ...elf.num_experts = config.num_experts         self.router_z_loss_coef = config.router_z_loss_coef         self.router_a...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `routing_weights`

Occurrences: 4

Context: ...vice) for layer_gate in gate_logits], dim=0)      routing_weights = torch.nn.functional.softmax(concatenated_gate_l...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `scale_embedding`

Occurrences: 3

Context: ...     embed_scale = math.sqrt(embed_dim) if config.scale_embedding else 1.0          self.embed_tokens = NllbMoeScal...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `second_expert_policy`

Occurrences: 4

Context: ...getattr(torch, config.router_dtype)          self.second_expert_policy = config.second_expert_policy         self.normal...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `selected_experts`

Occurrences: 2

Context: ...softmax(concatenated_gate_logits, dim=-1)      _, selected_experts = torch.topk(routing_weights, top_k, dim=-1)     ...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `self_attention_cache`

Occurrences: 1

Context: ...           curr_past_key_values = past_key_values.self_attention_cache             else:                 curr_past_key_v...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `self_attn`

Occurrences: 5

Context: ...l         self.is_sparse = is_sparse         self.self_attn = NllbMoeAttention(             embed_dim=self.em...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `self_attn_layer_norm`

Occurrences: 4

Context: ...dropout = nn.Dropout(config.dropout)         self.self_attn_layer_norm = nn.LayerNorm(self.embed_dim)         if not sel...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `seq_len`

Occurrences: 4

Context: ...       if input_ids is not None:             bsz, seq_len = input_ids.size()             # Create the posit...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `sequence_length`

Occurrences: 17

Context: ...  input_shape = inputs_embeds.size()[:-1]         sequence_length = input_shape[1]          position_ids = torch.ar...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `set_input_embeddings`

Occurrences: 1

Context: ...ddings(self):         return self.shared      def set_input_embeddings(self, value):         self.shared = value        ...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `shift_tokens_right`

Occurrences: 2

Context: ...e(0))     return overall_loss * num_experts   def shift_tokens_right(input_ids: torch.Tensor, pad_token_id: int, decod...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `shifted_input_ids`

Occurrences: 6

Context: ...ift input ids one token to the right.     """     shifted_input_ids = input_ids.new_zeros(input_ids.shape)     shifte...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `skip_the_layer`

Occurrences: 3

Context: ... dropout_probability = torch.rand([])             skip_the_layer = self.training and dropout_probability < self.la...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `sparse_step`

Occurrences: 6

Context: ...,             self.padding_idx,         )         sparse_step = config.encoder_sparse_step         self.layers ...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `src_len`

Occurrences: 2

Context: ...  bsz, tgt_len = hidden_states.shape[:-1]         src_len = key_value_states.shape[1] if is_cross_attention...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...NllbMoeConfig     base_model_prefix = "model"     supports_gradient_checkpointing = True     _no_split_modules = ["NllbMoeEncoderLa...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `synced_gpus`

Occurrences: 2

Context: ... p=self.dropout, training=self.training)          synced_gpus = is_deepspeed_zero3_enabled() or is_fsdp_managed...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `tgt_len`

Occurrences: 4

Context: ...ntion = key_value_states is not None         bsz, tgt_len = hidden_states.shape[:-1]         src_len = key_...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `token_dropout`

Occurrences: 2

Context: ...n_dropout = config.moe_token_dropout         self.token_dropout = nn.Dropout(self.moe_token_dropout)      def for...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `tokens_per_expert`

Occurrences: 4

Context: ...rcentage of tokens routed to each experts         tokens_per_expert = torch.mean(expert_mask.float(), dim=0)         ...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `top_k`

Occurrences: 7

Context: ...None],     num_experts: Optional[int] = None,     top_k=2,     attention_mask: Optional[torch.Tensor] = N...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `top_x`

Occurrences: 4

Context: ...   for expert_idx in expert_hit:             idx, top_x = torch.where(expert_mask[expert_idx].squeeze(0))...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `torch`

Occurrences: 143

Context: ...llable from typing import Optional, Union  import torch import torch.nn as nn from torch.nn import CrossE...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `torch.nn`

Occurrences: 7

Context: ...yping import Optional, Union  import torch import torch.nn as nn from torch.nn import CrossEntropyLoss  from...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `transformers.models.bert.modeling_bert.eager_attention_forward`

Occurrences: 1

Context: ...ize, sequence_length, hidden_dim)   # Copied from transformers.models.bert.modeling_bert.eager_attention_forward def eager_attention_forward(     module: nn.Modul...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `transformers.models.m2m_100.modeling_m2m_100.M2M100SinusoidalPositionalEmbedding`

Occurrences: 1

Context: ...ard(input_ids) * self.embed_scale   # Copied from transformers.models.m2m_100.modeling_m2m_100.M2M100SinusoidalPositionalEmbedding with M2M100->NllbMoe class NllbMoeSinusoidalPosit...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `transformers.models.roberta.modeling_roberta.RobertaEmbeddings.create_position_ids_from_input_ids`

Occurrences: 1

Context: ...alues_length      @staticmethod     # Copied from transformers.models.roberta.modeling_roberta.RobertaEmbeddings.create_position_ids_from_input_ids     def create_position_ids_from_input_ids(input_...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `type_as`

Occurrences: 1

Context: ... incremental_indices = (torch.cumsum(mask, dim=1).type_as(mask) + past_key_values_length) * mask         re...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `typing`

Occurrences: 1

Context: ...rt math from collections.abc import Callable from typing import Optional, Union  import torch import torch...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `use_cache`

Occurrences: 10

Context: ...ts_embeds: Optional[torch.Tensor] = None,         use_cache: Optional[bool] = None,         cache_position: O...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `v_proj`

Occurrences: 2

Context: ...ear(embed_dim, embed_dim, bias=bias)         self.v_proj = nn.Linear(embed_dim, embed_dim, bias=bias)     ...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `value_layer`

Occurrences: 1

Context: ... generated id, we can subsequently re-use all key/value_layer from cache                     curr_past_key_valu...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `value_states`

Occurrences: 6

Context: ...ey_values.layers[self.layer_idx].keys             value_states = curr_past_key_values.layers[self.layer_idx].val...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `vocab_size`

Occurrences: 6

Context: ... = NllbMoeScaledWordEmbedding(             config.vocab_size, embed_dim, self.padding_idx, embed_scale=embed_s...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `which`

Occurrences: 3

Context: ...are provided embeddings directly. We cannot infer which are padded so just generate sequential position i...

[View in documentation](modeling_nllb_moe.py_docs.md)

### `zeros_like`

Occurrences: 1

Context: ...orch.Tensor):         final_hidden_states = torch.zeros_like(hidden_states)         expert_mask = torch.nn.fun...

[View in documentation](modeling_nllb_moe.py_docs.md)

