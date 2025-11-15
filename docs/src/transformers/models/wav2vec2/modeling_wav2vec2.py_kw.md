# Keywords: modeling_wav2vec2.py

**File**: `src/transformers/models/wav2vec2/modeling_wav2vec2.py`
**Keywords extracted**: 392

---

## Keyword Index

### `ACT2FN`

Occurrences: 6

Context: ...initialization as init from ...activations import ACT2FN from ...integrations.deepspeed import is_deepspee...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `ALL_ATTENTION_FUNCTIONS`

Occurrences: 2

Context: ...   XVectorOutput, ) from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import ...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `AMSoftmaxLoss`

Occurrences: 2

Context: ... attentions=outputs.attentions,         )   class AMSoftmaxLoss(nn.Module):     def __init__(self, input_dim, num...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `AutoFeatureExtractor`

Occurrences: 2

Context: ...import torch         >>> from transformers import AutoFeatureExtractor, Wav2Vec2ForPreTraining         >>> from transfor...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `AutoProcessor`

Occurrences: 5

Context: ...     >>> from transformers import Wav2Vec2ForCTC, AutoProcessor          >>> ckpt = "facebook/mms-1b-all"        ...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `BaseModelOutput`

Occurrences: 3

Context: ...intingLayer from ...modeling_outputs import (     BaseModelOutput,     CausalLMOutput,     MaskedLMOutput,     Sequ...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `BoolTensor`

Occurrences: 5

Context: ...]:         r"""         mask_time_indices (`torch.BoolTensor` of shape `(batch_size, sequence_length)`, *optio...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `Callable`

Occurrences: 2

Context: ... math import warnings from collections.abc import Callable from dataclasses import dataclass from typing imp...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `China`

Occurrences: 2

Context: ...         Mirror source to accelerate downloads in China. If you are from China and have an accessibility ...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `CrossEntropyLoss`

Occurrences: 4

Context: ...ad_file from torch import nn from torch.nn import CrossEntropyLoss  from ... import initialization as init from ...a...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `FlashAttentionKwargs`

Occurrences: 2

Context: ...ask from ...modeling_flash_attention_utils import FlashAttentionKwargs from ...modeling_layers import GradientCheckpoint...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `FloatTensor`

Occurrences: 29

Context: ...when `sample_negative_indices` are passed, `torch.FloatTensor` of shape `(1,)`):         Total loss as the sum ...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `FutureWarning`

Occurrences: 1

Context: ...eprecated. Please use `Wav2Vec2ForCTC` instead.", FutureWarning         )          self.wav2vec2 = Wav2Vec2Model(...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `GatheredParameters`

Occurrences: 1

Context: ...import deepspeed              with deepspeed.zero.GatheredParameters(self.conv.weight, modifier_rank=0):              ...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 6

Context: ...ashAttentionKwargs from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import (     BaseModelOu...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `GroupNorm`

Occurrences: 2

Context: ...extract_activation]          self.layer_norm = nn.GroupNorm(num_groups=self.out_conv_dim, num_channels=self.o...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...tf-8 # Copyright 2021 The Fairseq Authors and the HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `LayerDrop`

Occurrences: 2

Context: ...dden_states + (hidden_states,)              # add LayerDrop (see https://huggingface.co/papers/1909.11556 for...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `LayerNorm`

Occurrences: 11

Context: ...conv_bias,         )         self.layer_norm = nn.LayerNorm(self.out_conv_dim, elementwise_affine=True)      ...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `LoRA`

Occurrences: 3

Context: ...     warnings.warn(                     "Detected LoRA on TDNNLayer. LoRA weights won't be applied due t...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `LongTensor`

Occurrences: 10

Context: ...k_length: int,     attention_mask: Optional[torch.LongTensor] = None,     min_masks: int = 0, ) -> np.ndarray:...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `LoraLayer`

Occurrences: 2

Context: ...lable():             from peft.tuners.lora import LoraLayer          if is_peft_available():             if i...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `ModelOutput`

Occurrences: 2

Context: ...ng_utils import Unpack from ...utils import (     ModelOutput,     TransformersKwargs,     auto_docstring,     ...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `ModuleList`

Occurrences: 6

Context: ...er']"             )         self.conv_layers = nn.ModuleList(conv_layers)         self.gradient_checkpointing ...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `Optional`

Occurrences: 67

Context: ...m dataclasses import dataclass from typing import Optional, Union  import numpy as np import torch from safe...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `PathLike`

Occurrences: 1

Context: ...rget_lang`.             cache_dir (`Union[str, os.PathLike]`, *optional*):                 Path to a directo...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `PreTrainedModel`

Occurrences: 4

Context: ......modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...ut...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `PyTorch`

Occurrences: 2

Context: ...rmissions and # limitations under the License. """PyTorch Wav2Vec2 model."""  import math import warnings f...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `SequenceClassifierOutput`

Occurrences: 3

Context: ...tput,     CausalLMOutput,     MaskedLMOutput,     SequenceClassifierOutput,     TokenClassifierOutput,     Wav2Vec2BaseModel...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `SpecAugment`

Occurrences: 6

Context: ... mask spans for a given shape. Used to implement [SpecAugment: A Simple Data Augmentation Method for     ASR](h...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `TDNNLayer`

Occurrences: 4

Context: ...loss(logits, labels)          return loss   class TDNNLayer(nn.Module):     def __init__(self, config, layer_...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `TokenClassifierOutput`

Occurrences: 3

Context: ...MaskedLMOutput,     SequenceClassifierOutput,     TokenClassifierOutput,     Wav2Vec2BaseModelOutput,     XVectorOutput, ...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `TransformersKwargs`

Occurrences: 2

Context: ...npack from ...utils import (     ModelOutput,     TransformersKwargs,     auto_docstring,     cached_file,     check_t...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `Unpack`

Occurrences: 3

Context: ..., PreTrainedModel from ...processing_utils import Unpack from ...utils import (     ModelOutput,     Trans...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `ValueError`

Occurrences: 15

Context: ...th = shape      if mask_length < 1:         raise ValueError("`mask_length` has to be bigger than 0.")      if...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `Wav2Vec2Adapter`

Occurrences: 2

Context: ...)          return codevectors, perplexity   class Wav2Vec2Adapter(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `Wav2Vec2AdapterLayer`

Occurrences: 2

Context: ..._norm = None          self.layers = nn.ModuleList(Wav2Vec2AdapterLayer(config) for _ in range(config.num_adapter_layers)...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `Wav2Vec2Attention`

Occurrences: 3

Context: ...s()      return attn_output, attn_weights   class Wav2Vec2Attention(nn.Module):     """Multi-headed attention from 'A...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `Wav2Vec2AttnAdapterLayer`

Occurrences: 4

Context: ...ne) is not None:             self.adapter_layer = Wav2Vec2AttnAdapterLayer(config)         else:             self.adapter_la...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `Wav2Vec2Config`

Occurrences: 5

Context: ...   logging, ) from .configuration_wav2vec2 import Wav2Vec2Config   WAV2VEC2_ADAPTER_PT_FILE = "adapter.{}.bin" WAV...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `Wav2Vec2Encoder`

Occurrences: 2

Context: ...= (attn_weights,)          return outputs   class Wav2Vec2Encoder(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `Wav2Vec2EncoderLayer`

Occurrences: 2

Context: ...dden_states)         return hidden_states   class Wav2Vec2EncoderLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `Wav2Vec2EncoderLayerStableLayerNorm`

Occurrences: 2

