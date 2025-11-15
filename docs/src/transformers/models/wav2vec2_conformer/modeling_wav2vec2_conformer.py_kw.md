# Keywords: modeling_wav2vec2_conformer.py

**File**: `src/transformers/models/wav2vec2_conformer/modeling_wav2vec2_conformer.py`
**Keywords extracted**: 358

---

## Keyword Index

### `ACT2FN`

Occurrences: 7

Context: ...initialization as init from ...activations import ACT2FN from ...integrations.deepspeed import is_deepspee...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `AMSoftmaxLoss`

Occurrences: 2

Context: ... attentions=outputs.attentions,         )   class AMSoftmaxLoss(nn.Module):     def __init__(self, input_dim, num...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `AutoFeatureExtractor`

Occurrences: 2

Context: ...import torch         >>> from transformers import AutoFeatureExtractor, Wav2Vec2ConformerForPreTraining         >>> from...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `AutoProcessor`

Occurrences: 3

Context: ...  To prepare the array into `input_values`, the [`AutoProcessor`] should be used for padding and conversion      ...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `BaseModelOutput`

Occurrences: 2

Context: ...intingLayer from ...modeling_outputs import (     BaseModelOutput,     CausalLMOutput,     SequenceClassifierOutput...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `BoolTensor`

Occurrences: 5

Context: ...]:         r"""         mask_time_indices (`torch.BoolTensor` of shape `(batch_size, sequence_length)`, *optio...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `CrossEntropyLoss`

Occurrences: 4

Context: ...t torch from torch import nn from torch.nn import CrossEntropyLoss  from ... import initialization as init from ...a...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `FloatTensor`

Occurrences: 27

Context: ...when `sample_negative_indices` are passed, `torch.FloatTensor` of shape `(1,)`):         Total loss as the sum ...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `GatheredParameters`

Occurrences: 1

Context: ...import deepspeed              with deepspeed.zero.GatheredParameters(self.conv.weight, modifier_rank=0):              ...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 5

Context: ...sdp_managed_module from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import (     BaseModelOu...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `GroupNorm`

Occurrences: 2

Context: ...extract_activation]          self.layer_norm = nn.GroupNorm(num_groups=self.out_conv_dim, num_channels=self.o...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `LayerDrop`

Occurrences: 1

Context: ...dden_states + (hidden_states,)              # add LayerDrop (see https://huggingface.co/papers/1909.11556 for...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `LayerNorm`

Occurrences: 10

Context: ...conv_bias,         )         self.layer_norm = nn.LayerNorm(self.out_conv_dim, elementwise_affine=True)      ...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `LoRA`

Occurrences: 3

Context: ...     warnings.warn(                     "Detected LoRA on TDNNLayer. LoRA weights won't be applied due t...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `LongTensor`

Occurrences: 9

Context: ...lengths(         self, input_lengths: Union[torch.LongTensor, int], add_adapter: Optional[bool] = None     ): ...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `LoraLayer`

Occurrences: 2

Context: ...lable():             from peft.tuners.lora import LoraLayer          if is_peft_available():             if i...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `ModelOutput`

Occurrences: 2

Context: ...utils import PreTrainedModel from ...utils import ModelOutput, auto_docstring, is_peft_available from .configur...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `ModuleList`

Occurrences: 4

Context: ...er']"             )         self.conv_layers = nn.ModuleList(conv_layers)         self.gradient_checkpointing ...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `Optional`

Occurrences: 57

Context: ...m dataclasses import dataclass from typing import Optional, Union  import numpy as np import torch from torc...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ...   XVectorOutput, ) from ...modeling_utils import PreTrainedModel from ...utils import ModelOutput, auto_docstring,...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `SequenceClassifierOutput`

Occurrences: 3

Context: ...rt (     BaseModelOutput,     CausalLMOutput,     SequenceClassifierOutput,     TokenClassifierOutput,     Wav2Vec2BaseModel...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `SpecAugment`

Occurrences: 6

Context: ... mask spans for a given shape. Used to implement [SpecAugment: A Simple Data Augmentation Method for     ASR](h...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `TDNNLayer`

Occurrences: 4

Context: ...loss(logits, labels)          return loss   class TDNNLayer(nn.Module):     def __init__(self, config, layer_...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `TokenClassifierOutput`

Occurrences: 3

Context: ...CausalLMOutput,     SequenceClassifierOutput,     TokenClassifierOutput,     Wav2Vec2BaseModelOutput,     XVectorOutput, ...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `ValueError`

Occurrences: 11

Context: ...rs)             ]         else:             raise ValueError(                 f"`config.feat_extract_norm` is ...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `Wav2Vec2ConformerAdapter`

Occurrences: 2

Context: ...)          return codevectors, perplexity   class Wav2Vec2ConformerAdapter(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `Wav2Vec2ConformerAdapterLayer`

Occurrences: 2

Context: ..._norm = None          self.layers = nn.ModuleList(Wav2Vec2ConformerAdapterLayer(config) for _ in range(config.num_adapter_layers)...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `Wav2Vec2ConformerConfig`

Occurrences: 4

Context: ...ble from .configuration_wav2vec2_conformer import Wav2Vec2ConformerConfig   @dataclass @auto_docstring(     custom_intro=""...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `Wav2Vec2ConformerConvolutionModule`

Occurrences: 2

Context: ...dden_states)         return hidden_states   class Wav2Vec2ConformerConvolutionModule(nn.Module):     """Convolution block used in the ...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `Wav2Vec2ConformerEncoder`

Occurrences: 2

Context: ...        return hidden_states, attn_weigts   class Wav2Vec2ConformerEncoder(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `Wav2Vec2ConformerEncoderLayer`

Occurrences: 2

Context: ...rt(self.head_size)          return scores   class Wav2Vec2ConformerEncoderLayer(GradientCheckpointingLayer):     """Conformer blo...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `Wav2Vec2ConformerFeatureEncoder`

Occurrences: 2

Context: ...dden_states)         return hidden_states   class Wav2Vec2ConformerFeatureEncoder(nn.Module):     """Construct the features from ra...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `Wav2Vec2ConformerFeatureProjection`

Occurrences: 3

Context: ...den_states)          return hidden_states   class Wav2Vec2ConformerFeatureProjection(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `Wav2Vec2ConformerFeedForward`

Occurrences: 3

Context: ... return hidden_states, norm_hidden_states   class Wav2Vec2ConformerFeedForward(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `Wav2Vec2ConformerForAudioFrameClassification`

Occurrences: 2

Context: ...uts.attentions,         )   @auto_docstring class Wav2Vec2ConformerForAudioFrameClassification(Wav2Vec2ConformerPreTrainedModel):     def __init...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `Wav2Vec2ConformerForCTC`

Occurrences: 3

Context: ...st Temporal Classification (CTC).     """ ) class Wav2Vec2ConformerForCTC(Wav2Vec2ConformerPreTrainedModel):     def __init...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `Wav2Vec2ConformerForPreTraining`

Occurrences: 6

Context: ...string(     custom_intro="""     Output type of [`Wav2Vec2ConformerForPreTraining`], with potential hidden states and attentions.  ...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `Wav2Vec2ConformerForPreTrainingOutput`

Occurrences: 3

Context: ...ial hidden states and attentions.     """ ) class Wav2Vec2ConformerForPreTrainingOutput(ModelOutput):     r"""     loss (*optional*, retu...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `Wav2Vec2ConformerForSequenceClassification`

Occurrences: 2

Context: ...like     SUPERB Keyword Spotting.     """ ) class Wav2Vec2ConformerForSequenceClassification(Wav2Vec2ConformerPreTrainedModel):     def __init...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `Wav2Vec2ConformerForXVector`

Occurrences: 2

Context: ... tasks like Speaker Verification.     """ ) class Wav2Vec2ConformerForXVector(Wav2Vec2ConformerPreTrainedModel):     def __init...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `Wav2Vec2ConformerGroupNormConvLayer`

Occurrences: 2

Context: ...dden_states)         return hidden_states   class Wav2Vec2ConformerGroupNormConvLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `Wav2Vec2ConformerGumbelVectorQuantizer`

Occurrences: 3

Context: ...attentions=all_self_attentions,         )   class Wav2Vec2ConformerGumbelVectorQuantizer(nn.Module):     """     Vector quantization using...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `Wav2Vec2ConformerLayerNormConvLayer`

Occurrences: 2

Context: ...dden_states)         return hidden_states   class Wav2Vec2ConformerLayerNormConvLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `Wav2Vec2ConformerModel`

Occurrences: 7

Context: ...= Wav2Vec2BaseModelOutput   @auto_docstring class Wav2Vec2ConformerModel(Wav2Vec2ConformerPreTrainedModel):     def __init...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `Wav2Vec2ConformerNoLayerNormConvLayer`

Occurrences: 2

Context: ...      return relative_position_embeddings   class Wav2Vec2ConformerNoLayerNormConvLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `Wav2Vec2ConformerPositionalConvEmbedding`

Occurrences: 3

Context: ..._pad_remove]         return hidden_states   class Wav2Vec2ConformerPositionalConvEmbedding(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `Wav2Vec2ConformerPreTrainedModel`

Occurrences: 8

Context: ...     return hidden_states   @auto_docstring class Wav2Vec2ConformerPreTrainedModel(PreTrainedModel):     config: Wav2Vec2ConformerCo...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `Wav2Vec2ConformerRelPositionalEmbedding`

Occurrences: 2

Context: ...n self.cached_rotary_positional_embedding   class Wav2Vec2ConformerRelPositionalEmbedding(nn.Module):     """Relative positional encoding m...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `Wav2Vec2ConformerRotaryPositionalEmbedding`

