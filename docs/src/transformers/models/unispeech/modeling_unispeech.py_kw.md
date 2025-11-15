# Keywords: modeling_unispeech.py

**File**: `src/transformers/models/unispeech/modeling_unispeech.py`
**Keywords extracted**: 310

---

## Keyword Index

### `ACT2FN`

Occurrences: 6

Context: ...initialization as init from ...activations import ACT2FN from ...integrations.deepspeed import is_deepspee...

[View in documentation](modeling_unispeech.py_docs.md)

### `ALL_ATTENTION_FUNCTIONS`

Occurrences: 2

Context: ...2BaseModelOutput, ) from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import ...

[View in documentation](modeling_unispeech.py_docs.md)

### `AutoFeatureExtractor`

Occurrences: 2

Context: ...import torch         >>> from transformers import AutoFeatureExtractor, UniSpeechForPreTraining          >>> feature_ext...

[View in documentation](modeling_unispeech.py_docs.md)

### `AutoProcessor`

Occurrences: 1

Context: ...  To prepare the array into `input_values`, the [`AutoProcessor`] should be used for padding and conversion      ...

[View in documentation](modeling_unispeech.py_docs.md)

### `BaseModelOutput`

Occurrences: 3

Context: ...intingLayer from ...modeling_outputs import (     BaseModelOutput,     CausalLMOutput,     ModelOutput,     Sequenc...

[View in documentation](modeling_unispeech.py_docs.md)

### `BoolTensor`

Occurrences: 1

Context: ...]:         r"""         mask_time_indices (`torch.BoolTensor` of shape `(batch_size, sequence_length)`, *optio...

[View in documentation](modeling_unispeech.py_docs.md)

### `Callable`

Occurrences: 2

Context: ...License.  import math from collections.abc import Callable from dataclasses import dataclass from typing imp...

[View in documentation](modeling_unispeech.py_docs.md)

### `CrossEntropyLoss`

Occurrences: 2

Context: ... torch import torch.nn as nn from torch.nn import CrossEntropyLoss  from ... import initialization as init from ...a...

[View in documentation](modeling_unispeech.py_docs.md)

### `FlashAttentionKwargs`

Occurrences: 2

Context: ...ask from ...modeling_flash_attention_utils import FlashAttentionKwargs from ...modeling_layers import GradientCheckpoint...

[View in documentation](modeling_unispeech.py_docs.md)

### `FloatTensor`

Occurrences: 20

Context: ...al*, returned when model is in train mode, `torch.FloatTensor` of shape `(1,)`):         Total loss as the sum ...

[View in documentation](modeling_unispeech.py_docs.md)

### `GatheredParameters`

Occurrences: 1

Context: ...import deepspeed              with deepspeed.zero.GatheredParameters(self.conv.weight, modifier_rank=0):              ...

[View in documentation](modeling_unispeech.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 6

Context: ...ashAttentionKwargs from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import (     BaseModelOu...

[View in documentation](modeling_unispeech.py_docs.md)

### `GroupNorm`

Occurrences: 2

Context: ...extract_activation]          self.layer_norm = nn.GroupNorm(num_groups=self.out_conv_dim, num_channels=self.o...

[View in documentation](modeling_unispeech.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...tf-8 # Copyright 2021 The Fairseq Authors and the HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modeling_unispeech.py_docs.md)

### `LayerDrop`

Occurrences: 2

Context: ...dden_states + (hidden_states,)              # add LayerDrop (see https://huggingface.co/papers/1909.11556 for...

[View in documentation](modeling_unispeech.py_docs.md)

### `LayerNorm`

Occurrences: 10

Context: ...conv_bias,         )         self.layer_norm = nn.LayerNorm(self.out_conv_dim, elementwise_affine=True)      ...

[View in documentation](modeling_unispeech.py_docs.md)

### `LongTensor`

Occurrences: 6

Context: ...t_output_lengths(self, input_lengths: Union[torch.LongTensor, int]):         """         Computes the output l...

[View in documentation](modeling_unispeech.py_docs.md)

### `ModelOutput`

Occurrences: 2

Context: ...rt (     BaseModelOutput,     CausalLMOutput,     ModelOutput,     SequenceClassifierOutput,     Wav2Vec2BaseMo...

[View in documentation](modeling_unispeech.py_docs.md)

### `ModuleList`

Occurrences: 4

Context: ...er']"             )         self.conv_layers = nn.ModuleList(conv_layers)         self.gradient_checkpointing ...

[View in documentation](modeling_unispeech.py_docs.md)

### `Optional`

Occurrences: 44

Context: ...m dataclasses import dataclass from typing import Optional, Union  import numpy as np import torch import to...

[View in documentation](modeling_unispeech.py_docs.md)

### `PreTrainedModel`

Occurrences: 4

Context: ......modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...ut...

[View in documentation](modeling_unispeech.py_docs.md)

### `SequenceClassifierOutput`

Occurrences: 3

Context: ...lOutput,     CausalLMOutput,     ModelOutput,     SequenceClassifierOutput,     Wav2Vec2BaseModelOutput, ) from ...modeling_...

[View in documentation](modeling_unispeech.py_docs.md)

### `SpecAugment`

Occurrences: 6

Context: ... mask spans for a given shape. Used to implement [SpecAugment: A Simple Data Augmentation Method for     ASR](h...

[View in documentation](modeling_unispeech.py_docs.md)

### `TransformersKwargs`

Occurrences: 2

Context: ...ocessing_utils import Unpack from ...utils import TransformersKwargs, auto_docstring, logging from .configuration_unis...

[View in documentation](modeling_unispeech.py_docs.md)

### `UniSpeech`

Occurrences: 6

Context: ...    )   @auto_docstring(     custom_intro="""     UniSpeech Model with a vector-quantization module and ctc l...

[View in documentation](modeling_unispeech.py_docs.md)

### `UniSpeechAttention`

Occurrences: 3

Context: ...s()      return attn_output, attn_weights   class UniSpeechAttention(nn.Module):     """Multi-headed attention from 'A...

[View in documentation](modeling_unispeech.py_docs.md)

### `UniSpeechAttnAdapterLayer`

Occurrences: 2

Context: ...attentions=all_self_attentions,         )   class UniSpeechAttnAdapterLayer(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_unispeech.py_docs.md)

### `UniSpeechBaseModelOutput`

Occurrences: 3

Context: ...aug_mask_idxs, 1, -1)      return spec_aug_mask   UniSpeechBaseModelOutput = Wav2Vec2BaseModelOutput   @auto_docstring class...

[View in documentation](modeling_unispeech.py_docs.md)

### `UniSpeechConfig`

Occurrences: 5

Context: ...ing, logging from .configuration_unispeech import UniSpeechConfig   logger = logging.get_logger(__name__)   @datacl...

[View in documentation](modeling_unispeech.py_docs.md)

### `UniSpeechEncoder`

Occurrences: 2

Context: ...= (attn_weights,)          return outputs   class UniSpeechEncoder(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_unispeech.py_docs.md)

### `UniSpeechEncoderLayer`

Occurrences: 2

Context: ...dden_states)         return hidden_states   class UniSpeechEncoderLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_unispeech.py_docs.md)

### `UniSpeechEncoderLayerStableLayerNorm`

Occurrences: 2

Context: ...den_states)          return hidden_states   class UniSpeechEncoderLayerStableLayerNorm(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_unispeech.py_docs.md)

### `UniSpeechEncoderStableLayerNorm`

Occurrences: 2

Context: ...= (attn_weights,)          return outputs   class UniSpeechEncoderStableLayerNorm(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_unispeech.py_docs.md)

### `UniSpeechFeatureEncoder`

Occurrences: 2

