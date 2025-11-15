# Keywords: modeling_omdet_turbo.py

**File**: `src/transformers/models/omdet_turbo/modeling_omdet_turbo.py`
**Keywords extracted**: 418

---

## Keyword Index

### `ACT2CLS`

Occurrences: 3

Context: ...initialization as init from ...activations import ACT2CLS, ACT2FN from ...file_utils import (     ModelOutp...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `AutoModel`

Occurrences: 2

Context: ...one_utils import load_backbone from ..auto import AutoModel from .configuration_omdet_turbo import OmDetTurbo...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `AutoProcessor`

Occurrences: 2

Context: ...mport Image          >>> from transformers import AutoProcessor, OmDetTurboForObjectDetection          >>> proces...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `BoolTensor`

Occurrences: 2

Context: ...input-ids)         classes_attention_mask (`torch.BoolTensor` of shape `(total_classes (>= batch_size), num_cl...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `ConvNets`

Occurrences: 1

Context: ... introduced by the work "RepVGG: Making VGG-style ConvNets Great Again".     """      def __init__(self, con...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `DeformableDetr`

Occurrences: 1

Context: ....DeformableDetrMultiscaleDeformableAttention with DeformableDetr->OmDetTurbo, Deformable DETR->OmDet-Turbo class O...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `DeformableDetrMultiscaleDeformableAttention`

Occurrences: 1

Context: ...s.models.deformable_detr.modeling_deformable_detr.DeformableDetrMultiscaleDeformableAttention with DeformableDetr->OmDetTurbo, Deformable DETR-...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `FloatTensor`

Occurrences: 60

Context: ...elOutput):     r"""     last_hidden_state (`torch.FloatTensor`):         Last hidden states of the encoder.    ...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ..._4d_attention_mask from ...modeling_layers import GradientCheckpointingLayer from ...modeling_utils import PreTrainedModel fro...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...ng=utf-8 # Copyright 2024 Om Research Lab and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `Image`

Occurrences: 2

Context: ...  >>> import requests         >>> from PIL import Image          >>> from transformers import AutoProcess...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `LayerNorm`

Occurrences: 9

Context: ...self.layer_norms = nn.ModuleList(             [nn.LayerNorm(in_channel_dim, eps=config.layer_norm_eps) for in...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `LongTensor`

Occurrences: 12

Context: ...le attention heads.     classes_structure (`torch.LongTensor`, *optional*):         The number of queried clas...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `ModelOutput`

Occurrences: 6

Context: ...t ACT2CLS, ACT2FN from ...file_utils import (     ModelOutput, ) from ...integrations import use_kernel_forward...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `ModuleList`

Occurrences: 13

Context: ...ad_backbone(config)         self.layer_norms = nn.ModuleList(             [nn.LayerNorm(in_channel_dim, eps=co...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `MultiScaleDeformableAttention`

Occurrences: 4

Context: ...ongTensor] = None   @use_kernel_forward_from_hub("MultiScaleDeformableAttention") # Copied from transformers.models.deformable_de...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `MultiheadAttention`

Occurrences: 1

Context: ...n.Module):     """Equivalent implementation of nn.MultiheadAttention with `batch_first=True`."""      def __init__(sel...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `NotImplementedError`

Occurrences: 1

Context: ...         if labels is not None:             raise NotImplementedError("Training is not implemented yet")          outpu...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `OmDet`

Occurrences: 2

Context: ...s and # limitations under the License. """PyTorch OmDet-Turbo model."""  import math import warnings from...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `OmDetTurbo`

Occurrences: 5

Context: ...ultiscaleDeformableAttention with DeformableDetr->OmDetTurbo, Deformable DETR->OmDet-Turbo class OmDetTurboMul...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `OmDetTurboCSPRepLayer`

Occurrences: 3

Context: ...tTurbo, activation_function->csp_activation class OmDetTurboCSPRepLayer(nn.Module):     """     Cross Stage Partial (CSP)...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `OmDetTurboConfig`

Occurrences: 13

Context: ... AutoModel from .configuration_omdet_turbo import OmDetTurboConfig   logger = logging.get_logger(__name__)   @datacl...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `OmDetTurboConvNormLayer`

Occurrences: 8

Context: ...RTDetrConvNormLayer with RTDetr->OmDetTurbo class OmDetTurboConvNormLayer(nn.Module):     def __init__(self, config, in_cha...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `OmDetTurboDecoder`

Occurrences: 5

Context: ...ustom_intro="""     Base class for outputs of the OmDetTurboDecoder.     """ ) class OmDetTurboDecoderOutput(ModelOut...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `OmDetTurboDecoderOutput`

Occurrences: 2

Context: ...outputs of the OmDetTurboDecoder.     """ ) class OmDetTurboDecoderOutput(ModelOutput):     r"""     last_hidden_state (`to...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `OmDetTurboDeformableTransformerDecoderLayer`

Occurrences: 2

Context: ... = self.res1(x, mlp_out)         return x   class OmDetTurboDeformableTransformerDecoderLayer(GradientCheckpointingLayer):     """     A single...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `OmDetTurboEncoder`

Occurrences: 3

Context: ...tentions          return (hidden_states,)   class OmDetTurboEncoder(nn.Module):     def __init__(self, config: OmDetT...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `OmDetTurboEncoderLayer`

Occurrences: 3

Context: ... (context_layer,)          return outputs   class OmDetTurboEncoderLayer(nn.Module):     def __init__(self, config: OmDetT...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `OmDetTurboEncoderOutput`

Occurrences: 2

Context: ...s of the OmDetTurboHybridEncoder.     """ ) class OmDetTurboEncoderOutput(ModelOutput):     r"""     last_hidden_state (`to...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `OmDetTurboForObjectDetection`

Occurrences: 4

Context: ...for tasks such as COCO detection.     """ ) class OmDetTurboForObjectDetection(OmDetTurboPreTrainedModel):     def __init__(self...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `OmDetTurboHybridEncoder`

Occurrences: 3

Context: ...ustom_intro="""     Base class for outputs of the OmDetTurboHybridEncoder.     """ ) class OmDetTurboEncoderOutput(ModelOut...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `OmDetTurboLRUCache`

Occurrences: 3

Context: ...eturn output.transpose(1, 2).contiguous()   class OmDetTurboLRUCache:     def __init__(self, capacity: int):         s...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `OmDetTurboLanguageBackbone`

Occurrences: 3

Context: ...value         self.cache.move_to_end(key)   class OmDetTurboLanguageBackbone(nn.Module):     def __init__(self, config: OmDetT...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `OmDetTurboMLP`

Occurrences: 4

Context: ...ropout(self.activation(self.linear1(x))))   class OmDetTurboMLP(nn.Module):     """Very simple multi-layer percep...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `OmDetTurboMLPWithDropout`

Occurrences: 2

Context: ...   extracted_states=fpn_states,         )   class OmDetTurboMLPWithDropout(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `OmDetTurboMultiheadAttention`

Occurrences: 3

Context: ...lf.conv3(hidden_state_1 + hidden_state_2)   class OmDetTurboMultiheadAttention(nn.Module):     """Equivalent implementation of n...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `OmDetTurboMultiscaleDeformableAttention`

Occurrences: 3

Context: ...r->OmDetTurbo, Deformable DETR->OmDet-Turbo class OmDetTurboMultiscaleDeformableAttention(nn.Module):     """     Multiscale deformable att...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `OmDetTurboObjectDetectionOutput`

Occurrences: 4

Context: ...string(     custom_intro="""     Output type of [`OmDetTurboObjectDetectionOutput`].     """ ) class OmDetTurboObjectDetectionOutpu...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `OmDetTurboPreTrainedModel`

Occurrences: 4

Context: ...ions else None,         )   @auto_docstring class OmDetTurboPreTrainedModel(PreTrainedModel):     config: OmDetTurboConfig   ...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `OmDetTurboProcessor`

Occurrences: 4

Context: ...ent.              Indices can be obtained using [`OmDetTurboProcessor`]. See [`OmDetTurboProcessor.__call__`] for      ...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `OmDetTurboRepVggBlock`

Occurrences: 2

Context: ...tTurbo, activation_function->csp_activation class OmDetTurboRepVggBlock(nn.Module):     """     RepVGG architecture block...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `OmDetTurboResidualLayer`

Occurrences: 2

Context: ...layers - 1 else layer(x)         return x   class OmDetTurboResidualLayer(nn.Module):     """     A residual connection fol...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `OmDetTurboTaskEncoder`

Occurrences: 2

Context: ...   return self.norm1(x + self.dropout(y))   class OmDetTurboTaskEncoder(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `OmDetTurboVisionBackbone`

Occurrences: 2

Context: ...ode_type {encode_type} is not supported")   class OmDetTurboVisionBackbone(nn.Module):     def __init__(self, config: OmDetT...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `Optional`

Occurrences: 37

Context: ...rom functools import lru_cache from typing import Optional, Union  import torch import torch.nn.functional a...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `OrderedDict`

Occurrences: 2

Context: ...port math import warnings from collections import OrderedDict from dataclasses import dataclass from functools ...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ...tCheckpointingLayer from ...modeling_utils import PreTrainedModel from ...utils import auto_docstring, logging from...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch OmDet-Turbo model."""  import math import warning...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `Tensor`

Occurrences: 20

Context: ...import torch.nn.functional as F from torch import Tensor, nn  from ... import initialization as init from ...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `ValueError`

Occurrences: 8

Context: ...           if mask is None:                 raise ValueError("mask is required for task encoding")            ...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `__init__`

Occurrences: 35

Context: ....contiguous()   class OmDetTurboLRUCache:     def __init__(self, capacity: int):         self.cache = Ordere...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `_cosine_similarity_scaled`

Occurrences: 2

Context: ...lass_embeddings, task_embeddings, task_mask   def _cosine_similarity_scaled(a, b, logit_scale):     a = a / a.norm(dim=2, kee...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `_get_cache_key_at_index`

Occurrences: 3

Context: ..._checkpointing = value      @staticmethod     def _get_cache_key_at_index(input_ids, attention_mask, index):         input_...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `_get_decoder_input`

Occurrences: 2

Context: ...ew_vision_shapes_list, level_start_index      def _get_decoder_input(         self, vision_features, vision_shapes, cl...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `_get_encoder_input`

Occurrences: 2

Context: ...inf)          return anchors, valid_mask      def _get_encoder_input(self, vision_features):         # get projection ...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `_init_weights`

Occurrences: 1

Context: ...= ["image", "text"]      @torch.no_grad()     def _init_weights(self, module):         def linear_init_(module_to...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `_inverse_sigmoid`

Occurrences: 3

Context: ...ss_distance_type}")     return class_logits   def _inverse_sigmoid(x, eps=1e-5):     x = x.clamp(min=0, max=1)     x...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `_prepare_4d_attention_mask`

Occurrences: 2

Context: ..._from_hub from ...modeling_attn_mask_utils import _prepare_4d_attention_mask from ...modeling_layers import GradientCheckpoint...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `_set_gradient_checkpointing`

Occurrences: 1

Context: ...ht)             init.zeros_(module.bias)      def _set_gradient_checkpointing(self, module, value=False):         if isinstance...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `activation_fn`

Occurrences: 2

Context: ...= nn.Dropout(config.encoder_dropout)         self.activation_fn = ACT2FN[config.encoder_feedforward_activation]  ...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `activation_function`

Occurrences: 2

Context: ...t_detr.RTDetrRepVggBlock with RTDetr->OmDetTurbo, activation_function->csp_activation class OmDetTurboRepVggBlock(nn.Mo...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `align_corners`

Occurrences: 1

Context: ...            padding_mode="zeros",                 align_corners=False,             )             sampling_value_l...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `all_attentions`

Occurrences: 5

Context: ...es = () if output_hidden_states else None         all_attentions = () if output_attentions else None         # get...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `all_attns`

Occurrences: 4

Context: ...es = () if output_hidden_states else None         all_attns = () if output_attentions else None         all_s...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `all_cross_attns`

Occurrences: 4

Context: ...attns = () if output_attentions else None         all_cross_attns = () if output_attentions else None         predi...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `all_head_size`

Occurrences: 5

Context: ...t(hidden_size / num_attention_heads)         self.all_head_size = self.num_attention_heads * self.attention_head_...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `all_hidden_states`

Occurrences: 7

Context: ..., denoise_bboxes             )         )          all_hidden_states = () if output_hidden_states else None         al...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `all_self_attns`

