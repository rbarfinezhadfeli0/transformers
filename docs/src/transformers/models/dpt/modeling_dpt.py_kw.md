# Keywords: modeling_dpt.py

**File**: `src/transformers/models/dpt/modeling_dpt.py`
**Keywords extracted**: 250

---

## Keyword Index

### `ACT2FN`

Occurrences: 5

Context: ...initialization as init from ...activations import ACT2FN from ...modeling_layers import GradientCheckpoint...

[View in documentation](modeling_dpt.py_docs.md)

### `ALL_ATTENTION_FUNCTIONS`

Occurrences: 2

Context: ...nticSegmenterOutput from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import ...

[View in documentation](modeling_dpt.py_docs.md)

### `AutoImageProcessor`

Occurrences: 4

Context: ...   ```python         >>> from transformers import AutoImageProcessor, DPTForDepthEstimation         >>> import torch  ...

[View in documentation](modeling_dpt.py_docs.md)

### `BaseModelOutput`

Occurrences: 4

Context: ...heckpointingLayer from ...modeling_outputs import BaseModelOutput, DepthEstimatorOutput, SemanticSegmenterOutput fr...

[View in documentation](modeling_dpt.py_docs.md)

### `BaseModelOutputWithIntermediateActivations`

Occurrences: 6

Context: ...in the context of Vision models.:     """ ) class BaseModelOutputWithIntermediateActivations(ModelOutput):     r"""     last_hidden_states (`t...

[View in documentation](modeling_dpt.py_docs.md)

### `BaseModelOutputWithPoolingAndIntermediateActivations`

Occurrences: 4

Context: ...sed by the model at later stages.     """ ) class BaseModelOutputWithPoolingAndIntermediateActivations(ModelOutput):     r"""     pooler_output (`torch....

[View in documentation](modeling_dpt.py_docs.md)

### `Callable`

Occurrences: 2

Context: ...mport collections.abc from collections.abc import Callable from dataclasses import dataclass from typing imp...

[View in documentation](modeling_dpt.py_docs.md)

### `CrossEntropyLoss`

Occurrences: 2

Context: ...t torch from torch import nn from torch.nn import CrossEntropyLoss  from ... import initialization as init from ...a...

[View in documentation](modeling_dpt.py_docs.md)

### `DPTAuxiliaryHead`

Occurrences: 2

Context: ...head(hidden_states)         return logits   class DPTAuxiliaryHead(nn.Module):     def __init__(self, config: DPTCon...

[View in documentation](modeling_dpt.py_docs.md)

### `DPTConfig`

Occurrences: 32

Context: ...check_model_inputs from .configuration_dpt import DPTConfig   logger = logging.get_logger(__name__)   @datacl...

[View in documentation](modeling_dpt.py_docs.md)

### `DPTDepthEstimationHead`

Occurrences: 2

Context: ...on_stage(features)          return output   class DPTDepthEstimationHead(nn.Module):     """     Output head consisting of...

[View in documentation](modeling_dpt.py_docs.md)

### `DPTFeatureFusionLayer`

Occurrences: 2

Context: ...ck_hidden_sizes)):             self.layers.append(DPTFeatureFusionLayer(config))      def forward(self, hidden_states):  ...

[View in documentation](modeling_dpt.py_docs.md)

### `DPTFeatureFusionStage`

Occurrences: 3

Context: ...hidden_state)         return hidden_state   class DPTFeatureFusionStage(nn.Module):     def __init__(self, config: DPTCon...

[View in documentation](modeling_dpt.py_docs.md)

### `DPTForDepthEstimation`

Occurrences: 4

Context: ...al layers) e.g. for KITTI, NYUv2.     """ ) class DPTForDepthEstimation(DPTPreTrainedModel):     def __init__(self, confi...

[View in documentation](modeling_dpt.py_docs.md)

### `DPTForSemanticSegmentation`

Occurrences: 4

Context: ...es)         return logits   @auto_docstring class DPTForSemanticSegmentation(DPTPreTrainedModel):     def __init__(self, confi...

[View in documentation](modeling_dpt.py_docs.md)

### `DPTModel`

Occurrences: 4

Context: ...dule.position_embeddings)   @auto_docstring class DPTModel(DPTPreTrainedModel):     def __init__(self, confi...

[View in documentation](modeling_dpt.py_docs.md)

### `DPTNeck`

Occurrences: 4

Context: ...oled_output)         return pooled_output   class DPTNeck(nn.Module):     """     DPTNeck. A neck is a modu...

[View in documentation](modeling_dpt.py_docs.md)

### `DPTPreActResidualLayer`

Occurrences: 3

Context: ...tate)          return fused_hidden_states   class DPTPreActResidualLayer(nn.Module):     """     ResidualConvUnit, pre-act...

[View in documentation](modeling_dpt.py_docs.md)

### `DPTPreTrainedModel`

Occurrences: 5

Context: ...      return hidden_state   @auto_docstring class DPTPreTrainedModel(PreTrainedModel):     config: DPTConfig     base_...

[View in documentation](modeling_dpt.py_docs.md)

### `DPTReassembleLayer`

Occurrences: 3

Context: ...   elif i > 1:                 self.layers.append(DPTReassembleLayer(config, channels=config.neck_hidden_sizes[i], fac...

[View in documentation](modeling_dpt.py_docs.md)

### `DPTReassembleStage`

Occurrences: 3

Context: ...if all_hidden_states else None,         )   class DPTReassembleStage(nn.Module):     """     This class reassembles th...

[View in documentation](modeling_dpt.py_docs.md)

### `DPTSelfAttention`

Occurrences: 4

Context: ...modeling_vit.ViTSelfAttention with ViT->DPT class DPTSelfAttention(nn.Module):     def __init__(self, config: DPTCon...

[View in documentation](modeling_dpt.py_docs.md)

### `DPTSemanticSegmentationHead`

Occurrences: 2

Context: ... attentions=outputs.attentions,         )   class DPTSemanticSegmentationHead(nn.Module):     def __init__(self, config: DPTCon...

[View in documentation](modeling_dpt.py_docs.md)

### `DPTViTAttention`

Occurrences: 3

Context: ...fAttention, ViTSelfOutput->DPTViTSelfOutput class DPTViTAttention(nn.Module):     def __init__(self, config: DPTCon...

[View in documentation](modeling_dpt.py_docs.md)

### `DPTViTEmbeddings`

Occurrences: 3

Context: ...tivations=output_hidden_states,         )   class DPTViTEmbeddings(nn.Module):     """     Construct the CLS token, ...

[View in documentation](modeling_dpt.py_docs.md)

### `DPTViTEncoder`

Occurrences: 2

Context: ...ith Dinov2Config->DPTConfig, Dinov2->DPTViT class DPTViTEncoder(nn.Module):     def __init__(self, config: DPTCon...

[View in documentation](modeling_dpt.py_docs.md)

### `DPTViTHybridEmbeddings`

Occurrences: 3

Context: ...nal[tuple[torch.FloatTensor, ...]] = None   class DPTViTHybridEmbeddings(nn.Module):     """     This class turns `pixel_v...

[View in documentation](modeling_dpt.py_docs.md)

### `DPTViTIntermediate`

Occurrences: 4

Context: ...diate with ViTConfig->DPTConfig, ViTIntermediate->DPTViTIntermediate class DPTViTIntermediate(nn.Module):     def __in...

[View in documentation](modeling_dpt.py_docs.md)

### `DPTViTLayer`

Occurrences: 3

Context: ...TIntermediate, ViTOutput->DPTViTOutput, ViTLayer->DPTViTLayer class DPTViTLayer(GradientCheckpointingLayer):   ...

[View in documentation](modeling_dpt.py_docs.md)

### `DPTViTOutput`

Occurrences: 4

Context: ...t.ViTOutput with ViTConfig->DPTConfig, ViTOutput->DPTViTOutput class DPTViTOutput(nn.Module):     def __init__(s...

[View in documentation](modeling_dpt.py_docs.md)

### `DPTViTPatchEmbeddings`

Occurrences: 2

Context: ...fig.hidden_size))         self.patch_embeddings = DPTViTPatchEmbeddings(config)         num_patches = self.patch_embeddin...

