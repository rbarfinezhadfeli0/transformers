# Keywords: modular_sew.py

**File**: `src/transformers/models/sew/modular_sew.py`
**Keywords extracted**: 141

---

## Keyword Index

### `ACT2FN`

Occurrences: 3

Context: ...initialization as init from ...activations import ACT2FN from ...integrations.deepspeed import is_deepspee...

[View in documentation](modular_sew.py_docs.md)

### `BaseModelOutput`

Occurrences: 4

Context: ...dp_managed_module from ...modeling_outputs import BaseModelOutput from ...modeling_utils import PreTrainedModel fro...

[View in documentation](modular_sew.py_docs.md)

### `BoolTensor`

Occurrences: 1

Context: ...]:         r"""         mask_time_indices (`torch.BoolTensor` of shape `(batch_size, sequence_length)`, *optio...

[View in documentation](modular_sew.py_docs.md)

### `FloatTensor`

Occurrences: 3

Context: ...tates(         self,         hidden_states: torch.FloatTensor,         mask_time_indices: Optional[torch.FloatT...

[View in documentation](modular_sew.py_docs.md)

### `GatheredParameters`

Occurrences: 3

Context: ...import deepspeed              with deepspeed.zero.GatheredParameters(self.conv.weight, modifier_rank=0):              ...

[View in documentation](modular_sew.py_docs.md)

### `GroupNorm`

Occurrences: 1

Context: ...        elif isinstance(module, (nn.LayerNorm, nn.GroupNorm)):             init.zeros_(module.bias)          ...

[View in documentation](modular_sew.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ... coding=utf-8 # Copyright 2021 ASAPP Inc. and the HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modular_sew.py_docs.md)

### `LayerDrop`

Occurrences: 1

Context: ...dden_states + (hidden_states,)              # add LayerDrop (see https://huggingface.co/papers/1909.11556 for...

[View in documentation](modular_sew.py_docs.md)

### `LayerNorm`

Occurrences: 3

Context: ...nfig.squeeze_factor)         self.layer_norm = nn.LayerNorm(config.hidden_size, eps=config.layer_norm_eps)   ...

[View in documentation](modular_sew.py_docs.md)

### `LongTensor`

Occurrences: 3

Context: ...t_output_lengths(self, input_lengths: Union[torch.LongTensor, int]):         """         Computes the output l...

[View in documentation](modular_sew.py_docs.md)

### `ModuleList`

Occurrences: 1

Context: ...t(config.hidden_dropout)         self.layers = nn.ModuleList([SEWEncoderLayer(config) for _ in range(config.nu...

[View in documentation](modular_sew.py_docs.md)

### `Optional`

Occurrences: 9

Context: ...rch SEW model."""  import math from typing import Optional, Union  import torch from torch import nn  from ....

[View in documentation](modular_sew.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ...ort BaseModelOutput from ...modeling_utils import PreTrainedModel from ...utils import auto_docstring from ..wav2ve...

[View in documentation](modular_sew.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch SEW model."""  import math from typing import Opt...

[View in documentation](modular_sew.py_docs.md)

### `SEWAttention`

Occurrences: 1

Context: ...Encoder(Wav2Vec2FeatureEncoder):     pass   class SEWAttention(Wav2Vec2Attention):     pass   class SEWFeedForwa...

[View in documentation](modular_sew.py_docs.md)

### `SEWConfig`

Occurrences: 3

Context: ...te_mask_indices, ) from .configuration_sew import SEWConfig   _HIDDEN_STATES_START_POSITION = 1   class SEWNo...

[View in documentation](modular_sew.py_docs.md)

### `SEWEncoder`

Occurrences: 2

Context: ...oderLayer(Wav2Vec2EncoderLayer):     pass   class SEWEncoder(nn.Module):     def __init__(self, config):      ...

[View in documentation](modular_sew.py_docs.md)

### `SEWEncoderLayer`

Occurrences: 2

Context: ...eedForward(Wav2Vec2FeedForward):     pass   class SEWEncoderLayer(Wav2Vec2EncoderLayer):     pass   class SEWEncode...

[View in documentation](modular_sew.py_docs.md)

### `SEWFeatureEncoder`

Occurrences: 2

Context: ..._embed_dim)          return hidden_states   class SEWFeatureEncoder(Wav2Vec2FeatureEncoder):     pass   class SEWAtte...

[View in documentation](modular_sew.py_docs.md)

### `SEWFeedForward`

Occurrences: 1

Context: ...SEWAttention(Wav2Vec2Attention):     pass   class SEWFeedForward(Wav2Vec2FeedForward):     pass   class SEWEncoder...

[View in documentation](modular_sew.py_docs.md)

### `SEWForCTC`

Occurrences: 2

Context: ...ons=encoder_outputs.attentions,         )   class SEWForCTC(Wav2Vec2ForCTC):     pass   class SEWForSequenceC...