Occurrences: 4

Context: ...attns = () if output_attentions else None         all_self_attns = () if output_attentions else None         all_c...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `apply_layernorm_after_vision_backbone`

Occurrences: 3

Context: ...oConfig):         super().__init__()         self.apply_layernorm_after_vision_backbone = config.apply_layernorm_after_vision_backbone   ...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `attention_head_size`

Occurrences: 6

Context: ...ttention_heads = num_attention_heads         self.attention_head_size = int(hidden_size / num_attention_heads)         ...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `attention_mask`

Occurrences: 21

Context: ...elf,         hidden_states: torch.Tensor,         attention_mask: Optional[torch.Tensor] = None,         encoder_h...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `attention_probs`

Occurrences: 5

Context: ...ze the attention scores to probabilities.         attention_probs = nn.functional.softmax(attention_scores, dim=-1)...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `attention_scores`

Occurrences: 6

Context: ...nd "key" to get the raw attention scores.         attention_scores = torch.matmul(query_layer, key_layer.transpose(-...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `attention_weights`

Occurrences: 11

Context: ...nsor,         sampling_locations: Tensor,         attention_weights: Tensor,         im2col_step: int,     ):        ...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `attn_mask`

Occurrences: 1

Context: ...atch_size = task_mask.shape[0]          # compose attn_mask for vision_emb and task_emb fusion         task_f...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `attn_mask_len`

Occurrences: 3

Context: ... src_key_mask = (task_mask == 0).detach()         attn_mask_len = self.num_queries         fusion_size = attn_mas...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `auto_docstring`

Occurrences: 7

Context: ...utils import PreTrainedModel from ...utils import auto_docstring, logging from ...utils.backbone_utils import load...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `backbone_utils`

Occurrences: 1

Context: ...tils import auto_docstring, logging from ...utils.backbone_utils import load_backbone from ..auto import AutoModel...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...reTrainedModel):     config: OmDetTurboConfig     base_model_prefix = "model"     main_input_name = "pixel_values"   ...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `batch_first`

Occurrences: 1

Context: ...ent implementation of nn.MultiheadAttention with `batch_first=True`."""      def __init__(self, config, hidden_...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `batch_ind`

Occurrences: 4

Context: ...w(-1)         # (batch_size, num_queries)         batch_ind = (             torch.arange(end=batch_size, dtyp...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `batch_norm_eps`

Occurrences: 1

Context: ...  self.norm = nn.BatchNorm2d(out_channels, config.batch_norm_eps)         self.activation = nn.Identity() if activ...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `batch_size`

Occurrences: 63

Context: ...last_hidden_state (`torch.FloatTensor` of shape `(batch_size, sequence_length, hidden_size)`):         Sequenc...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `batched_classes_embeddings`

Occurrences: 2

Context: ...n_mask,         classes_structure,     ):         batched_classes_embeddings = self.get_cached_class_embeddings(classes_input_...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `build_2d_sincos_position_embedding`

Occurrences: 2

Context: ...boCSPRepLayer(config))      @staticmethod     def build_2d_sincos_position_embedding(         width, height, embed_dim=256, temperatur...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `cache_key`

Occurrences: 10

Context: ...       input_mask = attention_mask[index]         cache_key = tuple(input_ids[input_mask != 0].tolist())     ...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `cache_size`

Occurrences: 2

Context: ....language_cache_class = OmDetTurboLRUCache(config.cache_size)         self.language_cache_prompt = OmDetTurboL...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `channel_projection_layers`

Occurrences: 6

Context: ...dden_dim for _ in self.in_channels]          self.channel_projection_layers = nn.ModuleList()         for in_channel in self....

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `clamp_min`

Occurrences: 2

Context: ...t_scale):     a = a / a.norm(dim=2, keepdim=True).clamp_min(1e-12)     b = b / b.norm(dim=1, keepdim=True).cl...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `clamp_value`

Occurrences: 3

Context: ...torch.isnan(hidden_states).any():                 clamp_value = torch.finfo(hidden_states.dtype).max - 1000    ...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `class_distance_type`

Occurrences: 11

Context: ...eturn logits_per_image   def get_class_similarity(class_distance_type, cls_feature, class_proj):     logit_scale = torc...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `class_embed_dim`

Occurrences: 8

Context: ..._init__()         self.linear1 = nn.Linear(config.class_embed_dim, config.task_encoder_hidden_dim)         self.act...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `class_embeddings`

Occurrences: 2

Context: ...)             )             start += size         class_embeddings = torch.cat(class_embeddings_regrouped, dim=1)   ...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `class_embeddings_regrouped`

Occurrences: 3

Context: ...class_size = torch.max(classes_structure)         class_embeddings_regrouped = []         start = 0         for size in classe...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `class_features`

Occurrences: 8

Context: ...ut(         self, vision_features, vision_shapes, class_features, denoise_embeddings=None, denoise_bboxes=None    ...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `class_logits`

Occurrences: 3

Context: ...)     if class_distance_type == "cosine":         class_logits = _cosine_similarity_scaled(cls_feature, class_pr...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `class_name`

Occurrences: 2

Context: ...hold=0.3,         >>> )[0]         >>> for score, class_name, box in zip(results["scores"], results["classes"]...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `class_proj`

Occurrences: 4

Context: ...lass_similarity(class_distance_type, cls_feature, class_proj):     logit_scale = torch.tensor(1 / 0.07).log() ...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `class_sequence_length`

Occurrences: 1

Context: ...ence of class features of shape                 `(class_sequence_length, batch_size, class_embed_dim)`.             task_...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `classes_attention_mask`

Occurrences: 7

Context: ..._cached_class_embeddings(self, classes_input_ids, classes_attention_mask):         not_cached_index = []         not_cache...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `classes_input_ids`

Occurrences: 9

Context: ...he_key      def get_cached_class_embeddings(self, classes_input_ids, classes_attention_mask):         not_cached_inde...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `classes_structure`

Occurrences: 12

Context: ...n and multi-scale deformable attention heads.     classes_structure (`torch.LongTensor`, *optional*):         The num...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `cls_feature`

Occurrences: 4

Context: ...e   def get_class_similarity(class_distance_type, cls_feature, class_proj):     logit_scale = torch.tensor(1 / ...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `collections`

Occurrences: 1

Context: ...Turbo model."""  import math import warnings from collections import OrderedDict from dataclasses import datacl...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `configuration_omdet_turbo`

