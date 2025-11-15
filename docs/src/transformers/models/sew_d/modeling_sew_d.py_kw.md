# Keywords: modeling_sew_d.py

**File**: `src/transformers/models/sew_d/modeling_sew_d.py`
**Keywords extracted**: 365

---

## Keyword Index

### `ACT2FN`

Occurrences: 9

Context: ...initialization as init from ...activations import ACT2FN from ...integrations.deepspeed import is_deepspee...

[View in documentation](modeling_sew_d.py_docs.md)

### `AutoProcessor`

Occurrences: 1

Context: ...  To prepare the array into `input_values`, the [`AutoProcessor`] should be used for padding and conversion      ...

[View in documentation](modeling_sew_d.py_docs.md)

### `BaseModelOutput`

Occurrences: 5

Context: ...heckpointingLayer from ...modeling_outputs import BaseModelOutput, CausalLMOutput, SequenceClassifierOutput from .....

[View in documentation](modeling_sew_d.py_docs.md)

### `BertConfig`

Occurrences: 1

Context: ... new model. The schema is similar to             *BertConfig*, for more details, please refer [`DebertaV2Confi...

[View in documentation](modeling_sew_d.py_docs.md)

### `BertEncoder`

Occurrences: 1

Context: ...EWDTransformerEncoder(nn.Module):     """Modified BertEncoder with relative position bias support"""      def _...

[View in documentation](modeling_sew_d.py_docs.md)

### `BertIntermediate`

Occurrences: 1

Context: ...opied from transformers.models.bert.modeling_bert.BertIntermediate with Bert->SEWD class SEWDIntermediate(nn.Module)...

[View in documentation](modeling_sew_d.py_docs.md)

### `BoolTensor`

Occurrences: 2

Context: ...ntion(Q,K,V)*              attention_mask (`torch.BoolTensor`):                 An attention mask matrix of sh...

[View in documentation](modeling_sew_d.py_docs.md)

### `CheckerError`

Occurrences: 1

Context: ...    # opset_version < 12, export will fail with a CheckerError.         # Once https://github.com/pytorch/pytorc...

[View in documentation](modeling_sew_d.py_docs.md)

### `ContextPooler`

Occurrences: 1

Context: ...den_states)          return hidden_states   class ContextPooler(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_sew_d.py_docs.md)

### `ConvLayer`

Occurrences: 2

Context: ...    else:             return layer_output   class ConvLayer(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_sew_d.py_docs.md)

### `CrossEntropyLoss`

Occurrences: 2

Context: ...t torch from torch import nn from torch.nn import CrossEntropyLoss, LayerNorm  from ... import initialization as ini...

[View in documentation](modeling_sew_d.py_docs.md)

### `DisentangledSelfAttention`

Occurrences: 2

Context: ...nput_tensor)         return hidden_states   class DisentangledSelfAttention(nn.Module):     """     Disentangled self-attenti...

[View in documentation](modeling_sew_d.py_docs.md)

### `DropoutContext`

Occurrences: 6

Context: ...al_context):     if not isinstance(local_context, DropoutContext):         dropout = local_context         mask = ...

[View in documentation](modeling_sew_d.py_docs.md)

### `FloatTensor`

Occurrences: 8

Context: ...          Args:             hidden_states (`torch.FloatTensor`):                 Input states to the module usu...

[View in documentation](modeling_sew_d.py_docs.md)

### `GatheredParameters`

Occurrences: 3

Context: ...import deepspeed              with deepspeed.zero.GatheredParameters(self.conv.weight, modifier_rank=0):              ...

[View in documentation](modeling_sew_d.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 5

Context: ...peed_zero3_enabled from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutput, ...

[View in documentation](modeling_sew_d.py_docs.md)

### `GroupNorm`

Occurrences: 2

Context: ...extract_activation]          self.layer_norm = nn.GroupNorm(num_groups=self.out_conv_dim, num_channels=self.o...

[View in documentation](modeling_sew_d.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ... coding=utf-8 # Copyright 2021 ASAPP Inc. and the HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modeling_sew_d.py_docs.md)

### `IntTensor`

Occurrences: 1

Context: ...sor that will apply softmax.         mask (`torch.IntTensor`):             The mask matrix where 0 indicate t...

[View in documentation](modeling_sew_d.py_docs.md)

### `LayerNorm`

Occurrences: 16

Context: ... import nn from torch.nn import CrossEntropyLoss, LayerNorm  from ... import initialization as init from ...a...

[View in documentation](modeling_sew_d.py_docs.md)

### `LongTensor`

Occurrences: 8

Context: ...k_length: int,     attention_mask: Optional[torch.LongTensor] = None,     min_masks: int = 0, ) -> np.ndarray:...

[View in documentation](modeling_sew_d.py_docs.md)

### `ModuleList`

Occurrences: 2

Context: ...er']"             )         self.conv_layers = nn.ModuleList(conv_layers)         self.gradient_checkpointing ...

[View in documentation](modeling_sew_d.py_docs.md)

### `Optional`

Occurrences: 24

Context: ...ollections.abc import Sequence from typing import Optional, Union  import numpy as np import torch from torc...

[View in documentation](modeling_sew_d.py_docs.md)

### `PreTrainedModel`

Occurrences: 4

Context: ...nceClassifierOutput from ...modeling_utils import PreTrainedModel from ...pytorch_utils import softmax_backward_dat...

[View in documentation](modeling_sew_d.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch SEW model."""  import math from collections.abc i...

[View in documentation](modeling_sew_d.py_docs.md)

### `SEWDAttention`

Occurrences: 2

Context: ...type=p2c_att.dtype)          return score   class SEWDAttention(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_sew_d.py_docs.md)

### `SEWDConfig`

Occurrences: 3

Context: ...cstring, logging from .configuration_sew_d import SEWDConfig   logger = logging.get_logger(__name__)  _HIDDEN_...

[View in documentation](modeling_sew_d.py_docs.md)

### `SEWDEncoder`

Occurrences: 2

Context: ...ates, attentions=all_attentions         )   class SEWDEncoder(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_sew_d.py_docs.md)

### `SEWDFeatureEncoder`

Occurrences: 2

Context: ....Wav2Vec2FeatureEncoder with Wav2Vec2->SEWD class SEWDFeatureEncoder(nn.Module):     """Construct the features from ra...

[View in documentation](modeling_sew_d.py_docs.md)

### `SEWDForCTC`

Occurrences: 4

Context: ...Vec2->SEWD, wav2vec2->sew_d, WAV2VEC2->SEWD class SEWDForCTC(SEWDPreTrainedModel):     def __init__(self, conf...

[View in documentation](modeling_sew_d.py_docs.md)

### `SEWDForSequenceClassification`

Occurrences: 2

Context: ...Vec2->SEWD, wav2vec2->sew_d, WAV2VEC2->SEWD class SEWDForSequenceClassification(SEWDPreTrainedModel):     def __init__(self, conf...

[View in documentation](modeling_sew_d.py_docs.md)

### `SEWDGroupNormConvLayer`

Occurrences: 2

Context: ...2Vec2GroupNormConvLayer with Wav2Vec2->SEWD class SEWDGroupNormConvLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_sew_d.py_docs.md)

### `SEWDIntermediate`

Occurrences: 2

Context: ...eling_bert.BertIntermediate with Bert->SEWD class SEWDIntermediate(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_sew_d.py_docs.md)

### `SEWDLayer`

Occurrences: 2

Context: ...nput_tensor)         return hidden_states   class SEWDLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_sew_d.py_docs.md)

### `SEWDLayerNormConvLayer`

Occurrences: 2

Context: ...2Vec2LayerNormConvLayer with Wav2Vec2->SEWD class SEWDLayerNormConvLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_sew_d.py_docs.md)

### `SEWDModel`

Occurrences: 4

Context: ...EWD, layer_norm_eps->feature_layer_norm_eps class SEWDModel(SEWDPreTrainedModel):     def __init__(self, conf...

[View in documentation](modeling_sew_d.py_docs.md)

### `SEWDNoLayerNormConvLayer`

Occurrences: 2

Context: ...ec2NoLayerNormConvLayer with Wav2Vec2->SEWD class SEWDNoLayerNormConvLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_sew_d.py_docs.md)

### `SEWDOutput`

Occurrences: 2

Context: ...dden_states)         return hidden_states   class SEWDOutput(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_sew_d.py_docs.md)

### `SEWDPositionalConvEmbedding`

Occurrences: 3

Context: ...w.SEWPositionalConvEmbedding with SEW->SEWD class SEWDPositionalConvEmbedding(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_sew_d.py_docs.md)

### `SEWDPreTrainedModel`

Occurrences: 5

Context: ...uts.attentions,         )   @auto_docstring class SEWDPreTrainedModel(PreTrainedModel):     config: SEWDConfig     base...

[View in documentation](modeling_sew_d.py_docs.md)

### `SEWDSamePadLayer`

Occurrences: 2

Context: ...nv, name="weight", dim=2)          self.padding = SEWDSamePadLayer(config.num_conv_pos_embeddings)         self.acti...

[View in documentation](modeling_sew_d.py_docs.md)

### `SEWDSelfOutput`

Occurrences: 2

Context: ...  else:             return self.drop_prob   class SEWDSelfOutput(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_sew_d.py_docs.md)

### `SEWDTransformerEncoder`

Occurrences: 2

Context: ... input_mask          return output_states   class SEWDTransformerEncoder(nn.Module):     """Modified BertEncoder with rela...

[View in documentation](modeling_sew_d.py_docs.md)

### `SEWDUpsampling`

Occurrences: 2

Context: ...w.modeling_sew.SEWUpsampling with SEW->SEWD class SEWDUpsampling(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_sew_d.py_docs.md)

### `Sequence`

Occurrences: 4

Context: ...odel."""  import math from collections.abc import Sequence from typing import Optional, Union  import numpy ...

[View in documentation](modeling_sew_d.py_docs.md)

### `SequenceClassifierOutput`

Occurrences: 3

Context: ...g_outputs import BaseModelOutput, CausalLMOutput, SequenceClassifierOutput from ...modeling_utils import PreTrainedModel fro...

[View in documentation](modeling_sew_d.py_docs.md)

### `SpecAugment`

Occurrences: 6

Context: ... mask spans for a given shape. Used to implement [SpecAugment: A Simple Data Augmentation Method for     ASR](h...

[View in documentation](modeling_sew_d.py_docs.md)

### `StableDropout`

Occurrences: 6

Context: ...config.pooler_hidden_size)         self.dropout = StableDropout(config.pooler_dropout)         self.config = conf...

[View in documentation](modeling_sew_d.py_docs.md)

### `ValueError`

Occurrences: 9

Context: ...th = shape      if mask_length < 1:         raise ValueError("`mask_length` has to be bigger than 0.")      if...

[View in documentation](modeling_sew_d.py_docs.md)

### `XDropout`

Occurrences: 2

Context: ....scale = 1         self.reuse_mask = True   class XDropout(torch.autograd.Function):     """Optimized dropou...

[View in documentation](modeling_sew_d.py_docs.md)

### `XSoftmax`

Occurrences: 4

Context: ...):         return self.config.hidden_size   class XSoftmax(torch.autograd.Function):     """     Masked Soft...

[View in documentation](modeling_sew_d.py_docs.md)

### `__init__`

Occurrences: 43

Context: ...ormConvLayer(GradientCheckpointingLayer):     def __init__(self, config, layer_id=0):         super().__init...

[View in documentation](modeling_sew_d.py_docs.md)

### `_compute_mask_indices`

Occurrences: 4

Context: ...om transformers.models.wav2vec2.modeling_wav2vec2._compute_mask_indices def _compute_mask_indices(     shape: tuple[int, ...

[View in documentation](modeling_sew_d.py_docs.md)

### `_conv_out_length`

Occurrences: 2

Context: ...the convolutional layers         """          def _conv_out_length(input_length, kernel_size, stride):             #...

[View in documentation](modeling_sew_d.py_docs.md)

### `_freeze_parameters`

Occurrences: 3

Context: ...False         self._requires_grad = True      def _freeze_parameters(self):         for param in self.parameters():   ...

[View in documentation](modeling_sew_d.py_docs.md)

### `_get_feat_extract_output_lengths`

Occurrences: 3

Context: ...ne:             init.zeros_(module.bias)      def _get_feat_extract_output_lengths(self, input_lengths: Union[torch.LongTensor, int]...

[View in documentation](modeling_sew_d.py_docs.md)

### `_get_feature_vector_attention_mask`

Occurrences: 3

Context: ...e, stride)          return input_lengths      def _get_feature_vector_attention_mask(self, feature_vector_length: int, attention_mask:...

[View in documentation](modeling_sew_d.py_docs.md)

### `_init_weights`

Occurrences: 1

Context: ...heckpointing = True      @torch.no_grad()     def _init_weights(self, module):         """Initialize the weights"...

[View in documentation](modeling_sew_d.py_docs.md)

### `_mask_hidden_states`

Occurrences: 3

Context: ...s.models.wav2vec2.modeling_wav2vec2.Wav2Vec2Model._mask_hidden_states     def _mask_hidden_states(         self,       ...

[View in documentation](modeling_sew_d.py_docs.md)

### `abs_pos`

Occurrences: 3

Context: ...sign(relative_pos)     mid = bucket_size // 2     abs_pos = torch.where(         (relative_pos < mid) & (re...

[View in documentation](modeling_sew_d.py_docs.md)

### `activation_dropout`

Occurrences: 3

Context: ...orm_eps)         self.dropout = nn.Dropout(config.activation_dropout)      def forward(self, hidden_states, input_tens...

[View in documentation](modeling_sew_d.py_docs.md)

### `adapter_attn_dim`

Occurrences: 3

Context: ...target_lang is not None and getattr(self.config, "adapter_attn_dim", None) is None:             raise ValueError(f"C...

[View in documentation](modeling_sew_d.py_docs.md)

### `add_adapter`

Occurrences: 5

Context: ...    config.output_hidden_size if hasattr(config, "add_adapter") and config.add_adapter else config.hidden_size ...

[View in documentation](modeling_sew_d.py_docs.md)

### `all_attentions`

Occurrences: 5

Context: ...es = () if output_hidden_states else None         all_attentions = () if output_attentions else None          if i...

[View in documentation](modeling_sew_d.py_docs.md)

### `all_head_size`

Occurrences: 8

Context: ...on_head_size", _attention_head_size)         self.all_head_size = self.num_attention_heads * self.attention_head_...

[View in documentation](modeling_sew_d.py_docs.md)

### `all_hidden_states`

Occurrences: 7

Context: ...dden_states, query_states, relative_pos)          all_hidden_states = () if output_hidden_states else None         al...

[View in documentation](modeling_sew_d.py_docs.md)

### `apply_spec_augment`

Occurrences: 2

Context: ...apers/1904.08779).         """          # `config.apply_spec_augment` can set masking to False         if not getattr(...

[View in documentation](modeling_sew_d.py_docs.md)

### `att_m`

Occurrences: 2

Context: ...output_attentions:                 output_states, att_m = output_states              if i == 0 and self.c...

[View in documentation](modeling_sew_d.py_docs.md)

### `att_matrix`

Occurrences: 4

Context: ...   if output_attentions:             self_output, att_matrix = self_output         if query_states is None:   ...

[View in documentation](modeling_sew_d.py_docs.md)

### `att_span`

Occurrences: 6

Context: ... dim 2 or 3 or 4. {relative_pos.dim()}")          att_span = self.pos_ebd_size         relative_pos = relati...

[View in documentation](modeling_sew_d.py_docs.md)

### `attention_dropout`

Occurrences: 1

Context: ...ize)          self.dropout = StableDropout(config.attention_dropout)      def transpose_for_scores(self, x, attention...

[View in documentation](modeling_sew_d.py_docs.md)

### `attention_head_size`

Occurrences: 3

Context: ...n_size // config.num_attention_heads         self.attention_head_size = getattr(config, "attention_head_size", _attenti...

[View in documentation](modeling_sew_d.py_docs.md)

### `attention_heads`

Occurrences: 2

Context: ...n_dropout)      def transpose_for_scores(self, x, attention_heads):         new_x_shape = x.size()[:-1] + (attentio...

[View in documentation](modeling_sew_d.py_docs.md)

### `attention_ids`

Occurrences: 2

Context: ...lengths // self.config.squeeze_factor             attention_ids = (                 torch.arange(0, max_encoder_l...

[View in documentation](modeling_sew_d.py_docs.md)

### `attention_mask`

Occurrences: 68

Context: ...,     mask_prob: float,     mask_length: int,     attention_mask: Optional[torch.LongTensor] = None,     min_masks...

[View in documentation](modeling_sew_d.py_docs.md)

### `attention_output`

Occurrences: 8

Context: ...             query_states = hidden_states         attention_output = self.output(self_output, query_states)         ...

[View in documentation](modeling_sew_d.py_docs.md)

### `attention_probs`

Occurrences: 7

Context: ...      # bsz x height x length x dimension         attention_probs = XSoftmax.apply(attention_scores, attention_mask...

[View in documentation](modeling_sew_d.py_docs.md)

### `attention_scores`

Occurrences: 8

Context: ...e(-1), dtype=torch.float) * scale_factor)         attention_scores = torch.bmm(query_layer, key_layer.transpose(-1, ...

[View in documentation](modeling_sew_d.py_docs.md)

### `auto_docstring`

Occurrences: 8

Context: ...import softmax_backward_data from ...utils import auto_docstring, logging from .configuration_sew_d import SEWDCon...

[View in documentation](modeling_sew_d.py_docs.md)

### `backward`

Occurrences: 2

Context: ...         return output      @staticmethod     def backward(ctx, grad_output):         (output,) = ctx.saved_...

[View in documentation](modeling_sew_d.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...odel(PreTrainedModel):     config: SEWDConfig     base_model_prefix = "sew-d"     main_input_name = "input_values"   ...

[View in documentation](modeling_sew_d.py_docs.md)

### `batch_size`

Occurrences: 16

Context: ...                each batch dimension.     """     batch_size, sequence_length = shape      if mask_length < 1:...

[View in documentation](modeling_sew_d.py_docs.md)

### `broadcast_to`

Occurrences: 2

Context: ...dices to masked spans     spec_aug_mask_idxs = np.broadcast_to(         spec_aug_mask_idxs[:, :, None], (batch_s...

[View in documentation](modeling_sew_d.py_docs.md)

### `bucket_pos`

Occurrences: 2

Context: ...osition - 1) / mid)) * (mid - 1)) + mid     )     bucket_pos = torch.where(abs_pos <= mid, relative_pos.type_a...

[View in documentation](modeling_sew_d.py_docs.md)

### `bucket_size`

Occurrences: 9

Context: ...mask   def make_log_bucket_position(relative_pos, bucket_size, max_position):     sign = torch.sign(relative_po...

[View in documentation](modeling_sew_d.py_docs.md)

### `build_relative_position`

Occurrences: 4

Context: ...pos), log_pos * sign)     return bucket_pos   def build_relative_position(query_size, key_size, bucket_size=-1, max_positio...

[View in documentation](modeling_sew_d.py_docs.md)

### `c2p_dynamic_expand`

Occurrences: 2

Context: ...from transformers.models.deberta.modeling_deberta.c2p_dynamic_expand def c2p_dynamic_expand(c2p_pos, query_layer, rela...

[View in documentation](modeling_sew_d.py_docs.md)

### `cast_pytorch_to_onnx`

Occurrences: 2

Context: ...ask_cast_value = g.op("Cast", mask, to_i=sym_help.cast_pytorch_to_onnx["Long"])         r_mask = g.op(             "Cast...

[View in documentation](modeling_sew_d.py_docs.md)

### `classifier_proj_size`

Occurrences: 2

Context: ....projector = nn.Linear(config.hidden_size, config.classifier_proj_size)         self.classifier = nn.Linear(config.class...

[View in documentation](modeling_sew_d.py_docs.md)

### `clear_context`

Occurrences: 1

Context: ...(x, self.get_context())         return x      def clear_context(self):         self.count = 0         self.contex...

[View in documentation](modeling_sew_d.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...cense. """PyTorch SEW model."""  import math from collections.abc import Sequence from typing import Optional, Unio...

[View in documentation](modeling_sew_d.py_docs.md)

### `compute_num_masked_span`

Occurrences: 3

Context: ...g     epsilon = np.random.rand(1).item()      def compute_num_masked_span(input_length):         """Given input length, com...

[View in documentation](modeling_sew_d.py_docs.md)

### `configuration_sew_d`

Occurrences: 1

Context: ...rom ...utils import auto_docstring, logging from .configuration_sew_d import SEWDConfig   logger = logging.get_logger(_...

[View in documentation](modeling_sew_d.py_docs.md)

### `context_layer`

Occurrences: 10

Context: ...ion_probs = self.dropout(attention_probs)         context_layer = torch.bmm(             attention_probs.view(-1,...

[View in documentation](modeling_sew_d.py_docs.md)

### `context_stack`

Occurrences: 9

Context: ...b = drop_prob         self.count = 0         self.context_stack = None      def forward(self, x):         """    ...

[View in documentation](modeling_sew_d.py_docs.md)

### `context_token`

Occurrences: 4

Context: ...responding         # to the first token.          context_token = hidden_states[:, 0]         context_token = sel...

[View in documentation](modeling_sew_d.py_docs.md)

### `conv_act`

Occurrences: 3

Context: ... = getattr(config, "conv_groups", 1)         self.conv_act = getattr(config, "conv_act", "tanh")         sel...

[View in documentation](modeling_sew_d.py_docs.md)

### `conv_bias`

Occurrences: 3

Context: ...ig.conv_stride[layer_id],             bias=config.conv_bias,         )         self.activation = ACT2FN[confi...

[View in documentation](modeling_sew_d.py_docs.md)

### `conv_dim`

Occurrences: 9

Context: ...er().__init__()         self.in_conv_dim = config.conv_dim[layer_id - 1] if layer_id > 0 else 1         self...

[View in documentation](modeling_sew_d.py_docs.md)

### `conv_groups`

Occurrences: 1

Context: ...ernel_size", 3)         groups = getattr(config, "conv_groups", 1)         self.conv_act = getattr(config, "con...

[View in documentation](modeling_sew_d.py_docs.md)

### `conv_kernel`

Occurrences: 4

Context: ...self.out_conv_dim,             kernel_size=config.conv_kernel[layer_id],             stride=config.conv_stride[...

[View in documentation](modeling_sew_d.py_docs.md)

### `conv_kernel_size`

Occurrences: 2

Context: ...__init__()         kernel_size = getattr(config, "conv_kernel_size", 3)         groups = getattr(config, "conv_group...

[View in documentation](modeling_sew_d.py_docs.md)

### `conv_layer`

Occurrences: 2

Context: ...  hidden_states.requires_grad = True          for conv_layer in self.conv_layers:             hidden_states = ...

[View in documentation](modeling_sew_d.py_docs.md)

### `conv_layers`

Occurrences: 5

Context: ... config.feat_extract_norm == "group":             conv_layers = [SEWDGroupNormConvLayer(config, layer_id=0)] + ...

[View in documentation](modeling_sew_d.py_docs.md)

### `conv_stride`

Occurrences: 4

Context: ....conv_kernel[layer_id],             stride=config.conv_stride[layer_id],             bias=config.conv_bias,    ...

[View in documentation](modeling_sew_d.py_docs.md)

### `ctc_loss`

Occurrences: 2

Context: ... labels.masked_select(labels_mask)              # ctc_loss doesn't support fp16             log_probs = nn.f...

[View in documentation](modeling_sew_d.py_docs.md)

### `ctc_loss_reduction`

Occurrences: 1

Context: ...ken_id,                     reduction=self.config.ctc_loss_reduction,                     zero_infinity=self.config.ct...

[View in documentation](modeling_sew_d.py_docs.md)

### `ctc_zero_infinity`

Occurrences: 1

Context: ...on,                     zero_infinity=self.config.ctc_zero_infinity,                 )          if not return_dict:  ...

[View in documentation](modeling_sew_d.py_docs.md)

### `custom_intro`

Occurrences: 2

Context: ...puts.attentions,         )   @auto_docstring(     custom_intro="""     SEW-D Model with a `language modeling` he...

[View in documentation](modeling_sew_d.py_docs.md)

### `deepspeed`

Occurrences: 8

Context: ......activations import ACT2FN from ...integrations.deepspeed import is_deepspeed_zero3_enabled from ...modelin...

[View in documentation](modeling_sew_d.py_docs.md)

### `disentangled_attention_bias`

Occurrences: 2

Context: ...ropout(rel_embeddings)             rel_att = self.disentangled_attention_bias(                 query_layer, key_layer, relative...

[View in documentation](modeling_sew_d.py_docs.md)

### `drop_prob`

Occurrences: 7

Context: ...e for stabilizing the training      Args:         drop_prob (float): the dropout probabilities     """      d...

[View in documentation](modeling_sew_d.py_docs.md)

### `dropout_p`

Occurrences: 4

Context: ... from torch.onnx import symbolic_opset12          dropout_p = local_ctx         if isinstance(local_ctx, Drop...

[View in documentation](modeling_sew_d.py_docs.md)

### `dummy_mask_idx`

Occurrences: 3

Context: ...n which we can use as a dummy mask id             dummy_mask_idx = sequence_length - 1         else:             d...

[View in documentation](modeling_sew_d.py_docs.md)

### `elementwise_affine`

Occurrences: 2

Context: ...self.layer_norm = nn.LayerNorm(self.out_conv_dim, elementwise_affine=True)         self.activation = ACT2FN[config.fea...

[View in documentation](modeling_sew_d.py_docs.md)

### `empty_like`

Occurrences: 1

Context: ...t > 0 and mask is None:         mask = (1 - torch.empty_like(input).bernoulli_(1 - dropout)).to(torch.bool)   ...

[View in documentation](modeling_sew_d.py_docs.md)

### `encoder_outputs`

Occurrences: 11

Context: ...n_states = hidden_states.transpose(1, 2)          encoder_outputs = self.encoder(hidden_states, attention_mask, out...

[View in documentation](modeling_sew_d.py_docs.md)

### `expand_attention_mask`

Occurrences: 2

Context: ...   # make sure padded tokens output 0             expand_attention_mask = attention_mask.unsqueeze(-1).repeat(1, 1, hidde...

[View in documentation](modeling_sew_d.py_docs.md)

### `expand_padding_mask`

Occurrences: 2

Context: ...dden_states.shape[1], attention_mask)             expand_padding_mask = padding_mask.unsqueeze(-1).repeat(1, 1, hidden_...

[View in documentation](modeling_sew_d.py_docs.md)

### `extended_attention_mask`

Occurrences: 3

Context: ...        if attention_mask.dim() <= 2:             extended_attention_mask = attention_mask.unsqueeze(1).unsqueeze(2)       ...

[View in documentation](modeling_sew_d.py_docs.md)

### `extract_features`

Occurrences: 8

Context: ...ot None else self.config.use_return_dict          extract_features = self.feature_extractor(input_values)         ex...

[View in documentation](modeling_sew_d.py_docs.md)

### `feat_extract_activation`

Occurrences: 5

Context: ...        )         self.activation = ACT2FN[config.feat_extract_activation]      def forward(self, hidden_states):         h...

[View in documentation](modeling_sew_d.py_docs.md)

### `feat_extract_norm`

Occurrences: 4

Context: ...g):         super().__init__()          if config.feat_extract_norm == "group":             conv_layers = [SEWDGroupN...

[View in documentation](modeling_sew_d.py_docs.md)

### `feat_proj_dropout`

Occurrences: 1

Context: ...         self.feature_dropout = nn.Dropout(config.feat_proj_dropout)          if config.mask_time_prob > 0.0 or confi...

[View in documentation](modeling_sew_d.py_docs.md)

### `feature_dropout`

Occurrences: 2

Context: ...ig.conv_dim[-1], config.hidden_size)         self.feature_dropout = nn.Dropout(config.feat_proj_dropout)          i...

[View in documentation](modeling_sew_d.py_docs.md)

### `feature_extractor`

Occurrences: 4

Context: ...config)         self.config = config         self.feature_extractor = SEWDFeatureEncoder(config)         self.layer_n...

[View in documentation](modeling_sew_d.py_docs.md)

### `feature_layer_norm_eps`

Occurrences: 2

Context: ...ling_sew.SEWModel with SEW->SEWD, layer_norm_eps->feature_layer_norm_eps class SEWDModel(SEWDPreTrainedModel):     def __i...

[View in documentation](modeling_sew_d.py_docs.md)

### `feature_projection`

Occurrences: 2

Context: ...       if self.project_features:             self.feature_projection = nn.Linear(config.conv_dim[-1], config.hidden_si...

[View in documentation](modeling_sew_d.py_docs.md)

### `feature_vector_length`

Occurrences: 2

Context: ...     def _get_feature_vector_attention_mask(self, feature_vector_length: int, attention_mask: torch.LongTensor):         ...

[View in documentation](modeling_sew_d.py_docs.md)

### `final_dropout`

Occurrences: 1

Context: ...(config)         self.dropout = nn.Dropout(config.final_dropout)          self.target_lang = target_lang         ...

[View in documentation](modeling_sew_d.py_docs.md)

### `flattened_targets`

Occurrences: 2

Context: ... target_lengths = labels_mask.sum(-1)             flattened_targets = labels.masked_select(labels_mask)              ...

[View in documentation](modeling_sew_d.py_docs.md)

### `force_load`

Occurrences: 1

Context: ... None:             self.load_adapter(target_lang, force_load=True)      def freeze_feature_encoder(self):     ...

[View in documentation](modeling_sew_d.py_docs.md)

### `forward`

Occurrences: 23

Context: ...= ACT2FN[config.feat_extract_activation]      def forward(self, hidden_states):         hidden_states = sel...

[View in documentation](modeling_sew_d.py_docs.md)

### `freeze_base_model`

Occurrences: 2

Context: ...d.feature_extractor._freeze_parameters()      def freeze_base_model(self):         """         Calling this function ...

[View in documentation](modeling_sew_d.py_docs.md)

### `freeze_feature_encoder`

Occurrences: 2

Context: ...ad_adapter(target_lang, force_load=True)      def freeze_feature_encoder(self):         """         Calling this function ...

[View in documentation](modeling_sew_d.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...   "instantiate the model as follows: `SEWDForCTC.from_pretrained(..., vocab_size=vocab_size)`. "                 "...

[View in documentation](modeling_sew_d.py_docs.md)

### `get_attention_mask`

Occurrences: 2

Context: ...mbeddings)         return rel_embeddings      def get_attention_mask(self, attention_mask):         if attention_mask....

[View in documentation](modeling_sew_d.py_docs.md)

### `get_context`

Occurrences: 2

Context: ...ob > 0:             return XDropout.apply(x, self.get_context())         return x      def clear_context(self):...

[View in documentation](modeling_sew_d.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...ration_sew_d import SEWDConfig   logger = logging.get_logger(__name__)  _HIDDEN_STATES_START_POSITION = 1   # ...

[View in documentation](modeling_sew_d.py_docs.md)

### `get_mask`

Occurrences: 2

Context: ...+ (pos_index.size(-2), key_layer.size(-2)))   def get_mask(input, local_context):     if not isinstance(loca...

[View in documentation](modeling_sew_d.py_docs.md)

### `get_rel_embedding`

Occurrences: 2

Context: ...     self.gradient_checkpointing = False      def get_rel_embedding(self):         rel_embeddings = self.rel_embeddin...

[View in documentation](modeling_sew_d.py_docs.md)

### `get_rel_pos`

Occurrences: 2

Context: ...queeze(1)          return attention_mask      def get_rel_pos(self, hidden_states, query_states=None, relative_...

[View in documentation](modeling_sew_d.py_docs.md)

### `grad_output`

Occurrences: 5

Context: ...n output      @staticmethod     def backward(ctx, grad_output):         (output,) = ctx.saved_tensors         i...

[View in documentation](modeling_sew_d.py_docs.md)

### `gradient_checkpointing`

Occurrences: 4

Context: ..._layers = nn.ModuleList(conv_layers)         self.gradient_checkpointing = False         self._requires_grad = True      d...

[View in documentation](modeling_sew_d.py_docs.md)

### `hidden_act`

Occurrences: 3

Context: ...g.intermediate_size)         if isinstance(config.hidden_act, str):             self.intermediate_act_fn = ACT...

[View in documentation](modeling_sew_d.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 1

Context: ..._eps)         self.dropout = StableDropout(config.hidden_dropout_prob)         self.config = config      def forward(se...

[View in documentation](modeling_sew_d.py_docs.md)

### `hidden_size`

Occurrences: 32

Context: ...        self.conv = nn.Conv1d(             config.hidden_size,             config.hidden_size,             kern...

[View in documentation](modeling_sew_d.py_docs.md)

### `hidden_states`

Occurrences: 171

Context: ...g.feat_extract_activation]      def forward(self, hidden_states):         hidden_states = self.conv(hidden_states...

[View in documentation](modeling_sew_d.py_docs.md)

### `https`

Occurrences: 4

Context: ...t: A Simple Data Augmentation Method for     ASR](https://huggingface.co/papers/1904.08779). Note that th...

[View in documentation](modeling_sew_d.py_docs.md)

### `in_channels`

Occurrences: 1

Context: ...qrt(1 / (module.conv.kernel_size[0] * module.conv.in_channels)),             )             init.constant_(modul...

[View in documentation](modeling_sew_d.py_docs.md)

### `in_conv_dim`

Occurrences: 6

Context: ...er_id=0):         super().__init__()         self.in_conv_dim = config.conv_dim[layer_id - 1] if layer_id > 0 e...

[View in documentation](modeling_sew_d.py_docs.md)

### `init_context`

Occurrences: 1

Context: ...nt = 0         self.context_stack = None      def init_context(self, reuse_mask=True, scale=1):         if self....

[View in documentation](modeling_sew_d.py_docs.md)

### `initialization`

Occurrences: 1

Context: ...port CrossEntropyLoss, LayerNorm  from ... import initialization as init from ...activations import ACT2FN from .....

[View in documentation](modeling_sew_d.py_docs.md)

### `initializer_range`

Occurrences: 2

Context: ....normal_(module.weight, mean=0.0, std=self.config.initializer_range)         elif isinstance(module, (nn.LayerNorm, n...

[View in documentation](modeling_sew_d.py_docs.md)

### `input_length`

Occurrences: 11

Context: ...m.rand(1).item()      def compute_num_masked_span(input_length):         """Given input length, compute how many...

[View in documentation](modeling_sew_d.py_docs.md)

### `input_lengths`

Occurrences: 11

Context: ...    # compute number of masked spans in batch     input_lengths = (         attention_mask.detach().sum(-1).tolis...

[View in documentation](modeling_sew_d.py_docs.md)

### `input_mask`

Occurrences: 15

Context: ...def forward(self, hidden_states, residual_states, input_mask):         out = self.conv(hidden_states.permute(0...

[View in documentation](modeling_sew_d.py_docs.md)

### `input_modalities`

Occurrences: 1

Context: ... "sew-d"     main_input_name = "input_values"     input_modalities = "audio"     supports_gradient_checkpointing = T...

[View in documentation](modeling_sew_d.py_docs.md)

### `input_tensor`

Occurrences: 4

Context: ...on_dropout)      def forward(self, hidden_states, input_tensor):         hidden_states = self.dense(hidden_state...

[View in documentation](modeling_sew_d.py_docs.md)

### `input_values`

Occurrences: 12

Context: ...elf._requires_grad = False      def forward(self, input_values):         hidden_states = input_values[:, None]  ...

[View in documentation](modeling_sew_d.py_docs.md)

### `instance`

Occurrences: 2

Context: ...bertaV2Config`):             A model config class instance with the configuration to build a new model. The ...