[View in documentation](modeling_dpt.py_docs.md)

### `DPTViTPooler`

Occurrences: 3

Context: ... eps=config.layer_norm_eps)         self.pooler = DPTViTPooler(config) if add_pooling_layer else None          #...

[View in documentation](modeling_dpt.py_docs.md)

### `DPTViTSelfOutput`

Occurrences: 4

Context: ...fOutput with ViTConfig->DPTConfig, ViTSelfOutput->DPTViTSelfOutput class DPTViTSelfOutput(nn.Module):     """     Th...

[View in documentation](modeling_dpt.py_docs.md)

### `DepthEstimatorOutput`

Occurrences: 3

Context: ... from ...modeling_outputs import BaseModelOutput, DepthEstimatorOutput, SemanticSegmenterOutput from ...modeling_utils i...

[View in documentation](modeling_dpt.py_docs.md)

### `FloatTensor`

Occurrences: 16

Context: ...lOutput):     r"""     last_hidden_states (`torch.FloatTensor` of shape `(batch_size, sequence_length, hidden_s...

[View in documentation](modeling_dpt.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ...ions import ACT2FN from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutput, ...

[View in documentation](modeling_dpt.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...-8 # Copyright 2022 Intel Labs, OpenMMLab and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modeling_dpt.py_docs.md)

### `Image`

Occurrences: 6

Context: ...ass DPTViTPatchEmbeddings(nn.Module):     """     Image to Patch Embedding.      """      def __init__(se...

[View in documentation](modeling_dpt.py_docs.md)

### `LayerNorm`

Occurrences: 3

Context: ...Output(config)         self.layernorm_before = nn.LayerNorm(config.hidden_size, eps=config.layer_norm_eps)   ...

[View in documentation](modeling_dpt.py_docs.md)

### `LongTensor`

Occurrences: 4

Context: ...torch.FloatTensor,         labels: Optional[torch.LongTensor] = None,         output_hidden_states: Optional[b...

[View in documentation](modeling_dpt.py_docs.md)

### `ModelOutput`

Occurrences: 3

Context: ...ocessing_utils import Unpack from ...utils import ModelOutput, TransformersKwargs, auto_docstring, logging, tor...

[View in documentation](modeling_dpt.py_docs.md)

### `ModuleList`

Occurrences: 6

Context: ...     self.config = config         self.layer = nn.ModuleList([DPTViTLayer(config) for _ in range(config.num_hi...

[View in documentation](modeling_dpt.py_docs.md)

### `NotImplementedError`

Occurrences: 1

Context: ...         if labels is not None:             raise NotImplementedError("Training is not implemented yet")          if se...

[View in documentation](modeling_dpt.py_docs.md)

### `Optional`

Occurrences: 20

Context: ...m dataclasses import dataclass from typing import Optional  import torch from torch import nn from torch.nn ...

[View in documentation](modeling_dpt.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ......modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...ut...

[View in documentation](modeling_dpt.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch DPT (Dense Prediction Transformers) model.  This ...

[View in documentation](modeling_dpt.py_docs.md)

### `ResidualConvUnit`

Occurrences: 1

Context: ...ss DPTPreActResidualLayer(nn.Module):     """     ResidualConvUnit, pre-activate residual unit.      Args:         c...

[View in documentation](modeling_dpt.py_docs.md)

### `SemanticSegmenterOutput`

Occurrences: 3

Context: ...uts import BaseModelOutput, DepthEstimatorOutput, SemanticSegmenterOutput from ...modeling_utils import ALL_ATTENTION_FUNCT...

[View in documentation](modeling_dpt.py_docs.md)

### `TransformersKwargs`

Occurrences: 2

Context: ...s import Unpack from ...utils import ModelOutput, TransformersKwargs, auto_docstring, logging, torch_int from ...utils...

[View in documentation](modeling_dpt.py_docs.md)

### `TypeError`

Occurrences: 1

Context: ...(hidden_states, (tuple, list)):             raise TypeError("hidden_states should be a tuple or list of tenso...

[View in documentation](modeling_dpt.py_docs.md)

### `Unpack`

Occurrences: 2

Context: ..., PreTrainedModel from ...processing_utils import Unpack from ...utils import ModelOutput, TransformersKwa...

[View in documentation](modeling_dpt.py_docs.md)

### `ValueError`

Occurrences: 8

Context: ...n(self.backbone.channels) != 3:             raise ValueError(f"Expected backbone to have 3 output features, go...

[View in documentation](modeling_dpt.py_docs.md)

### `__init__`

Occurrences: 46

Context: ...e consumed by a     Transformer.     """      def __init__(self, config: DPTConfig, feature_size: Optional[t...

[View in documentation](modeling_dpt.py_docs.md)

### `_get_backbone_hidden_size`

Occurrences: 4

Context: ..._projects = nn.ModuleList()         hidden_size = _get_backbone_hidden_size(config)         for i in range(len(config.neck_hi...

[View in documentation](modeling_dpt.py_docs.md)

### `_init_reassemble_dpt`

Occurrences: 2

Context: ...dpt_hybrid(config)         else:             self._init_reassemble_dpt(config)          self.neck_ignore_stages = config...

[View in documentation](modeling_dpt.py_docs.md)

### `_init_reassemble_dpt_hybrid`

Occurrences: 2

Context: ...t()         if config.is_hybrid:             self._init_reassemble_dpt_hybrid(config)         else:             self._init_reas...

[View in documentation](modeling_dpt.py_docs.md)

### `_init_weights`

Occurrences: 2

Context: ...elfAttention,     }      @torch.no_grad()     def _init_weights(self, module):         """Initialize the weights"...

[View in documentation](modeling_dpt.py_docs.md)

### `_resize_pos_embed`

Occurrences: 4

Context: ...1, num_patches + 1, config.hidden_size))      def _resize_pos_embed(self, posemb, grid_size_height, grid_size_width, ...

[View in documentation](modeling_dpt.py_docs.md)

### `add_pooling_layer`

Occurrences: 5

Context: ...Model):     def __init__(self, config: DPTConfig, add_pooling_layer: bool = True):         r"""         add_pooling_l...

[View in documentation](modeling_dpt.py_docs.md)

### `add_projection`

Occurrences: 1

Context: ...         self.projection = None         if config.add_projection:             self.projection = nn.Conv2d(256, 256...

[View in documentation](modeling_dpt.py_docs.md)

### `align_corner`

Occurrences: 1

Context: ... *optional*, defaults to `True`):             The align_corner setting for bilinear upsample.     """      def _...

[View in documentation](modeling_dpt.py_docs.md)

### `align_corners`

Occurrences: 11

Context: ...on class defining the model architecture.         align_corners (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](modeling_dpt.py_docs.md)

### `all_head_size`

Occurrences: 5

Context: ...n_size / config.num_attention_heads)         self.all_head_size = self.num_attention_heads * self.attention_head_...

[View in documentation](modeling_dpt.py_docs.md)

### `all_hidden_states`

Occurrences: 5

Context: ...states: bool = False) -> BaseModelOutput:         all_hidden_states = [hidden_states] if output_hidden_states else No...

[View in documentation](modeling_dpt.py_docs.md)

### `attention_head_size`

Occurrences: 4

Context: ...n_heads = config.num_attention_heads         self.attention_head_size = int(config.hidden_size / config.num_attention_h...

[View in documentation](modeling_dpt.py_docs.md)

### `attention_interface`

Occurrences: 3

Context: ...states).view(*new_shape).transpose(1, 2)          attention_interface: Callable = eager_attention_forward         if se...

[View in documentation](modeling_dpt.py_docs.md)

### `attention_mask`

Occurrences: 5

Context: ...  key: torch.Tensor,     value: torch.Tensor,     attention_mask: Optional[torch.Tensor],     scaling: Optional[fl...

[View in documentation](modeling_dpt.py_docs.md)

### `attention_output`

Occurrences: 2

Context: ...rm = self.layernorm_before(hidden_states)         attention_output = self.attention(hidden_states_norm)          # f...

[View in documentation](modeling_dpt.py_docs.md)

### `attention_probs`

Occurrences: 2

Context: ...fig._attn_implementation]          context_layer, attention_probs = attention_interface(             self,         ...

[View in documentation](modeling_dpt.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 1

Context: ...tion_head_size         self.dropout_prob = config.attention_probs_dropout_prob         self.scaling = self.attention_head_size**...

[View in documentation](modeling_dpt.py_docs.md)

### `attn_output`

Occurrences: 4

Context: ...eights, p=dropout, training=module.training)      attn_output = torch.matmul(attn_weights, value)     attn_outp...

[View in documentation](modeling_dpt.py_docs.md)

### `attn_weights`

Occurrences: 9

Context: ...y" and "key" to get the raw attention scores.     attn_weights = torch.matmul(query, key.transpose(2, 3)) * scal...

[View in documentation](modeling_dpt.py_docs.md)

### `auto_docstring`

Occurrences: 10

Context: ... ...utils import ModelOutput, TransformersKwargs, auto_docstring, logging, torch_int from ...utils.backbone_utils ...

[View in documentation](modeling_dpt.py_docs.md)

### `auxiliary_head`

Occurrences: 3

Context: ... DPTSemanticSegmentationHead(config)         self.auxiliary_head = DPTAuxiliaryHead(config) if config.use_auxiliar...

[View in documentation](modeling_dpt.py_docs.md)

### `auxiliary_logits`

Occurrences: 4

Context: ...       logits = self.head(hidden_states)          auxiliary_logits = None         if self.auxiliary_head is not None...

[View in documentation](modeling_dpt.py_docs.md)

### `auxiliary_loss`

Occurrences: 2

Context: ... = loss_fct(upsampled_logits, labels)             auxiliary_loss = loss_fct(upsampled_auxiliary_logits, labels)   ...

[View in documentation](modeling_dpt.py_docs.md)

### `auxiliary_loss_weight`

Occurrences: 1

Context: ...abels)             loss = main_loss + self.config.auxiliary_loss_weight * auxiliary_loss          return SemanticSegmente...

[View in documentation](modeling_dpt.py_docs.md)

### `backbone_config`

Occurrences: 7

Context: ... _get_backbone_hidden_size(config):     if config.backbone_config is not None and config.is_hybrid is False:       ...

[View in documentation](modeling_dpt.py_docs.md)

### `backbone_featmap_shape`

Occurrences: 1

Context: ...size is None:             feat_map_shape = config.backbone_featmap_shape             feature_size = feat_map_shape[-2:]   ...

[View in documentation](modeling_dpt.py_docs.md)

### `backbone_hidden_states`

Occurrences: 6

Context: ...              ]             else:                 backbone_hidden_states = outputs.intermediate_activations               ...

[View in documentation](modeling_dpt.py_docs.md)

### `backbone_out_indices`

Occurrences: 6

Context: ...     # only keep certain features based on config.backbone_out_indices             # note that the hidden_states also in...

[View in documentation](modeling_dpt.py_docs.md)

### `backbone_output`

Occurrences: 3

Context: ...size, width // self.patch_size         )          backbone_output = self.backbone(pixel_values)          features =...

[View in documentation](modeling_dpt.py_docs.md)

### `backbone_utils`

Occurrences: 1

Context: ... auto_docstring, logging, torch_int from ...utils.backbone_utils import load_backbone from ...utils.generic import...

[View in documentation](modeling_dpt.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...Model(PreTrainedModel):     config: DPTConfig     base_model_prefix = "dpt"     main_input_name = "pixel_values"     ...

[View in documentation](modeling_dpt.py_docs.md)

### `batch_size`

Occurrences: 23

Context: ...ast_hidden_states (`torch.FloatTensor` of shape `(batch_size, sequence_length, hidden_size)`):         Sequenc...

[View in documentation](modeling_dpt.py_docs.md)

### `can_return_tuple`

Occurrences: 3

Context: ...import load_backbone from ...utils.generic import can_return_tuple, check_model_inputs from .configuration_dpt impor...

[View in documentation](modeling_dpt.py_docs.md)

### `check_model_inputs`

Occurrences: 2

Context: ...ne from ...utils.generic import can_return_tuple, check_model_inputs from .configuration_dpt import DPTConfig   logger...

[View in documentation](modeling_dpt.py_docs.md)

### `chunk_size_feed_forward`

Occurrences: 2

Context: ...TConfig):         super().__init__()         self.chunk_size_feed_forward = config.chunk_size_feed_forward         self.seq...

[View in documentation](modeling_dpt.py_docs.md)

### `cls_token`

Occurrences: 8

Context: ...re_dim, hidden_size, kernel_size=1)          self.cls_token = nn.Parameter(torch.zeros(1, 1, config.hidden_si...

[View in documentation](modeling_dpt.py_docs.md)

### `cls_tokens`

Occurrences: 4

Context: ...ion(features).flatten(2).transpose(1, 2)          cls_tokens = self.cls_token.expand(batch_size, -1, -1)      ...

[View in documentation](modeling_dpt.py_docs.md)

### `collections.abc`

Occurrences: 7

Context: ...seg/models/decode_heads/dpt_head.py.  """  import collections.abc from collections.abc import Callable from datacla...

[View in documentation](modeling_dpt.py_docs.md)

### `configuration_dpt`

Occurrences: 1

Context: ...import can_return_tuple, check_model_inputs from .configuration_dpt import DPTConfig   logger = logging.get_logger(__...

[View in documentation](modeling_dpt.py_docs.md)

### `context_layer`

Occurrences: 5

Context: ...CTIONS[self.config._attn_implementation]          context_layer, attention_probs = attention_interface(          ...

[View in documentation](modeling_dpt.py_docs.md)

### `custom_intro`

Occurrences: 3

Context: ...ogger(__name__)   @dataclass @auto_docstring(     custom_intro="""     Base class for model's outputs that also ...

[View in documentation](modeling_dpt.py_docs.md)

### `dataclass`

Occurrences: 3

Context: ...tions.abc import Callable from dataclasses import dataclass from typing import Optional  import torch from to...

[View in documentation](modeling_dpt.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...ons.abc from collections.abc import Callable from dataclasses import dataclass from typing import Optional  imp...

[View in documentation](modeling_dpt.py_docs.md)

### `decode_heads`

Occurrences: 1

Context: ...pen-mmlab/mmsegmentation/blob/master/mmseg/models/decode_heads/dpt_head.py.  """  import collections.abc from co...

[View in documentation](modeling_dpt.py_docs.md)

### `defining`

Occurrences: 3

Context: ...TConfig]`):             Model configuration class defining the model architecture.     """      def __init__...

[View in documentation](modeling_dpt.py_docs.md)

### `different`

Occurrences: 1

Context: ..."""Feature fusion layer, merges feature maps from different stages.      Args:         config (`[DPTConfig]`)...