Occurrences: 2

Context: ...nspose(1, 2)         return hidden_states   class Wav2Vec2ConformerRotaryPositionalEmbedding(nn.Module):     """Rotary positional embedding   ...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `Wav2Vec2ConformerSamePadLayer`

Occurrences: 2

Context: ..._loss: Optional[torch.FloatTensor] = None   class Wav2Vec2ConformerSamePadLayer(nn.Module):     def __init__(self, num_conv_pos_e...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `Wav2Vec2ConformerSelfAttention`

Occurrences: 4

Context: ...nspose(1, 2)         return hidden_states   class Wav2Vec2ConformerSelfAttention(nn.Module):     """Construct an Wav2Vec2Conformer...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `__init__`

Occurrences: 50

Context: ...Wav2Vec2ConformerSamePadLayer(nn.Module):     def __init__(self, num_conv_pos_embeddings):         super()._...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `_apply_relative_embeddings`

Occurrences: 2

Context: ...ce.co/papers/1901.02860             scores = self._apply_relative_embeddings(                 query=query, key=key, relative_p...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `_apply_rotary_embedding`

Occurrences: 2

Context: ...            )             query_key_states = self._apply_rotary_embedding(query_key_states, relative_position_embeddings)  ...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `_compute_mask_indices`

Occurrences: 5

Context: ...([-1]).bool()         return attention_mask   def _compute_mask_indices(     shape: tuple[int, int],     mask_prob: float...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `_compute_perplexity`

Occurrences: 3

Context: ...  self.temperature = 2      @staticmethod     def _compute_perplexity(probs, mask=None):         if mask is not None:  ...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `_conv_out_length`

Occurrences: 5

Context: ...add_adapter is None else add_adapter          def _conv_out_length(input_length, kernel_size, stride):             #...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `_freeze_parameters`

Occurrences: 7

Context: ...False         self._requires_grad = True      def _freeze_parameters(self):         for param in self.parameters():   ...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `_get_feat_extract_output_lengths`

Occurrences: 5

Context: ...   init.uniform_(module.bias, a=-k, b=k)      def _get_feat_extract_output_lengths(         self, input_lengths: Union[torch.LongTen...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `_get_feature_vector_attention_mask`

Occurrences: 4

Context: ...er_stride)          return input_lengths      def _get_feature_vector_attention_mask(         self, feature_vector_length: int, attent...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `_get_tdnn_output_lengths`

Occurrences: 2

Context: ...             param.requires_grad = False      def _get_tdnn_output_lengths(self, input_lengths: Union[torch.LongTensor, int]...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `_init_weights`

Occurrences: 1

Context: ...heckpointing = True      @torch.no_grad()     def _init_weights(self, module):         """Initialize the weights"...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `_mask_hidden_states`

Occurrences: 2

Context: ...f.feature_extractor._freeze_parameters()      def _mask_hidden_states(         self,         hidden_states: torch.Float...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `activation_dropout`

Occurrences: 1

Context: ...    self.intermediate_dropout = nn.Dropout(config.activation_dropout)          self.intermediate_dense = nn.Linear(con...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `adapter_kernel_size`

Occurrences: 1

Context: ...2 * config.output_hidden_size,             config.adapter_kernel_size,             stride=config.adapter_stride,       ...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `adapter_stride`

Occurrences: 2

Context: ...ig.adapter_kernel_size,             stride=config.adapter_stride,             padding=1,         )      def forwar...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `add_adapter`

Occurrences: 20

Context: ...elf, input_lengths: Union[torch.LongTensor, int], add_adapter: Optional[bool] = None     ):         """        ...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `all_hidden_states`

Occurrences: 7

Context: ...s=False,         return_dict=True,     ):         all_hidden_states = () if output_hidden_states else None         al...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `all_self_attentions`

Occurrences: 5

Context: ...es = () if output_hidden_states else None         all_self_attentions = () if output_attentions else None          if a...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `apply_spec_augment`

Occurrences: 2

Context: ...apers/1904.08779).         """          # `config.apply_spec_augment` can set masking to False         if not getattr(...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `attention_dropout`

Occurrences: 2

Context: ...size)          self.dropout = nn.Dropout(p=config.attention_dropout)          if self.position_embeddings_type == "re...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `attention_mask`

Occurrences: 80

Context: ...elf,         hidden_states: torch.Tensor,         attention_mask: Optional[torch.Tensor] = None,         relative_...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `attn_weigts`

Occurrences: 2

Context: ..._layer_norm(hidden_states)         hidden_states, attn_weigts = self.self_attn(             hidden_states=hidde...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `auto_docstring`

Occurrences: 15

Context: ...PreTrainedModel from ...utils import ModelOutput, auto_docstring, is_peft_available from .configuration_wav2vec2_c...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...edModel):     config: Wav2Vec2ConformerConfig     base_model_prefix = "wav2vec2_conformer"     main_input_name = "inp...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `batch_norm`

Occurrences: 2

Context: ...e,             bias=False,         )         self.batch_norm = nn.BatchNorm1d(config.hidden_size)         self...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `batch_size`

Occurrences: 44

Context: ... projected_states (`torch.FloatTensor` of shape `(batch_size, sequence_length, config.proj_codevector_dim)`): ...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `broadcast_to`

Occurrences: 2

Context: ...dices to masked spans     spec_aug_mask_idxs = np.broadcast_to(         spec_aug_mask_idxs[:, :, None], (batch_s...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `cached_rotary_positional_embedding`

Occurrences: 5

Context: ...  self.cached_sequence_length = None         self.cached_rotary_positional_embedding = None      def forward(self, hidden_states):    ...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `cached_sequence_length`

Occurrences: 3

Context: ...egister_buffer("inv_freq", inv_freq)         self.cached_sequence_length = None         self.cached_rotary_positional_embe...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `classifier_proj_size`

Occurrences: 2

Context: ....projector = nn.Linear(config.hidden_size, config.classifier_proj_size)         self.classifier = nn.Linear(config.class...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `codevector_dim`

Occurrences: 5

Context: ...nfig.num_codevectors_per_group          if config.codevector_dim % self.num_groups != 0:             raise ValueEr...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `codevector_idx`

Occurrences: 2

Context: ...ard codevector distribution (one hot)             codevector_idx = hidden_states.argmax(dim=-1)             codeve...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `codevector_perplexity`

Occurrences: 8

Context: ...         target vectors for contrastive loss.     codevector_perplexity (`torch.FloatTensor` of shape `(1,)`):         Th...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `codevector_probs`

Occurrences: 8

Context: ...s via gumbel in differentiateable way             codevector_probs = nn.functional.gumbel_softmax(                 h...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `codevector_soft_dist`

Occurrences: 2

Context: ...es)              # compute perplexity             codevector_soft_dist = torch.softmax(                 hidden_states.vi...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `codevectors_per_group`

Occurrences: 2

Context: ...      # use probs to retrieve codevectors         codevectors_per_group = codevector_probs.unsqueeze(-1) * self.codevecto...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `compute_contrastive_logits`

Occurrences: 2

Context: ...r._freeze_parameters()      @staticmethod     def compute_contrastive_logits(         target_features: torch.FloatTensor,     ...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `compute_num_masked_span`

Occurrences: 3

Context: ...g     epsilon = np.random.rand(1).item()      def compute_num_masked_span(input_length):         """Given input length, com...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `conformer_conv_dropout`

Occurrences: 1

Context: ...       )         self.dropout = nn.Dropout(config.conformer_conv_dropout)      def forward(self, hidden_states):         h...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `contrastive_logits_temperature`

Occurrences: 1

Context: ...transformer_features,                 self.config.contrastive_logits_temperature,             )              # 5. if a negative ve...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `contrastive_loss`