[View in documentation](modular_sew.py_docs.md)

### `SEWForSequenceClassification`

Occurrences: 2

Context: ...class SEWForCTC(Wav2Vec2ForCTC):     pass   class SEWForSequenceClassification(Wav2Vec2ForSequenceClassification):     pass   __...

[View in documentation](modular_sew.py_docs.md)

### `SEWGroupNormConvLayer`

Occurrences: 1

Context: ...yer(Wav2Vec2LayerNormConvLayer):     pass   class SEWGroupNormConvLayer(Wav2Vec2GroupNormConvLayer):     pass   class SEW...

[View in documentation](modular_sew.py_docs.md)

### `SEWLayerNormConvLayer`

Occurrences: 1

Context: ...r(Wav2Vec2NoLayerNormConvLayer):     pass   class SEWLayerNormConvLayer(Wav2Vec2LayerNormConvLayer):     pass   class SEW...

[View in documentation](modular_sew.py_docs.md)

### `SEWModel`

Occurrences: 2

Context: ...    return attention_mask   @auto_docstring class SEWModel(SEWPreTrainedModel):     def __init__(self, confi...

[View in documentation](modular_sew.py_docs.md)

### `SEWNoLayerNormConvLayer`

Occurrences: 1

Context: ...onfig   _HIDDEN_STATES_START_POSITION = 1   class SEWNoLayerNormConvLayer(Wav2Vec2NoLayerNormConvLayer):     pass   class S...

[View in documentation](modular_sew.py_docs.md)

### `SEWPositionalConvEmbedding`

Occurrences: 3

Context: ...yer(Wav2Vec2GroupNormConvLayer):     pass   class SEWPositionalConvEmbedding(nn.Module):     def __init__(self, config):      ...

[View in documentation](modular_sew.py_docs.md)

### `SEWPreTrainedModel`

Occurrences: 3

Context: ...elf_attentions,         )   @auto_docstring class SEWPreTrainedModel(PreTrainedModel):     config: SEWConfig     base_...

[View in documentation](modular_sew.py_docs.md)

### `SEWSamePadLayer`

Occurrences: 2

Context: ...nv, name="weight", dim=2)          self.padding = SEWSamePadLayer(config.num_conv_pos_embeddings)         self.acti...

[View in documentation](modular_sew.py_docs.md)

### `SEWUpsampling`

Occurrences: 2

Context: ...ePadLayer(Wav2Vec2SamePadLayer):     pass   class SEWUpsampling(nn.Module):     def __init__(self, config):      ...

[View in documentation](modular_sew.py_docs.md)

### `SpecAugment`

Occurrences: 4