Context: ...= (attn_weights,)          return outputs   class Wav2Vec2EncoderLayerStableLayerNorm(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `Wav2Vec2EncoderStableLayerNorm`

Occurrences: 2

Context: ...attentions=all_self_attentions,         )   class Wav2Vec2EncoderStableLayerNorm(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `Wav2Vec2FeatureEncoder`

Occurrences: 2

Context: ..._pad_remove]         return hidden_states   class Wav2Vec2FeatureEncoder(nn.Module):     """Construct the features from ra...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `Wav2Vec2FeatureProjection`

Occurrences: 3

Context: ...den_states)          return hidden_states   class Wav2Vec2FeatureProjection(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `Wav2Vec2FeedForward`

Occurrences: 3

Context: ...   return attn_output, attn_weights, None   class Wav2Vec2FeedForward(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `Wav2Vec2ForAudioFrameClassification`

Occurrences: 2

Context: ...uts.attentions,         )   @auto_docstring class Wav2Vec2ForAudioFrameClassification(Wav2Vec2PreTrainedModel):     def __init__(self, ...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `Wav2Vec2ForCTC`

Occurrences: 9

Context: ...aram_name])] = param          if isinstance(self, Wav2Vec2ForCTC):             for name, param in self.lm_head.nam...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `Wav2Vec2ForMaskedLM`

Occurrences: 3

Context: ...diversity_loss,         )   @auto_docstring class Wav2Vec2ForMaskedLM(Wav2Vec2PreTrainedModel):     def __init__(self, ...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `Wav2Vec2ForPreTraining`

Occurrences: 7

Context: ...string(     custom_intro="""     Output type of [`Wav2Vec2ForPreTraining`], with potential hidden states and attentions.  ...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `Wav2Vec2ForPreTrainingOutput`

Occurrences: 3

Context: ...ial hidden states and attentions.     """ ) class Wav2Vec2ForPreTrainingOutput(ModelOutput):     r"""     loss (*optional*, retu...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `Wav2Vec2ForSequenceClassification`

Occurrences: 2

Context: ...like     SUPERB Keyword Spotting.     """ ) class Wav2Vec2ForSequenceClassification(Wav2Vec2PreTrainedModel):     def __init__(self, ...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `Wav2Vec2ForXVector`

Occurrences: 2

Context: ... tasks like Speaker Verification.     """ ) class Wav2Vec2ForXVector(Wav2Vec2PreTrainedModel):     def __init__(self, ...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `Wav2Vec2GroupNormConvLayer`

Occurrences: 2

Context: ...dden_states)         return hidden_states   class Wav2Vec2GroupNormConvLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `Wav2Vec2GumbelVectorQuantizer`

Occurrences: 3

Context: ...attentions=all_self_attentions,         )   class Wav2Vec2GumbelVectorQuantizer(nn.Module):     """     Vector quantization using...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `Wav2Vec2LayerNormConvLayer`

Occurrences: 2

Context: ...dden_states)         return hidden_states   class Wav2Vec2LayerNormConvLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `Wav2Vec2Model`

Occurrences: 8

Context: ...target_lang = target_lang   @auto_docstring class Wav2Vec2Model(Wav2Vec2PreTrainedModel):     def __init__(self, ...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `Wav2Vec2NoLayerNormConvLayer`

Occurrences: 2

Context: ...ngth      return sampled_negative_indices   class Wav2Vec2NoLayerNormConvLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `Wav2Vec2PositionalConvEmbedding`

Occurrences: 4

Context: ...dden_states)         return hidden_states   class Wav2Vec2PositionalConvEmbedding(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `Wav2Vec2PreTrainedModel`

Occurrences: 9

Context: ...     return hidden_states   @auto_docstring class Wav2Vec2PreTrainedModel(PreTrainedModel):     config: Wav2Vec2Config     ...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `Wav2Vec2SamePadLayer`

Occurrences: 2

Context: ...nv, name="weight", dim=2)          self.padding = Wav2Vec2SamePadLayer(config.num_conv_pos_embeddings)         self.acti...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `__init__`

Occurrences: 52

Context: ...ormConvLayer(GradientCheckpointingLayer):     def __init__(self, config, layer_id=0):         super().__init...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `_compute_mask_indices`

Occurrences: 5

Context: ...ty_loss: Optional[torch.FloatTensor] = None   def _compute_mask_indices(     shape: tuple[int, int],     mask_prob: float...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `_compute_perplexity`

Occurrences: 3

Context: ...  self.temperature = 2      @staticmethod     def _compute_perplexity(probs, mask=None):         if mask is not None:  ...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `_conv_out_length`

Occurrences: 5

Context: ...add_adapter is None else add_adapter          def _conv_out_length(input_length, kernel_size, stride):             #...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `_freeze_parameters`

Occurrences: 7

Context: ...False         self._requires_grad = True      def _freeze_parameters(self):         for param in self.parameters():   ...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `_get_adapters`

Occurrences: 2

Context: ...1]).bool()         return attention_mask      def _get_adapters(self):         if self.config.adapter_attn_dim is...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `_get_feat_extract_output_lengths`

Occurrences: 5

Context: ...   init.uniform_(module.bias, a=-k, b=k)      def _get_feat_extract_output_lengths(         self, input_lengths: Union[torch.LongTen...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `_get_feature_vector_attention_mask`

Occurrences: 4

Context: ...er_stride)          return input_lengths      def _get_feature_vector_attention_mask(         self, feature_vector_length: int, attent...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `_get_tdnn_output_lengths`

Occurrences: 2

Context: ...             param.requires_grad = False      def _get_tdnn_output_lengths(self, input_lengths: Union[torch.LongTensor, int]...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `_init_weights`

Occurrences: 3

Context: ...ts_flex_attn = True      @torch.no_grad()     def _init_weights(self, module):         """Initialize the weights"...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `_mask_hidden_states`

Occurrences: 2

Context: ...f.feature_extractor._freeze_parameters()      def _mask_hidden_states(         self,         hidden_states: torch.Float...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `_sample_negative_indices`

Occurrences: 3

Context: ...mask_idxs, 1, -1)      return spec_aug_mask   def _sample_negative_indices(     features_shape: tuple, num_negatives: int, m...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `act_fn`

Occurrences: 2

Context: ...ear(self.hidden_dim, self.input_dim)         self.act_fn = nn.ReLU()         self.linear_2 = nn.Linear(sel...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `activation_dropout`

Occurrences: 1

Context: ...    self.intermediate_dropout = nn.Dropout(config.activation_dropout)          self.intermediate_dense = nn.Linear(con...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `adapter_attn_dim`

Occurrences: 9

Context: ...nfig.layer_norm_eps)          if getattr(config, "adapter_attn_dim", None) is not None:             self.adapter_lay...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `adapter_kernel_size`

Occurrences: 1

Context: ...2 * config.output_hidden_size,             config.adapter_kernel_size,             stride=config.adapter_stride,       ...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `adapter_layer`

Occurrences: 4

Context: ...er_attn_dim", None) is not None:             self.adapter_layer = Wav2Vec2AttnAdapterLayer(config)         else: ...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `adapter_stride`

Occurrences: 2

Context: ...ig.adapter_kernel_size,             stride=config.adapter_stride,             padding=1,         )      def forwar...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `adapter_weights`

Occurrences: 8

Context: ...e to define `config.adapter_attn_dim`.")          adapter_weights = {}         for name, module in self.named_modul...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `add_adapter`

Occurrences: 20

Context: ...elf, input_lengths: Union[torch.LongTensor, int], add_adapter: Optional[bool] = None     ):         """        ...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `all_hidden_states`

Occurrences: 14

Context: ...         return_dict: bool = True,     ):         all_hidden_states = () if output_hidden_states else None         al...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `all_self_attentions`

Occurrences: 10

Context: ...es = () if output_hidden_states else None         all_self_attentions = () if output_attentions else None          if a...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `apply_spec_augment`

Occurrences: 2

Context: ...apers/1904.08779).         """          # `config.apply_spec_augment` can set masking to False         if not getattr(...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `attention_dropout`

Occurrences: 2

Context: ...g.num_attention_heads,             dropout=config.attention_dropout,             is_decoder=False,             config...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `attention_interface`

Occurrences: 3

Context: ...s).view(*kv_input_shape).transpose(1, 2)          attention_interface: Callable = eager_attention_forward         if se...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `attention_mask`

Occurrences: 88

Context: ...,     mask_prob: float,     mask_length: int,     attention_mask: Optional[torch.LongTensor] = None,     min_masks...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `attn_output`

Occurrences: 10

Context: ...eights, p=dropout, training=module.training)      attn_output = torch.matmul(attn_weights, value)     attn_outp...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `attn_residual`

Occurrences: 4

Context: ...tion_mask=None, output_attentions=False):         attn_residual = hidden_states         hidden_states, attn_weigh...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `attn_weights`

Occurrences: 15

