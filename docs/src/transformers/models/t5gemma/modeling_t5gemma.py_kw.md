# Keywords: modeling_t5gemma.py

**File**: `src/transformers/models/t5gemma/modeling_t5gemma.py`
**Keywords extracted**: 260

---

## Keyword Index

### `ACT2FN`

Occurrences: 2

Context: ...initialization as init from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache, E...

[View in documentation](modeling_t5gemma.py_docs.md)

### `ALL_ATTENTION_FUNCTIONS`

Occurrences: 3

Context: ...dynamic_rope_update from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import ...

[View in documentation](modeling_t5gemma.py_docs.md)

### `BaseModelOutput`

Occurrences: 10

Context: ...intingLayer from ...modeling_outputs import (     BaseModelOutput,     BaseModelOutputWithPastAndCrossAttentions,  ...

[View in documentation](modeling_t5gemma.py_docs.md)

### `BaseModelOutputWithPastAndCrossAttentions`

Occurrences: 3

Context: ...odeling_outputs import (     BaseModelOutput,     BaseModelOutputWithPastAndCrossAttentions,     Seq2SeqLMOutput,     Seq2SeqModelOutput,    ...

[View in documentation](modeling_t5gemma.py_docs.md)

### `BoolTensor`

Occurrences: 2

Context: ...e,         decoder_attention_mask: Optional[torch.BoolTensor] = None,         decoder_position_ids: Optional[t...

[View in documentation](modeling_t5gemma.py_docs.md)

### `Cache`

Occurrences: 3

Context: ...ivations import ACT2FN from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache from ...genera...

[View in documentation](modeling_t5gemma.py_docs.md)

### `Callable`

Occurrences: 6

Context: ...ns under the License. from collections.abc import Callable from typing import Optional, Union  import torch ...

[View in documentation](modeling_t5gemma.py_docs.md)

### `DynamicCache`

Occurrences: 3

Context: ...s import ACT2FN from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache from ...generation import Ge...

[View in documentation](modeling_t5gemma.py_docs.md)

### `EncoderDecoderCache`

Occurrences: 6

Context: ...N from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache from ...generation import GenerationMixin from .....

[View in documentation](modeling_t5gemma.py_docs.md)

### `FlashAttentionKwargs`

Occurrences: 3

Context: ...ask from ...modeling_flash_attention_utils import FlashAttentionKwargs from ...modeling_layers import GradientCheckpoint...

[View in documentation](modeling_t5gemma.py_docs.md)

### `FloatTensor`

Occurrences: 14

Context: ...r] = None,         **kwargs,     ) -> tuple[torch.FloatTensor,]:         residual = hidden_states         hidde...

[View in documentation](modeling_t5gemma.py_docs.md)

### `GenerationMixin`

Occurrences: 2

Context: ...he, EncoderDecoderCache from ...generation import GenerationMixin from ...masking_utils import create_causal_mask, ...

[View in documentation](modeling_t5gemma.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 3

Context: ...ashAttentionKwargs from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import (     BaseModelOu...

[View in documentation](modeling_t5gemma.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...🚨🚨🚨🚨🚨 # coding=utf-8 # Copyright 2025 Google Inc. HuggingFace Inc. team. All rights reserved. # # # Licensed un...

[View in documentation](modeling_t5gemma.py_docs.md)

### `LongTensor`

Occurrences: 40

Context: ...e] = None,         cache_position: Optional[torch.LongTensor] = None,         **kwargs: Unpack[FlashAttentionK...

[View in documentation](modeling_t5gemma.py_docs.md)

### `ModuleList`

Occurrences: 2

Context: ...t_checkpointing = False          self.layers = nn.ModuleList(             [T5GemmaEncoderLayer(config, layer_i...

[View in documentation](modeling_t5gemma.py_docs.md)

### `NotImplementedError`

Occurrences: 2

Context: ...and inputs_embeds is not None):             raise NotImplementedError(                 f"Passing input embeddings is cu...

[View in documentation](modeling_t5gemma.py_docs.md)

### `Optional`

Occurrences: 98

Context: ...ollections.abc import Callable from typing import Optional, Union  import torch import torch.nn as nn  from ...

[View in documentation](modeling_t5gemma.py_docs.md)

### `OutputRecorder`

Occurrences: 6

Context: ...eturn_tuple, logging from ...utils.generic import OutputRecorder, check_model_inputs from .configuration_t5gemma i...

[View in documentation](modeling_t5gemma.py_docs.md)

### `PreTrainedConfig`

Occurrences: 1

Context: ...        Args:             config ([`~transformers.PreTrainedConfig`]):                 The model configuration.     ...

[View in documentation](modeling_t5gemma.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ......modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...ut...

[View in documentation](modeling_t5gemma.py_docs.md)

### `ROPE_INIT_FUNCTIONS`

Occurrences: 2

Context: ...ifierOutput, ) from ...modeling_rope_utils import ROPE_INIT_FUNCTIONS, dynamic_rope_update from ...modeling_utils impor...

[View in documentation](modeling_t5gemma.py_docs.md)

### `SequenceClassifierOutput`

Occurrences: 3

Context: ...     Seq2SeqLMOutput,     Seq2SeqModelOutput,     SequenceClassifierOutput,     TokenClassifierOutput, ) from ...modeling_ro...

[View in documentation](modeling_t5gemma.py_docs.md)

### `T5GemmaClassificationHead`

Occurrences: 4

Context: ...dden_states)         return hidden_states   class T5GemmaClassificationHead(nn.Module):     """Head for sentence-level classi...

[View in documentation](modeling_t5gemma.py_docs.md)

### `T5GemmaConfig`

Occurrences: 9

Context: ...k_model_inputs from .configuration_t5gemma import T5GemmaConfig, T5GemmaModuleConfig   logger = logging.get_logge...

[View in documentation](modeling_t5gemma.py_docs.md)

### `T5GemmaCrossAttention`

Occurrences: 4

Context: ...         return attn_output, attn_weights   class T5GemmaCrossAttention(nn.Module):     """Multi-headed attention from 'A...

[View in documentation](modeling_t5gemma.py_docs.md)

### `T5GemmaDecoder`

Occurrences: 2

Context: ...ast_hidden_state=hidden_states,         )   class T5GemmaDecoder(T5GemmaPreTrainedModel):     _can_record_outputs ...

[View in documentation](modeling_t5gemma.py_docs.md)

### `T5GemmaDecoderLayer`

Occurrences: 5

Context: ...dden_states)         return hidden_states   class T5GemmaDecoderLayer(GradientCheckpointingLayer):     """Decoder sub-l...

[View in documentation](modeling_t5gemma.py_docs.md)

### `T5GemmaEncoder`

Occurrences: 3

Context: ....long         )     return attention_mask   class T5GemmaEncoder(T5GemmaPreTrainedModel):     _can_record_outputs ...

[View in documentation](modeling_t5gemma.py_docs.md)

### `T5GemmaEncoderLayer`

Occurrences: 4

Context: ...         return attn_output, attn_weights   class T5GemmaEncoderLayer(GradientCheckpointingLayer):     """Encoder sub-l...

[View in documentation](modeling_t5gemma.py_docs.md)

### `T5GemmaEncoderModel`

Occurrences: 6

Context: ...Model only support encoder-decoder modeling. Use `T5GemmaEncoderModel` instead.")          self.encoder = T5GemmaEncode...

[View in documentation](modeling_t5gemma.py_docs.md)

### `T5GemmaForConditionalGeneration`

Occurrences: 2

Context: ...         )         return encoder_outputs   class T5GemmaForConditionalGeneration(T5GemmaPreTrainedModel, GenerationMixin):     _ti...

[View in documentation](modeling_t5gemma.py_docs.md)

### `T5GemmaForSequenceClassification`

Occurrences: 2

Context: ...self._shift_right(labels)   @auto_docstring class T5GemmaForSequenceClassification(T5GemmaPreTrainedModel):     def __init__(self, c...

[View in documentation](modeling_t5gemma.py_docs.md)

### `T5GemmaForTokenClassification`

Occurrences: 2

Context: ...ons=attentions,         )   @auto_docstring class T5GemmaForTokenClassification(T5GemmaPreTrainedModel):     def __init__(self, c...

[View in documentation](modeling_t5gemma.py_docs.md)

### `T5GemmaLMHead`

Occurrences: 3

Context: ...dden_states)         return hidden_states   class T5GemmaLMHead(nn.Module):     """Head for language modeling (ge...

[View in documentation](modeling_t5gemma.py_docs.md)

### `T5GemmaMLP`

Occurrences: 3

Context: ...uple(self.weight.shape)}, eps={self.eps}"   class T5GemmaMLP(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_t5gemma.py_docs.md)

### `T5GemmaModel`

Occurrences: 7

Context: ...ast_key_values,         )   @auto_docstring class T5GemmaModel(T5GemmaPreTrainedModel):     def __init__(self, c...

[View in documentation](modeling_t5gemma.py_docs.md)

### `T5GemmaPreTrainedModel`

Occurrences: 9

Context: ...es)         return logits   @auto_docstring class T5GemmaPreTrainedModel(PreTrainedModel):     config: T5GemmaConfig     b...

[View in documentation](modeling_t5gemma.py_docs.md)

### `T5GemmaRMSNorm`

Occurrences: 13

Context: ...g   logger = logging.get_logger(__name__)   class T5GemmaRMSNorm(nn.Module):     def __init__(self, dim: int, eps:...

[View in documentation](modeling_t5gemma.py_docs.md)

### `T5GemmaRotaryEmbedding`

Occurrences: 3

Context: ...j(hidden_states)         return down_proj   class T5GemmaRotaryEmbedding(nn.Module):     inv_freq: torch.Tensor  # fix lin...

[View in documentation](modeling_t5gemma.py_docs.md)

### `T5GemmaSelfAttention`

Occurrences: 7

Context: ...us()     return attn_output, attn_weights   class T5GemmaSelfAttention(nn.Module):     """Multi-headed attention from 'A...

[View in documentation](modeling_t5gemma.py_docs.md)

### `TokenClassifierOutput`

Occurrences: 3

Context: ...SeqModelOutput,     SequenceClassifierOutput,     TokenClassifierOutput, ) from ...modeling_rope_utils import ROPE_INIT_F...

[View in documentation](modeling_t5gemma.py_docs.md)

### `TransformersKwargs`

Occurrences: 8

Context: ...ocessing_utils import Unpack from ...utils import TransformersKwargs, auto_docstring, can_return_tuple, logging from ....

[View in documentation](modeling_t5gemma.py_docs.md)

### `Unpack`

Occurrences: 10

Context: ..., PreTrainedModel from ...processing_utils import Unpack from ...utils import TransformersKwargs, auto_doc...

[View in documentation](modeling_t5gemma.py_docs.md)

### `ValueError`

Occurrences: 13

Context: ..._attention_hidden_size is None:             raise ValueError("Cross-attention needs cross_attention_hidden_siz...

[View in documentation](modeling_t5gemma.py_docs.md)

### `__init__`

Occurrences: 32

Context: ...ame__)   class T5GemmaRMSNorm(nn.Module):     def __init__(self, dim: int, eps: float = 1e-6):         super...

[View in documentation](modeling_t5gemma.py_docs.md)

### `_init_weights`

Occurrences: 2

Context: ...),         ],     }      @torch.no_grad()     def _init_weights(self, module):         # TODO: support initializa...