[View in documentation](modeling_dpt.py_docs.md)

### `dpt_head`

Occurrences: 1

Context: ...egmentation/blob/master/mmseg/models/decode_heads/dpt_head.py.  """  import collections.abc from collections...

[View in documentation](modeling_dpt.py_docs.md)

### `dropout_prob`

Occurrences: 2

Context: ...ion_heads * self.attention_head_size         self.dropout_prob = config.attention_probs_dropout_prob         sel...

[View in documentation](modeling_dpt.py_docs.md)

### `eager_attention_forward`

Occurrences: 3

Context: ...opied from transformers.models.bert.modeling_bert.eager_attention_forward def eager_attention_forward(     module: nn.Modul...

[View in documentation](modeling_dpt.py_docs.md)

### `embedding_last_hidden_states`

Occurrences: 2

Context: ...tivations = self.embeddings(pixel_values)         embedding_last_hidden_states = embedding_output.last_hidden_states          en...

[View in documentation](modeling_dpt.py_docs.md)

### `embedding_output`

Occurrences: 3

Context: ...tates = self.config.output_hidden_states          embedding_output: BaseModelOutputWithIntermediateActivations = sel...

[View in documentation](modeling_dpt.py_docs.md)

### `embedding_size`

Occurrences: 1

Context: ...num_attention_heads != 0 and not hasattr(config, "embedding_size"):             raise ValueError(                 ...

[View in documentation](modeling_dpt.py_docs.md)

### `encoder_outputs`

Occurrences: 3

Context: ...es = embedding_output.last_hidden_states          encoder_outputs: BaseModelOutput = self.encoder(             embe...

[View in documentation](modeling_dpt.py_docs.md)

### `expand_as`

Occurrences: 1

Context: ...                 readout = cls_token.unsqueeze(1).expand_as(hidden_state)                     # concatenate t...

[View in documentation](modeling_dpt.py_docs.md)

### `feat_map_shape`

Occurrences: 3

Context: ...age          if feature_size is None:             feat_map_shape = config.backbone_featmap_shape             featu...

[View in documentation](modeling_dpt.py_docs.md)

### `feature_dim`

Occurrences: 4

Context: ...    self.backbone = load_backbone(config)         feature_dim = self.backbone.channels[-1]         if len(self....

[View in documentation](modeling_dpt.py_docs.md)

### `feature_maps`

Occurrences: 3

Context: ...pixel_values)          features = backbone_output.feature_maps[-1]          # Retrieve also the intermediate act...

[View in documentation](modeling_dpt.py_docs.md)

### `feature_shape`

Occurrences: 3

Context: ...permute(0, 3, 1, 2).contiguous()                  feature_shape = hidden_state.shape                 if self.conf...

[View in documentation](modeling_dpt.py_docs.md)

### `feature_size`

Occurrences: 8

Context: ...   """      def __init__(self, config: DPTConfig, feature_size: Optional[tuple[int, int]] = None):         super...