Context: ...y" and "key" to get the raw attention scores.     attn_weights = torch.matmul(query, key.transpose(2, 3)) * scal...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `auto_docstring`

Occurrences: 17

Context: ...rt (     ModelOutput,     TransformersKwargs,     auto_docstring,     cached_file,     check_torch_load_is_safe,  ...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...(PreTrainedModel):     config: Wav2Vec2Config     base_model_prefix = "wav2vec2"     main_input_name = "input_values"...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `batch_idx`

Occurrences: 7

Context: ...p.ones(features_shape, dtype=bool)     )      for batch_idx in range(batch_size):         high = mask_time_in...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `batch_size`

Occurrences: 39

Context: ... projected_states (`torch.FloatTensor` of shape `(batch_size, sequence_length, config.proj_codevector_dim)`): ...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `broadcast_to`

Occurrences: 3

Context: ...dices to masked spans     spec_aug_mask_idxs = np.broadcast_to(         spec_aug_mask_idxs[:, :, None], (batch_s...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `cache_dir`

Occurrences: 7

Context: ...get_lang` matches `self.target_lang`.             cache_dir (`Union[str, os.PathLike]`, *optional*):         ...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `cached_file`

Occurrences: 5

Context: ...,     TransformersKwargs,     auto_docstring,     cached_file,     check_torch_load_is_safe,     is_peft_availa...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `check_torch_load_is_safe`

Occurrences: 2

Context: ...sKwargs,     auto_docstring,     cached_file,     check_torch_load_is_safe,     is_peft_available,     logging, ) from .conf...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `classifier_proj_size`

Occurrences: 2

Context: ....projector = nn.Linear(config.hidden_size, config.classifier_proj_size)         self.classifier = nn.Linear(config.class...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `codevector_dim`

Occurrences: 5

Context: ...nfig.num_codevectors_per_group          if config.codevector_dim % self.num_groups != 0:             raise ValueEr...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `codevector_idx`

Occurrences: 2

Context: ...ard codevector distribution (one hot)             codevector_idx = hidden_states.argmax(dim=-1)             codeve...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `codevector_perplexity`

Occurrences: 8

Context: ...         target vectors for contrastive loss.     codevector_perplexity (`torch.FloatTensor` of shape `(1,)`):         Th...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `codevector_probs`

Occurrences: 8

Context: ...s via gumbel in differentiateable way             codevector_probs = nn.functional.gumbel_softmax(                 h...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `codevector_soft_dist`

Occurrences: 2

Context: ...es)              # compute perplexity             codevector_soft_dist = torch.softmax(                 hidden_states.vi...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `codevectors_per_group`

Occurrences: 2

Context: ...      # use probs to retrieve codevectors         codevectors_per_group = codevector_probs.unsqueeze(-1) * self.codevecto...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...2Vec2 model."""  import math import warnings from collections.abc import Callable from dataclasses import dataclass...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `compute_contrastive_logits`

Occurrences: 2

Context: ...r._freeze_parameters()      @staticmethod     def compute_contrastive_logits(         target_features: torch.FloatTensor,     ...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `compute_num_masked_span`

Occurrences: 3

Context: ...g     epsilon = np.random.rand(1).item()      def compute_num_masked_span(input_length):         """Given input length, com...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `contrastive_logits_temperature`

Occurrences: 1

Context: ...transformer_features,                 self.config.contrastive_logits_temperature,             )              # 5. if a negative ve...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `contrastive_loss`

Occurrences: 7

Context: ...sed to measure the diversity of the codebook.     contrastive_loss (*optional*, returned when `sample_negative_indic...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `conv_bias`

Occurrences: 3

Context: ...ig.conv_stride[layer_id],             bias=config.conv_bias,         )         self.activation = ACT2FN[confi...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `conv_dim`

Occurrences: 9

Context: ...er().__init__()         self.in_conv_dim = config.conv_dim[layer_id - 1] if layer_id > 0 else 1         self...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `conv_kernel`

Occurrences: 4

Context: ...self.out_conv_dim,             kernel_size=config.conv_kernel[layer_id],             stride=config.conv_stride[...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `conv_layer`

Occurrences: 2

Context: ...  hidden_states.requires_grad = True          for conv_layer in self.conv_layers:             hidden_states = ...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `conv_layers`

Occurrences: 5

Context: ... config.feat_extract_norm == "group":             conv_layers = [Wav2Vec2GroupNormConvLayer(config, layer_id=0)...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `conv_stride`

Occurrences: 4

Context: ....conv_kernel[layer_id],             stride=config.conv_stride[layer_id],             bias=config.conv_bias,    ...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `cos_theta`

Occurrences: 3

Context: ...unctional.normalize(hidden_states, dim=1)         cos_theta = torch.mm(hidden_states, weight)         psi = c...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `cosine_sim`

Occurrences: 2

Context: ... target (=projected_quantized_states)         >>> cosine_sim = torch.cosine_similarity(outputs.projected_state...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `cosine_similarity`

Occurrences: 2

Context: ...egative_features], dim=0)          logits = torch.cosine_similarity(predicted_features.float(), target_features.float...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `create_bidirectional_mask`

Occurrences: 3

Context: ..._fsdp_managed_module from ...masking_utils import create_bidirectional_mask from ...modeling_flash_attention_utils import Fla...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `cross_entropy`

Occurrences: 2

Context: ...     # 6. compute contrastive loss \mathbf{L}_m = cross_entropy(logs) =             # -log(exp(sim(c_t, q_t)/\kap...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `ctc_loss`

Occurrences: 2

Context: ... labels.masked_select(labels_mask)              # ctc_loss doesn't support fp16             log_probs = nn.f...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `ctc_loss_reduction`

Occurrences: 1

Context: ...ken_id,                     reduction=self.config.ctc_loss_reduction,                     zero_infinity=self.config.ct...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `ctc_zero_infinity`

Occurrences: 1

Context: ...on,                     zero_infinity=self.config.ctc_zero_infinity,                 )          if not return_dict:  ...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `current_states`

Occurrences: 3

Context: ...es).view(*q_input_shape).transpose(1, 2)          current_states = key_value_states if is_cross_attention else hid...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `custom_intro`

Occurrences: 5

Context: ...RT_POSITION = 2   @dataclass @auto_docstring(     custom_intro="""     Output type of [`Wav2Vec2ForPreTraining`]...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `dataclass`

Occurrences: 2

Context: ...tions.abc import Callable from dataclasses import dataclass from typing import Optional, Union  import numpy ...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...arnings from collections.abc import Callable from dataclasses import dataclass from typing import Optional, Uni...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `datasets`

Occurrences: 1

Context: ...ndices, _sample_negative_indices         >>> from datasets import load_dataset          >>> feature_extracto...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `deepspeed`

Occurrences: 7

Context: ......activations import ACT2FN from ...integrations.deepspeed import is_deepspeed_zero3_enabled from ...integra...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `diversity_loss`

Occurrences: 7

Context: ...r](https://huggingface.co/papers/2006.11477).     diversity_loss (*optional*, returned when `sample_negative_indic...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `diversity_loss_weight`

Occurrences: 1

Context: ...            loss = contrastive_loss + self.config.diversity_loss_weight * diversity_loss          if not return_dict:    ...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `do_stable_layer_norm`

Occurrences: 1

Context: ...onfig.hidden_size).uniform_())          if config.do_stable_layer_norm:             self.encoder = Wav2Vec2EncoderStable...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `dropout_features`

Occurrences: 2

Context: ...elf.wav2vec2 = Wav2Vec2Model(config)         self.dropout_features = nn.Dropout(config.feat_quantizer_dropout)      ...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `dropout_probability`

Occurrences: 4

Context: ...co/papers/1909.11556 for description)             dropout_probability = torch.rand([])              skip_the_layer = se...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `dummy_mask_idx`

Occurrences: 3

Context: ...n which we can use as a dummy mask id             dummy_mask_idx = sequence_length - 1         else:             d...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `eager_attention_forward`

Occurrences: 3

Context: ...opied from transformers.models.bert.modeling_bert.eager_attention_forward def eager_attention_forward(     module: nn.Modul...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `elementwise_affine`

Occurrences: 1

Context: ...self.layer_norm = nn.LayerNorm(self.out_conv_dim, elementwise_affine=True)         self.activation = ACT2FN[config.fea...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `embed_dim`

Occurrences: 18

Context: ...paper"""      def __init__(         self,         embed_dim: int,         num_heads: int,         dropout: fl...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `encoder_outputs`

Occurrences: 5

Context: ... attention_mask=attention_mask         )          encoder_outputs = self.encoder(             hidden_states,       ...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `expand_attention_mask`

Occurrences: 4

Context: ...   # make sure padded tokens output 0             expand_attention_mask = attention_mask.unsqueeze(-1).repeat(1, 1, hidde...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `expand_padding_mask`

Occurrences: 2

Context: ...dden_states.shape[1], attention_mask)             expand_padding_mask = padding_mask.unsqueeze(-1).repeat(1, 1, hidden_...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `extract_features`

Occurrences: 12

Context: ...ot None else self.config.use_return_dict          extract_features = self.feature_extractor(input_values)         ex...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `feat_extract_activation`

Occurrences: 4

Context: ...        )         self.activation = ACT2FN[config.feat_extract_activation]      def forward(self, hidden_states):         h...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `feat_extract_norm`

Occurrences: 4

Context: ...g):         super().__init__()          if config.feat_extract_norm == "group":             conv_layers = [Wav2Vec2Gr...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `feat_extract_output_lengths`

Occurrences: 2

Context: ...idden_states.std(dim=1)         else:             feat_extract_output_lengths = self._get_feat_extract_output_lengths(attention...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `feat_proj_dropout`

Occurrences: 1

Context: ...en_size)         self.dropout = nn.Dropout(config.feat_proj_dropout)      def forward(self, hidden_states):         #...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `feat_quantizer_dropout`

Occurrences: 1

Context: ...        self.dropout_features = nn.Dropout(config.feat_quantizer_dropout)          self.quantizer = Wav2Vec2GumbelVectorQu...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `feature`

Occurrences: 16

Context: ...oj_codevector_dim)`):         Quantized extracted feature vectors projected to *config.proj_codevector_dim*...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `feature_extractor`

Occurrences: 12

Context: ...config)         self.config = config         self.feature_extractor = Wav2Vec2FeatureEncoder(config)         self.fea...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `feature_indices`

Occurrences: 2

Context: ...ngth_range[mask_time_indices[batch_idx]]          feature_indices = np.broadcast_to(np.arange(high + 1)[:, None], (...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `feature_projection`

Occurrences: 2

Context: ...tor = Wav2Vec2FeatureEncoder(config)         self.feature_projection = Wav2Vec2FeatureProjection(config)          # mo...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `feature_vector_length`

Occurrences: 2

Context: ..._get_feature_vector_attention_mask(         self, feature_vector_length: int, attention_mask: torch.LongTensor, add_adapt...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `features_shape`

Occurrences: 4

Context: ...spec_aug_mask   def _sample_negative_indices(     features_shape: tuple, num_negatives: int, mask_time_indices: Op...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `feed_forward`

Occurrences: 4

Context: ...den_size, eps=config.layer_norm_eps)         self.feed_forward = Wav2Vec2FeedForward(config)         self.final_...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `final_dropout`

Occurrences: 2

Context: ...(config)         self.dropout = nn.Dropout(config.final_dropout)         self.lm_head = nn.Linear(config.hidden_s...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `final_layer_norm`

Occurrences: 4

Context: ...orward = Wav2Vec2FeedForward(config)         self.final_layer_norm = nn.LayerNorm(config.hidden_size, eps=config.lay...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `flattened_targets`

Occurrences: 2

Context: ... target_lengths = labels_mask.sum(-1)             flattened_targets = labels.masked_select(labels_mask)              ...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `force_download`

Occurrences: 7

Context: ...   standard cache should not be used.             force_download (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `force_load`

Occurrences: 4

Context: ...ad)      def load_adapter(self, target_lang: str, force_load=True, **kwargs):         r"""         Load a lang...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `forward`

Occurrences: 26

Context: ...= ACT2FN[config.feat_extract_activation]      def forward(self, hidden_states):         hidden_states = sel...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `freeze_base_model`

Occurrences: 4

Context: ...2.feature_extractor._freeze_parameters()      def freeze_base_model(self):         """         Calling this function ...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `freeze_feature_encoder`

Occurrences: 6

Context: ...inal processing         self.post_init()      def freeze_feature_encoder(self):         """         Calling this function ...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `from`

Occurrences: 36

Context: ...h Wav2Vec2 model."""  import math import warnings from collections.abc import Callable from dataclasses ...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `from_pretrained`

Occurrences: 6

Context: ...mms-1b-all"         >>> processor = AutoProcessor.from_pretrained(ckpt)         >>> model = Wav2Vec2ForCTC.from_pre...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `generate_utils`

Occurrences: 1

Context: ...   # XXX: could optimize this like synced_gpus in generate_utils but not sure if it's worth the code complication ...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...ILE = "adapter.{}.safetensors"   logger = logging.get_logger(__name__)   _HIDDEN_STATES_START_POSITION = 2   @...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `gradient_checkpointing`

Occurrences: 4

Context: ..._layers = nn.ModuleList(conv_layers)         self.gradient_checkpointing = False         self._requires_grad = True      d...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `gumbel_softmax`

Occurrences: 1

Context: ... way             codevector_probs = nn.functional.gumbel_softmax(                 hidden_states.float(), tau=self....

[View in documentation](modeling_wav2vec2.py_docs.md)

### `head_dim`

Occurrences: 5

Context: ...heads         self.dropout = dropout         self.head_dim = embed_dim // num_heads         self.config = co...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `hidden_act`

Occurrences: 3

Context: ...g.intermediate_size)         if isinstance(config.hidden_act, str):             self.intermediate_act_fn = ACT...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `hidden_dim`

Occurrences: 4

Context: ....input_dim = config.adapter_attn_dim         self.hidden_dim = config.hidden_size          self.norm = nn.Laye...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `hidden_dropout`

Occurrences: 5

Context: ...)         self.output_dropout = nn.Dropout(config.hidden_dropout)      def forward(self, hidden_states):         h...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `hidden_size`

Occurrences: 29

Context: ...        self.conv = nn.Conv1d(             config.hidden_size,             config.hidden_size,             kern...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `hidden_states`

Occurrences: 271

Context: ...erplexity: Optional[torch.FloatTensor] = None     hidden_states: Optional[tuple[torch.FloatTensor]] = None     at...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `https`

Occurrences: 14

Context: ...s (L_d) as stated in the [official         paper](https://huggingface.co/papers/2006.11477).     projecte...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `in_channels`

Occurrences: 2

Context: ...qrt(1 / (module.conv.kernel_size[0] * module.conv.in_channels)),             )             init.constant_(modul...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `in_conv_dim`

Occurrences: 9

Context: ...er_id=0):         super().__init__()         self.in_conv_dim = config.conv_dim[layer_id - 1] if layer_id > 0 e...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `in_features`

Occurrences: 1

Context: ...:             k = math.sqrt(1 / module.projection.in_features)             init.uniform_(module.projection.weig...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `init_adapter_layers`

Occurrences: 1

Context: ... = param          return adapter_weights      def init_adapter_layers(self):         """         (Re-)initialize attent...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `initialization`

Occurrences: 1

Context: ...torch.nn import CrossEntropyLoss  from ... import initialization as init from ...activations import ACT2FN from .....

[View in documentation](modeling_wav2vec2.py_docs.md)

### `initializer_range`

Occurrences: 1

Context: ....normal_(module.weight, mean=0.0, std=self.config.initializer_range)              if module.bias is not None:        ...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `input_dim`

Occurrences: 5

Context: ...      """         super().__init__()         self.input_dim = config.adapter_attn_dim         self.hidden_dim...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `input_embeds`

Occurrences: 2

Context: ...mask(             config=self.config,             input_embeds=hidden_states,             attention_mask=attenti...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `input_length`

Occurrences: 13

Context: ...m.rand(1).item()      def compute_num_masked_span(input_length):         """Given input length, compute how many...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `input_lengths`

Occurrences: 15

Context: ...    # compute number of masked spans in batch     input_lengths = (         attention_mask.detach().sum(-1).tolis...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `input_modalities`

Occurrences: 1

Context: ...av2vec2"     main_input_name = "input_values"     input_modalities = "audio"     supports_gradient_checkpointing = T...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `input_values`

Occurrences: 31

Context: ...elf._requires_grad = False      def forward(self, input_values):         hidden_states = input_values[:, None]  ...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `intermediate_act_fn`

Occurrences: 3

Context: ...nstance(config.hidden_act, str):             self.intermediate_act_fn = ACT2FN[config.hidden_act]         else:        ...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `intermediate_dense`

Occurrences: 2

Context: ....Dropout(config.activation_dropout)          self.intermediate_dense = nn.Linear(config.hidden_size, config.intermedia...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `intermediate_dropout`

Occurrences: 2

Context: ... config):         super().__init__()         self.intermediate_dropout = nn.Dropout(config.activation_dropout)          ...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `intermediate_size`

Occurrences: 2

Context: ...iate_dense = nn.Linear(config.hidden_size, config.intermediate_size)         if isinstance(config.hidden_act, str):  ...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `is_causal`

Occurrences: 3

Context: ... bool = False,         bias: bool = True,         is_causal: bool = False,         config: Optional[Wav2Vec2C...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `is_cross_attention`

Occurrences: 3

Context: ...attention layer         # for the decoder         is_cross_attention = key_value_states is not None          # determi...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `is_decoder`

Occurrences: 5

Context: ...heads: int,         dropout: float = 0.0,         is_decoder: bool = False,         bias: bool = True,        ...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `is_deepspeed_zero3_enabled`

Occurrences: 4

Context: ...port ACT2FN from ...integrations.deepspeed import is_deepspeed_zero3_enabled from ...integrations.fsdp import is_fsdp_managed_...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `is_fsdp_managed_module`

Occurrences: 3

Context: ...ed_zero3_enabled from ...integrations.fsdp import is_fsdp_managed_module from ...masking_utils import create_bidirectional...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `is_peft_available`

Occurrences: 3

Context: ...   cached_file,     check_torch_load_is_safe,     is_peft_available,     logging, ) from .configuration_wav2vec2 impo...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `k_proj`

Occurrences: 2

Context: ...         self.is_causal = is_causal          self.k_proj = nn.Linear(embed_dim, embed_dim, bias=bias)     ...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `kaiming_normal_`

Occurrences: 1

Context: ...f isinstance(module, nn.Conv1d):             init.kaiming_normal_(module.weight)              if module.bias is not...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `kernel_size`

Occurrences: 17

Context: ...v_dim,             self.out_conv_dim,             kernel_size=config.conv_kernel[layer_id],             stride=...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `key_states`

Occurrences: 2

Context: ... if is_cross_attention else hidden_states         key_states = self.k_proj(current_states).view(*kv_input_shap...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `key_value_states`

Occurrences: 5

Context: ...elf,         hidden_states: torch.Tensor,         key_value_states: Optional[torch.Tensor] = None,         attention...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `kv_input_shape`

Occurrences: 3

Context: ...shape = (bsz, tgt_len, -1, self.head_dim)         kv_input_shape = (bsz, src_len, -1, self.head_dim)          # ge...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `labels_mask`

Occurrences: 3

Context: ...         # when not being attended to             labels_mask = labels >= 0             target_lengths = labels...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `last_hidden_state`

Occurrences: 3

Context: ...None)         return BaseModelOutput(             last_hidden_state=hidden_states,             hidden_states=all_hidd...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `layer_id`

Occurrences: 28

Context: ...eckpointingLayer):     def __init__(self, config, layer_id=0):         super().__init__()         self.in_co...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `layer_norm`

Occurrences: 14

Context: ...    bias=config.conv_bias,         )         self.layer_norm = nn.LayerNorm(self.out_conv_dim, elementwise_aff...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `layer_norm_eps`

Occurrences: 7

Context: ...rm = nn.LayerNorm(config.conv_dim[-1], eps=config.layer_norm_eps)         self.projection = nn.Linear(config.conv_...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `layer_outputs`

Occurrences: 8

Context: ...d zero3 all gpus must run in sync                 layer_outputs = layer(                     hidden_states, atten...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `layer_weights`

Occurrences: 6

Context: ...f config.use_weighted_layer_sum:             self.layer_weights = nn.Parameter(torch.ones(num_layers) / num_layer...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `layerdrop_prob`

Occurrences: 2

Context: ...2)          for layer in self.layers:             layerdrop_prob = np.random.random()             if not self.trai...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `librispeech_asr_dummy`

Occurrences: 1

Context: ...       >>> ds = load_dataset("hf-internal-testing/librispeech_asr_dummy", "clean", split="validation")         >>> input_...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `lm_head`

Occurrences: 9

Context: ...2Vec2ForCTC):             for name, param in self.lm_head.named_parameters():                 adapter_weigh...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `load_adapter`

Occurrences: 4

Context: ...        self._init_weights(self.lm_head)      def load_adapter(self, target_lang: str, force_load=True, **kwargs...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `load_dataset`

Occurrences: 2

Context: ...negative_indices         >>> from datasets import load_dataset          >>> feature_extractor = AutoFeatureExtra...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `load_file`

Occurrences: 1

Context: ... as np import torch from safetensors.torch import load_file as safe_load_file from torch import nn from torch...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `load_state_dict`

Occurrences: 1

Context: ...[k]) for k, v in state_dict.items()}         self.load_state_dict(state_dict, strict=False)          # set target l...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `local_files_only`

Occurrences: 7

Context: ...The proxies are used on each request.             local_files_only(`bool`, *optional*, defaults to `False`):        ...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `log_probs`

Occurrences: 2

Context: ...      # ctc_loss doesn't support fp16             log_probs = nn.functional.log_softmax(logits, dim=-1, dtype...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `log_softmax`

Occurrences: 1

Context: ...upport fp16             log_probs = nn.functional.log_softmax(logits, dim=-1, dtype=torch.float32).transpose(0,...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `loss_fct`

Occurrences: 4

Context: ...= None         if labels is not None:             loss_fct = CrossEntropyLoss()             loss = loss_fct(...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `main_input_name`

Occurrences: 1

Context: ...Vec2Config     base_model_prefix = "wav2vec2"     main_input_name = "input_values"     input_modalities = "audio"  ...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `map_location`

Occurrences: 1

Context: ...                 weight_path,                     map_location="cpu",                     weights_only=True,    ...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `mapped_masked_indices`

Occurrences: 2

Context: ... = mask_time_indices[batch_idx].sum() - 1         mapped_masked_indices = sequence_length_range[mask_time_indices[batch_i...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `marginal_probs`

Occurrences: 4

Context: ...nded, probs, torch.zeros_like(probs))             marginal_probs = probs.sum(dim=0) / mask.sum()         else:    ...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `mask_extended`

Occurrences: 2

Context: ...k=None):         if mask is not None:             mask_extended = mask.flatten()[:, None, None].expand(probs.shap...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `mask_feature_indices`

Occurrences: 6

Context: ... apply SpecAugment along feature axis             mask_feature_indices = _compute_mask_indices(                 (batch_s...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `mask_feature_length`

Occurrences: 1

Context: ...ure_prob,                 mask_length=self.config.mask_feature_length,                 min_masks=self.config.mask_featu...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `mask_feature_min_masks`

Occurrences: 1

Context: ...ure_length,                 min_masks=self.config.mask_feature_min_masks,             )             mask_feature_indices =...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `mask_feature_prob`

Occurrences: 3

Context: ...         if config.mask_time_prob > 0.0 or config.mask_feature_prob > 0.0:             self.masked_spec_embed = nn.Pa...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `mask_length`

Occurrences: 25

Context: ...shape: tuple[int, int],     mask_prob: float,     mask_length: int,     attention_mask: Optional[torch.LongTens...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `mask_prob`

Occurrences: 8

Context: ...ute_mask_indices(     shape: tuple[int, int],     mask_prob: float,     mask_length: int,     attention_mask:...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `mask_time_indices`

Occurrences: 43

Context: ...s(     features_shape: tuple, num_negatives: int, mask_time_indices: Optional[np.ndarray] = None ):     """     Sampl...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `mask_time_length`

Occurrences: 1

Context: ...ime_prob,                 mask_length=self.config.mask_time_length,                 attention_mask=attention_mask,  ...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `mask_time_min_masks`

Occurrences: 1

Context: ...ntion_mask,                 min_masks=self.config.mask_time_min_masks,             )             mask_time_indices = to...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `mask_time_prob`

Occurrences: 3

Context: ...ng vector if mask prob is > 0.0         if config.mask_time_prob > 0.0 or config.mask_feature_prob > 0.0:         ...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `masked_select`

Occurrences: 1

Context: ...sk.sum(-1)             flattened_targets = labels.masked_select(labels_mask)              # ctc_loss doesn't supp...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `masked_spec_embed`

Occurrences: 3

Context: ... config.mask_feature_prob > 0.0:             self.masked_spec_embed = nn.Parameter(torch.Tensor(config.hidden_size).u...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `masking_utils`

Occurrences: 1

Context: ...ations.fsdp import is_fsdp_managed_module from ...masking_utils import create_bidirectional_mask from ...modeling...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `math`

Occurrences: 4

Context: ...he License. """PyTorch Wav2Vec2 model."""  import math import warnings from collections.abc import Calla...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `max_num_masked_span`

Occurrences: 7

Context: ...th), dtype=bool)     spec_aug_mask_idxs = []      max_num_masked_span = compute_num_masked_span(sequence_length)      i...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `mean_features`

Occurrences: 6

Context: ...ng         if attention_mask is None:             mean_features = hidden_states.mean(dim=1)             std_featu...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `min_masks`

Occurrences: 5

Context: ...tion_mask: Optional[torch.LongTensor] = None,     min_masks: int = 0, ) -> np.ndarray:     """     Computes r...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `missing_keys`

Occurrences: 4

Context: ...ict.keys()) - set(adapter_weights.keys())         missing_keys = set(adapter_weights.keys()) - set(state_dict.ke...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `model_path_or_id`

Occurrences: 7

Context: ...ors = kwargs.pop("use_safetensors", None)         model_path_or_id = self.config._name_or_path         state_dict = ...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `modeling_bert`

Occurrences: 1

Context: ...n_states   # Copied from transformers.models.bert.modeling_bert.eager_attention_forward def eager_attention_forwa...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `modeling_flash_attention_utils`

Occurrences: 1

Context: ...ng_utils import create_bidirectional_mask from ...modeling_flash_attention_utils import FlashAttentionKwargs from ...modeling_laye...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...tention_utils import FlashAttentionKwargs from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import (     BaseModelOutput,     CausalLMOutput,...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...Vec2BaseModelOutput,     XVectorOutput, ) from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel f...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `modifier_rank`

Occurrences: 1

Context: ...epspeed.zero.GatheredParameters(self.conv.weight, modifier_rank=0):                 self.conv = weight_norm(self....

[View in documentation](modeling_wav2vec2.py_docs.md)

### `named_modules`

Occurrences: 1

Context: ...ter_weights = {}         for name, module in self.named_modules():             if isinstance(module, Wav2Vec2Attn...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `named_parameters`

Occurrences: 2

Context: ...:                 for param_name, param in module.named_parameters():                     adapter_weights[".".join([...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `neg_is_pos`

Occurrences: 3

Context: ... its cosine similarity will be masked             neg_is_pos = (quantized_features == negative_quantized_featu...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `negative_features`

Occurrences: 3

Context: ...      target_features: torch.FloatTensor,         negative_features: torch.FloatTensor,         predicted_features: t...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `negative_quantized_features`

Occurrences: 5

Context: ...ative quantized vectors BTC => (BxT)C             negative_quantized_features = quantized_features.view(-1, hidden_size)[      ...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `new_zeros`

Occurrences: 1

Context: ...=-1)             codevector_probs = hidden_states.new_zeros(hidden_states.shape).scatter_(                 -1...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `no_grad`

Occurrences: 2

Context: ...= True     _supports_flex_attn = True      @torch.no_grad()     def _init_weights(self, module):         ""...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `non_padded_lengths`

Occurrences: 2

Context: ... able to run         # on inference mode.         non_padded_lengths = attention_mask.cumsum(dim=-1)[:, -1]          o...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `norm_hidden_states`

Occurrences: 3

Context: ...hidden states are needed for quantization         norm_hidden_states = self.layer_norm(hidden_states)         hidden_s...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `norm_weights`

Occurrences: 6

Context: ...s = torch.stack(hidden_states, dim=1)             norm_weights = nn.functional.softmax(self.layer_weights, dim=-...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `num_adapter_layers`

Occurrences: 2

Context: ...av2Vec2AdapterLayer(config) for _ in range(config.num_adapter_layers))         self.layerdrop = config.layerdrop      ...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `num_attention_heads`

Occurrences: 2

Context: ...=config.hidden_size,             num_heads=config.num_attention_heads,             dropout=config.attention_dropout,   ...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `num_channels`

Occurrences: 1

Context: ...norm = nn.GroupNorm(num_groups=self.out_conv_dim, num_channels=self.out_conv_dim, affine=True)      def forward(...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `num_codevector_groups`

Occurrences: 3

Context: ...per().__init__()         self.num_groups = config.num_codevector_groups         self.num_vars = config.num_codevectors_pe...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `num_codevectors`

Occurrences: 3

Context: ... compute diversity loss: \mathbf{L}_d             num_codevectors = self.config.num_codevectors_per_group * self.co...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `num_codevectors_per_group`

Occurrences: 2

Context: ..._codevector_groups         self.num_vars = config.num_codevectors_per_group          if config.codevector_dim % self.num_grou...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `num_conv_pos_embedding_groups`

Occurrences: 1

Context: ...nv_pos_embeddings // 2,             groups=config.num_conv_pos_embedding_groups,         )          weight_norm = nn.utils.weight...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `num_conv_pos_embeddings`

Occurrences: 5

Context: ...onfig.hidden_size,             kernel_size=config.num_conv_pos_embeddings,             padding=config.num_conv_pos_embeddin...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `num_feat_extract_layers`

Occurrences: 2

Context: ...yer(config, layer_id=i + 1) for i in range(config.num_feat_extract_layers - 1)             ]         elif config.feat_extra...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `num_groups`

Occurrences: 11

Context: ...tivation]          self.layer_norm = nn.GroupNorm(num_groups=self.out_conv_dim, num_channels=self.out_conv_dim...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `num_heads`

Occurrences: 10

Context: ...__(         self,         embed_dim: int,         num_heads: int,         dropout: float = 0.0,         is_de...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `num_hidden_layers`

Occurrences: 5

Context: ...av2Vec2EncoderLayer(config) for _ in range(config.num_hidden_layers)])         self.gradient_checkpointing = False   ...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `num_labels`

Occurrences: 22

Context: ...r = nn.Linear(config.classifier_proj_size, config.num_labels)          # Initialize weights and apply final pr...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `num_layers`

Occurrences: 9

Context: ...    self.wav2vec2 = Wav2Vec2Model(config)         num_layers = config.num_hidden_layers + 1  # transformer lay...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `num_masked`

Occurrences: 1

Context: ...quence_length // mask_length          # make sure num_masked span is also <= input_length - (mask_length - 1) ...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `num_masked_span`

Occurrences: 11

Context: ...ompute how many spans should be masked"""         num_masked_span = int(mask_prob * input_length / mask_length + ep...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `num_negatives`

Occurrences: 10

Context: ...mple_negative_indices(     features_shape: tuple, num_negatives: int, mask_time_indices: Optional[np.ndarray] = N...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `num_pad_remove`

Occurrences: 3

Context: ...eddings):         super().__init__()         self.num_pad_remove = 1 if num_conv_pos_embeddings % 2 == 0 else 0   ...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `num_vars`

Occurrences: 4

Context: ...roups = config.num_codevector_groups         self.num_vars = config.num_codevectors_per_group          if co...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `numpy`

Occurrences: 4

Context: ...aclass from typing import Optional, Union  import numpy as np import torch from safetensors.torch import ...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `one_hot`

Occurrences: 1

Context: ...eta - self.margin          onehot = nn.functional.one_hot(labels, self.num_labels)         logits = self.sc...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `ones_like`

Occurrences: 1

Context: ...ion_mask if attention_mask is not None else torch.ones_like(input_values, dtype=torch.long)             )    ...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `out_conv_dim`

Occurrences: 12

Context: ...layer_id - 1] if layer_id > 0 else 1         self.out_conv_dim = config.conv_dim[layer_id]          self.conv = ...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `out_proj`

Occurrences: 2

Context: ...ear(embed_dim, embed_dim, bias=bias)         self.out_proj = nn.Linear(embed_dim, embed_dim, bias=bias)     ...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `output_attentions`

Occurrences: 46

Context: ...tion_mask: Optional[torch.Tensor] = None,         output_attentions: Optional[bool] = False,         # TODO: we need ...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `output_dense`

Occurrences: 2

Context: ...rmediate_act_fn = config.hidden_act          self.output_dense = nn.Linear(config.intermediate_size, config.hidd...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `output_dropout`

Occurrences: 2

Context: ...termediate_size, config.hidden_size)         self.output_dropout = nn.Dropout(config.hidden_dropout)      def forw...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `output_embeddings`

Occurrences: 4

Context: ...t([mean_features, std_features], dim=-1)          output_embeddings = self.feature_extractor(statistic_pooling)      ...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `output_hidden_size`

Occurrences: 9

Context: ...might need to be down-projected         if config.output_hidden_size != config.hidden_size:             self.proj = nn...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `output_hidden_states`

Occurrences: 39

Context: ...         output_attentions: bool = False,         output_hidden_states: bool = False,         return_dict: bool = True, ...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `output_lengths`

Occurrences: 4

Context: ...s = attention_mask.cumsum(dim=-1)[:, -1]          output_lengths = self._get_feat_extract_output_lengths(non_padde...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `pad_token_id`

Occurrences: 1

Context: ...et_lengths,                     blank=self.config.pad_token_id,                     reduction=self.config.ctc_lo...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `padding_mask`

Occurrences: 3

Context: ...dden_states.mean(dim=1)         else:             padding_mask = self._get_feature_vector_attention_mask(hidden_...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `param_name`

Occurrences: 2

Context: ...e, Wav2Vec2AttnAdapterLayer):                 for param_name, param in module.named_parameters():             ...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `peft.tuners.lora`

Occurrences: 1

Context: ...         if is_peft_available():             from peft.tuners.lora import LoraLayer          if is_peft_available():...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `pooled_output`

Occurrences: 3

Context: ...s)         if attention_mask is None:             pooled_output = hidden_states.mean(dim=1)         else:        ...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `pos_conv_embed`

Occurrences: 4

Context: ...nit__()         self.config = config         self.pos_conv_embed = Wav2Vec2PositionalConvEmbedding(config)        ...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `position_embeddings`

Occurrences: 4

Context: ...attention_mask=attention_mask,         )          position_embeddings = self.pos_conv_embed(hidden_states)         hidd...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `positive_feature`

Occurrences: 1

Context: ...ilarity as the distance measure between         `[positive_feature, negative_features]` and `[predicted_features]`. ...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `post_init`

Occurrences: 7

Context: ...e weights and apply final processing         self.post_init()      def freeze_feature_encoder(self):         ...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `pr_number`

Occurrences: 1

Context: ...made on the Hub, you can pass `revision="refs/pr/<pr_number>"`.                  </Tip>              mirror (...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `predicted_features`

Occurrences: 3

Context: ...    negative_features: torch.FloatTensor,         predicted_features: torch.FloatTensor,         temperature: float = ...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ... ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...utils import (     ModelOut...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `proj_codevector_dim`

Occurrences: 8

Context: ...r` of shape `(batch_size, sequence_length, config.proj_codevector_dim)`):         Hidden-states of the model projected ...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `proj_layer_norm`

Occurrences: 4

Context: ...size, config.output_hidden_size)             self.proj_layer_norm = nn.LayerNorm(config.output_hidden_size)        ...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `project_hid`

