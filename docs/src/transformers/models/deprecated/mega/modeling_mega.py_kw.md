# Keywords: modeling_mega.py

**File**: `src/transformers/models/deprecated/mega/modeling_mega.py`
**Keywords extracted**: 346

---

## Keyword Index

### `ACT2FN`

Occurrences: 6

Context: ...nitialization as init from ....activations import ACT2FN from ....cache_utils import Cache from ....modeli...

[View in documentation](modeling_mega.py_docs.md)

### `AutoConfig`

Occurrences: 2

Context: ...ansformers import AutoTokenizer, MegaForCausalLM, AutoConfig         >>> import torch          >>> tokenizer =...

[View in documentation](modeling_mega.py_docs.md)

### `AutoTokenizer`

Occurrences: 3

Context: ...ary.              Indices can be obtained using [`AutoTokenizer`]. See [`PreTrainedTokenizer.encode`] and        ...

[View in documentation](modeling_mega.py_docs.md)

### `BCEWithLogitsLoss`

Occurrences: 2

Context: ...al as F from torch import nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELoss  from .... import init...

[View in documentation](modeling_mega.py_docs.md)

### `BaseModelOutputWithPoolingAndCrossAttentions`

Occurrences: 4

Context: ...port Cache from ....modeling_outputs import (     BaseModelOutputWithPoolingAndCrossAttentions,     CausalLMOutputWithCrossAttentions,     Maske...

[View in documentation](modeling_mega.py_docs.md)

### `BatchNorm`

Occurrences: 1

Context: ...put.dim() != 3:                 raise ValueError("BatchNorm inputs must be exactly 3-dimensional")           ...

[View in documentation](modeling_mega.py_docs.md)

### `Cache`

Occurrences: 6

Context: ...vations import ACT2FN from ....cache_utils import Cache from ....modeling_outputs import (     BaseModelO...

[View in documentation](modeling_mega.py_docs.md)

### `CrossEntropyLoss`

Occurrences: 7

Context: ...import nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELoss  from .... import initialization as init...

[View in documentation](modeling_mega.py_docs.md)

### `FloatTensor`

Occurrences: 51

Context: ...      self.register_buffer("_float_tensor", torch.FloatTensor([0.0]))      @staticmethod     def get_sinusoid_e...

[View in documentation](modeling_mega.py_docs.md)

### `Hugging`

Occurrences: 3

Context: ...rdized         causal attention mask. Expects the Hugging Face standard attention mask paradigm: 1 for not ...

[View in documentation](modeling_mega.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...g=utf-8 # Copyright 2023 The Mega Authors and The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](modeling_mega.py_docs.md)

### `LayerNorm`

Occurrences: 2

Context: ...m_type == "layernorm":             self.norm = nn.LayerNorm(embedding_dim, eps, elementwise_affine=affine)   ...

[View in documentation](modeling_mega.py_docs.md)

### `LongTensor`

Occurrences: 37

Context: ...FT convolution             attention_mask (`torch.LongTensor` of shape `(batch_size, sequence_length)`, *optio...

[View in documentation](modeling_mega.py_docs.md)

### `MegaBlock`

Occurrences: 2

Context: ... self.norm(output)          return output   class MegaBlock(nn.Module):     def __init__(self, config: MegaCo...

[View in documentation](modeling_mega.py_docs.md)

### `MegaClassificationHead`

Occurrences: 2

Context: ...dd_pooling_layer=False)         self.classifier = MegaClassificationHead(config)          # Initialize weights and apply f...

[View in documentation](modeling_mega.py_docs.md)

### `MegaConfig`

Occurrences: 19

Context: ...urn_docstrings, ) from .configuration_mega import MegaConfig   logger = logging.get_logger(__name__)  _CHECKPO...

[View in documentation](modeling_mega.py_docs.md)

### `MegaDropout`

Occurrences: 9

Context: ...y_alpha, rotary_beta)         return bias   class MegaDropout(nn.Module):     """     A unified class for stand...

[View in documentation](modeling_mega.py_docs.md)

### `MegaEmbeddings`

Occurrences: 2

Context: ...-wikitext" _CONFIG_FOR_DOC = "MegaConfig"   class MegaEmbeddings(nn.Module):     """     Mega's basic implementati...

[View in documentation](modeling_mega.py_docs.md)

### `MegaForCausalLM`

Occurrences: 5

Context: ...CLM fine-tuning.""", MEGA_START_DOCSTRING ) class MegaForCausalLM(MegaPreTrainedModel):     _tied_weights_keys = {"...

[View in documentation](modeling_mega.py_docs.md)

### `MegaForMaskedLM`

Occurrences: 3

Context: ...ing` head on top.""", MEGA_START_DOCSTRING) class MegaForMaskedLM(MegaPreTrainedModel):     _tied_weights_keys = {"...

[View in documentation](modeling_mega.py_docs.md)

### `MegaForMultipleChoice`

Occurrences: 2

Context: ...tasks.     """,     MEGA_START_DOCSTRING, ) class MegaForMultipleChoice(MegaPreTrainedModel):     def __init__(self, conf...

[View in documentation](modeling_mega.py_docs.md)

### `MegaForQuestionAnswering`

Occurrences: 2

Context: ...its`).     """,     MEGA_START_DOCSTRING, ) class MegaForQuestionAnswering(MegaPreTrainedModel):     def __init__(self, conf...

[View in documentation](modeling_mega.py_docs.md)

### `MegaForSequenceClassification`

Occurrences: 2

Context: ...tasks.     """,     MEGA_START_DOCSTRING, ) class MegaForSequenceClassification(MegaPreTrainedModel):     def __init__(self, conf...

[View in documentation](modeling_mega.py_docs.md)

### `MegaForTokenClassification`

Occurrences: 2

Context: ...tasks.     """,     MEGA_START_DOCSTRING, ) class MegaForTokenClassification(MegaPreTrainedModel):     def __init__(self, conf...

[View in documentation](modeling_mega.py_docs.md)

### `MegaGatedCrossAttention`

Occurrences: 2

Context: ...            return gated_ema_output, None   class MegaGatedCrossAttention(nn.Module):     """     Gated Structured State At...

[View in documentation](modeling_mega.py_docs.md)

### `MegaModel`

Occurrences: 8

Context: ... head on top.",     MEGA_START_DOCSTRING, ) class MegaModel(MegaPreTrainedModel):     """      The model can ...

[View in documentation](modeling_mega.py_docs.md)

### `MegaMovingAverageGatedAttention`

Occurrences: 4

Context: ...ated_cross_value)          return outputs   class MegaMovingAverageGatedAttention(nn.Module):     """     Pure PyTorch implementati...

[View in documentation](modeling_mega.py_docs.md)

### `MegaMultiDimensionDampedEma`

Occurrences: 4

Context: ...else:             return self.norm(input)   class MegaMultiDimensionDampedEma(nn.Module):     """     Mega's Exponential Moving...

[View in documentation](modeling_mega.py_docs.md)

### `MegaNormalizedFeedForwardNetwork`

Occurrences: 2

Context: ..._ema_state)          return return_values   class MegaNormalizedFeedForwardNetwork(nn.Module):     """     Normalized feed-forward n...

[View in documentation](modeling_mega.py_docs.md)

### `MegaPooler`

Occurrences: 2

Context: ...ng_roberta.RobertaPooler with Roberta->Mega class MegaPooler(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_mega.py_docs.md)

### `MegaPreTrainedModel`

Occurrences: 9

Context: ...oled_output)         return pooled_output   class MegaPreTrainedModel(PreTrainedModel):     """     An abstract class t...

[View in documentation](modeling_mega.py_docs.md)

### `MegaRMSNorm`

Occurrences: 3

Context: ...pout_probability, training=self.training)   class MegaRMSNorm(nn.Module):     """     RMSNorm used in Mega impl...

[View in documentation](modeling_mega.py_docs.md)

### `MegaRotaryRelativePositionalBias`

Occurrences: 6

Context: ... = tile[:, start:end]         return tile   class MegaRotaryRelativePositionalBias(nn.Module):     """     Rotary relative bias for ...

[View in documentation](modeling_mega.py_docs.md)

### `MegaScaleNorm`

Occurrences: 3

Context: ...s}, eps={self.eps}, affine={self.affine}"   class MegaScaleNorm(nn.Module):     """     Scale normalization intro...

[View in documentation](modeling_mega.py_docs.md)

### `MegaSequenceNorm`

Occurrences: 4

Context: ..._square + self.eps)         return output   class MegaSequenceNorm(nn.Module):     """     A wrapper class for vario...

[View in documentation](modeling_mega.py_docs.md)

### `MegaSimpleRelativePositionalBias`

Occurrences: 4

Context: ...= inputs_embeds         return embeddings   class MegaSimpleRelativePositionalBias(nn.Module):     """     Simple relative positiona...

[View in documentation](modeling_mega.py_docs.md)

### `ModelOutput`

Occurrences: 1

Context: ...:             Whether or not to return a [`~utils.ModelOutput`] instead of a plain tuple. """   @add_start_docs...

[View in documentation](modeling_mega.py_docs.md)

### `ModuleList`

Occurrences: 1

Context: ...= MegaEmbeddings(config)         self.layers = nn.ModuleList([MegaBlock(config) for _ in range(config.num_hidd...

[View in documentation](modeling_mega.py_docs.md)

### `MultipleChoiceModelOutput`

Occurrences: 4

Context: ...utputWithCrossAttentions,     MaskedLMOutput,     MultipleChoiceModelOutput,     QuestionAnsweringModelOutput,     SequenceCl...

[View in documentation](modeling_mega.py_docs.md)

### `Optional`

Occurrences: 84

Context: ...ch MEGA model."""  import math from typing import Optional, Union  import torch import torch.nn.functional a...