[View in documentation](modeling_sew_d.py_docs.md)

### `intermediate_act_fn`

Occurrences: 3

Context: ...nstance(config.hidden_act, str):             self.intermediate_act_fn = ACT2FN[config.hidden_act]         else:        ...

[View in documentation](modeling_sew_d.py_docs.md)

### `intermediate_output`

Occurrences: 2

Context: ...ion_output, att_matrix = attention_output         intermediate_output = self.intermediate(attention_output)         lay...

[View in documentation](modeling_sew_d.py_docs.md)

### `intermediate_size`

Occurrences: 2

Context: ...self.dense = nn.Linear(config.hidden_size, config.intermediate_size)         if isinstance(config.hidden_act, str):  ...

[View in documentation](modeling_sew_d.py_docs.md)

### `is_deepspeed_zero3_enabled`

Occurrences: 3

Context: ...port ACT2FN from ...integrations.deepspeed import is_deepspeed_zero3_enabled from ...modeling_layers import GradientCheckpoint...

[View in documentation](modeling_sew_d.py_docs.md)

### `k_ids`

Occurrences: 2

Context: ... = torch.arange(0, query_size, device=device)     k_ids = torch.arange(0, key_size, device=device)     re...

[View in documentation](modeling_sew_d.py_docs.md)