Occurrences: 3

Context: ...dule, Wav2Vec2ForPreTraining):             module.project_hid.reset_parameters()             module.project_q.r...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `project_q`

Occurrences: 4

Context: ...project_hid.reset_parameters()             module.project_q.reset_parameters()         # gumbel softmax requi...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `projected_quantized_states`

Occurrences: 5

Context: ...he masked         projected quantized states.     projected_quantized_states (`torch.FloatTensor` of shape `(batch_size, seque...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `projected_states`

Occurrences: 5

Context: ...r](https://huggingface.co/papers/2006.11477).     projected_states (`torch.FloatTensor` of shape `(batch_size, seque...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `put_along_axis`

Occurrences: 1

Context: ..._length - 1      # scatter indices to mask     np.put_along_axis(spec_aug_mask, spec_aug_mask_idxs, 1, -1)      re...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `q_input_shape`

Occurrences: 2

Context: ...pe[1] if is_cross_attention else tgt_len          q_input_shape = (bsz, tgt_len, -1, self.head_dim)         kv_in...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `q_proj`

Occurrences: 2

Context: ...ear(embed_dim, embed_dim, bias=bias)         self.q_proj = nn.Linear(embed_dim, embed_dim, bias=bias)     ...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `quantized_features`

Occurrences: 12

Context: ...on_mask, add_adapter=False             )          quantized_features, codevector_perplexity = self.quantizer(         ...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `query_states`

Occurrences: 2

Context: ... self.head_dim)          # get query proj         query_states = self.q_proj(hidden_states).view(*q_input_shape)...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `raw_sequence_length`

Occurrences: 2

Context: ... # compute masked indices         >>> batch_size, raw_sequence_length = input_values.shape         >>> sequence_length ...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `register_external_parameter`

Occurrences: 2

Context: ...v = self.conv.weight_v             deepspeed.zero.register_external_parameter(self, weight_v)             deepspeed.zero.regist...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `requires_grad`

Occurrences: 7

Context: ...for param in self.parameters():             param.requires_grad = False         self._requires_grad = False      ...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `reset_parameters`

Occurrences: 2

Context: ...c2ForPreTraining):             module.project_hid.reset_parameters()             module.project_q.reset_parameters()...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `return_dict`