Context: ...s and/or along feature axis according to         [SpecAugment](https://huggingface.co/papers/1904.08779).      ...

[View in documentation](modular_sew.py_docs.md)

### `__init__`

Occurrences: 8

Context: ...ss SEWPositionalConvEmbedding(nn.Module):     def __init__(self, config):         super().__init__()        ...

[View in documentation](modular_sew.py_docs.md)

### `_conv_out_length`

Occurrences: 2

Context: ...the convolutional layers         """          def _conv_out_length(input_length, kernel_size, stride):             #...

[View in documentation](modular_sew.py_docs.md)

### `_get_feat_extract_output_lengths`

Occurrences: 2

Context: ...ne:             init.zeros_(module.bias)      def _get_feat_extract_output_lengths(self, input_lengths: Union[torch.LongTensor, int]...

[View in documentation](modular_sew.py_docs.md)

### `_get_feature_vector_attention_mask`

Occurrences: 2

Context: ...e, stride)          return input_lengths      def _get_feature_vector_attention_mask(self, feature_vector_length: int, attention_mask:...

[View in documentation](modular_sew.py_docs.md)

### `_init_weights`

Occurrences: 1

Context: ...o the mask creation      @torch.no_grad()     def _init_weights(self, module):         """Initialize the weights"...

[View in documentation](modular_sew.py_docs.md)

### `_mask_hidden_states`

Occurrences: 3

Context: ...s.models.wav2vec2.modeling_wav2vec2.Wav2Vec2Model._mask_hidden_states     def _mask_hidden_states(         self,       ...

[View in documentation](modular_sew.py_docs.md)

### `all_hidden_states`

Occurrences: 7

Context: ...s=False,         return_dict=True,     ):         all_hidden_states = () if output_hidden_states else None         al...

[View in documentation](modular_sew.py_docs.md)

### `all_self_attentions`

Occurrences: 5

Context: ...es = () if output_hidden_states else None         all_self_attentions = () if output_attentions else None          if a...

[View in documentation](modular_sew.py_docs.md)

### `apply_spec_augment`

Occurrences: 2

Context: ...apers/1904.08779).         """          # `config.apply_spec_augment` can set masking to False         if not getattr(...

[View in documentation](modular_sew.py_docs.md)

### `attention_ids`

Occurrences: 2

Context: ...[1] // self.config.squeeze_factor                 attention_ids = (                     torch.arange(0, max_encod...

[View in documentation](modular_sew.py_docs.md)

### `attention_mask`

Occurrences: 43

Context: ...ard(         self,         hidden_states,         attention_mask=None,         output_attentions=False,         ou...

[View in documentation](modular_sew.py_docs.md)

### `auto_docstring`

Occurrences: 4

Context: ...utils import PreTrainedModel from ...utils import auto_docstring from ..wav2vec2.modeling_wav2vec2 import (     Wa...

[View in documentation](modular_sew.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...Model(PreTrainedModel):     config: SEWConfig     base_model_prefix = "sew"     main_input_name = "input_values"     ...

[View in documentation](modular_sew.py_docs.md)

### `batch_size`

Occurrences: 6

Context: ...hs(attention_mask.sum(-1)).to(torch.long)         batch_size = attention_mask.shape[0]          attention_mask...

[View in documentation](modular_sew.py_docs.md)

### `configuration_sew`

Occurrences: 1

Context: ...2SamePadLayer,     _compute_mask_indices, ) from .configuration_sew import SEWConfig   _HIDDEN_STATES_START_POSITION ...

[View in documentation](modular_sew.py_docs.md)

### `conv_dim`

Occurrences: 3

Context: ...ig)         self.layer_norm = nn.LayerNorm(config.conv_dim[-1], eps=config.layer_norm_eps)          self.pro...

[View in documentation](modular_sew.py_docs.md)

### `conv_kernel`

Occurrences: 1

Context: ...       for kernel_size, stride in zip(self.config.conv_kernel, self.config.conv_stride):             input_leng...

[View in documentation](modular_sew.py_docs.md)

### `conv_stride`

Occurrences: 1

Context: ...tride in zip(self.config.conv_kernel, self.config.conv_stride):             input_lengths = _conv_out_length(in...

[View in documentation](modular_sew.py_docs.md)

### `deepspeed`

Occurrences: 9

Context: ......activations import ACT2FN from ...integrations.deepspeed import is_deepspeed_zero3_enabled from ...integra...

[View in documentation](modular_sew.py_docs.md)

### `dropout_probability`

Occurrences: 2

Context: ...co/papers/1909.11556 for description)             dropout_probability = torch.rand([])              skip_the_layer = se...

[View in documentation](modular_sew.py_docs.md)

### `encoder_outputs`

Occurrences: 5

Context: ...es, mask_time_indices=mask_time_indices)          encoder_outputs = self.encoder(             hidden_states,       ...

[View in documentation](modular_sew.py_docs.md)

### `expand_attention_mask`

Occurrences: 3

Context: ...       if attention_mask is not None:             expand_attention_mask = attention_mask.unsqueeze(-1).repeat(1, 1, hidde...

[View in documentation](modular_sew.py_docs.md)

### `extract_features`

Occurrences: 8

Context: ...ot None else self.config.use_return_dict          extract_features = self.feature_extractor(input_values)         ex...

[View in documentation](modular_sew.py_docs.md)

### `feat_extract_activation`

Occurrences: 2

Context: ...beddings)         self.activation = ACT2FN[config.feat_extract_activation]      def forward(self, hidden_states):         h...

[View in documentation](modular_sew.py_docs.md)

### `feat_proj_dropout`

Occurrences: 1

Context: ...         self.feature_dropout = nn.Dropout(config.feat_proj_dropout)          if config.mask_time_prob > 0.0 or confi...

[View in documentation](modular_sew.py_docs.md)

### `feature_dropout`

Occurrences: 2

Context: ...ig.conv_dim[-1], config.hidden_size)         self.feature_dropout = nn.Dropout(config.feat_proj_dropout)          i...

[View in documentation](modular_sew.py_docs.md)

### `feature_extractor`

Occurrences: 2

Context: ...config)         self.config = config         self.feature_extractor = SEWFeatureEncoder(config)         self.layer_no...

[View in documentation](modular_sew.py_docs.md)

### `feature_projection`

Occurrences: 2

Context: ...       if self.project_features:             self.feature_projection = nn.Linear(config.conv_dim[-1], config.hidden_si...

[View in documentation](modular_sew.py_docs.md)

### `feature_vector_length`

Occurrences: 2

Context: ...     def _get_feature_vector_attention_mask(self, feature_vector_length: int, attention_mask: torch.LongTensor):         ...

[View in documentation](modular_sew.py_docs.md)

### `forward`

Occurrences: 4

Context: ...= ACT2FN[config.feat_extract_activation]      def forward(self, hidden_states):         hidden_states = sel...

[View in documentation](modular_sew.py_docs.md)

### `gradient_checkpointing`

Occurrences: 1

Context: ...elf.upsample = SEWUpsampling(config)         self.gradient_checkpointing = False      def forward(         self,         h...

[View in documentation](modular_sew.py_docs.md)

### `hidden_dropout`

Occurrences: 1

Context: ...orm_eps)         self.dropout = nn.Dropout(config.hidden_dropout)         self.layers = nn.ModuleList([SEWEncoderL...

[View in documentation](modular_sew.py_docs.md)

### `hidden_size`

Occurrences: 10

Context: ...        self.conv = nn.Conv1d(             config.hidden_size,             config.hidden_size,             kern...

[View in documentation](modular_sew.py_docs.md)

### `hidden_states`

Occurrences: 72

Context: ...g.feat_extract_activation]      def forward(self, hidden_states):         hidden_states = self.conv(hidden_states...

[View in documentation](modular_sew.py_docs.md)

### `https`

Occurrences: 3

Context: ...hidden_states,)              # add LayerDrop (see https://huggingface.co/papers/1909.11556 for descriptio...

[View in documentation](modular_sew.py_docs.md)

### `in_channels`

Occurrences: 1

Context: ...qrt(1 / (module.conv.kernel_size[0] * module.conv.in_channels)),             )             init.constant_(modul...

[View in documentation](modular_sew.py_docs.md)

### `initialization`

Occurrences: 1

Context: ...mport torch from torch import nn  from ... import initialization as init from ...activations import ACT2FN from .....

[View in documentation](modular_sew.py_docs.md)

### `initializer_range`

Occurrences: 1

Context: ....normal_(module.weight, mean=0.0, std=self.config.initializer_range)         elif isinstance(module, (nn.LayerNorm, n...

[View in documentation](modular_sew.py_docs.md)

### `input_length`

Occurrences: 2

Context: ... layers         """          def _conv_out_length(input_length, kernel_size, stride):             # 1D convoluti...