[View in documentation](modeling_dpt.py_docs.md)

### `first_token_tensor`

Occurrences: 2

Context: ...rresponding         # to the first token.         first_token_tensor = hidden_states[:, 0]         pooled_output = sel...

[View in documentation](modeling_dpt.py_docs.md)

### `forward`

Occurrences: 23

Context: ...emb_grid], dim=1)          return posemb      def forward(         self, pixel_values: torch.Tensor, interp...

[View in documentation](modeling_dpt.py_docs.md)

### `forward_with_filtered_kwargs`

Occurrences: 1

Context: ... is not None:             outputs = self.backbone.forward_with_filtered_kwargs(pixel_values, output_hidden_states=True, **kwargs...

[View in documentation](modeling_dpt.py_docs.md)

### `from`

Occurrences: 33

Context: ...e_heads/dpt_head.py.  """  import collections.abc from collections.abc import Callable from dataclasses ...

[View in documentation](modeling_dpt.py_docs.md)

### `from_pretrained`

Occurrences: 4

Context: ...         >>> image_processor = AutoImageProcessor.from_pretrained("Intel/dpt-large")         >>> model = DPTForDept...

[View in documentation](modeling_dpt.py_docs.md)

### `fused_hidden_state`

Occurrences: 6

Context: ...s[::-1]          fused_hidden_states = []         fused_hidden_state = None         for hidden_state, layer in zip(hid...

[View in documentation](modeling_dpt.py_docs.md)

### `fused_hidden_states`

Occurrences: 3

Context: ...     hidden_states = hidden_states[::-1]          fused_hidden_states = []         fused_hidden_state = None         fo...

[View in documentation](modeling_dpt.py_docs.md)

### `fusion_hidden_size`

Occurrences: 12

Context: ...self.convolution1 = nn.Conv2d(             config.fusion_hidden_size,             config.fusion_hidden_size,          ...

[View in documentation](modeling_dpt.py_docs.md)

### `fusion_stage`

Occurrences: 2

Context: ...ng=1, bias=False))          # fusion         self.fusion_stage = DPTFeatureFusionStage(config)      def forward(...

[View in documentation](modeling_dpt.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ...inal processing         self.post_init()      def get_input_embeddings(self):         if self.config.is_hybrid:         ...

[View in documentation](modeling_dpt.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...iguration_dpt import DPTConfig   logger = logging.get_logger(__name__)   @dataclass @auto_docstring(     custo...

[View in documentation](modeling_dpt.py_docs.md)

### `gradient_checkpointing`

Occurrences: 1

Context: ...in range(config.num_hidden_layers)])         self.gradient_checkpointing = False      def forward(self, hidden_states: tor...

[View in documentation](modeling_dpt.py_docs.md)

### `grid_size_height`

Occurrences: 6

Context: ...n_size))      def _resize_pos_embed(self, posemb, grid_size_height, grid_size_width, start_index=1):         posemb_...

[View in documentation](modeling_dpt.py_docs.md)

### `grid_size_width`

Occurrences: 6

Context: ..._resize_pos_embed(self, posemb, grid_size_height, grid_size_width, start_index=1):         posemb_tok = posemb[:, :...

[View in documentation](modeling_dpt.py_docs.md)

### `head_in_index`

Occurrences: 2

Context: ...        hidden_states = hidden_states[self.config.head_in_index]          if self.projection is not None:        ...

[View in documentation](modeling_dpt.py_docs.md)

### `hidden_act`

Occurrences: 5

Context: ...g.intermediate_size)         if isinstance(config.hidden_act, str):             self.intermediate_act_fn = ACT...

[View in documentation](modeling_dpt.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 3

Context: ...n_size))         self.dropout = nn.Dropout(config.hidden_dropout_prob)         self.config = config      def _resize_po...

[View in documentation](modeling_dpt.py_docs.md)

### `hidden_size`

Occurrences: 40

Context: ...atTensor` of shape `(batch_size, sequence_length, hidden_size)`):         Sequence of hidden-states at the outp...

[View in documentation](modeling_dpt.py_docs.md)

### `hidden_state`

Occurrences: 64

Context: ...one.         """         out = []          for i, hidden_state in enumerate(hidden_states):             if i not...

[View in documentation](modeling_dpt.py_docs.md)

### `hidden_states`

Occurrences: 104

Context: ...er_output: Optional[torch.FloatTensor] = None     hidden_states: Optional[tuple[torch.FloatTensor, ...]] = None  ...

[View in documentation](modeling_dpt.py_docs.md)

### `hidden_states_norm`

Occurrences: 2

Context: ...en_states: torch.Tensor) -> torch.Tensor:         hidden_states_norm = self.layernorm_before(hidden_states)         at...

[View in documentation](modeling_dpt.py_docs.md)

### `ignore_index`

Occurrences: 1

Context: ...hted loss             loss_fct = CrossEntropyLoss(ignore_index=self.config.semantic_loss_ignore_index)          ...

[View in documentation](modeling_dpt.py_docs.md)

### `image_processor`

Occurrences: 5

Context: ...(requests.get(url, stream=True).raw)          >>> image_processor = AutoImageProcessor.from_pretrained("Intel/dpt-l...

[View in documentation](modeling_dpt.py_docs.md)

### `image_size`

Occurrences: 26

Context: ...int]] = None):         super().__init__()         image_size, patch_size = config.image_size, config.patch_siz...