Occurrences: 53

Context: ...      output_hidden_states: bool = False,         return_dict: bool = True,     ):         all_hidden_states = ...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...lues = feature_extractor(ds[0]["audio"]["array"], return_tensors="pt").input_values  # Batch size 1          >>> #...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `rounding_mode`

Occurrences: 1

Context: ...urn torch.div(input_length - kernel_size, stride, rounding_mode="floor") + 1          for kernel_size, stride in ...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `safe_load_file`

Occurrences: 2

Context: ... torch from safetensors.torch import load_file as safe_load_file from torch import nn from torch.nn import CrossEn...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `safetensors.torch`

Occurrences: 1

Context: ...onal, Union  import numpy as np import torch from safetensors.torch import load_file as safe_load_file from torch imp...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `sample_negative_indices`

Occurrences: 3

Context: ...t):     r"""     loss (*optional*, returned when `sample_negative_indices` are passed, `torch.FloatTensor` of shape `(1,)`)...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `sampled_indices`

Occurrences: 4

Context: ...+ 1)[:, None], (high + 1, num_negatives))         sampled_indices = np.random.randint(0, high, size=(high + 1, num_...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `sampled_negative_indices`

Occurrences: 13

Context: ...random vector indices from the same utterance     sampled_negative_indices = np.zeros(shape=(batch_size, sequence_length, nu...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `sequence_length`

Occurrences: 44

Context: ...tates (`torch.FloatTensor` of shape `(batch_size, sequence_length, config.proj_codevector_dim)`):         Hidden-st...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `sequence_length_range`

Occurrences: 2

Context: ...themselves, repeat them `num_negatives` times     sequence_length_range = np.arange(sequence_length)      # get `num_nega...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `set_gumbel_temperature`

Occurrences: 1

Context: ...inal processing         self.post_init()      def set_gumbel_temperature(self, temperature: int):         """         Set ...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `set_target_lang`