[View in documentation](modeling_t5gemma.py_docs.md)

### `_norm`

Occurrences: 2

Context: ....weight = nn.Parameter(torch.zeros(dim))      def _norm(self, x):         return x * torch.rsqrt(x.pow(2)...

[View in documentation](modeling_t5gemma.py_docs.md)

### `_shift_right`

Occurrences: 5

Context: ...:             init.zeros_(module.weight)      def _shift_right(self, input_ids):         """         Shifts inpu...

[View in documentation](modeling_t5gemma.py_docs.md)

### `act_fn`

Occurrences: 2

Context: ..._size, self.hidden_size, bias=False)         self.act_fn = ACT2FN[config.hidden_activation]         self.d...

[View in documentation](modeling_t5gemma.py_docs.md)

### `and_mask_function`

Occurrences: 1

Context: ...(self.config.sliding_window),                     and_mask_function=bidirectional_mask_function(attention_mask),     ...

[View in documentation](modeling_t5gemma.py_docs.md)

### `apply_rotary_pos_emb`

Occurrences: 2

Context: ... :]     return torch.cat((-x2, x1), dim=-1)   def apply_rotary_pos_emb(q, k, cos, sin, position_ids=None, unsqueeze_dim=...

[View in documentation](modeling_t5gemma.py_docs.md)

### `attention_bias`

Occurrences: 8

Context: ....num_attention_heads * self.head_dim, bias=config.attention_bias         )         self.k_proj = nn.Linear(       ...

[View in documentation](modeling_t5gemma.py_docs.md)

### `attention_dropout`

Occurrences: 6

Context: ...= config.query_pre_attn_scalar**-0.5         self.attention_dropout = self.config.attention_dropout         # Require...

[View in documentation](modeling_t5gemma.py_docs.md)

### `attention_factor`

Occurrences: 2

Context: ...idden_size // config.num_attention_heads          attention_factor = 1.0  # Unused in this type of RoPE          # C...

[View in documentation](modeling_t5gemma.py_docs.md)

### `attention_interface`

Occurrences: 6

Context: ...ue_states, self.layer_idx, cache_kwargs)          attention_interface: Callable = eager_attention_forward         if se...

[View in documentation](modeling_t5gemma.py_docs.md)

### `attention_mask`

Occurrences: 56

Context: ...  key: torch.Tensor,     value: torch.Tensor,     attention_mask: Optional[torch.Tensor],     dropout: float = 0.0...

[View in documentation](modeling_t5gemma.py_docs.md)

### `attention_scaling`

Occurrences: 3

Context: ..._FUNCTIONS[self.rope_type]         inv_freq, self.attention_scaling = rope_init_fn(self.config, device)          self...

[View in documentation](modeling_t5gemma.py_docs.md)

### `attention_type`

Occurrences: 4

Context: ...g         self.layer_idx = layer_idx         self.attention_type = config.layer_types[layer_idx]          self.sel...

[View in documentation](modeling_t5gemma.py_docs.md)

### `attn_logit_softcapping`

Occurrences: 6

Context: ...bias=config.attention_bias         )         self.attn_logit_softcapping = self.config.attn_logit_softcapping         self...

[View in documentation](modeling_t5gemma.py_docs.md)

### `attn_output`

Occurrences: 16

Context: ...weights, p=dropout, training=module.training)     attn_output = torch.matmul(attn_weights, value_states)     at...

[View in documentation](modeling_t5gemma.py_docs.md)

### `attn_weights`

Occurrences: 19

Context: ...epeat_kv(value, module.num_key_value_groups)      attn_weights = torch.matmul(query, key_states.transpose(2, 3))...

[View in documentation](modeling_t5gemma.py_docs.md)

### `auto_docstring`

Occurrences: 11

Context: ...t Unpack from ...utils import TransformersKwargs, auto_docstring, can_return_tuple, logging from ...utils.generic ...

[View in documentation](modeling_t5gemma.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...l(PreTrainedModel):     config: T5GemmaConfig     base_model_prefix = "model"     supports_gradient_checkpointing = T...

[View in documentation](modeling_t5gemma.py_docs.md)

### `batch_idx`

Occurrences: 3

Context: ...ional attention mask.     """      def inner_mask(batch_idx: int, head_idx: int, q_idx: int, kv_idx: int) -> ...

[View in documentation](modeling_t5gemma.py_docs.md)

### `batch_size`

Occurrences: 14

Context: ...sition_ids] and sin[position_ids] have the shape [batch_size, seq_len, head_dim]. Then, if q and             k...

