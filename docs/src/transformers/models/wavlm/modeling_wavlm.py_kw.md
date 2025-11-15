# Keywords: modeling_wavlm.py

**File**: `src/transformers/models/wavlm/modeling_wavlm.py`
**Keywords extracted**: 319

---

## Keyword Index

### `ACT2FN`

Occurrences: 6

Context: ...initialization as init from ...activations import ACT2FN from ...integrations.deepspeed import is_deepspee...

[View in documentation](modeling_wavlm.py_docs.md)

### `AMSoftmaxLoss`

Occurrences: 2

Context: ... attentions=outputs.attentions,         )   class AMSoftmaxLoss(nn.Module):     def __init__(self, input_dim, num...

[View in documentation](modeling_wavlm.py_docs.md)

### `AutoProcessor`

Occurrences: 3

Context: ...  To prepare the array into `input_values`, the [`AutoProcessor`] should be used for padding and conversion      ...

[View in documentation](modeling_wavlm.py_docs.md)

### `BaseModelOutput`

Occurrences: 3

Context: ...intingLayer from ...modeling_outputs import (     BaseModelOutput,     CausalLMOutput,     SequenceClassifierOutput...

[View in documentation](modeling_wavlm.py_docs.md)

### `BoolTensor`

Occurrences: 2

Context: ...    attention_mask: Union[torch.LongTensor, torch.BoolTensor],         gated_position_bias: torch.FloatTensor,...

[View in documentation](modeling_wavlm.py_docs.md)

### `CrossEntropyLoss`

Occurrences: 4

Context: ...ort torch.nn.functional as F from torch.nn import CrossEntropyLoss  from ... import initialization as init from ...a...

[View in documentation](modeling_wavlm.py_docs.md)

### `FloatTensor`

Occurrences: 17

Context: ...ntion(         self,         hidden_states: torch.FloatTensor,         attention_mask: Union[torch.LongTensor, ...

[View in documentation](modeling_wavlm.py_docs.md)

### `GatheredParameters`

Occurrences: 1

Context: ...import deepspeed              with deepspeed.zero.GatheredParameters(self.conv.weight, modifier_rank=0):              ...

[View in documentation](modeling_wavlm.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 6

Context: ...sdp_managed_module from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import (     BaseModelOu...

[View in documentation](modeling_wavlm.py_docs.md)

### `GroupNorm`

Occurrences: 2

Context: ...        elif isinstance(module, (nn.LayerNorm, nn.GroupNorm)):             init.zeros_(module.bias)          ...

[View in documentation](modeling_wavlm.py_docs.md)

### `LayerDrop`

Occurrences: 2

Context: ...dden_states + (hidden_states,)              # add LayerDrop (see https://huggingface.co/papers/1909.11556 for...

[View in documentation](modeling_wavlm.py_docs.md)

### `LayerNorm`

Occurrences: 10

Context: ...  super().__init__()         self.layer_norm = nn.LayerNorm(config.conv_dim[-1], eps=config.layer_norm_eps)  ...

[View in documentation](modeling_wavlm.py_docs.md)

### `LoRA`

Occurrences: 3

Context: ...     warnings.warn(                     "Detected LoRA on TDNNLayer. LoRA weights won't be applied due t...

[View in documentation](modeling_wavlm.py_docs.md)

### `LongTensor`

Occurrences: 10

Context: ....FloatTensor,         attention_mask: Union[torch.LongTensor, torch.BoolTensor],         gated_position_bias: ...

[View in documentation](modeling_wavlm.py_docs.md)

### `LoraLayer`

Occurrences: 2

Context: ...lable():             from peft.tuners.lora import LoraLayer          if is_peft_available():             if i...

[View in documentation](modeling_wavlm.py_docs.md)

### `ModuleList`

Occurrences: 5

Context: ...t(config.hidden_dropout)         self.layers = nn.ModuleList(             [WavLMEncoderLayer(config, has_relat...

[View in documentation](modeling_wavlm.py_docs.md)

### `Optional`

Occurrences: 40

Context: ...🚨🚨 import math import warnings from typing import Optional, Union  import numpy as np import torch import to...

[View in documentation](modeling_wavlm.py_docs.md)

### `PreTrainedModel`

Occurrences: 4

Context: ...   XVectorOutput, ) from ...modeling_utils import PreTrainedModel from ...utils import auto_docstring, is_peft_avai...

[View in documentation](modeling_wavlm.py_docs.md)

### `PyTorch`

Occurrences: 2

Context: ...v = None         add_zero_attn = False          # PyTorch 1.3.0 has F.multi_head_attention_forward defined ...

[View in documentation](modeling_wavlm.py_docs.md)

### `SequenceClassifierOutput`

Occurrences: 3

Context: ...rt (     BaseModelOutput,     CausalLMOutput,     SequenceClassifierOutput,     TokenClassifierOutput,     Wav2Vec2BaseModel...

[View in documentation](modeling_wavlm.py_docs.md)

### `SpecAugment`

Occurrences: 6

Context: ... mask spans for a given shape. Used to implement [SpecAugment: A Simple Data Augmentation Method for     ASR](h...

[View in documentation](modeling_wavlm.py_docs.md)

### `TDNNLayer`

Occurrences: 4

Context: ...loss(logits, labels)          return loss   class TDNNLayer(nn.Module):     def __init__(self, config, layer_...

[View in documentation](modeling_wavlm.py_docs.md)

### `TokenClassifierOutput`

Occurrences: 3

Context: ...CausalLMOutput,     SequenceClassifierOutput,     TokenClassifierOutput,     Wav2Vec2BaseModelOutput,     XVectorOutput, ...

[View in documentation](modeling_wavlm.py_docs.md)

### `ValueError`

Occurrences: 10

Context: ...* num_heads) != self.embed_dim:             raise ValueError(                 f"embed_dim must be divisible by...

[View in documentation](modeling_wavlm.py_docs.md)

### `WavLMAdapter`

Occurrences: 2

Context: ...tes, dim=1)          return hidden_states   class WavLMAdapter(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_wavlm.py_docs.md)

### `WavLMAdapterLayer`

Occurrences: 2

Context: ...den_states)          return hidden_states   class WavLMAdapterLayer(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_wavlm.py_docs.md)

### `WavLMAttention`

Occurrences: 3

Context: ... return hidden_states, norm_hidden_states   class WavLMAttention(nn.Module):     """Multi-headed attention from 'A...

[View in documentation](modeling_wavlm.py_docs.md)

### `WavLMConfig`

Occurrences: 5

Context: ...ailable, logging from .configuration_wavlm import WavLMConfig   logger = logging.get_logger(__name__)   class W...

[View in documentation](modeling_wavlm.py_docs.md)

### `WavLMEncoder`

Occurrences: 2

Context: ...= (attn_weights,)          return outputs   class WavLMEncoder(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_wavlm.py_docs.md)

### `WavLMEncoderLayer`

Occurrences: 2

Context: ...dden_states)         return hidden_states   class WavLMEncoderLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_wavlm.py_docs.md)

### `WavLMEncoderLayerStableLayerNorm`

Occurrences: 2

Context: ...= (attn_weights,)          return outputs   class WavLMEncoderLayerStableLayerNorm(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_wavlm.py_docs.md)

### `WavLMEncoderStableLayerNorm`

Occurrences: 2

Context: ...attentions=all_self_attentions,         )   class WavLMEncoderStableLayerNorm(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_wavlm.py_docs.md)

### `WavLMFeatureEncoder`

Occurrences: 2

Context: ...dden_states)         return hidden_states   class WavLMFeatureEncoder(nn.Module):     """Construct the features from ra...

[View in documentation](modeling_wavlm.py_docs.md)

### `WavLMFeatureProjection`

Occurrences: 3

Context: ...nspose(1, 2)         return hidden_states   class WavLMFeatureProjection(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_wavlm.py_docs.md)

### `WavLMFeedForward`

Occurrences: 3

Context: ...if_large)         return relative_buckets   class WavLMFeedForward(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_wavlm.py_docs.md)

### `WavLMForAudioFrameClassification`

Occurrences: 2

Context: ...uts.attentions,         )   @auto_docstring class WavLMForAudioFrameClassification(WavLMPreTrainedModel):     def __init__(self, con...

[View in documentation](modeling_wavlm.py_docs.md)

### `WavLMForCTC`

Occurrences: 4

Context: ...st Temporal Classification (CTC).     """ ) class WavLMForCTC(WavLMPreTrainedModel):     def __init__(self, con...

[View in documentation](modeling_wavlm.py_docs.md)

### `WavLMForSequenceClassification`

Occurrences: 2

Context: ...like     SUPERB Keyword Spotting.     """ ) class WavLMForSequenceClassification(WavLMPreTrainedModel):     def __init__(self, con...

[View in documentation](modeling_wavlm.py_docs.md)

### `WavLMForXVector`

Occurrences: 2

Context: ... tasks like Speaker Verification.     """ ) class WavLMForXVector(WavLMPreTrainedModel):     def __init__(self, con...

[View in documentation](modeling_wavlm.py_docs.md)

### `WavLMGroupNormConvLayer`

Occurrences: 2

Context: ...dden_states)         return hidden_states   class WavLMGroupNormConvLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_wavlm.py_docs.md)

### `WavLMGumbelVectorQuantizer`

Occurrences: 2

Context: ... attentions=all_self_attentions         )   class WavLMGumbelVectorQuantizer(nn.Module):     """     Vector quantization using...

[View in documentation](modeling_wavlm.py_docs.md)

### `WavLMLayerNormConvLayer`

Occurrences: 2

Context: ...dden_states)         return hidden_states   class WavLMLayerNormConvLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_wavlm.py_docs.md)

### `WavLMModel`

Occurrences: 6

Context: ...= Wav2Vec2BaseModelOutput   @auto_docstring class WavLMModel(WavLMPreTrainedModel):     def __init__(self, con...

[View in documentation](modeling_wavlm.py_docs.md)

### `WavLMNoLayerNormConvLayer`

Occurrences: 2

Context: ...-1]).bool()         return attention_mask   class WavLMNoLayerNormConvLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_wavlm.py_docs.md)

### `WavLMPositionalConvEmbedding`

Occurrences: 4

Context: ..._pad_remove]         return hidden_states   class WavLMPositionalConvEmbedding(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_wavlm.py_docs.md)

### `WavLMPreTrainedModel`

Occurrences: 7

Context: ...n codevectors, perplexity   @auto_docstring class WavLMPreTrainedModel(PreTrainedModel):     config: WavLMConfig     bas...

[View in documentation](modeling_wavlm.py_docs.md)

### `WavLMSamePadLayer`

Occurrences: 2

Context: ...g   logger = logging.get_logger(__name__)   class WavLMSamePadLayer(nn.Module):     def __init__(self, num_conv_pos_e...

[View in documentation](modeling_wavlm.py_docs.md)

### `__init__`

Occurrences: 46

Context: ...__)   class WavLMSamePadLayer(nn.Module):     def __init__(self, num_conv_pos_embeddings):         super()._...

[View in documentation](modeling_wavlm.py_docs.md)

### `_compute_mask_indices`

Occurrences: 3

Context: ...ranspose(1, 2)         return hidden_states   def _compute_mask_indices(     shape: tuple[int, int],     mask_prob: float...

[View in documentation](modeling_wavlm.py_docs.md)

### `_compute_perplexity`

Occurrences: 3

Context: ...  self.temperature = 2      @staticmethod     def _compute_perplexity(probs):         marginal_probs = probs.mean(dim=0...

[View in documentation](modeling_wavlm.py_docs.md)

### `_conv_out_length`

Occurrences: 5

Context: ...add_adapter is None else add_adapter          def _conv_out_length(input_length, kernel_size, stride):             #...

[View in documentation](modeling_wavlm.py_docs.md)

### `_freeze_parameters`

Occurrences: 6

Context: ...False         self._requires_grad = True      def _freeze_parameters(self):         for param in self.parameters():   ...

[View in documentation](modeling_wavlm.py_docs.md)

### `_get_feat_extract_output_lengths`

Occurrences: 4

Context: ...   init.uniform_(module.bias, a=-k, b=k)      def _get_feat_extract_output_lengths(         self, input_lengths: Union[torch.LongTen...

[View in documentation](modeling_wavlm.py_docs.md)

### `_get_feature_vector_attention_mask`

Occurrences: 3

Context: ...er_stride)          return input_lengths      def _get_feature_vector_attention_mask(         self, feature_vector_length: int, attent...

[View in documentation](modeling_wavlm.py_docs.md)

### `_get_tdnn_output_lengths`

Occurrences: 2

Context: ...             param.requires_grad = False      def _get_tdnn_output_lengths(self, input_lengths: Union[torch.LongTensor, int]...

[View in documentation](modeling_wavlm.py_docs.md)

### `_init_weights`

Occurrences: 1

Context: ...s_flex_attn = False      @torch.no_grad()     def _init_weights(self, module):         """Initialize the weights"...

[View in documentation](modeling_wavlm.py_docs.md)

### `_mask_hidden_states`

Occurrences: 2

Context: ...f.feature_extractor._freeze_parameters()      def _mask_hidden_states(         self,         hidden_states: torch.Float...

[View in documentation](modeling_wavlm.py_docs.md)

### `_relative_positions_bucket`

Occurrences: 2

Context: ..._position         relative_position_bucket = self._relative_positions_bucket(relative_position)         relative_position_buck...

[View in documentation](modeling_wavlm.py_docs.md)

### `activation_dropout`

Occurrences: 1

Context: ...    self.intermediate_dropout = nn.Dropout(config.activation_dropout)          self.intermediate_dense = nn.Linear(con...

[View in documentation](modeling_wavlm.py_docs.md)

### `adapter_attn_dim`

Occurrences: 3

Context: ...target_lang is not None and getattr(self.config, "adapter_attn_dim", None) is None:             raise ValueError(f"C...

[View in documentation](modeling_wavlm.py_docs.md)

### `adapter_kernel_size`

Occurrences: 1

Context: ...2 * config.output_hidden_size,             config.adapter_kernel_size,             stride=config.adapter_stride,       ...

[View in documentation](modeling_wavlm.py_docs.md)

### `adapter_stride`

Occurrences: 2

Context: ... = _conv_out_length(input_lengths, 1, self.config.adapter_stride)          return input_lengths      def _get_feat...

[View in documentation](modeling_wavlm.py_docs.md)

### `add_adapter`

Occurrences: 19

Context: ...elf, input_lengths: Union[torch.LongTensor, int], add_adapter: Optional[bool] = None     ):         """        ...

[View in documentation](modeling_wavlm.py_docs.md)

### `add_zero_attn`

Occurrences: 3

Context: ...is not None else None          # disable bias and add_zero_attn         bias_k = bias_v = None         add_zero_a...

[View in documentation](modeling_wavlm.py_docs.md)

### `all_hidden_states`

Occurrences: 14

Context: ...s=False,         return_dict=True,     ):         all_hidden_states = () if output_hidden_states else None         al...

[View in documentation](modeling_wavlm.py_docs.md)

### `all_self_attentions`

Occurrences: 10

Context: ...es = () if output_hidden_states else None         all_self_attentions = () if output_attentions else None          if a...

[View in documentation](modeling_wavlm.py_docs.md)

### `apply_spec_augment`

Occurrences: 2

Context: ...apers/1904.08779).         """          # `config.apply_spec_augment` can set masking to False         if not getattr(...

[View in documentation](modeling_wavlm.py_docs.md)

### `attention_dropout`

Occurrences: 2

Context: ...g.num_attention_heads,             dropout=config.attention_dropout,             num_buckets=config.num_buckets,     ...

[View in documentation](modeling_wavlm.py_docs.md)

### `attention_mask`

Occurrences: 71

Context: ...elf,         hidden_states: torch.Tensor,         attention_mask: Optional[torch.Tensor] = None,         position_...

[View in documentation](modeling_wavlm.py_docs.md)

### `attn_output`

Occurrences: 6

Context: ...sition_bias.view((-1, tgt_len, tgt_len))          attn_output, attn_weights = self.torch_multi_head_self_attent...

[View in documentation](modeling_wavlm.py_docs.md)

### `attn_residual`

Occurrences: 4

Context: ...=None, output_attentions=False, index=0):         attn_residual = hidden_states         hidden_states, attn_weigh...

[View in documentation](modeling_wavlm.py_docs.md)

### `attn_weights`

Occurrences: 13

Context: ...iew((-1, tgt_len, tgt_len))          attn_output, attn_weights = self.torch_multi_head_self_attention(          ...

[View in documentation](modeling_wavlm.py_docs.md)

### `auto_docstring`

Occurrences: 12

Context: ...utils import PreTrainedModel from ...utils import auto_docstring, is_peft_available, logging from .configuration_w...

[View in documentation](modeling_wavlm.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...del(PreTrainedModel):     config: WavLMConfig     base_model_prefix = "wavlm"     main_input_name = "input_values"   ...

[View in documentation](modeling_wavlm.py_docs.md)

### `batch_size`

Occurrences: 27

Context: ...ty      def forward(self, hidden_states):         batch_size, sequence_length, hidden_size = hidden_states.sha...

[View in documentation](modeling_wavlm.py_docs.md)

### `bias_k`

Occurrences: 2

Context: ...         # disable bias and add_zero_attn         bias_k = bias_v = None         add_zero_attn = False    ...

[View in documentation](modeling_wavlm.py_docs.md)

### `bias_v`

Occurrences: 2

Context: ...# disable bias and add_zero_attn         bias_k = bias_v = None         add_zero_attn = False          # P...

[View in documentation](modeling_wavlm.py_docs.md)

### `broadcast_to`

Occurrences: 3

Context: ...             attn_weights = attn_weights[:, None].broadcast_to(                 attn_weights.shape[:1] + (self.n...

[View in documentation](modeling_wavlm.py_docs.md)

### `classifier_proj_size`

Occurrences: 2

Context: ....projector = nn.Linear(config.hidden_size, config.classifier_proj_size)         self.classifier = nn.Linear(config.class...

[View in documentation](modeling_wavlm.py_docs.md)

### `codevector_dim`

Occurrences: 4

Context: ...nfig.num_codevectors_per_group          if config.codevector_dim % self.num_groups != 0:             raise ValueEr...

[View in documentation](modeling_wavlm.py_docs.md)

### `codevector_idx`

Occurrences: 2

Context: ...ard codevector distribution (one hot)             codevector_idx = hidden_states.argmax(dim=-1)             codeve...

[View in documentation](modeling_wavlm.py_docs.md)

### `codevector_probs`

Occurrences: 10

Context: ...s via gumbel in differentiateable way             codevector_probs = nn.functional.gumbel_softmax(hidden_states.floa...

[View in documentation](modeling_wavlm.py_docs.md)

### `codevector_soft_dist`

Occurrences: 2

Context: ...es)              # compute perplexity             codevector_soft_dist = torch.softmax(                 hidden_states.vi...

[View in documentation](modeling_wavlm.py_docs.md)

### `codevectors_per_group`

Occurrences: 2

Context: ...      # use probs to retrieve codevectors         codevectors_per_group = codevector_probs.unsqueeze(-1) * self.codevecto...

[View in documentation](modeling_wavlm.py_docs.md)

### `compute_bias`

Occurrences: 2

Context: ...on_bias is None:             position_bias = self.compute_bias(tgt_len, tgt_len)             position_bias = (  ...

[View in documentation](modeling_wavlm.py_docs.md)

### `compute_num_masked_span`

Occurrences: 3

Context: ...g     epsilon = np.random.rand(1).item()      def compute_num_masked_span(input_length):         """Given input length, com...

[View in documentation](modeling_wavlm.py_docs.md)

### `configuration_wavlm`

Occurrences: 1

Context: ... auto_docstring, is_peft_available, logging from .configuration_wavlm import WavLMConfig   logger = logging.get_logger(...

[View in documentation](modeling_wavlm.py_docs.md)

### `context_position`

Occurrences: 2

Context: ...t, key_length: int) -> torch.FloatTensor:         context_position = torch.arange(query_length, dtype=torch.long)[:,...

[View in documentation](modeling_wavlm.py_docs.md)

### `conv_bias`

Occurrences: 3

Context: ...ig.conv_stride[layer_id],             bias=config.conv_bias,         )         self.activation = ACT2FN[confi...

[View in documentation](modeling_wavlm.py_docs.md)

### `conv_dim`

Occurrences: 9

Context: ..._()         self.layer_norm = nn.LayerNorm(config.conv_dim[-1], eps=config.layer_norm_eps)         self.proj...

[View in documentation](modeling_wavlm.py_docs.md)

### `conv_kernel`

Occurrences: 4

Context: ...       for kernel_size, stride in zip(self.config.conv_kernel, self.config.conv_stride):             input_leng...

[View in documentation](modeling_wavlm.py_docs.md)

### `conv_layer`

Occurrences: 2

Context: ...  hidden_states.requires_grad = True          for conv_layer in self.conv_layers:             hidden_states = ...

[View in documentation](modeling_wavlm.py_docs.md)

### `conv_layers`

Occurrences: 5

Context: ... config.feat_extract_norm == "group":             conv_layers = [WavLMGroupNormConvLayer(config, layer_id=0)] +...

[View in documentation](modeling_wavlm.py_docs.md)

### `conv_stride`

Occurrences: 4

Context: ...tride in zip(self.config.conv_kernel, self.config.conv_stride):             input_lengths = _conv_out_length(in...

[View in documentation](modeling_wavlm.py_docs.md)

### `cos_theta`

Occurrences: 3

Context: ...unctional.normalize(hidden_states, dim=1)         cos_theta = torch.mm(hidden_states, weight)         psi = c...

[View in documentation](modeling_wavlm.py_docs.md)

### `ctc_loss`

Occurrences: 2

Context: ... labels.masked_select(labels_mask)              # ctc_loss doesn't support fp16             log_probs = nn.f...

[View in documentation](modeling_wavlm.py_docs.md)

### `ctc_loss_reduction`

Occurrences: 1

Context: ...ken_id,                     reduction=self.config.ctc_loss_reduction,                     zero_infinity=self.config.ct...

[View in documentation](modeling_wavlm.py_docs.md)

### `ctc_zero_infinity`

Occurrences: 1

Context: ...on,                     zero_infinity=self.config.ctc_zero_infinity,                 )          if not return_dict:  ...

[View in documentation](modeling_wavlm.py_docs.md)

### `custom_intro`

Occurrences: 3

Context: ..._STATES_START_POSITION = 2   @auto_docstring(     custom_intro="""     WavLM Model with a `language modeling` he...

[View in documentation](modeling_wavlm.py_docs.md)

### `deepspeed`

Occurrences: 7

Context: ......activations import ACT2FN from ...integrations.deepspeed import is_deepspeed_zero3_enabled from ...integra...

[View in documentation](modeling_wavlm.py_docs.md)

### `do_stable_layer_norm`

Occurrences: 1

Context: ...onfig.hidden_size).uniform_())          if config.do_stable_layer_norm:             self.encoder = WavLMEncoderStableLay...

[View in documentation](modeling_wavlm.py_docs.md)

### `dropout_probability`

Occurrences: 4

Context: ...co/papers/1909.11556 for description)             dropout_probability = torch.rand([])              skip_the_layer = se...

[View in documentation](modeling_wavlm.py_docs.md)

### `dummy_mask_idx`

Occurrences: 3

Context: ...n which we can use as a dummy mask id             dummy_mask_idx = sequence_length - 1         else:             d...

[View in documentation](modeling_wavlm.py_docs.md)

### `elementwise_affine`

Occurrences: 1

Context: ...self.layer_norm = nn.LayerNorm(self.out_conv_dim, elementwise_affine=True)         self.activation = ACT2FN[config.fea...

[View in documentation](modeling_wavlm.py_docs.md)

### `embed_dim`

Occurrences: 19

Context: ...paper"""      def __init__(         self,         embed_dim: int,         num_heads: int,         dropout: fl...

[View in documentation](modeling_wavlm.py_docs.md)

### `encoder_outputs`

Occurrences: 5

Context: ... attention_mask=attention_mask         )          encoder_outputs = self.encoder(             hidden_states,       ...

[View in documentation](modeling_wavlm.py_docs.md)

### `expand_attention_mask`

Occurrences: 4

Context: ...   # make sure padded tokens output 0             expand_attention_mask = attention_mask.unsqueeze(-1).repeat(1, 1, hidde...

[View in documentation](modeling_wavlm.py_docs.md)

### `expand_padding_mask`

Occurrences: 2

Context: ...dden_states.shape[1], attention_mask)             expand_padding_mask = padding_mask.unsqueeze(-1).repeat(1, 1, hidden_...

[View in documentation](modeling_wavlm.py_docs.md)

### `extract_features`

Occurrences: 9

Context: ...ot None else self.config.use_return_dict          extract_features = self.feature_extractor(input_values)         ex...

[View in documentation](modeling_wavlm.py_docs.md)

### `feat_extract_activation`

Occurrences: 4

Context: ...beddings)         self.activation = ACT2FN[config.feat_extract_activation]      def forward(self, hidden_states):         h...

[View in documentation](modeling_wavlm.py_docs.md)

### `feat_extract_norm`

Occurrences: 4

Context: ...g):         super().__init__()          if config.feat_extract_norm == "group":             conv_layers = [WavLMGroup...

[View in documentation](modeling_wavlm.py_docs.md)

### `feat_extract_output_lengths`

Occurrences: 2

Context: ...idden_states.std(dim=1)         else:             feat_extract_output_lengths = self._get_feat_extract_output_lengths(attention...

[View in documentation](modeling_wavlm.py_docs.md)

### `feat_proj_dropout`

Occurrences: 1

Context: ...en_size)         self.dropout = nn.Dropout(config.feat_proj_dropout)      def forward(self, hidden_states):         #...

[View in documentation](modeling_wavlm.py_docs.md)

### `feature_extractor`

Occurrences: 9

Context: ...config)         self.config = config         self.feature_extractor = WavLMFeatureEncoder(config)         self.featur...

[View in documentation](modeling_wavlm.py_docs.md)

### `feature_projection`

Occurrences: 2

Context: ...ractor = WavLMFeatureEncoder(config)         self.feature_projection = WavLMFeatureProjection(config)          # model...

[View in documentation](modeling_wavlm.py_docs.md)

### `feature_vector_length`

Occurrences: 2

Context: ..._get_feature_vector_attention_mask(         self, feature_vector_length: int, attention_mask: torch.LongTensor, add_adapt...

[View in documentation](modeling_wavlm.py_docs.md)

### `feed_forward`

Occurrences: 4

Context: ...den_size, eps=config.layer_norm_eps)         self.feed_forward = WavLMFeedForward(config)         self.final_lay...

[View in documentation](modeling_wavlm.py_docs.md)

### `final_dropout`

Occurrences: 1

Context: ...(config)         self.dropout = nn.Dropout(config.final_dropout)          self.target_lang = target_lang         ...

[View in documentation](modeling_wavlm.py_docs.md)

### `final_layer_norm`

Occurrences: 4

Context: ...d_forward = WavLMFeedForward(config)         self.final_layer_norm = nn.LayerNorm(config.hidden_size, eps=config.lay...

[View in documentation](modeling_wavlm.py_docs.md)

### `flattened_targets`

Occurrences: 2

Context: ... target_lengths = labels_mask.sum(-1)             flattened_targets = labels.masked_select(labels_mask)              ...

[View in documentation](modeling_wavlm.py_docs.md)

### `force_load`

Occurrences: 1

Context: ... None:             self.load_adapter(target_lang, force_load=True)      def freeze_feature_encoder(self):     ...

[View in documentation](modeling_wavlm.py_docs.md)

### `forward`

Occurrences: 23

Context: ... num_conv_pos_embeddings % 2 == 0 else 0      def forward(self, hidden_states):         if self.num_pad_rem...

[View in documentation](modeling_wavlm.py_docs.md)

### `freeze_base_model`

Occurrences: 4

Context: ...m.feature_extractor._freeze_parameters()      def freeze_base_model(self):         """         Calling this function ...

[View in documentation](modeling_wavlm.py_docs.md)

### `freeze_feature_encoder`

Occurrences: 5

Context: ...inal processing         self.post_init()      def freeze_feature_encoder(self):         """         Calling this function ...

[View in documentation](modeling_wavlm.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...  "instantiate the model as follows: `WavLMForCTC.from_pretrained(..., vocab_size=vocab_size)`. "                 "...

[View in documentation](modeling_wavlm.py_docs.md)

### `full_like`

Occurrences: 1

Context: ...in(             relative_position_if_large, torch.full_like(relative_position_if_large, num_buckets - 1)     ...

[View in documentation](modeling_wavlm.py_docs.md)

### `gate_a`

Occurrences: 2

Context: ...osition bias from projected hidden states         gate_a, gate_b = torch.sigmoid(relative_position_proj).c...

[View in documentation](modeling_wavlm.py_docs.md)

### `gate_b`

Occurrences: 2

Context: ...bias from projected hidden states         gate_a, gate_b = torch.sigmoid(relative_position_proj).chunk(2, ...

[View in documentation](modeling_wavlm.py_docs.md)

### `gate_output`

Occurrences: 2

Context: ...(relative_position_proj).chunk(2, dim=-1)         gate_output = gate_a * (gate_b * self.gru_rel_pos_const - 1.0...

[View in documentation](modeling_wavlm.py_docs.md)

### `gated_hidden_states`

Occurrences: 5

Context: ...s:         # 1) get reshape hidden_states         gated_hidden_states = hidden_states.view(hidden_states.shape[:-1] + (...

[View in documentation](modeling_wavlm.py_docs.md)

### `gated_position_bias`

Occurrences: 6

Context: ...ition bias to compute gated position_bias         gated_position_bias = gate_output.view(bsz * self.num_heads, -1, 1) *...

[View in documentation](modeling_wavlm.py_docs.md)

### `generate_utils`

Occurrences: 1

Context: ...   # XXX: could optimize this like synced_gpus in generate_utils but not sure if it's worth the code complication ...

[View in documentation](modeling_wavlm.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...ation_wavlm import WavLMConfig   logger = logging.get_logger(__name__)   class WavLMSamePadLayer(nn.Module):  ...

[View in documentation](modeling_wavlm.py_docs.md)

### `gradient_checkpointing`

Occurrences: 4

Context: ...config.num_hidden_layers)]         )         self.gradient_checkpointing = False      def forward(         self,         h...

[View in documentation](modeling_wavlm.py_docs.md)

### `gru_rel_pos_const`

Occurrences: 2

Context: ...   self.max_distance = max_distance          self.gru_rel_pos_const = nn.Parameter(torch.ones(1, self.num_heads, 1, 1...

[View in documentation](modeling_wavlm.py_docs.md)

### `gru_rel_pos_linear`

Occurrences: 2

Context: ...torch.ones(1, self.num_heads, 1, 1))         self.gru_rel_pos_linear = nn.Linear(self.head_dim, 8)          if has_rel...

[View in documentation](modeling_wavlm.py_docs.md)

### `gumbel_softmax`

Occurrences: 1

Context: ... way             codevector_probs = nn.functional.gumbel_softmax(hidden_states.float(), tau=self.temperature, hard...

[View in documentation](modeling_wavlm.py_docs.md)

### `has_relative_position_bias`

Occurrences: 10

Context: ...t = 320,         max_distance: int = 800,         has_relative_position_bias: bool = True,     ):         super().__init__()  ...

[View in documentation](modeling_wavlm.py_docs.md)

### `head_dim`

Occurrences: 4

Context: ...heads         self.dropout = dropout         self.head_dim = embed_dim // num_heads          if (self.head_d...

[View in documentation](modeling_wavlm.py_docs.md)

### `hidden_act`

Occurrences: 3

Context: ...g.intermediate_size)         if isinstance(config.hidden_act, str):             self.intermediate_act_fn = ACT...

[View in documentation](modeling_wavlm.py_docs.md)

### `hidden_dropout`

Occurrences: 5

Context: ...)         self.output_dropout = nn.Dropout(config.hidden_dropout)      def forward(self, hidden_states):         h...

[View in documentation](modeling_wavlm.py_docs.md)

### `hidden_size`

Occurrences: 23

Context: ...        self.conv = nn.Conv1d(             config.hidden_size,             config.hidden_size,             kern...

[View in documentation](modeling_wavlm.py_docs.md)

### `hidden_states`

Occurrences: 251

Context: ...embeddings % 2 == 0 else 0      def forward(self, hidden_states):         if self.num_pad_remove > 0:            ...

[View in documentation](modeling_wavlm.py_docs.md)

### `https`

Occurrences: 8

Context: .... This is an open issue             # on PyTorch: https://github.com/pytorch/pytorch/issues/32590        ...

[View in documentation](modeling_wavlm.py_docs.md)

### `in_channels`

Occurrences: 2

Context: ...qrt(1 / (module.conv.kernel_size[0] * module.conv.in_channels)),             )             init.constant_(modul...

[View in documentation](modeling_wavlm.py_docs.md)

### `in_conv_dim`

Occurrences: 9

Context: ...er_id=0):         super().__init__()         self.in_conv_dim = config.conv_dim[layer_id - 1] if layer_id > 0 e...

[View in documentation](modeling_wavlm.py_docs.md)

### `in_features`

Occurrences: 1

Context: ...:             k = math.sqrt(1 / module.projection.in_features)             init.uniform_(module.projection.weig...

[View in documentation](modeling_wavlm.py_docs.md)

### `initialization`

Occurrences: 1

Context: ...torch.nn import CrossEntropyLoss  from ... import initialization as init from ...activations import ACT2FN from .....

[View in documentation](modeling_wavlm.py_docs.md)

### `initializer_range`

Occurrences: 1

Context: ....normal_(module.weight, mean=0.0, std=self.config.initializer_range)              if module.bias is not None:        ...

[View in documentation](modeling_wavlm.py_docs.md)

### `input_dim`

Occurrences: 2

Context: ... AMSoftmaxLoss(nn.Module):     def __init__(self, input_dim, num_labels, scale=30.0, margin=0.4):         sup...

[View in documentation](modeling_wavlm.py_docs.md)

### `input_length`

Occurrences: 13

Context: ...ne else add_adapter          def _conv_out_length(input_length, kernel_size, stride):             # 1D convoluti...

[View in documentation](modeling_wavlm.py_docs.md)

### `input_lengths`

Occurrences: 15

Context: ...f _get_feat_extract_output_lengths(         self, input_lengths: Union[torch.LongTensor, int], add_adapter: Optio...

[View in documentation](modeling_wavlm.py_docs.md)

### `input_modalities`

Occurrences: 1

Context: ... "wavlm"     main_input_name = "input_values"     input_modalities = "audio"     supports_gradient_checkpointing = T...

[View in documentation](modeling_wavlm.py_docs.md)

### `input_values`

Occurrences: 20

Context: ...ase_model_prefix = "wavlm"     main_input_name = "input_values"     input_modalities = "audio"     supports_grad...

[View in documentation](modeling_wavlm.py_docs.md)

### `intermediate_act_fn`

Occurrences: 3

Context: ...nstance(config.hidden_act, str):             self.intermediate_act_fn = ACT2FN[config.hidden_act]         else:        ...

[View in documentation](modeling_wavlm.py_docs.md)

### `intermediate_dense`

Occurrences: 2

Context: ....Dropout(config.activation_dropout)          self.intermediate_dense = nn.Linear(config.hidden_size, config.intermedia...

[View in documentation](modeling_wavlm.py_docs.md)

### `intermediate_dropout`

Occurrences: 2

Context: ... config):         super().__init__()         self.intermediate_dropout = nn.Dropout(config.activation_dropout)          ...

[View in documentation](modeling_wavlm.py_docs.md)

### `intermediate_size`

Occurrences: 2

Context: ...iate_dense = nn.Linear(config.hidden_size, config.intermediate_size)         if isinstance(config.hidden_act, str):  ...

[View in documentation](modeling_wavlm.py_docs.md)

### `is_deepspeed_zero3_enabled`

Occurrences: 4

Context: ...port ACT2FN from ...integrations.deepspeed import is_deepspeed_zero3_enabled from ...integrations.fsdp import is_fsdp_managed_...

[View in documentation](modeling_wavlm.py_docs.md)

### `is_fsdp_managed_module`

Occurrences: 3

Context: ...ed_zero3_enabled from ...integrations.fsdp import is_fsdp_managed_module from ...modeling_layers import GradientCheckpoint...

[View in documentation](modeling_wavlm.py_docs.md)

### `is_peft_available`

Occurrences: 3

Context: ...TrainedModel from ...utils import auto_docstring, is_peft_available, logging from .configuration_wavlm import WavLMCo...

[View in documentation](modeling_wavlm.py_docs.md)

### `is_small`

Occurrences: 2

Context: ...ns)          max_exact = num_buckets // 2         is_small = relative_positions < max_exact          relativ...

[View in documentation](modeling_wavlm.py_docs.md)

### `k_proj`

Occurrences: 3

Context: ... self.scaling = self.head_dim**-0.5          self.k_proj = nn.Linear(embed_dim, embed_dim)         self.v_...

[View in documentation](modeling_wavlm.py_docs.md)

### `k_proj_weight`

Occurrences: 1

Context: ...    q_proj_weight=self.q_proj.weight,             k_proj_weight=self.k_proj.weight,             v_proj_weight=sel...

[View in documentation](modeling_wavlm.py_docs.md)

### `kaiming_normal_`

Occurrences: 1

Context: ...f isinstance(module, nn.Conv1d):             init.kaiming_normal_(module.weight)              if module.bias is not...

[View in documentation](modeling_wavlm.py_docs.md)

### `kernel_size`

Occurrences: 17

Context: ...size,             config.hidden_size,             kernel_size=config.num_conv_pos_embeddings,             paddi...

[View in documentation](modeling_wavlm.py_docs.md)

### `key_length`

Occurrences: 2

Context: ...ts      def compute_bias(self, query_length: int, key_length: int) -> torch.FloatTensor:         context_posit...

[View in documentation](modeling_wavlm.py_docs.md)

### `key_padding_mask`

Occurrences: 2

Context: ...y = value = hidden_states.transpose(0, 1)         key_padding_mask = attention_mask.ne(1) if attention_mask is not N...

[View in documentation](modeling_wavlm.py_docs.md)

### `labels_mask`

Occurrences: 3

Context: ...         # when not being attended to             labels_mask = labels >= 0             target_lengths = labels...

[View in documentation](modeling_wavlm.py_docs.md)

### `last_hidden_state`

Occurrences: 3

Context: ...None)         return BaseModelOutput(             last_hidden_state=hidden_states,             hidden_states=all_hidd...

[View in documentation](modeling_wavlm.py_docs.md)

### `layer_id`

Occurrences: 28

Context: ...eckpointingLayer):     def __init__(self, config, layer_id=0):         super().__init__()         self.in_co...

[View in documentation](modeling_wavlm.py_docs.md)

### `layer_norm`

Occurrences: 14

Context: ... config):         super().__init__()         self.layer_norm = nn.LayerNorm(config.conv_dim[-1], eps=config.la...

[View in documentation](modeling_wavlm.py_docs.md)

### `layer_norm_eps`

Occurrences: 7

Context: ...rm = nn.LayerNorm(config.conv_dim[-1], eps=config.layer_norm_eps)         self.projection = nn.Linear(config.conv_...

[View in documentation](modeling_wavlm.py_docs.md)

### `layer_outputs`

Occurrences: 8

Context: ...d zero3 all gpus must run in sync                 layer_outputs = layer(                     hidden_states,      ...

[View in documentation](modeling_wavlm.py_docs.md)

### `layer_weights`

Occurrences: 6

Context: ...f config.use_weighted_layer_sum:             self.layer_weights = nn.Parameter(torch.ones(num_layers) / num_layer...

[View in documentation](modeling_wavlm.py_docs.md)

### `layerdrop_prob`

Occurrences: 2

Context: ...2)          for layer in self.layers:             layerdrop_prob = np.random.random()             if not self.trai...

[View in documentation](modeling_wavlm.py_docs.md)

### `lm_head`

Occurrences: 2

Context: ...er else config.hidden_size         )         self.lm_head = nn.Linear(output_hidden_size, config.vocab_size...

[View in documentation](modeling_wavlm.py_docs.md)

### `load_adapter`

Occurrences: 1

Context: ...   elif target_lang is not None:             self.load_adapter(target_lang, force_load=True)      def freeze_fea...

[View in documentation](modeling_wavlm.py_docs.md)

### `log_probs`

Occurrences: 2

Context: ...      # ctc_loss doesn't support fp16             log_probs = nn.functional.log_softmax(logits, dim=-1, dtype...

[View in documentation](modeling_wavlm.py_docs.md)

### `log_softmax`

Occurrences: 1

Context: ...upport fp16             log_probs = nn.functional.log_softmax(logits, dim=-1, dtype=torch.float32).transpose(0,...

[View in documentation](modeling_wavlm.py_docs.md)

### `loss_fct`

Occurrences: 4

Context: ...= None         if labels is not None:             loss_fct = CrossEntropyLoss()             loss = loss_fct(...

[View in documentation](modeling_wavlm.py_docs.md)

### `main_input_name`

Occurrences: 1

Context: ...: WavLMConfig     base_model_prefix = "wavlm"     main_input_name = "input_values"     input_modalities = "audio"  ...

[View in documentation](modeling_wavlm.py_docs.md)

### `marginal_probs`

Occurrences: 3

Context: ...ethod     def _compute_perplexity(probs):         marginal_probs = probs.mean(dim=0)         perplexity = torch.ex...

[View in documentation](modeling_wavlm.py_docs.md)

### `mask_feature_indices`

Occurrences: 6

Context: ... apply SpecAugment along feature axis             mask_feature_indices = _compute_mask_indices(                 (batch_s...

[View in documentation](modeling_wavlm.py_docs.md)

### `mask_feature_length`

Occurrences: 1

Context: ...ure_prob,                 mask_length=self.config.mask_feature_length,                 min_masks=self.config.mask_featu...

[View in documentation](modeling_wavlm.py_docs.md)

### `mask_feature_min_masks`

Occurrences: 1

Context: ...ure_length,                 min_masks=self.config.mask_feature_min_masks,             )             mask_feature_indices =...

[View in documentation](modeling_wavlm.py_docs.md)

### `mask_feature_prob`

Occurrences: 3

Context: ...         if config.mask_time_prob > 0.0 or config.mask_feature_prob > 0.0:             self.masked_spec_embed = nn.Pa...

[View in documentation](modeling_wavlm.py_docs.md)

### `mask_length`

Occurrences: 24

Context: ...shape: tuple[int, int],     mask_prob: float,     mask_length: int,     attention_mask: Optional[torch.LongTens...

[View in documentation](modeling_wavlm.py_docs.md)

### `mask_prob`

Occurrences: 7

Context: ...ute_mask_indices(     shape: tuple[int, int],     mask_prob: float,     mask_length: int,     attention_mask:...

[View in documentation](modeling_wavlm.py_docs.md)

### `mask_time_indices`

Occurrences: 12

Context: ...        hidden_states: torch.FloatTensor,         mask_time_indices: Optional[torch.FloatTensor] = None,         atte...

[View in documentation](modeling_wavlm.py_docs.md)

### `mask_time_length`

Occurrences: 1

Context: ...ime_prob,                 mask_length=self.config.mask_time_length,                 attention_mask=attention_mask,  ...

[View in documentation](modeling_wavlm.py_docs.md)

### `mask_time_min_masks`

Occurrences: 1

Context: ...ntion_mask,                 min_masks=self.config.mask_time_min_masks,             )             mask_time_indices = to...

[View in documentation](modeling_wavlm.py_docs.md)

### `mask_time_prob`

Occurrences: 3

Context: ...ng vector if mask prob is > 0.0         if config.mask_time_prob > 0.0 or config.mask_feature_prob > 0.0:         ...

[View in documentation](modeling_wavlm.py_docs.md)

### `masked_select`

Occurrences: 1

Context: ...sk.sum(-1)             flattened_targets = labels.masked_select(labels_mask)              # ctc_loss doesn't supp...

[View in documentation](modeling_wavlm.py_docs.md)

### `masked_spec_embed`

Occurrences: 3

Context: ... config.mask_feature_prob > 0.0:             self.masked_spec_embed = nn.Parameter(torch.Tensor(config.hidden_size).u...

[View in documentation](modeling_wavlm.py_docs.md)

### `math`

Occurrences: 5

Context: ...🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨 import math import warnings from typing import Optional, Unio...

[View in documentation](modeling_wavlm.py_docs.md)

### `max_bucket_distance`

Occurrences: 2

Context: ...nfig.num_buckets,             max_distance=config.max_bucket_distance,             has_relative_position_bias=has_relat...

[View in documentation](modeling_wavlm.py_docs.md)

### `max_distance`

Occurrences: 6

Context: ...at = 0.0,         num_buckets: int = 320,         max_distance: int = 800,         has_relative_position_bias: b...

[View in documentation](modeling_wavlm.py_docs.md)

### `max_exact`

Occurrences: 6

Context: ...ositions = torch.abs(relative_positions)          max_exact = num_buckets // 2         is_small = relative_po...

[View in documentation](modeling_wavlm.py_docs.md)

### `max_num_masked_span`

Occurrences: 7

Context: ...th), dtype=bool)     spec_aug_mask_idxs = []      max_num_masked_span = compute_num_masked_span(sequence_length)      i...

[View in documentation](modeling_wavlm.py_docs.md)

### `mean_features`

Occurrences: 6

Context: ...ng         if attention_mask is None:             mean_features = hidden_states.mean(dim=1)             std_featu...

[View in documentation](modeling_wavlm.py_docs.md)

### `memory_position`

Occurrences: 2

Context: ...(query_length, dtype=torch.long)[:, None]         memory_position = torch.arange(key_length, dtype=torch.long)[None...

[View in documentation](modeling_wavlm.py_docs.md)

### `min_masks`

Occurrences: 5

Context: ...tion_mask: Optional[torch.LongTensor] = None,     min_masks: int = 0, ) -> np.ndarray:     """     Computes r...

[View in documentation](modeling_wavlm.py_docs.md)

### `missing_keys`

Occurrences: 1

Context: ...      self.post_init()      def tie_weights(self, missing_keys=None):         """         This method overwrites...

[View in documentation](modeling_wavlm.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...ations.fsdp import is_fsdp_managed_module from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modeling_wavlm.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import (     BaseModelOutput,     CausalLMOutput,...

[View in documentation](modeling_wavlm.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...Vec2BaseModelOutput,     XVectorOutput, ) from ...modeling_utils import PreTrainedModel from ...utils import auto_...

[View in documentation](modeling_wavlm.py_docs.md)

### `modifier_rank`

Occurrences: 1

Context: ...epspeed.zero.GatheredParameters(self.conv.weight, modifier_rank=0):                 self.conv = weight_norm(self....

[View in documentation](modeling_wavlm.py_docs.md)

### `modular_wavlm`

Occurrences: 2

Context: ...ally generated from src/transformers/models/wavlm/modular_wavlm.py. #               Do NOT edit this file manuall...

[View in documentation](modeling_wavlm.py_docs.md)

### `multi_head_attention_forward`

Occurrences: 3

Context: ...Tensor]:         """simple wrapper around torch's multi_head_attention_forward function"""         # self-attention assumes q = ...

[View in documentation](modeling_wavlm.py_docs.md)

### `new_zeros`

Occurrences: 1

Context: ...=-1)             codevector_probs = hidden_states.new_zeros(*hidden_states.shape).scatter_(                 -...

[View in documentation](modeling_wavlm.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...False     _supports_flex_attn = False      @torch.no_grad()     def _init_weights(self, module):         ""...

[View in documentation](modeling_wavlm.py_docs.md)

### `non_padded_lengths`

Occurrences: 2

Context: ... able to run         # on inference mode.         non_padded_lengths = attention_mask.cumsum(dim=-1)[:, -1]          o...

[View in documentation](modeling_wavlm.py_docs.md)

### `norm_hidden_states`

Occurrences: 3

Context: ...hidden states are needed for quantization         norm_hidden_states = self.layer_norm(hidden_states)         hidden_s...

[View in documentation](modeling_wavlm.py_docs.md)

### `norm_weights`

Occurrences: 6

Context: ...s = torch.stack(hidden_states, dim=1)             norm_weights = nn.functional.softmax(self.layer_weights, dim=-...

[View in documentation](modeling_wavlm.py_docs.md)

### `num_adapter_layers`

Occurrences: 2

Context: ...d_adapter:             for _ in range(self.config.num_adapter_layers):                 input_lengths = _conv_out_lengt...

[View in documentation](modeling_wavlm.py_docs.md)

### `num_attention_heads`

Occurrences: 2

Context: ...=config.hidden_size,             num_heads=config.num_attention_heads,             dropout=config.attention_dropout,   ...

[View in documentation](modeling_wavlm.py_docs.md)

### `num_buckets`

Occurrences: 14

Context: ...heads: int,         dropout: float = 0.0,         num_buckets: int = 320,         max_distance: int = 800,     ...

[View in documentation](modeling_wavlm.py_docs.md)

### `num_channels`

Occurrences: 1

Context: ...norm = nn.GroupNorm(num_groups=self.out_conv_dim, num_channels=self.out_conv_dim, affine=True)      def forward(...

[View in documentation](modeling_wavlm.py_docs.md)

### `num_codevector_groups`

Occurrences: 2

Context: ...per().__init__()         self.num_groups = config.num_codevector_groups         self.num_vars = config.num_codevectors_pe...

[View in documentation](modeling_wavlm.py_docs.md)

### `num_codevectors_per_group`

Occurrences: 1

Context: ..._codevector_groups         self.num_vars = config.num_codevectors_per_group          if config.codevector_dim % self.num_grou...

[View in documentation](modeling_wavlm.py_docs.md)

### `num_conv_pos_embedding_groups`

Occurrences: 1

Context: ...nv_pos_embeddings // 2,             groups=config.num_conv_pos_embedding_groups,         )          weight_norm = nn.utils.weight...

[View in documentation](modeling_wavlm.py_docs.md)

### `num_conv_pos_embeddings`

Occurrences: 5

Context: ...LMSamePadLayer(nn.Module):     def __init__(self, num_conv_pos_embeddings):         super().__init__()         self.num_pad...

[View in documentation](modeling_wavlm.py_docs.md)

### `num_feat_extract_layers`

Occurrences: 2

Context: ...yer(config, layer_id=i + 1) for i in range(config.num_feat_extract_layers - 1)             ]         elif config.feat_extra...

[View in documentation](modeling_wavlm.py_docs.md)

### `num_groups`

Occurrences: 11

Context: ... config):         super().__init__()         self.num_groups = config.num_codevector_groups         self.num_v...

[View in documentation](modeling_wavlm.py_docs.md)

### `num_heads`

Occurrences: 17

Context: ...__(         self,         embed_dim: int,         num_heads: int,         dropout: float = 0.0,         num_b...

[View in documentation](modeling_wavlm.py_docs.md)

### `num_hidden_layers`

Occurrences: 5

Context: ...ive_position_bias=(i == 0)) for i in range(config.num_hidden_layers)]         )         self.gradient_checkpointing =...

[View in documentation](modeling_wavlm.py_docs.md)

### `num_labels`

Occurrences: 22

Context: ...r = nn.Linear(config.classifier_proj_size, config.num_labels)          # Initialize weights and apply final pr...

[View in documentation](modeling_wavlm.py_docs.md)

### `num_layers`

Occurrences: 9

Context: ...)         self.wavlm = WavLMModel(config)         num_layers = config.num_hidden_layers + 1  # transformer lay...

[View in documentation](modeling_wavlm.py_docs.md)

### `num_masked`

Occurrences: 1

Context: ...quence_length // mask_length          # make sure num_masked span is also <= input_length - (mask_length - 1) ...

[View in documentation](modeling_wavlm.py_docs.md)

### `num_masked_span`

Occurrences: 11

Context: ...ompute how many spans should be masked"""         num_masked_span = int(mask_prob * input_length / mask_length + ep...

[View in documentation](modeling_wavlm.py_docs.md)

### `num_pad_remove`

Occurrences: 3

Context: ...eddings):         super().__init__()         self.num_pad_remove = 1 if num_conv_pos_embeddings % 2 == 0 else 0   ...

[View in documentation](modeling_wavlm.py_docs.md)

### `num_vars`

Occurrences: 4

Context: ...roups = config.num_codevector_groups         self.num_vars = config.num_codevectors_per_group          if co...

[View in documentation](modeling_wavlm.py_docs.md)

### `numpy`

Occurrences: 4

Context: ...rnings from typing import Optional, Union  import numpy as np import torch import torch.nn as nn import t...

[View in documentation](modeling_wavlm.py_docs.md)

### `one_hot`

Occurrences: 1

Context: ...eta - self.margin          onehot = nn.functional.one_hot(labels, self.num_labels)         logits = self.sc...

[View in documentation](modeling_wavlm.py_docs.md)

### `ones_like`

Occurrences: 1

Context: ...ion_mask if attention_mask is not None else torch.ones_like(input_values, dtype=torch.long)             )    ...

[View in documentation](modeling_wavlm.py_docs.md)

### `out_conv_dim`

Occurrences: 12

Context: ...layer_id - 1] if layer_id > 0 else 1         self.out_conv_dim = config.conv_dim[layer_id]          self.conv = ...

[View in documentation](modeling_wavlm.py_docs.md)

### `out_proj`

Occurrences: 3

Context: ...oj = nn.Linear(embed_dim, embed_dim)         self.out_proj = nn.Linear(embed_dim, embed_dim)          self.n...

[View in documentation](modeling_wavlm.py_docs.md)

### `output_attentions`

Occurrences: 41

Context: ...tion_bias: Optional[torch.Tensor] = None,         output_attentions: bool = False,         index=0,     ) -> tuple[to...

[View in documentation](modeling_wavlm.py_docs.md)

### `output_dense`

Occurrences: 2

Context: ...rmediate_act_fn = config.hidden_act          self.output_dense = nn.Linear(config.intermediate_size, config.hidd...

[View in documentation](modeling_wavlm.py_docs.md)

### `output_dropout`

Occurrences: 2

Context: ...termediate_size, config.hidden_size)         self.output_dropout = nn.Dropout(config.hidden_dropout)      def forw...

[View in documentation](modeling_wavlm.py_docs.md)

### `output_embeddings`

Occurrences: 4

Context: ...t([mean_features, std_features], dim=-1)          output_embeddings = self.feature_extractor(statistic_pooling)      ...

[View in documentation](modeling_wavlm.py_docs.md)

### `output_hidden_size`

Occurrences: 8

Context: ...        self.conv = nn.Conv1d(             config.output_hidden_size,             2 * config.output_hidden_size,      ...

[View in documentation](modeling_wavlm.py_docs.md)

### `output_hidden_states`

Occurrences: 33

Context: ...sk=None,         output_attentions=False,         output_hidden_states=False,         return_dict=True,     ):         a...

[View in documentation](modeling_wavlm.py_docs.md)

### `output_lengths`

Occurrences: 4

Context: ...s = attention_mask.cumsum(dim=-1)[:, -1]          output_lengths = self._get_feat_extract_output_lengths(non_padde...

[View in documentation](modeling_wavlm.py_docs.md)

### `pad_token_id`

Occurrences: 1

Context: ...et_lengths,                     blank=self.config.pad_token_id,                     reduction=self.config.ctc_lo...

[View in documentation](modeling_wavlm.py_docs.md)

### `padding_mask`

Occurrences: 3

Context: ...dden_states.mean(dim=1)         else:             padding_mask = self._get_feature_vector_attention_mask(hidden_...

[View in documentation](modeling_wavlm.py_docs.md)

### `peft.tuners.lora`

Occurrences: 1

Context: ...         if is_peft_available():             from peft.tuners.lora import LoraLayer          if is_peft_available():...

[View in documentation](modeling_wavlm.py_docs.md)

### `pooled_output`

Occurrences: 3

Context: ...s)         if attention_mask is None:             pooled_output = hidden_states.mean(dim=1)         else:        ...

[View in documentation](modeling_wavlm.py_docs.md)

### `pos_conv_embed`

Occurrences: 4

Context: ...nit__()         self.config = config         self.pos_conv_embed = WavLMPositionalConvEmbedding(config)         se...

[View in documentation](modeling_wavlm.py_docs.md)

### `position_bias`

Occurrences: 26

Context: ...tion_mask: Optional[torch.Tensor] = None,         position_bias: Optional[torch.Tensor] = None,         output_at...

[View in documentation](modeling_wavlm.py_docs.md)

### `position_embeddings`

Occurrences: 4

Context: ...idden_states[~expand_attention_mask] = 0          position_embeddings = self.pos_conv_embed(hidden_states)         hidd...

[View in documentation](modeling_wavlm.py_docs.md)

### `post_init`

Occurrences: 5

Context: ...e weights and apply final processing         self.post_init()      def freeze_feature_encoder(self):         ...

[View in documentation](modeling_wavlm.py_docs.md)

### `proj_codevector_dim`

Occurrences: 1

Context: ...             masked extracted features in *config.proj_codevector_dim* space.         """         output_attentions = o...

[View in documentation](modeling_wavlm.py_docs.md)

### `proj_layer_norm`

Occurrences: 4

Context: ...size, config.output_hidden_size)             self.proj_layer_norm = nn.LayerNorm(config.output_hidden_size)        ...

[View in documentation](modeling_wavlm.py_docs.md)

### `projected`

Occurrences: 3

Context: ...  def forward(self, hidden_states):         # non-projected hidden states are needed for quantization        ...

[View in documentation](modeling_wavlm.py_docs.md)

### `put_along_axis`

Occurrences: 1

Context: ..._length - 1      # scatter indices to mask     np.put_along_axis(spec_aug_mask, spec_aug_mask_idxs, 1, -1)      re...

[View in documentation](modeling_wavlm.py_docs.md)

### `q_proj`

Occurrences: 3

Context: ...oj = nn.Linear(embed_dim, embed_dim)         self.q_proj = nn.Linear(embed_dim, embed_dim)         self.ou...

[View in documentation](modeling_wavlm.py_docs.md)

### `q_proj_weight`

Occurrences: 1

Context: ...       use_separate_proj_weight=True,             q_proj_weight=self.q_proj.weight,             k_proj_weight=sel...

[View in documentation](modeling_wavlm.py_docs.md)

### `query_length`

Occurrences: 2

Context: ..._output, attn_weights      def compute_bias(self, query_length: int, key_length: int) -> torch.FloatTensor:     ...

[View in documentation](modeling_wavlm.py_docs.md)

### `register_external_parameter`

Occurrences: 2

Context: ...v = self.conv.weight_v             deepspeed.zero.register_external_parameter(self, weight_v)             deepspeed.zero.regist...

[View in documentation](modeling_wavlm.py_docs.md)

### `rel_attn_embed`

Occurrences: 3

Context: ...  if has_relative_position_bias:             self.rel_attn_embed = nn.Embedding(self.num_buckets, self.num_heads) ...

[View in documentation](modeling_wavlm.py_docs.md)

### `relative_buckets`

Occurrences: 3

Context: ...     num_buckets = self.num_buckets // 2          relative_buckets = (relative_positions > 0).to(torch.long) * num_b...

[View in documentation](modeling_wavlm.py_docs.md)

### `relative_position`

Occurrences: 2

Context: ...ge(key_length, dtype=torch.long)[None, :]         relative_position = memory_position - context_position         rela...

[View in documentation](modeling_wavlm.py_docs.md)

### `relative_position_bucket`

Occurrences: 4

Context: ...tion = memory_position - context_position         relative_position_bucket = self._relative_positions_bucket(relative_positi...

[View in documentation](modeling_wavlm.py_docs.md)

### `relative_position_if_large`

Occurrences: 5

Context: ...ions_if_large * (num_buckets - max_exact)         relative_position_if_large = (max_exact + relative_positions_if_large).to(to...

[View in documentation](modeling_wavlm.py_docs.md)

### `relative_position_proj`

Occurrences: 4

Context: ...1, 3)          # 2) project hidden states         relative_position_proj = self.gru_rel_pos_linear(gated_hidden_states)   ...

[View in documentation](modeling_wavlm.py_docs.md)

### `relative_positions`

Occurrences: 7

Context: ... values      def _relative_positions_bucket(self, relative_positions: torch.FloatTensor) -> torch.FloatTensor:        ...

[View in documentation](modeling_wavlm.py_docs.md)

### `relative_positions_if_large`

Occurrences: 6

Context: ...s_small = relative_positions < max_exact          relative_positions_if_large = torch.log(relative_positions.float() / max_exac...

[View in documentation](modeling_wavlm.py_docs.md)

### `requires_grad`

Occurrences: 7

Context: ...for param in self.parameters():             param.requires_grad = False         self._requires_grad = False      ...

[View in documentation](modeling_wavlm.py_docs.md)

### `return_dict`

Occurrences: 39

Context: ...alse,         output_hidden_states=False,         return_dict=True,     ):         all_hidden_states = () if ou...

[View in documentation](modeling_wavlm.py_docs.md)

### `rounding_mode`

Occurrences: 1

Context: ...urn torch.div(input_length - kernel_size, stride, rounding_mode="floor") + 1          for kernel_size, stride in ...

[View in documentation](modeling_wavlm.py_docs.md)

### `sequence_length`

Occurrences: 31

Context: ...forward(self, hidden_states):         batch_size, sequence_length, hidden_size = hidden_states.shape          # pro...

[View in documentation](modeling_wavlm.py_docs.md)

### `skip_the_layer`

Occurrences: 6

Context: ...dropout_probability = torch.rand([])              skip_the_layer = self.training and i > 0 and (dropout_probabilit...

[View in documentation](modeling_wavlm.py_docs.md)

### `spec_aug_mask`

Occurrences: 4

Context: ..._size)]     )      # SpecAugment mask to fill     spec_aug_mask = np.zeros((batch_size, sequence_length), dtype=b...

[View in documentation](modeling_wavlm.py_docs.md)

### `spec_aug_mask_idx`

Occurrences: 6

Context: ...th)          # get random indices to mask         spec_aug_mask_idx = np.random.choice(             np.arange(input_l...

[View in documentation](modeling_wavlm.py_docs.md)

### `spec_aug_mask_idxs`

Occurrences: 14

Context: ...os((batch_size, sequence_length), dtype=bool)     spec_aug_mask_idxs = []      max_num_masked_span = compute_num_maske...

[View in documentation](modeling_wavlm.py_docs.md)

### `statistic_pooling`

Occurrences: 2

Context: ... std_features = torch.stack(std_features)         statistic_pooling = torch.cat([mean_features, std_features], dim=-1...

[View in documentation](modeling_wavlm.py_docs.md)

### `std_features`

Occurrences: 6

Context: ..._features = hidden_states.mean(dim=1)             std_features = hidden_states.std(dim=1)         else:         ...

[View in documentation](modeling_wavlm.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ..."input_values"     input_modalities = "audio"     supports_gradient_checkpointing = True     _supports_flash_attn = False     _supp...

[View in documentation](modeling_wavlm.py_docs.md)

### `synced_gpus`

Occurrences: 5

Context: ...den_states = self.dropout(hidden_states)          synced_gpus = is_deepspeed_zero3_enabled() or is_fsdp_managed...

[View in documentation](modeling_wavlm.py_docs.md)

### `target_lang`

Occurrences: 14

Context: ...MPreTrainedModel):     def __init__(self, config, target_lang: Optional[str] = None):         r"""         targ...

[View in documentation](modeling_wavlm.py_docs.md)

### `target_length`

Occurrences: 2

Context: ...labels (`torch.LongTensor` of shape `(batch_size, target_length)`, *optional*):             Labels for connection...

[View in documentation](modeling_wavlm.py_docs.md)

### `target_lengths`

Occurrences: 2

Context: ...            labels_mask = labels >= 0             target_lengths = labels_mask.sum(-1)             flattened_targe...

[View in documentation](modeling_wavlm.py_docs.md)

### `tdnn_dilation`

Occurrences: 1

Context: ...n_kernel[layer_id]         self.dilation = config.tdnn_dilation[layer_id]          self.kernel = nn.Linear(self.i...

[View in documentation](modeling_wavlm.py_docs.md)

### `tdnn_dim`

Occurrences: 6

Context: ...er().__init__()         self.in_conv_dim = config.tdnn_dim[layer_id - 1] if layer_id > 0 else config.tdnn_di...

[View in documentation](modeling_wavlm.py_docs.md)

### `tdnn_kernel`

Occurrences: 2

Context: ...n_dim[layer_id]         self.kernel_size = config.tdnn_kernel[layer_id]         self.dilation = config.tdnn_dil...

[View in documentation](modeling_wavlm.py_docs.md)

### `tdnn_layer`

Occurrences: 2

Context: ...ates = self.projector(hidden_states)          for tdnn_layer in self.tdnn:             hidden_states = tdnn_la...

[View in documentation](modeling_wavlm.py_docs.md)

### `tdnn_layers`

Occurrences: 2

Context: ...(config.hidden_size, config.tdnn_dim[0])          tdnn_layers = [TDNNLayer(config, i) for i in range(len(config...

[View in documentation](modeling_wavlm.py_docs.md)

### `tdnn_output_lengths`

Occurrences: 2

Context: ...ut_lengths(attention_mask.sum(dim=1))             tdnn_output_lengths = self._get_tdnn_output_lengths(feat_extract_outp...

[View in documentation](modeling_wavlm.py_docs.md)

### `tgt_len`

Occurrences: 7

Context: ...ion layer with relative attention"""         bsz, tgt_len, _ = hidden_states.size()          # first pass o...

[View in documentation](modeling_wavlm.py_docs.md)

### `tie_weights`

Occurrences: 3

Context: ...inal processing         self.post_init()      def tie_weights(self, missing_keys=None):         """         Thi...

[View in documentation](modeling_wavlm.py_docs.md)

### `torch`

Occurrences: 110

Context: ...import Optional, Union  import numpy as np import torch import torch.nn as nn import torch.nn.functional ...

[View in documentation](modeling_wavlm.py_docs.md)

### `torch.nn`

Occurrences: 5

Context: ...al, Union  import numpy as np import torch import torch.nn as nn import torch.nn.functional as F from torch....

[View in documentation](modeling_wavlm.py_docs.md)

### `torch.nn.functional`

Occurrences: 1

Context: ...y as np import torch import torch.nn as nn import torch.nn.functional as F from torch.nn import CrossEntropyLoss  from ...

[View in documentation](modeling_wavlm.py_docs.md)

### `torch_multi_head_self_attention`

Occurrences: 2

Context: ...t_len))          attn_output, attn_weights = self.torch_multi_head_self_attention(             hidden_states, attention_mask, gated...

[View in documentation](modeling_wavlm.py_docs.md)

### `type_as`

Occurrences: 1

Context: ...)             codevector_probs = codevector_probs.type_as(hidden_states)              # compute perplexity ...

[View in documentation](modeling_wavlm.py_docs.md)

### `typing`

Occurrences: 1

Context: ...🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨 import math import warnings from typing import Optional, Union  import numpy as np import...

[View in documentation](modeling_wavlm.py_docs.md)

### `use_return_dict`

Occurrences: 5

Context: ..._dict if return_dict is not None else self.config.use_return_dict          extract_features = self.feature_extracto...

[View in documentation](modeling_wavlm.py_docs.md)

### `use_separate_proj_weight`

Occurrences: 1

Context: ...ons,             gated_position_bias,             use_separate_proj_weight=True,             q_proj_weight=self.q_proj.weigh...

[View in documentation](modeling_wavlm.py_docs.md)

### `use_weighted_layer_sum`

Occurrences: 9

Context: ...ormer layers + input embeddings         if config.use_weighted_layer_sum:             self.layer_weights = nn.Parameter(to...

[View in documentation](modeling_wavlm.py_docs.md)

### `v_proj`

Occurrences: 3

Context: ...oj = nn.Linear(embed_dim, embed_dim)         self.v_proj = nn.Linear(embed_dim, embed_dim)         self.q_...

[View in documentation](modeling_wavlm.py_docs.md)

### `v_proj_weight`

Occurrences: 1

Context: ...    k_proj_weight=self.k_proj.weight,             v_proj_weight=self.v_proj.weight,         )          # [Seq_Len...

[View in documentation](modeling_wavlm.py_docs.md)

### `vocab_size`

Occurrences: 10

Context: ...self.target_lang = target_lang          if config.vocab_size is None:             raise ValueError(           ...

[View in documentation](modeling_wavlm.py_docs.md)

### `warnings`

Occurrences: 2

Context: ...🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨 import math import warnings from typing import Optional, Union  import numpy ...

[View in documentation](modeling_wavlm.py_docs.md)

### `weight_g`

Occurrences: 4

Context: ...r(self.conv, "parametrizations"):                 weight_g = self.conv.parametrizations.weight.original0    ...

[View in documentation](modeling_wavlm.py_docs.md)

### `weight_norm`

Occurrences: 7

Context: ...num_conv_pos_embedding_groups,         )          weight_norm = nn.utils.weight_norm         if hasattr(nn.util...

[View in documentation](modeling_wavlm.py_docs.md)

### `weight_proj`

Occurrences: 4

Context: ...or_dim // self.num_groups)         )         self.weight_proj = nn.Linear(config.conv_dim[-1], self.num_groups ...

[View in documentation](modeling_wavlm.py_docs.md)

### `weight_v`

Occurrences: 4

Context: ...parametrizations.weight.original0                 weight_v = self.conv.parametrizations.weight.original1    ...

[View in documentation](modeling_wavlm.py_docs.md)

### `xvector_output_dim`

Occurrences: 4

Context: ...actor = nn.Linear(config.tdnn_dim[-1] * 2, config.xvector_output_dim)         self.classifier = nn.Linear(config.xvect...

[View in documentation](modeling_wavlm.py_docs.md)

### `zero_infinity`

Occurrences: 1

Context: ...lf.config.ctc_loss_reduction,                     zero_infinity=self.config.ctc_zero_infinity,                 ) ...

[View in documentation](modeling_wavlm.py_docs.md)