Occurrences: 1

Context: ...specific language         >>> processor.tokenizer.set_target_lang("spa")         >>> model.load_adapter("spa")     ...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `skip_the_layer`

Occurrences: 6

Context: ...dropout_probability = torch.rand([])              skip_the_layer = self.training and dropout_probability < self.co...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `spec_aug_mask`

Occurrences: 4

Context: ..._size)]     )      # SpecAugment mask to fill     spec_aug_mask = np.zeros((batch_size, sequence_length), dtype=b...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `spec_aug_mask_idx`

Occurrences: 6

Context: ...th)          # get random indices to mask         spec_aug_mask_idx = np.random.choice(             np.arange(input_l...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `spec_aug_mask_idxs`

Occurrences: 14

Context: ...os((batch_size, sequence_length), dtype=bool)     spec_aug_mask_idxs = []      max_num_masked_span = compute_num_maske...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `src_len`

Occurrences: 2

Context: ...  bsz, tgt_len = hidden_states.shape[:-1]         src_len = key_value_states.shape[1] if is_cross_attention...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `state_dict`

Occurrences: 10

Context: ...el_path_or_id = self.config._name_or_path         state_dict = None          # 1. Let's first try loading a sa...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `statistic_pooling`

Occurrences: 2

Context: ... std_features = torch.stack(std_features)         statistic_pooling = torch.cat([mean_features, std_features], dim=-1...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `std_features`

Occurrences: 6

Context: ..._features = hidden_states.mean(dim=1)             std_features = hidden_states.std(dim=1)         else:         ...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ..."input_values"     input_modalities = "audio"     supports_gradient_checkpointing = True     _supports_flash_attn = True     _suppo...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `synced_gpus`

Occurrences: 5

Context: ...den_states = self.dropout(hidden_states)          synced_gpus = is_deepspeed_zero3_enabled() or is_fsdp_managed...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `target_features`

Occurrences: 5

Context: ...ethod     def compute_contrastive_logits(         target_features: torch.FloatTensor,         negative_features: to...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `target_lang`

Occurrences: 27

Context: ...weights(self.lm_head)      def load_adapter(self, target_lang: str, force_load=True, **kwargs):         r"""   ...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `target_length`

Occurrences: 2

Context: ...labels (`torch.LongTensor` of shape `(batch_size, target_length)`, *optional*):             Labels for connection...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `target_lengths`

Occurrences: 2

Context: ...            labels_mask = labels >= 0             target_lengths = labels_mask.sum(-1)             flattened_targe...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `target_vocab_size`

Occurrences: 4

Context: ...    # make sure now vocab size is correct         target_vocab_size = state_dict["lm_head.weight"].shape[0]         i...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `tdnn_dilation`

Occurrences: 1

Context: ...n_kernel[layer_id]         self.dilation = config.tdnn_dilation[layer_id]          self.kernel = nn.Linear(self.i...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `tdnn_dim`

Occurrences: 6

Context: ...er().__init__()         self.in_conv_dim = config.tdnn_dim[layer_id - 1] if layer_id > 0 else config.tdnn_di...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `tdnn_kernel`

Occurrences: 2

Context: ...n_dim[layer_id]         self.kernel_size = config.tdnn_kernel[layer_id]         self.dilation = config.tdnn_dil...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `tdnn_layer`

Occurrences: 2

Context: ...ates = self.projector(hidden_states)          for tdnn_layer in self.tdnn:             hidden_states = tdnn_la...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `tdnn_layers`

Occurrences: 2

Context: ...(config.hidden_size, config.tdnn_dim[0])          tdnn_layers = [TDNNLayer(config, i) for i in range(len(config...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `tdnn_output_lengths`

Occurrences: 2

Context: ...ut_lengths(attention_mask.sum(dim=1))             tdnn_output_lengths = self._get_tdnn_output_lengths(feat_extract_outp...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `tgt_len`

Occurrences: 4

Context: ...ne          # determine input shapes         bsz, tgt_len = hidden_states.shape[:-1]         src_len = key_...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `tie_weights`

Occurrences: 3

Context: ...inal processing         self.post_init()      def tie_weights(self, missing_keys=None):         """         Thi...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `torch`

Occurrences: 136

Context: ...import Optional, Union  import numpy as np import torch from safetensors.torch import load_file as safe_l...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `torch.nn`

Occurrences: 3

Context: ..._file as safe_load_file from torch import nn from torch.nn import CrossEntropyLoss  from ... import initiali...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `transformer_features`

Occurrences: 5

Context: ...atures (including masked) to final vq dim         transformer_features = self.project_hid(outputs[0])          # 2. quan...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `transformers`

Occurrences: 5

Context: ...hidden_states, norm_hidden_states   # Copied from transformers.models.bert.modeling_bert.eager_attention_forward...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `transformers.models.bert.modeling_bert.eager_attention_forward`

Occurrences: 1

Context: ...hidden_states, norm_hidden_states   # Copied from transformers.models.bert.modeling_bert.eager_attention_forward def eager_attention_forward(     module: nn.Modul...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `transformers.models.wav2vec2.modeling_wav2vec2`

Occurrences: 1

Context: ...xtractor, Wav2Vec2ForPreTraining         >>> from transformers.models.wav2vec2.modeling_wav2vec2 import _compute_mask_indices, _sample_negative_in...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `type_as`

Occurrences: 2

Context: ...(), tau=self.temperature, hard=True             ).type_as(hidden_states)              # compute perplexity ...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `typing`

Occurrences: 1

Context: ...t Callable from dataclasses import dataclass from typing import Optional, Union  import numpy as np import...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `unexpected_keys`

Occurrences: 3

Context: ...   adapter_weights = self._get_adapters()         unexpected_keys = set(state_dict.keys()) - set(adapter_weights.ke...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `use_return_dict`

Occurrences: 7

Context: ..._dict if return_dict is not None else self.config.use_return_dict          extract_features = self.feature_extracto...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `use_safetensors`

Occurrences: 5

Context: ...  revision = kwargs.pop("revision", None)         use_safetensors = kwargs.pop("use_safetensors", None)         mod...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `use_weighted_layer_sum`

Occurrences: 9

Context: ...ormer layers + input embeddings         if config.use_weighted_layer_sum:             self.layer_weights = nn.Parameter(to...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `v_proj`

Occurrences: 2

Context: ...ear(embed_dim, embed_dim, bias=bias)         self.v_proj = nn.Linear(embed_dim, embed_dim, bias=bias)     ...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `value_states`

Occurrences: 2

Context: ...es).view(*kv_input_shape).transpose(1, 2)         value_states = self.v_proj(current_states).view(*kv_input_shap...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `vocab_size`

Occurrences: 13

Context: ...pe[0]         if target_vocab_size != self.config.vocab_size:             self.lm_head = nn.Linear(           ...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `warnings`

Occurrences: 3

Context: ..."""PyTorch Wav2Vec2 model."""  import math import warnings from collections.abc import Callable from datacla...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `weight_g`

Occurrences: 4

Context: ...r(self.conv, "parametrizations"):                 weight_g = self.conv.parametrizations.weight.original0    ...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `weight_norm`

Occurrences: 7

Context: ...num_conv_pos_embedding_groups,         )          weight_norm = nn.utils.weight_norm         if hasattr(nn.util...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `weight_path`

Occurrences: 6

Context: ...at(target_lang)              try:                 weight_path = cached_file(                     model_path_or_...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `weight_proj`

Occurrences: 4

Context: ...or_dim // self.num_groups)         )         self.weight_proj = nn.Linear(config.conv_dim[-1], self.num_groups ...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `weight_v`

Occurrences: 4

Context: ...parametrizations.weight.original0                 weight_v = self.conv.parametrizations.weight.original1    ...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `weights_only`

Occurrences: 1

Context: ...          map_location="cpu",                     weights_only=True,                 )              except OSErr...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `xvector_output_dim`

Occurrences: 4

Context: ...actor = nn.Linear(config.tdnn_dim[-1] * 2, config.xvector_output_dim)         self.classifier = nn.Linear(config.xvect...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `zero_infinity`

Occurrences: 1

Context: ...lf.config.ctc_loss_reduction,                     zero_infinity=self.config.ctc_zero_infinity,                 ) ...

[View in documentation](modeling_wav2vec2.py_docs.md)

### `zeros_like`

Occurrences: 1

Context: ...  probs = torch.where(mask_extended, probs, torch.zeros_like(probs))             marginal_probs = probs.sum(di...

[View in documentation](modeling_wav2vec2.py_docs.md)