[View in documentation](modeling_t5gemma.py_docs.md)

### `bidirectional_mask_function`

Occurrences: 4

Context: ...token_id)          return shifted_input_ids   def bidirectional_mask_function(attention_mask: Optional[torch.Tensor]) -> Callab...

[View in documentation](modeling_t5gemma.py_docs.md)

### `bos_token_id`

Occurrences: 2

Context: ...     decoder_start_token_id = self.config.decoder.bos_token_id         pad_token_id = self.config.decoder.pad_to...

[View in documentation](modeling_t5gemma.py_docs.md)

### `cache_kwargs`

Occurrences: 2

Context: ..._position needed for the static cache             cache_kwargs = {"sin": sin, "cos": cos, "cache_position": cach...

[View in documentation](modeling_t5gemma.py_docs.md)

### `cache_position`

Occurrences: 26

Context: ... past_key_values: Optional[Cache] = None,         cache_position: Optional[torch.LongTensor] = None,         **kwa...

[View in documentation](modeling_t5gemma.py_docs.md)

### `cache_utils`

Occurrences: 1

Context: ...as init from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache f...

[View in documentation](modeling_t5gemma.py_docs.md)

### `can_return_tuple`

Occurrences: 6

Context: ....utils import TransformersKwargs, auto_docstring, can_return_tuple, logging from ...utils.generic import OutputRecor...

[View in documentation](modeling_t5gemma.py_docs.md)

### `causal_mask`

Occurrences: 2

Context: ... # no matter the length, we just slice it         causal_mask = attention_mask[:, :, :, : key_states.shape[-2]]...

[View in documentation](modeling_t5gemma.py_docs.md)

### `check_model_inputs`

Occurrences: 3

Context: ...ging from ...utils.generic import OutputRecorder, check_model_inputs from .configuration_t5gemma import T5GemmaConfig,...

[View in documentation](modeling_t5gemma.py_docs.md)

### `classifier_dropout`

Occurrences: 4

Context: ...hidden_size = config.decoder.hidden_size          classifier_dropout = getattr(config, "classifier_dropout_rate", 0.1)...

[View in documentation](modeling_t5gemma.py_docs.md)

### `classifier_dropout_rate`

Occurrences: 4

Context: ...__init__(self, hidden_size: int, num_labels: int, classifier_dropout_rate: float = 0.0):         super().__init__()        ...

[View in documentation](modeling_t5gemma.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...issions and # limitations under the License. from collections.abc import Callable from typing import Optional, Unio...

[View in documentation](modeling_t5gemma.py_docs.md)

### `colwise_rep`

Occurrences: 1

Context: ...ens.weight"}     _tp_plan = {"lm_head.out_proj": "colwise_rep"}     _pp_plan = {"lm_head.out_proj": (["hidden_s...

[View in documentation](modeling_t5gemma.py_docs.md)

### `compute_default_rope_parameters`

Occurrences: 2

Context: ...rope_type"]         rope_init_fn: Callable = self.compute_default_rope_parameters         if self.rope_type != "default":          ...

[View in documentation](modeling_t5gemma.py_docs.md)

### `create_causal_mask`

Occurrences: 4

Context: ...port GenerationMixin from ...masking_utils import create_causal_mask, create_sliding_window_causal_mask from ...modeli...

[View in documentation](modeling_t5gemma.py_docs.md)

### `create_sliding_window_causal_mask`

Occurrences: 3

Context: ... from ...masking_utils import create_causal_mask, create_sliding_window_causal_mask from ...modeling_flash_attention_utils import Fla...

[View in documentation](modeling_t5gemma.py_docs.md)

### `cross_attention_cache`

Occurrences: 1

Context: ...           curr_past_key_values = past_key_values.cross_attention_cache          if past_key_values is None or not is_upd...

[View in documentation](modeling_t5gemma.py_docs.md)

### `cross_attention_hidden_size`

Occurrences: 4

Context: ...      self.k_proj = nn.Linear(             config.cross_attention_hidden_size, config.num_key_value_heads * self.head_dim, bias...

[View in documentation](modeling_t5gemma.py_docs.md)

### `cross_attentions`

Occurrences: 5

Context: ...Recorder(T5GemmaSelfAttention, index=1),         "cross_attentions": OutputRecorder(T5GemmaCrossAttention, index=1),...

[View in documentation](modeling_t5gemma.py_docs.md)

### `cross_attn`

Occurrences: 4

Context: ...ut = nn.Dropout(config.dropout_rate)         self.cross_attn = T5GemmaCrossAttention(config=config, layer_idx=...

[View in documentation](modeling_t5gemma.py_docs.md)

### `cross_attn_mask_mapping`

Occurrences: 3

Context: ...kwargs),             }          if not isinstance(cross_attn_mask_mapping := encoder_attention_mask, dict):             mas...

[View in documentation](modeling_t5gemma.py_docs.md)

### `curr_past_key_values`

Occurrences: 4

Context: ...values.is_updated.get(self.layer_idx)             curr_past_key_values = past_key_values.cross_attention_cache          ...

[View in documentation](modeling_t5gemma.py_docs.md)

### `decoder_attention_mask`

Occurrences: 11

Context: ...t_ids: Optional[torch.LongTensor] = None,         decoder_attention_mask: Optional[torch.BoolTensor] = None,         decod...

[View in documentation](modeling_t5gemma.py_docs.md)

### `decoder_attentions`

Occurrences: 5

Context: ...(decoder_outputs.last_hidden_state,),             decoder_attentions=decoder_outputs.attentions,             cross_att...

[View in documentation](modeling_t5gemma.py_docs.md)

### `decoder_config`

Occurrences: 4

Context: ..._head(hidden_states[:, slice_indices, :])         decoder_config = self.get_decoder().config         if decoder_co...

[View in documentation](modeling_t5gemma.py_docs.md)

### `decoder_hidden_states`

Occurrences: 5

Context: ...lues=decoder_outputs.past_key_values,             decoder_hidden_states=decoder_outputs.hidden_states             if kwar...

[View in documentation](modeling_t5gemma.py_docs.md)

### `decoder_input_ids`

Occurrences: 24

Context: ...n_ids: Optional[torch.LongTensor] = None,         decoder_input_ids: Optional[torch.LongTensor] = None,         decod...

[View in documentation](modeling_t5gemma.py_docs.md)

### `decoder_inputs_embeds`

Occurrences: 18

Context: ...ts_embeds: Optional[torch.Tensor] = None,         decoder_inputs_embeds: Optional[torch.Tensor] = None,         use_cache...

[View in documentation](modeling_t5gemma.py_docs.md)

### `decoder_outputs`

Occurrences: 16

Context: ...ates = encoder_outputs.last_hidden_state          decoder_outputs = self.decoder(             input_ids=decoder_inp...

[View in documentation](modeling_t5gemma.py_docs.md)

### `decoder_position_ids`

Occurrences: 15

Context: ..._mask: Optional[torch.BoolTensor] = None,         decoder_position_ids: Optional[torch.LongTensor] = None,         encod...

[View in documentation](modeling_t5gemma.py_docs.md)

### `decoder_sequence_length`

Occurrences: 4

Context: ...on_ids (`torch.LongTensor` of shape `(batch_size, decoder_sequence_length)`, *optional*):             Indices of positions ...

[View in documentation](modeling_t5gemma.py_docs.md)

### `decoder_start_token_id`

Occurrences: 4

Context: ...      Shifts input_ids to the right, prepends the decoder_start_token_id, and handles         pad_token_id replacement for...

[View in documentation](modeling_t5gemma.py_docs.md)

### `device_type`

Occurrences: 3

Context: ...anded = position_ids[:, None, :].float()          device_type = x.device.type if isinstance(x.device.type, str)...

[View in documentation](modeling_t5gemma.py_docs.md)

### `down_proj`

Occurrences: 4

Context: ... self.intermediate_size, bias=False)         self.down_proj = nn.Linear(self.intermediate_size, self.hidden_s...

[View in documentation](modeling_t5gemma.py_docs.md)

### `dropout_rate`

Occurrences: 5

Context: ...ivation]         self.dropout = nn.Dropout(config.dropout_rate)      def forward(self, x):         hidden_states...

[View in documentation](modeling_t5gemma.py_docs.md)

### `dynamic_rope_update`

Occurrences: 2

Context: .....modeling_rope_utils import ROPE_INIT_FUNCTIONS, dynamic_rope_update from ...modeling_utils import ALL_ATTENTION_FUNCT...

[View in documentation](modeling_t5gemma.py_docs.md)

### `eager_attention_forward`

Occurrences: 3

Context: ...um_key_value_heads * n_rep, slen, head_dim)   def eager_attention_forward(     module: nn.Module,     query: torch.Tensor, ...

[View in documentation](modeling_t5gemma.py_docs.md)

### `embed_tokens`

Occurrences: 5

Context: ...self.vocab_size = config.vocab_size          self.embed_tokens = nn.Embedding(config.vocab_size, config.hidden_s...

[View in documentation](modeling_t5gemma.py_docs.md)

### `encoder_attention_mask`

Occurrences: 7

Context: ...en_states: Optional[torch.Tensor] = None,         encoder_attention_mask: Optional[torch.Tensor] = None,         **kwargs,...

[View in documentation](modeling_t5gemma.py_docs.md)

### `encoder_attentions`

Occurrences: 3

Context: ...states=encoder_outputs.hidden_states,             encoder_attentions=encoder_outputs.attentions,         )   @auto_doc...

[View in documentation](modeling_t5gemma.py_docs.md)

### `encoder_decoder`

Occurrences: 2

Context: ...(`Optional`, *optional*):             Whether use encoder_decoder for sequence classification. When set to False, o...

[View in documentation](modeling_t5gemma.py_docs.md)

### `encoder_hidden_shape`

Occurrences: 3

Context: ...pe = encoder_hidden_states.shape[:-1]             encoder_hidden_shape = (*encoder_input_shape, -1, self.head_dim)      ...

[View in documentation](modeling_t5gemma.py_docs.md)

### `encoder_hidden_states`

Occurrences: 19

Context: ...  attention_mask: Optional[torch.Tensor],         encoder_hidden_states: Optional[torch.Tensor],         past_key_values:...

[View in documentation](modeling_t5gemma.py_docs.md)

### `encoder_input_shape`

Occurrences: 2

Context: ...key_values is None or not is_updated:             encoder_input_shape = encoder_hidden_states.shape[:-1]             en...

[View in documentation](modeling_t5gemma.py_docs.md)

### `encoder_last_hidden_state`

Occurrences: 3

Context: ...ons=decoder_outputs.cross_attentions,             encoder_last_hidden_state=encoder_outputs.last_hidden_state,             en...

[View in documentation](modeling_t5gemma.py_docs.md)

### `encoder_outputs`

Occurrences: 18

Context: ...n_ids: Optional[torch.LongTensor] = None,         encoder_outputs: Optional[BaseModelOutput] = None,         past_k...

[View in documentation](modeling_t5gemma.py_docs.md)

### `extra_repr`

Occurrences: 1

Context: ...loat())         return output.type_as(x)      def extra_repr(self):         return f"{tuple(self.weight.shape)...

[View in documentation](modeling_t5gemma.py_docs.md)

### `final_logit_softcapping`

Occurrences: 3

Context: ...lf.get_decoder().config         if decoder_config.final_logit_softcapping is not None:             logits = logits / decode...

[View in documentation](modeling_t5gemma.py_docs.md)

### `forward`

Occurrences: 16

Context: ...ow(2).mean(-1, keepdim=True) + self.eps)      def forward(self, x):         output = self._norm(x.float()) ...