Occurrences: 1

Context: ... load_backbone from ..auto import AutoModel from .configuration_omdet_turbo import OmDetTurboConfig   logger = logging.get_lo...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `context_layer`

Occurrences: 10

Context: ...on_probs = self.dropout(attention_probs)          context_layer = torch.matmul(attention_probs, value_layer)     ...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `conv_norm_activation`

Occurrences: 2

Context: ...  stride=1,                     activation=config.conv_norm_activation,                 )             )             self...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `cross_attention`

Occurrences: 4

Context: ... = reference_points.unsqueeze(2)         outputs, cross_attention = self.cross_attn(             hidden_states=hidd...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `cross_attn`

Occurrences: 2

Context: ...norm_eps)          # cross attention         self.cross_attn = OmDetTurboMultiscaleDeformableAttention(       ...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `csp_activation`

Occurrences: 4

Context: ...ock with RTDetr->OmDetTurbo, activation_function->csp_activation class OmDetTurboRepVggBlock(nn.Module):     """  ...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `cur_mask`

Occurrences: 3

Context: ...dx_to_put = not_cached_index[idx]                 cur_mask = torch.unsqueeze(masks[idx], dim=0).to(self.devi...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `current_load`

Occurrences: 4

Context: ...t()         self.capacity = capacity         self.current_load = 0      def has(self, key) -> bool:         retu...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `custom_intro`

Occurrences: 4

Context: ...ogger(__name__)   @dataclass @auto_docstring(     custom_intro="""     Base class for outputs of the OmDetTurboH...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `d_model`

Occurrences: 14

Context: ...ultiScaleDeformableAttention()          if config.d_model % num_heads != 0:             raise ValueError(  ...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `dataclass`

Occurrences: 4

Context: ...ctions import OrderedDict from dataclasses import dataclass from functools import lru_cache from typing impor...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...warnings from collections import OrderedDict from dataclasses import dataclass from functools import lru_cache ...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `decoder_activation`

Occurrences: 2

Context: ...dden_dim)         self.activation = ACT2FN[config.decoder_activation]         self.dropout = nn.Dropout(config.decoder...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `decoder_attentions`

Occurrences: 3

Context: ...r         plus the initial embedding outputs.     decoder_attentions (`tuple[tuple[torch.FloatTensor]]`, *optional*): ...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `decoder_bbox_head`

Occurrences: 4

Context: ...yers[-1].bias, 0.0)             for mlp in module.decoder_bbox_head:                 init.constant_(mlp.layers[-1].we...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `decoder_bboxes`

Occurrences: 8

Context: ...dden_states + (predicted_class_features,)         decoder_bboxes = []         decoder_classes = []         last_re...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `decoder_class_head`

Occurrences: 2

Context: ...um_layers=3)          # decoder head         self.decoder_class_head = nn.ModuleList(             [nn.Linear(config.cl...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `decoder_class_logits`

Occurrences: 3

Context: ... predicted coordinates logits of the objects.     decoder_class_logits (`torch.FloatTensor` of shape `(batch_size, num_q...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `decoder_classes`

Occurrences: 11

Context: ...    The predicted coordinates of the objects.     decoder_classes (`torch.FloatTensor` of shape `(batch_size, num_q...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `decoder_coord_logits`

Occurrences: 3

Context: ...`torch.FloatTensor`):         The loss value.     decoder_coord_logits (`torch.FloatTensor` of shape `(batch_size, num_q...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `decoder_coords`

Occurrences: 4

Context: ... the output of the last layer of the decoder.     decoder_coords (`torch.FloatTensor` of shape `(batch_size, num_q...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `decoder_dim_feedforward`

Occurrences: 2

Context: ...ar1 = nn.Linear(config.decoder_hidden_dim, config.decoder_dim_feedforward)         self.act = ACT2FN[config.decoder_activat...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `decoder_dropout`

Occurrences: 7

Context: ...ivation]         self.dropout = nn.Dropout(config.decoder_dropout)         self.linear2 = nn.Linear(config.task_enc...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `decoder_embeddings`

Occurrences: 25

Context: ...sor + pos      def forward(         self,         decoder_embeddings,         task_features,         reference_points,...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `decoder_hidden_dim`

Occurrences: 8

Context: ...           config,             hidden_size=config.decoder_hidden_dim,             num_attention_heads=config.decoder_n...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `decoder_hidden_states`

Occurrences: 3

Context: ...ath Aggregation Network (PAN) of the encoder.     decoder_hidden_states (`tuple[torch.FloatTensor]`, *optional*):        ...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `decoder_num_heads`

Occurrences: 2

Context: ...idden_dim,             num_attention_heads=config.decoder_num_heads,             dropout=config.decoder_dropout,     ...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `decoder_num_layers`

Occurrences: 6

Context: ...sformerDecoderLayer(config) for _ in range(config.decoder_num_layers)]         )         self.decoder_num_layers = con...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `decoder_num_points`

Occurrences: 1

Context: ...m_heads=config.decoder_num_heads, n_points=config.decoder_num_points         )         self.dropout2 = nn.Dropout(conf...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `decoder_outputs`

Occurrences: 17

Context: ...s if return_dict else encoder_outputs[-1]         decoder_outputs = self.decoder(             encoder_extracted_sta...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `deformable_detr`

Occurrences: 2

Context: ...ableAttention") # Copied from transformers.models.deformable_detr.modeling_deformable_detr.MultiScaleDeformableAtte...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `denoise_bboxes`

Occurrences: 5

Context: ..._shapes, class_features, denoise_embeddings=None, denoise_bboxes=None     ):         batch_size = len(vision_featu...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `denoise_embeddings`

Occurrences: 5

Context: ..., vision_features, vision_shapes, class_features, denoise_embeddings=None, denoise_bboxes=None     ):         batch_si...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `dim_per_head`

Occurrences: 5

Context: ...g.d_model} and {num_heads}"             )         dim_per_head = config.d_model // num_heads         # check if ...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `disable_custom_kernels`

Occurrences: 2

Context: ...ear(config.d_model, config.d_model)          self.disable_custom_kernels = config.disable_custom_kernels      def with_pos...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `downsample_convs`

Occurrences: 3

Context: ...er(config))          # bottom-up pan         self.downsample_convs = nn.ModuleList()         self.pan_blocks = nn.Mo...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `downsample_feat`

Occurrences: 3

Context: ...feat_high = fpn_feature_maps[idx + 1]             downsample_feat = self.downsample_convs[idx](feat_low)           ...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `embed_dim`

Occurrences: 6

Context: ...:             raise ValueError(                 f"embed_dim (d_model) must be divisible by num_heads, but got...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `embeddings`

Occurrences: 17

Context: ...of `torch.FloatTensor` (one for the output of the embeddings + one for the output of each layer) of shape     ...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `encode_type`

Occurrences: 7

Context: ...      def forward(self, hidden_states, mask=None, encode_type="task"):         text_outputs = self.model(hidden...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `encoder_attention_mask`

Occurrences: 1

Context: ...None,         encoder_hidden_states=None,         encoder_attention_mask=None,         position_embeddings: Optional[torch...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `encoder_attentions`

Occurrences: 3

Context: ...r         plus the initial embedding outputs.     encoder_attentions (`tuple[tuple[torch.FloatTensor]]`, *optional*): ...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `encoder_bbox_head`

Occurrences: 4

Context: ...tTurboDecoder):             init.constant_(module.encoder_bbox_head.layers[-1].weight, 0.0)             init.constant...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `encoder_bboxes`

Occurrences: 5

Context: ...d].view(batch_size, self.num_queries, -1)         encoder_bboxes = reference_points.sigmoid()         if denoise_b...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `encoder_class_head`

Occurrences: 2

Context: ...eps=config.layer_norm_eps)         )         self.encoder_class_head = nn.Linear(config.class_embed_dim, hidden_dim)  ...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `encoder_class_logits`