[View in documentation](modeling_dpt.py_docs.md)

### `in_channels`

Occurrences: 1

Context: ..._size(config)         self.projection = nn.Conv2d(in_channels=hidden_size, out_channels=channels, kernel_size=1...

[View in documentation](modeling_dpt.py_docs.md)

### `initialization`

Occurrences: 1

Context: ...torch.nn import CrossEntropyLoss  from ... import initialization as init from ...activations import ACT2FN from .....

[View in documentation](modeling_dpt.py_docs.md)

### `input_modalities`

Occurrences: 1

Context: ... = "dpt"     main_input_name = "pixel_values"     input_modalities = "image"     supports_gradient_checkpointing = T...

[View in documentation](modeling_dpt.py_docs.md)

### `input_tensor`

Occurrences: 3

Context: ...   def forward(self, hidden_states: torch.Tensor, input_tensor: torch.Tensor) -> torch.Tensor:         hidden_st...

[View in documentation](modeling_dpt.py_docs.md)

### `intermediate_act_fn`

Occurrences: 3

Context: ...nstance(config.hidden_act, str):             self.intermediate_act_fn = ACT2FN[config.hidden_act]         else:        ...

[View in documentation](modeling_dpt.py_docs.md)

### `intermediate_activations`

Occurrences: 9

Context: ...at the output of the last layer of the model.     intermediate_activations (`tuple(torch.FloatTensor)`, *optional*):        ...

[View in documentation](modeling_dpt.py_docs.md)

### `intermediate_size`

Occurrences: 2

Context: ...self.dense = nn.Linear(config.hidden_size, config.intermediate_size)         if isinstance(config.hidden_act, str):  ...

[View in documentation](modeling_dpt.py_docs.md)

### `interpolate_pos_encoding`

Occurrences: 2

Context: ...orward(         self, pixel_values: torch.Tensor, interpolate_pos_encoding: bool = False     ) -> BaseModelOutputWithInterme...

[View in documentation](modeling_dpt.py_docs.md)

### `is_causal`

Occurrences: 3

Context: ...ing = self.attention_head_size**-0.5         self.is_causal = False          self.query = nn.Linear(config.hi...

[View in documentation](modeling_dpt.py_docs.md)

### `is_hybrid`

Occurrences: 8

Context: ...  self.layers = nn.ModuleList()         if config.is_hybrid:             self._init_reassemble_dpt_hybrid(con...

[View in documentation](modeling_dpt.py_docs.md)

### `kernel_size`

Occurrences: 17

Context: ....projection = nn.Conv2d(feature_dim, hidden_size, kernel_size=1)          self.cls_token = nn.Parameter(torch.z...

[View in documentation](modeling_dpt.py_docs.md)

### `key_layer`

Occurrences: 2

Context: ...ttention_heads, self.attention_head_size          key_layer = self.key(hidden_states).view(*new_shape).transp...

[View in documentation](modeling_dpt.py_docs.md)

### `last_hidden_state`

Occurrences: 4

Context: ...ates of the model at various layers.     """      last_hidden_state: Optional[torch.FloatTensor] = None     pooler_ou...

[View in documentation](modeling_dpt.py_docs.md)

### `last_hidden_states`

Occurrences: 5

Context: ...ntermediateActivations(ModelOutput):     r"""     last_hidden_states (`torch.FloatTensor` of shape `(batch_size, seque...

[View in documentation](modeling_dpt.py_docs.md)

### `layer_module`

Occurrences: 2

Context: ... if output_hidden_states else None         for i, layer_module in enumerate(self.layer):             hidden_stat...

[View in documentation](modeling_dpt.py_docs.md)

### `layer_norm_eps`

Occurrences: 3

Context: ...ore = nn.LayerNorm(config.hidden_size, eps=config.layer_norm_eps)         self.layernorm_after = nn.LayerNorm(conf...

[View in documentation](modeling_dpt.py_docs.md)

### `layer_output`

Occurrences: 6

Context: ...norm is also applied after self-attention         layer_output = self.layernorm_after(hidden_states)         lay...

[View in documentation](modeling_dpt.py_docs.md)

### `layernorm_after`

Occurrences: 2

Context: ...den_size, eps=config.layer_norm_eps)         self.layernorm_after = nn.LayerNorm(config.hidden_size, eps=config.lay...

[View in documentation](modeling_dpt.py_docs.md)

### `layernorm_before`

Occurrences: 2

Context: ...  self.output = DPTViTOutput(config)         self.layernorm_before = nn.LayerNorm(config.hidden_size, eps=config.lay...

[View in documentation](modeling_dpt.py_docs.md)

### `load_backbone`

Occurrences: 3

Context: ...ng, torch_int from ...utils.backbone_utils import load_backbone from ...utils.generic import can_return_tuple, ch...

[View in documentation](modeling_dpt.py_docs.md)

### `loss_fct`

Occurrences: 3

Context: ...)             # compute weighted loss             loss_fct = CrossEntropyLoss(ignore_index=self.config.seman...

[View in documentation](modeling_dpt.py_docs.md)

### `main_input_name`

Occurrences: 1

Context: ...nfig: DPTConfig     base_model_prefix = "dpt"     main_input_name = "pixel_values"     input_modalities = "image"  ...

[View in documentation](modeling_dpt.py_docs.md)

### `main_loss`

Occurrences: 2

Context: ...lf.config.semantic_loss_ignore_index)             main_loss = loss_fct(upsampled_logits, labels)             ...

[View in documentation](modeling_dpt.py_docs.md)

### `model_type`

Occurrences: 1

Context: ...one_config is not None and config.backbone_config.model_type == "swinv2":             self.reassemble_stage = ...

[View in documentation](modeling_dpt.py_docs.md)

### `modeling_bert`

Occurrences: 1

Context: ...beddings   # Copied from transformers.models.bert.modeling_bert.eager_attention_forward def eager_attention_forwa...

[View in documentation](modeling_dpt.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...as init from ...activations import ACT2FN from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modeling_dpt.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutput, DepthEstimatorOutput, Sem...

[View in documentation](modeling_dpt.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...hEstimatorOutput, SemanticSegmenterOutput from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel f...

[View in documentation](modeling_dpt.py_docs.md)

### `modeling_vit`

Occurrences: 7

Context: ...n_weights   # Copied from transformers.models.vit.modeling_vit.ViTSelfAttention with ViT->DPT class DPTSelfAtten...

[View in documentation](modeling_dpt.py_docs.md)

### `neck_hidden_sizes`

Occurrences: 10

Context: ...mension of the hidden states according to `config.neck_hidden_sizes`.     3. Resizing the spatial dimensions (height,...

[View in documentation](modeling_dpt.py_docs.md)

### `neck_ignore_stages`

Occurrences: 3

Context: ...  self._init_reassemble_dpt(config)          self.neck_ignore_stages = config.neck_ignore_stages      def _init_reasse...

[View in documentation](modeling_dpt.py_docs.md)

### `new_context_layer_shape`

Occurrences: 2

Context: ...aining else self.dropout_prob,         )          new_context_layer_shape = context_layer.size()[:-2] + (self.all_head_size...

[View in documentation](modeling_dpt.py_docs.md)

### `new_shape`

Occurrences: 4

Context: ...      batch_size = hidden_states.shape[0]         new_shape = batch_size, -1, self.num_attention_heads, self....

[View in documentation](modeling_dpt.py_docs.md)

### `no_grad`

Occurrences: 2

Context: ..."attentions": DPTSelfAttention,     }      @torch.no_grad()     def _init_weights(self, module):         ""...

[View in documentation](modeling_dpt.py_docs.md)

### `num_attention_heads`

Occurrences: 7

Context: ...__init__()         if config.hidden_size % config.num_attention_heads != 0 and not hasattr(config, "embedding_size"):  ...

[View in documentation](modeling_dpt.py_docs.md)

### `num_channels`

Occurrences: 23

Context: ...class turns `pixel_values` of shape `(batch_size, num_channels, height, width)` into the initial     `hidden_sta...

[View in documentation](modeling_dpt.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...leList([DPTViTLayer(config) for _ in range(config.num_hidden_layers)])         self.gradient_checkpointing = False   ...

[View in documentation](modeling_dpt.py_docs.md)

### `num_labels`

Occurrences: 5

Context: ..._dropout),             nn.Conv2d(features, config.num_labels, kernel_size=1),             nn.Upsample(scale_fa...

[View in documentation](modeling_dpt.py_docs.md)

### `num_patches`

Occurrences: 8

Context: ...c.Iterable) else (patch_size, patch_size)         num_patches = (image_size[1] // patch_size[1]) * (image_size[...

[View in documentation](modeling_dpt.py_docs.md)

### `numpy`

Occurrences: 2

Context: ...ation         >>> import torch         >>> import numpy as np         >>> from PIL import Image         >...

[View in documentation](modeling_dpt.py_docs.md)

### `old_grid_size`

Occurrences: 6

Context: ...   posemb_grid = posemb[0, start_index:]          old_grid_size = torch_int(len(posemb_grid) ** 0.5)          pos...

[View in documentation](modeling_dpt.py_docs.md)

### `out_channels`

Occurrences: 1

Context: ...f.projection = nn.Conv2d(in_channels=hidden_size, out_channels=channels, kernel_size=1)          # up/down sampl...

[View in documentation](modeling_dpt.py_docs.md)

### `output_hidden_states`

Occurrences: 23

Context: ...e activations to use them at later stages         output_hidden_states = [backbone_output.feature_maps[index] for index ...

[View in documentation](modeling_dpt.py_docs.md)

### `patch_embeddings`

Occurrences: 4

Context: ...rch.zeros(1, 1, config.hidden_size))         self.patch_embeddings = DPTViTPatchEmbeddings(config)         num_patch...

[View in documentation](modeling_dpt.py_docs.md)

### `patch_height`

Occurrences: 8

Context: ... forward(self, hidden_states: list[torch.Tensor], patch_height=None, patch_width=None) -> list[torch.Tensor]:   ...

[View in documentation](modeling_dpt.py_docs.md)

### `patch_size`

Occurrences: 34

Context: ...):         super().__init__()         image_size, patch_size = config.image_size, config.patch_size         nu...

[View in documentation](modeling_dpt.py_docs.md)

### `patch_width`

Occurrences: 8

Context: ...en_states: list[torch.Tensor], patch_height=None, patch_width=None) -> list[torch.Tensor]:         """         ...

[View in documentation](modeling_dpt.py_docs.md)

### `pixel_values`

Occurrences: 19

Context: ...eddings(nn.Module):     """     This class turns `pixel_values` of shape `(batch_size, num_channels, height, wid...

[View in documentation](modeling_dpt.py_docs.md)

### `pooled_output`

Occurrences: 6

Context: ..._output = self.layernorm(sequence_output)         pooled_output = self.pooler(sequence_output) if self.pooler is ...

[View in documentation](modeling_dpt.py_docs.md)

### `pooler_act`

Occurrences: 1

Context: ...put_size)         self.activation = ACT2FN[config.pooler_act]      def forward(self, hidden_states: torch.Tens...

[View in documentation](modeling_dpt.py_docs.md)

### `pooler_output`

Occurrences: 3

Context: ...ntermediateActivations(ModelOutput):     r"""     pooler_output (`torch.FloatTensor` of shape `(batch_size, hidde...

[View in documentation](modeling_dpt.py_docs.md)

### `pooler_output_size`

Occurrences: 1

Context: ...self.dense = nn.Linear(config.hidden_size, config.pooler_output_size)         self.activation = ACT2FN[config.pooler_a...

[View in documentation](modeling_dpt.py_docs.md)

### `posemb_grid`

Occurrences: 18

Context: ...     posemb_tok = posemb[:, :start_index]         posemb_grid = posemb[0, start_index:]          old_grid_size ...

[View in documentation](modeling_dpt.py_docs.md)

### `posemb_tok`

Occurrences: 4

Context: ..._height, grid_size_width, start_index=1):         posemb_tok = posemb[:, :start_index]         posemb_grid = p...

[View in documentation](modeling_dpt.py_docs.md)

### `position_embeddings`

Occurrences: 9

Context: ...rch.zeros(1, 1, config.hidden_size))         self.position_embeddings = nn.Parameter(torch.zeros(1, num_patches + 1, co...

[View in documentation](modeling_dpt.py_docs.md)

### `post_init`

Occurrences: 3

Context: ...e weights and apply final processing         self.post_init()      def get_input_embeddings(self):         if...

[View in documentation](modeling_dpt.py_docs.md)

### `post_process_depth_estimation`

Occurrences: 1

Context: ...      >>> post_processed_output = image_processor.post_process_depth_estimation(         ...     outputs,         ...     target_...

[View in documentation](modeling_dpt.py_docs.md)

### `post_processed_output`

Occurrences: 2

Context: ...   >>> # interpolate to original size         >>> post_processed_output = image_processor.post_process_depth_estimation( ...

[View in documentation](modeling_dpt.py_docs.md)

### `predicted_depth`

Occurrences: 11

Context: ...hidden_states = nn.ReLU()(hidden_states)          predicted_depth = self.head(hidden_states)         predicted_dept...

[View in documentation](modeling_dpt.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ... ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...utils import ModelOutput, T...

[View in documentation](modeling_dpt.py_docs.md)

### `qkv_bias`

Occurrences: 3

Context: ...nfig.hidden_size, self.all_head_size, bias=config.qkv_bias)         self.key = nn.Linear(config.hidden_size,...

[View in documentation](modeling_dpt.py_docs.md)

### `query_layer`

Occurrences: 2

Context: ..._states).view(*new_shape).transpose(1, 2)         query_layer = self.query(hidden_states).view(*new_shape).tran...

[View in documentation](modeling_dpt.py_docs.md)

### `readout_projects`

Occurrences: 6

Context: ...ity check is done on the config file         self.readout_projects = nn.ModuleList()         hidden_size = _get_back...

[View in documentation](modeling_dpt.py_docs.md)

### `readout_type`

Occurrences: 6

Context: ...readout ([CLS]) token according to        `config.readout_type`.     2. Project the channel dimension of the hid...

[View in documentation](modeling_dpt.py_docs.md)

### `reassemble_factors`

Occurrences: 2

Context: ... zip(range(len(config.neck_hidden_sizes)), config.reassemble_factors):             if i <= 1:                 self.lay...

[View in documentation](modeling_dpt.py_docs.md)

### `reassemble_stage`

Occurrences: 4

Context: ...e_config.model_type == "swinv2":             self.reassemble_stage = None         else:             self.reassemble_...

[View in documentation](modeling_dpt.py_docs.md)

### `reassembles`

Occurrences: 1

Context: ...eassembleStage(nn.Module):     """     This class reassembles the hidden states of the backbone into image-like...

[View in documentation](modeling_dpt.py_docs.md)

### `requests`

Occurrences: 4

Context: ...     >>> from PIL import Image         >>> import requests          >>> url = "http://images.cocodataset.org...

[View in documentation](modeling_dpt.py_docs.md)

### `residual_feature_map_index`

Occurrences: 2

Context: ... got {len(self.backbone.channels)}")         self.residual_feature_map_index = [0, 1]  # Always take the output of the first a...

[View in documentation](modeling_dpt.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ...       >>> inputs = image_processor(images=image, return_tensors="pt")          >>> with torch.no_grad():         ...

[View in documentation](modeling_dpt.py_docs.md)

### `scale_factor`

Occurrences: 3

Context: ...functional.interpolate(             hidden_state, scale_factor=2, mode="bilinear", align_corners=self.align_corn...

[View in documentation](modeling_dpt.py_docs.md)

### `self_attn_output`

Occurrences: 2

Context: ...en_states: torch.Tensor) -> torch.Tensor:         self_attn_output, _ = self.attention(hidden_states)         output...

[View in documentation](modeling_dpt.py_docs.md)

### `semantic_classifier_dropout`

Occurrences: 1

Context: ...         nn.ReLU(),             nn.Dropout(config.semantic_classifier_dropout),             nn.Conv2d(features, config.num_labe...

[View in documentation](modeling_dpt.py_docs.md)

### `semantic_loss_ignore_index`

Occurrences: 1

Context: ...s_fct = CrossEntropyLoss(ignore_index=self.config.semantic_loss_ignore_index)             main_loss = loss_fct(upsampled_logit...

[View in documentation](modeling_dpt.py_docs.md)

### `seq_len`

Occurrences: 1

Context: ...tch_embeddings(pixel_values)          batch_size, seq_len, _ = embeddings.size()          # add the [CLS] t...

[View in documentation](modeling_dpt.py_docs.md)

### `seq_len_dim`

Occurrences: 1

Context: ...ard = config.chunk_size_feed_forward         self.seq_len_dim = 1         self.attention = DPTViTAttention(conf...

[View in documentation](modeling_dpt.py_docs.md)

### `seq_length`

Occurrences: 1

Context: ...states` (patch embeddings) of shape `(batch_size, seq_length, hidden_size)` to be consumed by a     Transforme...

[View in documentation](modeling_dpt.py_docs.md)

### `sequence_length`

Occurrences: 5

Context: ...tates (`torch.FloatTensor` of shape `(batch_size, sequence_length, hidden_size)`):         Sequence of hidden-state...

[View in documentation](modeling_dpt.py_docs.md)

### `sequence_output`

Occurrences: 5

Context: ...den_states=output_hidden_states         )         sequence_output = encoder_outputs.last_hidden_state          sequ...

[View in documentation](modeling_dpt.py_docs.md)

### `start_index`

Occurrences: 6

Context: ...(self, posemb, grid_size_height, grid_size_width, start_index=1):         posemb_tok = posemb[:, :start_index] ...

[View in documentation](modeling_dpt.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ..."pixel_values"     input_modalities = "image"     supports_gradient_checkpointing = True     _supports_sdpa = True     _supports_fl...

[View in documentation](modeling_dpt.py_docs.md)

### `target_sizes`

Occurrences: 1

Context: ...imation(         ...     outputs,         ...     target_sizes=[(image.height, image.width)],         ... )     ...

[View in documentation](modeling_dpt.py_docs.md)

### `tie_last_hidden_states`

Occurrences: 1

Context: ...eddings.patch_embeddings      @check_model_inputs(tie_last_hidden_states=False)     @auto_docstring     def forward(      ...

[View in documentation](modeling_dpt.py_docs.md)

### `torch`

Occurrences: 78

Context: ...ort dataclass from typing import Optional  import torch from torch import nn from torch.nn import CrossEn...

[View in documentation](modeling_dpt.py_docs.md)

### `torch.nn`

Occurrences: 1

Context: ... Optional  import torch from torch import nn from torch.nn import CrossEntropyLoss  from ... import initiali...

[View in documentation](modeling_dpt.py_docs.md)

### `torch_int`

Occurrences: 4

Context: ...put, TransformersKwargs, auto_docstring, logging, torch_int from ...utils.backbone_utils import load_backbone...

[View in documentation](modeling_dpt.py_docs.md)

### `transformers`

Occurrences: 11

Context: ...e(1, 2)         return embeddings   # Copied from transformers.models.bert.modeling_bert.eager_attention_forward...

[View in documentation](modeling_dpt.py_docs.md)

### `transformers.models.bert.modeling_bert.eager_attention_forward`

Occurrences: 1

Context: ...e(1, 2)         return embeddings   # Copied from transformers.models.bert.modeling_bert.eager_attention_forward def eager_attention_forward(     module: nn.Modul...

[View in documentation](modeling_dpt.py_docs.md)

### `transformers.models.dinov2.modeling_dinov2.Dinov2Encoder`

Occurrences: 1

Context: ...tes)          return layer_output   # Copied from transformers.models.dinov2.modeling_dinov2.Dinov2Encoder with Dinov2Config->DPTConfig, Dinov2->DPTViT clas...

[View in documentation](modeling_dpt.py_docs.md)

### `transformers.models.vit.modeling_vit.ViTAttention`

Occurrences: 1

Context: ...tes)         return hidden_states   # Copied from transformers.models.vit.modeling_vit.ViTAttention with ViTConfig->DPTConfig, ViTSelfAttention->DPTS...

[View in documentation](modeling_dpt.py_docs.md)

### `transformers.models.vit.modeling_vit.ViTIntermediate`

Occurrences: 1

Context: ...den_states)         return output   # Copied from transformers.models.vit.modeling_vit.ViTIntermediate with ViTConfig->DPTConfig, ViTIntermediate->DPTVi...

[View in documentation](modeling_dpt.py_docs.md)

### `transformers.models.vit.modeling_vit.ViTLayer`

Occurrences: 1

Context: ...nsor         return hidden_states   # Copied from transformers.models.vit.modeling_vit.ViTLayer with ViTConfig->DPTConfig, ViTAttention->DPTViTAt...

[View in documentation](modeling_dpt.py_docs.md)

### `transformers.models.vit.modeling_vit.ViTOutput`

Occurrences: 1

Context: ...tes)         return hidden_states   # Copied from transformers.models.vit.modeling_vit.ViTOutput with ViTConfig->DPTConfig, ViTOutput->DPTViTOutpu...

[View in documentation](modeling_dpt.py_docs.md)

### `transformers.models.vit.modeling_vit.ViTPooler`

Occurrences: 1

Context: ..._outputs.hidden_states,         )   # Copied from transformers.models.vit.modeling_vit.ViTPooler with ViTConfig->DPTConfig, ViTPooler->DPTViTPoole...

[View in documentation](modeling_dpt.py_docs.md)

### `transformers.models.vit.modeling_vit.ViTSelfAttention`

Occurrences: 1

Context: ... return attn_output, attn_weights   # Copied from transformers.models.vit.modeling_vit.ViTSelfAttention with ViT->DPT class DPTSelfAttention(nn.Module): ...

[View in documentation](modeling_dpt.py_docs.md)

### `transformers.models.vit.modeling_vit.ViTSelfOutput`

Occurrences: 1

Context: ...rn context_layer, attention_probs   # Copied from transformers.models.vit.modeling_vit.ViTSelfOutput with ViTConfig->DPTConfig, ViTSelfOutput->DPTViTS...

[View in documentation](modeling_dpt.py_docs.md)

### `turns`

Occurrences: 1

Context: ...bridEmbeddings(nn.Module):     """     This class turns `pixel_values` of shape `(batch_size, num_channel...

[View in documentation](modeling_dpt.py_docs.md)

### `typing`

Occurrences: 1

Context: ...t Callable from dataclasses import dataclass from typing import Optional  import torch from torch import n...

[View in documentation](modeling_dpt.py_docs.md)

### `upsampled_auxiliary_logits`

Occurrences: 2

Context: ... if auxiliary_logits is not None:                 upsampled_auxiliary_logits = nn.functional.interpolate(                     ...

[View in documentation](modeling_dpt.py_docs.md)

### `upsampled_logits`

Occurrences: 2

Context: ...e logits to the images' original size             upsampled_logits = nn.functional.interpolate(                 logi...

[View in documentation](modeling_dpt.py_docs.md)

### `use_auxiliary_head`

Occurrences: 1

Context: ...xiliary_head = DPTAuxiliaryHead(config) if config.use_auxiliary_head else None          # Initialize weights and apply...

[View in documentation](modeling_dpt.py_docs.md)

### `use_batch_norm`

Occurrences: 5

Context: ...Config):         super().__init__()          self.use_batch_norm = config.use_batch_norm_in_fusion_residual       ...

[View in documentation](modeling_dpt.py_docs.md)

### `use_batch_norm_in_fusion_residual`

Occurrences: 1

Context: ....__init__()          self.use_batch_norm = config.use_batch_norm_in_fusion_residual         use_bias_in_fusion_residual = (          ...

[View in documentation](modeling_dpt.py_docs.md)

### `use_bias_in_fusion_residual`

Occurrences: 5

Context: ... config.use_batch_norm_in_fusion_residual         use_bias_in_fusion_residual = (             config.use_bias_in_fusion_residua...

[View in documentation](modeling_dpt.py_docs.md)

### `value_layer`

Occurrences: 2

Context: ..._states).view(*new_shape).transpose(1, 2)         value_layer = self.value(hidden_states).view(*new_shape).tran...

[View in documentation](modeling_dpt.py_docs.md)