[View in documentation](modeling_mega.py_docs.md)

### `PreTrainedModel`

Occurrences: 4

Context: ...lassifierOutput, ) from ....modeling_utils import PreTrainedModel from ....utils import (     add_code_sample_docst...

[View in documentation](modeling_mega.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 2

Context: ...es can be obtained using [`AutoTokenizer`]. See [`PreTrainedTokenizer.encode`] and             [`PreTrainedTokenizer.__...

[View in documentation](modeling_mega.py_docs.md)

### `PyTorch`

Occurrences: 5

Context: ...rmissions and # limitations under the License. """PyTorch MEGA model."""  import math from typing import Op...

[View in documentation](modeling_mega.py_docs.md)

### `QuestionAnsweringModelOutput`

Occurrences: 4

Context: ...askedLMOutput,     MultipleChoiceModelOutput,     QuestionAnsweringModelOutput,     SequenceClassifierOutput,     TokenClassifie...

[View in documentation](modeling_mega.py_docs.md)

### `RoBERTa`

Occurrences: 2

Context: ...ddings, so this is a stripped-down version of     RoBERTa's embeddings which optionally includes token type...

[View in documentation](modeling_mega.py_docs.md)

### `RoFormer`

Occurrences: 1

Context: ...nal information; similar in concept to RoPE (i.e. RoFormer) but taken from the Mega     repo due to differen...

[View in documentation](modeling_mega.py_docs.md)

### `RobertaClassificationHead`

Occurrences: 1

Context: ...from transformers.models.roberta.modeling_roberta.RobertaClassificationHead with Roberta->Mega class MegaClassificationHead(n...

[View in documentation](modeling_mega.py_docs.md)

### `RobertaPooler`

Occurrences: 1

Context: ...from transformers.models.roberta.modeling_roberta.RobertaPooler with Roberta->Mega class MegaPooler(nn.Module):  ...

[View in documentation](modeling_mega.py_docs.md)

### `RocStories`

Occurrences: 1

Context: ... of the pooled output and a     softmax) e.g. for RocStories/SWAG tasks.     """,     MEGA_START_DOCSTRING, ) ...

[View in documentation](modeling_mega.py_docs.md)

### `RuntimeError`

Occurrences: 2

Context: ...if config.hidden_size % 2 != 0:             raise RuntimeError("Rotary positional bias requires `hidden_size` to...

[View in documentation](modeling_mega.py_docs.md)

### `SequenceClassifierOutput`

Occurrences: 4

Context: ...odelOutput,     QuestionAnsweringModelOutput,     SequenceClassifierOutput,     TokenClassifierOutput, ) from ....modeling_u...

[View in documentation](modeling_mega.py_docs.md)

### `SyncBatchNorm`

Occurrences: 1

Context: ...pe == "syncbatchnorm":             self.norm = nn.SyncBatchNorm(embedding_dim, eps=eps, affine=affine)         el...

[View in documentation](modeling_mega.py_docs.md)

### `TokenClassifierOutput`

Occurrences: 4

Context: ...ingModelOutput,     SequenceClassifierOutput,     TokenClassifierOutput, ) from ....modeling_utils import PreTrainedModel...

[View in documentation](modeling_mega.py_docs.md)

### `ValueError`

Occurrences: 25

Context: ...e) and (inputs_embeds is None):             raise ValueError("Must provide one of input_ids or inputs_embeds")...

[View in documentation](modeling_mega.py_docs.md)

### `__init__`

Occurrences: 42

Context: ... optionally includes token types     """      def __init__(self, config: MegaConfig):         super().__init...

[View in documentation](modeling_mega.py_docs.md)

### `_compute_efficient_ema_kernel`

Occurrences: 3

Context: ...damping_factor, previous_timestep_weight      def _compute_efficient_ema_kernel(self, length: int):         # computes the kernel...

[View in documentation](modeling_mega.py_docs.md)

### `_compute_ema_coefficients`

Occurrences: 4

Context: ...ernel = None         self._coeffs = None      def _compute_ema_coefficients(self):         self._coeffs = None         # conv...

[View in documentation](modeling_mega.py_docs.md)

### `_init_weights`

Occurrences: 1

Context: ...ageGatedAttention"]      @torch.no_grad()     def _init_weights(self, module):         """Initialize the weights"...

[View in documentation](modeling_mega.py_docs.md)

### `act_fn`

Occurrences: 1

Context: ...hidden_dim = config.nffn_hidden_size         self.act_fn = config.activation         self.activation = ACT...

[View in documentation](modeling_mega.py_docs.md)

### `add_code_sample_docstrings`

Occurrences: 7

Context: ...mport PreTrainedModel from ....utils import (     add_code_sample_docstrings,     add_start_docstrings,     add_start_docstrin...

[View in documentation](modeling_mega.py_docs.md)

### `add_cross_attention`

Occurrences: 7

Context: ... self.is_decoder = config.is_decoder         self.add_cross_attention = config.add_cross_attention         if self.add_...

[View in documentation](modeling_mega.py_docs.md)

### `add_lm_hidden_dense_layer`

Occurrences: 2

Context: ...nfig, add_pooling_layer=False)          if config.add_lm_hidden_dense_layer:             self.dense = nn.Linear(config.hidden...

[View in documentation](modeling_mega.py_docs.md)

### `add_pooling_layer`

Occurrences: 7

Context: ...  """      def __init__(self, config: MegaConfig, add_pooling_layer=True):         super().__init__(config)         s...

[View in documentation](modeling_mega.py_docs.md)

### `add_start_docstrings`

Occurrences: 8

Context: ...tils import (     add_code_sample_docstrings,     add_start_docstrings,     add_start_docstrings_to_model_forward,     l...

[View in documentation](modeling_mega.py_docs.md)

### `add_start_docstrings_to_model_forward`

Occurrences: 8

Context: ..._sample_docstrings,     add_start_docstrings,     add_start_docstrings_to_model_forward,     logging,     replace_return_docstrings, ) fr...

[View in documentation](modeling_mega.py_docs.md)

### `add_token_type_embeddings`

Occurrences: 2

Context: ...d_token_id)         self.use_token_types = config.add_token_type_embeddings         if self.use_token_types:             self...

[View in documentation](modeling_mega.py_docs.md)

### `additive_causal_mask`

Occurrences: 4

Context: ...)         if causal_mask is not None:             additive_causal_mask = torch.zeros_like(causal_mask, dtype=qk.dtype)  ...

[View in documentation](modeling_mega.py_docs.md)

### `all_cross_attentions`

Occurrences: 4

Context: ...tions = () if output_attentions else None         all_cross_attentions = () if output_attentions and self.config.add_cro...

[View in documentation](modeling_mega.py_docs.md)

### `all_hidden_states`

Occurrences: 4

Context: ...0, 1)          # pass through mega layers         all_hidden_states = (embedding_output,) if output_hidden_states els...

[View in documentation](modeling_mega.py_docs.md)

### `all_self_attentions`

Occurrences: 4

Context: ...utput,) if output_hidden_states else None         all_self_attentions = () if output_attentions else None         all_c...

[View in documentation](modeling_mega.py_docs.md)

### `attention_activation`

Occurrences: 8

Context: ...ion = ACT2FN[self.config.activation]         self.attention_activation = self.config.attention_activation         self.s...

[View in documentation](modeling_mega.py_docs.md)

### `attention_dropout`

Occurrences: 4

Context: ...ttention dropout is standard dropout         self.attention_dropout = MegaDropout(self.config.attention_probs_dropout...

[View in documentation](modeling_mega.py_docs.md)

### `attention_function`

Occurrences: 2

Context: ...   self.softmax = nn.Softmax(dim=-1)         self.attention_function = (             self.softmax_attention if self.co...

[View in documentation](modeling_mega.py_docs.md)

### `attention_gate`

Occurrences: 2

Context: ...ther for gating self-attention         query_key, attention_gate = torch.split(             query_key_gates, [self...

[View in documentation](modeling_mega.py_docs.md)

### `attention_mask`

Occurrences: 40

Context: ...ef forward(         self,         inputs,         attention_mask: Optional[torch.Tensor] = None,         prev_stat...

[View in documentation](modeling_mega.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 2

Context: ... self.attention_dropout = MegaDropout(self.config.attention_probs_dropout_prob, is_featurewise=False)          self.prenorm = se...

[View in documentation](modeling_mega.py_docs.md)

### `attention_query`

Occurrences: 6

Context: ...et below prior to residual connection         # - attention_query is the part that is passed to the attention funct...

[View in documentation](modeling_mega.py_docs.md)

### `attn_weights`

Occurrences: 23

Context: ...y, key.transpose(1, 2)) / lengths + bias          attn_weights = ACT2FN[self.attention_activation](qk).type_as(q...

[View in documentation](modeling_mega.py_docs.md)

### `b_param`

Occurrences: 3

Context: ...ter(torch.Tensor(1, self.embed_dim))         self.b_param = nn.Parameter(torch.Tensor(1, self.embed_dim))  ...

[View in documentation](modeling_mega.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...d     models.     """      config: MegaConfig     base_model_prefix = "mega"     supports_gradient_checkpointing = Fa...

[View in documentation](modeling_mega.py_docs.md)

### `batch_first`

Occurrences: 4

Context: ...se = is_featurewise      def forward(self, input, batch_first: bool = False):         if self.is_featurewise:  ...

[View in documentation](modeling_mega.py_docs.md)

### `batch_size`

Occurrences: 127

Context: ...e:             if batch_first:                 # (batch_size X sequence_length X feature_dimension)           ...

[View in documentation](modeling_mega.py_docs.md)

### `before_attn_fn`

Occurrences: 1

Context: ...ion are variable names, removing the unnecessary `before_attn_fn` and     `static_kv` arguments, and the stateful ...

[View in documentation](modeling_mega.py_docs.md)

### `buffered_token_type_ids`

Occurrences: 2

Context: ...attr(self, "token_type_ids"):                     buffered_token_type_ids = self.token_type_ids[:, : input_shape[1]]       ...

[View in documentation](modeling_mega.py_docs.md)

### `buffered_token_type_ids_expanded`

Occurrences: 2

Context: ...type_ids[:, : input_shape[1]]                     buffered_token_type_ids_expanded = buffered_token_type_ids.expand(input_shape[0], ...

[View in documentation](modeling_mega.py_docs.md)

### `cache_utils`

Occurrences: 1

Context: ... init from ....activations import ACT2FN from ....cache_utils import Cache from ....modeling_outputs import (  ...

[View in documentation](modeling_mega.py_docs.md)

### `causal_mask`

Occurrences: 23

Context: ...element_attention(self, query, key, padding_mask, causal_mask):         """         Apply element-wise attentio...

[View in documentation](modeling_mega.py_docs.md)

### `chunk_size`

Occurrences: 24

Context: ...itions = self.config.max_positions if self.config.chunk_size < 0 else self.config.chunk_size         self.rel_...

[View in documentation](modeling_mega.py_docs.md)

### `classifier_dropout`

Occurrences: 8

Context: ...egaModel(config, add_pooling_layer=False)         classifier_dropout = (             config.classifier_dropout if conf...

[View in documentation](modeling_mega.py_docs.md)

### `config_class`

Occurrences: 7

Context: ...ModelOutputWithPoolingAndCrossAttentions,         config_class=_CONFIG_FOR_DOC,     )     def forward(         s...

[View in documentation](modeling_mega.py_docs.md)

### `configuration_mega`

Occurrences: 1

Context: ...  logging,     replace_return_docstrings, ) from .configuration_mega import MegaConfig   logger = logging.get_logger(_...

[View in documentation](modeling_mega.py_docs.md)

### `convolved_sequence`

Occurrences: 2

Context: ...ch.fft.rfft(kernel.float(), n=2 * length)         convolved_sequence = torch.fft.irfft(inputs_fft * kernel_fft, n=2 * ...

[View in documentation](modeling_mega.py_docs.md)

### `create_extended_attention_mask_for_decoder`

Occurrences: 1

Context: ...ng, device=device)             causal_mask = self.create_extended_attention_mask_for_decoder(input_shape, temp_mask_for_extension)            ...

[View in documentation](modeling_mega.py_docs.md)

### `cross`

Occurrences: 34

Context: ...ptional[torch.Tensor]]:         """         Gated cross-attention used in Mega          Args:            ...

[View in documentation](modeling_mega.py_docs.md)

### `cross_attention_weights`

Occurrences: 2

Context: ...s[-2:] if use_cache else (None, None)             cross_attention_weights = cross_attn_outputs[1] if output_attentions else...

[View in documentation](modeling_mega.py_docs.md)

### `cross_attentions`

Occurrences: 3

Context: ...      attentions=all_self_attentions,             cross_attentions=all_cross_attentions,         )   @add_start_docs...

[View in documentation](modeling_mega.py_docs.md)

### `cross_attn`

Occurrences: 6

Context: ...el if cross attention is added")             self.cross_attn = MegaGatedCrossAttention(config)         else:  ...

[View in documentation](modeling_mega.py_docs.md)

### `cross_attn_outputs`

Occurrences: 4

Context: ...ut providing encoder hidden states")              cross_attn_outputs = self.cross_attn(                 query=new_hidd...

[View in documentation](modeling_mega.py_docs.md)

### `cross_attn_weights`

Occurrences: 3

Context: ...ence attends to every other token             - **cross_attn_weights** (*optional*, returned when `output_attentions=T...

[View in documentation](modeling_mega.py_docs.md)

### `cross_key`

Occurrences: 5

Context: ...n the source and target sequences             - **cross_key** (*optional*, returned when `use_cache=True`) `t...

[View in documentation](modeling_mega.py_docs.md)

### `cross_value`

Occurrences: 5

Context: ...next step of incremental decoding             - **cross_value** (*optional*, returned when `use_cache=True`) `t...

[View in documentation](modeling_mega.py_docs.md)

### `ctx_len`

Occurrences: 5

Context: ...   updated_cross_value = projected_value          ctx_len = projected_key.size(1)         # This is part of...

[View in documentation](modeling_mega.py_docs.md)

### `curr_len`

Occurrences: 2

Context: ...f_value = value             else:                 curr_len = key.size(1) % self.config.chunk_size           ...

[View in documentation](modeling_mega.py_docs.md)

### `current_decoder_cache`

Occurrences: 2

Context: ...mega_layer in enumerate(self.layers):             current_decoder_cache = past_key_values[i] if past_key_values is not No...

[View in documentation](modeling_mega.py_docs.md)

### `damping_factor`

Occurrences: 15

Context: ... else config.hidden_size         # renamed delta (damping_factor) and alpha (decay_factor) to be more descriptive ...

[View in documentation](modeling_mega.py_docs.md)

### `decay_factor`

Occurrences: 6

Context: ...      # renamed delta (damping_factor) and alpha (decay_factor) to be more descriptive of what the parameters ar...

[View in documentation](modeling_mega.py_docs.md)

### `decoder_input_ids`

Occurrences: 5

Context: ...sed, the user can optionally input only the last `decoder_input_ids` (those that             don't have their past ke...

[View in documentation](modeling_mega.py_docs.md)

### `documentation`

Occurrences: 2

Context: ...ts from [`PreTrainedModel`]. Check the superclass documentation for the generic methods the     library implement...

[View in documentation](modeling_mega.py_docs.md)

### `dropout_prob`

Occurrences: 4

Context: ...e          self.dropout = MegaDropout(self.config.dropout_prob, is_featurewise=self.config.use_feature_dropout) ...

[View in documentation](modeling_mega.py_docs.md)

### `dropout_probability`

Occurrences: 6

Context: ...ned here as well.     """      def __init__(self, dropout_probability, is_featurewise=False):         super().__init__(...

[View in documentation](modeling_mega.py_docs.md)

### `element_attention`

Occurrences: 4

Context: ...       self.softmax = nn.Softmax(dim=-1)      def element_attention(self, query, key, key_padding_mask, pidx):       ...

[View in documentation](modeling_mega.py_docs.md)

### `elementwise_affine`

Occurrences: 1

Context: ...     self.norm = nn.LayerNorm(embedding_dim, eps, elementwise_affine=affine)         elif norm_type == "scalenorm":   ...

[View in documentation](modeling_mega.py_docs.md)

### `ema_beta_range`

Occurrences: 1

Context: ...           torch.normal(mean=0.0, std=self.config.ema_beta_range, size=module.ema_expansion_matrix.shape)         ...

[View in documentation](modeling_mega.py_docs.md)

### `ema_delta_alpha_range`

Occurrences: 2

Context: ...(module.damping_factor, mean=0.0, std=self.config.ema_delta_alpha_range)                 init.normal_(module.decay_factor...

[View in documentation](modeling_mega.py_docs.md)

### `ema_expansion_matrix`

Occurrences: 7

Context: ...enamed gamma (kernel_projection_matrix) and beta (ema_expansion_matrix) respectively to avoid HF renaming         # thin...

[View in documentation](modeling_mega.py_docs.md)

### `ema_gamma_omega_range`

Occurrences: 2

Context: ...rnel_projection_matrix, mean=0.0, std=self.config.ema_gamma_omega_range)                 init.normal_(module.residual_wei...

[View in documentation](modeling_mega.py_docs.md)

### `ema_gate`

Occurrences: 2

Context: ...ne=self.config.norm_affine         )         self.ema_gate = MegaMultiDimensionDampedEma(config)          se...

[View in documentation](modeling_mega.py_docs.md)

### `ema_out`

Occurrences: 4

Context: ...alse; otherwise (batch_size, config.ndim)         ema_out, updated_ema_state = self.ema_gate(             i...

[View in documentation](modeling_mega.py_docs.md)

### `ema_output`

Occurrences: 10

Context: ...f.kernel_projection_matrix * self.scale)          ema_output = self.fft_convolution(inputs, kernel_proj, lengt...

[View in documentation](modeling_mega.py_docs.md)

### `ema_projection_size`

Occurrences: 21

Context: ...m = config.hidden_size         self.ndim = config.ema_projection_size         self.bidirectional = config.bidirectional...

[View in documentation](modeling_mega.py_docs.md)

### `ema_step`

Occurrences: 2

Context: ...ength)         return convolved_sequence      def ema_step(self, inputs, length, past_state=None):         i...

[View in documentation](modeling_mega.py_docs.md)

### `embed_dim`

Occurrences: 22

Context: ... of 2")         self.config = config         self.embed_dim = config.shared_representation_size         self....

[View in documentation](modeling_mega.py_docs.md)

### `embed_size_per_head`

Occurrences: 2

Context: ...ape `(batch_size, num_heads, sequence_length - 1, embed_size_per_head)`):             Contains precomputed key and valu...

[View in documentation](modeling_mega.py_docs.md)

### `embedding_dim`

Occurrences: 7

Context: ...  def get_sinusoid_embeddings(max_positions: int, embedding_dim: int):         half_dim = embedding_dim // 2     ...

[View in documentation](modeling_mega.py_docs.md)

### `embedding_layer`

Occurrences: 6

Context: ...onfig)         self.config = config          self.embedding_layer = MegaEmbeddings(config)         self.layers = nn...

[View in documentation](modeling_mega.py_docs.md)

### `embedding_output`

Occurrences: 3

Context: ...ngs (batch X sequence length X embed dim)         embedding_output = self.embedding_layer(             input_ids=inp...

[View in documentation](modeling_mega.py_docs.md)

### `encoder_attention_mask`

Occurrences: 14

Context: ...ates: Optional[torch.FloatTensor] = None,         encoder_attention_mask: Optional[torch.FloatTensor] = None,         past...

[View in documentation](modeling_mega.py_docs.md)

### `encoder_hidden_states`

Occurrences: 20

Context: ..._mask: Optional[torch.LongTensor] = None,         encoder_hidden_states: Optional[torch.FloatTensor] = None,         enco...

[View in documentation](modeling_mega.py_docs.md)

### `end_logits`

Occurrences: 7

Context: ...qa_outputs(sequence_output)         start_logits, end_logits = logits.split(1, dim=-1)         start_logits = ...

[View in documentation](modeling_mega.py_docs.md)

### `end_loss`

Occurrences: 2

Context: ...ss_fct(start_logits, start_positions)             end_loss = loss_fct(end_logits, end_positions)            ...

[View in documentation](modeling_mega.py_docs.md)

### `end_positions`

Occurrences: 9

Context: ...tions: Optional[torch.LongTensor] = None,         end_positions: Optional[torch.LongTensor] = None,         outpu...

[View in documentation](modeling_mega.py_docs.md)

### `expected_loss`

Occurrences: 1

Context: ...sk>",         expected_output="' Paris'",         expected_loss=0.1,     )     def forward(         self,        ...

[View in documentation](modeling_mega.py_docs.md)

### `expected_output`

Occurrences: 1

Context: ...s=_CONFIG_FOR_DOC,         mask="<mask>",         expected_output="' Paris'",         expected_loss=0.1,     )     ...

[View in documentation](modeling_mega.py_docs.md)

### `extra_repr`

Occurrences: 1

Context: ..._square + self.eps)         return input      def extra_repr(self):         return f"{self.num_features}, eps=...

[View in documentation](modeling_mega.py_docs.md)

### `feature_dimension`

Occurrences: 6

Context: ...                # (batch_size X sequence_length X feature_dimension)                 # -> (batch_size X feature_dimen...

[View in documentation](modeling_mega.py_docs.md)

### `fft_convolution`

Occurrences: 3

Context: ...  return self._kernel[..., :kernel_size]      def fft_convolution(self, inputs, kernel, length):         # this is ...

[View in documentation](modeling_mega.py_docs.md)

### `fft_len`

Occurrences: 4

Context: ...kernel = self.get_ema_kernel(seq_len)             fft_len = seq_len             s_index = 0             ker...

[View in documentation](modeling_mega.py_docs.md)

### `first_token_tensor`

Occurrences: 2

Context: ...rresponding         # to the first token.         first_token_tensor = hidden_states[:, 0]         pooled_output = sel...

[View in documentation](modeling_mega.py_docs.md)

### `flat_attention_mask`

Occurrences: 2

Context: ...) if token_type_ids is not None else None         flat_attention_mask = attention_mask.view(-1, attention_mask.size(-1)...

[View in documentation](modeling_mega.py_docs.md)

### `flat_input_ids`

Occurrences: 2

Context: ... is not None else inputs_embeds.shape[1]          flat_input_ids = input_ids.view(-1, input_ids.size(-1)) if input...

[View in documentation](modeling_mega.py_docs.md)

### `flat_inputs_embeds`

Occurrences: 2

Context: ...) if attention_mask is not None else None         flat_inputs_embeds = (             inputs_embeds.view(-1, inputs_emb...

[View in documentation](modeling_mega.py_docs.md)

### `flat_token_type_ids`

Occurrences: 2

Context: ...e(-1)) if input_ids is not None else None         flat_token_type_ids = token_type_ids.view(-1, token_type_ids.size(-1)...

[View in documentation](modeling_mega.py_docs.md)

### `forward`

Occurrences: 24

Context: ...  self.padding_idx = config.pad_token_id      def forward(self, input_ids=None, token_type_ids=None, inputs...

[View in documentation](modeling_mega.py_docs.md)

### `from_pretrained`

Occurrences: 4

Context: ...  configuration. Check out the [`~PreTrainedModel.from_pretrained`] method to load the model weights. """  MEGA_INP...

[View in documentation](modeling_mega.py_docs.md)

### `full_query`

Occurrences: 4

Context: ...f use_cache and (seq_len == 1) else None          full_query = query         if self.prenorm:             full...

[View in documentation](modeling_mega.py_docs.md)

### `gated_ema_output`

Occurrences: 2

Context: ...ce_length X batch_size X hidden_size)             gated_ema_output = F.silu(ema_output.permute(2, 0, 1) + residual) ...

[View in documentation](modeling_mega.py_docs.md)

### `get_ema_coefficients`

Occurrences: 3

Context: ...f.kernel_projection_matrix * self.scale)      def get_ema_coefficients(self):         if self.training:             retu...

[View in documentation](modeling_mega.py_docs.md)

### `get_ema_kernel`

Occurrences: 2

Context: ...cients()             return self._coeffs      def get_ema_kernel(self, length: int):         kernel_size = length ...

[View in documentation](modeling_mega.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ...m RoBERTa code)         self.post_init()      def get_input_embeddings(self):         return self.embedding_layer.word_e...

[View in documentation](modeling_mega.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...uration_mega import MegaConfig   logger = logging.get_logger(__name__)  _CHECKPOINT_FOR_DOC = "mnaylor/mega-ba...

[View in documentation](modeling_mega.py_docs.md)

### `get_output_embeddings`

Occurrences: 1

Context: ...inal processing         self.post_init()      def get_output_embeddings(self):         return self.mlm_head      def set_...

[View in documentation](modeling_mega.py_docs.md)

### `get_sinusoid_embeddings`

Occurrences: 3

Context: ...e, self.cosine = MegaRotaryRelativePositionalBias.get_sinusoid_embeddings(             config.max_positions, self.embed_dim...

[View in documentation](modeling_mega.py_docs.md)

### `h_proj`

Occurrences: 4

Context: ...shared_representation_size         )         self.h_proj = nn.Linear(self.config.hidden_size, self.config....

[View in documentation](modeling_mega.py_docs.md)

### `half_dim`

Occurrences: 3

Context: ...(max_positions: int, embedding_dim: int):         half_dim = embedding_dim // 2         emb = math.log(10000...

[View in documentation](modeling_mega.py_docs.md)

### `hidden_activation`

Occurrences: 6

Context: ...hidden_size, config.hidden_size)             self.hidden_activation = nn.Tanh()         else:             self.dense ...

[View in documentation](modeling_mega.py_docs.md)

### `hidden_dim`

Occurrences: 1

Context: ...it__()          self.config = config         self.hidden_dim = config.nffn_hidden_size         self.act_fn = c...

[View in documentation](modeling_mega.py_docs.md)

### `hidden_dropout`

Occurrences: 6

Context: ...ise=self.config.use_feature_dropout)         self.hidden_dropout = MegaDropout(             self.config.hidden_dro...

[View in documentation](modeling_mega.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 5

Context: ...en_dropout = MegaDropout(             self.config.hidden_dropout_prob, is_featurewise=self.config.use_feature_dropout  ...

[View in documentation](modeling_mega.py_docs.md)

### `hidden_size`

Occurrences: 86

Context: ...beddings = nn.Embedding(config.vocab_size, config.hidden_size, padding_idx=config.pad_token_id)         self.us...

[View in documentation](modeling_mega.py_docs.md)

### `hidden_states`

Occurrences: 33

Context: ...Config`]) and             inputs:             - **hidden_states** (`torch.FloatTensor` of shape `(sequence_length...

[View in documentation](modeling_mega.py_docs.md)

### `ignore_index`

Occurrences: 1

Context: ...d_index)              loss_fct = CrossEntropyLoss(ignore_index=ignored_index)             start_loss = loss_fct(...

[View in documentation](modeling_mega.py_docs.md)

### `ignore_mismatched_sizes`

Occurrences: 1

Context: ...     "mnaylor/mega-base-wikitext", config=config, ignore_mismatched_sizes=True         ... )          >>> inputs = tokenize...

[View in documentation](modeling_mega.py_docs.md)

### `ignored_index`

Occurrences: 4

Context: ...r model inputs, we ignore these terms             ignored_index = start_logits.size(1)             start_position...

[View in documentation](modeling_mega.py_docs.md)

### `index_fill_`

Occurrences: 1

Context: ...ema_projection_size, 2)))                     val.index_fill_(0, idx, -1.0)                 init.copy_(        ...

[View in documentation](modeling_mega.py_docs.md)

### `initialization`

Occurrences: 2

Context: ...Loss, CrossEntropyLoss, MSELoss  from .... import initialization as init from ....activations import ACT2FN from ....

[View in documentation](modeling_mega.py_docs.md)

### `initializer_range`

Occurrences: 6

Context: ...l_(module.rel_pos_bias, mean=0.0, std=self.config.initializer_range)         elif isinstance(module, MegaRotaryRelati...

[View in documentation](modeling_mega.py_docs.md)

### `input_ids`

Occurrences: 46

Context: ..._idx = config.pad_token_id      def forward(self, input_ids=None, token_type_ids=None, inputs_embeds=None):  ...

[View in documentation](modeling_mega.py_docs.md)

### `input_shape`

Occurrences: 14

Context: ...)         elif input_ids is not None:             input_shape = input_ids.size()             device = input_ids...

[View in documentation](modeling_mega.py_docs.md)

### `inputs_embeds`

Occurrences: 40

Context: ...orward(self, input_ids=None, token_type_ids=None, inputs_embeds=None):         if (input_ids is None) and (inputs...

[View in documentation](modeling_mega.py_docs.md)

### `inputs_fft`

Occurrences: 2

Context: ... FFT (fast Fourier transform) convolution         inputs_fft = torch.fft.rfft(inputs.float(), n=2 * length)   ...

[View in documentation](modeling_mega.py_docs.md)

### `intermediate_size`

Occurrences: 14

Context: ... = nn.Linear(self.config.hidden_size, self.config.intermediate_size)         self.mx_proj = nn.Linear(             se...

[View in documentation](modeling_mega.py_docs.md)

### `intermediate_state`

Occurrences: 3

Context: ...omes gating for self-attention output         # - intermediate_state -> added to weighted attention output, sent throu...

[View in documentation](modeling_mega.py_docs.md)

### `is_decoder`

Occurrences: 16

Context: ... sequence length must be 1         if self.config.is_decoder and (past_key_values is not None):             if...

[View in documentation](modeling_mega.py_docs.md)

### `is_featurewise`

Occurrences: 12

Context: ... """      def __init__(self, dropout_probability, is_featurewise=False):         super().__init__()         self.d...

[View in documentation](modeling_mega.py_docs.md)

### `k_proj`

Occurrences: 2

Context: ...e=self.config.norm_affine         )          self.k_proj = nn.Linear(self.config.hidden_size, self.config....

[View in documentation](modeling_mega.py_docs.md)

### `kernel_dim`

Occurrences: 28

Context: ... self.scale = math.sqrt(1.0 / self.ndim)          kernel_dim = 2 * config.hidden_size if self.bidirectional el...

[View in documentation](modeling_mega.py_docs.md)

### `kernel_fft`

Occurrences: 2

Context: ...ch.fft.rfft(inputs.float(), n=2 * length)         kernel_fft = torch.fft.rfft(kernel.float(), n=2 * length)   ...

[View in documentation](modeling_mega.py_docs.md)

### `kernel_proj`

Occurrences: 2

Context: ...tor * self.ema_expansion_matrix) * vander         kernel_proj = torch.einsum("dnl,dn->dl", kernel, self.kernel_...

[View in documentation](modeling_mega.py_docs.md)

### `kernel_projection_matrix`

Occurrences: 7

Context: ...rnel_dim, self.ndim, 1))         # renamed gamma (kernel_projection_matrix) and beta (ema_expansion_matrix) respectively to ...

[View in documentation](modeling_mega.py_docs.md)

### `kernel_size`

Occurrences: 11

Context: ...   def get_ema_kernel(self, length: int):         kernel_size = length if self.truncation is None else min(self...

[View in documentation](modeling_mega.py_docs.md)

### `key_padding_mask`

Occurrences: 19

Context: ...=-1)      def element_attention(self, query, key, key_padding_mask, pidx):         bsz, src_len, _ = key.size()     ...

[View in documentation](modeling_mega.py_docs.md)

### `last_hidden_state`

Occurrences: 1

Context: ...lOutputWithPoolingAndCrossAttentions(             last_hidden_state=hidden_states,             pooler_output=pooled_o...

[View in documentation](modeling_mega.py_docs.md)

### `lm_head`

Occurrences: 3

Context: ...(MegaPreTrainedModel):     _tied_weights_keys = {"lm_head.weight": "mega.embedding_layer.word_embeddings.we...

[View in documentation](modeling_mega.py_docs.md)

### `lm_loss`

Occurrences: 5

Context: ...n_scores = self.lm_head(sequence_output)          lm_loss = None         if labels is not None:            ...

[View in documentation](modeling_mega.py_docs.md)

### `logical_and`

Occurrences: 1

Context: ...1, keepdim=True)             padding_mask = torch.logical_and(padding_mask, ~padding_mask_all)             qk =...

[View in documentation](modeling_mega.py_docs.md)

### `loss_fct`

Occurrences: 18

Context: ...  labels = labels[:, 1:].contiguous()             loss_fct = CrossEntropyLoss()             lm_loss = loss_f...

[View in documentation](modeling_mega.py_docs.md)

### `masked_fill`

Occurrences: 3

Context: ...key_padding_mask is not None:             qk = qk.masked_fill((1 - key_padding_mask).unsqueeze(1).to(torch.bool...

[View in documentation](modeling_mega.py_docs.md)

### `masked_lm_loss`

Occurrences: 5

Context: ..._scores = self.mlm_head(sequence_output)          masked_lm_loss = None         if labels is not None:            ...

[View in documentation](modeling_mega.py_docs.md)

### `math`

Occurrences: 3

Context: ...er the License. """PyTorch MEGA model."""  import math from typing import Optional, Union  import torch ...

[View in documentation](modeling_mega.py_docs.md)

### `max_positions`

Occurrences: 15

Context: ...             "token_type_ids", torch.zeros(config.max_positions, dtype=torch.long).expand((1, -1)), persistent=Fa...

[View in documentation](modeling_mega.py_docs.md)

### `mean_square`

Occurrences: 4

Context: ...ht", None)      def forward(self, input):         mean_square = torch.mean(torch.square(input), dim=-1, keepdim...

[View in documentation](modeling_mega.py_docs.md)

### `mega_layer`

Occurrences: 4

Context: ...nit__()         self.seq_len_dim = 1         self.mega_layer = MegaMovingAverageGatedAttention(config)        ...

[View in documentation](modeling_mega.py_docs.md)

### `mega_outputs`

Occurrences: 9

Context: ...      mega_padding_mask = attention_mask          mega_outputs = self.mega_layer(             input=hidden_state...

[View in documentation](modeling_mega.py_docs.md)

### `mega_padding_mask`

Occurrences: 3

Context: ...ne) and (attention_mask is not None):             mega_padding_mask = attention_mask[:, -1].unsqueeze(-1)         els...

[View in documentation](modeling_mega.py_docs.md)

### `mlm_head`

Occurrences: 5

Context: ...(MegaPreTrainedModel):     _tied_weights_keys = {"mlm_head.weight": "mega.embedding_layer.word_embeddings.we...

[View in documentation](modeling_mega.py_docs.md)

### `model_kwargs`

Occurrences: 1

Context: ...ids, past_key_values=None, attention_mask=None, **model_kwargs):         input_shape = input_ids.shape         #...

[View in documentation](modeling_mega.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ...ACT2FN from ....cache_utils import Cache from ....modeling_outputs import (     BaseModelOutputWithPoolingAndCrossAt...

[View in documentation](modeling_mega.py_docs.md)

### `modeling_roberta`

Occurrences: 2

Context: ... outs   # copied from transformers.models.roberta.modeling_roberta.RobertaPooler with Roberta->Mega class MegaPooler...

[View in documentation](modeling_mega.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...fierOutput,     TokenClassifierOutput, ) from ....modeling_utils import PreTrainedModel from ....utils import (   ...

[View in documentation](modeling_mega.py_docs.md)

### `multi_label_classification`

Occurrences: 2

Context: ...:                     self.config.problem_type = "multi_label_classification"              if self.config.problem_type == "reg...

[View in documentation](modeling_mega.py_docs.md)

### `mx_proj`

Occurrences: 2

Context: ...size, self.config.intermediate_size)         self.mx_proj = nn.Linear(             self.config.hidden_size,...

[View in documentation](modeling_mega.py_docs.md)

### `n_chunks`

Occurrences: 10

Context: ...otherwise, split the sequences in the batch into `n_chunks` chunks of size `chunk_size`             if seq_l...

[View in documentation](modeling_mega.py_docs.md)

### `n_layers`

Occurrences: 2

Context: ...uple(tuple(torch.FloatTensor))` of length `config.n_layers` with each tuple having 4 tensors of shape `(batc...

[View in documentation](modeling_mega.py_docs.md)

### `new_embeddings`

Occurrences: 2

Context: ...elf.mlm_head      def set_output_embeddings(self, new_embeddings):         self.mlm_head = new_embeddings      @ad...

[View in documentation](modeling_mega.py_docs.md)

### `new_hidden_states`

Occurrences: 6

Context: ...          use_cache=use_cache,         )          new_hidden_states = mega_outputs[0]         self_key, self_value, s...

[View in documentation](modeling_mega.py_docs.md)

### `new_key_values`

Occurrences: 4

Context: ...tion_weights,)          if use_cache:             new_key_values = (                 self_key,                 sel...

[View in documentation](modeling_mega.py_docs.md)

### `new_ones`

Occurrences: 1

Context: ...k is None:             attention_mask = input_ids.new_ones(input_shape)          # cut decoder_input_ids if ...

[View in documentation](modeling_mega.py_docs.md)

### `next_decoder_cache`

Occurrences: 4

Context: ...self.config.add_cross_attention else None         next_decoder_cache = () if use_cache else None         for i, mega_l...

[View in documentation](modeling_mega.py_docs.md)

### `nffn_activation_dropout_prob`

Occurrences: 1

Context: ...en_dropout = MegaDropout(             self.config.nffn_activation_dropout_prob, is_featurewise=self.config.use_feature_dropout  ...

[View in documentation](modeling_mega.py_docs.md)

### `nffn_hidden_size`

Occurrences: 3

Context: ....config = config         self.hidden_dim = config.nffn_hidden_size         self.act_fn = config.activation         s...

[View in documentation](modeling_mega.py_docs.md)

### `no_grad`

Occurrences: 2

Context: ...= ["MegaMovingAverageGatedAttention"]      @torch.no_grad()     def _init_weights(self, module):         ""...

[View in documentation](modeling_mega.py_docs.md)

### `norm_affine`

Occurrences: 5

Context: ...type, self.config.hidden_size, affine=self.config.norm_affine         )          self.k_proj = nn.Linear(self.c...

[View in documentation](modeling_mega.py_docs.md)

### `norm_type`

Occurrences: 7

Context: ...lization methods.     """      def __init__(self, norm_type, embedding_dim, eps=1e-5, affine=True, export=Fal...

[View in documentation](modeling_mega.py_docs.md)

### `normalization_type`

Occurrences: 3

Context: ....norm = MegaSequenceNorm(             self.config.normalization_type, self.config.hidden_size, affine=self.config.norm...

[View in documentation](modeling_mega.py_docs.md)

### `normalize_before_ffn`

Occurrences: 1

Context: ...out         )          self.prenorm = self.config.normalize_before_ffn         self.norm = MegaSequenceNorm(            ...

[View in documentation](modeling_mega.py_docs.md)

### `normalize_before_mega`

Occurrences: 3

Context: ...rewise=False)          self.prenorm = self.config.normalize_before_mega         self.norm = MegaSequenceNorm(            ...

[View in documentation](modeling_mega.py_docs.md)

### `num_choices`

Occurrences: 5

Context: ...forward(MEGA_INPUTS_DOCSTRING.format("batch_size, num_choices, sequence_length"))     @add_code_sample_docstrin...

[View in documentation](modeling_mega.py_docs.md)

### `num_features`

Occurrences: 3

Context: ...ne=True):         super().__init__()         self.num_features = number_features         self.eps = eps         ...

[View in documentation](modeling_mega.py_docs.md)

### `num_heads`

Occurrences: 2

Context: ...ach tuple having 4 tensors of shape `(batch_size, num_heads, sequence_length - 1, embed_size_per_head)`):    ...

[View in documentation](modeling_mega.py_docs.md)

### `num_hidden_layers`

Occurrences: 3

Context: ...duleList([MegaBlock(config) for _ in range(config.num_hidden_layers)])          self.pooler = MegaPooler(config) if a...

[View in documentation](modeling_mega.py_docs.md)

### `num_incremental_steps`

Occurrences: 4

Context: ...   prev_self_key = past_key_values[0]             num_incremental_steps = prev_self_key.size(1) + 1         else:        ...

[View in documentation](modeling_mega.py_docs.md)

### `num_labels`

Occurrences: 18

Context: ...g):         super().__init__(config)         self.num_labels = config.num_labels         self.config = config ...

[View in documentation](modeling_mega.py_docs.md)

### `number_features`

Occurrences: 2

Context: ...d to after in T5)     """      def __init__(self, number_features, eps=1e-6, affine=True):         super().__init__...

[View in documentation](modeling_mega.py_docs.md)

### `one_ema_step`

Occurrences: 2

Context: ...:         if length == 1:             return self.one_ema_step(inputs, past_state=past_state)          # (kernel...

[View in documentation](modeling_mega.py_docs.md)

### `original`

Occurrences: 12

Context: ...     device = inputs_embeds.device          # the original Mega implementation did not include token type em...

[View in documentation](modeling_mega.py_docs.md)

### `out_proj`

Occurrences: 2

Context: ...out = nn.Dropout(classifier_dropout)         self.out_proj = nn.Linear(config.hidden_size, config.num_labels...

[View in documentation](modeling_mega.py_docs.md)

### `output_attentions`

Occurrences: 48

Context: ... past_key_values: Optional[Cache] = None,         output_attentions: bool = False,         use_cache: bool = False,  ...

[View in documentation](modeling_mega.py_docs.md)

### `output_hidden_states`

Occurrences: 26

Context: ...rned             tensors for more detail.         output_hidden_states (`bool`, *optional*):             Whether or not ...

[View in documentation](modeling_mega.py_docs.md)

### `output_type`

Occurrences: 7

Context: ...(         checkpoint=_CHECKPOINT_FOR_DOC,         output_type=BaseModelOutputWithPoolingAndCrossAttentions,    ...

[View in documentation](modeling_mega.py_docs.md)

### `pad_token_id`

Occurrences: 2

Context: ...ocab_size, config.hidden_size, padding_idx=config.pad_token_id)         self.use_token_types = config.add_token_...

[View in documentation](modeling_mega.py_docs.md)

### `padding_idx`

Occurrences: 4

Context: ....Embedding(config.vocab_size, config.hidden_size, padding_idx=config.pad_token_id)         self.use_token_types...

[View in documentation](modeling_mega.py_docs.md)

### `padding_mask`

Occurrences: 31

Context: ...   )      def element_attention(self, query, key, padding_mask, causal_mask):         """         Apply element-...

[View in documentation](modeling_mega.py_docs.md)

### `padding_mask_all`

Occurrences: 2

Context: ...      padding_mask = 1 - padding_mask             padding_mask_all = padding_mask.all(dim=-1, keepdim=True)         ...

[View in documentation](modeling_mega.py_docs.md)

### `past_ema_proj`

Occurrences: 2

Context: ...ma_projection_size X sequence_length)             past_ema_proj = vander[:, :, 1:] * (self.kernel_projection_matr...

[View in documentation](modeling_mega.py_docs.md)

### `past_ema_state`

Occurrences: 4

Context: ...ize, kernel_dim, ema_projection_size)             past_ema_state = torch.einsum("bdn,dnl->bdl", past_state, past_e...

[View in documentation](modeling_mega.py_docs.md)

### `past_key_values`

Occurrences: 47

Context: ...ding_mask: Optional[torch.Tensor] = None,         past_key_values: Optional[Cache] = None,         output_attention...

[View in documentation](modeling_mega.py_docs.md)

### `past_state`

Occurrences: 11

Context: ..._sequence      def ema_step(self, inputs, length, past_state=None):         if length == 1:             return...

[View in documentation](modeling_mega.py_docs.md)

### `past_vandermonde`

Occurrences: 4

Context: ...e X kernel_dim X ema_projection_size)             past_vandermonde = vander[:, :, -1] * past_state         else:    ...

[View in documentation](modeling_mega.py_docs.md)

### `pooled_output`

Occurrences: 11

Context: ... first_token_tensor = hidden_states[:, 0]         pooled_output = self.dense(first_token_tensor)         pooled_o...

[View in documentation](modeling_mega.py_docs.md)

### `pooler_output`

Occurrences: 1

Context: ...     last_hidden_state=hidden_states,             pooler_output=pooled_output,             past_key_values=next_d...

[View in documentation](modeling_mega.py_docs.md)

### `position`

Occurrences: 7

Context: ...zed, produces a positional bias which ranges from position 0 to config.max_positions, but can     extrapolat...

[View in documentation](modeling_mega.py_docs.md)

### `post_init`

Occurrences: 7

Context: ...cessing (retained from RoBERTa code)         self.post_init()      def get_input_embeddings(self):         re...

[View in documentation](modeling_mega.py_docs.md)

### `prediction_logits`

Occurrences: 1

Context: ...       >>> outputs = model(**inputs)          >>> prediction_logits = outputs.logits         ```"""         return_di...

[View in documentation](modeling_mega.py_docs.md)

### `prediction_scores`

Occurrences: 8

Context: ... self.hidden_activation(sequence_output)          prediction_scores = self.lm_head(sequence_output)          lm_loss ...

[View in documentation](modeling_mega.py_docs.md)

### `prepare_inputs_for_generation`

Occurrences: 1

Context: ...ions=outputs.cross_attentions,         )      def prepare_inputs_for_generation(self, input_ids, past_key_values=None, attention_...

[View in documentation](modeling_mega.py_docs.md)

### `prev_cross_key`

Occurrences: 3

Context: ...ue, self_ema, cross_key, cross_value)             prev_cross_key, prev_cross_value = past_key_values[-2:]         ...

[View in documentation](modeling_mega.py_docs.md)

### `prev_cross_value`

Occurrences: 3

Context: ...oss_key, cross_value)             prev_cross_key, prev_cross_value = past_key_values[-2:]             key = value = ...

[View in documentation](modeling_mega.py_docs.md)

### `prev_ema_state`

Occurrences: 3

Context: ...esent             prev_self_key, prev_self_value, prev_ema_state = past_key_values[0:3]         else:             ...

[View in documentation](modeling_mega.py_docs.md)

### `prev_self_key`

Occurrences: 6

Context: ...t the position id of the current step             prev_self_key = past_key_values[0]             num_incremental_...

[View in documentation](modeling_mega.py_docs.md)

### `prev_self_value`

Occurrences: 4

Context: ...s-attention is present             prev_self_key, prev_self_value, prev_ema_state = past_key_values[0:3]         el...

[View in documentation](modeling_mega.py_docs.md)

### `prev_state`

Occurrences: 6

Context: ...tion_mask: Optional[torch.Tensor] = None,         prev_state: Optional[torch.Tensor] = None,         use_cache...

[View in documentation](modeling_mega.py_docs.md)

### `previous_timestep_weight`

Occurrences: 8

Context: ...factor = torch.sigmoid(self.decay_factor)         previous_timestep_weight = 1.0 - damping_factor * decay_factor         ret...

[View in documentation](modeling_mega.py_docs.md)

### `problem_type`

Occurrences: 7

Context: ...if labels is not None:             if self.config.problem_type is None:                 if self.num_labels == 1:...

[View in documentation](modeling_mega.py_docs.md)

### `projected_key`

Occurrences: 10

Context: ...value must be `None` simultaneously")             projected_key = projected_value = None         else:           ...

[View in documentation](modeling_mega.py_docs.md)

### `projected_value`

Occurrences: 10

Context: ...one` simultaneously")             projected_key = projected_value = None         else:             # (source_sequen...

[View in documentation](modeling_mega.py_docs.md)

### `q_proj`

Occurrences: 2

Context: ...idden_size, self.config.hidden_size)         self.q_proj = nn.Linear(             self.config.hidden_size,...

[View in documentation](modeling_mega.py_docs.md)

### `qa_outputs`

Occurrences: 2

Context: ...del(config, add_pooling_layer=False)         self.qa_outputs = nn.Linear(config.hidden_size, config.num_labels...

[View in documentation](modeling_mega.py_docs.md)

### `qk_bias`

Occurrences: 3

Context: ....config.shared_representation_size))         self.qk_bias = nn.Parameter(torch.Tensor(2, self.config.shared...

[View in documentation](modeling_mega.py_docs.md)

### `qk_weight`

Occurrences: 3

Context: ...iate_size, self.config.hidden_size)          self.qk_weight = nn.Parameter(torch.Tensor(2, self.config.shared...

[View in documentation](modeling_mega.py_docs.md)

### `query_key`

Occurrences: 5

Context: ...# - query_key_gates -> split into two components: query_key becomes query and key for attention input, gates ...

[View in documentation](modeling_mega.py_docs.md)

### `query_key_gates`

Occurrences: 5

Context: ... residual connection in torch.addcmul         # - query_key_gates -> split into two components: query_key becomes q...

[View in documentation](modeling_mega.py_docs.md)

### `query_projected`

Occurrences: 2

Context: ...hidden_size + shared_representation_size)         query_projected = self.q_proj(full_query)         # split the que...

[View in documentation](modeling_mega.py_docs.md)

### `register_buffer`

Occurrences: 2

Context: ...info at transformers issue #5664             self.register_buffer(                 "token_type_ids", torch.zeros(co...

[View in documentation](modeling_mega.py_docs.md)

### `register_parameter`

Occurrences: 2

Context: ...elf.num_features))         else:             self.register_parameter("weight", None)      def forward(self, input):   ...

[View in documentation](modeling_mega.py_docs.md)

### `rel_pos_bias`

Occurrences: 11

Context: ...size < 0 else self.config.chunk_size         self.rel_pos_bias = nn.Parameter(torch.Tensor(2 * config.max_positi...

[View in documentation](modeling_mega.py_docs.md)

### `relative_positional_bias`

Occurrences: 6

Context: ... self.config.hidden_size)          if self.config.relative_positional_bias == "simple":             self.rel_pos_bias = Mega...

[View in documentation](modeling_mega.py_docs.md)

### `replace_return_docstrings`

Occurrences: 2

Context: ...art_docstrings_to_model_forward,     logging,     replace_return_docstrings, ) from .configuration_mega import MegaConfig   l...

[View in documentation](modeling_mega.py_docs.md)

### `reshaped_logits`

Occurrences: 4

Context: ...  logits = self.classifier(pooled_output)         reshaped_logits = logits.view(-1, num_choices)          loss = No...

[View in documentation](modeling_mega.py_docs.md)

### `residual_weight`

Occurrences: 14

Context: ...ernel_dim, self.ndim))         # renamed omega to residual_weight to describe what it's doing         self.residual...