Occurrences: 7

Context: ... coordinates of the objects from the encoder.     encoder_class_logits (`tuple[torch.FloatTensor]` of shape `(batch_size...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `encoder_class_similarity`

Occurrences: 8

Context: ...ass_head(class_features).permute(1, 2, 0)         encoder_class_similarity = get_class_similarity(             self.class_di...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `encoder_coord_logits`

Occurrences: 7

Context: ...        The predicted classes of the objects.     encoder_coord_logits (`torch.FloatTensor` of shape `(batch_size, num_q...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `encoder_dim_feedforward`

Occurrences: 2

Context: ...fc1 = nn.Linear(config.encoder_hidden_dim, config.encoder_dim_feedforward)         self.fc2 = nn.Linear(config.encoder_dim_...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `encoder_dropout`

Occurrences: 2

Context: ...g.num_attention_heads,             dropout=config.encoder_dropout,         )         self.self_attn_layer_norm = nn...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `encoder_extracted_states`

Occurrences: 5

Context: ...dicted class of the objects from the encoder.     encoder_extracted_states (`torch.FloatTensor`):         The extracted stat...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `encoder_feedforward_activation`

Occurrences: 1

Context: ...opout)         self.activation_fn = ACT2FN[config.encoder_feedforward_activation]         self.encoder_feedforward_dropout = nn.Dr...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `encoder_feedforward_dropout`

Occurrences: 3

Context: ...nfig.encoder_feedforward_activation]         self.encoder_feedforward_dropout = nn.Dropout(config.encoder_feedforward_dropout) ...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `encoder_hidden_dim`

Occurrences: 19

Context: ...p_activation         hidden_channels = int(config.encoder_hidden_dim * config.hidden_expansion)         self.conv1 = O...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `encoder_hidden_states`

Occurrences: 7

Context: ...n and multi-scale deformable attention heads.     encoder_hidden_states (`tuple[torch.FloatTensor]`, *optional*):        ...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `encoder_in_channels`

Occurrences: 2

Context: ...nfig.layer_norm_eps) for in_channel_dim in config.encoder_in_channels]         )      def forward(self, pixel_values): ...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `encoder_layer_index`

Occurrences: 2

Context: ...ate(hidden_states)]         # encoder         for encoder_layer_index, feature_to_project_index in enumerate(self.encod...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `encoder_layers`

Occurrences: 1