Occurrences: 7

Context: ...sed to measure the diversity of the codebook.     contrastive_loss (*optional*, returned when `sample_negative_indic...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `conv_bias`

Occurrences: 3

Context: ...ig.conv_stride[layer_id],             bias=config.conv_bias,         )         self.activation = ACT2FN[confi...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `conv_depthwise_kernel_size`

Occurrences: 4

Context: ...g):         super().__init__()         if (config.conv_depthwise_kernel_size - 1) % 2 == 1:             raise ValueError("`con...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `conv_dim`

Occurrences: 9

Context: ...er().__init__()         self.in_conv_dim = config.conv_dim[layer_id - 1] if layer_id > 0 else 1         self...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `conv_kernel`

Occurrences: 4

Context: ...self.out_conv_dim,             kernel_size=config.conv_kernel[layer_id],             stride=config.conv_stride[...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `conv_layer`

Occurrences: 2

Context: ...  hidden_states.requires_grad = True          for conv_layer in self.conv_layers:             hidden_states = ...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `conv_layers`

Occurrences: 5

Context: ... config.feat_extract_norm == "group":             conv_layers = [Wav2Vec2ConformerGroupNormConvLayer(config, la...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `conv_module`

Occurrences: 2

Context: ...ig)          # Conformer Convolution         self.conv_module = Wav2Vec2ConformerConvolutionModule(config)     ...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `conv_stride`

Occurrences: 4

Context: ....conv_kernel[layer_id],             stride=config.conv_stride[layer_id],             bias=config.conv_bias,    ...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `cos_embeddings`

Occurrences: 2

Context: ...ings = torch.cat((freqs, freqs), dim=-1)          cos_embeddings = embeddings.cos()[:, None, None, :]         sin_...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `cos_theta`

Occurrences: 3

Context: ...unctional.normalize(hidden_states, dim=1)         cos_theta = torch.mm(hidden_states, weight)         psi = c...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `cosine_sim`

Occurrences: 2

Context: ... target (=projected_quantized_states)         >>> cosine_sim = torch.cosine_similarity(outputs.projected_state...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `cosine_similarity`

Occurrences: 2

Context: ...egative_features], dim=0)          logits = torch.cosine_similarity(predicted_features.float(), target_features.float...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `cross_entropy`

Occurrences: 2

Context: ...     # 6. compute contrastive loss \mathbf{L}_m = cross_entropy(logs) =             # -log(exp(sim(c_t, q_t)/\kap...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `ctc_loss`

Occurrences: 2

Context: ... labels.masked_select(labels_mask)              # ctc_loss doesn't support fp16             log_probs = nn.f...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `ctc_loss_reduction`

Occurrences: 1

Context: ...ken_id,                     reduction=self.config.ctc_loss_reduction,                     zero_infinity=self.config.ct...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `ctc_zero_infinity`

Occurrences: 1

Context: ...on,                     zero_infinity=self.config.ctc_zero_infinity,                 )          if not return_dict:  ...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `custom_intro`

Occurrences: 5

Context: ...ConformerConfig   @dataclass @auto_docstring(     custom_intro="""     Output type of [`Wav2Vec2ConformerForPreT...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `d_model`

Occurrences: 5

Context: ...ax_len = config.max_source_positions         self.d_model = config.hidden_size         self.pe = None      ...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `dataclass`

Occurrences: 2

Context: ...port math import warnings from dataclasses import dataclass from typing import Optional, Union  import numpy ...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨 import math import warnings from dataclasses import dataclass from typing import Optional, Uni...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `datasets`

Occurrences: 1

Context: ...ndices, _sample_negative_indices         >>> from datasets import load_dataset          >>> feature_extracto...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `deepspeed`

Occurrences: 6

Context: ......activations import ACT2FN from ...integrations.deepspeed import is_deepspeed_zero3_enabled from ...integra...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `depthwise_conv`

Occurrences: 2

Context: ...  )         self.glu = nn.GLU(dim=1)         self.depthwise_conv = nn.Conv1d(             config.hidden_size,     ...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `div_term`

Occurrences: 5

Context: ..., dtype=torch.int64).float().unsqueeze(1)         div_term = torch.exp(             torch.arange(0, self.d_m...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `diversity_loss`

Occurrences: 7

Context: ...r](https://huggingface.co/papers/2006.11477).     diversity_loss (*optional*, returned when `sample_negative_indic...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `diversity_loss_weight`

Occurrences: 1

Context: ...            loss = contrastive_loss + self.config.diversity_loss_weight * diversity_loss          if not return_dict:    ...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `dropout_features`

Occurrences: 2

Context: ...mer = Wav2Vec2ConformerModel(config)         self.dropout_features = nn.Dropout(config.feat_quantizer_dropout)      ...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `dropout_probability`

Occurrences: 2

Context: ...co/papers/1909.11556 for description)             dropout_probability = torch.rand([])              skip_the_layer = se...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `dummy_mask_idx`

Occurrences: 3

Context: ...n which we can use as a dummy mask id             dummy_mask_idx = sequence_length - 1         else:             d...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `elementwise_affine`

Occurrences: 1

Context: ...self.layer_norm = nn.LayerNorm(self.out_conv_dim, elementwise_affine=True)         self.activation = ACT2FN[config.fea...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `embed_dim`

Occurrences: 5

Context: ...self, config):         super().__init__()         embed_dim = config.hidden_size         dropout = config.att...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `embed_positions`

Occurrences: 5

Context: ...n_embeddings_type == "relative":             self.embed_positions = Wav2Vec2ConformerRelPositionalEmbedding(config)...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `encoder_outputs`

Occurrences: 5

Context: ... attention_mask=attention_mask         )          encoder_outputs = self.encoder(             hidden_states,       ...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `end_idx`

Occurrences: 2

Context: ....size(1) // 2 - hidden_states.size(1) + 1         end_idx = self.pe.size(1) // 2 + hidden_states.size(1)   ...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `expand_attention_mask`

Occurrences: 2

Context: ...   # make sure padded tokens output 0             expand_attention_mask = attention_mask.unsqueeze(-1).repeat(1, 1, hidde...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `expand_padding_mask`

Occurrences: 2

Context: ...dden_states.shape[1], attention_mask)             expand_padding_mask = padding_mask.unsqueeze(-1).repeat(1, 1, hidden_...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `extend_pe`

Occurrences: 3

Context: ...g.hidden_size         self.pe = None         self.extend_pe(torch.tensor(0.0).expand(1, self.max_len))      d...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `extract_features`

Occurrences: 12

Context: ...ot None else self.config.use_return_dict          extract_features = self.feature_extractor(input_values)         ex...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `feat_extract_activation`

Occurrences: 4

Context: ...beddings)         self.activation = ACT2FN[config.feat_extract_activation]      def forward(self, hidden_states):         h...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `feat_extract_norm`

Occurrences: 4

Context: ...g):         super().__init__()          if config.feat_extract_norm == "group":             conv_layers = [Wav2Vec2Co...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `feat_extract_output_lengths`

Occurrences: 2

Context: ...idden_states.std(dim=1)         else:             feat_extract_output_lengths = self._get_feat_extract_output_lengths(attention...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `feat_proj_dropout`

Occurrences: 1

Context: ...en_size)         self.dropout = nn.Dropout(config.feat_proj_dropout)      def forward(self, hidden_states):         #...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `feat_quantizer_dropout`

Occurrences: 1

Context: ...        self.dropout_features = nn.Dropout(config.feat_quantizer_dropout)          self.quantizer = Wav2Vec2ConformerGumbe...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `feature_extractor`

Occurrences: 12

Context: ...config)         self.config = config         self.feature_extractor = Wav2Vec2ConformerFeatureEncoder(config)        ...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `feature_projection`

Occurrences: 2

Context: ...2Vec2ConformerFeatureEncoder(config)         self.feature_projection = Wav2Vec2ConformerFeatureProjection(config)     ...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `feature_vector_length`

Occurrences: 2

Context: ..._get_feature_vector_attention_mask(         self, feature_vector_length: int, attention_mask: torch.LongTensor, add_adapt...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `features_shape`

Occurrences: 1

Context: ...dices = _sample_negative_indices(         ...     features_shape=(batch_size, sequence_length),         ...     nu...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `final_dropout`

Occurrences: 1

Context: ...(config)         self.dropout = nn.Dropout(config.final_dropout)          self.target_lang = target_lang         ...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `final_layer_norm`

Occurrences: 2

Context: ...Wav2Vec2ConformerFeedForward(config)         self.final_layer_norm = nn.LayerNorm(embed_dim)      def forward(      ...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `flattened_targets`

Occurrences: 2

Context: ... target_lengths = labels_mask.sum(-1)             flattened_targets = labels.masked_select(labels_mask)              ...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `forward`

Occurrences: 27

Context: ... num_conv_pos_embeddings % 2 == 0 else 0      def forward(self, hidden_states):         if self.num_pad_rem...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `freeze_base_model`

Occurrences: 3

Context: ...r.feature_extractor._freeze_parameters()      def freeze_base_model(self):         """         Calling this function ...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `freeze_feature_encoder`

Occurrences: 6

Context: ...inal processing         self.post_init()      def freeze_feature_encoder(self):         """         Calling this function ...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `from`

Occurrences: 24

Context: ...#           This file was automatically generated from src/transformers/models/wav2vec2_conformer/modula...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `from_pretrained`

Occurrences: 3

Context: ...     >>> feature_extractor = AutoFeatureExtractor.from_pretrained("facebook/wav2vec2_conformer-base")         >>> m...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `gradient_checkpointing`

Occurrences: 3

Context: ..._layers = nn.ModuleList(conv_layers)         self.gradient_checkpointing = False         self._requires_grad = True      d...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `gumbel_softmax`

Occurrences: 1

Context: ... way             codevector_probs = nn.functional.gumbel_softmax(                 hidden_states.float(), tau=self....

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `head_size`

Occurrences: 14

Context: ...config):         super().__init__()          self.head_size = config.hidden_size // config.num_attention_head...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `hidden_act`

Occurrences: 4

Context: ...g.intermediate_size)         if isinstance(config.hidden_act, str):             self.intermediate_act_fn = ACT...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `hidden_dropout`

Occurrences: 2

Context: ...)         self.output_dropout = nn.Dropout(config.hidden_dropout)      def forward(self, hidden_states):         h...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `hidden_size`

Occurrences: 46

Context: ...        self.conv = nn.Conv1d(             config.hidden_size,             config.hidden_size,             kern...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `hidden_states`

Occurrences: 287

Context: ...erplexity: Optional[torch.FloatTensor] = None     hidden_states: Optional[tuple[torch.FloatTensor]] = None     at...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `https`

Occurrences: 17

Context: ...s (L_d) as stated in the [official         paper](https://huggingface.co/papers/2006.11477).     projecte...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `in_channels`

Occurrences: 2

Context: ...qrt(1 / (module.conv.kernel_size[0] * module.conv.in_channels)),             )             init.constant_(modul...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `in_conv_dim`

Occurrences: 9

Context: ...er_id=0):         super().__init__()         self.in_conv_dim = config.conv_dim[layer_id - 1] if layer_id > 0 e...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `in_features`

Occurrences: 1

Context: ...:             k = math.sqrt(1 / module.projection.in_features)             init.uniform_(module.projection.weig...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `initialization`

Occurrences: 1

Context: ...torch.nn import CrossEntropyLoss  from ... import initialization as init from ...activations import ACT2FN from .....

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `initializer_range`

Occurrences: 1

Context: ....normal_(module.weight, mean=0.0, std=self.config.initializer_range)              if module.bias is not None:        ...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `input_dim`

Occurrences: 2

Context: ... AMSoftmaxLoss(nn.Module):     def __init__(self, input_dim, num_labels, scale=30.0, margin=0.4):         sup...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `input_len`

Occurrences: 1

Context: ... parts             # the length of self.pe is 2 * input_len - 1             if self.pe.size(1) >= x.size(1) *...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `input_length`

Occurrences: 13

Context: ...ne else add_adapter          def _conv_out_length(input_length, kernel_size, stride):             # 1D convoluti...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `input_lengths`

Occurrences: 15

Context: ...f _get_feat_extract_output_lengths(         self, input_lengths: Union[torch.LongTensor, int], add_adapter: Optio...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `input_modalities`

Occurrences: 1

Context: ...nformer"     main_input_name = "input_values"     input_modalities = "audio"     supports_gradient_checkpointing = T...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `input_values`

Occurrences: 29

Context: ...elf._requires_grad = False      def forward(self, input_values):         hidden_states = input_values[:, None]  ...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `intermediate_act_fn`

Occurrences: 3

Context: ...nstance(config.hidden_act, str):             self.intermediate_act_fn = ACT2FN[config.hidden_act]         else:        ...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `intermediate_dense`

Occurrences: 2

Context: ....Dropout(config.activation_dropout)          self.intermediate_dense = nn.Linear(config.hidden_size, config.intermedia...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `intermediate_dropout`

Occurrences: 2

Context: ... config):         super().__init__()         self.intermediate_dropout = nn.Dropout(config.activation_dropout)          ...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `intermediate_size`

Occurrences: 2

Context: ...iate_dense = nn.Linear(config.hidden_size, config.intermediate_size)         if isinstance(config.hidden_act, str):  ...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `inv_freq`

Occurrences: 6

Context: ...     base = config.rotary_embedding_base          inv_freq = 1.0 / (base ** (torch.arange(0, dim, 2, dtype=t...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `is_deepspeed_zero3_enabled`

Occurrences: 3

Context: ...port ACT2FN from ...integrations.deepspeed import is_deepspeed_zero3_enabled from ...integrations.fsdp import is_fsdp_managed_...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `is_fsdp_managed_module`

Occurrences: 2

Context: ...ed_zero3_enabled from ...integrations.fsdp import is_fsdp_managed_module from ...modeling_layers import GradientCheckpoint...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `is_peft_available`

Occurrences: 3

Context: ...from ...utils import ModelOutput, auto_docstring, is_peft_available from .configuration_wav2vec2_conformer import Wav...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `kaiming_normal_`

Occurrences: 1

Context: ...f isinstance(module, nn.Conv1d):             init.kaiming_normal_(module.weight)              if module.bias is not...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `kernel_size`

Occurrences: 19

Context: ...size,             config.hidden_size,             kernel_size=config.num_conv_pos_embeddings,             paddi...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `labels_mask`

Occurrences: 3

Context: ...         # when not being attended to             labels_mask = labels >= 0             target_lengths = labels...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `last_hidden_state`

Occurrences: 2

Context: ...None)         return BaseModelOutput(             last_hidden_state=hidden_states,             hidden_states=all_hidd...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `layer_id`

Occurrences: 28

Context: ...eckpointingLayer):     def __init__(self, config, layer_id=0):         super().__init__()         self.in_co...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `layer_norm`

Occurrences: 10

Context: ...    bias=config.conv_bias,         )         self.layer_norm = nn.LayerNorm(self.out_conv_dim, elementwise_aff...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `layer_norm_eps`

Occurrences: 2

Context: ...rm = nn.LayerNorm(config.conv_dim[-1], eps=config.layer_norm_eps)         self.projection = nn.Linear(config.conv_...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `layer_outputs`

Occurrences: 4

Context: ...d zero3 all gpus must run in sync                 layer_outputs = layer(                     hidden_states,      ...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `layer_weights`

Occurrences: 6

Context: ...f config.use_weighted_layer_sum:             self.layer_weights = nn.Parameter(torch.ones(num_layers) / num_layer...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `layerdrop_prob`

Occurrences: 2

Context: ...2)          for layer in self.layers:             layerdrop_prob = np.random.random()             if not self.trai...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `librispeech_asr_dummy`

Occurrences: 1

Context: ...       >>> ds = load_dataset("hf-internal-testing/librispeech_asr_dummy", "clean", split="validation")         >>> input_...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `linear_k`

Occurrences: 2

Context: ...fig.hidden_size, config.hidden_size)         self.linear_k = nn.Linear(config.hidden_size, config.hidden_siz...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `linear_out`

Occurrences: 2

Context: ...fig.hidden_size, config.hidden_size)         self.linear_out = nn.Linear(config.hidden_size, config.hidden_siz...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `linear_pos`

Occurrences: 2

Context: ...ormation for positional encoding             self.linear_pos = nn.Linear(config.hidden_size, config.hidden_siz...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `linear_q`

Occurrences: 2

Context: ...e = config.position_embeddings_type          self.linear_q = nn.Linear(config.hidden_size, config.hidden_siz...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `linear_v`

Occurrences: 2

Context: ...fig.hidden_size, config.hidden_size)         self.linear_v = nn.Linear(config.hidden_size, config.hidden_siz...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `lm_head`

Occurrences: 2

Context: ...er else config.hidden_size         )         self.lm_head = nn.Linear(output_hidden_size, config.vocab_size...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `load_dataset`

Occurrences: 2

Context: ...negative_indices         >>> from datasets import load_dataset          >>> feature_extractor = AutoFeatureExtra...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `log_probs`

Occurrences: 2

Context: ...      # ctc_loss doesn't support fp16             log_probs = nn.functional.log_softmax(logits, dim=-1, dtype...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `log_softmax`

Occurrences: 1

Context: ...upport fp16             log_probs = nn.functional.log_softmax(logits, dim=-1, dtype=torch.float32).transpose(0,...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `loss_fct`

Occurrences: 4

Context: ...= None         if labels is not None:             loss_fct = CrossEntropyLoss()             loss = loss_fct(...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `main_input_name`

Occurrences: 1

Context: ...     base_model_prefix = "wav2vec2_conformer"     main_input_name = "input_values"     input_modalities = "audio"  ...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `marginal_probs`

Occurrences: 4

Context: ...nded, probs, torch.zeros_like(probs))             marginal_probs = probs.sum(dim=0) / mask.sum()         else:    ...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `mask_extended`

Occurrences: 2

Context: ...k=None):         if mask is not None:             mask_extended = mask.flatten()[:, None, None].expand(probs.shap...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `mask_feature_indices`

Occurrences: 6

Context: ... apply SpecAugment along feature axis             mask_feature_indices = _compute_mask_indices(                 (batch_s...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `mask_feature_length`

Occurrences: 1

Context: ...ure_prob,                 mask_length=self.config.mask_feature_length,                 min_masks=self.config.mask_featu...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `mask_feature_min_masks`

Occurrences: 1

Context: ...ure_length,                 min_masks=self.config.mask_feature_min_masks,             )             mask_feature_indices =...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `mask_feature_prob`

Occurrences: 3

Context: ...         if config.mask_time_prob > 0.0 or config.mask_feature_prob > 0.0:             self.masked_spec_embed = nn.Pa...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `mask_length`

Occurrences: 25

Context: ...shape: tuple[int, int],     mask_prob: float,     mask_length: int,     attention_mask: Optional[torch.LongTens...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `mask_prob`

Occurrences: 8

Context: ...ute_mask_indices(     shape: tuple[int, int],     mask_prob: float,     mask_length: int,     attention_mask:...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `mask_time_indices`

Occurrences: 36

Context: ... perplexity      def forward(self, hidden_states, mask_time_indices=None):         batch_size, sequence_length, hidde...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `mask_time_length`

Occurrences: 1

Context: ...ime_prob,                 mask_length=self.config.mask_time_length,                 attention_mask=attention_mask,  ...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `mask_time_min_masks`

Occurrences: 1

Context: ...ntion_mask,                 min_masks=self.config.mask_time_min_masks,             )             mask_time_indices = to...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `mask_time_prob`

Occurrences: 3

Context: ...ng vector if mask prob is > 0.0         if config.mask_time_prob > 0.0 or config.mask_feature_prob > 0.0:         ...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `masked_select`

Occurrences: 1

Context: ...sk.sum(-1)             flattened_targets = labels.masked_select(labels_mask)              # ctc_loss doesn't supp...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `masked_spec_embed`

Occurrences: 3

Context: ... config.mask_feature_prob > 0.0:             self.masked_spec_embed = nn.Parameter(torch.Tensor(config.hidden_size).u...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `math`

Occurrences: 7

Context: ...🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨 import math import warnings from dataclasses import dataclass...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `max_len`

Occurrences: 2

Context: ... config):         super().__init__()         self.max_len = config.max_source_positions         self.d_mode...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `max_num_masked_span`

Occurrences: 7

Context: ...th), dtype=bool)     spec_aug_mask_idxs = []      max_num_masked_span = compute_num_masked_span(sequence_length)      i...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `max_source_positions`

Occurrences: 1

Context: ... super().__init__()         self.max_len = config.max_source_positions         self.d_model = config.hidden_size        ...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `mean_features`

Occurrences: 6

Context: ...ng         if attention_mask is None:             mean_features = hidden_states.mean(dim=1)             std_featu...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `min_masks`

Occurrences: 5

Context: ...tion_mask: Optional[torch.LongTensor] = None,     min_masks: int = 0, ) -> np.ndarray:     """     Computes r...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...ations.fsdp import is_fsdp_managed_module from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import (     BaseModelOutput,     CausalLMOutput,...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...Vec2BaseModelOutput,     XVectorOutput, ) from ...modeling_utils import PreTrainedModel from ...utils import Model...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `modifier_rank`

Occurrences: 1

Context: ...epspeed.zero.GatheredParameters(self.conv.weight, modifier_rank=0):                 self.conv = weight_norm(self....

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `neg_is_pos`

Occurrences: 3

Context: ... its cosine similarity will be masked             neg_is_pos = (quantized_features == negative_quantized_featu...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `negative_features`

Occurrences: 3

Context: ...      target_features: torch.FloatTensor,         negative_features: torch.FloatTensor,         predicted_features: t...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `negative_quantized_features`

Occurrences: 5

Context: ...ative quantized vectors BTC => (BxT)C             negative_quantized_features = quantized_features.view(-1, hidden_size)[      ...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `new_zeros`

Occurrences: 1

Context: ...=-1)             codevector_probs = hidden_states.new_zeros(hidden_states.shape).scatter_(                 -1...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `no_grad`

Occurrences: 2

Context: ...upports_gradient_checkpointing = True      @torch.no_grad()     def _init_weights(self, module):         ""...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `non_padded_lengths`

Occurrences: 2

Context: ... able to run         # on inference mode.         non_padded_lengths = attention_mask.cumsum(dim=-1)[:, -1]          o...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `norm_hidden_states`

Occurrences: 3

Context: ...hidden states are needed for quantization         norm_hidden_states = self.layer_norm(hidden_states)         hidden_s...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `norm_weights`

Occurrences: 6

Context: ...s = torch.stack(hidden_states, dim=1)             norm_weights = nn.functional.softmax(self.layer_weights, dim=-...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `num_adapter_layers`

Occurrences: 2

Context: ...nformerAdapterLayer(config) for _ in range(config.num_adapter_layers))         self.layerdrop = config.layerdrop      ...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `num_attention_heads`

Occurrences: 3

Context: ...it__()         dim = config.hidden_size // config.num_attention_heads         base = config.rotary_embedding_base      ...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `num_channels`

Occurrences: 1

Context: ...norm = nn.GroupNorm(num_groups=self.out_conv_dim, num_channels=self.out_conv_dim, affine=True)      def forward(...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `num_codevector_groups`

Occurrences: 3

Context: ...per().__init__()         self.num_groups = config.num_codevector_groups         self.num_vars = config.num_codevectors_pe...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `num_codevectors`

Occurrences: 3

Context: ... compute diversity loss: \mathbf{L}_d             num_codevectors = self.config.num_codevectors_per_group * self.co...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `num_codevectors_per_group`

Occurrences: 2

Context: ..._codevector_groups         self.num_vars = config.num_codevectors_per_group          if config.codevector_dim % self.num_grou...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `num_conv_pos_embedding_groups`

Occurrences: 1

Context: ...nv_pos_embeddings // 2,             groups=config.num_conv_pos_embedding_groups,         )          weight_norm = nn.utils.weight...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `num_conv_pos_embeddings`

Occurrences: 5

Context: ...erSamePadLayer(nn.Module):     def __init__(self, num_conv_pos_embeddings):         super().__init__()         self.num_pad...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `num_feat_extract_layers`

Occurrences: 2

Context: ...r_id=i + 1)                 for i in range(config.num_feat_extract_layers - 1)             ]         elif config.feat_extra...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `num_groups`

Occurrences: 11

Context: ...tivation]          self.layer_norm = nn.GroupNorm(num_groups=self.out_conv_dim, num_channels=self.out_conv_dim...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `num_heads`

Occurrences: 10

Context: ...n_size // config.num_attention_heads         self.num_heads = config.num_attention_heads         self.positio...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `num_hidden_layers`

Occurrences: 4

Context: ...nformerEncoderLayer(config) for _ in range(config.num_hidden_layers)])         self.gradient_checkpointing = False   ...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `num_labels`

Occurrences: 22

Context: ...r = nn.Linear(config.classifier_proj_size, config.num_labels)          # Initialize weights and apply final pr...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `num_layers`

Occurrences: 9

Context: ...onformer = Wav2Vec2ConformerModel(config)         num_layers = config.num_hidden_layers + 1  # transformer lay...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `num_masked`

Occurrences: 1

Context: ...quence_length // mask_length          # make sure num_masked span is also <= input_length - (mask_length - 1) ...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `num_masked_span`

Occurrences: 11

Context: ...ompute how many spans should be masked"""         num_masked_span = int(mask_prob * input_length / mask_length + ep...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `num_negatives`

Occurrences: 3

Context: ...olTensor` of shape `(batch_size, sequence_length, num_negatives)`, *optional*):             Indices indicating wh...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `num_pad_remove`

Occurrences: 3

Context: ...eddings):         super().__init__()         self.num_pad_remove = 1 if num_conv_pos_embeddings % 2 == 0 else 0   ...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `num_vars`

Occurrences: 4

Context: ...roups = config.num_codevector_groups         self.num_vars = config.num_codevectors_per_group          if co...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `numpy`

Occurrences: 4

Context: ...aclass from typing import Optional, Union  import numpy as np import torch from torch import nn from torc...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `one_hot`

Occurrences: 1

Context: ...eta - self.margin          onehot = nn.functional.one_hot(labels, self.num_labels)         logits = self.sc...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `ones_like`

Occurrences: 1

Context: ...ion_mask if attention_mask is not None else torch.ones_like(input_values, dtype=torch.long)             )    ...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `out_conv_dim`

Occurrences: 12

Context: ...layer_id - 1] if layer_id > 0 else 1         self.out_conv_dim = config.conv_dim[layer_id]          self.conv = ...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `output_attentions`

Occurrences: 31

Context: ...mbeddings: Optional[torch.Tensor] = None,         output_attentions: bool = False,     ) -> tuple[torch.Tensor, Optio...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `output_dense`

Occurrences: 2

Context: ...rmediate_act_fn = config.hidden_act          self.output_dense = nn.Linear(config.intermediate_size, config.hidd...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `output_dropout`

Occurrences: 2

Context: ...termediate_size, config.hidden_size)         self.output_dropout = nn.Dropout(config.hidden_dropout)      def forw...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `output_embeddings`

Occurrences: 4

Context: ...t([mean_features, std_features], dim=-1)          output_embeddings = self.feature_extractor(statistic_pooling)      ...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `output_hidden_size`

Occurrences: 8

Context: ...might need to be down-projected         if config.output_hidden_size != config.hidden_size:             self.proj = nn...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `output_hidden_states`

Occurrences: 32

Context: ...sk=None,         output_attentions=False,         output_hidden_states=False,         return_dict=True,     ):         a...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `output_lengths`

Occurrences: 4

Context: ...s = attention_mask.cumsum(dim=-1)[:, -1]          output_lengths = self._get_feat_extract_output_lengths(non_padde...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `pad_token_id`

Occurrences: 1

Context: ...et_lengths,                     blank=self.config.pad_token_id,                     reduction=self.config.ctc_lo...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `padding_mask`

Occurrences: 3

Context: ...dden_states.mean(dim=1)         else:             padding_mask = self._get_feature_vector_attention_mask(hidden_...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `pe_negative`

Occurrences: 6

Context: ...ve = torch.zeros(x.size(1), self.d_model)         pe_negative = torch.zeros(x.size(1), self.d_model)         po...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `pe_positive`

Occurrences: 6

Context: ...ative relative positions otherwise (i<j).         pe_positive = torch.zeros(x.size(1), self.d_model)         pe...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `peft.tuners.lora`

Occurrences: 1

Context: ...         if is_peft_available():             from peft.tuners.lora import LoraLayer          if is_peft_available():...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `pooled_output`

Occurrences: 3

Context: ...s)         if attention_mask is None:             pooled_output = hidden_states.mean(dim=1)         else:        ...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `pos_bias_u`

Occurrences: 4

Context: ...co/papers/1901.02860 Section 3.3             self.pos_bias_u = nn.Parameter(torch.zeros(self.num_heads, self.h...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `pos_bias_v`

Occurrences: 4

Context: ...self.num_heads, self.head_size))             self.pos_bias_v = nn.Parameter(torch.zeros(self.num_heads, self.h...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `pos_conv_embed`

Occurrences: 1

Context: ...        self.embed_positions = None          self.pos_conv_embed = Wav2Vec2ConformerPositionalConvEmbedding(config...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `position_embeddings_type`

Occurrences: 9

Context: ...m_heads = config.num_attention_heads         self.position_embeddings_type = config.position_embeddings_type          self.l...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `positive_feature`

Occurrences: 1

Context: ...ilarity as the distance measure between         `[positive_feature, negative_features]` and `[predicted_features]`. ...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `post_init`

Occurrences: 6

Context: ...e weights and apply final processing         self.post_init()      def freeze_feature_encoder(self):         ...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `predicted_features`

Occurrences: 3

Context: ...    negative_features: torch.FloatTensor,         predicted_features: torch.FloatTensor,         temperature: float = ...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `proj_codevector_dim`

Occurrences: 8

Context: ...r` of shape `(batch_size, sequence_length, config.proj_codevector_dim)`):         Hidden-states of the model projected ...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `proj_layer_norm`

Occurrences: 4

Context: ...size, config.output_hidden_size)             self.proj_layer_norm = nn.LayerNorm(config.output_hidden_size)        ...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `proj_relative_position_embeddings`

Occurrences: 8

Context: ...       # => (batch, head, 2*time1-1, d_k)         proj_relative_position_embeddings = self.linear_pos(relative_position_embeddings)  ...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `project_hid`

Occurrences: 3

Context: ...2Vec2ConformerForPreTraining):             module.project_hid.reset_parameters()             module.project_q.r...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `project_q`

Occurrences: 4

Context: ...project_hid.reset_parameters()             module.project_q.reset_parameters()         # gumbel softmax requi...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `projected_quantized_states`

Occurrences: 5

Context: ...he masked         projected quantized states.     projected_quantized_states (`torch.FloatTensor` of shape `(batch_size, seque...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `projected_states`

Occurrences: 5

Context: ...r](https://huggingface.co/papers/2006.11477).     projected_states (`torch.FloatTensor` of shape `(batch_size, seque...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `put_along_axis`

Occurrences: 1

Context: ..._length - 1      # scatter indices to mask     np.put_along_axis(spec_aug_mask, spec_aug_mask_idxs, 1, -1)      re...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `q_with_bias_u`

Occurrences: 2

Context: ..._k)         query = query.transpose(1, 2)         q_with_bias_u = (query + self.pos_bias_u).transpose(1, 2)      ...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `q_with_bias_v`

Occurrences: 2

Context: ...(query + self.pos_bias_u).transpose(1, 2)         q_with_bias_v = (query + self.pos_bias_v).transpose(1, 2)      ...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `quantized_features`

Occurrences: 12

Context: ...on_mask, add_adapter=False             )          quantized_features, codevector_perplexity = self.quantizer(         ...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `query_key_states`

Occurrences: 6

Context: ...e query/key states can be != value states         query_key_states = hidden_states         value_states = hidden_sta...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `raw_sequence_length`

Occurrences: 2

Context: ... # compute masked indices         >>> batch_size, raw_sequence_length = input_values.shape         >>> sequence_length ...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `register_buffer`

Occurrences: 1

Context: ..., dtype=torch.int64).float() / dim))         self.register_buffer("inv_freq", inv_freq)         self.cached_sequenc...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `register_external_parameter`

Occurrences: 2

Context: ...v = self.conv.weight_v             deepspeed.zero.register_external_parameter(self, weight_v)             deepspeed.zero.regist...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `relative_position_embeddings`

Occurrences: 24

Context: ...f.pe.size(1) // 2 + hidden_states.size(1)         relative_position_embeddings = self.pe[:, start_idx:end_idx]          return r...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `requires_grad`

Occurrences: 6

Context: ...for param in self.parameters():             param.requires_grad = False         self._requires_grad = False      ...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `reset_parameters`

Occurrences: 2

Context: ...erForPreTraining):             module.project_hid.reset_parameters()             module.project_q.reset_parameters()...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `return_dict`

Occurrences: 44

Context: ...alse,         output_hidden_states=False,         return_dict=True,     ):         all_hidden_states = () if ou...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...lues = feature_extractor(ds[0]["audio"]["array"], return_tensors="pt").input_values  # Batch size 1          >>> #...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `rotary_embedding_base`

Occurrences: 1

Context: ... config.num_attention_heads         base = config.rotary_embedding_base          inv_freq = 1.0 / (base ** (torch.arange(...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `rotated_states`

Occurrences: 2

Context: ...hidden_states[..., self.head_size // 2 :]         rotated_states = torch.cat((-rotated_states_end, rotated_states_...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `rotated_states_begin`

Occurrences: 3

Context: ...en_states = hidden_states.transpose(0, 1)         rotated_states_begin = hidden_states[..., : self.head_size // 2]      ...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `rotated_states_end`

Occurrences: 2

Context: ...hidden_states[..., : self.head_size // 2]         rotated_states_end = hidden_states[..., self.head_size // 2 :]      ...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `rounding_mode`

Occurrences: 1

Context: ...urn torch.div(input_length - kernel_size, stride, rounding_mode="floor") + 1          for kernel_size, stride in ...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `sample_negative_indices`

Occurrences: 3

Context: ...t):     r"""     loss (*optional*, returned when `sample_negative_indices` are passed, `torch.FloatTensor` of shape `(1,)`)...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `sampled_negative_indices`

Occurrences: 9

Context: ...dices: Optional[torch.BoolTensor] = None,         sampled_negative_indices: Optional[torch.BoolTensor] = None,         outpu...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `scores_ac`

Occurrences: 2

Context: ...         # => (batch, head, time1, time2)         scores_ac = torch.matmul(q_with_bias_u, key.transpose(-2, -...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `scores_bd`

Occurrences: 14

Context: ...     # => (batch, head, time1, 2*time1-1)         scores_bd = torch.matmul(q_with_bias_v, proj_relative_posit...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `scores_bd_padded`

Occurrences: 4

Context: ...=scores_bd.device, dtype=scores_bd.dtype)         scores_bd_padded = torch.cat([zero_pad, scores_bd], dim=-1)       ...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `scores_bd_padded_shape`

Occurrences: 2

Context: ... torch.cat([zero_pad, scores_bd], dim=-1)         scores_bd_padded_shape = scores_bd.size()[:2] + (scores_bd.shape[3] + 1,...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `self_attn`

Occurrences: 2

Context: ...f_attn_dropout = nn.Dropout(dropout)         self.self_attn = Wav2Vec2ConformerSelfAttention(config)         ...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `self_attn_dropout`

Occurrences: 2

Context: ...layer_norm = nn.LayerNorm(embed_dim)         self.self_attn_dropout = nn.Dropout(dropout)         self.self_attn = Wa...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `self_attn_layer_norm`

Occurrences: 2

Context: ...rd(config)          # Self-Attention         self.self_attn_layer_norm = nn.LayerNorm(embed_dim)         self.self_attn_...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `sequence_length`

Occurrences: 50

Context: ...tates (`torch.FloatTensor` of shape `(batch_size, sequence_length, config.proj_codevector_dim)`):         Hidden-st...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `set_gumbel_temperature`

Occurrences: 1

Context: ...inal processing         self.post_init()      def set_gumbel_temperature(self, temperature: int):         """         Set ...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `sin_embeddings`

Occurrences: 2

Context: ...ings = embeddings.cos()[:, None, None, :]         sin_embeddings = embeddings.sin()[:, None, None, :]         # Co...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `skip_the_layer`

Occurrences: 3

Context: ...dropout_probability = torch.rand([])              skip_the_layer = self.training and dropout_probability < self.co...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `spec_aug_mask`

Occurrences: 4

Context: ..._size)]     )      # SpecAugment mask to fill     spec_aug_mask = np.zeros((batch_size, sequence_length), dtype=b...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `spec_aug_mask_idx`

Occurrences: 6

Context: ...th)          # get random indices to mask         spec_aug_mask_idx = np.random.choice(             np.arange(input_l...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `spec_aug_mask_idxs`

Occurrences: 14

Context: ...os((batch_size, sequence_length), dtype=bool)     spec_aug_mask_idxs = []      max_num_masked_span = compute_num_maske...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `start_idx`

Occurrences: 2

Context: ...r):         self.extend_pe(hidden_states)         start_idx = self.pe.size(1) // 2 - hidden_states.size(1) + ...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `statistic_pooling`

Occurrences: 2

Context: ... std_features = torch.stack(std_features)         statistic_pooling = torch.cat([mean_features, std_features], dim=-1...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `std_features`

Occurrences: 6

Context: ..._features = hidden_states.mean(dim=1)             std_features = hidden_states.std(dim=1)         else:         ...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ..."input_values"     input_modalities = "audio"     supports_gradient_checkpointing = True      @torch.no_grad()     def _init_weight...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `synced_gpus`

Occurrences: 2

Context: ...     relative_position_embeddings = None          synced_gpus = is_deepspeed_zero3_enabled() or is_fsdp_managed...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `target_features`

Occurrences: 5

Context: ...ethod     def compute_contrastive_logits(         target_features: torch.FloatTensor,         negative_features: to...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `target_lang`

Occurrences: 4

Context: ...rPreTrainedModel):     def __init__(self, config, target_lang: Optional[str] = None):         r"""         targ...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `target_length`

Occurrences: 2

Context: ...labels (`torch.LongTensor` of shape `(batch_size, target_length)`, *optional*):             Labels for connection...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `target_lengths`

Occurrences: 2

Context: ...            labels_mask = labels >= 0             target_lengths = labels_mask.sum(-1)             flattened_targe...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `tdnn_dilation`

Occurrences: 1

Context: ...n_kernel[layer_id]         self.dilation = config.tdnn_dilation[layer_id]          self.kernel = nn.Linear(self.i...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `tdnn_dim`

Occurrences: 6

Context: ...er().__init__()         self.in_conv_dim = config.tdnn_dim[layer_id - 1] if layer_id > 0 else config.tdnn_di...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `tdnn_kernel`

Occurrences: 2

Context: ...n_dim[layer_id]         self.kernel_size = config.tdnn_kernel[layer_id]         self.dilation = config.tdnn_dil...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `tdnn_layer`

Occurrences: 2

Context: ...ates = self.projector(hidden_states)          for tdnn_layer in self.tdnn:             hidden_states = tdnn_la...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `tdnn_layers`

Occurrences: 2

Context: ...(config.hidden_size, config.tdnn_dim[0])          tdnn_layers = [TDNNLayer(config, i) for i in range(len(config...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `tdnn_output_lengths`

Occurrences: 2

Context: ...ut_lengths(attention_mask.sum(dim=1))             tdnn_output_lengths = self._get_tdnn_output_lengths(feat_extract_outp...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `time_stamps`

Occurrences: 2

Context: ...ted in the dtype of the inv_freq constant         time_stamps = torch.arange(sequence_length).type_as(self.inv_...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `torch`

Occurrences: 153

Context: ...import Optional, Union  import numpy as np import torch from torch import nn from torch.nn import CrossEn...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `torch.nn`

Occurrences: 3

Context: ...umpy as np import torch from torch import nn from torch.nn import CrossEntropyLoss  from ... import initiali...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `transformer_features`

Occurrences: 5

Context: ...atures (including masked) to final vq dim         transformer_features = self.project_hid(outputs[0])          # 2. quan...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...   This file was automatically generated from src/transformers/models/wav2vec2_conformer/modular_wav2vec2_confor...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `transformers.models.wav2vec2_conformer.modeling_wav2vec2_conformer`

Occurrences: 1

Context: ... Wav2Vec2ConformerForPreTraining         >>> from transformers.models.wav2vec2_conformer.modeling_wav2vec2_conformer import _compute_mask_indices, _sample_negative_in...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `type_as`

Occurrences: 4

Context: ...      time_stamps = torch.arange(sequence_length).type_as(self.inv_freq)         freqs = torch.einsum("i,j-...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `typing`

Occurrences: 1

Context: ...t warnings from dataclasses import dataclass from typing import Optional, Union  import numpy as np import...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `use_return_dict`

Occurrences: 6

Context: ..._dict if return_dict is not None else self.config.use_return_dict          extract_features = self.feature_extracto...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `use_weighted_layer_sum`

Occurrences: 9

Context: ...ormer layers + input embeddings         if config.use_weighted_layer_sum:             self.layer_weights = nn.Parameter(to...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `value_states`

Occurrences: 3

Context: ...         query_key_states = hidden_states         value_states = hidden_states          if self.position_embeddi...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `view_as`

Occurrences: 1

Context: ...e)         scores_bd = scores_bd_padded[:, :, 1:].view_as(scores_bd)         scores_bd = scores_bd[:, :, :,...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `vocab_size`

Occurrences: 10

Context: ...self.target_lang = target_lang          if config.vocab_size is None:             raise ValueError(           ...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `warnings`

Occurrences: 2

Context: ...🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨 import math import warnings from dataclasses import dataclass from typing imp...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `weight_g`

Occurrences: 4

Context: ...r(self.conv, "parametrizations"):                 weight_g = self.conv.parametrizations.weight.original0    ...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `weight_norm`

Occurrences: 7

Context: ...num_conv_pos_embedding_groups,         )          weight_norm = nn.utils.weight_norm         if hasattr(nn.util...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `weight_proj`

Occurrences: 4

Context: ...or_dim // self.num_groups)         )         self.weight_proj = nn.Linear(config.conv_dim[-1], self.num_groups ...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `weight_v`

Occurrences: 4

Context: ...parametrizations.weight.original0                 weight_v = self.conv.parametrizations.weight.original1    ...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `xavier_uniform_`

Occurrences: 2

Context: ...sattr(module, "pos_bias_u"):                 init.xavier_uniform_(module.pos_bias_u)             if hasattr(module,...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `xvector_output_dim`

Occurrences: 4

Context: ...actor = nn.Linear(config.tdnn_dim[-1] * 2, config.xvector_output_dim)         self.classifier = nn.Linear(config.xvect...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `zero_infinity`

Occurrences: 1

Context: ...lf.config.ctc_loss_reduction,                     zero_infinity=self.config.ctc_zero_infinity,                 ) ...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `zero_pad`

Occurrences: 2

Context: ...         # 5. shift matrix b and matrix d         zero_pad = torch.zeros((*scores_bd.size()[:3], 1), device=...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

### `zeros_like`

Occurrences: 1

Context: ...  probs = torch.where(mask_extended, probs, torch.zeros_like(probs))             marginal_probs = probs.sum(di...

[View in documentation](modeling_wav2vec2_conformer.py_docs.md)