Context: ...dden_states)         return hidden_states   class UniSpeechFeatureEncoder(nn.Module):     """Construct the features from ra...

[View in documentation](modeling_unispeech.py_docs.md)

### `UniSpeechFeatureProjection`

Occurrences: 3

Context: ...den_states)          return hidden_states   class UniSpeechFeatureProjection(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_unispeech.py_docs.md)

### `UniSpeechFeedForward`

Occurrences: 3

Context: ...   return attn_output, attn_weights, None   class UniSpeechFeedForward(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_unispeech.py_docs.md)

### `UniSpeechForCTC`

Occurrences: 4

Context: ...st Temporal Classification (CTC).     """ ) class UniSpeechForCTC(UniSpeechPreTrainedModel):     def __init__(self,...

[View in documentation](modeling_unispeech.py_docs.md)

### `UniSpeechForPreTraining`

Occurrences: 4

Context: ...le and ctc loss for pre-training.     """ ) class UniSpeechForPreTraining(UniSpeechPreTrainedModel):     def __init__(self,...

[View in documentation](modeling_unispeech.py_docs.md)

### `UniSpeechForPreTrainingOutput`

Occurrences: 4

Context: ...string(     custom_intro="""     Output type of [`UniSpeechForPreTrainingOutput`], with potential hidden states and attentions.  ...

[View in documentation](modeling_unispeech.py_docs.md)

### `UniSpeechForSequenceClassification`

Occurrences: 2

Context: ...like     SUPERB Keyword Spotting.     """ ) class UniSpeechForSequenceClassification(UniSpeechPreTrainedModel):     def __init__(self,...

[View in documentation](modeling_unispeech.py_docs.md)

### `UniSpeechGroupNormConvLayer`

Occurrences: 2

Context: ...dden_states)         return hidden_states   class UniSpeechGroupNormConvLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_unispeech.py_docs.md)

### `UniSpeechGumbelVectorQuantizer`

Occurrences: 3

Context: ...attentions=all_self_attentions,         )   class UniSpeechGumbelVectorQuantizer(nn.Module):     """     Vector quantization using...

[View in documentation](modeling_unispeech.py_docs.md)

### `UniSpeechLayerNormConvLayer`

Occurrences: 2

Context: ...dden_states)         return hidden_states   class UniSpeechLayerNormConvLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_unispeech.py_docs.md)

### `UniSpeechModel`

Occurrences: 5

Context: ...= Wav2Vec2BaseModelOutput   @auto_docstring class UniSpeechModel(UniSpeechPreTrainedModel):     def __init__(self,...

[View in documentation](modeling_unispeech.py_docs.md)

### `UniSpeechNoLayerNormConvLayer`

Occurrences: 2

Context: ...nspose(1, 2)         return hidden_states   class UniSpeechNoLayerNormConvLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_unispeech.py_docs.md)

### `UniSpeechPositionalConvEmbedding`

Occurrences: 4

Context: ..._pad_remove]         return hidden_states   class UniSpeechPositionalConvEmbedding(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_unispeech.py_docs.md)

### `UniSpeechPreTrainedModel`

Occurrences: 6

Context: ...n codevectors, perplexity   @auto_docstring class UniSpeechPreTrainedModel(PreTrainedModel):     config: UniSpeechConfig    ...

[View in documentation](modeling_unispeech.py_docs.md)

### `UniSpeechProcessor`

Occurrences: 1