[View in documentation](modeling_t5gemma.py_docs.md)

### `full_attention`

Occurrences: 4

Context: ...      self_attn_mask_mapping = {                 "full_attention": create_causal_mask(                     **mask_...

[View in documentation](modeling_t5gemma.py_docs.md)

### `gate_proj`

Occurrences: 2

Context: ...iate_size = config.intermediate_size         self.gate_proj = nn.Linear(self.hidden_size, self.intermediate_s...

[View in documentation](modeling_t5gemma.py_docs.md)

### `get_decoder`

Occurrences: 2

Context: ...self):         return self.model.encoder      def get_decoder(self):         return self.model.decoder      @ca...

[View in documentation](modeling_t5gemma.py_docs.md)

### `get_encoder`

Occurrences: 2

Context: ...onfig.decoder)          self.post_init()      def get_encoder(self):         return self.encoder      def get_i...

[View in documentation](modeling_t5gemma.py_docs.md)

### `get_input_embeddings`

Occurrences: 8

Context: ...coder(self):         return self.encoder      def get_input_embeddings(self):         return self.encoder.get_input_embe...

[View in documentation](modeling_t5gemma.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...mmaConfig, T5GemmaModuleConfig   logger = logging.get_logger(__name__)   class T5GemmaRMSNorm(nn.Module):     ...

[View in documentation](modeling_t5gemma.py_docs.md)

### `get_output_embeddings`

Occurrences: 1

Context: ...  self.lm_head.out_proj = new_embeddings      def get_output_embeddings(self):         return self.lm_head.out_proj      ...

[View in documentation](modeling_t5gemma.py_docs.md)

### `get_seq_length`

Occurrences: 1

Context: ...e:             past_seen_tokens = past_key_values.get_seq_length() if past_key_values is not None else 0          ...

[View in documentation](modeling_t5gemma.py_docs.md)

### `gradient_checkpointing`

Occurrences: 2

Context: ...idden_size, eps=config.rms_norm_eps)         self.gradient_checkpointing = False          self.layers = nn.ModuleList(    ...

[View in documentation](modeling_t5gemma.py_docs.md)

### `head_dim`

Occurrences: 25

Context: ...ters["rope_theta"]         dim = getattr(config, "head_dim", None) or config.hidden_size // config.num_atten...

[View in documentation](modeling_t5gemma.py_docs.md)

### `head_idx`

Occurrences: 2

Context: ...mask.     """      def inner_mask(batch_idx: int, head_idx: int, q_idx: int, kv_idx: int) -> bool:         i...

[View in documentation](modeling_t5gemma.py_docs.md)

### `hidden_activation`

Occurrences: 1

Context: ..., bias=False)         self.act_fn = ACT2FN[config.hidden_activation]         self.dropout = nn.Dropout(config.dropout...

[View in documentation](modeling_t5gemma.py_docs.md)

### `hidden_shape`

Occurrences: 6

Context: ...   input_shape = hidden_states.shape[:-1]         hidden_shape = (*input_shape, -1, self.head_dim)          quer...

[View in documentation](modeling_t5gemma.py_docs.md)

### `hidden_size`

Occurrences: 49

Context: ...nit__()         self.config = config         self.hidden_size = config.hidden_size         self.intermediate_si...

[View in documentation](modeling_t5gemma.py_docs.md)

### `hidden_states`

Occurrences: 129

Context: ....dropout_rate)      def forward(self, x):         hidden_states = self.act_fn(self.gate_proj(x)) * self.up_proj(x...

[View in documentation](modeling_t5gemma.py_docs.md)

### `initialization`

Occurrences: 3

Context: ...port torch import torch.nn as nn  from ... import initialization as init from ...activations import ACT2FN from .....

[View in documentation](modeling_t5gemma.py_docs.md)

### `initializer_range`

Occurrences: 1

Context: ...)._init_weights(module)         std = self.config.initializer_range         if isinstance(module, T5GemmaClassificati...

[View in documentation](modeling_t5gemma.py_docs.md)

### `inner_mask`

Occurrences: 4

Context: ...es bidirectional attention mask.     """      def inner_mask(batch_idx: int, head_idx: int, q_idx: int, kv_idx...

[View in documentation](modeling_t5gemma.py_docs.md)

### `input_embeds`

Occurrences: 3

Context: ...          "config": self.config,                 "input_embeds": inputs_embeds,                 "attention_mask"...

[View in documentation](modeling_t5gemma.py_docs.md)

### `input_ids`

Occurrences: 48

Context: ...zeros_(module.weight)      def _shift_right(self, input_ids):         """         Shifts input_ids to the rig...

[View in documentation](modeling_t5gemma.py_docs.md)

### `input_shape`

Occurrences: 6

Context: ....Tensor], Optional[tuple[torch.Tensor]]]:         input_shape = hidden_states.shape[:-1]         hidden_shape =...

[View in documentation](modeling_t5gemma.py_docs.md)

### `inputs_embeds`

Occurrences: 45

Context: ...n_ids: Optional[torch.LongTensor] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,         **kw...

[View in documentation](modeling_t5gemma.py_docs.md)

### `intermediate_size`

Occurrences: 5

Context: ...elf.hidden_size = config.hidden_size         self.intermediate_size = config.intermediate_size         self.gate_proj...

[View in documentation](modeling_t5gemma.py_docs.md)

### `inv_freq`

Occurrences: 8

Context: ...oj   class T5GemmaRotaryEmbedding(nn.Module):     inv_freq: torch.Tensor  # fix linting for `register_buffer...

[View in documentation](modeling_t5gemma.py_docs.md)

### `inv_freq_expanded`

Occurrences: 2

Context: ...)     def forward(self, x, position_ids):         inv_freq_expanded = self.inv_freq[None, :, None].float().expand(pos...

[View in documentation](modeling_t5gemma.py_docs.md)

### `is_causal`

Occurrences: 2

Context: ... encoder selfattention is non-causal         self.is_causal = config.is_decoder          self.q_proj = nn.Lin...

[View in documentation](modeling_t5gemma.py_docs.md)

### `is_decoder`

Occurrences: 1

Context: ...ion is non-causal         self.is_causal = config.is_decoder          self.q_proj = nn.Linear(             con...

[View in documentation](modeling_t5gemma.py_docs.md)

### `is_encoder_decoder`

Occurrences: 24

Context: ...  super().__init__(config)          if not config.is_encoder_decoder:             raise ValueError("T5GemmaModel only ...

[View in documentation](modeling_t5gemma.py_docs.md)

### `is_updated`

Occurrences: 4

Context: ...      if past_key_values is not None:             is_updated = past_key_values.is_updated.get(self.layer_idx) ...

[View in documentation](modeling_t5gemma.py_docs.md)

### `k_embed`

Occurrences: 2

Context: ... q_embed = (q * cos) + (rotate_half(q) * sin)     k_embed = (k * cos) + (rotate_half(k) * sin)     return q...

[View in documentation](modeling_t5gemma.py_docs.md)

### `k_proj`

Occurrences: 4

Context: ...bias=config.attention_bias         )         self.k_proj = nn.Linear(             config.hidden_size, conf...

[View in documentation](modeling_t5gemma.py_docs.md)

### `key_states`

Occurrences: 14

Context: ...one:         scaling = module.head_dim**-0.5      key_states = repeat_kv(key, module.num_key_value_groups)    ...

[View in documentation](modeling_t5gemma.py_docs.md)

### `kv_idx`

Occurrences: 5

Context: ...r_mask(batch_idx: int, head_idx: int, q_idx: int, kv_idx: int) -> bool:         if attention_mask is None:...

[View in documentation](modeling_t5gemma.py_docs.md)

### `kwargs`

Occurrences: 31

Context: ... None,     softcap: Optional[float] = None,     **kwargs, ) -> tuple[torch.Tensor, torch.Tensor]:     if s...

[View in documentation](modeling_t5gemma.py_docs.md)

### `last_hidden_state`

Occurrences: 18

Context: ...ates)         return BaseModelOutput(             last_hidden_state=hidden_states,         )   class T5GemmaDecoder(T...

[View in documentation](modeling_t5gemma.py_docs.md)

### `last_non_pad_token`

Occurrences: 7

Context: ... if self.config.pad_token_id is None:             last_non_pad_token = -1         elif input_ids is not None:         ...

[View in documentation](modeling_t5gemma.py_docs.md)

### `layer_idx`

Occurrences: 31

Context: ...  def __init__(self, config: T5GemmaModuleConfig, layer_idx: int):         super().__init__()         self.la...

[View in documentation](modeling_t5gemma.py_docs.md)

### `layer_module`

Occurrences: 6

Context: ...ary_emb(hidden_states, position_ids)          for layer_module in self.layers[: self.config.num_hidden_layers]: ...

[View in documentation](modeling_t5gemma.py_docs.md)

### `layer_name`

Occurrences: 3

Context: ...    OutputRecorder(T5GemmaSelfAttention, index=1, layer_name="self_attn"),             OutputRecorder(T5GemmaS...

[View in documentation](modeling_t5gemma.py_docs.md)

### `layer_type`

Occurrences: 2

Context: ...dx: int):         super().__init__()         self.layer_type = config.layer_types[layer_idx] if hasattr(config...

[View in documentation](modeling_t5gemma.py_docs.md)

### `layer_types`

Occurrences: 4

Context: ...per().__init__()         self.layer_type = config.layer_types[layer_idx] if hasattr(config, "layer_types") else...

[View in documentation](modeling_t5gemma.py_docs.md)

### `lm_head`

Occurrences: 7

Context: ...del, GenerationMixin):     _tied_weights_keys = {"lm_head.out_proj.weight": "model.decoder.embed_tokens.wei...

[View in documentation](modeling_t5gemma.py_docs.md)

### `logits_to_keep`

Occurrences: 4

Context: ...ition: Optional[torch.LongTensor] = None,         logits_to_keep: Union[int, torch.Tensor] = 0,         **kwargs: ...

[View in documentation](modeling_t5gemma.py_docs.md)

### `loss_function`

Occurrences: 3

Context: ...ly perform masked lm loss             loss = self.loss_function(logits, labels, self.vocab_size, **kwargs)       ...

[View in documentation](modeling_t5gemma.py_docs.md)

### `loss_type`

Occurrences: 1

Context: ...ecoder.hidden_size, self.vocab_size)         self.loss_type = "ForMaskedLM"          self.post_init()      de...

[View in documentation](modeling_t5gemma.py_docs.md)

### `make_default_2d_attention_mask`

Occurrences: 3

Context: ...dx + sliding_window)      return inner_mask   def make_default_2d_attention_mask(     token_ids: Optional[torch.LongTensor],     h...

[View in documentation](modeling_t5gemma.py_docs.md)

### `mask_kwargs`

Occurrences: 8

Context: ...ask_mapping := attention_mask, dict):             mask_kwargs = {                 "config": self.config,       ...

[View in documentation](modeling_t5gemma.py_docs.md)

### `masked_fill_`

Occurrences: 1

Context: ...abels by `pad_token_id`         shifted_input_ids.masked_fill_(shifted_input_ids == -100, pad_token_id)         ...

[View in documentation](modeling_t5gemma.py_docs.md)

### `masking_utils`

Occurrences: 1

Context: ...from ...generation import GenerationMixin from ...masking_utils import create_causal_mask, create_sliding_window_...

[View in documentation](modeling_t5gemma.py_docs.md)

### `max_position_embeddings`

Occurrences: 2

Context: ...init__()         self.max_seq_len_cached = config.max_position_embeddings         self.original_max_seq_len = config.max_po...

[View in documentation](modeling_t5gemma.py_docs.md)

### `max_seq_len_cached`

Occurrences: 1

Context: ...ce=None):         super().__init__()         self.max_seq_len_cached = config.max_position_embeddings         self.ori...

[View in documentation](modeling_t5gemma.py_docs.md)

### `modeling_flash_attention_utils`

Occurrences: 1

Context: ...l_mask, create_sliding_window_causal_mask from ...modeling_flash_attention_utils import FlashAttentionKwargs from ...modeling_laye...

[View in documentation](modeling_t5gemma.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...tention_utils import FlashAttentionKwargs from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modeling_t5gemma.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import (     BaseModelOutput,     BaseModelOutput...

[View in documentation](modeling_t5gemma.py_docs.md)

### `modeling_rope_utils`

Occurrences: 1

Context: ...ifierOutput,     TokenClassifierOutput, ) from ...modeling_rope_utils import ROPE_INIT_FUNCTIONS, dynamic_rope_update f...

[View in documentation](modeling_t5gemma.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ... ROPE_INIT_FUNCTIONS, dynamic_rope_update from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel f...

[View in documentation](modeling_t5gemma.py_docs.md)

### `n_positions`

Occurrences: 4

Context: ...cted in the range `[0,             config.decoder.n_positions - 1]`. [What are position IDs?](../glossary#posit...

[View in documentation](modeling_t5gemma.py_docs.md)

### `n_rep`

Occurrences: 5

Context: ...mbed   def repeat_kv(hidden_states: torch.Tensor, n_rep: int) -> torch.Tensor:     """     This is the eq...

[View in documentation](modeling_t5gemma.py_docs.md)

### `new_embeddings`

Occurrences: 6

Context: ..._embeddings()      def set_input_embeddings(self, new_embeddings):         return self.encoder.set_input_embedding...

[View in documentation](modeling_t5gemma.py_docs.md)

### `new_zeros`

Occurrences: 1

Context: ...o the right         shifted_input_ids = input_ids.new_zeros(input_ids.shape)         shifted_input_ids[..., 1...

[View in documentation](modeling_t5gemma.py_docs.md)

### `no_grad`

Occurrences: 2

Context: ...    return inv_freq, attention_factor      @torch.no_grad()     @dynamic_rope_update  # power user: used wi...

[View in documentation](modeling_t5gemma.py_docs.md)

### `non_pad_mask`

Occurrences: 2

Context: ...ken that is not equal to pad_token_id             non_pad_mask = (input_ids != self.config.pad_token_id).to(logi...

[View in documentation](modeling_t5gemma.py_docs.md)

### `num_attention_heads`

Occurrences: 10

Context: ..."head_dim", None) or config.hidden_size // config.num_attention_heads          attention_factor = 1.0  # Unused in this...

[View in documentation](modeling_t5gemma.py_docs.md)

### `num_hidden_layers`

Occurrences: 4

Context: ...(config, layer_idx) for layer_idx in range(config.num_hidden_layers)]         )         self.dropout = nn.Dropout(con...

[View in documentation](modeling_t5gemma.py_docs.md)

### `num_key_value_groups`

Occurrences: 4

Context: ...dim**-0.5      key_states = repeat_kv(key, module.num_key_value_groups)     value_states = repeat_kv(value, module.num_k...

[View in documentation](modeling_t5gemma.py_docs.md)

### `num_key_value_heads`

Occurrences: 10

Context: ...ats=n_rep). The hidden states go from (batch,     num_key_value_heads, seqlen, head_dim) to (batch, num_attention_heads...

[View in documentation](modeling_t5gemma.py_docs.md)

### `num_labels`

Occurrences: 14

Context: ...sks."""      def __init__(self, hidden_size: int, num_labels: int, classifier_dropout_rate: float = 0.0):     ...

[View in documentation](modeling_t5gemma.py_docs.md)

### `o_proj`

Occurrences: 4

Context: ...bias=config.attention_bias         )         self.o_proj = nn.Linear(             config.num_attention_hea...

[View in documentation](modeling_t5gemma.py_docs.md)

### `or_mask_function`

Occurrences: 3

Context: ...               **mask_kwargs,                     or_mask_function=bidirectional_mask_function(attention_mask),     ...

[View in documentation](modeling_t5gemma.py_docs.md)

### `original_inv_freq`

Occurrences: 1

Context: ...v_freq", inv_freq, persistent=False)         self.original_inv_freq = inv_freq      @staticmethod     def compute_def...

[View in documentation](modeling_t5gemma.py_docs.md)

### `original_max_seq_len`

Occurrences: 1

Context: ...hed = config.max_position_embeddings         self.original_max_seq_len = config.max_position_embeddings          self.co...

[View in documentation](modeling_t5gemma.py_docs.md)

### `out_proj`

Occurrences: 16

Context: ...n.Dropout(p=classifier_dropout_rate)         self.out_proj = nn.Linear(hidden_size, num_labels)      def for...

[View in documentation](modeling_t5gemma.py_docs.md)

### `output_hidden_states`

Occurrences: 1

Context: ..._outputs.hidden_states             if kwargs.get("output_hidden_states", False)             else (decoder_outputs.last_h...

[View in documentation](modeling_t5gemma.py_docs.md)

### `pad_token_id`

Occurrences: 19

Context: ...s the decoder_start_token_id, and handles         pad_token_id replacement for labels that were -100.         Th...

[View in documentation](modeling_t5gemma.py_docs.md)

### `padding_idx`

Occurrences: 4

Context: ...g):         super().__init__(config)         self.padding_idx = config.pad_token_id         self.vocab_size = c...

[View in documentation](modeling_t5gemma.py_docs.md)

### `past_key_values`

Occurrences: 44

Context: ...tion_mask: Optional[torch.Tensor] = None,         past_key_values: Optional[Cache] = None,         cache_position: ...

[View in documentation](modeling_t5gemma.py_docs.md)

### `past_seen_tokens`

Occurrences: 3

Context: ...))         if cache_position is None:             past_seen_tokens = past_key_values.get_seq_length() if past_key_va...

[View in documentation](modeling_t5gemma.py_docs.md)

### `pooled_logits`

Occurrences: 4

Context: ...ion with `inputs_embeds.`"             )          pooled_logits = logits[torch.arange(batch_size, device=logits.d...

[View in documentation](modeling_t5gemma.py_docs.md)

### `position_embeddings`

Occurrences: 12

Context: ...elf,         hidden_states: torch.Tensor,         position_embeddings: Optional[tuple[torch.Tensor, torch.Tensor]] = No...

[View in documentation](modeling_t5gemma.py_docs.md)

### `position_ids`

Occurrences: 52

Context: ...ypes (e.g. dynamic rope)     def forward(self, x, position_ids):         inv_freq_expanded = self.inv_freq[None,...

[View in documentation](modeling_t5gemma.py_docs.md)

### `position_ids_expanded`

Occurrences: 2

Context: ...osition_ids.shape[0], -1, 1).to(x.device)         position_ids_expanded = position_ids[:, None, :].float()          devic...

[View in documentation](modeling_t5gemma.py_docs.md)

### `post_cross_attn_layernorm`

Occurrences: 2

Context: ...idden_size, eps=config.rms_norm_eps)         self.post_cross_attn_layernorm = T5GemmaRMSNorm(config.hidden_size, eps=config.r...

[View in documentation](modeling_t5gemma.py_docs.md)

### `post_feedforward_layernorm`

Occurrences: 4

Context: ...idden_size, eps=config.rms_norm_eps)         self.post_feedforward_layernorm = T5GemmaRMSNorm(config.hidden_size, eps=config.r...

[View in documentation](modeling_t5gemma.py_docs.md)

### `post_init`

Occurrences: 7

Context: ...e weights and apply final processing         self.post_init()      @check_model_inputs()     def forward(    ...

[View in documentation](modeling_t5gemma.py_docs.md)

### `post_self_attn_layernorm`

Occurrences: 4

Context: ...idden_size, eps=config.rms_norm_eps)         self.post_self_attn_layernorm = T5GemmaRMSNorm(config.hidden_size, eps=config.r...

[View in documentation](modeling_t5gemma.py_docs.md)

### `pre_cross_attn_layernorm`

Occurrences: 2

Context: ...(config=config, layer_idx=layer_idx)         self.pre_cross_attn_layernorm = T5GemmaRMSNorm(config.hidden_size, eps=config.r...

[View in documentation](modeling_t5gemma.py_docs.md)

### `pre_feedforward_layernorm`

Occurrences: 4

Context: ...       self.mlp = T5GemmaMLP(config)         self.pre_feedforward_layernorm = T5GemmaRMSNorm(config.hidden_size, eps=config.r...

[View in documentation](modeling_t5gemma.py_docs.md)

### `pre_self_attn_layernorm`

Occurrences: 4

Context: ...      layer_idx=layer_idx,         )         self.pre_self_attn_layernorm = T5GemmaRMSNorm(config.hidden_size, eps=config.r...

[View in documentation](modeling_t5gemma.py_docs.md)

### `prepare_decoder_input_ids_from_labels`

Occurrences: 1

Context: ...er_outputs.encoder_attentions,         )      def prepare_decoder_input_ids_from_labels(self, labels: torch.Tensor):         return self....

[View in documentation](modeling_t5gemma.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ... ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...utils import TransformersKw...

[View in documentation](modeling_t5gemma.py_docs.md)

### `q_embed`

Occurrences: 2

Context: ...e_dim)     sin = sin.unsqueeze(unsqueeze_dim)     q_embed = (q * cos) + (rotate_half(q) * sin)     k_embed ...

[View in documentation](modeling_t5gemma.py_docs.md)

### `q_idx`

Occurrences: 4

Context: ...    def inner_mask(batch_idx: int, head_idx: int, q_idx: int, kv_idx: int) -> bool:         if attention_...

[View in documentation](modeling_t5gemma.py_docs.md)

### `q_proj`

Occurrences: 4

Context: ... self.is_causal = config.is_decoder          self.q_proj = nn.Linear(             config.hidden_size, conf...

[View in documentation](modeling_t5gemma.py_docs.md)

### `query_pre_attn_scalar`

Occurrences: 2

Context: ...num_key_value_heads         self.scaling = config.query_pre_attn_scalar**-0.5         self.attention_dropout = self.confi...

[View in documentation](modeling_t5gemma.py_docs.md)

### `query_states`

Occurrences: 6

Context: ...hape = (*input_shape, -1, self.head_dim)          query_states = self.q_proj(hidden_states).view(hidden_shape).t...

[View in documentation](modeling_t5gemma.py_docs.md)

### `register_buffer`

Occurrences: 2

Context: ...):     inv_freq: torch.Tensor  # fix linting for `register_buffer`      def __init__(self, config: T5GemmaConfig, d...

[View in documentation](modeling_t5gemma.py_docs.md)

### `repeat_interleave`

Occurrences: 1

Context: ...nsor:     """     This is the equivalent of torch.repeat_interleave(x, dim=1, repeats=n_rep). The hidden states go fr...

[View in documentation](modeling_t5gemma.py_docs.md)

### `repeat_kv`

Occurrences: 3

Context: ..._half(k) * sin)     return q_embed, k_embed   def repeat_kv(hidden_states: torch.Tensor, n_rep: int) -> torch...

[View in documentation](modeling_t5gemma.py_docs.md)

### `rms_norm_eps`

Occurrences: 12

Context: ...m = T5GemmaRMSNorm(config.hidden_size, eps=config.rms_norm_eps)         self.post_self_attn_layernorm = T5GemmaR...

[View in documentation](modeling_t5gemma.py_docs.md)

### `rope_init_fn`

Occurrences: 3

Context: ... self.config.rope_parameters["rope_type"]         rope_init_fn: Callable = self.compute_default_rope_parameters ...

[View in documentation](modeling_t5gemma.py_docs.md)

### `rope_parameters`

Occurrences: 2

Context: ...ig = config          self.rope_type = self.config.rope_parameters["rope_type"]         rope_init_fn: Callable = sel...

[View in documentation](modeling_t5gemma.py_docs.md)

### `rope_theta`

Occurrences: 1

Context: ...       """         base = config.rope_parameters["rope_theta"]         dim = getattr(config, "head_dim", None)...

[View in documentation](modeling_t5gemma.py_docs.md)

### `rope_type`

Occurrences: 4

Context: ...dings          self.config = config          self.rope_type = self.config.rope_parameters["rope_type"]       ...

[View in documentation](modeling_t5gemma.py_docs.md)

### `rotary_emb`

Occurrences: 4

Context: ...ut = nn.Dropout(config.dropout_rate)         self.rotary_emb = T5GemmaRotaryEmbedding(config=config)          ...

[View in documentation](modeling_t5gemma.py_docs.md)

### `rotate_half`

Occurrences: 3

Context: ...os.to(dtype=x.dtype), sin.to(dtype=x.dtype)   def rotate_half(x):     """Rotates half the hidden dims of the in...

[View in documentation](modeling_t5gemma.py_docs.md)

### `self_attention_cache`

Occurrences: 2

Context: ..._ids,             past_key_values=past_key_values.self_attention_cache if past_key_values is not None else None,        ...

[View in documentation](modeling_t5gemma.py_docs.md)

### `self_attn`

Occurrences: 5

Context: ...ype = config.layer_types[layer_idx]          self.self_attn = T5GemmaSelfAttention(             config=config...

[View in documentation](modeling_t5gemma.py_docs.md)

### `self_attn_mask_mapping`

Occurrences: 6

Context: ...f.config.pad_token_id)          if not isinstance(self_attn_mask_mapping := attention_mask, dict):             mask_kwargs...

[View in documentation](modeling_t5gemma.py_docs.md)

### `seq_len`

Occurrences: 5

Context: ... device: Optional["torch.device"] = None,         seq_len: Optional[int] = None,     ) -> tuple["torch.Tens...

[View in documentation](modeling_t5gemma.py_docs.md)

### `sequence_length`

Occurrences: 1

Context: ...labels (`torch.LongTensor` of shape `(batch_size, sequence_length)`, *optional*):             Labels for computing ...

[View in documentation](modeling_t5gemma.py_docs.md)

### `set_input_embeddings`

Occurrences: 8

Context: ...turn self.encoder.get_input_embeddings()      def set_input_embeddings(self, new_embeddings):         return self.encode...

[View in documentation](modeling_t5gemma.py_docs.md)

### `set_output_embeddings`

Occurrences: 1

Context: ... "ForMaskedLM"          self.post_init()      def set_output_embeddings(self, new_embeddings):         self.lm_head.out_p...

[View in documentation](modeling_t5gemma.py_docs.md)

### `shifted_input_ids`

Occurrences: 6

Context: .... ")          # shift inputs to the right         shifted_input_ids = input_ids.new_zeros(input_ids.shape)         sh...

[View in documentation](modeling_t5gemma.py_docs.md)

### `shifting`

Occurrences: 1

Context: ...ds is None:             # get decoder inputs from shifting lm labels to the right             decoder_input_...

[View in documentation](modeling_t5gemma.py_docs.md)

### `slice_indices`

Occurrences: 2

Context: ...to float if we are not computing the loss         slice_indices = slice(-logits_to_keep, None) if isinstance(logi...

[View in documentation](modeling_t5gemma.py_docs.md)

### `sliding_attention`

Occurrences: 3

Context: ...ow = config.sliding_window if self.layer_type == "sliding_attention" else None      def forward(         self,       ...

[View in documentation](modeling_t5gemma.py_docs.md)

### `sliding_window`

Occurrences: 9

Context: ...= self.config.attn_logit_softcapping         self.sliding_window = config.sliding_window if self.layer_type == "sl...

[View in documentation](modeling_t5gemma.py_docs.md)

### `sliding_window_bidirectional_mask_function`

Occurrences: 2

Context: ..._idx].to(torch.bool)      return inner_mask   def sliding_window_bidirectional_mask_function(sliding_window: int) -> Callable:     """     Thi...

[View in documentation](modeling_t5gemma.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...T5GemmaConfig     base_model_prefix = "model"     supports_gradient_checkpointing = True     _no_split_modules = ["T5GemmaEncoderLa...

[View in documentation](modeling_t5gemma.py_docs.md)

### `tie_word_embeddings`

Occurrences: 1

Context: ...e, T5GemmaLMHead):             if not self.config.tie_word_embeddings:                 scale = module.out_proj.weight.s...

[View in documentation](modeling_t5gemma.py_docs.md)

### `token_ids`

Occurrences: 3

Context: ...er_mask   def make_default_2d_attention_mask(     token_ids: Optional[torch.LongTensor],     hidden_states: t...

[View in documentation](modeling_t5gemma.py_docs.md)

### `token_indices`

Occurrences: 2

Context: ...en_id).to(logits.device, torch.int32)             token_indices = torch.arange(input_ids.shape[-1], device=logits...

[View in documentation](modeling_t5gemma.py_docs.md)

### `torch`

Occurrences: 151

Context: ...llable from typing import Optional, Union  import torch import torch.nn as nn  from ... import initializa...

[View in documentation](modeling_t5gemma.py_docs.md)

### `torch.nn`

Occurrences: 1

Context: ...yping import Optional, Union  import torch import torch.nn as nn  from ... import initialization as init fro...

[View in documentation](modeling_t5gemma.py_docs.md)

### `type_as`

Occurrences: 1

Context: ...(1.0 + self.weight.float())         return output.type_as(x)      def extra_repr(self):         return f"{t...

[View in documentation](modeling_t5gemma.py_docs.md)

### `typing`

Occurrences: 1

Context: ...icense. from collections.abc import Callable from typing import Optional, Union  import torch import torch...

[View in documentation](modeling_t5gemma.py_docs.md)

### `unsqueeze_dim`

Occurrences: 7

Context: ...rotary_pos_emb(q, k, cos, sin, position_ids=None, unsqueeze_dim=1):     """Applies Rotary Position Embedding to t...

[View in documentation](modeling_t5gemma.py_docs.md)

### `up_proj`

Occurrences: 2

Context: ... self.intermediate_size, bias=False)         self.up_proj = nn.Linear(self.hidden_size, self.intermediate_s...

[View in documentation](modeling_t5gemma.py_docs.md)

### `use_cache`

Occurrences: 16

Context: ...es: Optional[EncoderDecoderCache] = None,         use_cache: Optional[bool] = False,         cache_position: ...

[View in documentation](modeling_t5gemma.py_docs.md)

### `v_proj`

Occurrences: 4

Context: ...bias=config.attention_bias         )         self.v_proj = nn.Linear(             config.hidden_size, conf...

[View in documentation](modeling_t5gemma.py_docs.md)

### `value_states`

Occurrences: 11

Context: ...= repeat_kv(key, module.num_key_value_groups)     value_states = repeat_kv(value, module.num_key_value_groups)  ...

[View in documentation](modeling_t5gemma.py_docs.md)

### `vocab_size`

Occurrences: 14

Context: ...sks."""      def __init__(self, hidden_size: int, vocab_size: int, bias: bool = False):         super().__init...

[View in documentation](modeling_t5gemma.py_docs.md)

### `warning_once`

Occurrences: 1

Context: ...       last_non_pad_token = -1             logger.warning_once(                 f"{self.__class__.__name__} will...

[View in documentation](modeling_t5gemma.py_docs.md)

