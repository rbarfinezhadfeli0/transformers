# Keywords: modeling_data2vec_audio.py

**File**: `src/transformers/models/data2vec/modeling_data2vec_audio.py`
**Keywords extracted**: 268

---

## Keyword Index

### `ACT2FN`

Occurrences: 4

Context: ...initialization as init from ...activations import ACT2FN from ...integrations.deepspeed import is_deepspee...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `ALL_ATTENTION_FUNCTIONS`

Occurrences: 2

Context: ...   XVectorOutput, ) from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import ...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `AMSoftmaxLoss`

Occurrences: 2

Context: ... attentions=outputs.attentions,         )   class AMSoftmaxLoss(nn.Module):     def __init__(self, input_dim, num...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `AutoProcessor`

Occurrences: 3

Context: ...  To prepare the array into `input_values`, the [`AutoProcessor`] should be used for padding and conversion      ...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `BaseModelOutput`

Occurrences: 2

Context: ...intingLayer from ...modeling_outputs import (     BaseModelOutput,     CausalLMOutput,     SequenceClassifierOutput...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `BoolTensor`

Occurrences: 1

Context: ...]:         r"""         mask_time_indices (`torch.BoolTensor` of shape `(batch_size, sequence_length)`, *optio...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `Callable`

Occurrences: 2

Context: ... math import warnings from collections.abc import Callable from typing import Optional, Union  import numpy ...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `CrossEntropyLoss`

Occurrences: 4

Context: ...t torch from torch import nn from torch.nn import CrossEntropyLoss  from ... import initialization as init from ...a...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `Data2VecAudioAdapter`

Occurrences: 2

Context: ...tes, dim=1)          return hidden_states   class Data2VecAudioAdapter(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `Data2VecAudioAdapterLayer`

Occurrences: 2

Context: ...attentions=all_self_attentions,         )   class Data2VecAudioAdapterLayer(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `Data2VecAudioAttention`

Occurrences: 2

Context: ...s()      return attn_output, attn_weights   class Data2VecAudioAttention(nn.Module):     """Multi-headed attention from 'A...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `Data2VecAudioConfig`

Occurrences: 4

Context: ...ailable from .configuration_data2vec_audio import Data2VecAudioConfig   class Data2VecAudioConvLayer(GradientCheckpoint...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `Data2VecAudioConvLayer`

Occurrences: 2

Context: ...data2vec_audio import Data2VecAudioConfig   class Data2VecAudioConvLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `Data2VecAudioEncoder`

Occurrences: 2

Context: ...= (attn_weights,)          return outputs   class Data2VecAudioEncoder(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `Data2VecAudioEncoderLayer`

Occurrences: 2

Context: ...dden_states)         return hidden_states   class Data2VecAudioEncoderLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `Data2VecAudioFeatureEncoder`

Occurrences: 2

Context: ...nspose(1, 2)         return hidden_states   class Data2VecAudioFeatureEncoder(nn.Module):     """Construct the features from ra...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `Data2VecAudioFeatureProjection`

Occurrences: 3

Context: ...den_states)          return hidden_states   class Data2VecAudioFeatureProjection(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `Data2VecAudioFeedForward`

Occurrences: 2

Context: ...   return attn_output, attn_weights, None   class Data2VecAudioFeedForward(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `Data2VecAudioForAudioFrameClassification`

Occurrences: 2

Context: ...uts.attentions,         )   @auto_docstring class Data2VecAudioForAudioFrameClassification(Data2VecAudioPreTrainedModel):     def __init__(s...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `Data2VecAudioForCTC`

Occurrences: 4

Context: ...st Temporal Classification (CTC).     """ ) class Data2VecAudioForCTC(Data2VecAudioPreTrainedModel):     def __init__(s...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `Data2VecAudioForSequenceClassification`

Occurrences: 2

Context: ...like     SUPERB Keyword Spotting.     """ ) class Data2VecAudioForSequenceClassification(Data2VecAudioPreTrainedModel):     def __init__(s...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `Data2VecAudioForXVector`

Occurrences: 2

Context: ... tasks like Speaker Verification.     """ ) class Data2VecAudioForXVector(Data2VecAudioPreTrainedModel):     def __init__(s...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `Data2VecAudioModel`

Occurrences: 6

Context: ...= Wav2Vec2BaseModelOutput   @auto_docstring class Data2VecAudioModel(Data2VecAudioPreTrainedModel):     def __init__(s...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `Data2VecAudioPadLayer`

Occurrences: 2

Context: ...dden_states)         return hidden_states   class Data2VecAudioPadLayer(nn.Module):     def __init__(self, num_conv_pos_e...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `Data2VecAudioPositionalConvEmbedding`

Occurrences: 2

Context: ...dden_states)         return hidden_states   class Data2VecAudioPositionalConvEmbedding(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `Data2VecAudioPositionalConvLayer`

Occurrences: 3

Context: ..._pad_remove]         return hidden_states   class Data2VecAudioPositionalConvLayer(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `Data2VecAudioPreTrainedModel`

Occurrences: 7

Context: ...     return hidden_states   @auto_docstring class Data2VecAudioPreTrainedModel(PreTrainedModel):     config: Data2VecAudioConfig...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `FlashAttentionKwargs`

Occurrences: 2

Context: ...ask from ...modeling_flash_attention_utils import FlashAttentionKwargs from ...modeling_layers import GradientCheckpoint...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `FloatTensor`

Occurrences: 9

Context: ...tates(         self,         hidden_states: torch.FloatTensor,         mask_time_indices: Optional[torch.FloatT...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 3

Context: ...ashAttentionKwargs from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import (     BaseModelOu...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `GroupNorm`

Occurrences: 1

Context: ...        elif isinstance(module, (nn.LayerNorm, nn.GroupNorm)):             if module.bias is not None:       ...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨 # coding=utf-8 # Copyright 2022 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `LayerDrop`

Occurrences: 1

Context: ...dden_states + (hidden_states,)              # add LayerDrop (see https://huggingface.co/papers/1909.11556 for...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `LayerNorm`

Occurrences: 8

Context: ...conv_bias,         )         self.layer_norm = nn.LayerNorm(self.out_conv_dim, elementwise_affine=True)      ...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `LoRA`

Occurrences: 3

Context: ...     warnings.warn(                     "Detected LoRA on TDNNLayer. LoRA weights won't be applied due t...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `LongTensor`

Occurrences: 9

Context: ...lengths(         self, input_lengths: Union[torch.LongTensor, int], add_adapter: Optional[bool] = None     ): ...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `LoraLayer`

Occurrences: 2

Context: ...lable():             from peft.tuners.lora import LoraLayer          if is_peft_available():             if i...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `ModuleList`

Occurrences: 5

Context: ...      super().__init__()         self.layers = nn.ModuleList(             [Data2VecAudioPositionalConvLayer(co...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `Optional`

Occurrences: 44

Context: ...ollections.abc import Callable from typing import Optional, Union  import numpy as np import torch from torc...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ......modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...ut...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `SequenceClassifierOutput`

Occurrences: 3

Context: ...rt (     BaseModelOutput,     CausalLMOutput,     SequenceClassifierOutput,     TokenClassifierOutput,     Wav2Vec2BaseModel...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `SpecAugment`

Occurrences: 6

Context: ... mask spans for a given shape. Used to implement [SpecAugment: A Simple Data Augmentation Method for     ASR](h...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `TDNNLayer`

Occurrences: 4

Context: ...loss(logits, labels)          return loss   class TDNNLayer(nn.Module):     def __init__(self, config, layer_...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `TokenClassifierOutput`

Occurrences: 3

Context: ...CausalLMOutput,     SequenceClassifierOutput,     TokenClassifierOutput,     Wav2Vec2BaseModelOutput,     XVectorOutput, ...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `TransformersKwargs`

Occurrences: 2

Context: ...ocessing_utils import Unpack from ...utils import TransformersKwargs, auto_docstring, is_peft_available from .configur...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `Unpack`

Occurrences: 3

Context: ..., PreTrainedModel from ...processing_utils import Unpack from ...utils import TransformersKwargs, auto_doc...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `ValueError`

Occurrences: 7

Context: ...* num_heads) != self.embed_dim:             raise ValueError(                 f"embed_dim must be divisible by...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `__init__`

Occurrences: 38

Context: ...dioConvLayer(GradientCheckpointingLayer):     def __init__(self, config, layer_id=0):         super().__init...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `_compute_mask_indices`

Occurrences: 3

Context: ...([-1]).bool()         return attention_mask   def _compute_mask_indices(     shape: tuple[int, int],     mask_prob: float...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `_conv_out_length`

Occurrences: 5

Context: ...add_adapter is None else add_adapter          def _conv_out_length(input_length, kernel_size, stride):             #...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `_freeze_parameters`

Occurrences: 6

Context: ...False         self._requires_grad = True      def _freeze_parameters(self):         for param in self.parameters():   ...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `_get_feat_extract_output_lengths`

Occurrences: 4

Context: ...   init.uniform_(module.bias, a=-k, b=k)      def _get_feat_extract_output_lengths(         self, input_lengths: Union[torch.LongTen...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `_get_feature_vector_attention_mask`

Occurrences: 3

Context: ...er_stride)          return input_lengths      def _get_feature_vector_attention_mask(         self, feature_vector_length: int, attent...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `_get_tdnn_output_lengths`

Occurrences: 2

Context: ...             param.requires_grad = False      def _get_tdnn_output_lengths(self, input_lengths: Union[torch.LongTensor, int]...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `_init_weights`

Occurrences: 1

Context: ...ts_flex_attn = True      @torch.no_grad()     def _init_weights(self, module):         """Initialize the weights"...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `_mask_hidden_states`

Occurrences: 2

Context: ...f.feature_extractor._freeze_parameters()      def _mask_hidden_states(         self,         hidden_states: torch.Float...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `activation_dropout`

Occurrences: 1

Context: ...    self.intermediate_dropout = nn.Dropout(config.activation_dropout)          self.intermediate_dense = nn.Linear(con...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `adapter_kernel_size`

Occurrences: 1

Context: ...2 * config.output_hidden_size,             config.adapter_kernel_size,             stride=config.adapter_stride,       ...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `adapter_stride`

Occurrences: 2

Context: ...ig.adapter_kernel_size,             stride=config.adapter_stride,             padding=1,         )      def forwar...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `add_adapter`

Occurrences: 19

Context: ...elf, input_lengths: Union[torch.LongTensor, int], add_adapter: Optional[bool] = None     ):         """        ...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `all_hidden_states`

Occurrences: 7

Context: ...         return_dict: bool = True,     ):         all_hidden_states = () if output_hidden_states else None         al...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `all_self_attentions`

Occurrences: 5

Context: ...es = () if output_hidden_states else None         all_self_attentions = () if output_attentions else None          if a...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `apply_spec_augment`

Occurrences: 2

Context: ...apers/1904.08779).         """          # `config.apply_spec_augment` can set masking to False         if not getattr(...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `attention_dropout`

Occurrences: 1

Context: ...g.num_attention_heads,             dropout=config.attention_dropout,             is_decoder=False,             config...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `attention_interface`

Occurrences: 3

Context: ...s).view(*kv_input_shape).transpose(1, 2)          attention_interface: Callable = eager_attention_forward         if se...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `attention_mask`

Occurrences: 68

Context: ...  key: torch.Tensor,     value: torch.Tensor,     attention_mask: Optional[torch.Tensor],     scaling: Optional[fl...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `attn_output`

Occurrences: 10

Context: ...eights, p=dropout, training=module.training)      attn_output = torch.matmul(attn_weights, value)     attn_outp...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `attn_residual`

Occurrences: 2

Context: ...tion_mask=None, output_attentions=False):         attn_residual = hidden_states         hidden_states, attn_weigh...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `attn_weights`

Occurrences: 13

Context: ...y" and "key" to get the raw attention scores.     attn_weights = torch.matmul(query, key.transpose(2, 3)) * scal...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `auto_docstring`

Occurrences: 12

Context: ...t Unpack from ...utils import TransformersKwargs, auto_docstring, is_peft_available from .configuration_data2vec_a...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...rainedModel):     config: Data2VecAudioConfig     base_model_prefix = "data2vec_audio"     main_input_name = "input_v...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `batch_size`

Occurrences: 20

Context: ..._lengths = output_lengths.to(torch.long)          batch_size = attention_mask.shape[0]          attention_mask...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `broadcast_to`

Occurrences: 2

Context: ...dices to masked spans     spec_aug_mask_idxs = np.broadcast_to(         spec_aug_mask_idxs[:, :, None], (batch_s...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `classifier_proj_size`

Occurrences: 2

Context: ....projector = nn.Linear(config.hidden_size, config.classifier_proj_size)         self.classifier = nn.Linear(config.class...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...er the License.  import math import warnings from collections.abc import Callable from typing import Optional, Unio...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `compute_num_masked_span`

Occurrences: 3

Context: ...g     epsilon = np.random.rand(1).item()      def compute_num_masked_span(input_length):         """Given input length, com...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `conv_bias`

Occurrences: 1

Context: ...ig.conv_stride[layer_id],             bias=config.conv_bias,         )         self.layer_norm = nn.LayerNorm...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `conv_dim`

Occurrences: 4

Context: ...er().__init__()         self.in_conv_dim = config.conv_dim[layer_id - 1] if layer_id > 0 else 1         self...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `conv_kernel`

Occurrences: 2

Context: ...self.out_conv_dim,             kernel_size=config.conv_kernel[layer_id],             stride=config.conv_stride[...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `conv_layer`

Occurrences: 2

Context: ...  hidden_states.requires_grad = True          for conv_layer in self.conv_layers:             hidden_states = ...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `conv_layers`

Occurrences: 2

Context: ... config):         super().__init__()         self.conv_layers = nn.ModuleList(             [Data2VecAudioConvLa...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `conv_pos_kernel_size`

Occurrences: 3

Context: ...onfig.hidden_size,             kernel_size=config.conv_pos_kernel_size,             padding=config.conv_pos_kernel_size ...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `conv_stride`

Occurrences: 2

Context: ....conv_kernel[layer_id],             stride=config.conv_stride[layer_id],             bias=config.conv_bias,    ...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `cos_theta`

Occurrences: 3

Context: ...unctional.normalize(hidden_states, dim=1)         cos_theta = torch.mm(hidden_states, weight)         psi = c...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `create_bidirectional_mask`

Occurrences: 2

Context: ..._fsdp_managed_module from ...masking_utils import create_bidirectional_mask from ...modeling_flash_attention_utils import Fla...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `ctc_loss`

Occurrences: 2

Context: ... labels.masked_select(labels_mask)              # ctc_loss doesn't support fp16             log_probs = nn.f...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `ctc_loss_reduction`

Occurrences: 1

Context: ...ken_id,                     reduction=self.config.ctc_loss_reduction,                     zero_infinity=self.config.ct...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `ctc_zero_infinity`

Occurrences: 1

Context: ...on,                     zero_infinity=self.config.ctc_zero_infinity,                 )          if not return_dict:  ...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `current_states`

Occurrences: 3

Context: ...es).view(*q_input_shape).transpose(1, 2)          current_states = key_value_states if is_cross_attention else hid...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `custom_intro`

Occurrences: 3

Context: ..._STATES_START_POSITION = 2   @auto_docstring(     custom_intro="""     Data2VecAudio Model with a `language mode...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `dropout_probability`

Occurrences: 2

Context: ...co/papers/1909.11556 for description)             dropout_probability = torch.rand([])              skip_the_layer = se...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `dummy_mask_idx`

Occurrences: 3

Context: ...n which we can use as a dummy mask id             dummy_mask_idx = sequence_length - 1         else:             d...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `eager_attention_forward`

Occurrences: 2

Context: ...   return hidden_states, norm_hidden_states   def eager_attention_forward(     module: nn.Module,     query: torch.Tensor, ...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `elementwise_affine`

Occurrences: 2

Context: ...self.layer_norm = nn.LayerNorm(self.out_conv_dim, elementwise_affine=True)         self.activation = ACT2FN[config.fea...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `embed_dim`

Occurrences: 17

Context: ...paper"""      def __init__(         self,         embed_dim: int,         num_heads: int,         dropout: fl...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `encoder_outputs`

Occurrences: 5

Context: ... attention_mask=attention_mask         )          encoder_outputs = self.encoder(             hidden_states,       ...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `expand_attention_mask`

Occurrences: 2

Context: ...   # make sure padded tokens output 0             expand_attention_mask = attention_mask.unsqueeze(-1).repeat(1, 1, hidde...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `expand_padding_mask`

Occurrences: 2

Context: ...dden_states.shape[1], attention_mask)             expand_padding_mask = padding_mask.unsqueeze(-1).repeat(1, 1, hidden_...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `extract_features`

Occurrences: 9

Context: ...ot None else self.config.use_return_dict          extract_features = self.feature_extractor(input_values)         ex...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `feat_extract_activation`

Occurrences: 2

Context: ...ine=True)         self.activation = ACT2FN[config.feat_extract_activation]      def forward(self, hidden_states):         h...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `feat_extract_output_lengths`

Occurrences: 2

Context: ...idden_states.std(dim=1)         else:             feat_extract_output_lengths = self._get_feat_extract_output_lengths(attention...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `feat_proj_dropout`

Occurrences: 1

Context: ...en_size)         self.dropout = nn.Dropout(config.feat_proj_dropout)      def forward(self, hidden_states):         #...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `feature_extractor`

Occurrences: 9

Context: ...config)         self.config = config         self.feature_extractor = Data2VecAudioFeatureEncoder(config)         sel...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `feature_projection`

Occurrences: 2

Context: ... Data2VecAudioFeatureEncoder(config)         self.feature_projection = Data2VecAudioFeatureProjection(config)         ...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `feature_vector_length`

Occurrences: 2

Context: ..._get_feature_vector_attention_mask(         self, feature_vector_length: int, attention_mask: torch.LongTensor, add_adapt...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `feed_forward`

Occurrences: 2

Context: ...den_size, eps=config.layer_norm_eps)         self.feed_forward = Data2VecAudioFeedForward(config)         self.f...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `final_dropout`

Occurrences: 1

Context: ...(config)         self.dropout = nn.Dropout(config.final_dropout)          if config.vocab_size is None:          ...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `final_layer_norm`

Occurrences: 2

Context: ...d = Data2VecAudioFeedForward(config)         self.final_layer_norm = nn.LayerNorm(config.hidden_size, eps=config.lay...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `flattened_targets`

Occurrences: 2

Context: ... target_lengths = labels_mask.sum(-1)             flattened_targets = labels.masked_select(labels_mask)              ...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `forward`

Occurrences: 19

Context: ...= ACT2FN[config.feat_extract_activation]      def forward(self, hidden_states):         hidden_states = sel...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `freeze_base_model`

Occurrences: 3

Context: ...o.feature_extractor._freeze_parameters()      def freeze_base_model(self):         """         Calling this function ...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `freeze_feature_encoder`

Occurrences: 5

Context: ...inal processing         self.post_init()      def freeze_feature_encoder(self):         """         Calling this function ...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ...ntiate the model as follows: `Data2VecAudioForCTC.from_pretrained(..., vocab_size=vocab_size)`. "                 "...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `gradient_checkpointing`

Occurrences: 3

Context: ....num_feat_extract_layers)]         )         self.gradient_checkpointing = False         self._requires_grad = True      d...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `head_dim`

Occurrences: 5

Context: ...heads         self.dropout = dropout         self.head_dim = embed_dim // num_heads         self.config = co...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `hidden_act`

Occurrences: 3

Context: ...g.intermediate_size)         if isinstance(config.hidden_act, str):             self.intermediate_act_fn = ACT...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `hidden_dropout`

Occurrences: 3

Context: ...)         self.output_dropout = nn.Dropout(config.hidden_dropout)      def forward(self, hidden_states):         h...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `hidden_size`

Occurrences: 19

Context: ...        self.conv = nn.Conv1d(             config.hidden_size,             config.hidden_size,             kern...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `hidden_states`

Occurrences: 201

Context: ...g.feat_extract_activation]      def forward(self, hidden_states):         hidden_states = self.conv(hidden_states...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `https`

Occurrences: 5

Context: ...hidden_states,)              # add LayerDrop (see https://huggingface.co/papers/1909.11556 for descriptio...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `in_channels`

Occurrences: 1

Context: ...            k = math.sqrt(module.groups / (module.in_channels * module.kernel_size[0]))                 init.un...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `in_conv_dim`

Occurrences: 5

Context: ...er_id=0):         super().__init__()         self.in_conv_dim = config.conv_dim[layer_id - 1] if layer_id > 0 e...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `in_features`

Occurrences: 1

Context: ...:             k = math.sqrt(1 / module.projection.in_features)             init.uniform_(module.projection.weig...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `initialization`

Occurrences: 1

Context: ...torch.nn import CrossEntropyLoss  from ... import initialization as init from ...activations import ACT2FN from .....

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `initializer_range`

Occurrences: 1

Context: ....normal_(module.weight, mean=0.0, std=self.config.initializer_range)              if module.bias is not None:        ...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `input_dim`

Occurrences: 2

Context: ... AMSoftmaxLoss(nn.Module):     def __init__(self, input_dim, num_labels, scale=30.0, margin=0.4):         sup...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `input_embeds`

Occurrences: 1

Context: ...mask(             config=self.config,             input_embeds=hidden_states,             attention_mask=attenti...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `input_length`

Occurrences: 13

Context: ...ne else add_adapter          def _conv_out_length(input_length, kernel_size, stride):             # 1D convoluti...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `input_lengths`

Occurrences: 15

Context: ...f _get_feat_extract_output_lengths(         self, input_lengths: Union[torch.LongTensor, int], add_adapter: Optio...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `input_modalities`

Occurrences: 1

Context: ...c_audio"     main_input_name = "input_values"     input_modalities = "audio"     supports_gradient_checkpointing = T...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `input_values`

Occurrences: 20

Context: ...elf._requires_grad = False      def forward(self, input_values):         hidden_states = input_values[:, None]  ...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `intermediate_act_fn`

Occurrences: 3

Context: ...nstance(config.hidden_act, str):             self.intermediate_act_fn = ACT2FN[config.hidden_act]         else:        ...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `intermediate_dense`

Occurrences: 2

Context: ....Dropout(config.activation_dropout)          self.intermediate_dense = nn.Linear(config.hidden_size, config.intermedia...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `intermediate_dropout`

Occurrences: 2

Context: ... config):         super().__init__()         self.intermediate_dropout = nn.Dropout(config.activation_dropout)          ...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `intermediate_size`

Occurrences: 2

Context: ...iate_dense = nn.Linear(config.hidden_size, config.intermediate_size)         if isinstance(config.hidden_act, str):  ...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `is_causal`

Occurrences: 3

Context: ... bool = False,         bias: bool = True,         is_causal: bool = False,         config: Optional[Data2VecA...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `is_cross_attention`

Occurrences: 3

Context: ...attention layer         # for the decoder         is_cross_attention = key_value_states is not None          # determi...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `is_decoder`

Occurrences: 4

Context: ...heads: int,         dropout: float = 0.0,         is_decoder: bool = False,         bias: bool = True,        ...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `is_deepspeed_zero3_enabled`

Occurrences: 2

Context: ...port ACT2FN from ...integrations.deepspeed import is_deepspeed_zero3_enabled from ...integrations.fsdp import is_fsdp_managed_...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `is_fsdp_managed_module`

Occurrences: 2

Context: ...ed_zero3_enabled from ...integrations.fsdp import is_fsdp_managed_module from ...masking_utils import create_bidirectional...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `is_peft_available`

Occurrences: 3

Context: ....utils import TransformersKwargs, auto_docstring, is_peft_available from .configuration_data2vec_audio import Data2Ve...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `k_proj`

Occurrences: 2

Context: ...         self.is_causal = is_causal          self.k_proj = nn.Linear(embed_dim, embed_dim, bias=bias)     ...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `kaiming_normal_`

Occurrences: 1

Context: ...f isinstance(module, nn.Conv1d):             init.kaiming_normal_(module.weight)              if module.bias is not...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `kernel_size`

Occurrences: 14

Context: ...v_dim,             self.out_conv_dim,             kernel_size=config.conv_kernel[layer_id],             stride=...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `key_states`

Occurrences: 2

Context: ... if is_cross_attention else hidden_states         key_states = self.k_proj(current_states).view(*kv_input_shap...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `key_value_states`

Occurrences: 5

Context: ...elf,         hidden_states: torch.Tensor,         key_value_states: Optional[torch.Tensor] = None,         attention...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `kv_input_shape`

Occurrences: 3

Context: ...shape = (bsz, tgt_len, -1, self.head_dim)         kv_input_shape = (bsz, src_len, -1, self.head_dim)          # ge...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `labels_mask`

Occurrences: 3

Context: ...         # when not being attended to             labels_mask = labels >= 0             target_lengths = labels...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `last_hidden_state`

Occurrences: 2

Context: ...None)         return BaseModelOutput(             last_hidden_state=hidden_states,             hidden_states=all_hidd...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `layer_id`

Occurrences: 14

Context: ...eckpointingLayer):     def __init__(self, config, layer_id=0):         super().__init__()         self.in_co...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `layer_norm`

Occurrences: 10

Context: ...    bias=config.conv_bias,         )         self.layer_norm = nn.LayerNorm(self.out_conv_dim, elementwise_aff...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `layer_norm_eps`

Occurrences: 4

Context: ...rm = nn.LayerNorm(config.conv_dim[-1], eps=config.layer_norm_eps)         self.projection = nn.Linear(config.conv_...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `layer_outputs`

Occurrences: 4

Context: ...d zero3 all gpus must run in sync                 layer_outputs = layer(                     hidden_states, atten...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `layer_weights`

Occurrences: 6

Context: ...f config.use_weighted_layer_sum:             self.layer_weights = nn.Parameter(torch.ones(num_layers) / num_layer...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `layerdrop_prob`

Occurrences: 2

Context: ...2)          for layer in self.layers:             layerdrop_prob = np.random.random()             if not self.trai...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `lm_head`

Occurrences: 2

Context: ...er else config.hidden_size         )         self.lm_head = nn.Linear(output_hidden_size, config.vocab_size...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `log_probs`

Occurrences: 2

Context: ...      # ctc_loss doesn't support fp16             log_probs = nn.functional.log_softmax(logits, dim=-1, dtype...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `log_softmax`

Occurrences: 1

Context: ...upport fp16             log_probs = nn.functional.log_softmax(logits, dim=-1, dtype=torch.float32).transpose(0,...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `loss_fct`

Occurrences: 4

Context: ...= None         if labels is not None:             loss_fct = CrossEntropyLoss()             loss = loss_fct(...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `main_input_name`

Occurrences: 1

Context: ...nfig     base_model_prefix = "data2vec_audio"     main_input_name = "input_values"     input_modalities = "audio"  ...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `mask_feature_indices`

Occurrences: 6

Context: ... apply SpecAugment along feature axis             mask_feature_indices = _compute_mask_indices(                 (batch_s...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `mask_feature_length`

Occurrences: 1

Context: ...ure_prob,                 mask_length=self.config.mask_feature_length,                 min_masks=self.config.mask_featu...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `mask_feature_min_masks`

Occurrences: 1

Context: ...ure_length,                 min_masks=self.config.mask_feature_min_masks,             )             mask_feature_indices =...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `mask_feature_prob`

Occurrences: 3

Context: ...         if config.mask_time_prob > 0.0 or config.mask_feature_prob > 0.0:             self.masked_spec_embed = nn.Pa...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `mask_length`

Occurrences: 24

Context: ...shape: tuple[int, int],     mask_prob: float,     mask_length: int,     attention_mask: Optional[torch.LongTens...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `mask_prob`

Occurrences: 7

Context: ...ute_mask_indices(     shape: tuple[int, int],     mask_prob: float,     mask_length: int,     attention_mask:...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `mask_time_indices`

Occurrences: 12

Context: ...        hidden_states: torch.FloatTensor,         mask_time_indices: Optional[torch.FloatTensor] = None,         atte...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `mask_time_length`

Occurrences: 1

Context: ...ime_prob,                 mask_length=self.config.mask_time_length,                 attention_mask=attention_mask,  ...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `mask_time_min_masks`

Occurrences: 1

Context: ...ntion_mask,                 min_masks=self.config.mask_time_min_masks,             )             mask_time_indices = to...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `mask_time_prob`

Occurrences: 3

Context: ...ng vector if mask prob is > 0.0         if config.mask_time_prob > 0.0 or config.mask_feature_prob > 0.0:         ...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `masked_select`

Occurrences: 1

Context: ...sk.sum(-1)             flattened_targets = labels.masked_select(labels_mask)              # ctc_loss doesn't supp...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `masked_spec_embed`

Occurrences: 3

Context: ... config.mask_feature_prob > 0.0:             self.masked_spec_embed = nn.Parameter(torch.Tensor(config.hidden_size).u...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `masking_utils`

Occurrences: 1

Context: ...ations.fsdp import is_fsdp_managed_module from ...masking_utils import create_bidirectional_mask from ...modeling...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `math`

Occurrences: 3

Context: ...ions and # limitations under the License.  import math import warnings from collections.abc import Calla...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `max_num_masked_span`

Occurrences: 7

Context: ...th), dtype=bool)     spec_aug_mask_idxs = []      max_num_masked_span = compute_num_masked_span(sequence_length)      i...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `mean_features`

Occurrences: 6

Context: ...ng         if attention_mask is None:             mean_features = hidden_states.mean(dim=1)             std_featu...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `min_masks`

Occurrences: 5

Context: ...tion_mask: Optional[torch.LongTensor] = None,     min_masks: int = 0, ) -> np.ndarray:     """     Computes r...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `modeling_flash_attention_utils`

Occurrences: 1

Context: ...ng_utils import create_bidirectional_mask from ...modeling_flash_attention_utils import FlashAttentionKwargs from ...modeling_laye...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...tention_utils import FlashAttentionKwargs from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import (     BaseModelOutput,     CausalLMOutput,...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...Vec2BaseModelOutput,     XVectorOutput, ) from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel f...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...= True     _supports_flex_attn = True      @torch.no_grad()     def _init_weights(self, module):         ""...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `non_padded_lengths`

Occurrences: 2

Context: ... able to run         # on inference mode.         non_padded_lengths = attention_mask.cumsum(dim=-1)[:, -1]          o...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `norm_hidden_states`

Occurrences: 3

Context: ...hidden states are needed for quantization         norm_hidden_states = self.layer_norm(hidden_states)         hidden_s...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `norm_weights`

Occurrences: 6

Context: ...s = torch.stack(hidden_states, dim=1)             norm_weights = nn.functional.softmax(self.layer_weights, dim=-...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `num_adapter_layers`

Occurrences: 2

Context: ...ecAudioAdapterLayer(config) for _ in range(config.num_adapter_layers))         self.layerdrop = config.layerdrop      ...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `num_attention_heads`

Occurrences: 1

Context: ...=config.hidden_size,             num_heads=config.num_attention_heads,             dropout=config.attention_dropout,   ...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `num_conv_pos_embedding_groups`

Occurrences: 1

Context: ...v_pos_kernel_size // 2,             groups=config.num_conv_pos_embedding_groups,         )          self.padding = Data2VecAudioP...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `num_conv_pos_embeddings`

Occurrences: 3

Context: ...cAudioPadLayer(nn.Module):     def __init__(self, num_conv_pos_embeddings):         super().__init__()         self.num_pad...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `num_feat_extract_layers`

Occurrences: 1

Context: ...nvLayer(config, layer_id=i) for i in range(config.num_feat_extract_layers)]         )         self.gradient_checkpointing =...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `num_heads`

Occurrences: 9

Context: ...__(         self,         embed_dim: int,         num_heads: int,         dropout: float = 0.0,         is_de...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `num_hidden_layers`

Occurrences: 4

Context: ...ecAudioEncoderLayer(config) for _ in range(config.num_hidden_layers)])         self.gradient_checkpointing = False   ...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `num_labels`

Occurrences: 22

Context: ...r = nn.Linear(config.classifier_proj_size, config.num_labels)          # Initialize weights and apply final pr...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `num_layers`

Occurrences: 9

Context: ...ta2vec_audio = Data2VecAudioModel(config)         num_layers = config.num_hidden_layers + 1  # transformer lay...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `num_masked`

Occurrences: 1

Context: ...quence_length // mask_length          # make sure num_masked span is also <= input_length - (mask_length - 1) ...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `num_masked_span`

Occurrences: 11

Context: ...ompute how many spans should be masked"""         num_masked_span = int(mask_prob * input_length / mask_length + ep...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `num_pad_remove`

Occurrences: 3

Context: ...eddings):         super().__init__()         self.num_pad_remove = 1 if num_conv_pos_embeddings % 2 == 0 else 0   ...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `numpy`

Occurrences: 4

Context: ...llable from typing import Optional, Union  import numpy as np import torch from torch import nn from torc...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `one_hot`

Occurrences: 1

Context: ...eta - self.margin          onehot = nn.functional.one_hot(labels, self.num_labels)         logits = self.sc...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `ones_like`

Occurrences: 1

Context: ...ion_mask if attention_mask is not None else torch.ones_like(input_values, dtype=torch.long)             )    ...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `out_conv_dim`

Occurrences: 6

Context: ...layer_id - 1] if layer_id > 0 else 1         self.out_conv_dim = config.conv_dim[layer_id]          self.conv = ...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `out_proj`

Occurrences: 2

Context: ...ear(embed_dim, embed_dim, bias=bias)         self.out_proj = nn.Linear(embed_dim, embed_dim, bias=bias)     ...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `output_attentions`

Occurrences: 31

Context: ...tion_mask: Optional[torch.Tensor] = None,         output_attentions: Optional[bool] = False,         # TODO: we need ...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `output_dense`

Occurrences: 2

Context: ...rmediate_act_fn = config.hidden_act          self.output_dense = nn.Linear(config.intermediate_size, config.hidd...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `output_dropout`

Occurrences: 2

Context: ...termediate_size, config.hidden_size)         self.output_dropout = nn.Dropout(config.hidden_dropout)      def forw...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `output_embeddings`

Occurrences: 4

Context: ...t([mean_features, std_features], dim=-1)          output_embeddings = self.feature_extractor(statistic_pooling)      ...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `output_hidden_size`

Occurrences: 8

Context: ...        self.conv = nn.Conv1d(             config.output_hidden_size,             2 * config.output_hidden_size,      ...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `output_hidden_states`

Occurrences: 29

Context: ...         output_attentions: bool = False,         output_hidden_states: bool = False,         return_dict: bool = True, ...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `output_lengths`

Occurrences: 4

Context: ...s = attention_mask.cumsum(dim=-1)[:, -1]          output_lengths = self._get_feat_extract_output_lengths(non_padde...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `pad_token_id`

Occurrences: 1

Context: ...et_lengths,                     blank=self.config.pad_token_id,                     reduction=self.config.ctc_lo...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `padding_mask`

Occurrences: 3

Context: ...dden_states.mean(dim=1)         else:             padding_mask = self._get_feature_vector_attention_mask(hidden_...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `peft.tuners.lora`

Occurrences: 1

Context: ...         if is_peft_available():             from peft.tuners.lora import LoraLayer          if is_peft_available():...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `pooled_output`

Occurrences: 3

Context: ...s)         if attention_mask is None:             pooled_output = hidden_states.mean(dim=1)         else:        ...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `pos_conv_embed`

Occurrences: 2

Context: ...nit__()         self.config = config         self.pos_conv_embed = Data2VecAudioPositionalConvEmbedding(config)   ...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `position_embeddings`

Occurrences: 2

Context: ...attention_mask=attention_mask,         )          position_embeddings = self.pos_conv_embed(hidden_states)         hidd...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `post_init`

Occurrences: 5

Context: ...e weights and apply final processing         self.post_init()      def freeze_feature_encoder(self):         ...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ... ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...utils import TransformersKw...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `proj_codevector_dim`

Occurrences: 1

Context: ...             masked extracted features in *config.proj_codevector_dim* space.         """         output_attentions = o...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `proj_layer_norm`

Occurrences: 4

Context: ...size, config.output_hidden_size)             self.proj_layer_norm = nn.LayerNorm(config.output_hidden_size)        ...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `put_along_axis`

Occurrences: 1

Context: ..._length - 1      # scatter indices to mask     np.put_along_axis(spec_aug_mask, spec_aug_mask_idxs, 1, -1)      re...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `q_input_shape`

Occurrences: 2

Context: ...pe[1] if is_cross_attention else tgt_len          q_input_shape = (bsz, tgt_len, -1, self.head_dim)         kv_in...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `q_proj`

Occurrences: 2

Context: ...ear(embed_dim, embed_dim, bias=bias)         self.q_proj = nn.Linear(embed_dim, embed_dim, bias=bias)     ...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `query_states`

Occurrences: 2

Context: ... self.head_dim)          # get query proj         query_states = self.q_proj(hidden_states).view(*q_input_shape)...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `requires_grad`

Occurrences: 6

Context: ...for param in self.parameters():             param.requires_grad = False         self._requires_grad = False      ...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `return_dict`

Occurrences: 37

Context: ...      output_hidden_states: bool = False,         return_dict: bool = True,     ):         all_hidden_states = ...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `rounding_mode`

Occurrences: 1

Context: ...urn torch.div(input_length - kernel_size, stride, rounding_mode="floor") + 1          for kernel_size, stride in ...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `sequence_length`

Occurrences: 24

Context: ...    each batch dimension.     """     batch_size, sequence_length = shape      if mask_length < 1:         raise Va...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `skip_the_layer`

Occurrences: 3

Context: ...dropout_probability = torch.rand([])              skip_the_layer = self.training and dropout_probability < self.co...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `spec_aug_mask`

Occurrences: 4

Context: ..._size)]     )      # SpecAugment mask to fill     spec_aug_mask = np.zeros((batch_size, sequence_length), dtype=b...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `spec_aug_mask_idx`

Occurrences: 6

Context: ...th)          # get random indices to mask         spec_aug_mask_idx = np.random.choice(             np.arange(input_l...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `spec_aug_mask_idxs`

Occurrences: 14

Context: ...os((batch_size, sequence_length), dtype=bool)     spec_aug_mask_idxs = []      max_num_masked_span = compute_num_maske...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `src_len`

Occurrences: 2

Context: ...  bsz, tgt_len = hidden_states.shape[:-1]         src_len = key_value_states.shape[1] if is_cross_attention...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `statistic_pooling`

Occurrences: 2

Context: ... std_features = torch.stack(std_features)         statistic_pooling = torch.cat([mean_features, std_features], dim=-1...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `std_features`

Occurrences: 6

Context: ..._features = hidden_states.mean(dim=1)             std_features = hidden_states.std(dim=1)         else:         ...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ..."input_values"     input_modalities = "audio"     supports_gradient_checkpointing = True     _supports_flash_attn = True     _suppo...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `synced_gpus`

Occurrences: 2

Context: ...den_states = self.dropout(hidden_states)          synced_gpus = is_deepspeed_zero3_enabled() or is_fsdp_managed...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `target_lang`

Occurrences: 1

Context: ... def __init__(self, config):         r"""         target_lang (`str`, *optional*):             Language id of a...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `target_length`

Occurrences: 2

Context: ...labels (`torch.LongTensor` of shape `(batch_size, target_length)`, *optional*):             Labels for connection...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `target_lengths`

Occurrences: 2

Context: ...            labels_mask = labels >= 0             target_lengths = labels_mask.sum(-1)             flattened_targe...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `tdnn_dilation`

Occurrences: 1

Context: ...n_kernel[layer_id]         self.dilation = config.tdnn_dilation[layer_id]          self.kernel = nn.Linear(self.i...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `tdnn_dim`

Occurrences: 6

Context: ...er().__init__()         self.in_conv_dim = config.tdnn_dim[layer_id - 1] if layer_id > 0 else config.tdnn_di...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `tdnn_kernel`

Occurrences: 2

Context: ...n_dim[layer_id]         self.kernel_size = config.tdnn_kernel[layer_id]         self.dilation = config.tdnn_dil...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `tdnn_layer`

Occurrences: 2

Context: ...ates = self.projector(hidden_states)          for tdnn_layer in self.tdnn:             hidden_states = tdnn_la...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `tdnn_layers`

Occurrences: 2

Context: ...(config.hidden_size, config.tdnn_dim[0])          tdnn_layers = [TDNNLayer(config, i) for i in range(len(config...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `tdnn_output_lengths`

Occurrences: 2

Context: ...ut_lengths(attention_mask.sum(dim=1))             tdnn_output_lengths = self._get_tdnn_output_lengths(feat_extract_outp...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `tgt_len`

Occurrences: 4

Context: ...ne          # determine input shapes         bsz, tgt_len = hidden_states.shape[:-1]         src_len = key_...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `torch`

Occurrences: 86

Context: ...import Optional, Union  import numpy as np import torch from torch import nn from torch.nn import CrossEn...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `torch.nn`

Occurrences: 3

Context: ...umpy as np import torch from torch import nn from torch.nn import CrossEntropyLoss  from ... import initiali...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `typing`

Occurrences: 1

Context: ...arnings from collections.abc import Callable from typing import Optional, Union  import numpy as np import...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `use_return_dict`

Occurrences: 5

Context: ..._dict if return_dict is not None else self.config.use_return_dict          extract_features = self.feature_extracto...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `use_weighted_layer_sum`

Occurrences: 9

Context: ...ormer layers + input embeddings         if config.use_weighted_layer_sum:             self.layer_weights = nn.Parameter(to...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `v_proj`

Occurrences: 2

Context: ...ear(embed_dim, embed_dim, bias=bias)         self.v_proj = nn.Linear(embed_dim, embed_dim, bias=bias)     ...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `value_states`

Occurrences: 2

Context: ...es).view(*kv_input_shape).transpose(1, 2)         value_states = self.v_proj(current_states).view(*kv_input_shap...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `vocab_size`

Occurrences: 10

Context: ....Dropout(config.final_dropout)          if config.vocab_size is None:             raise ValueError(           ...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `warnings`

Occurrences: 2

Context: ...imitations under the License.  import math import warnings from collections.abc import Callable from typing ...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `xvector_output_dim`

Occurrences: 4

Context: ...actor = nn.Linear(config.tdnn_dim[-1] * 2, config.xvector_output_dim)         self.classifier = nn.Linear(config.xvect...

[View in documentation](modeling_data2vec_audio.py_docs.md)

### `zero_infinity`

Occurrences: 1

Context: ...lf.config.ctc_loss_reduction,                     zero_infinity=self.config.ctc_zero_infinity,                 ) ...

[View in documentation](modeling_data2vec_audio.py_docs.md)