Context: ... into a tensor of type `torch.FloatTensor`. See [`UniSpeechProcessor.__call__`] for details.         labels (`torch.Lo...

[View in documentation](modeling_unispeech.py_docs.md)

### `UniSpeechSamePadLayer`

Occurrences: 2

Context: ...Optional[tuple[torch.FloatTensor]] = None   class UniSpeechSamePadLayer(nn.Module):     def __init__(self, num_conv_pos_e...

[View in documentation](modeling_unispeech.py_docs.md)

### `Unpack`

Occurrences: 3

Context: ..., PreTrainedModel from ...processing_utils import Unpack from ...utils import TransformersKwargs, auto_doc...

[View in documentation](modeling_unispeech.py_docs.md)

### `ValueError`

Occurrences: 9

Context: ...rs)             ]         else:             raise ValueError(                 f"`config.feat_extract_norm` is ...

[View in documentation](modeling_unispeech.py_docs.md)

### `__init__`

Occurrences: 38

Context: ...  class UniSpeechSamePadLayer(nn.Module):     def __init__(self, num_conv_pos_embeddings):         super()._...

[View in documentation](modeling_unispeech.py_docs.md)

### `_compute_mask_indices`

Occurrences: 3

Context: ...([-1]).bool()         return attention_mask   def _compute_mask_indices(     shape: tuple[int, int],     mask_prob: float...

[View in documentation](modeling_unispeech.py_docs.md)

### `_compute_perplexity`

Occurrences: 3

Context: ...  self.temperature = 2      @staticmethod     def _compute_perplexity(probs):         marginal_probs = probs.mean(dim=0...

[View in documentation](modeling_unispeech.py_docs.md)

### `_conv_out_length`

Occurrences: 2

Context: ...the convolutional layers         """          def _conv_out_length(input_length, kernel_size, stride):             #...

[View in documentation](modeling_unispeech.py_docs.md)

### `_freeze_parameters`

Occurrences: 4

Context: ...False         self._requires_grad = True      def _freeze_parameters(self):         for param in self.parameters():   ...

[View in documentation](modeling_unispeech.py_docs.md)

### `_get_feat_extract_output_lengths`

Occurrences: 3

Context: ...   init.uniform_(module.bias, a=-k, b=k)      def _get_feat_extract_output_lengths(self, input_lengths: Union[torch.LongTensor, int]...

[View in documentation](modeling_unispeech.py_docs.md)

### `_get_feature_vector_attention_mask`

Occurrences: 3

Context: ...e, stride)          return input_lengths      def _get_feature_vector_attention_mask(self, feature_vector_length: int, attention_mask:...

[View in documentation](modeling_unispeech.py_docs.md)

### `_init_weights`

Occurrences: 1

Context: ...ts_flex_attn = True      @torch.no_grad()     def _init_weights(self, module):         """Initialize the weights"...

[View in documentation](modeling_unispeech.py_docs.md)

### `_mask_hidden_states`

Occurrences: 2

Context: ...inal processing         self.post_init()      def _mask_hidden_states(         self,         hidden_states: torch.Float...

[View in documentation](modeling_unispeech.py_docs.md)

### `act_fn`

Occurrences: 2

Context: ...ear(self.hidden_dim, self.input_dim)         self.act_fn = nn.ReLU()         self.linear_2 = nn.Linear(sel...

[View in documentation](modeling_unispeech.py_docs.md)

### `activation_dropout`

Occurrences: 1

Context: ...    self.intermediate_dropout = nn.Dropout(config.activation_dropout)          self.intermediate_dense = nn.Linear(con...

[View in documentation](modeling_unispeech.py_docs.md)

### `adapter_attn_dim`

Occurrences: 5

Context: ...uper().__init__()         self.input_dim = config.adapter_attn_dim         self.hidden_dim = config.hidden_size     ...

[View in documentation](modeling_unispeech.py_docs.md)

### `adapter_layer`

Occurrences: 4

Context: ...er_attn_dim", None) is not None:             self.adapter_layer = UniSpeechAttnAdapterLayer(config)         else:...

[View in documentation](modeling_unispeech.py_docs.md)

### `add_adapter`

Occurrences: 5

Context: ...    config.output_hidden_size if hasattr(config, "add_adapter") and config.add_adapter else config.hidden_size ...

[View in documentation](modeling_unispeech.py_docs.md)

### `all_hidden_states`

Occurrences: 14

Context: ...         return_dict: bool = True,     ):         all_hidden_states = () if output_hidden_states else None         al...

[View in documentation](modeling_unispeech.py_docs.md)

### `all_self_attentions`

Occurrences: 10

Context: ...es = () if output_hidden_states else None         all_self_attentions = () if output_attentions else None          if a...

[View in documentation](modeling_unispeech.py_docs.md)

### `apply_spec_augment`

Occurrences: 2

Context: ...apers/1904.08779).         """          # `config.apply_spec_augment` can set masking to False         if not getattr(...

[View in documentation](modeling_unispeech.py_docs.md)

### `attention_dropout`

Occurrences: 2

Context: ...g.num_attention_heads,             dropout=config.attention_dropout,             is_decoder=False,             config...

[View in documentation](modeling_unispeech.py_docs.md)

### `attention_interface`

Occurrences: 3

Context: ...s).view(*kv_input_shape).transpose(1, 2)          attention_interface: Callable = eager_attention_forward         if se...

[View in documentation](modeling_unispeech.py_docs.md)

### `attention_mask`

Occurrences: 74

Context: ...  key: torch.Tensor,     value: torch.Tensor,     attention_mask: Optional[torch.Tensor],     scaling: Optional[fl...

[View in documentation](modeling_unispeech.py_docs.md)

### `attn_output`

Occurrences: 10

Context: ...eights, p=dropout, training=module.training)      attn_output = torch.matmul(attn_weights, value)     attn_outp...

[View in documentation](modeling_unispeech.py_docs.md)

### `attn_residual`

Occurrences: 4

Context: ...tion_mask=None, output_attentions=False):         attn_residual = hidden_states         hidden_states, attn_weigh...

[View in documentation](modeling_unispeech.py_docs.md)

### `attn_weights`

Occurrences: 15

Context: ...y" and "key" to get the raw attention scores.     attn_weights = torch.matmul(query, key.transpose(2, 3)) * scal...

[View in documentation](modeling_unispeech.py_docs.md)

### `auto_docstring`

Occurrences: 11

Context: ...t Unpack from ...utils import TransformersKwargs, auto_docstring, logging from .configuration_unispeech import Uni...

[View in documentation](modeling_unispeech.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...PreTrainedModel):     config: UniSpeechConfig     base_model_prefix = "unispeech"     main_input_name = "input_values...

[View in documentation](modeling_unispeech.py_docs.md)

### `batch_size`

Occurrences: 25

Context: ... projected_states (`torch.FloatTensor` of shape `(batch_size, sequence_length, config.proj_codevector_dim)`): ...

[View in documentation](modeling_unispeech.py_docs.md)

### `broadcast_to`

Occurrences: 2

Context: ...dices to masked spans     spec_aug_mask_idxs = np.broadcast_to(         spec_aug_mask_idxs[:, :, None], (batch_s...

[View in documentation](modeling_unispeech.py_docs.md)

### `classifier_proj_size`

Occurrences: 2

Context: ....projector = nn.Linear(config.hidden_size, config.classifier_proj_size)         self.classifier = nn.Linear(config.class...

[View in documentation](modeling_unispeech.py_docs.md)

### `codevector_dim`

Occurrences: 5

Context: ...nfig.num_codevectors_per_group          if config.codevector_dim % self.num_groups != 0:             raise ValueEr...

[View in documentation](modeling_unispeech.py_docs.md)

### `codevector_idx`

Occurrences: 2

Context: ...ard codevector distribution (one hot)             codevector_idx = hidden_states.argmax(dim=-1)             codeve...

[View in documentation](modeling_unispeech.py_docs.md)

### `codevector_perplexity`

Occurrences: 7

Context: ...         target vectors for contrastive loss.     codevector_perplexity (`torch.FloatTensor` of shape `(1,)`):         Th...

[View in documentation](modeling_unispeech.py_docs.md)

### `codevector_probs`

Occurrences: 8

Context: ...s via gumbel in differentiateable way             codevector_probs = nn.functional.gumbel_softmax(                 h...

[View in documentation](modeling_unispeech.py_docs.md)

### `codevector_soft_dist`

Occurrences: 2

Context: ...es)              # compute perplexity             codevector_soft_dist = torch.softmax(                 hidden_states.vi...

[View in documentation](modeling_unispeech.py_docs.md)

### `codevectors_per_group`

Occurrences: 2

Context: ...      # use probs to retrieve codevectors         codevectors_per_group = codevector_probs.unsqueeze(-1) * self.codevecto...

[View in documentation](modeling_unispeech.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ... limitations under the License.  import math from collections.abc import Callable from dataclasses import dataclass...

[View in documentation](modeling_unispeech.py_docs.md)

### `compute_contrastive_logits`

Occurrences: 1

Context: ...r._freeze_parameters()      @staticmethod     def compute_contrastive_logits(         target_features: torch.FloatTensor,     ...

[View in documentation](modeling_unispeech.py_docs.md)

### `compute_num_masked_span`

Occurrences: 3

Context: ...g     epsilon = np.random.rand(1).item()      def compute_num_masked_span(input_length):         """Given input length, com...

[View in documentation](modeling_unispeech.py_docs.md)

### `configuration_unispeech`

Occurrences: 1

Context: ...TransformersKwargs, auto_docstring, logging from .configuration_unispeech import UniSpeechConfig   logger = logging.get_log...

[View in documentation](modeling_unispeech.py_docs.md)

### `conv_bias`

Occurrences: 3

Context: ...ig.conv_stride[layer_id],             bias=config.conv_bias,         )         self.activation = ACT2FN[confi...

[View in documentation](modeling_unispeech.py_docs.md)

### `conv_dim`

Occurrences: 9

Context: ...er().__init__()         self.in_conv_dim = config.conv_dim[layer_id - 1] if layer_id > 0 else 1         self...

[View in documentation](modeling_unispeech.py_docs.md)

### `conv_kernel`

Occurrences: 4

Context: ...self.out_conv_dim,             kernel_size=config.conv_kernel[layer_id],             stride=config.conv_stride[...

[View in documentation](modeling_unispeech.py_docs.md)

### `conv_layer`

Occurrences: 2

Context: ...  hidden_states.requires_grad = True          for conv_layer in self.conv_layers:             hidden_states = ...

[View in documentation](modeling_unispeech.py_docs.md)

### `conv_layers`

Occurrences: 5

Context: ... config.feat_extract_norm == "group":             conv_layers = [UniSpeechGroupNormConvLayer(config, layer_id=0...

[View in documentation](modeling_unispeech.py_docs.md)

### `conv_stride`

Occurrences: 4

Context: ....conv_kernel[layer_id],             stride=config.conv_stride[layer_id],             bias=config.conv_bias,    ...

[View in documentation](modeling_unispeech.py_docs.md)

### `cosine_similarity`

Occurrences: 1

Context: ...egative_features], dim=0)          logits = torch.cosine_similarity(predicted_features.float(), target_features.float...

[View in documentation](modeling_unispeech.py_docs.md)

### `create_bidirectional_mask`

Occurrences: 3

Context: ..._fsdp_managed_module from ...masking_utils import create_bidirectional_mask from ...modeling_flash_attention_utils import Fla...

[View in documentation](modeling_unispeech.py_docs.md)

### `ctc_loss`

Occurrences: 2

Context: ... labels.masked_select(labels_mask)              # ctc_loss doesn't support fp16             log_probs = nn.f...

[View in documentation](modeling_unispeech.py_docs.md)

### `ctc_loss_reduction`

Occurrences: 1

Context: ...ken_id,                     reduction=self.config.ctc_loss_reduction,                     zero_infinity=self.config.ct...

[View in documentation](modeling_unispeech.py_docs.md)

### `ctc_proj`

Occurrences: 2

Context: ...codevector_dim, config.hidden_size)          self.ctc_proj = nn.Linear(config.hidden_size, config.num_ctc_cl...

[View in documentation](modeling_unispeech.py_docs.md)

### `ctc_zero_infinity`

Occurrences: 1

Context: ...on,                     zero_infinity=self.config.ctc_zero_infinity,                 )          if not return_dict:  ...

[View in documentation](modeling_unispeech.py_docs.md)

### `current_states`

Occurrences: 3

Context: ...es).view(*q_input_shape).transpose(1, 2)          current_states = key_value_states if is_cross_attention else hid...

[View in documentation](modeling_unispeech.py_docs.md)

### `custom_intro`

Occurrences: 4

Context: ...ogger(__name__)   @dataclass @auto_docstring(     custom_intro="""     Output type of [`UniSpeechForPreTrainingO...

[View in documentation](modeling_unispeech.py_docs.md)

### `dataclass`

Occurrences: 2

Context: ...tions.abc import Callable from dataclasses import dataclass from typing import Optional, Union  import numpy ...

[View in documentation](modeling_unispeech.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...rt math from collections.abc import Callable from dataclasses import dataclass from typing import Optional, Uni...

[View in documentation](modeling_unispeech.py_docs.md)

### `deepspeed`

Occurrences: 7

Context: ......activations import ACT2FN from ...integrations.deepspeed import is_deepspeed_zero3_enabled from ...integra...

[View in documentation](modeling_unispeech.py_docs.md)

### `do_stable_layer_norm`

Occurrences: 1

Context: ...onfig.hidden_size).uniform_())          if config.do_stable_layer_norm:             self.encoder = UniSpeechEncoderStabl...

[View in documentation](modeling_unispeech.py_docs.md)

### `dropout_features`

Occurrences: 2

Context: ...f.unispeech = UniSpeechModel(config)         self.dropout_features = nn.Dropout(config.feat_quantizer_dropout)      ...

[View in documentation](modeling_unispeech.py_docs.md)

### `dropout_probability`

Occurrences: 4

Context: ...co/papers/1909.11556 for description)             dropout_probability = torch.rand([])              skip_the_layer = se...

[View in documentation](modeling_unispeech.py_docs.md)

### `dummy_mask_idx`

Occurrences: 3

Context: ...n which we can use as a dummy mask id             dummy_mask_idx = sequence_length - 1         else:             d...

[View in documentation](modeling_unispeech.py_docs.md)

### `eager_attention_forward`

Occurrences: 2