[View in documentation](modular_sew.py_docs.md)

### `input_lengths`

Occurrences: 6

Context: ...tes[~expand_attention_mask] = 0.0                 input_lengths = (attention_mask.long()).sum(-1)                ...

[View in documentation](modular_sew.py_docs.md)

### `input_modalities`

Occurrences: 1

Context: ... = "sew"     main_input_name = "input_values"     input_modalities = "audio"     supports_gradient_checkpointing = T...

[View in documentation](modular_sew.py_docs.md)

### `input_values`

Occurrences: 3

Context: ... base_model_prefix = "sew"     main_input_name = "input_values"     input_modalities = "audio"     supports_grad...

[View in documentation](modular_sew.py_docs.md)

### `is_deepspeed_zero3_enabled`

Occurrences: 4

Context: ...port ACT2FN from ...integrations.deepspeed import is_deepspeed_zero3_enabled from ...integrations.fsdp import is_fsdp_managed_...

[View in documentation](modular_sew.py_docs.md)

### `is_fsdp_managed_module`

Occurrences: 2

Context: ...ed_zero3_enabled from ...integrations.fsdp import is_fsdp_managed_module from ...modeling_outputs import BaseModelOutput f...

[View in documentation](modular_sew.py_docs.md)

### `kaiming_normal_`