Context: ...etTurboEncoderLayer(config) for _ in range(config.encoder_layers)])      def forward(         self, src, src_mask=...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `encoder_outputs`

Occurrences: 9

Context: ...ures = self.vision_backbone(pixel_values)         encoder_outputs = self.encoder(             image_features,      ...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `encoder_outputs_bboxes`

Occurrences: 2

Context: ...t         # (batch_size, height*width, 4)         encoder_outputs_bboxes = self.encoder_bbox_head(predicted_class_features...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `encoder_projection_indices`

Occurrences: 4

Context: ...dden_dim = config.encoder_hidden_dim         self.encoder_projection_indices = config.encoder_projection_indices         self....

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `encoder_states`

Occurrences: 7

Context: ...       hidden_states = inputs_embeddings          encoder_states = () if output_hidden_states else None         al...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `encoder_vision_features`

Occurrences: 4

Context: ...rs[-1].bias, 0.0)             linear_init_(module.encoder_vision_features[0])             init.xavier_uniform_(module.encod...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `eval_size`

Occurrences: 3

Context: ...nfig.positional_encoding_temperature         self.eval_size = config.eval_size         self.out_channels = [s...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `extracted_states`

Occurrences: 5

Context: ...):         Last hidden states of the encoder.     extracted_states (`tuple[torch.FloatTensor]`):         The extract...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `feat_high`

Occurrences: 7

Context: ...ge(len(self.in_channels) - 1, 0, -1):             feat_high = fpn_feature_maps[0]             feat_low = proj...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `feat_low`

Occurrences: 4

Context: ...      feat_high = fpn_feature_maps[0]             feat_low = projected_features[idx - 1]             feat_hi...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `feature_maps`

Occurrences: 1

Context: ...     outputs = self.vision_backbone(pixel_values).feature_maps         if self.apply_layernorm_after_vision_back...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `feature_to_project_index`

Occurrences: 6

Context: ...       # encoder         for encoder_layer_index, feature_to_project_index in enumerate(self.encoder_projection_indices):   ...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `features`

Occurrences: 6

Context: ...put_attentions else None         # get projection features         projected_features = [self.channel_projec...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `file_utils`

Occurrences: 3

Context: ...rom ...activations import ACT2CLS, ACT2FN from ...file_utils import (     ModelOutput, ) from ...integrations ...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `final_layer_norm`

Occurrences: 2

Context: ...dforward, config.encoder_hidden_dim)         self.final_layer_norm = nn.LayerNorm(config.encoder_hidden_dim, eps=con...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `forward`

Occurrences: 20

Context: ...MultiScaleDeformableAttention(nn.Module):     def forward(         self,         value: Tensor,         val...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `fpn_blocks`

Occurrences: 3

Context: ...self.lateral_convs = nn.ModuleList()         self.fpn_blocks = nn.ModuleList()         for _ in range(len(self...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `fpn_feature_maps`

Occurrences: 6

Context: ...          # Feature Pyramid Network (FPN)         fpn_feature_maps = [projected_features[-1]]         for idx in ran...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `fpn_states`

Occurrences: 7

Context: ...         # Path Aggregation Network (PAN)         fpn_states = [fpn_feature_maps[0]]         for idx in range(...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `fps_map`

Occurrences: 2

Context: ...gh, scale_factor=2.0, mode="nearest")             fps_map = self.fpn_blocks[len(self.in_channels) - 1 - idx...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `from`

Occurrences: 30

Context: ...mDet-Turbo model."""  import math import warnings from collections import OrderedDict from dataclasses i...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `from_config`

Occurrences: 1

Context: ...super().__init__()         self.model = AutoModel.from_config(config.text_config)         self.text_projection ...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...tDetection          >>> processor = AutoProcessor.from_pretrained("omlab/omdet-turbo-swin-tiny-hf")         >>> mod...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `functools`

Occurrences: 1

Context: ...rderedDict from dataclasses import dataclass from functools import lru_cache from typing import Optional, Uni...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `fusion_size`

Occurrences: 2

Context: ...         attn_mask_len = self.num_queries         fusion_size = attn_mask_len + task_features.shape[0]         ...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `generate_anchors`

Occurrences: 2

Context: ...f.post_init()      @lru_cache(maxsize=32)     def generate_anchors(self, spatial_shapes=None, grid_size=0.05, device...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `get_cached_class_embeddings`

Occurrences: 2

Context: ...!= 0].tolist())         return cache_key      def get_cached_class_embeddings(self, classes_input_ids, classes_attention_mask):...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `get_cached_task_embeddings`

Occurrences: 2

Context: ....device)         return total_class_embs      def get_cached_task_embeddings(self, tasks_input_ids, tasks_attention_mask):    ...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `get_class_similarity`

Occurrences: 4

Context: ...torch.bmm(a, b)     return logits_per_image   def get_class_similarity(class_distance_type, cls_feature, class_proj):   ...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `get_input_embeddings`

Occurrences: 2

Context: ...nfig.vocab_size         self.post_init()      def get_input_embeddings(self):         return self.language_backbone.mode...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `get_language_embedding`

Occurrences: 2

Context: ...rn total_task_features, total_task_masks      def get_language_embedding(         self,         classes_input_ids,        ...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ..._turbo import OmDetTurboConfig   logger = logging.get_logger(__name__)   @dataclass @auto_docstring(     custo...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `gradient_checkpointing`

Occurrences: 2

Context: ...ce(module, OmDetTurboDecoder):             module.gradient_checkpointing = value      @staticmethod     def _get_cache_key...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `grid_h`

Occurrences: 4

Context: ...e(int(width), dtype=dtype, device=device)         grid_h = torch.arange(int(height), dtype=dtype, device=d...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `grid_sample`

Occurrences: 1

Context: ...nts             sampling_value_l_ = nn.functional.grid_sample(                 value_l_,                 sampli...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `grid_size`

Occurrences: 2

Context: ...  def generate_anchors(self, spatial_shapes=None, grid_size=0.05, device="cpu", dtype=torch.float32):        ...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `grid_w`

Occurrences: 4

Context: ... device="cpu", dtype=torch.float32     ):         grid_w = torch.arange(int(width), dtype=dtype, device=de...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `grid_x`

Occurrences: 2

Context: ...in enumerate(spatial_shapes):             grid_y, grid_x = torch.meshgrid(                 torch.arange(en...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `grid_xy`

Occurrences: 5

Context: ...         indexing="ij",             )             grid_xy = torch.stack([grid_x, grid_y], -1)             v...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `grid_y`

Occurrences: 2

Context: ... width) in enumerate(spatial_shapes):             grid_y, grid_x = torch.meshgrid(                 torch.a...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `hidden_channels`

Occurrences: 10

Context: ...       activation = config.csp_activation         hidden_channels = int(config.encoder_hidden_dim * config.hidden_e...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `hidden_dim`

Occurrences: 29

Context: ...ep: int,     ):         batch_size, _, num_heads, hidden_dim = value.shape         _, num_queries, num_heads, ...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `hidden_expansion`

Occurrences: 2

Context: ...channels = int(config.encoder_hidden_dim * config.hidden_expansion)         self.conv1 = OmDetTurboConvNormLayer(con...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `hidden_layers_dims`

Occurrences: 2

Context: ...__()         self.num_layers = num_layers         hidden_layers_dims = [hidden_dim] * (num_layers - 1)         layers_...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `hidden_size`

Occurrences: 15

Context: ...atTensor` of shape `(batch_size, sequence_length, hidden_size)`):         Sequence of hidden-states at the outp...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `hidden_state`

Occurrences: 11

Context: ...else ACT2CLS[activation]()      def forward(self, hidden_state):         hidden_state = self.conv(hidden_state) ...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `hidden_states`

Occurrences: 66

Context: ...den_state: Optional[torch.FloatTensor] = None     hidden_states: Optional[tuple[torch.FloatTensor]] = None     at...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `idx_to_put`

Occurrences: 5

Context: ...dx, emb in enumerate(embeddings):                 idx_to_put = not_cached_index[idx]                 total_emb...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `image_features`

Occurrences: 2

Context: ...nfig.use_return_dict          loss = None         image_features = self.vision_backbone(pixel_values)         enco...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `in_channel`

Occurrences: 2

Context: ...l_projection_layers = nn.ModuleList()         for in_channel in self.in_channels:             self.channel_pro...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `in_channel_dim`

Occurrences: 2

Context: ..._norms = nn.ModuleList(             [nn.LayerNorm(in_channel_dim, eps=config.layer_norm_eps) for in_channel_dim in...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `in_channels`

Occurrences: 16

Context: ...mLayer(nn.Module):     def __init__(self, config, in_channels, out_channels, kernel_size, stride, padding=None,...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `in_dim`

Occurrences: 2

Context: ...lf.layers = nn.ModuleList(             [nn.Linear(in_dim, out_dim) for in_dim, out_dim in zip(layers_dims[...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `init_reference_points`

Occurrences: 10

Context: ...dicted class of the objects from the encoder.     init_reference_points (`torch.FloatTensor` of shape `(batch_size, num_q...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `init_std`

Occurrences: 1

Context: ....normal_(module.weight, mean=0.0, std=self.config.init_std)             if module.bias is not None:         ...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `initialization`

Occurrences: 1

Context: ...s F from torch import Tensor, nn  from ... import initialization as init from ...activations import ACT2CLS, ACT2F...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `input_dim`

Occurrences: 4

Context: ...tron (also called FFN)"""      def __init__(self, input_dim, hidden_dim, output_dim, num_layers):         sup...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `input_ids`

Occurrences: 4

Context: ...    @staticmethod     def _get_cache_key_at_index(input_ids, attention_mask, index):         input_ids = inpu...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `input_mask`

Occurrences: 2

Context: ...ex):         input_ids = input_ids[index]         input_mask = attention_mask[index]         cache_key = tuple...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `input_modalities`

Occurrences: 1

Context: ... "model"     main_input_name = "pixel_values"     input_modalities = ["image", "text"]      @torch.no_grad()     def...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `inputs_embeddings`

Occurrences: 3

Context: ...ne, :, :]      def forward(         self,         inputs_embeddings=None,         output_attentions=None,         out...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `intermediate_reference_points`

Occurrences: 7

Context: ..., 4)`):         The initial reference points.     intermediate_reference_points (`tuple[tuple[torch.FloatTensor]]`):         The ...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `kernel_size`

Occurrences: 6

Context: ...__init__(self, config, in_channels, out_channels, kernel_size, stride, padding=None, activation=None):         ...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `key_layer`

Occurrences: 2

Context: ...e)             .transpose(1, 2)         )         key_layer = (             self.key(keys).view(batch_size, -...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `key_padding_mask`

Occurrences: 4

Context: ...ining         denoise_embeddings, denoise_bboxes, key_padding_mask = None, None, None         batch_size = task_mask...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `language_backbone`

Occurrences: 6

Context: ... not_cached_index])             embeddings = self.language_backbone(not_cached_classes_ids, encode_type="class")     ...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `language_cache_class`

Occurrences: 4

Context: ... classes_attention_mask, idx)             if self.language_cache_class.has(cache_key):                 total_embeddings....

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `language_cache_prompt`

Occurrences: 4

Context: ...s, tasks_attention_mask, idx)             if self.language_cache_prompt.has(cache_key):                 task_feature, tas...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `last_hidden_state`

Occurrences: 9

Context: ...mDetTurboEncoderOutput(ModelOutput):     r"""     last_hidden_state (`torch.FloatTensor`):         Last hidden states...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `last_refined_bbox`

Occurrences: 3

Context: ..._bboxes = []         decoder_classes = []         last_refined_bbox = None         reference_points = reference_point...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `lateral_convs`

Occurrences: 3

Context: ...n_indices))])         # top-down fpn         self.lateral_convs = nn.ModuleList()         self.fpn_blocks = nn.Mo...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `layer_norm`

Occurrences: 2

Context: ...backbone:             outputs = [                 layer_norm(output).permute(0, 3, 1, 2).contiguous()         ...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `layer_norm_eps`

Occurrences: 8

Context: ...         [nn.LayerNorm(in_channel_dim, eps=config.layer_norm_eps) for in_channel_dim in config.encoder_in_channels...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `layer_norms`

Occurrences: 2

Context: ...ion_backbone = load_backbone(config)         self.layer_norms = nn.ModuleList(             [nn.LayerNorm(in_cha...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `layer_outputs`

Occurrences: 3

Context: ...lse:                 pos_embed = None             layer_outputs = self.encoder[encoder_layer_index](             ...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `layers_dims`

Occurrences: 3

Context: ...rs_dims = [hidden_dim] * (num_layers - 1)         layers_dims = [input_dim] + hidden_layers_dims + [output_dim]...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `learn_initial_query`

Occurrences: 5

Context: ..._vision_features[0].weight)             if module.learn_initial_query:                 init.xavier_uniform_(module.tgt_...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `level_id`

Occurrences: 3

Context: ... - 1         sampling_value_list = []         for level_id, (height, width) in enumerate(value_spatial_shape...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `level_start_index`

Occurrences: 11

Context: ...  value_spatial_shapes_list: list[tuple],         level_start_index: Tensor,         sampling_locations: Tensor,     ...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `linear_init_`

Occurrences: 4

Context: ...     def _init_weights(self, module):         def linear_init_(module_to_init):             bound = 1 / math.sqr...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `load_backbone`

Occurrences: 2

Context: ...ring, logging from ...utils.backbone_utils import load_backbone from ..auto import AutoModel from .configuration_...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `logit_scale`

Occurrences: 6

Context: ..., task_mask   def _cosine_similarity_scaled(a, b, logit_scale):     a = a / a.norm(dim=2, keepdim=True).clamp_m...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `logits`

Occurrences: 2

Context: ..._queries, 4)`):         The predicted coordinates logits of the objects.     decoder_class_logits (`torch....

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `logits_per_image`

Occurrences: 2

Context: ...in(1e-12)     logit_scale = logit_scale.exp()     logits_per_image = logit_scale * torch.bmm(a, b)     return logits...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `lru_cache`

Occurrences: 2

Context: ...ataclasses import dataclass from functools import lru_cache from typing import Optional, Union  import torch ...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `main_input_name`

Occurrences: 1

Context: ...etTurboConfig     base_model_prefix = "model"     main_input_name = "pixel_values"     input_modalities = ["image",...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `masked_fill`

Occurrences: 1

Context: ...vert the attention_mask             value = value.masked_fill(~attention_mask[..., None], float(0))         val...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `math`

Occurrences: 3

Context: ...License. """PyTorch OmDet-Turbo model."""  import math import warnings from collections import OrderedDi...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `max_class_size`

Occurrences: 2

Context: ...up class embeddings using saved structure         max_class_size = torch.max(classes_structure)         class_embe...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `max_len`

Occurrences: 6

Context: ..."mask is required for task encoding")             max_len = (mask != 0).sum(1).max().item()             tru...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `max_pooled_output`

Occurrences: 2

Context: ...         elif encode_type == "class":             max_pooled_output = pooled_output[torch.arange(pooled_output.shape[...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `mean_resizing`

Occurrences: 3

Context: ...s: Optional[int] = None, pad_to_multiple_of=None, mean_resizing: bool = True     ) -> nn.Embedding:         model...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `mlp_out`

Occurrences: 2

Context: ...lLayer(config)      def forward(self, x):         mlp_out = self.mlp(x)         x = self.res1(x, mlp_out)  ...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `model_embeds`

Occurrences: 4

Context: ...izing: bool = True     ) -> nn.Embedding:         model_embeds = self.language_backbone.model.resize_token_embed...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `modeling_attn_mask_utils`

Occurrences: 1

Context: ...ations import use_kernel_forward_from_hub from ...modeling_attn_mask_utils import _prepare_4d_attention_mask from ...modelin...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `modeling_deformable_detr`

Occurrences: 2

Context: ...# Copied from transformers.models.deformable_detr.modeling_deformable_detr.MultiScaleDeformableAttention class MultiScaleDef...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...k_utils import _prepare_4d_attention_mask from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `modeling_rt_detr`

Occurrences: 3

Context: ...ights   # Copied from transformers.models.rt_detr.modeling_rt_detr.RTDetrConvNormLayer with RTDetr->OmDetTurbo class...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_utils import PreTrainedModel from ...utils import auto_...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `module_to_init`

Occurrences: 6

Context: ...t_weights(self, module):         def linear_init_(module_to_init):             bound = 1 / math.sqrt(module_to_ini...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `move_to_end`

Occurrences: 2

Context: ...cache:             return None         self.cache.move_to_end(key)         return self.cache[key]      def put(...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `n_heads`

Occurrences: 7

Context: ...n_levels = config.num_feature_levels         self.n_heads = num_heads         self.n_points = n_points     ...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `n_levels`

Occurrences: 7

Context: ...       self.d_model = config.d_model         self.n_levels = config.num_feature_levels         self.n_heads ...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `n_points`

Occurrences: 11

Context: ..._(self, config: OmDetTurboConfig, num_heads: int, n_points: int):         super().__init__()          self.a...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `new_context_layer_shape`

Occurrences: 2

Context: ...xt_layer.permute(0, 2, 1, 3).contiguous()         new_context_layer_shape = context_layer.size()[:-2] + (self.all_head_size...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `new_num_tokens`

Occurrences: 3

Context: ...)      def resize_token_embeddings(         self, new_num_tokens: Optional[int] = None, pad_to_multiple_of=None, m...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `new_vision_features`

Occurrences: 5

Context: ...n_features)]         # get encoder inputs         new_vision_features = []         new_vision_shapes_list = []         ...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `new_vision_shapes`

Occurrences: 4

Context: ...tures = torch.cat(new_vision_features, 1)         new_vision_shapes = torch.tensor(new_vision_shapes_list, dtype=torc...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `new_vision_shapes_list`

Occurrences: 4

Context: ...r inputs         new_vision_features = []         new_vision_shapes_list = []         for feat in vision_features:        ...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `new_zeros`

Occurrences: 1

Context: ... level_start_index = torch.cat((new_vision_shapes.new_zeros((1,)), new_vision_shapes.prod(1).cumsum(0)[:-1]))...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `nms_threshold`

Occurrences: 1

Context: ...     ...     score_threshold=0.3,         ...     nms_threshold=0.3,         >>> )[0]         >>> for score, clas...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ... input_modalities = ["image", "text"]      @torch.no_grad()     def _init_weights(self, module):         de...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `not_cached_classes`

Occurrences: 4

Context: ...tion_mask):         not_cached_index = []         not_cached_classes = []         total_embeddings = []         for id...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `not_cached_classes_ids`

Occurrences: 2

Context: ..._key)          if not_cached_classes:             not_cached_classes_ids = torch.stack([classes_input_ids[idx] for idx in ...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `not_cached_index`

Occurrences: 9

Context: ...asses_input_ids, classes_attention_mask):         not_cached_index = []         not_cached_classes = []         tota...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `not_cached_index_ids`

Occurrences: 2

Context: ...he_key)          if not_cached_tasks:             not_cached_index_ids = torch.stack([tasks_input_ids[idx] for idx in no...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `not_cached_mask`

Occurrences: 2

Context: ...ds[idx] for idx in not_cached_index])             not_cached_mask = torch.stack([tasks_attention_mask[idx] for idx ...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `not_cached_tasks`

Occurrences: 4

Context: ...tion_mask):         not_cached_index = []         not_cached_tasks = []         total_task_features = []         tot...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `num_attention_heads`

Occurrences: 13

Context: ...."""      def __init__(self, config, hidden_size, num_attention_heads, dropout):         super().__init__()         if ...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `num_blocks`

Occurrences: 2

Context: ... out_channels = config.encoder_hidden_dim         num_blocks = 3         activation = config.csp_activation   ...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `num_classes`

Occurrences: 4

Context: ....FloatTensor` of shape `(batch_size, num_queries, num_classes)`):         The predicted classes of the objects....

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `num_coordinates`

Occurrences: 3

Context: ...m_queries, n_heads, n_levels, n_points, 2         num_coordinates = reference_points.shape[-1]         if num_coord...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `num_embeddings`

Occurrences: 2

Context: ...self.config.text_config.vocab_size = model_embeds.num_embeddings         self.vocab_size = model_embeds.num_embedd...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `num_feature_levels`

Occurrences: 2

Context: ...l = config.d_model         self.n_levels = config.num_feature_levels         self.n_heads = num_heads         self.n_p...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `num_heads`

Occurrences: 27

Context: ... attention for each layer) of shape `(batch_size, num_heads,         sequence_length, sequence_length)`. Atte...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `num_layers`

Occurrences: 8

Context: ...__init__(self, input_dim, hidden_dim, output_dim, num_layers):         super().__init__()         self.num_lay...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `num_levels`

Occurrences: 5

Context: ... = value.shape         _, num_queries, num_heads, num_levels, num_points, _ = sampling_locations.shape        ...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `num_points`

Occurrences: 9

Context: ...pe         _, num_queries, num_heads, num_levels, num_points, _ = sampling_locations.shape         value_list ...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `num_queries`

Occurrences: 37

Context: ...oords (`torch.FloatTensor` of shape `(batch_size, num_queries, 4)`):         The predicted coordinates of the o...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `offset_normalizer`

Occurrences: 2

Context: ...[-1]         if num_coordinates == 2:             offset_normalizer = torch.stack([spatial_shapes[..., 1], spatial_sh...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `ones_like`

Occurrences: 1

Context: ...ueeze(0) + 0.5) / valid_wh             wh = torch.ones_like(grid_xy, dtype=dtype, device=device) * grid_size ...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `origin_embedding_len`

Occurrences: 3

Context: ... not None else self.output_hidden_states          origin_embedding_len = decoder_embeddings.shape[1]          # self att...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `original_class_projected`

Occurrences: 5

Context: ...eatures.device),             )         )          original_class_projected = self.encoder_class_head(class_features).permute...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `out_channels`

