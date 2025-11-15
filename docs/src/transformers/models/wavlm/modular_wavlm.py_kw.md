# Keywords: modular_wavlm.py

**File**: `src/transformers/models/wavlm/modular_wavlm.py`
**Keywords extracted**: 165

---

## Keyword Index

### `AttributeError`

Occurrences: 3

Context: ... b=k)      def _get_adapters(self):         raise AttributeError("Not needed for WavLM")      def init_adapter_lay...

[View in documentation](modular_wavlm.py_docs.md)

### `BaseModelOutput`

Occurrences: 3

Context: ...heckpointingLayer from ...modeling_outputs import BaseModelOutput, Wav2Vec2BaseModelOutput from ...modeling_utils i...

[View in documentation](modular_wavlm.py_docs.md)

### `BoolTensor`

Occurrences: 1

Context: ...    attention_mask: Union[torch.LongTensor, torch.BoolTensor],         gated_position_bias: torch.FloatTensor,...

[View in documentation](modular_wavlm.py_docs.md)

### `FloatTensor`

Occurrences: 8

Context: ...ntion(         self,         hidden_states: torch.FloatTensor,         attention_mask: Union[torch.LongTensor, ...

[View in documentation](modular_wavlm.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 3

Context: ...sdp_managed_module from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutput, ...

[View in documentation](modular_wavlm.py_docs.md)

### `GroupNorm`

Occurrences: 1

Context: ...        elif isinstance(module, (nn.LayerNorm, nn.GroupNorm)):             init.zeros_(module.bias)          ...

[View in documentation](modular_wavlm.py_docs.md)

### `LayerDrop`

Occurrences: 2

Context: ...dden_states + (hidden_states,)              # add LayerDrop (see https://huggingface.co/papers/1909.11556 for...

[View in documentation](modular_wavlm.py_docs.md)

### `LayerNorm`

Occurrences: 7

Context: ...nfig.hidden_dropout)         self.layer_norm = nn.LayerNorm(config.hidden_size, eps=config.layer_norm_eps)   ...

[View in documentation](modular_wavlm.py_docs.md)

### `LongTensor`

Occurrences: 1

Context: ....FloatTensor,         attention_mask: Union[torch.LongTensor, torch.BoolTensor],         gated_position_bias: ...

[View in documentation](modular_wavlm.py_docs.md)

### `ModuleList`

Occurrences: 2

Context: ...t(config.hidden_dropout)         self.layers = nn.ModuleList(             [WavLMEncoderLayer(config, has_relat...

[View in documentation](modular_wavlm.py_docs.md)

### `Optional`

Occurrences: 5

Context: ...import math from typing import Optional, Union  import torch import torch.nn as nn import...

[View in documentation](modular_wavlm.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ...Vec2BaseModelOutput from ...modeling_utils import PreTrainedModel from ...utils import logging from ..wav2vec2.mode...

[View in documentation](modular_wavlm.py_docs.md)

### `PyTorch`

Occurrences: 2

Context: ...v = None         add_zero_attn = False          # PyTorch 1.3.0 has F.multi_head_attention_forward defined ...

[View in documentation](modular_wavlm.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...* num_heads) != self.embed_dim:             raise ValueError(                 f"embed_dim must be divisible by...

[View in documentation](modular_wavlm.py_docs.md)

### `WavLMAttention`

Occurrences: 3

Context: ...tion(Wav2Vec2FeatureProjection):     pass   class WavLMAttention(nn.Module):     """Multi-headed attention from 'A...

[View in documentation](modular_wavlm.py_docs.md)

### `WavLMConfig`

Occurrences: 4

Context: ...eTrainedModel, ) from .configuration_wavlm import WavLMConfig   logger = logging.get_logger(__name__)   class W...

[View in documentation](modular_wavlm.py_docs.md)

### `WavLMEncoder`

Occurrences: 1

Context: ...= (attn_weights,)          return outputs   class WavLMEncoder(nn.Module):     def __init__(self, config):      ...

[View in documentation](modular_wavlm.py_docs.md)

### `WavLMEncoderLayer`

Occurrences: 2

Context: ...eedForward(Wav2Vec2FeedForward):     pass   class WavLMEncoderLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modular_wavlm.py_docs.md)

### `WavLMEncoderLayerStableLayerNorm`

Occurrences: 2

Context: ...= (attn_weights,)          return outputs   class WavLMEncoderLayerStableLayerNorm(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modular_wavlm.py_docs.md)

### `WavLMEncoderStableLayerNorm`

Occurrences: 1

Context: ...attentions=all_self_attentions,         )   class WavLMEncoderStableLayerNorm(nn.Module):     def __init__(self, config):      ...

[View in documentation](modular_wavlm.py_docs.md)

### `WavLMFeatureProjection`

Occurrences: 2

Context: ...av2Vec2PositionalConvEmbedding):     pass   class WavLMFeatureProjection(Wav2Vec2FeatureProjection):     pass   class WavL...

[View in documentation](modular_wavlm.py_docs.md)

### `WavLMFeedForward`

Occurrences: 3

Context: ...if_large)         return relative_buckets   class WavLMFeedForward(Wav2Vec2FeedForward):     pass   class WavLMEncod...

[View in documentation](modular_wavlm.py_docs.md)

### `WavLMForAudioFrameClassification`

Occurrences: 2

Context: ...2Vec2ForSequenceClassification):     pass   class WavLMForAudioFrameClassification(Wav2Vec2ForAudioFrameClassification):     pass   ...

[View in documentation](modular_wavlm.py_docs.md)

### `WavLMForCTC`

Occurrences: 2

Context: ...class WavLMModel(Wav2Vec2Model):     pass   class WavLMForCTC(Wav2Vec2ForCTC):     pass   class WavLMForSequenc...

[View in documentation](modular_wavlm.py_docs.md)

### `WavLMForSequenceClassification`

Occurrences: 2

Context: ...ass WavLMForCTC(Wav2Vec2ForCTC):     pass   class WavLMForSequenceClassification(Wav2Vec2ForSequenceClassification):     pass   cl...

[View in documentation](modular_wavlm.py_docs.md)

### `WavLMForXVector`

Occurrences: 2

Context: ...ec2ForAudioFrameClassification):     pass   class WavLMForXVector(Wav2Vec2ForXVector):     pass   __all__ = [     "...

[View in documentation](modular_wavlm.py_docs.md)

### `WavLMGumbelVectorQuantizer`

Occurrences: 2

Context: ... attentions=all_self_attentions         )   class WavLMGumbelVectorQuantizer(nn.Module):     """     Vector quantization using...

[View in documentation](modular_wavlm.py_docs.md)

### `WavLMModel`

Occurrences: 2

Context: ...BaseModelOutput = Wav2Vec2BaseModelOutput   class WavLMModel(Wav2Vec2Model):     pass   class WavLMForCTC(Wav2...

[View in documentation](modular_wavlm.py_docs.md)

### `WavLMPositionalConvEmbedding`

Occurrences: 4

Context: ...g   logger = logging.get_logger(__name__)   class WavLMPositionalConvEmbedding(Wav2Vec2PositionalConvEmbedding):     pass   clas...

[View in documentation](modular_wavlm.py_docs.md)

### `WavLMPreTrainedModel`

Occurrences: 2

Context: ...)          return codevectors, perplexity   class WavLMPreTrainedModel(PreTrainedModel, Wav2Vec2PreTrainedModel):     co...

[View in documentation](modular_wavlm.py_docs.md)

### `__init__`

Occurrences: 12

Context: ...rom 'Attention Is All You Need' paper"""      def __init__(         self,         embed_dim: int,         nu...

[View in documentation](modular_wavlm.py_docs.md)

### `_compute_perplexity`

Occurrences: 3

Context: ...  self.temperature = 2      @staticmethod     def _compute_perplexity(probs):         marginal_probs = probs.mean(dim=0...

[View in documentation](modular_wavlm.py_docs.md)

### `_get_adapters`

Occurrences: 1

Context: ...   init.uniform_(module.bias, a=-k, b=k)      def _get_adapters(self):         raise AttributeError("Not needed f...

[View in documentation](modular_wavlm.py_docs.md)

### `_init_weights`

Occurrences: 1

Context: ...s_flex_attn = False      @torch.no_grad()     def _init_weights(self, module):         """Initialize the weights"...

[View in documentation](modular_wavlm.py_docs.md)

### `_relative_positions_bucket`

Occurrences: 2

Context: ..._position         relative_position_bucket = self._relative_positions_bucket(relative_position)         relative_position_buck...

[View in documentation](modular_wavlm.py_docs.md)

### `add_zero_attn`

Occurrences: 3

Context: ...is not None else None          # disable bias and add_zero_attn         bias_k = bias_v = None         add_zero_a...

[View in documentation](modular_wavlm.py_docs.md)

### `all_hidden_states`

Occurrences: 14

Context: ...s=False,         return_dict=True,     ):         all_hidden_states = () if output_hidden_states else None         al...

[View in documentation](modular_wavlm.py_docs.md)

### `all_self_attentions`

Occurrences: 10

Context: ...es = () if output_hidden_states else None         all_self_attentions = () if output_attentions else None          if a...

[View in documentation](modular_wavlm.py_docs.md)

### `attention_dropout`

Occurrences: 2

Context: ...g.num_attention_heads,             dropout=config.attention_dropout,             num_buckets=config.num_buckets,     ...

[View in documentation](modular_wavlm.py_docs.md)

### `attention_mask`

Occurrences: 21

Context: ...elf,         hidden_states: torch.Tensor,         attention_mask: Optional[torch.Tensor] = None,         position_...

[View in documentation](modular_wavlm.py_docs.md)

### `attn_output`

Occurrences: 6

Context: ...sition_bias.view((-1, tgt_len, tgt_len))          attn_output, attn_weights = self.torch_multi_head_self_attent...

[View in documentation](modular_wavlm.py_docs.md)

### `attn_residual`

Occurrences: 4

Context: ...=None, output_attentions=False, index=0):         attn_residual = hidden_states         hidden_states, attn_weigh...

[View in documentation](modular_wavlm.py_docs.md)

### `attn_weights`

Occurrences: 13

Context: ...iew((-1, tgt_len, tgt_len))          attn_output, attn_weights = self.torch_multi_head_self_attention(          ...

[View in documentation](modular_wavlm.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...Vec2PreTrainedModel):     config: WavLMConfig     base_model_prefix = "wavlm"     main_input_name = "input_values"   ...

[View in documentation](modular_wavlm.py_docs.md)

### `batch_size`

Occurrences: 7

Context: ...ty      def forward(self, hidden_states):         batch_size, sequence_length, hidden_size = hidden_states.sha...

[View in documentation](modular_wavlm.py_docs.md)

### `bias_k`

Occurrences: 2

Context: ...         # disable bias and add_zero_attn         bias_k = bias_v = None         add_zero_attn = False    ...

[View in documentation](modular_wavlm.py_docs.md)

### `bias_v`

Occurrences: 2

Context: ...# disable bias and add_zero_attn         bias_k = bias_v = None         add_zero_attn = False          # P...

[View in documentation](modular_wavlm.py_docs.md)

### `broadcast_to`

Occurrences: 1

Context: ...             attn_weights = attn_weights[:, None].broadcast_to(                 attn_weights.shape[:1] + (self.n...

[View in documentation](modular_wavlm.py_docs.md)

### `codevector_dim`

Occurrences: 4

Context: ...nfig.num_codevectors_per_group          if config.codevector_dim % self.num_groups != 0:             raise ValueEr...

[View in documentation](modular_wavlm.py_docs.md)

### `codevector_idx`

Occurrences: 2

Context: ...ard codevector distribution (one hot)             codevector_idx = hidden_states.argmax(dim=-1)             codeve...

[View in documentation](modular_wavlm.py_docs.md)

### `codevector_probs`

Occurrences: 10

Context: ...s via gumbel in differentiateable way             codevector_probs = nn.functional.gumbel_softmax(hidden_states.floa...

[View in documentation](modular_wavlm.py_docs.md)

### `codevector_soft_dist`

Occurrences: 2

Context: ...es)              # compute perplexity             codevector_soft_dist = torch.softmax(                 hidden_states.vi...

[View in documentation](modular_wavlm.py_docs.md)

### `codevectors_per_group`

Occurrences: 2

Context: ...      # use probs to retrieve codevectors         codevectors_per_group = codevector_probs.unsqueeze(-1) * self.codevecto...

[View in documentation](modular_wavlm.py_docs.md)

### `compute_bias`

Occurrences: 2

Context: ...on_bias is None:             position_bias = self.compute_bias(tgt_len, tgt_len)             position_bias = (  ...

[View in documentation](modular_wavlm.py_docs.md)

### `configuration_wavlm`

Occurrences: 1

Context: ...nvEmbedding,     Wav2Vec2PreTrainedModel, ) from .configuration_wavlm import WavLMConfig   logger = logging.get_logger(...

[View in documentation](modular_wavlm.py_docs.md)

### `context_position`

Occurrences: 2

Context: ...t, key_length: int) -> torch.FloatTensor:         context_position = torch.arange(query_length, dtype=torch.long)[:,...

[View in documentation](modular_wavlm.py_docs.md)

### `conv_dim`

Occurrences: 1

Context: ...    )         self.weight_proj = nn.Linear(config.conv_dim[-1], self.num_groups * self.num_vars)          # ...

[View in documentation](modular_wavlm.py_docs.md)

### `dropout_probability`

Occurrences: 4

Context: ...co/papers/1909.11556 for description)             dropout_probability = torch.rand([])              skip_the_layer = se...

[View in documentation](modular_wavlm.py_docs.md)

### `embed_dim`

Occurrences: 19

Context: ...paper"""      def __init__(         self,         embed_dim: int,         num_heads: int,         dropout: fl...

[View in documentation](modular_wavlm.py_docs.md)

### `expand_attention_mask`

Occurrences: 4

Context: ...   # make sure padded tokens output 0             expand_attention_mask = attention_mask.unsqueeze(-1).repeat(1, 1, hidde...

[View in documentation](modular_wavlm.py_docs.md)

### `feed_forward`

Occurrences: 4

Context: ...den_size, eps=config.layer_norm_eps)         self.feed_forward = WavLMFeedForward(config)         self.final_lay...

[View in documentation](modular_wavlm.py_docs.md)

### `final_layer_norm`

Occurrences: 4

Context: ...d_forward = WavLMFeedForward(config)         self.final_layer_norm = nn.LayerNorm(config.hidden_size, eps=config.lay...

[View in documentation](modular_wavlm.py_docs.md)

### `forward`

Occurrences: 6

Context: ...edding(self.num_buckets, self.num_heads)      def forward(         self,         hidden_states: torch.Tenso...

[View in documentation](modular_wavlm.py_docs.md)

### `full_like`

Occurrences: 1

Context: ...in(             relative_position_if_large, torch.full_like(relative_position_if_large, num_buckets - 1)     ...

[View in documentation](modular_wavlm.py_docs.md)

### `gate_a`

Occurrences: 2

Context: ...osition bias from projected hidden states         gate_a, gate_b = torch.sigmoid(relative_position_proj).c...

[View in documentation](modular_wavlm.py_docs.md)

### `gate_b`

Occurrences: 2

Context: ...bias from projected hidden states         gate_a, gate_b = torch.sigmoid(relative_position_proj).chunk(2, ...

[View in documentation](modular_wavlm.py_docs.md)

### `gate_output`

Occurrences: 2

Context: ...(relative_position_proj).chunk(2, dim=-1)         gate_output = gate_a * (gate_b * self.gru_rel_pos_const - 1.0...

[View in documentation](modular_wavlm.py_docs.md)

### `gated_hidden_states`

Occurrences: 5

Context: ...s:         # 1) get reshape hidden_states         gated_hidden_states = hidden_states.view(hidden_states.shape[:-1] + (...

[View in documentation](modular_wavlm.py_docs.md)

### `gated_position_bias`

Occurrences: 6

Context: ...ition bias to compute gated position_bias         gated_position_bias = gate_output.view(bsz * self.num_heads, -1, 1) *...

[View in documentation](modular_wavlm.py_docs.md)

### `generate_utils`

Occurrences: 1

Context: ...   # XXX: could optimize this like synced_gpus in generate_utils but not sure if it's worth the code complication ...

[View in documentation](modular_wavlm.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...ation_wavlm import WavLMConfig   logger = logging.get_logger(__name__)   class WavLMPositionalConvEmbedding(Wa...

[View in documentation](modular_wavlm.py_docs.md)

### `gradient_checkpointing`

Occurrences: 2

Context: ...config.num_hidden_layers)]         )         self.gradient_checkpointing = False      def forward(         self,         h...

[View in documentation](modular_wavlm.py_docs.md)

### `gru_rel_pos_const`

Occurrences: 2

Context: ...   self.max_distance = max_distance          self.gru_rel_pos_const = nn.Parameter(torch.ones(1, self.num_heads, 1, 1...

[View in documentation](modular_wavlm.py_docs.md)

### `gru_rel_pos_linear`

Occurrences: 2

Context: ...torch.ones(1, self.num_heads, 1, 1))         self.gru_rel_pos_linear = nn.Linear(self.head_dim, 8)          if has_rel...

[View in documentation](modular_wavlm.py_docs.md)

### `gumbel_softmax`

Occurrences: 1

Context: ... way             codevector_probs = nn.functional.gumbel_softmax(hidden_states.float(), tau=self.temperature, hard...

[View in documentation](modular_wavlm.py_docs.md)

### `has_relative_position_bias`

Occurrences: 10

Context: ...t = 320,         max_distance: int = 800,         has_relative_position_bias: bool = True,     ):         super().__init__()  ...

[View in documentation](modular_wavlm.py_docs.md)

### `head_dim`

Occurrences: 4

Context: ...heads         self.dropout = dropout         self.head_dim = embed_dim // num_heads          if (self.head_d...

[View in documentation](modular_wavlm.py_docs.md)

### `hidden_dropout`

Occurrences: 4

Context: ...       )         self.dropout = nn.Dropout(config.hidden_dropout)         self.layer_norm = nn.LayerNorm(config.hi...

[View in documentation](modular_wavlm.py_docs.md)

### `hidden_size`

Occurrences: 9

Context: ...on = WavLMAttention(             embed_dim=config.hidden_size,             num_heads=config.num_attention_heads...

[View in documentation](modular_wavlm.py_docs.md)

### `hidden_states`

Occurrences: 84

Context: ...um_heads)      def forward(         self,         hidden_states: torch.Tensor,         attention_mask: Optional[t...

[View in documentation](modular_wavlm.py_docs.md)

### `in_channels`

Occurrences: 2

Context: ...qrt(1 / (module.conv.kernel_size[0] * module.conv.in_channels)),             )             init.constant_(modul...

[View in documentation](modular_wavlm.py_docs.md)

### `in_features`

Occurrences: 1

Context: ...:             k = math.sqrt(1 / module.projection.in_features)             init.uniform_(module.projection.weig...

[View in documentation](modular_wavlm.py_docs.md)

### `init_adapter_layers`

Occurrences: 1

Context: ...e AttributeError("Not needed for WavLM")      def init_adapter_layers(self):         raise AttributeError("Not needed f...

[View in documentation](modular_wavlm.py_docs.md)

### `initialization`

Occurrences: 1

Context: ... import torch.nn.functional as F  from ... import initialization as init from ...integrations.deepspeed import is_...

[View in documentation](modular_wavlm.py_docs.md)

### `initializer_range`

Occurrences: 1

Context: ....normal_(module.weight, mean=0.0, std=self.config.initializer_range)              if module.bias is not None:        ...

[View in documentation](modular_wavlm.py_docs.md)

### `input_modalities`

Occurrences: 1

Context: ... "wavlm"     main_input_name = "input_values"     input_modalities = "audio"     supports_gradient_checkpointing = T...

[View in documentation](modular_wavlm.py_docs.md)

### `input_values`

Occurrences: 1

Context: ...ase_model_prefix = "wavlm"     main_input_name = "input_values"     input_modalities = "audio"     supports_grad...

[View in documentation](modular_wavlm.py_docs.md)

### `is_deepspeed_zero3_enabled`

Occurrences: 3

Context: ...ion as init from ...integrations.deepspeed import is_deepspeed_zero3_enabled from ...integrations.fsdp import is_fsdp_managed_...

[View in documentation](modular_wavlm.py_docs.md)

### `is_fsdp_managed_module`

Occurrences: 3

Context: ...ed_zero3_enabled from ...integrations.fsdp import is_fsdp_managed_module from ...modeling_layers import GradientCheckpoint...

[View in documentation](modular_wavlm.py_docs.md)

### `is_small`

Occurrences: 2

Context: ...ns)          max_exact = num_buckets // 2         is_small = relative_positions < max_exact          relativ...

[View in documentation](modular_wavlm.py_docs.md)

### `k_proj`

Occurrences: 3

Context: ... self.scaling = self.head_dim**-0.5          self.k_proj = nn.Linear(embed_dim, embed_dim)         self.v_...

[View in documentation](modular_wavlm.py_docs.md)

### `k_proj_weight`

Occurrences: 1

Context: ...    q_proj_weight=self.q_proj.weight,             k_proj_weight=self.k_proj.weight,             v_proj_weight=sel...

[View in documentation](modular_wavlm.py_docs.md)

### `kaiming_normal_`

Occurrences: 1

Context: ...f isinstance(module, nn.Conv1d):             init.kaiming_normal_(module.weight)              if module.bias is not...

[View in documentation](modular_wavlm.py_docs.md)

### `kernel_size`

Occurrences: 2

Context: ...               std=2 * math.sqrt(1 / (module.conv.kernel_size[0] * module.conv.in_channels)),             )    ...

[View in documentation](modular_wavlm.py_docs.md)

### `key_length`

Occurrences: 2

Context: ...ts      def compute_bias(self, query_length: int, key_length: int) -> torch.FloatTensor:         context_posit...

[View in documentation](modular_wavlm.py_docs.md)

### `key_padding_mask`

Occurrences: 2

Context: ...y = value = hidden_states.transpose(0, 1)         key_padding_mask = attention_mask.ne(1) if attention_mask is not N...

[View in documentation](modular_wavlm.py_docs.md)

### `last_hidden_state`

Occurrences: 2

Context: ...None)         return BaseModelOutput(             last_hidden_state=hidden_states,             hidden_states=all_hidd...

[View in documentation](modular_wavlm.py_docs.md)

### `layer_norm`

Occurrences: 8

Context: ... = nn.Dropout(config.hidden_dropout)         self.layer_norm = nn.LayerNorm(config.hidden_size, eps=config.lay...

[View in documentation](modular_wavlm.py_docs.md)

### `layer_norm_eps`

Occurrences: 6

Context: ...orm = nn.LayerNorm(config.hidden_size, eps=config.layer_norm_eps)         self.feed_forward = WavLMFeedForward(con...

[View in documentation](modular_wavlm.py_docs.md)

### `layer_outputs`

Occurrences: 8

Context: ...d zero3 all gpus must run in sync                 layer_outputs = layer(                     hidden_states,      ...

[View in documentation](modular_wavlm.py_docs.md)

### `load_adapter`

Occurrences: 1

Context: ...e AttributeError("Not needed for WavLM")      def load_adapter(self):         raise AttributeError("Not needed f...

[View in documentation](modular_wavlm.py_docs.md)

### `logging`

Occurrences: 2

Context: ...utils import PreTrainedModel from ...utils import logging from ..wav2vec2.modeling_wav2vec2 import (     Wa...

[View in documentation](modular_wavlm.py_docs.md)

### `main_input_name`

Occurrences: 1

Context: ...: WavLMConfig     base_model_prefix = "wavlm"     main_input_name = "input_values"     input_modalities = "audio"  ...

[View in documentation](modular_wavlm.py_docs.md)

### `marginal_probs`

Occurrences: 3

Context: ...ethod     def _compute_perplexity(probs):         marginal_probs = probs.mean(dim=0)         perplexity = torch.ex...

[View in documentation](modular_wavlm.py_docs.md)

### `math`

Occurrences: 5

Context: ...import math from typing import Optional, Union  import torch ...

[View in documentation](modular_wavlm.py_docs.md)

### `max_bucket_distance`

Occurrences: 2

Context: ...nfig.num_buckets,             max_distance=config.max_bucket_distance,             has_relative_position_bias=has_relat...

[View in documentation](modular_wavlm.py_docs.md)

### `max_distance`

Occurrences: 6

Context: ...at = 0.0,         num_buckets: int = 320,         max_distance: int = 800,         has_relative_position_bias: b...

[View in documentation](modular_wavlm.py_docs.md)

### `max_exact`

Occurrences: 6

Context: ...ositions = torch.abs(relative_positions)          max_exact = num_buckets // 2         is_small = relative_po...

[View in documentation](modular_wavlm.py_docs.md)

### `memory_position`

Occurrences: 2

Context: ...(query_length, dtype=torch.long)[:, None]         memory_position = torch.arange(key_length, dtype=torch.long)[None...

[View in documentation](modular_wavlm.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...ations.fsdp import is_fsdp_managed_module from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modular_wavlm.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutput, Wav2Vec2BaseModelOutput f...

[View in documentation](modular_wavlm.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ... BaseModelOutput, Wav2Vec2BaseModelOutput from ...modeling_utils import PreTrainedModel from ...utils import loggi...

[View in documentation](modular_wavlm.py_docs.md)

### `multi_head_attention_forward`

Occurrences: 3

Context: ...Tensor]:         """simple wrapper around torch's multi_head_attention_forward function"""         # self-attention assumes q = ...

[View in documentation](modular_wavlm.py_docs.md)

### `new_zeros`

Occurrences: 1

Context: ...=-1)             codevector_probs = hidden_states.new_zeros(*hidden_states.shape).scatter_(                 -...

[View in documentation](modular_wavlm.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...False     _supports_flex_attn = False      @torch.no_grad()     def _init_weights(self, module):         ""...

[View in documentation](modular_wavlm.py_docs.md)

### `num_attention_heads`

Occurrences: 2

Context: ...=config.hidden_size,             num_heads=config.num_attention_heads,             dropout=config.attention_dropout,   ...

[View in documentation](modular_wavlm.py_docs.md)

### `num_buckets`

Occurrences: 14

Context: ...heads: int,         dropout: float = 0.0,         num_buckets: int = 320,         max_distance: int = 800,     ...

[View in documentation](modular_wavlm.py_docs.md)

### `num_codevector_groups`

Occurrences: 2

Context: ...per().__init__()         self.num_groups = config.num_codevector_groups         self.num_vars = config.num_codevectors_pe...

[View in documentation](modular_wavlm.py_docs.md)

### `num_codevectors_per_group`

Occurrences: 1

Context: ..._codevector_groups         self.num_vars = config.num_codevectors_per_group          if config.codevector_dim % self.num_grou...

[View in documentation](modular_wavlm.py_docs.md)

### `num_groups`

Occurrences: 10

Context: ... config):         super().__init__()         self.num_groups = config.num_codevector_groups         self.num_v...

[View in documentation](modular_wavlm.py_docs.md)

### `num_heads`

Occurrences: 17

Context: ...__(         self,         embed_dim: int,         num_heads: int,         dropout: float = 0.0,         num_b...

[View in documentation](modular_wavlm.py_docs.md)

### `num_hidden_layers`

Occurrences: 2

Context: ...ive_position_bias=(i == 0)) for i in range(config.num_hidden_layers)]         )         self.gradient_checkpointing =...

[View in documentation](modular_wavlm.py_docs.md)

### `num_vars`

Occurrences: 4

Context: ...roups = config.num_codevector_groups         self.num_vars = config.num_codevectors_per_group          if co...

[View in documentation](modular_wavlm.py_docs.md)

### `out_proj`

Occurrences: 3

Context: ...oj = nn.Linear(embed_dim, embed_dim)         self.out_proj = nn.Linear(embed_dim, embed_dim)          self.n...

[View in documentation](modular_wavlm.py_docs.md)

### `output_attentions`

Occurrences: 22

Context: ...tion_bias: Optional[torch.Tensor] = None,         output_attentions: bool = False,         index=0,     ) -> tuple[to...

[View in documentation](modular_wavlm.py_docs.md)

### `output_hidden_states`

Occurrences: 8

Context: ...sk=None,         output_attentions=False,         output_hidden_states=False,         return_dict=True,     ):         a...

[View in documentation](modular_wavlm.py_docs.md)

### `pos_conv_embed`

Occurrences: 4

Context: ...nit__()         self.config = config         self.pos_conv_embed = WavLMPositionalConvEmbedding(config)         se...

[View in documentation](modular_wavlm.py_docs.md)

### `position_bias`

Occurrences: 26

Context: ...tion_mask: Optional[torch.Tensor] = None,         position_bias: Optional[torch.Tensor] = None,         output_at...

[View in documentation](modular_wavlm.py_docs.md)

### `position_embeddings`

Occurrences: 4

Context: ...idden_states[~expand_attention_mask] = 0          position_embeddings = self.pos_conv_embed(hidden_states)         hidd...

[View in documentation](modular_wavlm.py_docs.md)

### `projected`

Occurrences: 1

Context: ...         # 3) compute gate for position bias from projected hidden states         gate_a, gate_b = torch.sigm...

[View in documentation](modular_wavlm.py_docs.md)

### `q_proj`

Occurrences: 3

Context: ...oj = nn.Linear(embed_dim, embed_dim)         self.q_proj = nn.Linear(embed_dim, embed_dim)         self.ou...

[View in documentation](modular_wavlm.py_docs.md)

### `q_proj_weight`

Occurrences: 1

Context: ...       use_separate_proj_weight=True,             q_proj_weight=self.q_proj.weight,             k_proj_weight=sel...

[View in documentation](modular_wavlm.py_docs.md)

### `query_length`

Occurrences: 2

Context: ..._output, attn_weights      def compute_bias(self, query_length: int, key_length: int) -> torch.FloatTensor:     ...

[View in documentation](modular_wavlm.py_docs.md)

### `rel_attn_embed`

Occurrences: 3

Context: ...  if has_relative_position_bias:             self.rel_attn_embed = nn.Embedding(self.num_buckets, self.num_heads) ...

[View in documentation](modular_wavlm.py_docs.md)

### `relative_buckets`

Occurrences: 3

Context: ...     num_buckets = self.num_buckets // 2          relative_buckets = (relative_positions > 0).to(torch.long) * num_b...

[View in documentation](modular_wavlm.py_docs.md)

### `relative_position`

Occurrences: 2

Context: ...ge(key_length, dtype=torch.long)[None, :]         relative_position = memory_position - context_position         rela...

[View in documentation](modular_wavlm.py_docs.md)

### `relative_position_bucket`

Occurrences: 4

Context: ...tion = memory_position - context_position         relative_position_bucket = self._relative_positions_bucket(relative_positi...

[View in documentation](modular_wavlm.py_docs.md)

### `relative_position_if_large`

Occurrences: 5

Context: ...ions_if_large * (num_buckets - max_exact)         relative_position_if_large = (max_exact + relative_positions_if_large).to(to...

[View in documentation](modular_wavlm.py_docs.md)

### `relative_position_proj`

Occurrences: 4

Context: ...1, 3)          # 2) project hidden states         relative_position_proj = self.gru_rel_pos_linear(gated_hidden_states)   ...

[View in documentation](modular_wavlm.py_docs.md)

### `relative_positions`

Occurrences: 7

Context: ... values      def _relative_positions_bucket(self, relative_positions: torch.FloatTensor) -> torch.FloatTensor:        ...

[View in documentation](modular_wavlm.py_docs.md)

### `relative_positions_if_large`

Occurrences: 6

Context: ...s_small = relative_positions < max_exact          relative_positions_if_large = torch.log(relative_positions.float() / max_exac...

[View in documentation](modular_wavlm.py_docs.md)

### `return_dict`

Occurrences: 4

Context: ...alse,         output_hidden_states=False,         return_dict=True,     ):         all_hidden_states = () if ou...

[View in documentation](modular_wavlm.py_docs.md)

### `sequence_length`

Occurrences: 7

Context: ...forward(self, hidden_states):         batch_size, sequence_length, hidden_size = hidden_states.shape          # pro...

[View in documentation](modular_wavlm.py_docs.md)

### `skip_the_layer`

Occurrences: 6

Context: ...dropout_probability = torch.rand([])              skip_the_layer = self.training and i > 0 and (dropout_probabilit...

[View in documentation](modular_wavlm.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ..."input_values"     input_modalities = "audio"     supports_gradient_checkpointing = True     _supports_flash_attn = False     _supp...

[View in documentation](modular_wavlm.py_docs.md)

### `synced_gpus`

Occurrences: 5

Context: ...den_states = self.dropout(hidden_states)          synced_gpus = is_deepspeed_zero3_enabled() or is_fsdp_managed...

[View in documentation](modular_wavlm.py_docs.md)

### `tgt_len`

Occurrences: 7

Context: ...ion layer with relative attention"""         bsz, tgt_len, _ = hidden_states.size()          # first pass o...

[View in documentation](modular_wavlm.py_docs.md)

### `torch`

Occurrences: 42

Context: ...t math from typing import Optional, Union  import torch import torch.nn as nn import torch.nn.functional ...

[View in documentation](modular_wavlm.py_docs.md)

### `torch.nn`

Occurrences: 2

Context: ...yping import Optional, Union  import torch import torch.nn as nn import torch.nn.functional as F  from ... i...

[View in documentation](modular_wavlm.py_docs.md)

### `torch.nn.functional`

Occurrences: 1

Context: ... Union  import torch import torch.nn as nn import torch.nn.functional as F  from ... import initialization as init from...

[View in documentation](modular_wavlm.py_docs.md)

### `torch_multi_head_self_attention`

Occurrences: 2

Context: ...t_len))          attn_output, attn_weights = self.torch_multi_head_self_attention(             hidden_states, attention_mask, gated...

[View in documentation](modular_wavlm.py_docs.md)

### `type_as`

Occurrences: 1

Context: ...)             codevector_probs = codevector_probs.type_as(hidden_states)              # compute perplexity ...

[View in documentation](modular_wavlm.py_docs.md)

### `typing`

Occurrences: 1

Context: ...import math from typing import Optional, Union  import torch import torch...

[View in documentation](modular_wavlm.py_docs.md)

### `use_separate_proj_weight`

Occurrences: 1

Context: ...ons,             gated_position_bias,             use_separate_proj_weight=True,             q_proj_weight=self.q_proj.weigh...

[View in documentation](modular_wavlm.py_docs.md)

### `v_proj`

Occurrences: 3

Context: ...oj = nn.Linear(embed_dim, embed_dim)         self.v_proj = nn.Linear(embed_dim, embed_dim)         self.q_...

[View in documentation](modular_wavlm.py_docs.md)

### `v_proj_weight`

Occurrences: 1

Context: ...    k_proj_weight=self.k_proj.weight,             v_proj_weight=self.v_proj.weight,         )          # [Seq_Len...

[View in documentation](modular_wavlm.py_docs.md)

### `weight_proj`

Occurrences: 4

Context: ...or_dim // self.num_groups)         )         self.weight_proj = nn.Linear(config.conv_dim[-1], self.num_groups ...

[View in documentation](modular_wavlm.py_docs.md)