[View in documentation](modeling_mega.py_docs.md)

### `retrieving`

Occurrences: 1

Context: ...ks. Left as-is from original Mega repo aside from retrieving args     from Hugging Face config     """      de...

[View in documentation](modeling_mega.py_docs.md)

### `return_dict`

Occurrences: 48

Context: ...rned tensors for             more detail.         return_dict (`bool`, *optional*):             Whether or not ...

[View in documentation](modeling_mega.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...  >>> inputs = tokenizer("Hello, my dog is cute", return_tensors="pt")         >>> outputs = model(**inputs)      ...

[View in documentation](modeling_mega.py_docs.md)

### `return_values`

Occurrences: 4

Context: ...e_mega:             out = self.norm(out)          return_values = (out, attn_weights) if output_attentions else (...

[View in documentation](modeling_mega.py_docs.md)

### `rotary`

Occurrences: 5

Context: ...   return torch.sin(emb), torch.cos(emb)      def rotary(self, input):         seq_len, embed_dim = input....

[View in documentation](modeling_mega.py_docs.md)

### `rotary_alpha`

Occurrences: 2

Context: ..., dim=1)      def forward(self, seq_len):         rotary_alpha = self.rotary(self.alpha.expand(seq_len, self.emb...

[View in documentation](modeling_mega.py_docs.md)

### `rotary_beta`

Occurrences: 2

Context: ...lf.alpha.expand(seq_len, self.embed_dim))         rotary_beta = self.rotary(self.b_param.expand(seq_len, self.e...

[View in documentation](modeling_mega.py_docs.md)

### `s_index`

Occurrences: 4

Context: ...eq_len)             fft_len = seq_len             s_index = 0             kernel_size = kernel.size(1)     ...

[View in documentation](modeling_mega.py_docs.md)

### `self_attention_weights`

Occurrences: 2

Context: ...-3:] if use_cache else (None, None, None)         self_attention_weights = mega_outputs[1] if output_attentions else None ...

[View in documentation](modeling_mega.py_docs.md)

### `self_attn_weights`

Occurrences: 3

Context: ...m target sequence updated by Mega             - **self_attn_weights** (*optional*, returned when `output_attentions=T...

[View in documentation](modeling_mega.py_docs.md)

### `self_ema`

Occurrences: 1

Context: ...ct past_key_values to have (self_key, self_value, self_ema, cross_key, cross_value)             prev_cross_k...

[View in documentation](modeling_mega.py_docs.md)

### `self_ema_state`

Occurrences: 4

Context: ...             incremental decoding             - **self_ema_state** (*optional*, returned when `use_cache=True`) `t...

[View in documentation](modeling_mega.py_docs.md)

### `self_key`

Occurrences: 5

Context: ...}")             # expect past_key_values to have (self_key, self_value, self_ema, cross_key, cross_value)   ...

[View in documentation](modeling_mega.py_docs.md)

### `self_value`

Occurrences: 5

Context: ...      # expect past_key_values to have (self_key, self_value, self_ema, cross_key, cross_value)             pr...

[View in documentation](modeling_mega.py_docs.md)

### `seq_len`

Occurrences: 49

Context: ...config.max_positions - 1))      def forward(self, seq_len):         if seq_len > self.max_positions:       ...

[View in documentation](modeling_mega.py_docs.md)

### `seq_len_dim`

Occurrences: 1

Context: ...aConfig):         super().__init__()         self.seq_len_dim = 1         self.mega_layer = MegaMovingAverageGa...

[View in documentation](modeling_mega.py_docs.md)

### `sequence_length`

Occurrences: 99

Context: ...  if batch_first:                 # (batch_size X sequence_length X feature_dimension)                 # -> (batch_...

[View in documentation](modeling_mega.py_docs.md)

### `sequence_output`

Occurrences: 20

Context: ...      return_dict=return_dict,         )          sequence_output = outputs[0]          if self.dense is not None: ...

[View in documentation](modeling_mega.py_docs.md)

### `set_input_embeddings`

Occurrences: 1

Context: ...urn self.embedding_layer.word_embeddings      def set_input_embeddings(self, value):         self.embedding_layer.word_e...

[View in documentation](modeling_mega.py_docs.md)

### `set_output_embeddings`

Occurrences: 1

Context: ...ings(self):         return self.mlm_head      def set_output_embeddings(self, new_embeddings):         self.mlm_head = ne...

[View in documentation](modeling_mega.py_docs.md)

### `shared_representation_size`

Occurrences: 29

Context: ...f.config = config         self.embed_dim = config.shared_representation_size         self.max_positions = self.config.max_posi...

[View in documentation](modeling_mega.py_docs.md)

### `shifted_prediction_scores`

Occurrences: 2

Context: ...rediction scores and input ids by one             shifted_prediction_scores = prediction_scores[:, :-1, :].contiguous()      ...

[View in documentation](modeling_mega.py_docs.md)

### `single_label_classification`

Occurrences: 2

Context: ...:                     self.config.problem_type = "single_label_classification"                 else:                     self.c...

[View in documentation](modeling_mega.py_docs.md)

### `softmax_attention`

Occurrences: 4

Context: ...nsqueeze(1)          return attn_weights      def softmax_attention(self, query, key, key_padding_mask, pidx):       ...

[View in documentation](modeling_mega.py_docs.md)

### `source_sequence_length`

Occurrences: 22

Context: ...ing_mask is not None:             # (batch_size X source_sequence_length) --> (batch_size X 1 X 1)             lengths = k...

[View in documentation](modeling_mega.py_docs.md)

### `src_len`

Occurrences: 7

Context: ...query, key, key_padding_mask, pidx):         bsz, src_len, _ = key.size()         tgt_len = query.size(1) i...

[View in documentation](modeling_mega.py_docs.md)

### `start_logits`

Occurrences: 8

Context: ...logits = self.qa_outputs(sequence_output)         start_logits, end_logits = logits.split(1, dim=-1)         sta...

[View in documentation](modeling_mega.py_docs.md)

### `start_loss`

Occurrences: 2

Context: ...tropyLoss(ignore_index=ignored_index)             start_loss = loss_fct(start_logits, start_positions)        ...

[View in documentation](modeling_mega.py_docs.md)

### `start_positions`

Occurrences: 9

Context: ...beds: Optional[torch.FloatTensor] = None,         start_positions: Optional[torch.LongTensor] = None,         end_p...

[View in documentation](modeling_mega.py_docs.md)

### `static_kv`

Occurrences: 1

Context: ...emoving the unnecessary `before_attn_fn` and     `static_kv` arguments, and the stateful representation of in...

[View in documentation](modeling_mega.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...ig: MegaConfig     base_model_prefix = "mega"     supports_gradient_checkpointing = False     _no_split_modules = ["MegaMovingAvera...

[View in documentation](modeling_mega.py_docs.md)

### `target`

Occurrences: 8

Context: ...ize, hidden_size)`):                 The self (or target) sequence input used as query inputs for cross-at...

[View in documentation](modeling_mega.py_docs.md)

### `target_gate`

Occurrences: 5

Context: ... to being added to the query directly         # - target_gate is a silu-gated tensor that is multiplied by the ...

[View in documentation](modeling_mega.py_docs.md)

### `target_sequence_length`

Occurrences: 22

Context: ...  else:             lengths = src_len          # (target_sequence_length X source_sequence_length)         bias = self.rel...

[View in documentation](modeling_mega.py_docs.md)

### `temp_mask_for_extension`

Occurrences: 2

Context: ... with the correct device and all ones             temp_mask_for_extension = torch.ones((1, sequence_length), dtype=torch.lo...

[View in documentation](modeling_mega.py_docs.md)

### `tgt_len`

Occurrences: 6

Context: ...dx):         bsz, src_len, _ = key.size()         tgt_len = query.size(1) if pidx is None else pidx + 1    ...

[View in documentation](modeling_mega.py_docs.md)

### `token_type_embeddings`

Occurrences: 4

Context: ...        if self.use_token_types:             self.token_type_embeddings = nn.Embedding(config.type_vocab_size, config.hid...

[View in documentation](modeling_mega.py_docs.md)

### `token_type_ids`

Occurrences: 32

Context: ...           self.register_buffer(                 "token_type_ids", torch.zeros(config.max_positions, dtype=torch.l...

[View in documentation](modeling_mega.py_docs.md)

### `torch`

Occurrences: 217

Context: ...t math from typing import Optional, Union  import torch import torch.nn.functional as F from torch import...

[View in documentation](modeling_mega.py_docs.md)

### `torch.nn`

Occurrences: 5

Context: ...yping import Optional, Union  import torch import torch.nn.functional as F from torch import nn from torch.n...

[View in documentation](modeling_mega.py_docs.md)

### `torch.nn.functional`

Occurrences: 2

Context: ...yping import Optional, Union  import torch import torch.nn.functional as F from torch import nn from torch.nn import BC...

[View in documentation](modeling_mega.py_docs.md)

### `total_loss`

Occurrences: 5

Context: ...ts = end_logits.squeeze(-1).contiguous()          total_loss = None         if start_positions is not None and...

[View in documentation](modeling_mega.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...ptional token type IDs             # more info at transformers issue #5664             self.register_buffer(    ...

[View in documentation](modeling_mega.py_docs.md)

### `transformers.models.roberta.modeling_roberta.RobertaClassificationHead`

Occurrences: 1

Context: ...ons=outputs.attentions,         )   # copied from transformers.models.roberta.modeling_roberta.RobertaClassificationHead with Roberta->Mega class MegaClassificationHead(n...

[View in documentation](modeling_mega.py_docs.md)

### `transformers.models.roberta.modeling_roberta.RobertaPooler`

Occurrences: 1

Context: ...key_values,)          return outs   # copied from transformers.models.roberta.modeling_roberta.RobertaPooler with Roberta->Mega class MegaPooler(nn.Module):  ...

[View in documentation](modeling_mega.py_docs.md)

### `type_as`

Occurrences: 7

Context: ...h)[..., 0:length]         ema_output = ema_output.type_as(inputs)         if past_ema_state is not None:   ...

[View in documentation](modeling_mega.py_docs.md)

### `type_vocab_size`

Occurrences: 2

Context: ... self.token_type_embeddings = nn.Embedding(config.type_vocab_size, config.hidden_size)             # registering a ...

[View in documentation](modeling_mega.py_docs.md)

### `typing`

Occurrences: 1

Context: ...ense. """PyTorch MEGA model."""  import math from typing import Optional, Union  import torch import torch...

[View in documentation](modeling_mega.py_docs.md)

### `updated_cache`

Occurrences: 2

Context: ...ights,)             if use_cache:                 updated_cache = mega_outputs[-1]                 next_decoder_c...

[View in documentation](modeling_mega.py_docs.md)

### `updated_cross_key`

Occurrences: 2

Context: ...alues provided)         if use_cache:             updated_cross_key = projected_key             updated_cross_value =...

[View in documentation](modeling_mega.py_docs.md)

### `updated_cross_value`

Occurrences: 2

Context: ...    updated_cross_key = projected_key             updated_cross_value = projected_value          ctx_len = projected_ke...

[View in documentation](modeling_mega.py_docs.md)

### `updated_ema_state`

Occurrences: 3

Context: ...ence_length x batch_size x hidden_size)         # updated_ema_state will be None if use_cache=False; otherwise (batch...

[View in documentation](modeling_mega.py_docs.md)

### `updated_hidden_state`

Occurrences: 4

Context: ...ema_output = ema_output + past_ema_state          updated_hidden_state = torch.einsum("bdl,dnl->bdn", inputs, torch.flip...

[View in documentation](modeling_mega.py_docs.md)

### `updated_self_key`

Occurrences: 4

Context: ... if not self.config.use_chunking:                 updated_self_key = key                 updated_self_value = value ...

[View in documentation](modeling_mega.py_docs.md)

### `updated_self_value`

Occurrences: 4

Context: ...           updated_self_key = key                 updated_self_value = value             else:                 curr_le...

[View in documentation](modeling_mega.py_docs.md)

### `updated_state`

Occurrences: 8

Context: ..._size X kernel_dim X ema_projection_size)         updated_state = (damping_factor * self.ema_expansion_matrix).sq...

[View in documentation](modeling_mega.py_docs.md)

### `use_cache`

Occurrences: 51

Context: ...rev_state: Optional[torch.Tensor] = None,         use_cache: bool = False,     ) -> torch.Tensor:         """...