### `kaiming_normal_`

Occurrences: 3

Context: ...], modifier_rank=0):                         init.kaiming_normal_(module.weight)                 else:             ...

[View in documentation](modeling_sew_d.py_docs.md)

### `kernel_size`

Occurrences: 12

Context: ...v_dim,             self.out_conv_dim,             kernel_size=config.conv_kernel[layer_id],             stride=...

[View in documentation](modeling_sew_d.py_docs.md)

### `key_layer`

Occurrences: 16

Context: ...pand def p2c_dynamic_expand(c2p_pos, query_layer, key_layer):     return c2p_pos.expand([query_layer.size(0),...

[View in documentation](modeling_sew_d.py_docs.md)

### `key_proj`

Occurrences: 3

Context: ...size, self.all_head_size, bias=True)         self.key_proj = nn.Linear(config.hidden_size, self.all_head_siz...

[View in documentation](modeling_sew_d.py_docs.md)

### `key_size`

Occurrences: 5

Context: ...ket_pos   def build_relative_position(query_size, key_size, bucket_size=-1, max_position=-1, device=None):  ...

[View in documentation](modeling_sew_d.py_docs.md)

### `labels_mask`

Occurrences: 3

Context: ...         # when not being attended to             labels_mask = labels >= 0             target_lengths = labels...

[View in documentation](modeling_sew_d.py_docs.md)

### `last_hidden_state`

Occurrences: 4

Context: ...None)         return BaseModelOutput(             last_hidden_state=output_states, hidden_states=all_hidden_states, a...

[View in documentation](modeling_sew_d.py_docs.md)

### `layer_id`

Occurrences: 21

Context: ...eckpointingLayer):     def __init__(self, config, layer_id=0):         super().__init__()         self.in_co...

[View in documentation](modeling_sew_d.py_docs.md)

### `layer_module`

Occurrences: 2

Context: ...()         output_states = next_kv         for i, layer_module in enumerate(self.layer):             if output_h...

[View in documentation](modeling_sew_d.py_docs.md)

### `layer_norm`

Occurrences: 8

Context: ...    bias=config.conv_bias,         )         self.layer_norm = nn.LayerNorm(self.out_conv_dim, elementwise_aff...

[View in documentation](modeling_sew_d.py_docs.md)

### `layer_norm_eps`

Occurrences: 5

Context: ....LayerNorm = LayerNorm(config.hidden_size, config.layer_norm_eps)         self.dropout = nn.Dropout(config.activat...

[View in documentation](modeling_sew_d.py_docs.md)

### `layer_norm_input`

Occurrences: 4

Context: ...ACT2FN[self.conv_act](self.dropout(out))          layer_norm_input = residual_states + out         output = self.Lay...

[View in documentation](modeling_sew_d.py_docs.md)

### `layer_output`

Occurrences: 3

Context: ...put = self.intermediate(attention_output)         layer_output = self.output(intermediate_output, attention_outp...

[View in documentation](modeling_sew_d.py_docs.md)

### `layer_weights`

Occurrences: 2

Context: ...f config.use_weighted_layer_sum:             self.layer_weights = nn.Parameter(torch.ones(num_layers) / num_layer...

[View in documentation](modeling_sew_d.py_docs.md)

### `lm_head`

Occurrences: 2

Context: ...er else config.hidden_size         )         self.lm_head = nn.Linear(output_hidden_size, config.vocab_size...

[View in documentation](modeling_sew_d.py_docs.md)

### `load_adapter`

Occurrences: 1

Context: ...   elif target_lang is not None:             self.load_adapter(target_lang, force_load=True)      def freeze_fea...

[View in documentation](modeling_sew_d.py_docs.md)

### `local_context`

Occurrences: 10

Context: ...e(-2), key_layer.size(-2)))   def get_mask(input, local_context):     if not isinstance(local_context, DropoutCon...

[View in documentation](modeling_sew_d.py_docs.md)

### `local_ctx`

Occurrences: 6

Context: ...""      @staticmethod     def forward(ctx, input, local_ctx):         mask, dropout = get_mask(input, local_c...

[View in documentation](modeling_sew_d.py_docs.md)

### `log_pos`

Occurrences: 3

Context: ..._pos),         torch.abs(relative_pos),     )     log_pos = (         torch.ceil(torch.log(abs_pos / mid) /...

[View in documentation](modeling_sew_d.py_docs.md)

### `log_probs`

Occurrences: 2

Context: ...      # ctc_loss doesn't support fp16             log_probs = nn.functional.log_softmax(logits, dim=-1, dtype...

[View in documentation](modeling_sew_d.py_docs.md)

### `log_softmax`

Occurrences: 1

Context: ...upport fp16             log_probs = nn.functional.log_softmax(logits, dim=-1, dtype=torch.float32).transpose(0,...

[View in documentation](modeling_sew_d.py_docs.md)

### `loss_fct`

Occurrences: 2

Context: ...= None         if labels is not None:             loss_fct = CrossEntropyLoss()             loss = loss_fct(...

[View in documentation](modeling_sew_d.py_docs.md)

### `main_input_name`

Occurrences: 1

Context: ...g: SEWDConfig     base_model_prefix = "sew-d"     main_input_name = "input_values"     input_modalities = "audio"  ...

[View in documentation](modeling_sew_d.py_docs.md)

### `make_log_bucket_position`

Occurrences: 2

Context: ...mask_idxs, 1, -1)      return spec_aug_mask   def make_log_bucket_position(relative_pos, bucket_size, max_position):     sig...

[View in documentation](modeling_sew_d.py_docs.md)

### `mask_cast_value`

Occurrences: 2

Context: ...bolic_opset9 import masked_fill, softmax          mask_cast_value = g.op("Cast", mask, to_i=sym_help.cast_pytorch_t...

[View in documentation](modeling_sew_d.py_docs.md)

### `mask_feature_indices`

Occurrences: 6

Context: ... apply SpecAugment along feature axis             mask_feature_indices = _compute_mask_indices(                 (batch_s...

[View in documentation](modeling_sew_d.py_docs.md)

### `mask_feature_length`

Occurrences: 1

Context: ...ure_prob,                 mask_length=self.config.mask_feature_length,                 min_masks=self.config.mask_featu...

[View in documentation](modeling_sew_d.py_docs.md)

### `mask_feature_min_masks`

Occurrences: 1

Context: ...ure_length,                 min_masks=self.config.mask_feature_min_masks,             )             mask_feature_indices =...

[View in documentation](modeling_sew_d.py_docs.md)

### `mask_feature_prob`

Occurrences: 3

Context: ...         if config.mask_time_prob > 0.0 or config.mask_feature_prob > 0.0:             self.masked_spec_embed = nn.Pa...

[View in documentation](modeling_sew_d.py_docs.md)

### `mask_length`

Occurrences: 24

Context: ...shape: tuple[int, int],     mask_prob: float,     mask_length: int,     attention_mask: Optional[torch.LongTens...

[View in documentation](modeling_sew_d.py_docs.md)

### `mask_prob`

Occurrences: 7

Context: ...ute_mask_indices(     shape: tuple[int, int],     mask_prob: float,     mask_length: int,     attention_mask:...

[View in documentation](modeling_sew_d.py_docs.md)

### `mask_time_indices`

Occurrences: 12

Context: ...        hidden_states: torch.FloatTensor,         mask_time_indices: Optional[torch.FloatTensor] = None,         atte...

[View in documentation](modeling_sew_d.py_docs.md)

### `mask_time_length`

Occurrences: 1

Context: ...ime_prob,                 mask_length=self.config.mask_time_length,                 attention_mask=attention_mask,  ...

[View in documentation](modeling_sew_d.py_docs.md)

### `mask_time_min_masks`

Occurrences: 1

Context: ...ntion_mask,                 min_masks=self.config.mask_time_min_masks,             )             mask_time_indices = to...

[View in documentation](modeling_sew_d.py_docs.md)

### `mask_time_prob`

Occurrences: 3

Context: ...pout(config.feat_proj_dropout)          if config.mask_time_prob > 0.0 or config.mask_feature_prob > 0.0:         ...

[View in documentation](modeling_sew_d.py_docs.md)

### `masked_fill`

Occurrences: 6

Context: ... = ~(mask.to(torch.bool))          output = input.masked_fill(rmask, torch.tensor(torch.finfo(input.dtype).min)...

[View in documentation](modeling_sew_d.py_docs.md)

### `masked_fill_`

Occurrences: 2

Context: ...t = torch.softmax(output, ctx.dim)         output.masked_fill_(rmask, 0)         ctx.save_for_backward(output)  ...

[View in documentation](modeling_sew_d.py_docs.md)

### `masked_select`

Occurrences: 1

Context: ...sk.sum(-1)             flattened_targets = labels.masked_select(labels_mask)              # ctc_loss doesn't supp...

[View in documentation](modeling_sew_d.py_docs.md)

### `masked_spec_embed`

Occurrences: 3

Context: ... config.mask_feature_prob > 0.0:             self.masked_spec_embed = nn.Parameter(torch.Tensor(config.hidden_size).u...

[View in documentation](modeling_sew_d.py_docs.md)

### `math`

Occurrences: 2

Context: ...der the License. """PyTorch SEW model."""  import math from collections.abc import Sequence from typing ...

[View in documentation](modeling_sew_d.py_docs.md)

### `max_encoder_length`

Occurrences: 3

Context: ...         return_dict: bool = True,     ):         max_encoder_length = hidden_states.shape[1] // self.config.squeeze_f...

[View in documentation](modeling_sew_d.py_docs.md)

### `max_num_masked_span`

Occurrences: 7

Context: ...th), dtype=bool)     spec_aug_mask_idxs = []      max_num_masked_span = compute_num_masked_span(sequence_length)      i...

[View in documentation](modeling_sew_d.py_docs.md)

### `max_position`

Occurrences: 9

Context: ...ke_log_bucket_position(relative_pos, bucket_size, max_position):     sign = torch.sign(relative_pos)     mid = b...

[View in documentation](modeling_sew_d.py_docs.md)

### `max_position_embeddings`

Occurrences: 2

Context: ...             self.max_relative_positions = config.max_position_embeddings             self.pos_ebd_size = self.max_relative...

[View in documentation](modeling_sew_d.py_docs.md)

### `max_relative_positions`

Occurrences: 16

Context: ...(config, "position_buckets", -1)             self.max_relative_positions = getattr(config, "max_relative_positions", -1)  ...

[View in documentation](modeling_sew_d.py_docs.md)

### `min_length`

Occurrences: 3

Context: ..._hidden_states = self.pool(hidden_states)         min_length = min(position_embeddings.size(-1), pooled_hidden...

[View in documentation](modeling_sew_d.py_docs.md)

### `min_masks`

Occurrences: 5

Context: ...tion_mask: Optional[torch.LongTensor] = None,     min_masks: int = 0, ) -> np.ndarray:     """     Computes r...

[View in documentation](modeling_sew_d.py_docs.md)

### `missing_keys`

Occurrences: 1

Context: ...      self.post_init()      def tie_weights(self, missing_keys=None):         """         This method overwrites...

[View in documentation](modeling_sew_d.py_docs.md)

### `modeling_bert`

Occurrences: 1

Context: ...n_output   # Copied from transformers.models.bert.modeling_bert.BertIntermediate with Bert->SEWD class SEWDInterm...

[View in documentation](modeling_sew_d.py_docs.md)

### `modeling_deberta`

Occurrences: 3

Context: ....script # Copied from transformers.models.deberta.modeling_deberta.c2p_dynamic_expand def c2p_dynamic_expand(c2p_pos...

[View in documentation](modeling_sew_d.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...epspeed import is_deepspeed_zero3_enabled from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modeling_sew_d.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutput, CausalLMOutput, SequenceC...

[View in documentation](modeling_sew_d.py_docs.md)

### `modeling_sew`

Occurrences: 3

Context: ...en_states   # Copied from transformers.models.sew.modeling_sew.SEWPositionalConvEmbedding with SEW->SEWD class S...

[View in documentation](modeling_sew_d.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ... CausalLMOutput, SequenceClassifierOutput from ...modeling_utils import PreTrainedModel from ...pytorch_utils impo...

[View in documentation](modeling_sew_d.py_docs.md)

### `modifier_rank`

Occurrences: 3

Context: ...epspeed.zero.GatheredParameters(self.conv.weight, modifier_rank=0):                 self.conv = weight_norm(self....

[View in documentation](modeling_sew_d.py_docs.md)

### `n_input_timesteps`

Occurrences: 3

Context: ...ids < output_lengths.view(-1, 1)).long()          n_input_timesteps = hidden_states.shape[1]          hidden_states =...

[View in documentation](modeling_sew_d.py_docs.md)

### `new_context_layer_shape`

Occurrences: 2

Context: ...1, 3)             .contiguous()         )         new_context_layer_shape = context_layer.size()[:-2] + (-1,)         conte...

[View in documentation](modeling_sew_d.py_docs.md)

### `new_x_shape`

Occurrences: 2

Context: ...ose_for_scores(self, x, attention_heads):         new_x_shape = x.size()[:-1] + (attention_heads, -1)         x...

[View in documentation](modeling_sew_d.py_docs.md)

### `next_kv`

Occurrences: 6

Context: ... isinstance(hidden_states, Sequence):             next_kv = hidden_states[0]         else:             next...

[View in documentation](modeling_sew_d.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...upports_gradient_checkpointing = True      @torch.no_grad()     def _init_weights(self, module):         ""...

[View in documentation](modeling_sew_d.py_docs.md)

### `norm_rel_ebd`

Occurrences: 4

Context: ...g(pos_ebd_size, config.hidden_size)          self.norm_rel_ebd = [x.strip() for x in getattr(config, "norm_rel_e...

[View in documentation](modeling_sew_d.py_docs.md)

### `norm_weights`

Occurrences: 2

Context: ...s = torch.stack(hidden_states, dim=1)             norm_weights = nn.functional.softmax(self.layer_weights, dim=-...

[View in documentation](modeling_sew_d.py_docs.md)

### `num_attention_heads`

Occurrences: 19

Context: ...__init__()         if config.hidden_size % config.num_attention_heads != 0:             raise ValueError(              ...

[View in documentation](modeling_sew_d.py_docs.md)

### `num_channels`

Occurrences: 1

Context: ...norm = nn.GroupNorm(num_groups=self.out_conv_dim, num_channels=self.out_conv_dim, affine=True)      def forward(...

[View in documentation](modeling_sew_d.py_docs.md)

### `num_conv_pos_embedding_groups`

Occurrences: 1

Context: ...nv_pos_embeddings // 2,             groups=config.num_conv_pos_embedding_groups,             stride=config.squeeze_factor,       ...

[View in documentation](modeling_sew_d.py_docs.md)

### `num_conv_pos_embeddings`

Occurrences: 5

Context: ...onfig.hidden_size,             kernel_size=config.num_conv_pos_embeddings,             padding=config.num_conv_pos_embeddin...

[View in documentation](modeling_sew_d.py_docs.md)

### `num_feat_extract_layers`

Occurrences: 2

Context: ...yer(config, layer_id=i + 1) for i in range(config.num_feat_extract_layers - 1)             ]         elif config.feat_extra...

[View in documentation](modeling_sew_d.py_docs.md)

### `num_groups`

Occurrences: 1

Context: ...tivation]          self.layer_norm = nn.GroupNorm(num_groups=self.out_conv_dim, num_channels=self.out_conv_dim...

[View in documentation](modeling_sew_d.py_docs.md)

### `num_hidden_layers`

Occurrences: 2

Context: ...duleList([SEWDLayer(config) for _ in range(config.num_hidden_layers)])         self.relative_attention = getattr(conf...

[View in documentation](modeling_sew_d.py_docs.md)

### `num_labels`

Occurrences: 5

Context: ...r = nn.Linear(config.classifier_proj_size, config.num_labels)          # Initialize weights and apply final pr...

[View in documentation](modeling_sew_d.py_docs.md)

### `num_layers`

Occurrences: 3

Context: ... )         self.sew_d = SEWDModel(config)         num_layers = config.num_hidden_layers + 1  # transformer lay...

[View in documentation](modeling_sew_d.py_docs.md)

### `num_masked`

Occurrences: 1

Context: ...quence_length // mask_length          # make sure num_masked span is also <= input_length - (mask_length - 1) ...

[View in documentation](modeling_sew_d.py_docs.md)

### `num_masked_span`

Occurrences: 11

Context: ...ompute how many spans should be masked"""         num_masked_span = int(mask_prob * input_length / mask_length + ep...

[View in documentation](modeling_sew_d.py_docs.md)

### `num_pad_remove`

Occurrences: 3

Context: ...eddings):         super().__init__()         self.num_pad_remove = 1 if num_conv_pos_embeddings % 2 == 0 else 0   ...

[View in documentation](modeling_sew_d.py_docs.md)

### `numpy`

Occurrences: 2

Context: ...quence from typing import Optional, Union  import numpy as np import torch from torch import nn from torc...

[View in documentation](modeling_sew_d.py_docs.md)

### `ones_like`

Occurrences: 1

Context: ...ion_mask if attention_mask is not None else torch.ones_like(input_values, dtype=torch.long)             )    ...

[View in documentation](modeling_sew_d.py_docs.md)

### `opset_version`

Occurrences: 3

Context: ...ain = True         # TODO: We should check if the opset_version being used to export         # is > 12 here, but ...

[View in documentation](modeling_sew_d.py_docs.md)

### `out_conv_dim`

Occurrences: 9

Context: ...layer_id - 1] if layer_id > 0 else 1         self.out_conv_dim = config.conv_dim[layer_id]          self.conv = ...

[View in documentation](modeling_sew_d.py_docs.md)

### `output_attentions`

Occurrences: 33

Context: ...   hidden_states,         attention_mask,         output_attentions=False,         query_states=None,         relativ...

[View in documentation](modeling_sew_d.py_docs.md)

### `output_dim`

Occurrences: 1

Context: ...      return pooled_output      @property     def output_dim(self):         return self.config.hidden_size   c...

[View in documentation](modeling_sew_d.py_docs.md)

### `output_hidden_size`

Occurrences: 3

Context: ...our model's configuration."             )         output_hidden_size = (             config.output_hidden_size if hasa...

[View in documentation](modeling_sew_d.py_docs.md)

### `output_hidden_states`

Occurrences: 21

Context: ...   hidden_states,         attention_mask,         output_hidden_states=True,         output_attentions=False,         qu...

[View in documentation](modeling_sew_d.py_docs.md)

### `output_lengths`

Occurrences: 7

Context: ...)             # apply pooling formula to get real output_lengths             output_lengths = input_lengths // sel...

[View in documentation](modeling_sew_d.py_docs.md)

### `output_states`

Occurrences: 15

Context: ...nput)          if input_mask is None:             output_states = output         else:             if input_mask....

[View in documentation](modeling_sew_d.py_docs.md)

### `p2c_dynamic_expand`

Occurrences: 2

Context: ...from transformers.models.deberta.modeling_deberta.p2c_dynamic_expand def p2c_dynamic_expand(c2p_pos, query_layer, key_...

[View in documentation](modeling_sew_d.py_docs.md)

### `pad_token_id`

Occurrences: 1

Context: ...et_lengths,                     blank=self.config.pad_token_id,                     reduction=self.config.ctc_lo...

[View in documentation](modeling_sew_d.py_docs.md)

### `padding_idx`

Occurrences: 2

Context: ...call, so it looses the flag             if module.padding_idx is not None and not getattr(module.weight, "_is_h...

[View in documentation](modeling_sew_d.py_docs.md)

### `padding_mask`

Occurrences: 3

Context: ...dden_states.mean(dim=1)         else:             padding_mask = self._get_feature_vector_attention_mask(hidden_...

[View in documentation](modeling_sew_d.py_docs.md)

### `pooled_hidden_states`

Occurrences: 3

Context: ...ings = self.pos_conv_embed(hidden_states)         pooled_hidden_states = self.pool(hidden_states)         min_length = m...

[View in documentation](modeling_sew_d.py_docs.md)

### `pooled_output`

Occurrences: 7

Context: ...ntext_token = self.dropout(context_token)         pooled_output = self.dense(context_token)         pooled_output...

[View in documentation](modeling_sew_d.py_docs.md)

### `pooler_dropout`

Occurrences: 1

Context: ...size)         self.dropout = StableDropout(config.pooler_dropout)         self.config = config      def forward(se...

[View in documentation](modeling_sew_d.py_docs.md)

### `pooler_hidden_act`

Occurrences: 1

Context: ...token)         pooled_output = ACT2FN[self.config.pooler_hidden_act](pooled_output)         return pooled_output     ...

[View in documentation](modeling_sew_d.py_docs.md)

### `pooler_hidden_size`

Occurrences: 2

Context: ....__init__()         self.dense = nn.Linear(config.pooler_hidden_size, config.pooler_hidden_size)         self.dropout ...

[View in documentation](modeling_sew_d.py_docs.md)

### `pos_att_type`

Occurrences: 11

Context: ...attr(config, "share_att_key", False)         self.pos_att_type = config.pos_att_type if config.pos_att_type is n...

[View in documentation](modeling_sew_d.py_docs.md)

### `pos_conv_embed`

Occurrences: 2

Context: ...nit__()         self.config = config         self.pos_conv_embed = SEWDPositionalConvEmbedding(config)         sel...

[View in documentation](modeling_sew_d.py_docs.md)

### `pos_dropout`

Occurrences: 2

Context: ...bd_size = self.position_buckets              self.pos_dropout = StableDropout(config.activation_dropout)       ...

[View in documentation](modeling_sew_d.py_docs.md)

### `pos_dynamic_expand`

Occurrences: 2

Context: ...from transformers.models.deberta.modeling_deberta.pos_dynamic_expand def pos_dynamic_expand(pos_index, p2c_att, key_la...

[View in documentation](modeling_sew_d.py_docs.md)

### `pos_ebd_size`

Occurrences: 6

Context: ...= config.max_position_embeddings             self.pos_ebd_size = self.max_relative_positions             if self...

[View in documentation](modeling_sew_d.py_docs.md)

### `pos_index`

Occurrences: 3

Context: ...deberta.pos_dynamic_expand def pos_dynamic_expand(pos_index, p2c_att, key_layer):     return pos_index.expand...

[View in documentation](modeling_sew_d.py_docs.md)

### `pos_key_layer`

Occurrences: 4

Context: ...0) // self.num_attention_heads, 1, 1)             pos_key_layer = self.transpose_for_scores(self.key_proj(rel_emb...

[View in documentation](modeling_sew_d.py_docs.md)

### `pos_key_proj`

Occurrences: 2

Context: ...p" in self.pos_att_type:                     self.pos_key_proj = nn.Linear(config.hidden_size, self.all_head_siz...

[View in documentation](modeling_sew_d.py_docs.md)

### `pos_query_layer`

Occurrences: 4

Context: ...eze(0)         if self.share_att_key:             pos_query_layer = self.transpose_for_scores(                 self...

[View in documentation](modeling_sew_d.py_docs.md)

### `pos_query_proj`

Occurrences: 2

Context: ...c" in self.pos_att_type:                     self.pos_query_proj = nn.Linear(config.hidden_size, self.all_head_siz...

[View in documentation](modeling_sew_d.py_docs.md)

### `position_buckets`

Occurrences: 11

Context: ...     if self.relative_attention:             self.position_buckets = getattr(config, "position_buckets", -1)        ...

[View in documentation](modeling_sew_d.py_docs.md)

### `position_embeddings`

Occurrences: 3

Context: ...en_states = hidden_states.transpose(1, 2)         position_embeddings = self.pos_conv_embed(hidden_states)         pool...

[View in documentation](modeling_sew_d.py_docs.md)

### `post_init`

Occurrences: 3

Context: ...e weights and apply final processing         self.post_init()      # Copied from transformers.models.wav2vec2...

[View in documentation](modeling_sew_d.py_docs.md)

### `previous`

Occurrences: 1

Context: ...nput states to the module usually the output from previous layer, it will be the Q,K and V in               ...

[View in documentation](modeling_sew_d.py_docs.md)

### `proj_codevector_dim`

Occurrences: 1

Context: ...             masked extracted features in *config.proj_codevector_dim* space.         """         output_attentions = o...

[View in documentation](modeling_sew_d.py_docs.md)

### `project_features`

Occurrences: 3

Context: ... eps=config.feature_layer_norm_eps)          self.project_features = config.conv_dim[-1] != config.hidden_size      ...

[View in documentation](modeling_sew_d.py_docs.md)

### `put_along_axis`

Occurrences: 1

Context: ..._length - 1      # scatter indices to mask     np.put_along_axis(spec_aug_mask, spec_aug_mask_idxs, 1, -1)      re...

[View in documentation](modeling_sew_d.py_docs.md)

### `pytorch_utils`

Occurrences: 1

Context: ... ...modeling_utils import PreTrainedModel from ...pytorch_utils import softmax_backward_data from ...utils import...

[View in documentation](modeling_sew_d.py_docs.md)

### `q_ids`

Occurrences: 2

Context: ...with shape [1, query_size, key_size]     """      q_ids = torch.arange(0, query_size, device=device)     ...

[View in documentation](modeling_sew_d.py_docs.md)

### `query`

Occurrences: 6

Context: ... """     Build relative position according to the query and key      We assume the absolute position of q...

[View in documentation](modeling_sew_d.py_docs.md)

### `query_layer`

Occurrences: 26

Context: ...2p_dynamic_expand def c2p_dynamic_expand(c2p_pos, query_layer, relative_pos):     return c2p_pos.expand([query_...

[View in documentation](modeling_sew_d.py_docs.md)

### `query_proj`

Occurrences: 3

Context: ...ion_heads * self.attention_head_size         self.query_proj = nn.Linear(config.hidden_size, self.all_head_siz...

[View in documentation](modeling_sew_d.py_docs.md)

### `query_size`

Occurrences: 6

Context: ...  return bucket_pos   def build_relative_position(query_size, key_size, bucket_size=-1, max_position=-1, devic...

[View in documentation](modeling_sew_d.py_docs.md)

### `query_states`

Occurrences: 23

Context: ...on_mask,         output_attentions=False,         query_states=None,         relative_pos=None,         rel_embe...

[View in documentation](modeling_sew_d.py_docs.md)

### `r_mask`

Occurrences: 3

Context: ..._i=sym_help.cast_pytorch_to_onnx["Long"])         r_mask = g.op(             "Cast",             g.op("Sub...

[View in documentation](modeling_sew_d.py_docs.md)

### `r_pos`

Occurrences: 5

Context: ...size(-2) != query_layer.size(-2):                 r_pos = build_relative_position(                     ke...

[View in documentation](modeling_sew_d.py_docs.md)

### `register_external_parameter`

Occurrences: 2

Context: ...v = self.conv.weight_v             deepspeed.zero.register_external_parameter(self, weight_v)             deepspeed.zero.regist...

[View in documentation](modeling_sew_d.py_docs.md)

### `rel_att`

Occurrences: 4

Context: ...idden_states), self.num_attention_heads)          rel_att = None         # Take the dot product between "qu...

[View in documentation](modeling_sew_d.py_docs.md)

### `rel_embeddings`

Occurrences: 28

Context: ...y_states=None,         relative_pos=None,         rel_embeddings=None,     ):         """         Call the module ...

[View in documentation](modeling_sew_d.py_docs.md)

### `rel_pos_ids`

Occurrences: 10

Context: ...ds = torch.arange(0, key_size, device=device)     rel_pos_ids = q_ids[:, None] - k_ids[None, :]     if bucket_s...

[View in documentation](modeling_sew_d.py_docs.md)

### `relative_attention`

Occurrences: 9

Context: ...fig.pos_att_type is not None else []         self.relative_attention = getattr(config, "relative_attention", False)   ...

[View in documentation](modeling_sew_d.py_docs.md)

### `relative_pos`

Occurrences: 43

Context: ...turn spec_aug_mask   def make_log_bucket_position(relative_pos, bucket_size, max_position):     sign = torch.sig...

[View in documentation](modeling_sew_d.py_docs.md)

### `requires_grad`

Occurrences: 4

Context: ...for param in self.parameters():             param.requires_grad = False         self._requires_grad = False      ...

[View in documentation](modeling_sew_d.py_docs.md)

### `residual_states`

Occurrences: 2

Context: ...ig = config      def forward(self, hidden_states, residual_states, input_mask):         out = self.conv(hidden_stat...

[View in documentation](modeling_sew_d.py_docs.md)

### `return_dict`

Occurrences: 25

Context: ...y_states=None,         relative_pos=None,         return_dict=True,     ):         if attention_mask.dim() <= 2...

[View in documentation](modeling_sew_d.py_docs.md)

### `reuse_mask`

Occurrences: 5

Context: ...       mask = local_context.mask if local_context.reuse_mask else None      if dropout > 0 and mask is None:  ...

[View in documentation](modeling_sew_d.py_docs.md)

### `rounding_mode`

Occurrences: 1

Context: ...urn torch.div(input_length - kernel_size, stride, rounding_mode="floor") + 1          for kernel_size, stride in ...

[View in documentation](modeling_sew_d.py_docs.md)

### `save_for_backward`

Occurrences: 2

Context: ...        output.masked_fill_(rmask, 0)         ctx.save_for_backward(output)         return output      @staticmethod ...

[View in documentation](modeling_sew_d.py_docs.md)

### `saved_tensors`

Occurrences: 2

Context: ...ckward(ctx, grad_output):         (output,) = ctx.saved_tensors         inputGrad = softmax_backward_data(ctx, gr...

[View in documentation](modeling_sew_d.py_docs.md)

### `scale_factor`

Occurrences: 8

Context: ...nd "key" to get the raw attention scores.         scale_factor = 1         if "c2p" in self.pos_att_type:       ...

[View in documentation](modeling_sew_d.py_docs.md)

### `self_output`

Occurrences: 4

Context: ...None,         rel_embeddings=None,     ):         self_output = self.self(             hidden_states,          ...

[View in documentation](modeling_sew_d.py_docs.md)

### `sequence_length`

Occurrences: 22

Context: ...    each batch dimension.     """     batch_size, sequence_length = shape      if mask_length < 1:         raise Va...

[View in documentation](modeling_sew_d.py_docs.md)

### `sew_d`

Occurrences: 10

Context: ...ec2.Wav2Vec2ForCTC with Wav2Vec2->SEWD, wav2vec2->sew_d, WAV2VEC2->SEWD class SEWDForCTC(SEWDPreTrainedMo...

[View in documentation](modeling_sew_d.py_docs.md)

### `share_att_key`

Occurrences: 4

Context: ...ize, self.all_head_size, bias=True)          self.share_att_key = getattr(config, "share_att_key", False)        ...

[View in documentation](modeling_sew_d.py_docs.md)

### `softmax_backward_data`

Occurrences: 2

Context: ...port PreTrainedModel from ...pytorch_utils import softmax_backward_data from ...utils import auto_docstring, logging from...

[View in documentation](modeling_sew_d.py_docs.md)

### `spec_aug_mask`

Occurrences: 4

Context: ..._size)]     )      # SpecAugment mask to fill     spec_aug_mask = np.zeros((batch_size, sequence_length), dtype=b...

[View in documentation](modeling_sew_d.py_docs.md)

### `spec_aug_mask_idx`

Occurrences: 6

Context: ...th)          # get random indices to mask         spec_aug_mask_idx = np.random.choice(             np.arange(input_l...

[View in documentation](modeling_sew_d.py_docs.md)

### `spec_aug_mask_idxs`

Occurrences: 14

Context: ...os((batch_size, sequence_length), dtype=bool)     spec_aug_mask_idxs = []      max_num_masked_span = compute_num_maske...

[View in documentation](modeling_sew_d.py_docs.md)

### `squeeze_factor`

Occurrences: 12

Context: ...v_pos_embedding_groups,             stride=config.squeeze_factor,         )          weight_norm = nn.utils.weight...

[View in documentation](modeling_sew_d.py_docs.md)

### `src_embed_dim`

Occurrences: 2

Context: ...nels to sequence length             bsz, src_len, src_embed_dim = hidden_states.size()             tgt_len = src_...

[View in documentation](modeling_sew_d.py_docs.md)

### `src_len`

Occurrences: 3

Context: ...ding channels to sequence length             bsz, src_len, src_embed_dim = hidden_states.size()            ...

[View in documentation](modeling_sew_d.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ..."input_values"     input_modalities = "audio"     supports_gradient_checkpointing = True      @torch.no_grad()     def _init_weight...

[View in documentation](modeling_sew_d.py_docs.md)

### `sym_help`

Occurrences: 3

Context: ...im):         import torch.onnx.symbolic_helper as sym_help         from torch.onnx.symbolic_opset9 import ma...

[View in documentation](modeling_sew_d.py_docs.md)

### `symbolic`

Occurrences: 2

Context: ... inputGrad, None, None      @staticmethod     def symbolic(g, self, mask, dim):         import torch.onnx.sy...

[View in documentation](modeling_sew_d.py_docs.md)

### `symbolic_helper`

Occurrences: 1

Context: ...ic(g, self, mask, dim):         import torch.onnx.symbolic_helper as sym_help         from torch.onnx.symbolic_opse...

[View in documentation](modeling_sew_d.py_docs.md)

### `symbolic_opset12`

Occurrences: 2

Context: ...-> torch._C.Value:         from torch.onnx import symbolic_opset12          dropout_p = local_ctx         if isinsta...

[View in documentation](modeling_sew_d.py_docs.md)

### `target_lang`

Occurrences: 14

Context: ...DPreTrainedModel):     def __init__(self, config, target_lang: Optional[str] = None):         r"""         targ...

[View in documentation](modeling_sew_d.py_docs.md)

### `target_length`

Occurrences: 2

Context: ...labels (`torch.LongTensor` of shape `(batch_size, target_length)`, *optional*):             Labels for connection...

[View in documentation](modeling_sew_d.py_docs.md)

### `target_lengths`

Occurrences: 2

Context: ...            labels_mask = labels >= 0             target_lengths = labels_mask.sum(-1)             flattened_targe...

[View in documentation](modeling_sew_d.py_docs.md)

### `tgt_embed_dim`

Occurrences: 3

Context: ...t_len = src_len * self.squeeze_factor             tgt_embed_dim = src_embed_dim // self.squeeze_factor           ...

[View in documentation](modeling_sew_d.py_docs.md)

### `tgt_len`

Occurrences: 2

Context: ... src_embed_dim = hidden_states.size()             tgt_len = src_len * self.squeeze_factor             tgt_e...

[View in documentation](modeling_sew_d.py_docs.md)

### `tie_weights`

Occurrences: 3

Context: ...inal processing         self.post_init()      def tie_weights(self, missing_keys=None):         """         Thi...

[View in documentation](modeling_sew_d.py_docs.md)

### `to_i`

Occurrences: 2

Context: ...max          mask_cast_value = g.op("Cast", mask, to_i=sym_help.cast_pytorch_to_onnx["Long"])         r_...

[View in documentation](modeling_sew_d.py_docs.md)

### `torch`

Occurrences: 115

Context: ...import Optional, Union  import numpy as np import torch from torch import nn from torch.nn import CrossEn...

[View in documentation](modeling_sew_d.py_docs.md)

### `torch.nn`

Occurrences: 2

Context: ...umpy as np import torch from torch import nn from torch.nn import CrossEntropyLoss, LayerNorm  from ... impo...

[View in documentation](modeling_sew_d.py_docs.md)

### `torch.onnx`

Occurrences: 4

Context: ... def symbolic(g, self, mask, dim):         import torch.onnx.symbolic_helper as sym_help         from torch.on...

[View in documentation](modeling_sew_d.py_docs.md)

### `torch.onnx.symbolic_helper`

Occurrences: 1

Context: ... def symbolic(g, self, mask, dim):         import torch.onnx.symbolic_helper as sym_help         from torch.onnx.symbolic_opse...

[View in documentation](modeling_sew_d.py_docs.md)

### `torch.onnx.symbolic_opset9`

Occurrences: 2

Context: ...rch.onnx.symbolic_helper as sym_help         from torch.onnx.symbolic_opset9 import masked_fill, softmax          mask_cast_va...

[View in documentation](modeling_sew_d.py_docs.md)

### `transformers.models.bert.modeling_bert.BertIntermediate`

Occurrences: 1

Context: ...          return attention_output   # Copied from transformers.models.bert.modeling_bert.BertIntermediate with Bert->SEWD class SEWDIntermediate(nn.Module)...

[View in documentation](modeling_sew_d.py_docs.md)

### `transformers.models.deberta.modeling_deberta.c2p_dynamic_expand`

Occurrences: 1

Context: ...urn rel_pos_ids   @torch.jit.script # Copied from transformers.models.deberta.modeling_deberta.c2p_dynamic_expand def c2p_dynamic_expand(c2p_pos, query_layer, rela...

[View in documentation](modeling_sew_d.py_docs.md)

### `transformers.models.deberta.modeling_deberta.p2c_dynamic_expand`

Occurrences: 1

Context: ..._pos.size(-1)])   @torch.jit.script # Copied from transformers.models.deberta.modeling_deberta.p2c_dynamic_expand def p2c_dynamic_expand(c2p_pos, query_layer, key_...

[View in documentation](modeling_sew_d.py_docs.md)

### `transformers.models.deberta.modeling_deberta.pos_dynamic_expand`

Occurrences: 1

Context: ...ayer.size(-2)])   @torch.jit.script # Copied from transformers.models.deberta.modeling_deberta.pos_dynamic_expand def pos_dynamic_expand(pos_index, p2c_att, key_la...

[View in documentation](modeling_sew_d.py_docs.md)

### `transformers.models.deberta_v2.modeling_deberta_v2`

Occurrences: 1

Context: ...      ```python     >>> import torch     >>> from transformers.models.deberta_v2.modeling_deberta_v2 import XSoftmax      >>> # Make a tensor     >>> ...

[View in documentation](modeling_sew_d.py_docs.md)

### `transformers.models.sew.modeling_sew.SEWModel`

Occurrences: 1

Context: ...rn attention_mask   @auto_docstring # Copied from transformers.models.sew.modeling_sew.SEWModel with SEW->SEWD, layer_norm_eps->feature_layer_nor...

[View in documentation](modeling_sew_d.py_docs.md)

### `transformers.models.sew.modeling_sew.SEWPositionalConvEmbedding`

Occurrences: 1

Context: ...tes)         return hidden_states   # Copied from transformers.models.sew.modeling_sew.SEWPositionalConvEmbedding with SEW->SEWD class SEWDPositionalConvEmbedding(...

[View in documentation](modeling_sew_d.py_docs.md)

### `transformers.models.sew.modeling_sew.SEWUpsampling`

Occurrences: 1

Context: ...ove]         return hidden_states   # Copied from transformers.models.sew.modeling_sew.SEWUpsampling with SEW->SEWD class SEWDUpsampling(nn.Module):  ...

[View in documentation](modeling_sew_d.py_docs.md)

### `transformers.models.wav2vec2.modeling_wav2vec2.Wav2Vec2FeatureEncoder`

Occurrences: 1

Context: ...im)          return hidden_states   # Copied from transformers.models.wav2vec2.modeling_wav2vec2.Wav2Vec2FeatureEncoder with Wav2Vec2->SEWD class SEWDFeatureEncoder(nn.M...

[View in documentation](modeling_sew_d.py_docs.md)

### `transformers.models.wav2vec2.modeling_wav2vec2.Wav2Vec2ForCTC`

Occurrences: 1

Context: ...ral Classification (CTC).     """ ) # Copied from transformers.models.wav2vec2.modeling_wav2vec2.Wav2Vec2ForCTC with Wav2Vec2->SEWD, wav2vec2->sew_d, WAV2VEC2->S...

[View in documentation](modeling_sew_d.py_docs.md)

### `transformers.models.wav2vec2.modeling_wav2vec2.Wav2Vec2ForSequenceClassification`

Occurrences: 1

Context: ...ERB     Keyword Spotting.     """ ) # Copied from transformers.models.wav2vec2.modeling_wav2vec2.Wav2Vec2ForSequenceClassification with Wav2Vec2->SEWD, wav2vec2->sew_d, WAV2VEC2->S...

[View in documentation](modeling_sew_d.py_docs.md)

### `transformers.models.wav2vec2.modeling_wav2vec2.Wav2Vec2GroupNormConvLayer`

Occurrences: 1

Context: ...tes)         return hidden_states   # Copied from transformers.models.wav2vec2.modeling_wav2vec2.Wav2Vec2GroupNormConvLayer with Wav2Vec2->SEWD class SEWDGroupNormConvLayer(...

[View in documentation](modeling_sew_d.py_docs.md)

### `transformers.models.wav2vec2.modeling_wav2vec2.Wav2Vec2LayerNormConvLayer`

Occurrences: 1

Context: ...tes)         return hidden_states   # Copied from transformers.models.wav2vec2.modeling_wav2vec2.Wav2Vec2LayerNormConvLayer with Wav2Vec2->SEWD class SEWDLayerNormConvLayer(...

[View in documentation](modeling_sew_d.py_docs.md)

### `transformers.models.wav2vec2.modeling_wav2vec2.Wav2Vec2Model._mask_hidden_states`

Occurrences: 1

Context: ...ssing         self.post_init()      # Copied from transformers.models.wav2vec2.modeling_wav2vec2.Wav2Vec2Model._mask_hidden_states     def _mask_hidden_states(         self,       ...

[View in documentation](modeling_sew_d.py_docs.md)

### `transformers.models.wav2vec2.modeling_wav2vec2.Wav2Vec2NoLayerNormConvLayer`

Occurrences: 1

Context: ... = mask      return mask, dropout   # Copied from transformers.models.wav2vec2.modeling_wav2vec2.Wav2Vec2NoLayerNormConvLayer with Wav2Vec2->SEWD class SEWDNoLayerNormConvLaye...

[View in documentation](modeling_sew_d.py_docs.md)

### `transformers.models.wav2vec2.modeling_wav2vec2.Wav2Vec2SamePadLayer`

Occurrences: 1

Context: ...es)          return hidden_states   # Copied from transformers.models.wav2vec2.modeling_wav2vec2.Wav2Vec2SamePadLayer with Wav2Vec2->SEW class SEWDSamePadLayer(nn.Modu...

[View in documentation](modeling_sew_d.py_docs.md)

### `transformers.models.wav2vec2.modeling_wav2vec2._compute_mask_indices`

Occurrences: 1

Context: ..._HIDDEN_STATES_START_POSITION = 1   # Copied from transformers.models.wav2vec2.modeling_wav2vec2._compute_mask_indices def _compute_mask_indices(     shape: tuple[int, ...

[View in documentation](modeling_sew_d.py_docs.md)

### `transpose_for_scores`

Occurrences: 8

Context: ... StableDropout(config.attention_dropout)      def transpose_for_scores(self, x, attention_heads):         new_x_shape = ...

[View in documentation](modeling_sew_d.py_docs.md)

### `type_as`

Occurrences: 2

Context: ...lative_pos > -mid),         torch.tensor(mid - 1).type_as(relative_pos),         torch.abs(relative_pos),  ...

[View in documentation](modeling_sew_d.py_docs.md)

### `typing`

Occurrences: 1

Context: ...rt math from collections.abc import Sequence from typing import Optional, Union  import numpy as np import...

[View in documentation](modeling_sew_d.py_docs.md)

### `use_return_dict`

Occurrences: 3

Context: ..._dict if return_dict is not None else self.config.use_return_dict          extract_features = self.feature_extracto...

[View in documentation](modeling_sew_d.py_docs.md)

### `use_weighted_layer_sum`

Occurrences: 3

Context: ...ormer layers + input embeddings         if config.use_weighted_layer_sum:             self.layer_weights = nn.Parameter(to...

[View in documentation](modeling_sew_d.py_docs.md)

### `value_layer`

Occurrences: 2

Context: ...hidden_states), self.num_attention_heads)         value_layer = self.transpose_for_scores(self.value_proj(hidde...

[View in documentation](modeling_sew_d.py_docs.md)

### `value_proj`

Occurrences: 2

Context: ...size, self.all_head_size, bias=True)         self.value_proj = nn.Linear(config.hidden_size, self.all_head_siz...

[View in documentation](modeling_sew_d.py_docs.md)

### `value_t`

Occurrences: 3

Context: ... "Cast",             g.op("Sub", g.op("Constant", value_t=torch.tensor(1, dtype=torch.int64)), mask_cast_va...

[View in documentation](modeling_sew_d.py_docs.md)

### `vocab_size`

Occurrences: 10

Context: ...self.target_lang = target_lang          if config.vocab_size is None:             raise ValueError(           ...

[View in documentation](modeling_sew_d.py_docs.md)

### `weight_g`

Occurrences: 6

Context: ...r(self.conv, "parametrizations"):                 weight_g = self.conv.parametrizations.weight.original0    ...

[View in documentation](modeling_sew_d.py_docs.md)

### `weight_norm`

Occurrences: 7

Context: ... stride=config.squeeze_factor,         )          weight_norm = nn.utils.weight_norm         if hasattr(nn.util...

[View in documentation](modeling_sew_d.py_docs.md)

### `weight_v`

Occurrences: 6

Context: ...parametrizations.weight.original0                 weight_v = self.conv.parametrizations.weight.original1    ...

[View in documentation](modeling_sew_d.py_docs.md)

### `zero_infinity`

Occurrences: 1

Context: ...lf.config.ctc_loss_reduction,                     zero_infinity=self.config.ctc_zero_infinity,                 ) ...

[View in documentation](modeling_sew_d.py_docs.md)