Occurrences: 10

Context: ...ule):     def __init__(self, config, in_channels, out_channels, kernel_size, stride, padding=None, activation=No...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `out_dim`

Occurrences: 2

Context: ...s = nn.ModuleList(             [nn.Linear(in_dim, out_dim) for in_dim, out_dim in zip(layers_dims[:-1], lay...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `out_h`

Occurrences: 3

Context: ...grid_w.flatten()[..., None] @ omega[None]         out_h = grid_h.flatten()[..., None] @ omega[None]      ...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `out_proj`

Occurrences: 2

Context: ...ear(hidden_size, self.all_head_size)         self.out_proj = nn.Linear(hidden_size, hidden_size)         sel...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `out_w`

Occurrences: 3

Context: ...      omega = 1.0 / (temperature**omega)          out_w = grid_w.flatten()[..., None] @ omega[None]      ...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `output_attentions`

Occurrences: 58

Context: ...ist=None,         level_start_index=None,         output_attentions: bool = False,     ):         # add position embe...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `output_dim`

Occurrences: 4

Context: ...""      def __init__(self, input_dim, hidden_dim, output_dim, num_layers):         super().__init__()         ...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `output_hidden_states`

Occurrences: 36

Context: ...ngs=None,         output_attentions=None,         output_hidden_states=None,         return_dict=None,     ):         r"...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `output_proj`

Occurrences: 2

Context: ...near(config.d_model, config.d_model)         self.output_proj = nn.Linear(config.d_model, config.d_model)      ...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `pad_size`

Occurrences: 5

Context: ...      if task.shape[0] < max_len:                 pad_size = max_len - task.shape[0]                 total_t...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `pad_to_multiple_of`

Occurrences: 3

Context: ...      self, new_num_tokens: Optional[int] = None, pad_to_multiple_of=None, mean_resizing: bool = True     ) -> nn.Embe...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `padding_mask`

Occurrences: 2

Context: ..._index=None,         attention_mask=None,         padding_mask=None,         query_position=None,         output...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `padding_mode`

Occurrences: 1

Context: ...                 mode="bilinear",                 padding_mode="zeros",                 align_corners=False,    ...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `pan_blocks`

Occurrences: 3

Context: ...f.downsample_convs = nn.ModuleList()         self.pan_blocks = nn.ModuleList()         for _ in range(len(self...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `pixel_values`

Occurrences: 5

Context: ...der_in_channels]         )      def forward(self, pixel_values):         outputs = self.vision_backbone(pixel_va...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `pooled_output`

Occurrences: 4

Context: ... text_outputs = self.model(hidden_states)         pooled_output = text_outputs[0]         if encode_type == "task...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `pos_dim`

Occurrences: 3

Context: ... by 4 for 2D sin-cos position embedding")         pos_dim = embed_dim // 4         omega = torch.arange(pos...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `pos_embed`

Occurrences: 9

Context: ...     @staticmethod     def with_pos_embed(tensor, pos_embed):         return tensor if pos_embed is None else...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `position_embeddings`

Occurrences: 10

Context: ...   def with_pos_embed(self, tensor: torch.Tensor, position_embeddings: Optional[Tensor]):         return tensor if posi...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `positional_encoding_temperature`

Occurrences: 3

Context: ... = config.encoder_projection_indices         self.positional_encoding_temperature = config.positional_encoding_temperature         ...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `post_init`

Occurrences: 2

Context: ...e weights and apply final processing         self.post_init()      @lru_cache(maxsize=32)     def generate_an...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `post_process_grounded_object_detection`

Occurrences: 1

Context: ...and class logits)         >>> results = processor.post_process_grounded_object_detection(         ...     outputs,         ...     classes...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `predicted_class_features`

Occurrences: 14

Context: ...ce, dtype=vision_features.dtype         )         predicted_class_features = self.encoder_vision_features(             torch...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `projected_features`

Occurrences: 8

Context: ...se None         # get projection features         projected_features = [self.channel_projection_layers[i](feature) for...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `projected_output`

Occurrences: 2

Context: ...pe[0]), hidden_states.argmax(dim=-1)]             projected_output = max_pooled_output @ self.text_projection       ...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `query_layer`