[View in documentation](modeling_mega.py_docs.md)

### `use_chunking`

Occurrences: 5

Context: ...nking, store as-is             if not self.config.use_chunking:                 updated_self_key = key          ...

[View in documentation](modeling_mega.py_docs.md)

### `use_feature_dropout`

Occurrences: 6

Context: ...f.config.dropout_prob, is_featurewise=self.config.use_feature_dropout)         self.hidden_dropout = MegaDropout(      ...

[View in documentation](modeling_mega.py_docs.md)

### `use_normalized_ffn`

Occurrences: 1

Context: ...egaNormalizedFeedForwardNetwork(config) if config.use_normalized_ffn else None         self.is_decoder = config.is_dec...

[View in documentation](modeling_mega.py_docs.md)

### `use_return_dict`

Occurrences: 7

Context: ..._dict if return_dict is not None else self.config.use_return_dict          if input_ids is not None and inputs_embe...

[View in documentation](modeling_mega.py_docs.md)

### `use_token_types`

Occurrences: 3

Context: ...ze, padding_idx=config.pad_token_id)         self.use_token_types = config.add_token_type_embeddings         if sel...

[View in documentation](modeling_mega.py_docs.md)

### `v_proj`

Occurrences: 4

Context: ...f.config.shared_representation_size)         self.v_proj = nn.Linear(self.config.hidden_size, self.config....

[View in documentation](modeling_mega.py_docs.md)

### `vocab_size`

Occurrences: 9

Context: ...       self.word_embeddings = nn.Embedding(config.vocab_size, config.hidden_size, padding_idx=config.pad_token...

[View in documentation](modeling_mega.py_docs.md)

### `warn_if_padding_and_no_attention_mask`

Occurrences: 1

Context: ...     elif input_ids is not None:             self.warn_if_padding_and_no_attention_mask(input_ids, attention_mask)             input_shap...

[View in documentation](modeling_mega.py_docs.md)

### `weighted_self_output`

Occurrences: 6

Context: ..._length X batch_size X intermediate_size)         weighted_self_output = (             torch.matmul(kernel, value).view(...

[View in documentation](modeling_mega.py_docs.md)

### `weighted_targets`

Occurrences: 6

Context: ...quence_length X batch_size X hidden_size)         weighted_targets = torch.bmm(kernel, projected_value).transpose(0,...

[View in documentation](modeling_mega.py_docs.md)

### `with`

Occurrences: 46

Context: ... # you may not use this file except in compliance with the License. # You may obtain a copy of the Licen...

[View in documentation](modeling_mega.py_docs.md)

### `word_embeddings`

Occurrences: 6

Context: ...aConfig):         super().__init__()         self.word_embeddings = nn.Embedding(config.vocab_size, config.hidden_s...

[View in documentation](modeling_mega.py_docs.md)

### `zeros_like`

Occurrences: 1

Context: ...ot None:             additive_causal_mask = torch.zeros_like(causal_mask, dtype=qk.dtype)             additive...

[View in documentation](modeling_mega.py_docs.md)