Occurrences: 3

Context: ...], modifier_rank=0):                         init.kaiming_normal_(module.weight)                 else:             ...

[View in documentation](modular_sew.py_docs.md)

### `kernel_size`

Occurrences: 6

Context: ...size,             config.hidden_size,             kernel_size=config.num_conv_pos_embeddings,             paddi...

[View in documentation](modular_sew.py_docs.md)

### `last_hidden_state`

Occurrences: 2

Context: ...None)         return BaseModelOutput(             last_hidden_state=hidden_states,             hidden_states=all_hidd...

[View in documentation](modular_sew.py_docs.md)

### `layer_norm`

Occurrences: 4

Context: ...ueeze_factor, config.squeeze_factor)         self.layer_norm = nn.LayerNorm(config.hidden_size, eps=config.lay...

[View in documentation](modular_sew.py_docs.md)

### `layer_norm_eps`

Occurrences: 2

Context: ...orm = nn.LayerNorm(config.hidden_size, eps=config.layer_norm_eps)         self.dropout = nn.Dropout(config.hidden_...

[View in documentation](modular_sew.py_docs.md)

### `layer_outputs`

Occurrences: 4

Context: ...d zero3 all gpus must run in sync                 layer_outputs = layer(                     hidden_states, atten...

[View in documentation](modular_sew.py_docs.md)

### `main_input_name`

Occurrences: 1

Context: ...nfig: SEWConfig     base_model_prefix = "sew"     main_input_name = "input_values"     input_modalities = "audio"  ...

[View in documentation](modular_sew.py_docs.md)

### `mask_feature_indices`

Occurrences: 6

Context: ... apply SpecAugment along feature axis             mask_feature_indices = _compute_mask_indices(                 (batch_s...

[View in documentation](modular_sew.py_docs.md)

### `mask_feature_length`

Occurrences: 1

Context: ...ure_prob,                 mask_length=self.config.mask_feature_length,                 min_masks=self.config.mask_featu...

[View in documentation](modular_sew.py_docs.md)

### `mask_feature_min_masks`

Occurrences: 1

Context: ...ure_length,                 min_masks=self.config.mask_feature_min_masks,             )             mask_feature_indices =...

[View in documentation](modular_sew.py_docs.md)

### `mask_feature_prob`

Occurrences: 3

Context: ...         if config.mask_time_prob > 0.0 or config.mask_feature_prob > 0.0:             self.masked_spec_embed = nn.Pa...

[View in documentation](modular_sew.py_docs.md)

### `mask_length`

Occurrences: 2

Context: ..._prob=self.config.mask_time_prob,                 mask_length=self.config.mask_time_length,                 att...

[View in documentation](modular_sew.py_docs.md)

### `mask_prob`

Occurrences: 2

Context: ...   (batch_size, sequence_length),                 mask_prob=self.config.mask_time_prob,                 mask_...

[View in documentation](modular_sew.py_docs.md)

### `mask_time_indices`

Occurrences: 12

Context: ...        hidden_states: torch.FloatTensor,         mask_time_indices: Optional[torch.FloatTensor] = None,         atte...

[View in documentation](modular_sew.py_docs.md)

### `mask_time_length`

Occurrences: 1

Context: ...ime_prob,                 mask_length=self.config.mask_time_length,                 attention_mask=attention_mask,  ...

[View in documentation](modular_sew.py_docs.md)

### `mask_time_min_masks`

Occurrences: 1

Context: ...ntion_mask,                 min_masks=self.config.mask_time_min_masks,             )             mask_time_indices = to...

[View in documentation](modular_sew.py_docs.md)

### `mask_time_prob`

Occurrences: 3

Context: ...pout(config.feat_proj_dropout)          if config.mask_time_prob > 0.0 or config.mask_feature_prob > 0.0:         ...

[View in documentation](modular_sew.py_docs.md)

### `masked_spec_embed`

Occurrences: 3

Context: ... config.mask_feature_prob > 0.0:             self.masked_spec_embed = nn.Parameter(torch.Tensor(config.hidden_size).u...

[View in documentation](modular_sew.py_docs.md)

### `math`

Occurrences: 2

Context: ...der the License. """PyTorch SEW model."""  import math from typing import Optional, Union  import torch ...

[View in documentation](modular_sew.py_docs.md)

### `max_encoder_length`

Occurrences: 2

Context: ...ths // self.config.squeeze_factor                 max_encoder_length = hidden_states.shape[1] // self.config.squeeze_f...

[View in documentation](modular_sew.py_docs.md)

### `min_length`

Occurrences: 3

Context: ..._hidden_states = self.pool(hidden_states)         min_length = min(position_embeddings.size(-1), pooled_hidden...

[View in documentation](modular_sew.py_docs.md)

### `min_masks`

Occurrences: 2

Context: ...   attention_mask=attention_mask,                 min_masks=self.config.mask_time_min_masks,             )   ...

[View in documentation](modular_sew.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ...ations.fsdp import is_fsdp_managed_module from ...modeling_outputs import BaseModelOutput from ...modeling_utils imp...

[View in documentation](modular_sew.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: .....modeling_outputs import BaseModelOutput from ...modeling_utils import PreTrainedModel from ...utils import auto_...

[View in documentation](modular_sew.py_docs.md)

### `modifier_rank`

Occurrences: 3

Context: ...epspeed.zero.GatheredParameters(self.conv.weight, modifier_rank=0):                 self.conv = weight_norm(self....

[View in documentation](modular_sew.py_docs.md)

### `n_input_timesteps`

Occurrences: 3

Context: ...tention_mask.shape[-1]                 )          n_input_timesteps = hidden_states.shape[1]          hidden_states =...

[View in documentation](modular_sew.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ... a proper look into the mask creation      @torch.no_grad()     def _init_weights(self, module):         ""...

[View in documentation](modular_sew.py_docs.md)

### `num_conv_pos_embedding_groups`

Occurrences: 1

Context: ...nv_pos_embeddings // 2,             groups=config.num_conv_pos_embedding_groups,             stride=config.squeeze_factor,       ...

[View in documentation](modular_sew.py_docs.md)

### `num_conv_pos_embeddings`

Occurrences: 3

Context: ...onfig.hidden_size,             kernel_size=config.num_conv_pos_embeddings,             padding=config.num_conv_pos_embeddin...

[View in documentation](modular_sew.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...st([SEWEncoderLayer(config) for _ in range(config.num_hidden_layers)])         self.upsample = SEWUpsampling(config) ...

[View in documentation](modular_sew.py_docs.md)

### `output_attentions`

Occurrences: 12

Context: ...dden_states,         attention_mask=None,         output_attentions=False,         output_hidden_states=False,       ...

[View in documentation](modular_sew.py_docs.md)

### `output_hidden_states`

Occurrences: 11

Context: ...sk=None,         output_attentions=False,         output_hidden_states=False,         return_dict=True,     ):         a...

[View in documentation](modular_sew.py_docs.md)

### `output_lengths`

Occurrences: 7

Context: ...              # apply pooling formula to get real output_lengths                 output_lengths = input_lengths //...

[View in documentation](modular_sew.py_docs.md)

### `pooled_hidden_states`

Occurrences: 3

Context: ...ings = self.pos_conv_embed(hidden_states)         pooled_hidden_states = self.pool(hidden_states)         min_length = m...

[View in documentation](modular_sew.py_docs.md)

### `pos_conv_embed`

Occurrences: 2

Context: ...nit__()         self.config = config         self.pos_conv_embed = SEWPositionalConvEmbedding(config)         self...

[View in documentation](modular_sew.py_docs.md)

### `position_embeddings`

Occurrences: 3

Context: ...en_states = hidden_states.transpose(1, 2)         position_embeddings = self.pos_conv_embed(hidden_states)         pool...

[View in documentation](modular_sew.py_docs.md)

### `post_init`

Occurrences: 1

Context: ...e weights and apply final processing         self.post_init()      # Copied from transformers.models.wav2vec2...

[View in documentation](modular_sew.py_docs.md)

### `proj_codevector_dim`

Occurrences: 1

Context: ...             masked extracted features in *config.proj_codevector_dim* space.         """         output_attentions = o...

[View in documentation](modular_sew.py_docs.md)

### `project_features`

Occurrences: 3

Context: ...dim[-1], eps=config.layer_norm_eps)          self.project_features = config.conv_dim[-1] != config.hidden_size      ...

[View in documentation](modular_sew.py_docs.md)

### `register_external_parameter`

Occurrences: 2

Context: ...v = self.conv.weight_v             deepspeed.zero.register_external_parameter(self, weight_v)             deepspeed.zero.regist...

[View in documentation](modular_sew.py_docs.md)

### `return_dict`

Occurrences: 9

Context: ...alse,         output_hidden_states=False,         return_dict=True,     ):         all_hidden_states = () if ou...

[View in documentation](modular_sew.py_docs.md)

### `rounding_mode`

Occurrences: 1

Context: ...urn torch.div(input_length - kernel_size, stride, rounding_mode="floor") + 1          for kernel_size, stride in ...

[View in documentation](modular_sew.py_docs.md)

### `sequence_length`

Occurrences: 4

Context: ...y SpecAugment along time axis         batch_size, sequence_length, hidden_size = hidden_states.size()          if m...

[View in documentation](modular_sew.py_docs.md)

### `skip_the_layer`

Occurrences: 3

Context: ...dropout_probability = torch.rand([])              skip_the_layer = self.training and dropout_probability < self.co...

[View in documentation](modular_sew.py_docs.md)

### `squeeze_factor`

Occurrences: 12

Context: ...v_pos_embedding_groups,             stride=config.squeeze_factor,         )          weight_norm = nn.utils.weight...

[View in documentation](modular_sew.py_docs.md)

### `src_embed_dim`

Occurrences: 2

Context: ...nels to sequence length             bsz, src_len, src_embed_dim = hidden_states.size()             tgt_len = src_...

[View in documentation](modular_sew.py_docs.md)

### `src_len`

Occurrences: 3

Context: ...ding channels to sequence length             bsz, src_len, src_embed_dim = hidden_states.size()            ...

[View in documentation](modular_sew.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ..."input_values"     input_modalities = "audio"     supports_gradient_checkpointing = True     _supports_flash_attn = True     _suppo...

[View in documentation](modular_sew.py_docs.md)

### `synced_gpus`

Occurrences: 2

Context: ...den_states = self.dropout(hidden_states)          synced_gpus = is_deepspeed_zero3_enabled() or is_fsdp_managed...

[View in documentation](modular_sew.py_docs.md)

### `tgt_embed_dim`

Occurrences: 3

Context: ...t_len = src_len * self.squeeze_factor             tgt_embed_dim = src_embed_dim // self.squeeze_factor           ...

[View in documentation](modular_sew.py_docs.md)

### `tgt_len`

Occurrences: 2

Context: ... src_embed_dim = hidden_states.size()             tgt_len = src_len * self.squeeze_factor             tgt_e...

[View in documentation](modular_sew.py_docs.md)

### `torch`

Occurrences: 25

Context: ...t math from typing import Optional, Union  import torch from torch import nn  from ... import initializat...

[View in documentation](modular_sew.py_docs.md)

### `transformers.models.wav2vec2.modeling_wav2vec2.Wav2Vec2Model._mask_hidden_states`

Occurrences: 1

Context: ...ssing         self.post_init()      # Copied from transformers.models.wav2vec2.modeling_wav2vec2.Wav2Vec2Model._mask_hidden_states     def _mask_hidden_states(         self,       ...

[View in documentation](modular_sew.py_docs.md)

### `typing`

Occurrences: 1

Context: ...cense. """PyTorch SEW model."""  import math from typing import Optional, Union  import torch from torch i...

[View in documentation](modular_sew.py_docs.md)

### `use_return_dict`

Occurrences: 1

Context: ..._dict if return_dict is not None else self.config.use_return_dict          extract_features = self.feature_extracto...

[View in documentation](modular_sew.py_docs.md)

### `weight_g`

Occurrences: 6

Context: ...r(self.conv, "parametrizations"):                 weight_g = self.conv.parametrizations.weight.original0    ...

[View in documentation](modular_sew.py_docs.md)

### `weight_norm`

Occurrences: 7

Context: ... stride=config.squeeze_factor,         )          weight_norm = nn.utils.weight_norm         if hasattr(nn.util...

[View in documentation](modular_sew.py_docs.md)

### `weight_v`

Occurrences: 6

Context: ...parametrizations.weight.original0                 weight_v = self.conv.parametrizations.weight.original1    ...

[View in documentation](modular_sew.py_docs.md)