Occurrences: 2

Context: ...batch_size, seq_length, _ = queries.shape         query_layer = (             self.query(queries)             ....

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `query_position`

Occurrences: 4

Context: ...ion_mask=None,         padding_mask=None,         query_position=None,         output_attentions=None,         out...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `query_position_head`

Occurrences: 4

Context: ...d.weight)             init.xavier_uniform_(module.query_position_head.layers[0].weight)             init.xavier_uniform...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `reference_points`

Occurrences: 28

Context: ...mbeddings: Optional[torch.Tensor] = None,         reference_points=None,         spatial_shapes=None,         spatia...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `refined_bbox`

Occurrences: 6

Context: ...states + (predicted_class_features,)              refined_bbox = torch.sigmoid(                 self.decoder_bbo...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `requests`

Occurrences: 2

Context: ...  Examples:          ```python         >>> import requests         >>> from PIL import Image          >>> fr...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `resize_token_embeddings`

Occurrences: 2

Context: ...ckbone.model.set_input_embeddings(value)      def resize_token_embeddings(         self, new_num_tokens: Optional[int] = No...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `return_dict`

Occurrences: 22

Context: ...=None,         output_hidden_states=None,         return_dict=None,     ):         r"""         Args:          ...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...nputs = processor(image, text=classes, task=task, return_tensors="pt")          >>> outputs = model(**inputs)     ...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `rt_detr`

Occurrences: 3

Context: ...ntion_weights   # Copied from transformers.models.rt_detr.modeling_rt_detr.RTDetrConvNormLayer with RTDetr-...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `sampling_grid_l_`

Occurrences: 2

Context: ...num_heads, num_queries, num_points, 2             sampling_grid_l_ = sampling_grids[:, :, :, level_id].transpose(1, ...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `sampling_grids`

Occurrences: 2

Context: ...dth in value_spatial_shapes_list], dim=1)         sampling_grids = 2 * sampling_locations - 1         sampling_val...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `sampling_locations`

Occurrences: 6

Context: ...uple],         level_start_index: Tensor,         sampling_locations: Tensor,         attention_weights: Tensor,      ...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `sampling_offsets`

Occurrences: 5

Context: ...ds         self.n_points = n_points          self.sampling_offsets = nn.Linear(config.d_model, num_heads * self.n_le...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `sampling_value_l_`

Occurrences: 2

Context: ..., hidden_dim, num_queries, num_points             sampling_value_l_ = nn.functional.grid_sample(                 valu...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `sampling_value_list`

Occurrences: 3

Context: ...mpling_grids = 2 * sampling_locations - 1         sampling_value_list = []         for level_id, (height, width) in enu...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `scale_factor`

Occurrences: 1

Context: ...         upsample_feat = F.interpolate(feat_high, scale_factor=2.0, mode="nearest")             fps_map = self.f...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `score_threshold`

Occurrences: 1

Context: ... target_sizes=[image.size[::-1]],         ...     score_threshold=0.3,         ...     nms_threshold=0.3,         >...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `self_attention`

Occurrences: 4

Context: ...ons=output_attentions,         )         context, self_attention = outputs if output_attentions else (outputs[0], ...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `self_attn`

Occurrences: 4

Context: ...oConfig):         super().__init__()         self.self_attn = OmDetTurboMultiheadAttention(             confi...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `self_attn_layer_norm`

Occurrences: 2

Context: ...ut=config.encoder_dropout,         )         self.self_attn_layer_norm = nn.LayerNorm(config.encoder_hidden_dim, eps=con...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `seq_len`

Occurrences: 1

Context: ...oatTensor`): input to the layer of shape `(batch, seq_len, embed_dim)`             attention_mask (`torch.F...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `seq_length`

Occurrences: 1

Context: ...    ) -> tuple[torch.Tensor]:         batch_size, seq_length, _ = queries.shape         query_layer = (       ...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `sequence_length`

Occurrences: 15

Context: ...state (`torch.FloatTensor` of shape `(batch_size, sequence_length, hidden_size)`):         Sequence of hidden-state...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `set_input_embeddings`

Occurrences: 2

Context: ...ge_backbone.model.get_input_embeddings()      def set_input_embeddings(self, value):         self.language_backbone.mode...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `source_len`

Occurrences: 1

Context: ...k of size                 `(batch, 1, target_len, source_len)` where padding elements are indicated by very la...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `spatial_shapes`

Occurrences: 9

Context: ...r] = None,         reference_points=None,         spatial_shapes=None,         spatial_shapes_list=None,         l...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `spatial_shapes_list`

Occurrences: 4

Context: ...points=None,         spatial_shapes=None,         spatial_shapes_list=None,         level_start_index=None,         out...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `src_flatten`

Occurrences: 6

Context: ...th] to [batch, height*width, channel]             src_flatten = projected_features[feature_to_project_index].fl...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `src_key_mask`

Occurrences: 2

Context: ...atures = self.task_project(task_features)         src_key_mask = (task_mask == 0).detach()         attn_mask_len...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `src_mask`

Occurrences: 2

Context: ...er_layers)])      def forward(         self, src, src_mask=None, pos_embed=None, output_attentions: bool = F...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `target_len`

Occurrences: 1

Context: ...ttention mask of size                 `(batch, 1, target_len, source_len)` where padding elements are indicate...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `target_sizes`

Occurrences: 1

Context: ...         ...     classes=classes,         ...     target_sizes=[image.size[::-1]],         ...     score_thresho...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `task_emb`

Occurrences: 1

Context: ...]          # compose attn_mask for vision_emb and task_emb fusion         task_features = self.task_encoder(...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `task_embeddings`

Occurrences: 2

Context: ...h.cat(class_embeddings_regrouped, dim=1)          task_embeddings, task_mask = self.get_cached_task_embeddings(task...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `task_encoder`

Occurrences: 2

Context: ...g.vision_features_channels         )         self.task_encoder = OmDetTurboTaskEncoder(config)         if config...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `task_encoder_hidden_dim`

Occurrences: 2

Context: ...inear1 = nn.Linear(config.class_embed_dim, config.task_encoder_hidden_dim)         self.activation = ACT2FN[config.decoder_...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `task_feature`

Occurrences: 2

Context: ...uage_cache_prompt.has(cache_key):                 task_feature, task_mask = self.language_cache_prompt.get(cache...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `task_features`

Occurrences: 21

Context: ...        self,         decoder_embeddings,         task_features,         reference_points,         vision_feature...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `task_mask`

Occurrences: 10

Context: ...mpt.has(cache_key):                 task_feature, task_mask = self.language_cache_prompt.get(cache_key)      ...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `task_project`

Occurrences: 3

Context: ...g.class_embed_dim != hidden_dim:             self.task_project = nn.Linear(config.class_embed_dim, hidden_dim)  ...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `task_sequence_length`

Occurrences: 2

Context: ...uence of task features of shape                 `(task_sequence_length, batch_size, decoder_hidden_dim)`.             ta...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `tasks_attention_mask`

Occurrences: 8

Context: ...get_cached_task_embeddings(self, tasks_input_ids, tasks_attention_mask):         not_cached_index = []         not_cache...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `tasks_input_ids`

Occurrences: 9

Context: ...ss_embs      def get_cached_task_embeddings(self, tasks_input_ids, tasks_attention_mask):         not_cached_index ...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `text_config`

Occurrences: 3

Context: ...        self.model = AutoModel.from_config(config.text_config)         self.text_projection = nn.Parameter(torc...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `text_outputs`

Occurrences: 2

Context: ...n_states, mask=None, encode_type="task"):         text_outputs = self.model(hidden_states)         pooled_output...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `text_projection`

Occurrences: 3

Context: ...odel.from_config(config.text_config)         self.text_projection = nn.Parameter(torch.zeros(config.text_projection...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `text_projection_in_dim`

Occurrences: 2

Context: ...text_projection = nn.Parameter(torch.zeros(config.text_projection_in_dim, config.text_projection_out_dim))      def forwar...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `text_projection_out_dim`

Occurrences: 1

Context: ...torch.zeros(config.text_projection_in_dim, config.text_projection_out_dim))      def forward(self, hidden_states, mask=None...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `tgt_embed`

Occurrences: 3

Context: ...uery:                 init.xavier_uniform_(module.tgt_embed.weight)             init.xavier_uniform_(module.q...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `topk_ind`

Occurrences: 6

Context: ...ction         # (batch_size, num_queries)         topk_ind = torch.topk(encoder_class_similarity.max(-1).val...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `torch`

Occurrences: 153

Context: ..._cache from typing import Optional, Union  import torch import torch.nn.functional as F from torch import...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `torch.nn.functional`

Occurrences: 1

Context: ...yping import Optional, Union  import torch import torch.nn.functional as F from torch import Tensor, nn  from ... impor...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `total_class_embs`

Occurrences: 2

Context: ..._class.put(not_cached_classes[idx], emb)          total_class_embs = torch.stack(total_embeddings).to(self.device)  ...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `total_classes`

Occurrences: 2

Context: ... classes_input_ids (`torch.LongTensor` of shape `(total_classes (>= batch_size), sequence_length)`):             ...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `total_elements`

Occurrences: 2

Context: ...hidden_states.shape         # Ignore copy         total_elements = sum(shape[0] * shape[1] for shape in spatial_sh...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `total_embeddings`

Occurrences: 5

Context: ...ndex = []         not_cached_classes = []         total_embeddings = []         for idx, _ in enumerate(classes_inpu...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `total_task_features`

Occurrences: 10

Context: ..._index = []         not_cached_tasks = []         total_task_features = []         total_task_masks = []         for id...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `total_task_masks`

Occurrences: 9

Context: ...sks = []         total_task_features = []         total_task_masks = []         for idx, _ in enumerate(tasks_input_...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `transformers`

Occurrences: 6

Context: ...ub("MultiScaleDeformableAttention") # Copied from transformers.models.deformable_detr.modeling_deformable_detr.M...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `transformers.models.deformable_detr.modeling_deformable_detr.DeformableDetrMultiscaleDeformableAttention`

Occurrences: 1

Context: ...        ]          return outputs   # Copied from transformers.models.deformable_detr.modeling_deformable_detr.DeformableDetrMultiscaleDeformableAttention with DeformableDetr->OmDetTurbo, Deformable DETR-...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `transformers.models.deformable_detr.modeling_deformable_detr.MultiScaleDeformableAttention`

Occurrences: 1

Context: ...ub("MultiScaleDeformableAttention") # Copied from transformers.models.deformable_detr.modeling_deformable_detr.MultiScaleDeformableAttention class MultiScaleDeformableAttention(nn.Module):  ...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `transformers.models.rt_detr.modeling_rt_detr.RTDetrCSPRepLayer`

Occurrences: 1

Context: ...        return self.activation(y)   # Copied from transformers.models.rt_detr.modeling_rt_detr.RTDetrCSPRepLayer with RTDetr->OmDetTurbo, activation_function->csp...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `transformers.models.rt_detr.modeling_rt_detr.RTDetrConvNormLayer`

Occurrences: 1

Context: ... return output, attention_weights   # Copied from transformers.models.rt_detr.modeling_rt_detr.RTDetrConvNormLayer with RTDetr->OmDetTurbo class OmDetTurboConvNormL...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `transformers.models.rt_detr.modeling_rt_detr.RTDetrRepVggBlock`

Occurrences: 1

Context: ...tate)         return hidden_state   # Copied from transformers.models.rt_detr.modeling_rt_detr.RTDetrRepVggBlock with RTDetr->OmDetTurbo, activation_function->csp...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `truncated_mask`

Occurrences: 2

Context: ...len = (mask != 0).sum(1).max().item()             truncated_mask = mask[:, :max_len]             truncated_output ...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `truncated_output`

Occurrences: 2

Context: ...   truncated_mask = mask[:, :max_len]             truncated_output = pooled_output[:, :max_len, :]             retur...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `typing`

Occurrences: 1

Context: ...rt dataclass from functools import lru_cache from typing import Optional, Union  import torch import torch...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `upsample_feat`

Occurrences: 2

Context: ...      fpn_feature_maps[0] = feat_high             upsample_feat = F.interpolate(feat_high, scale_factor=2.0, mode...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `use_kernel_forward_from_hub`

Occurrences: 2

Context: ... (     ModelOutput, ) from ...integrations import use_kernel_forward_from_hub from ...modeling_attn_mask_utils import _prepare_...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `use_return_dict`

Occurrences: 3

Context: ..._dict if return_dict is not None else self.config.use_return_dict          hidden_states = inputs_embeddings       ...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `valid_mask`

Occurrences: 5

Context: ...       anchors = torch.concat(anchors, 1)         valid_mask = ((anchors > eps) * (anchors < 1 - eps)).all(-1,...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `valid_wh`

Occurrences: 2

Context: ...y = torch.stack([grid_x, grid_y], -1)             valid_wh = torch.tensor([width, height], dtype=dtype, devi...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `value_l_`

Occurrences: 2

Context: ...*num_heads, hidden_dim, height, width             value_l_ = (                 value_list[level_id]         ...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `value_layer`

Occurrences: 2

Context: ...tion_head_size).transpose(1, 2)         )         value_layer = (             self.value(values).view(batch_siz...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `value_list`

Occurrences: 2

Context: ... num_points, _ = sampling_locations.shape         value_list = value.split([height * width for height, width i...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `value_proj`

Occurrences: 2

Context: ...um_heads * self.n_levels * n_points)         self.value_proj = nn.Linear(config.d_model, config.d_model)      ...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `value_spatial_shapes`

Occurrences: 1

Context: ...ard(         self,         value: Tensor,         value_spatial_shapes: Tensor,         value_spatial_shapes_list: list[...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `value_spatial_shapes_list`

Occurrences: 3

Context: ...or,         value_spatial_shapes: Tensor,         value_spatial_shapes_list: list[tuple],         level_start_index: Tensor, ...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `vision_backbone`

Occurrences: 4

Context: ...pply_layernorm_after_vision_backbone         self.vision_backbone = load_backbone(config)         self.layer_norms ...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `vision_emb`

Occurrences: 1

Context: ...sk_mask.shape[0]          # compose attn_mask for vision_emb and task_emb fusion         task_features = self....

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `vision_features`

Occurrences: 21

Context: ... task_features,         reference_points,         vision_features,         vision_shapes,         vision_shapes_lis...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `vision_features_channels`

Occurrences: 1

Context: ...chNorm2d(hidden_dim))             for x in config.vision_features_channels         )         self.task_encoder = OmDetTurboT...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `vision_shapes`

Occurrences: 6

Context: ...eference_points,         vision_features,         vision_shapes,         vision_shapes_list,         level_start_...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `vision_shapes_list`

Occurrences: 5

Context: ...  vision_features,         vision_shapes,         vision_shapes_list,         level_start_index=None,         attentio...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...mDetTurboLRUCache(config.cache_size)         self.vocab_size = config.text_config.vocab_size         self.post...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `warnings`

Occurrences: 2

Context: ...PyTorch OmDet-Turbo model."""  import math import warnings from collections import OrderedDict from dataclas...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `with_pos_embed`

Occurrences: 7

Context: ..._kernels = config.disable_custom_kernels      def with_pos_embed(self, tensor: torch.Tensor, position_embeddings: ...

[View in documentation](modeling_omdet_turbo.py_docs.md)

### `xavier_uniform_`

Occurrences: 5

Context: ...dule.encoder_vision_features[0])             init.xavier_uniform_(module.encoder_vision_features[0].weight)        ...

[View in documentation](modeling_omdet_turbo.py_docs.md)