Context: ...   return hidden_states, norm_hidden_states   def eager_attention_forward(     module: nn.Module,     query: torch.Tensor, ...

[View in documentation](modeling_unispeech.py_docs.md)

### `elementwise_affine`

Occurrences: 1

Context: ...self.layer_norm = nn.LayerNorm(self.out_conv_dim, elementwise_affine=True)         self.activation = ACT2FN[config.fea...

[View in documentation](modeling_unispeech.py_docs.md)

### `embed_dim`

Occurrences: 18

Context: ...paper"""      def __init__(         self,         embed_dim: int,         num_heads: int,         dropout: fl...

[View in documentation](modeling_unispeech.py_docs.md)

### `encoder_outputs`

Occurrences: 5

Context: ... attention_mask=attention_mask         )          encoder_outputs = self.encoder(             hidden_states,       ...

[View in documentation](modeling_unispeech.py_docs.md)

### `expand_attention_mask`

Occurrences: 4

Context: ...   # make sure padded tokens output 0             expand_attention_mask = attention_mask.unsqueeze(-1).repeat(1, 1, hidde...

[View in documentation](modeling_unispeech.py_docs.md)

### `expand_padding_mask`

Occurrences: 2

Context: ...dden_states.shape[1], attention_mask)             expand_padding_mask = padding_mask.unsqueeze(-1).repeat(1, 1, hidden_...

[View in documentation](modeling_unispeech.py_docs.md)

### `extract_features`

Occurrences: 11

Context: ...ot None else self.config.use_return_dict          extract_features = self.feature_extractor(input_values)         ex...

[View in documentation](modeling_unispeech.py_docs.md)

### `feat_extract_activation`

Occurrences: 4

Context: ...beddings)         self.activation = ACT2FN[config.feat_extract_activation]      def forward(self, hidden_states):         h...

[View in documentation](modeling_unispeech.py_docs.md)

### `feat_extract_norm`

Occurrences: 4

Context: ...g):         super().__init__()          if config.feat_extract_norm == "group":             conv_layers = [UniSpeechG...

[View in documentation](modeling_unispeech.py_docs.md)

### `feat_proj_dropout`

Occurrences: 1

Context: ...en_size)         self.dropout = nn.Dropout(config.feat_proj_dropout)      def forward(self, hidden_states):         #...

[View in documentation](modeling_unispeech.py_docs.md)

### `feat_quantizer_dropout`

Occurrences: 1

Context: ...        self.dropout_features = nn.Dropout(config.feat_quantizer_dropout)          self.quantizer = UniSpeechGumbelVectorQ...

[View in documentation](modeling_unispeech.py_docs.md)

### `feature_extractor`

Occurrences: 6

Context: ...config)         self.config = config         self.feature_extractor = UniSpeechFeatureEncoder(config)         self.fe...

[View in documentation](modeling_unispeech.py_docs.md)

### `feature_projection`

Occurrences: 2

Context: ...or = UniSpeechFeatureEncoder(config)         self.feature_projection = UniSpeechFeatureProjection(config)          if ...

[View in documentation](modeling_unispeech.py_docs.md)

### `feature_vector_length`

Occurrences: 2

Context: ...     def _get_feature_vector_attention_mask(self, feature_vector_length: int, attention_mask: torch.LongTensor):         ...

[View in documentation](modeling_unispeech.py_docs.md)

### `feed_forward`

Occurrences: 4

Context: ...den_size, eps=config.layer_norm_eps)         self.feed_forward = UniSpeechFeedForward(config)         self.final...

[View in documentation](modeling_unispeech.py_docs.md)

### `final_dropout`

Occurrences: 2

Context: ...classes)         self.dropout = nn.Dropout(config.final_dropout)          # Initialize weights and apply final pr...

[View in documentation](modeling_unispeech.py_docs.md)

### `final_layer_norm`

Occurrences: 4

Context: ...rward = UniSpeechFeedForward(config)         self.final_layer_norm = nn.LayerNorm(config.hidden_size, eps=config.lay...

[View in documentation](modeling_unispeech.py_docs.md)

### `flattened_targets`

Occurrences: 2

Context: ... target_lengths = labels_mask.sum(-1)             flattened_targets = labels.masked_select(labels_mask)              ...

[View in documentation](modeling_unispeech.py_docs.md)

### `force_load`

Occurrences: 1

Context: ... None:             self.load_adapter(target_lang, force_load=True)      def freeze_feature_encoder(self):     ...

[View in documentation](modeling_unispeech.py_docs.md)

### `forward`

Occurrences: 19

Context: ... num_conv_pos_embeddings % 2 == 0 else 0      def forward(self, hidden_states):         if self.num_pad_rem...

[View in documentation](modeling_unispeech.py_docs.md)

### `freeze_base_model`

Occurrences: 2

Context: ...h.feature_extractor._freeze_parameters()      def freeze_base_model(self):         """         Calling this function ...

[View in documentation](modeling_unispeech.py_docs.md)

### `freeze_feature_encoder`

Occurrences: 3

Context: ...self.quantizer.temperature = temperature      def freeze_feature_encoder(self):         """         Calling this function ...

[View in documentation](modeling_unispeech.py_docs.md)

### `from`

Occurrences: 23

Context: ...#           This file was automatically generated from src/transformers/models/unispeech/modular_unispee...

[View in documentation](modeling_unispeech.py_docs.md)

### `from_pretrained`

Occurrences: 4

Context: ...     >>> feature_extractor = AutoFeatureExtractor.from_pretrained("microsoft/unispeech-large-1500h-cv")         >>>...

[View in documentation](modeling_unispeech.py_docs.md)

### `generate_utils`

Occurrences: 1

Context: ...   # XXX: could optimize this like synced_gpus in generate_utils but not sure if it's worth the code complication ...

[View in documentation](modeling_unispeech.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...ispeech import UniSpeechConfig   logger = logging.get_logger(__name__)   @dataclass @auto_docstring(     custo...

[View in documentation](modeling_unispeech.py_docs.md)

### `gradient_checkpointing`

Occurrences: 4

Context: ..._layers = nn.ModuleList(conv_layers)         self.gradient_checkpointing = False         self._requires_grad = True      d...

[View in documentation](modeling_unispeech.py_docs.md)

### `gumbel_softmax`

Occurrences: 1

Context: ... way             codevector_probs = nn.functional.gumbel_softmax(                 hidden_states.float(), tau=self....

[View in documentation](modeling_unispeech.py_docs.md)

### `head_dim`

Occurrences: 5

Context: ...heads         self.dropout = dropout         self.head_dim = embed_dim // num_heads         self.config = co...

[View in documentation](modeling_unispeech.py_docs.md)

### `hidden_act`

Occurrences: 3

Context: ...g.intermediate_size)         if isinstance(config.hidden_act, str):             self.intermediate_act_fn = ACT...

[View in documentation](modeling_unispeech.py_docs.md)

### `hidden_dim`

Occurrences: 4

Context: ....input_dim = config.adapter_attn_dim         self.hidden_dim = config.hidden_size          self.norm = nn.Laye...

[View in documentation](modeling_unispeech.py_docs.md)

### `hidden_dropout`

Occurrences: 5

Context: ...)         self.output_dropout = nn.Dropout(config.hidden_dropout)      def forward(self, hidden_states):         h...

[View in documentation](modeling_unispeech.py_docs.md)

### `hidden_size`

Occurrences: 22

Context: ...        self.conv = nn.Conv1d(             config.hidden_size,             config.hidden_size,             kern...

[View in documentation](modeling_unispeech.py_docs.md)

### `hidden_states`

Occurrences: 205

Context: ...erplexity: Optional[torch.FloatTensor] = None     hidden_states: Optional[tuple[torch.FloatTensor]] = None     at...

[View in documentation](modeling_unispeech.py_docs.md)

### `https`

Occurrences: 7

Context: ...s (L_d) as stated in the [official         paper](https://huggingface.co/papers/2006.11477).     projecte...

[View in documentation](modeling_unispeech.py_docs.md)

### `in_channels`

Occurrences: 2

Context: ...qrt(1 / (module.conv.kernel_size[0] * module.conv.in_channels)),             )             init.constant_(modul...

[View in documentation](modeling_unispeech.py_docs.md)

### `in_conv_dim`

Occurrences: 6

Context: ...er_id=0):         super().__init__()         self.in_conv_dim = config.conv_dim[layer_id - 1] if layer_id > 0 e...

[View in documentation](modeling_unispeech.py_docs.md)

### `in_features`

Occurrences: 1

Context: ...:             k = math.sqrt(1 / module.projection.in_features)             init.uniform_(module.projection.weig...

[View in documentation](modeling_unispeech.py_docs.md)

### `initialization`

Occurrences: 1

Context: ...torch.nn import CrossEntropyLoss  from ... import initialization as init from ...activations import ACT2FN from .....

[View in documentation](modeling_unispeech.py_docs.md)

### `initializer_range`

Occurrences: 1

Context: ....normal_(module.weight, mean=0.0, std=self.config.initializer_range)              if module.bias is not None:        ...

[View in documentation](modeling_unispeech.py_docs.md)

### `input_dim`

Occurrences: 3

Context: ...      """         super().__init__()         self.input_dim = config.adapter_attn_dim         self.hidden_dim...

[View in documentation](modeling_unispeech.py_docs.md)

### `input_embeds`

Occurrences: 2

Context: ...mask(             config=self.config,             input_embeds=hidden_states,             attention_mask=attenti...

[View in documentation](modeling_unispeech.py_docs.md)

### `input_length`

Occurrences: 11

Context: ... layers         """          def _conv_out_length(input_length, kernel_size, stride):             # 1D convoluti...

[View in documentation](modeling_unispeech.py_docs.md)

### `input_lengths`

Occurrences: 9

Context: ...)      def _get_feat_extract_output_lengths(self, input_lengths: Union[torch.LongTensor, int]):         """      ...

[View in documentation](modeling_unispeech.py_docs.md)

### `input_modalities`

Occurrences: 1

Context: ...ispeech"     main_input_name = "input_values"     input_modalities = "audio"     supports_gradient_checkpointing = T...

[View in documentation](modeling_unispeech.py_docs.md)

### `input_values`

Occurrences: 14

Context: ...elf._requires_grad = False      def forward(self, input_values):         hidden_states = input_values[:, None]  ...

[View in documentation](modeling_unispeech.py_docs.md)

### `intermediate_act_fn`

Occurrences: 3

Context: ...nstance(config.hidden_act, str):             self.intermediate_act_fn = ACT2FN[config.hidden_act]         else:        ...

[View in documentation](modeling_unispeech.py_docs.md)

### `intermediate_dense`

Occurrences: 2

Context: ....Dropout(config.activation_dropout)          self.intermediate_dense = nn.Linear(config.hidden_size, config.intermedia...

[View in documentation](modeling_unispeech.py_docs.md)

### `intermediate_dropout`

Occurrences: 2

Context: ... config):         super().__init__()         self.intermediate_dropout = nn.Dropout(config.activation_dropout)          ...

[View in documentation](modeling_unispeech.py_docs.md)

### `intermediate_size`

Occurrences: 2

Context: ...iate_dense = nn.Linear(config.hidden_size, config.intermediate_size)         if isinstance(config.hidden_act, str):  ...

[View in documentation](modeling_unispeech.py_docs.md)

### `is_causal`

Occurrences: 3

Context: ... bool = False,         bias: bool = True,         is_causal: bool = False,         config: Optional[UniSpeech...

[View in documentation](modeling_unispeech.py_docs.md)

### `is_cross_attention`

Occurrences: 3

Context: ...attention layer         # for the decoder         is_cross_attention = key_value_states is not None          # determi...

[View in documentation](modeling_unispeech.py_docs.md)

### `is_decoder`

Occurrences: 5

Context: ...heads: int,         dropout: float = 0.0,         is_decoder: bool = False,         bias: bool = True,        ...

[View in documentation](modeling_unispeech.py_docs.md)

### `is_deepspeed_zero3_enabled`

Occurrences: 4

Context: ...port ACT2FN from ...integrations.deepspeed import is_deepspeed_zero3_enabled from ...integrations.fsdp import is_fsdp_managed_...

[View in documentation](modeling_unispeech.py_docs.md)

### `is_fsdp_managed_module`

Occurrences: 3

Context: ...ed_zero3_enabled from ...integrations.fsdp import is_fsdp_managed_module from ...masking_utils import create_bidirectional...

[View in documentation](modeling_unispeech.py_docs.md)

### `k_proj`

Occurrences: 2

Context: ...         self.is_causal = is_causal          self.k_proj = nn.Linear(embed_dim, embed_dim, bias=bias)     ...

[View in documentation](modeling_unispeech.py_docs.md)

### `kaiming_normal_`

Occurrences: 1

Context: ...f isinstance(module, nn.Conv1d):             init.kaiming_normal_(module.weight)              if module.bias is not...

[View in documentation](modeling_unispeech.py_docs.md)

### `kernel_size`

Occurrences: 10

Context: ...size,             config.hidden_size,             kernel_size=config.num_conv_pos_embeddings,             paddi...

[View in documentation](modeling_unispeech.py_docs.md)

### `key_states`

Occurrences: 2

Context: ... if is_cross_attention else hidden_states         key_states = self.k_proj(current_states).view(*kv_input_shap...

[View in documentation](modeling_unispeech.py_docs.md)

### `key_value_states`

Occurrences: 5

Context: ...elf,         hidden_states: torch.Tensor,         key_value_states: Optional[torch.Tensor] = None,         attention...

[View in documentation](modeling_unispeech.py_docs.md)

### `kv_input_shape`

Occurrences: 3

Context: ...shape = (bsz, tgt_len, -1, self.head_dim)         kv_input_shape = (bsz, src_len, -1, self.head_dim)          # ge...

[View in documentation](modeling_unispeech.py_docs.md)

### `labels_mask`

Occurrences: 3

Context: ...         # when not being attended to             labels_mask = labels >= 0             target_lengths = labels...

[View in documentation](modeling_unispeech.py_docs.md)

### `last_hidden_state`

Occurrences: 3

Context: ...None)         return BaseModelOutput(             last_hidden_state=hidden_states,             hidden_states=all_hidd...

[View in documentation](modeling_unispeech.py_docs.md)

### `layer_id`

Occurrences: 21

Context: ...eckpointingLayer):     def __init__(self, config, layer_id=0):         super().__init__()         self.in_co...

[View in documentation](modeling_unispeech.py_docs.md)

### `layer_norm`

Occurrences: 14

Context: ...    bias=config.conv_bias,         )         self.layer_norm = nn.LayerNorm(self.out_conv_dim, elementwise_aff...

[View in documentation](modeling_unispeech.py_docs.md)

### `layer_norm_eps`

Occurrences: 7

Context: ...rm = nn.LayerNorm(config.conv_dim[-1], eps=config.layer_norm_eps)         self.projection = nn.Linear(config.conv_...

[View in documentation](modeling_unispeech.py_docs.md)

### `layer_outputs`

Occurrences: 8

Context: ...d zero3 all gpus must run in sync                 layer_outputs = layer(                     hidden_states, atten...

[View in documentation](modeling_unispeech.py_docs.md)

### `layer_weights`

Occurrences: 2

Context: ...f config.use_weighted_layer_sum:             self.layer_weights = nn.Parameter(torch.ones(num_layers) / num_layer...

[View in documentation](modeling_unispeech.py_docs.md)

### `lm_head`

Occurrences: 2

Context: ...er else config.hidden_size         )         self.lm_head = nn.Linear(output_hidden_size, config.vocab_size...

[View in documentation](modeling_unispeech.py_docs.md)

### `load_adapter`

Occurrences: 1

Context: ...   elif target_lang is not None:             self.load_adapter(target_lang, force_load=True)      def freeze_fea...

[View in documentation](modeling_unispeech.py_docs.md)

### `log_probs`

Occurrences: 2

Context: ...      # ctc_loss doesn't support fp16             log_probs = nn.functional.log_softmax(logits, dim=-1, dtype...

[View in documentation](modeling_unispeech.py_docs.md)

### `log_softmax`

Occurrences: 1

Context: ...upport fp16             log_probs = nn.functional.log_softmax(logits, dim=-1, dtype=torch.float32).transpose(0,...

[View in documentation](modeling_unispeech.py_docs.md)

### `loss_fct`

Occurrences: 2

Context: ...= None         if labels is not None:             loss_fct = CrossEntropyLoss()             loss = loss_fct(...

[View in documentation](modeling_unispeech.py_docs.md)

### `main_input_name`

Occurrences: 1

Context: ...echConfig     base_model_prefix = "unispeech"     main_input_name = "input_values"     input_modalities = "audio"  ...

[View in documentation](modeling_unispeech.py_docs.md)

### `marginal_probs`

Occurrences: 3

Context: ...ethod     def _compute_perplexity(probs):         marginal_probs = probs.mean(dim=0)         perplexity = torch.ex...

[View in documentation](modeling_unispeech.py_docs.md)

### `mask_feature_indices`

Occurrences: 6

Context: ... apply SpecAugment along feature axis             mask_feature_indices = _compute_mask_indices(                 (batch_s...

[View in documentation](modeling_unispeech.py_docs.md)

### `mask_feature_length`

Occurrences: 1

Context: ...ure_prob,                 mask_length=self.config.mask_feature_length,                 min_masks=self.config.mask_featu...

[View in documentation](modeling_unispeech.py_docs.md)

### `mask_feature_min_masks`

Occurrences: 1

Context: ...ure_length,                 min_masks=self.config.mask_feature_min_masks,             )             mask_feature_indices =...

[View in documentation](modeling_unispeech.py_docs.md)

### `mask_feature_prob`

Occurrences: 3

Context: ...         if config.mask_time_prob > 0.0 or config.mask_feature_prob > 0.0:             self.masked_spec_embed = nn.Pa...

[View in documentation](modeling_unispeech.py_docs.md)

### `mask_length`

Occurrences: 24

Context: ...shape: tuple[int, int],     mask_prob: float,     mask_length: int,     attention_mask: Optional[torch.LongTens...

[View in documentation](modeling_unispeech.py_docs.md)

### `mask_prob`

Occurrences: 7

Context: ...ute_mask_indices(     shape: tuple[int, int],     mask_prob: float,     mask_length: int,     attention_mask:...

[View in documentation](modeling_unispeech.py_docs.md)

### `mask_time_indices`

Occurrences: 12

Context: ...        hidden_states: torch.FloatTensor,         mask_time_indices: Optional[torch.FloatTensor] = None,         atte...

[View in documentation](modeling_unispeech.py_docs.md)

### `mask_time_length`

Occurrences: 1

Context: ...ime_prob,                 mask_length=self.config.mask_time_length,                 attention_mask=attention_mask,  ...

[View in documentation](modeling_unispeech.py_docs.md)

### `mask_time_min_masks`

Occurrences: 1

Context: ...ntion_mask,                 min_masks=self.config.mask_time_min_masks,             )             mask_time_indices = to...

[View in documentation](modeling_unispeech.py_docs.md)

### `mask_time_prob`

Occurrences: 3

Context: ...peechFeatureProjection(config)          if config.mask_time_prob > 0.0 or config.mask_feature_prob > 0.0:         ...

[View in documentation](modeling_unispeech.py_docs.md)

### `masked_fill`

Occurrences: 2

Context: ...squeeze(-1)         logits = transformer_features.masked_fill(sampled_replace_matrix, 0.0) + (             quan...

[View in documentation](modeling_unispeech.py_docs.md)

### `masked_select`

Occurrences: 1

Context: ...sk.sum(-1)             flattened_targets = labels.masked_select(labels_mask)              # ctc_loss doesn't supp...

[View in documentation](modeling_unispeech.py_docs.md)

### `masked_spec_embed`

Occurrences: 3

Context: ... config.mask_feature_prob > 0.0:             self.masked_spec_embed = nn.Parameter(torch.Tensor(config.hidden_size).u...

[View in documentation](modeling_unispeech.py_docs.md)

### `masking_utils`

Occurrences: 1

Context: ...ations.fsdp import is_fsdp_managed_module from ...masking_utils import create_bidirectional_mask from ...modeling...

[View in documentation](modeling_unispeech.py_docs.md)

### `math`

Occurrences: 4

Context: ...ions and # limitations under the License.  import math from collections.abc import Callable from datacla...

[View in documentation](modeling_unispeech.py_docs.md)

### `max_num_masked_span`

Occurrences: 7

Context: ...th), dtype=bool)     spec_aug_mask_idxs = []      max_num_masked_span = compute_num_masked_span(sequence_length)      i...

[View in documentation](modeling_unispeech.py_docs.md)

### `min_masks`

Occurrences: 5

Context: ...tion_mask: Optional[torch.LongTensor] = None,     min_masks: int = 0, ) -> np.ndarray:     """     Computes r...

[View in documentation](modeling_unispeech.py_docs.md)

### `missing_keys`

Occurrences: 1

Context: ...      self.post_init()      def tie_weights(self, missing_keys=None):         """         This method overwrites...

[View in documentation](modeling_unispeech.py_docs.md)

### `modeling_flash_attention_utils`

Occurrences: 1

Context: ...ng_utils import create_bidirectional_mask from ...modeling_flash_attention_utils import FlashAttentionKwargs from ...modeling_laye...

[View in documentation](modeling_unispeech.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...tention_utils import FlashAttentionKwargs from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modeling_unispeech.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import (     BaseModelOutput,     CausalLMOutput,...

[View in documentation](modeling_unispeech.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...ierOutput,     Wav2Vec2BaseModelOutput, ) from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel f...

[View in documentation](modeling_unispeech.py_docs.md)

### `modifier_rank`

Occurrences: 1

Context: ...epspeed.zero.GatheredParameters(self.conv.weight, modifier_rank=0):                 self.conv = weight_norm(self....

[View in documentation](modeling_unispeech.py_docs.md)

### `modular_unispeech`

Occurrences: 2

Context: ... generated from src/transformers/models/unispeech/modular_unispeech.py. #               Do NOT edit this file manuall...

[View in documentation](modeling_unispeech.py_docs.md)

### `negative_features`

Occurrences: 3

Context: ...      target_features: torch.FloatTensor,         negative_features: torch.FloatTensor,         predicted_features: t...

[View in documentation](modeling_unispeech.py_docs.md)

### `new_zeros`

Occurrences: 1

Context: ...=-1)             codevector_probs = hidden_states.new_zeros(*hidden_states.shape).scatter_(                 -...

[View in documentation](modeling_unispeech.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...= True     _supports_flex_attn = True      @torch.no_grad()     def _init_weights(self, module):         ""...

[View in documentation](modeling_unispeech.py_docs.md)

### `non_padded_lengths`

Occurrences: 2

Context: ... able to run         # on inference mode.         non_padded_lengths = attention_mask.cumsum(dim=-1)[:, -1]         ou...

[View in documentation](modeling_unispeech.py_docs.md)

### `norm_hidden_states`

Occurrences: 3

Context: ...hidden states are needed for quantization         norm_hidden_states = self.layer_norm(hidden_states)         hidden_s...

[View in documentation](modeling_unispeech.py_docs.md)

### `norm_weights`

Occurrences: 2

Context: ...s = torch.stack(hidden_states, dim=1)             norm_weights = nn.functional.softmax(self.layer_weights, dim=-...

[View in documentation](modeling_unispeech.py_docs.md)

### `num_attention_heads`

Occurrences: 2

Context: ...=config.hidden_size,             num_heads=config.num_attention_heads,             dropout=config.attention_dropout,   ...

[View in documentation](modeling_unispeech.py_docs.md)

### `num_channels`

Occurrences: 1

Context: ...norm = nn.GroupNorm(num_groups=self.out_conv_dim, num_channels=self.out_conv_dim, affine=True)      def forward(...

[View in documentation](modeling_unispeech.py_docs.md)

### `num_codevector_groups`

Occurrences: 2

Context: ...per().__init__()         self.num_groups = config.num_codevector_groups         self.num_vars = config.num_codevectors_pe...

[View in documentation](modeling_unispeech.py_docs.md)

### `num_codevectors_per_group`

Occurrences: 1

Context: ..._codevector_groups         self.num_vars = config.num_codevectors_per_group          if config.codevector_dim % self.num_grou...

[View in documentation](modeling_unispeech.py_docs.md)

### `num_conv_pos_embedding_groups`

Occurrences: 1

Context: ...nv_pos_embeddings // 2,             groups=config.num_conv_pos_embedding_groups,         )          weight_norm = nn.utils.weight...

[View in documentation](modeling_unispeech.py_docs.md)

### `num_conv_pos_embeddings`

Occurrences: 5

Context: ...chSamePadLayer(nn.Module):     def __init__(self, num_conv_pos_embeddings):         super().__init__()         self.num_pad...

[View in documentation](modeling_unispeech.py_docs.md)

### `num_ctc_classes`

Occurrences: 1

Context: ...f.ctc_proj = nn.Linear(config.hidden_size, config.num_ctc_classes)         self.dropout = nn.Dropout(config.final_d...

[View in documentation](modeling_unispeech.py_docs.md)

### `num_feat_extract_layers`

Occurrences: 2

Context: ...r_id=i + 1)                 for i in range(config.num_feat_extract_layers - 1)             ]         elif config.feat_extra...

[View in documentation](modeling_unispeech.py_docs.md)

### `num_groups`

Occurrences: 11

Context: ...tivation]          self.layer_norm = nn.GroupNorm(num_groups=self.out_conv_dim, num_channels=self.out_conv_dim...

[View in documentation](modeling_unispeech.py_docs.md)

### `num_heads`

Occurrences: 10

Context: ...__(         self,         embed_dim: int,         num_heads: int,         dropout: float = 0.0,         is_de...

[View in documentation](modeling_unispeech.py_docs.md)

### `num_hidden_layers`

Occurrences: 3

Context: ...iSpeechEncoderLayer(config) for _ in range(config.num_hidden_layers)])         self.gradient_checkpointing = False   ...

[View in documentation](modeling_unispeech.py_docs.md)

### `num_labels`

Occurrences: 5

Context: ...r = nn.Linear(config.classifier_proj_size, config.num_labels)          # Initialize weights and apply final pr...

[View in documentation](modeling_unispeech.py_docs.md)

### `num_layers`

Occurrences: 3

Context: ...  self.unispeech = UniSpeechModel(config)         num_layers = config.num_hidden_layers + 1  # transformer lay...

[View in documentation](modeling_unispeech.py_docs.md)

### `num_masked`

Occurrences: 1

Context: ...quence_length // mask_length          # make sure num_masked span is also <= input_length - (mask_length - 1) ...

[View in documentation](modeling_unispeech.py_docs.md)

### `num_masked_span`

Occurrences: 11

Context: ...ompute how many spans should be masked"""         num_masked_span = int(mask_prob * input_length / mask_length + ep...

[View in documentation](modeling_unispeech.py_docs.md)

### `num_pad_remove`

Occurrences: 3

Context: ...eddings):         super().__init__()         self.num_pad_remove = 1 if num_conv_pos_embeddings % 2 == 0 else 0   ...

[View in documentation](modeling_unispeech.py_docs.md)

### `num_vars`

Occurrences: 4

Context: ...roups = config.num_codevector_groups         self.num_vars = config.num_codevectors_per_group          if co...

[View in documentation](modeling_unispeech.py_docs.md)

### `numpy`

Occurrences: 2

Context: ...aclass from typing import Optional, Union  import numpy as np import torch import torch.nn as nn from tor...

[View in documentation](modeling_unispeech.py_docs.md)

### `ones_like`

Occurrences: 1

Context: ...ion_mask if attention_mask is not None else torch.ones_like(input_values, dtype=torch.long)             )    ...

[View in documentation](modeling_unispeech.py_docs.md)

### `out_conv_dim`

Occurrences: 9

Context: ...layer_id - 1] if layer_id > 0 else 1         self.out_conv_dim = config.conv_dim[layer_id]          self.conv = ...

[View in documentation](modeling_unispeech.py_docs.md)

### `out_proj`

Occurrences: 2

Context: ...ear(embed_dim, embed_dim, bias=bias)         self.out_proj = nn.Linear(embed_dim, embed_dim, bias=bias)     ...

[View in documentation](modeling_unispeech.py_docs.md)

### `output_attentions`

Occurrences: 37

Context: ...tion_mask: Optional[torch.Tensor] = None,         output_attentions: Optional[bool] = False,         # TODO: we need ...

[View in documentation](modeling_unispeech.py_docs.md)

### `output_dense`

Occurrences: 2

Context: ...rmediate_act_fn = config.hidden_act          self.output_dense = nn.Linear(config.intermediate_size, config.hidd...

[View in documentation](modeling_unispeech.py_docs.md)

### `output_dropout`

Occurrences: 2

Context: ...termediate_size, config.hidden_size)         self.output_dropout = nn.Dropout(config.hidden_dropout)      def forw...

[View in documentation](modeling_unispeech.py_docs.md)

### `output_hidden_size`

Occurrences: 3

Context: ...our model's configuration."             )         output_hidden_size = (             config.output_hidden_size if hasa...

[View in documentation](modeling_unispeech.py_docs.md)

### `output_hidden_states`

Occurrences: 26

Context: ...         output_attentions: bool = False,         output_hidden_states: bool = False,         return_dict: bool = True, ...

[View in documentation](modeling_unispeech.py_docs.md)

### `output_lengths`

Occurrences: 2

Context: ...hs = attention_mask.cumsum(dim=-1)[:, -1]         output_lengths = self._get_feat_extract_output_lengths(non_padde...

[View in documentation](modeling_unispeech.py_docs.md)

### `pad_token_id`

Occurrences: 1

Context: ...et_lengths,                     blank=self.config.pad_token_id,                     reduction=self.config.ctc_lo...

[View in documentation](modeling_unispeech.py_docs.md)

### `padding_mask`

Occurrences: 3

Context: ...dden_states.mean(dim=1)         else:             padding_mask = self._get_feature_vector_attention_mask(hidden_...

[View in documentation](modeling_unispeech.py_docs.md)

### `pooled_output`

Occurrences: 3

Context: ...s)         if attention_mask is None:             pooled_output = hidden_states.mean(dim=1)         else:        ...

[View in documentation](modeling_unispeech.py_docs.md)

### `pos_conv_embed`

Occurrences: 4

Context: ...nit__()         self.config = config         self.pos_conv_embed = UniSpeechPositionalConvEmbedding(config)       ...

[View in documentation](modeling_unispeech.py_docs.md)

### `position_embeddings`

Occurrences: 4

Context: ...attention_mask=attention_mask,         )          position_embeddings = self.pos_conv_embed(hidden_states)         hidd...

[View in documentation](modeling_unispeech.py_docs.md)

### `positive_feature`

Occurrences: 1

Context: ...ilarity as the distance measure between         `[positive_feature, negative_features]` and `[predicted_features]`. ...

[View in documentation](modeling_unispeech.py_docs.md)

### `post_init`

Occurrences: 4

Context: ...e weights and apply final processing         self.post_init()      def _mask_hidden_states(         self,    ...

[View in documentation](modeling_unispeech.py_docs.md)

### `predicted_features`

Occurrences: 3

Context: ...    negative_features: torch.FloatTensor,         predicted_features: torch.FloatTensor,         temperature: int = 1,...

[View in documentation](modeling_unispeech.py_docs.md)

### `prob_replace_matrix`

Occurrences: 4

Context: ...s = self.project_hid(quantized_features)          prob_replace_matrix = torch.empty(transformer_features.size(0), trans...

[View in documentation](modeling_unispeech.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ... ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...utils import TransformersKw...

[View in documentation](modeling_unispeech.py_docs.md)

### `proj_codevector_dim`

Occurrences: 7

Context: ...r` of shape `(batch_size, sequence_length, config.proj_codevector_dim)`):         Hidden-states of the model projected ...

[View in documentation](modeling_unispeech.py_docs.md)

### `project_hid`

Occurrences: 2

Context: ...tor_dim, config.proj_codevector_dim)         self.project_hid = nn.Linear(config.proj_codevector_dim, config.hi...

[View in documentation](modeling_unispeech.py_docs.md)

### `project_q`

Occurrences: 3

Context: ...iSpeechGumbelVectorQuantizer(config)         self.project_q = nn.Linear(config.codevector_dim, config.proj_co...

[View in documentation](modeling_unispeech.py_docs.md)

### `projected_quantized_states`

Occurrences: 3

Context: ...he masked         projected quantized states.     projected_quantized_states (`torch.FloatTensor` of shape `(batch_size, seque...

[View in documentation](modeling_unispeech.py_docs.md)

### `projected_states`

Occurrences: 3

Context: ...r](https://huggingface.co/papers/2006.11477).     projected_states (`torch.FloatTensor` of shape `(batch_size, seque...

[View in documentation](modeling_unispeech.py_docs.md)

### `put_along_axis`

Occurrences: 1

Context: ..._length - 1      # scatter indices to mask     np.put_along_axis(spec_aug_mask, spec_aug_mask_idxs, 1, -1)      re...

[View in documentation](modeling_unispeech.py_docs.md)

### `q_input_shape`

Occurrences: 2

Context: ...pe[1] if is_cross_attention else tgt_len          q_input_shape = (bsz, tgt_len, -1, self.head_dim)         kv_in...

[View in documentation](modeling_unispeech.py_docs.md)

### `q_proj`

Occurrences: 2

Context: ...ear(embed_dim, embed_dim, bias=bias)         self.q_proj = nn.Linear(embed_dim, embed_dim, bias=bias)     ...

[View in documentation](modeling_unispeech.py_docs.md)

### `quantized_features`

Occurrences: 9

Context: ...tures = self.dropout_features(outputs[1])         quantized_features, codevector_perplexity = self.quantizer(extract_f...

[View in documentation](modeling_unispeech.py_docs.md)

### `query_states`

Occurrences: 2

Context: ... self.head_dim)          # get query proj         query_states = self.q_proj(hidden_states).view(*q_input_shape)...

[View in documentation](modeling_unispeech.py_docs.md)

### `register_external_parameter`

Occurrences: 2

Context: ...v = self.conv.weight_v             deepspeed.zero.register_external_parameter(self, weight_v)             deepspeed.zero.regist...

[View in documentation](modeling_unispeech.py_docs.md)

### `replace_prob`

Occurrences: 1

Context: ..._features.size(1)).fill_(             self.config.replace_prob         )         prob_replace_matrix = prob_repl...

[View in documentation](modeling_unispeech.py_docs.md)

### `requires_grad`

Occurrences: 4

Context: ...for param in self.parameters():             param.requires_grad = False         self._requires_grad = False      ...

[View in documentation](modeling_unispeech.py_docs.md)

### `return_dict`

Occurrences: 32

Context: ...      output_hidden_states: bool = False,         return_dict: bool = True,     ):         all_hidden_states = ...

[View in documentation](modeling_unispeech.py_docs.md)

### `rounding_mode`

Occurrences: 1

Context: ...urn torch.div(input_length - kernel_size, stride, rounding_mode="floor") + 1          for kernel_size, stride in ...

[View in documentation](modeling_unispeech.py_docs.md)

### `sampled_replace_matrix`

Occurrences: 7

Context: ...rix = prob_replace_matrix.transpose(0, 1)         sampled_replace_matrix = torch.bernoulli(prob_replace_matrix).bool().to(...

[View in documentation](modeling_unispeech.py_docs.md)

### `sequence_length`

Occurrences: 31

Context: ...tates (`torch.FloatTensor` of shape `(batch_size, sequence_length, config.proj_codevector_dim)`):         Hidden-st...

[View in documentation](modeling_unispeech.py_docs.md)

### `set_gumbel_temperature`

Occurrences: 1

Context: ...inal processing         self.post_init()      def set_gumbel_temperature(self, temperature: int):         """         Set ...

[View in documentation](modeling_unispeech.py_docs.md)

### `skip_the_layer`

Occurrences: 6

Context: ...dropout_probability = torch.rand([])              skip_the_layer = self.training and dropout_probability < self.co...

[View in documentation](modeling_unispeech.py_docs.md)

### `spec_aug_mask`

Occurrences: 4

Context: ..._size)]     )      # SpecAugment mask to fill     spec_aug_mask = np.zeros((batch_size, sequence_length), dtype=b...

[View in documentation](modeling_unispeech.py_docs.md)

### `spec_aug_mask_idx`

Occurrences: 6

Context: ...th)          # get random indices to mask         spec_aug_mask_idx = np.random.choice(             np.arange(input_l...

[View in documentation](modeling_unispeech.py_docs.md)

### `spec_aug_mask_idxs`

Occurrences: 14

Context: ...os((batch_size, sequence_length), dtype=bool)     spec_aug_mask_idxs = []      max_num_masked_span = compute_num_maske...

[View in documentation](modeling_unispeech.py_docs.md)

### `src_len`

Occurrences: 2

Context: ...  bsz, tgt_len = hidden_states.shape[:-1]         src_len = key_value_states.shape[1] if is_cross_attention...

[View in documentation](modeling_unispeech.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ..."input_values"     input_modalities = "audio"     supports_gradient_checkpointing = True     _supports_flash_attn = True     _suppo...

[View in documentation](modeling_unispeech.py_docs.md)

### `synced_gpus`

Occurrences: 5

Context: ...den_states = self.dropout(hidden_states)          synced_gpus = is_deepspeed_zero3_enabled() or is_fsdp_managed...

[View in documentation](modeling_unispeech.py_docs.md)

### `target_features`

Occurrences: 5

Context: ...ethod     def compute_contrastive_logits(         target_features: torch.FloatTensor,         negative_features: to...

[View in documentation](modeling_unispeech.py_docs.md)

### `target_lang`

Occurrences: 14

Context: ...hPreTrainedModel):     def __init__(self, config, target_lang: Optional[str] = None):         r"""         targ...

[View in documentation](modeling_unispeech.py_docs.md)

### `target_length`

Occurrences: 2

Context: ...labels (`torch.LongTensor` of shape `(batch_size, target_length)`, *optional*):             Labels for connection...

[View in documentation](modeling_unispeech.py_docs.md)

### `target_lengths`

Occurrences: 2

Context: ...            labels_mask = labels >= 0             target_lengths = labels_mask.sum(-1)             flattened_targe...

[View in documentation](modeling_unispeech.py_docs.md)

### `tgt_len`

Occurrences: 4

Context: ...ne          # determine input shapes         bsz, tgt_len = hidden_states.shape[:-1]         src_len = key_...

[View in documentation](modeling_unispeech.py_docs.md)

### `tie_weights`

Occurrences: 3

Context: ...inal processing         self.post_init()      def tie_weights(self, missing_keys=None):         """         Thi...

[View in documentation](modeling_unispeech.py_docs.md)

### `torch`

Occurrences: 86

Context: ...import Optional, Union  import numpy as np import torch import torch.nn as nn from torch.nn import CrossE...

[View in documentation](modeling_unispeech.py_docs.md)

### `torch.nn`

Occurrences: 3

Context: ...al, Union  import numpy as np import torch import torch.nn as nn from torch.nn import CrossEntropyLoss  from...

[View in documentation](modeling_unispeech.py_docs.md)

### `transformer_features`

Occurrences: 8

Context: ...       return_dict=return_dict,         )         transformer_features = outputs[0]          # quantize all (unmasked) e...

[View in documentation](modeling_unispeech.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...   This file was automatically generated from src/transformers/models/unispeech/modular_unispeech.py. #         ...

[View in documentation](modeling_unispeech.py_docs.md)

### `type_as`

Occurrences: 2

Context: ...(), tau=self.temperature, hard=True             ).type_as(hidden_states)              # compute perplexity ...

[View in documentation](modeling_unispeech.py_docs.md)

### `typing`

Occurrences: 1

Context: ...t Callable from dataclasses import dataclass from typing import Optional, Union  import numpy as np import...

[View in documentation](modeling_unispeech.py_docs.md)

### `use_return_dict`

Occurrences: 4

Context: ..._dict if return_dict is not None else self.config.use_return_dict          extract_features = self.feature_extracto...

[View in documentation](modeling_unispeech.py_docs.md)

### `use_weighted_layer_sum`

Occurrences: 3

Context: ...ormer layers + input embeddings         if config.use_weighted_layer_sum:             self.layer_weights = nn.Parameter(to...

[View in documentation](modeling_unispeech.py_docs.md)

### `v_proj`

Occurrences: 2

Context: ...ear(embed_dim, embed_dim, bias=bias)         self.v_proj = nn.Linear(embed_dim, embed_dim, bias=bias)     ...

[View in documentation](modeling_unispeech.py_docs.md)

### `value_states`

Occurrences: 2

Context: ...es).view(*kv_input_shape).transpose(1, 2)         value_states = self.v_proj(current_states).view(*kv_input_shap...

[View in documentation](modeling_unispeech.py_docs.md)

### `vocab_size`

Occurrences: 10

Context: ...self.target_lang = target_lang          if config.vocab_size is None:             raise ValueError(           ...

[View in documentation](modeling_unispeech.py_docs.md)

### `weight_g`

Occurrences: 4

Context: ...r(self.conv, "parametrizations"):                 weight_g = self.conv.parametrizations.weight.original0    ...

[View in documentation](modeling_unispeech.py_docs.md)

### `weight_norm`

Occurrences: 7

Context: ...num_conv_pos_embedding_groups,         )          weight_norm = nn.utils.weight_norm         if hasattr(nn.util...

[View in documentation](modeling_unispeech.py_docs.md)

### `weight_proj`

Occurrences: 4

Context: ...or_dim // self.num_groups)         )         self.weight_proj = nn.Linear(config.conv_dim[-1], self.num_groups ...

[View in documentation](modeling_unispeech.py_docs.md)

### `weight_v`

Occurrences: 4

Context: ...parametrizations.weight.original0                 weight_v = self.conv.parametrizations.weight.original1    ...

[View in documentation](modeling_unispeech.py_docs.md)

### `zero_infinity`

Occurrences: 1

Context: ...lf.config.ctc_loss_reduction,                     zero_infinity=self.config.ctc_zero_infinity,                 ) ...

[View in documentation](modeling_unispeech.py_docs.md)

