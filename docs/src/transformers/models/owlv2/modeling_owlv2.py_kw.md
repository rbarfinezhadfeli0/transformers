# Keywords: modeling_owlv2.py

**File**: `src/transformers/models/owlv2/modeling_owlv2.py`
**Keywords extracted**: 345

---

## Keyword Index

### `ACT2FN`

Occurrences: 2

Context: ...initialization as init from ...activations import ACT2FN from ...modeling_attn_mask_utils import _create_4...

[View in documentation](modeling_owlv2.py_docs.md)

### `AutoProcessor`

Occurrences: 12

Context: ...   ```python         >>> from transformers import AutoProcessor, Owlv2TextModel          >>> model = Owlv2TextMod...

[View in documentation](modeling_owlv2.py_docs.md)

### `AutoTokenizer`

Occurrences: 4

Context: ...n the vocabulary. Indices can be obtained using [`AutoTokenizer`]. See             [`PreTrainedTokenizer.encode`]...

[View in documentation](modeling_owlv2.py_docs.md)

### `BaseModelOutput`

Occurrences: 3

Context: ...heckpointingLayer from ...modeling_outputs import BaseModelOutput, BaseModelOutputWithPooling from ...modeling_util...

[View in documentation](modeling_owlv2.py_docs.md)

### `BaseModelOutputWithPooling`

Occurrences: 21

Context: ... from ...modeling_outputs import BaseModelOutput, BaseModelOutputWithPooling from ...modeling_utils import PreTrainedModel fro...

[View in documentation](modeling_owlv2.py_docs.md)

### `FloatTensor`

Occurrences: 77

Context: ...lv2Output(ModelOutput):     r"""     loss (`torch.FloatTensor` of shape `(1,)`, *optional*, returned when `retu...

[View in documentation](modeling_owlv2.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ..._4d_attention_mask from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutput, ...

[View in documentation](modeling_owlv2.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2023 Google AI and The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](modeling_owlv2.py_docs.md)

### `Image`

Occurrences: 9

Context: ...es:         ```python         >>> from PIL import Image         >>> import requests         >>> from tran...

[View in documentation](modeling_owlv2.py_docs.md)

### `LayerNorm`

Occurrences: 7

Context: ...v2Attention(config)         self.layer_norm1 = nn.LayerNorm(self.embed_dim, eps=config.layer_norm_eps)       ...

[View in documentation](modeling_owlv2.py_docs.md)

### `LongTensor`

Occurrences: 7

Context: ...(         self,         input_ids: Optional[torch.LongTensor] = None,         position_ids: Optional[torch.Lon...

[View in documentation](modeling_owlv2.py_docs.md)

### `ModelOutput`

Occurrences: 5

Context: ...import PreTrainedModel from ...utils import (     ModelOutput,     auto_docstring,     filter_out_non_signature...

[View in documentation](modeling_owlv2.py_docs.md)

### `ModuleList`

Occurrences: 1

Context: ...      super().__init__()         self.layers = nn.ModuleList([Owlv2EncoderLayer(config) for _ in range(config....

[View in documentation](modeling_owlv2.py_docs.md)

### `Owlv2Attention`

Occurrences: 3

Context: ...g_owlvit.OwlViTAttention with OwlViT->Owlv2 class Owlv2Attention(nn.Module):     """Multi-headed attention from 'A...

[View in documentation](modeling_owlv2.py_docs.md)

### `Owlv2BoxPredictionHead`

Occurrences: 3

Context: ....OwlViTBoxPredictionHead with OwlViT->Owlv2 class Owlv2BoxPredictionHead(nn.Module):     def __init__(self, config: Owlv2C...

[View in documentation](modeling_owlv2.py_docs.md)

### `Owlv2ClassPredictionHead`

Occurrences: 2

Context: ...wlViTClassPredictionHead with OwlViT->Owlv2 class Owlv2ClassPredictionHead(nn.Module):     def __init__(self, config: Owlv2C...

[View in documentation](modeling_owlv2.py_docs.md)

### `Owlv2Config`

Occurrences: 11

Context: ...    torch_int, ) from .configuration_owlv2 import Owlv2Config, Owlv2TextConfig, Owlv2VisionConfig   if is_visio...

[View in documentation](modeling_owlv2.py_docs.md)

### `Owlv2Encoder`

Occurrences: 3

Context: ...ing_owlvit.OwlViTEncoder with OwlViT->Owlv2 class Owlv2Encoder(nn.Module):     """     Transformer encoder consi...

[View in documentation](modeling_owlv2.py_docs.md)

### `Owlv2EncoderLayer`

Occurrences: 4

Context: ...lip.AltCLIPEncoderLayer with AltCLIP->Owlv2 class Owlv2EncoderLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_owlv2.py_docs.md)

### `Owlv2ForObjectDetection`

Occurrences: 8

Context: ...string(     custom_intro="""     Output type of [`Owlv2ForObjectDetection`].     """ ) class Owlv2ObjectDetectionOutput(Mod...

[View in documentation](modeling_owlv2.py_docs.md)

### `Owlv2ImageGuidedObjectDetectionOutput`

Occurrences: 3

Context: ...ionOutput with OwlViT->Owlv2,OWL-ViT->OWLv2 class Owlv2ImageGuidedObjectDetectionOutput(ModelOutput):     r"""     logits (`torch.FloatTe...

[View in documentation](modeling_owlv2.py_docs.md)

### `Owlv2MLP`

Occurrences: 3

Context: ...clip.modeling_clip.CLIPMLP with CLIP->Owlv2 class Owlv2MLP(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_owlv2.py_docs.md)

### `Owlv2Model`

Occurrences: 12

Context: ... std=in_proj_std)         elif isinstance(module, Owlv2Model):             init.normal_(                 modul...

[View in documentation](modeling_owlv2.py_docs.md)

### `Owlv2ObjectDetectionOutput`

Occurrences: 3

Context: ...e of [`Owlv2ForObjectDetection`].     """ ) class Owlv2ObjectDetectionOutput(ModelOutput):     r"""     loss (`torch.FloatTens...

[View in documentation](modeling_owlv2.py_docs.md)

### `Owlv2Output`

Occurrences: 3

Context: ...ge_loss) / 2.0   @dataclass @auto_docstring class Owlv2Output(ModelOutput):     r"""     loss (`torch.FloatTens...

[View in documentation](modeling_owlv2.py_docs.md)

### `Owlv2PreTrainedModel`

Occurrences: 6

Context: ...ainedModel with OwlViT->Owlv2,owlvit->owlv2 class Owlv2PreTrainedModel(PreTrainedModel):     config: Owlv2Config     bas...

[View in documentation](modeling_owlv2.py_docs.md)

### `Owlv2Processor`

Occurrences: 2

Context: ...mport torch          >>> from transformers import Owlv2Processor, Owlv2ForObjectDetection          >>> processor =...

[View in documentation](modeling_owlv2.py_docs.md)

### `Owlv2TextEmbeddings`

Occurrences: 3

Context: ...vit.OwlViTTextEmbeddings with OwlViT->Owlv2 class Owlv2TextEmbeddings(nn.Module):     def __init__(self, config: Owlv2T...

[View in documentation](modeling_owlv2.py_docs.md)

### `Owlv2TextModel`

Occurrences: 10

Context: ...ng the projection layer to the pooled output of [`Owlv2TextModel`].     image_embeds (`torch.FloatTensor` of shape...

[View in documentation](modeling_owlv2.py_docs.md)

### `Owlv2TextTransformer`

Occurrences: 3

Context: ...ransformer with OWLVIT->OWLV2,OwlViT->Owlv2 class Owlv2TextTransformer(nn.Module):     def __init__(self, config: Owlv2T...

[View in documentation](modeling_owlv2.py_docs.md)

### `Owlv2VisionEmbeddings`

Occurrences: 3

Context: ...t.OwlViTVisionEmbeddings with OwlViT->Owlv2 class Owlv2VisionEmbeddings(nn.Module):     def __init__(self, config: Owlv2V...

[View in documentation](modeling_owlv2.py_docs.md)

### `Owlv2VisionModel`

Occurrences: 12

Context: ...rojection layer to the pooled output of         [`Owlv2VisionModel`].     text_model_output (tuple[`BaseModelOutputW...

[View in documentation](modeling_owlv2.py_docs.md)

### `Owlv2VisionTransformer`

Occurrences: 3

Context: ...ransformer with OWLVIT->OWLV2,OwlViT->Owlv2 class Owlv2VisionTransformer(nn.Module):     def __init__(self, config: Owlv2V...

[View in documentation](modeling_owlv2.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ...elOutputWithPooling from ...modeling_utils import PreTrainedModel from ...utils import (     ModelOutput,     auto_...

[View in documentation](modeling_owlv2.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 8

Context: ...tained using [`AutoTokenizer`]. See             [`PreTrainedTokenizer.encode`] and [`PreTrainedTokenizer.__call__`] for...

[View in documentation](modeling_owlv2.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch OWLv2 model."""  from dataclasses import dataclas...

[View in documentation](modeling_owlv2.py_docs.md)

### `Tensor`

Occurrences: 48

Context: ..., Optional, Union  import torch from torch import Tensor, nn  from ... import initialization as init from ...

[View in documentation](modeling_owlv2.py_docs.md)

### `TypeError`

Occurrences: 2

Context: ....text_config, Owlv2TextConfig):             raise TypeError(                 "config.text_config is expected ...

[View in documentation](modeling_owlv2.py_docs.md)

### `ValueError`

Occurrences: 8

Context: ...es1[:, 2:] >= boxes1[:, :2]).all():         raise ValueError(f"boxes1 must be in [x0, y0, x1, y1] (corner) for...

[View in documentation](modeling_owlv2.py_docs.md)

### `__init__`

Occurrences: 28

Context: ...2 class Owlv2VisionEmbeddings(nn.Module):     def __init__(self, config: Owlv2VisionConfig):         super()...

[View in documentation](modeling_owlv2.py_docs.md)

### `_create_4d_causal_attention_mask`

Occurrences: 2

Context: ...rt ACT2FN from ...modeling_attn_mask_utils import _create_4d_causal_attention_mask, _prepare_4d_attention_mask from ...modeling_laye...

[View in documentation](modeling_owlv2.py_docs.md)

### `_init_weights`

Occurrences: 1

Context: ...Owlv2EncoderLayer"]      @torch.no_grad()     def _init_weights(self, module: nn.Module):         """Initialize t...

[View in documentation](modeling_owlv2.py_docs.md)

### `_shape`

Occurrences: 4

Context: ...n.Linear(self.embed_dim, self.embed_dim)      def _shape(self, tensor: torch.Tensor, seq_len: int, bsz: in...

[View in documentation](modeling_owlv2.py_docs.md)

### `_upcast`

Occurrences: 3

Context: ... from transformers.loss.loss_for_object_detection._upcast def _upcast(t: Tensor) -> Tensor:     # Protects ...

[View in documentation](modeling_owlv2.py_docs.md)

### `activation_fn`

Occurrences: 2

Context: ...nit__()         self.config = config         self.activation_fn = ACT2FN[config.hidden_act]         self.fc1 = nn...

[View in documentation](modeling_owlv2.py_docs.md)

### `align_corners`

Occurrences: 1

Context: ...w_width),             mode="bicubic",             align_corners=False,         )          patch_pos_embed = patch...

[View in documentation](modeling_owlv2.py_docs.md)

### `all_attentions`

Occurrences: 5

Context: ...es = () if output_hidden_states else None         all_attentions = () if output_attentions else None          hidd...

[View in documentation](modeling_owlv2.py_docs.md)

### `attention_dropout`

Occurrences: 1

Context: ...self.head_dim**-0.5         self.dropout = config.attention_dropout          self.k_proj = nn.Linear(self.embed_dim, ...

[View in documentation](modeling_owlv2.py_docs.md)

### `attention_mask`

Occurrences: 34

Context: ...elf,         hidden_states: torch.Tensor,         attention_mask: Optional[torch.Tensor] = None,         causal_at...

[View in documentation](modeling_owlv2.py_docs.md)

### `attn_output`

Occurrences: 13

Context: ...robs = attn_probs.to(value_states.dtype)          attn_output = torch.bmm(attn_probs, value_states)          if...

[View in documentation](modeling_owlv2.py_docs.md)

### `attn_probs`

Occurrences: 5

Context: ...            attn_weights_reshaped = None          attn_probs = nn.functional.dropout(attn_weights, p=self.drop...

[View in documentation](modeling_owlv2.py_docs.md)

### `attn_weights`

Occurrences: 20

Context: ...pe)          src_len = key_states.size(1)         attn_weights = torch.bmm(query_states, key_states.transpose(1,...

[View in documentation](modeling_owlv2.py_docs.md)

### `attn_weights_reshaped`

Occurrences: 4

Context: ...nd have to be reused in the following             attn_weights_reshaped = attn_weights.view(bsz, self.num_heads, tgt_len,...

[View in documentation](modeling_owlv2.py_docs.md)

### `auto_docstring`

Occurrences: 15

Context: ...Model from ...utils import (     ModelOutput,     auto_docstring,     filter_out_non_signature_kwargs,     is_visi...

[View in documentation](modeling_owlv2.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...del(PreTrainedModel):     config: Owlv2Config     base_model_prefix = "owlv2"     input_modalities = ["image", "text"...

[View in documentation](modeling_owlv2.py_docs.md)

### `batch_size`

Occurrences: 49

Context: ....     text_embeds (`torch.FloatTensor` of shape `(batch_size * num_max_text_queries, output_dim`):         The...

[View in documentation](modeling_owlv2.py_docs.md)

### `best_box_ind`

Occurrences: 3

Context: ...mean_embeds, selected_embeddings)                 best_box_ind = selected_inds[torch.argmin(mean_sim)]          ...

[View in documentation](modeling_owlv2.py_docs.md)

### `best_box_indices`

Occurrences: 4

Context: ...ery images         best_class_embeds = []         best_box_indices = []         pred_boxes_device = pred_boxes_as_co...

[View in documentation](modeling_owlv2.py_docs.md)

### `best_class_embeds`

Occurrences: 4

Context: ..._boxes)          # Loop over query images         best_class_embeds = []         best_box_indices = []         pred_b...

[View in documentation](modeling_owlv2.py_docs.md)

### `bottom_right`

Occurrences: 2

Context: ...torch.min(boxes1[:, None, :2], boxes2[:, :2])     bottom_right = torch.max(boxes1[:, None, 2:], boxes2[:, 2:])  ...

[View in documentation](modeling_owlv2.py_docs.md)

### `box_area`

Occurrences: 4

Context: ... from transformers.loss.loss_for_object_detection.box_area def box_area(boxes: Tensor) -> Tensor:     """   ...

[View in documentation](modeling_owlv2.py_docs.md)

### `box_bias`

Occurrences: 9

Context: ...self.config.vision_config.patch_size         self.box_bias = self.compute_box_bias(self.num_patches_height, ...

[View in documentation](modeling_owlv2.py_docs.md)

### `box_coord_bias`

Occurrences: 3

Context: ...ates, 0.0, 1.0)          # Unnormalize xy         box_coord_bias = torch.log(box_coordinates + 1e-4) - torch.log1p...

[View in documentation](modeling_owlv2.py_docs.md)

### `box_coordinates`

Occurrences: 11

Context: ...d divide by their respective patch counts         box_coordinates = torch.stack((xx, yy), dim=-1)         box_coord...

[View in documentation](modeling_owlv2.py_docs.md)

### `box_head`

Occurrences: 2

Context: ...d = Owlv2ClassPredictionHead(config)         self.box_head = Owlv2BoxPredictionHead(config)         self.obj...

[View in documentation](modeling_owlv2.py_docs.md)

### `box_indices`

Occurrences: 3

Context: ...beds = torch.stack(best_class_embeds)             box_indices = torch.stack(best_box_indices)         else:    ...

[View in documentation](modeling_owlv2.py_docs.md)

### `box_iou`

Occurrences: 4

Context: ... from transformers.loss.loss_for_object_detection.box_iou def box_iou(boxes1, boxes2):     area1 = box_area...

[View in documentation](modeling_owlv2.py_docs.md)

### `box_predictor`

Occurrences: 5

Context: ...s.owlvit.modeling_owlvit.OwlViTForObjectDetection.box_predictor     def box_predictor(         self,         imag...

[View in documentation](modeling_owlv2.py_docs.md)

### `box_size`

Occurrences: 5

Context: ... The box size is biased to the patch size         box_size = torch.full_like(box_coord_bias, 1.0)         bo...

[View in documentation](modeling_owlv2.py_docs.md)

### `box_size_bias`

Occurrences: 2

Context: ...   box_size[..., 1] /= num_patches_height         box_size_bias = torch.log(box_size + 1e-4) - torch.log1p(-box_s...

[View in documentation](modeling_owlv2.py_docs.md)

### `broadcast_to`

Occurrences: 2

Context: ...esize class token         class_token_out = torch.broadcast_to(image_embeds[:, :1, :], image_embeds[:, :-1].shap...

[View in documentation](modeling_owlv2.py_docs.md)

### `caption_loss`

Occurrences: 2

Context: ...ss(similarity: torch.Tensor) -> torch.Tensor:     caption_loss = contrastive_loss(similarity)     image_loss = c...

[View in documentation](modeling_owlv2.py_docs.md)

### `causal_attention_mask`

Occurrences: 15

Context: ...tion_mask: Optional[torch.Tensor] = None,         causal_attention_mask: Optional[torch.Tensor] = None,         output_at...

[View in documentation](modeling_owlv2.py_docs.md)

### `center_to_corners_format`

Occurrences: 2

Context: ...():     from transformers.image_transforms import center_to_corners_format   logger = logging.get_logger(__name__)   # See a...

[View in documentation](modeling_owlv2.py_docs.md)

### `center_x`

Occurrences: 3

Context: ...oxes coordinates for all queries, represented as (center_x, center_y, width, height). These         values a...

[View in documentation](modeling_owlv2.py_docs.md)

### `center_y`

Occurrences: 3

Context: ...inates for all queries, represented as (center_x, center_y, width, height). These         values are normali...

[View in documentation](modeling_owlv2.py_docs.md)

### `class_embedding`

Occurrences: 3

Context: ... self.embed_dim = config.hidden_size         self.class_embedding = nn.Parameter(torch.randn(config.hidden_size))  ...

[View in documentation](modeling_owlv2.py_docs.md)

### `class_embeds`

Occurrences: 18

Context: ...utes image         embeddings for each patch.     class_embeds (`torch.FloatTensor` of shape `(batch_size, num_p...

[View in documentation](modeling_owlv2.py_docs.md)

### `class_head`

Occurrences: 2

Context: ...     self.owlv2 = Owlv2Model(config)         self.class_head = Owlv2ClassPredictionHead(config)         self.b...

[View in documentation](modeling_owlv2.py_docs.md)

### `class_pos_embed`

Occurrences: 2

Context: ...lf.position_embedding(self.position_ids)          class_pos_embed = position_embedding[:, :1]         patch_pos_emb...

[View in documentation](modeling_owlv2.py_docs.md)

### `class_predictor`

Occurrences: 5

Context: ...s.owlvit.modeling_owlvit.OwlViTForObjectDetection.class_predictor     def class_predictor(         self,         im...

[View in documentation](modeling_owlv2.py_docs.md)

### `class_token_out`

Occurrences: 4

Context: ...dden_state)          # Resize class token         class_token_out = torch.broadcast_to(image_embeds[:, :1, :], imag...

[View in documentation](modeling_owlv2.py_docs.md)

### `clip_loss`

Occurrences: 1

Context: ...opied from transformers.models.clip.modeling_clip.clip_loss with clip->owlv2 def owlv2_loss(similarity: torch...

[View in documentation](modeling_owlv2.py_docs.md)

### `compute_box_bias`

Occurrences: 4

Context: ...on_config.patch_size         self.box_bias = self.compute_box_bias(self.num_patches_height, self.num_patches_width) ...

[View in documentation](modeling_owlv2.py_docs.md)

### `contrastive_loss`

Occurrences: 4

Context: ...opied from transformers.models.clip.modeling_clip.contrastive_loss with clip->owlv2 def contrastive_loss(logits: tor...

[View in documentation](modeling_owlv2.py_docs.md)

### `cross_entropy`

Occurrences: 1

Context: ...Tensor) -> torch.Tensor:     return nn.functional.cross_entropy(logits, torch.arange(len(logits), device=logits.d...

[View in documentation](modeling_owlv2.py_docs.md)

### `custom_intro`

Occurrences: 2

Context: ...- union) / area   @dataclass @auto_docstring(     custom_intro="""     Output type of [`Owlv2ForObjectDetection`...

[View in documentation](modeling_owlv2.py_docs.md)

### `dataclass`

Occurrences: 4

Context: ..."PyTorch OWLv2 model."""  from dataclasses import dataclass from functools import lru_cache from typing impor...

[View in documentation](modeling_owlv2.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...der the License. """PyTorch OWLv2 model."""  from dataclasses import dataclass from functools import lru_cache ...

[View in documentation](modeling_owlv2.py_docs.md)

### `each_query_box`

Occurrences: 3

Context: ...range(query_image_features.shape[0]):             each_query_box = torch.tensor([[0, 0, 1, 1]], device=pred_boxes_...

[View in documentation](modeling_owlv2.py_docs.md)

### `each_query_pred_boxes`

Occurrences: 3

Context: ... 0, 1, 1]], device=pred_boxes_device)             each_query_pred_boxes = pred_boxes_as_corners[i]             ious, _ = ...

[View in documentation](modeling_owlv2.py_docs.md)

### `embed_dim`

Occurrences: 28

Context: ...ch_size         self.config = config         self.embed_dim = config.hidden_size         self.class_embedding...

[View in documentation](modeling_owlv2.py_docs.md)

### `embed_image_query`

Occurrences: 3

Context: ...s.owlvit.modeling_owlvit.OwlViTForObjectDetection.embed_image_query     def embed_image_query(         self,         ...

[View in documentation](modeling_owlv2.py_docs.md)

### `embedding`

Occurrences: 4

Context: ...)          # take features from the end of tokens embedding (end of token is the highest number in each seque...

[View in documentation](modeling_owlv2.py_docs.md)

### `encoder_attention_heads`

Occurrences: 1

Context: ...y large negative values.                 `(config.encoder_attention_heads,)`.             output_attentions (`bool`, *optio...

[View in documentation](modeling_owlv2.py_docs.md)

### `encoder_layer`

Occurrences: 2

Context: ...        hidden_states = inputs_embeds         for encoder_layer in self.layers:             if output_hidden_stat...

[View in documentation](modeling_owlv2.py_docs.md)

### `encoder_outputs`

Occurrences: 10

Context: ...ask(attention_mask, hidden_states.dtype)          encoder_outputs = self.encoder(             inputs_embeds=hidden_...

[View in documentation](modeling_owlv2.py_docs.md)

### `encoder_states`

Occurrences: 7

Context: ...ot None else self.config.use_return_dict          encoder_states = () if output_hidden_states else None         al...

[View in documentation](modeling_owlv2.py_docs.md)

### `expected_input_dtype`

Occurrences: 2

Context: ... # Cast the input to the expected `dtype`         expected_input_dtype = self.embeddings.patch_embedding.weight.dtype   ...

[View in documentation](modeling_owlv2.py_docs.md)

### `fc_std`

Occurrences: 2

Context: ....num_hidden_layers) ** -0.5) * factor             fc_std = (2 * module.config.hidden_size) ** -0.5 * facto...

[View in documentation](modeling_owlv2.py_docs.md)

### `feature_map`

Occurrences: 19

Context: ... num_patches_height: int, num_patches_width: int, feature_map: Optional[torch.FloatTensor] = None     ) -> torc...

[View in documentation](modeling_owlv2.py_docs.md)

### `filter_out_non_signature_kwargs`

Occurrences: 3

Context: ...import (     ModelOutput,     auto_docstring,     filter_out_non_signature_kwargs,     is_vision_available,     logging,     torch_...

[View in documentation](modeling_owlv2.py_docs.md)

### `final_layer_norm`

Occurrences: 2

Context: ... self.encoder = Owlv2Encoder(config)         self.final_layer_norm = nn.LayerNorm(embed_dim, eps=config.layer_norm_e...

[View in documentation](modeling_owlv2.py_docs.md)

### `forward`

Occurrences: 15

Context: ...lass_pos_embed, patch_pos_embed), dim=1)      def forward(self, pixel_values: torch.FloatTensor, interpolat...

[View in documentation](modeling_owlv2.py_docs.md)

### `from`

Occurrences: 63

Context: ...ns under the License. """PyTorch OWLv2 model."""  from dataclasses import dataclass from functools impor...

[View in documentation](modeling_owlv2.py_docs.md)

### `from_pretrained`

Occurrences: 14

Context: ...wlv2TextModel          >>> model = Owlv2TextModel.from_pretrained("google/owlv2-base-patch16")         >>> processo...

[View in documentation](modeling_owlv2.py_docs.md)

### `full_like`

Occurrences: 1

Context: ...biased to the patch size         box_size = torch.full_like(box_coord_bias, 1.0)         box_size[..., 0] /= ...

[View in documentation](modeling_owlv2.py_docs.md)

### `functools`

Occurrences: 1

Context: ...model."""  from dataclasses import dataclass from functools import lru_cache from typing import Any, Optional...

[View in documentation](modeling_owlv2.py_docs.md)

### `generalized_box_iou`

Occurrences: 3

Context: ... from transformers.loss.loss_for_object_detection.generalized_box_iou def generalized_box_iou(boxes1, boxes2):     """ ...

[View in documentation](modeling_owlv2.py_docs.md)

### `get_image_features`

Occurrences: 2

Context: ...on_signature_kwargs()     @auto_docstring     def get_image_features(         self,         pixel_values: torch.Tensor...

[View in documentation](modeling_owlv2.py_docs.md)

### `get_input_embeddings`

Occurrences: 2

Context: ...inal processing         self.post_init()      def get_input_embeddings(self) -> nn.Module:         return self.text_mode...

[View in documentation](modeling_owlv2.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...mport center_to_corners_format   logger = logging.get_logger(__name__)   # See all Owlv2 models at https://hug...

[View in documentation](modeling_owlv2.py_docs.md)

### `get_text_features`

Occurrences: 2

Context: ...on_signature_kwargs()     @auto_docstring     def get_text_features(         self,         input_ids: torch.Tensor,  ...

[View in documentation](modeling_owlv2.py_docs.md)

### `gradient_checkpointing`

Occurrences: 1

Context: ...in range(config.num_hidden_layers)])         self.gradient_checkpointing = False      def forward(         self,         i...

[View in documentation](modeling_owlv2.py_docs.md)

### `head_dim`

Occurrences: 8

Context: ...m_heads = config.num_attention_heads         self.head_dim = self.embed_dim // self.num_heads         if sel...

[View in documentation](modeling_owlv2.py_docs.md)

### `hidden_act`

Occurrences: 1

Context: ...config         self.activation_fn = ACT2FN[config.hidden_act]         self.fc1 = nn.Linear(config.hidden_size,...

[View in documentation](modeling_owlv2.py_docs.md)

### `hidden_dim`

Occurrences: 9

Context: ....FloatTensor` of shape `(batch_size, num_patches, hidden_dim)`)):                 Features extracted from the ...

[View in documentation](modeling_owlv2.py_docs.md)

### `hidden_size`

Occurrences: 24

Context: ....FloatTensor` of shape `(batch_size, num_patches, hidden_size)`):         Class embeddings of all image patches...

[View in documentation](modeling_owlv2.py_docs.md)

### `hidden_states`

Occurrences: 53

Context: ...tiguous()      def forward(         self,         hidden_states: torch.Tensor,         attention_mask: Optional[t...

[View in documentation](modeling_owlv2.py_docs.md)

### `https`

Occurrences: 5

Context: ....get_logger(__name__)   # See all Owlv2 models at https://huggingface.co/models?filter=owlv2   # Copied f...

[View in documentation](modeling_owlv2.py_docs.md)

### `image_batch_size`

Occurrences: 2

Context: ... logits_per_image (`torch.FloatTensor` of shape `(image_batch_size, text_batch_size)`):         The scaled dot produ...

[View in documentation](modeling_owlv2.py_docs.md)

### `image_class_embeds`

Occurrences: 11

Context: ...nsor],     ) -> tuple[torch.FloatTensor]:         image_class_embeds = self.dense0(image_embeds)         if query_embe...

[View in documentation](modeling_owlv2.py_docs.md)

### `image_embedder`

Occurrences: 4

Context: ...s.owlvit.modeling_owlvit.OwlViTForObjectDetection.image_embedder with owlvit->owlv2, OwlViTModel->Owlv2Model     d...

[View in documentation](modeling_owlv2.py_docs.md)

### `image_embeds`

Occurrences: 49

Context: ...):         The scaled dot product scores between `image_embeds` and `text_embeds`. This represents the image-tex...

[View in documentation](modeling_owlv2.py_docs.md)

### `image_feats`

Occurrences: 14

Context: ...ctor     def box_predictor(         self,         image_feats: torch.FloatTensor,         feature_map: torch.Fl...

[View in documentation](modeling_owlv2.py_docs.md)

### `image_features`

Occurrences: 12

Context: ...Tensor:         r"""         Returns:             image_features (`torch.FloatTensor` of shape `(batch_size, outpu...

[View in documentation](modeling_owlv2.py_docs.md)

### `image_guided_detection`

Occurrences: 3

Context: ...="""     Output type of [`Owlv2ForObjectDetection.image_guided_detection`].     """ ) # Copied from transformers.models.ow...

[View in documentation](modeling_owlv2.py_docs.md)

### `image_loss`

Occurrences: 2

Context: ...  caption_loss = contrastive_loss(similarity)     image_loss = contrastive_loss(similarity.t())     return (ca...

[View in documentation](modeling_owlv2.py_docs.md)

### `image_size`

Occurrences: 6

Context: ...hes where the         total number of patches is (image_size / patch_size)**2.     pred_boxes (`torch.FloatTen...

[View in documentation](modeling_owlv2.py_docs.md)

### `image_text_embedder`

Occurrences: 6

Context: ...atures extracted from the image, returned by the `image_text_embedder` method.             feature_map:                ...

[View in documentation](modeling_owlv2.py_docs.md)

### `image_transforms`

Occurrences: 1

Context: ...  if is_vision_available():     from transformers.image_transforms import center_to_corners_format   logger = loggin...

[View in documentation](modeling_owlv2.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...   >>> import torch         >>> from transformers.image_utils import load_image         >>> from transformers i...

[View in documentation](modeling_owlv2.py_docs.md)

### `in_channels`

Occurrences: 1

Context: ...    self.patch_embedding = nn.Conv2d(             in_channels=config.num_channels,             out_channels=sel...

[View in documentation](modeling_owlv2.py_docs.md)

### `in_proj_std`

Occurrences: 6

Context: ...f isinstance(module, Owlv2Attention):             in_proj_std = (module.embed_dim**-0.5) * ((2 * module.config....

[View in documentation](modeling_owlv2.py_docs.md)

### `inference_mode`

Occurrences: 2

Context: ...tensors="pt"         ... )         >>> with torch.inference_mode():         ...     text_features = model.get_text...

[View in documentation](modeling_owlv2.py_docs.md)

### `initialization`

Occurrences: 1

Context: ...rch from torch import Tensor, nn  from ... import initialization as init from ...activations import ACT2FN from .....

[View in documentation](modeling_owlv2.py_docs.md)

### `initializer_factor`

Occurrences: 1

Context: ...alize the weights"""         factor = self.config.initializer_factor         if isinstance(module, Owlv2TextEmbeddings...

[View in documentation](modeling_owlv2.py_docs.md)

### `initializer_range`

Occurrences: 2

Context: ...(module.patch_embedding.weight, std=module.config.initializer_range * factor)             init.normal_(module.positio...

[View in documentation](modeling_owlv2.py_docs.md)

### `input_ids`

Occurrences: 35

Context: ...        )      def forward(         self,         input_ids: Optional[torch.LongTensor] = None,         posit...

[View in documentation](modeling_owlv2.py_docs.md)

### `input_modalities`

Occurrences: 3

Context: ...: Owlv2Config     base_model_prefix = "owlv2"     input_modalities = ["image", "text"]     supports_gradient_checkpo...

[View in documentation](modeling_owlv2.py_docs.md)

### `input_shape`

Occurrences: 4

Context: ...ot None else self.config.use_return_dict          input_shape = input_ids.size()         input_ids = input_ids....

[View in documentation](modeling_owlv2.py_docs.md)

### `inputs_embeds`

Occurrences: 10

Context: ...n_ids: Optional[torch.LongTensor] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,     ) -> tor...

[View in documentation](modeling_owlv2.py_docs.md)

### `intermediate_size`

Occurrences: 2

Context: ...  self.fc1 = nn.Linear(config.hidden_size, config.intermediate_size)         self.fc2 = nn.Linear(config.intermediate...

[View in documentation](modeling_owlv2.py_docs.md)

### `interpolate_pos_encoding`

Occurrences: 41

Context: ...rs.models.clip.modeling_clip.CLIPVisionEmbeddings.interpolate_pos_encoding     def interpolate_pos_encoding(self, embeddings...

[View in documentation](modeling_owlv2.py_docs.md)

### `iou_threshold`

Occurrences: 2

Context: ... all boxes within 80% of the best IoU             iou_threshold = torch.max(ious) * 0.8              selected_ind...

[View in documentation](modeling_owlv2.py_docs.md)

### `is_floating_point`

Occurrences: 1

Context: ... upcasting to the equivalent higher type     if t.is_floating_point():         return t if t.dtype in (torch.float32,...

[View in documentation](modeling_owlv2.py_docs.md)

### `is_tracing`

Occurrences: 1

Context: ...for dynamic input shapes         if not torch.jit.is_tracing() and num_patches == num_positions and height == ...

[View in documentation](modeling_owlv2.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...cstring,     filter_out_non_signature_kwargs,     is_vision_available,     logging,     torch_int, ) from .configuratio...

[View in documentation](modeling_owlv2.py_docs.md)

### `k_proj`

Occurrences: 3

Context: ....dropout = config.attention_dropout          self.k_proj = nn.Linear(self.embed_dim, self.embed_dim)      ...

[View in documentation](modeling_owlv2.py_docs.md)

### `kernel_size`

Occurrences: 1

Context: ...         out_channels=self.embed_dim,             kernel_size=config.patch_size,             stride=config.patc...

[View in documentation](modeling_owlv2.py_docs.md)

### `key_states`

Occurrences: 5

Context: ...= self.q_proj(hidden_states) * self.scale         key_states = self._shape(self.k_proj(hidden_states), -1, bsz...

[View in documentation](modeling_owlv2.py_docs.md)

### `last_hidden_state`

Occurrences: 25

Context: ...None)         return BaseModelOutput(             last_hidden_state=hidden_states, hidden_states=encoder_states, atte...

[View in documentation](modeling_owlv2.py_docs.md)

### `layer_norm`

Occurrences: 3

Context: ...oxPredictionHead(config, out_dim=1)          self.layer_norm = nn.LayerNorm(config.vision_config.hidden_size, ...

[View in documentation](modeling_owlv2.py_docs.md)

### `layer_norm_eps`

Occurrences: 6

Context: ...r_norm1 = nn.LayerNorm(self.embed_dim, eps=config.layer_norm_eps)         self.mlp = Owlv2MLP(config)         self...

[View in documentation](modeling_owlv2.py_docs.md)

### `layer_outputs`

Occurrences: 3

Context: ...s = encoder_states + (hidden_states,)             layer_outputs = encoder_layer(                 hidden_states,  ...

[View in documentation](modeling_owlv2.py_docs.md)

### `left_top`

Occurrences: 2

Context: ...ox_area(boxes1)     area2 = box_area(boxes2)      left_top = torch.max(boxes1[:, None, :2], boxes2[:, :2])  ...

[View in documentation](modeling_owlv2.py_docs.md)

### `load_image`

Occurrences: 2

Context: ...         >>> from transformers.image_utils import load_image         >>> from transformers import AutoProcesso...

[View in documentation](modeling_owlv2.py_docs.md)

### `logit_scale`

Occurrences: 11

Context: ...,             )             init.constant_(module.logit_scale, self.config.logit_scale_init_value)         if i...

[View in documentation](modeling_owlv2.py_docs.md)

### `logit_scale_init_value`

Occurrences: 2

Context: ...   init.constant_(module.logit_scale, self.config.logit_scale_init_value)         if isinstance(module, nn.LayerNorm):    ...

[View in documentation](modeling_owlv2.py_docs.md)

### `logit_shift`

Occurrences: 4

Context: ...= nn.Linear(self.query_dim, out_dim)         self.logit_shift = nn.Linear(self.query_dim, 1)         self.logit...

[View in documentation](modeling_owlv2.py_docs.md)

### `logits`

Occurrences: 17

Context: ...astive_loss with clip->owlv2 def contrastive_loss(logits: torch.Tensor) -> torch.Tensor:     return nn.fun...

[View in documentation](modeling_owlv2.py_docs.md)

### `logits_per_image`

Occurrences: 9

Context: ...  Contrastive loss for image-text similarity.     logits_per_image (`torch.FloatTensor` of shape `(image_batch_size,...

[View in documentation](modeling_owlv2.py_docs.md)

### `logits_per_text`

Occurrences: 8

Context: ...nts the image-text         similarity scores.     logits_per_text (`torch.FloatTensor` of shape `(text_batch_size, ...

[View in documentation](modeling_owlv2.py_docs.md)

### `loss_dict`

Occurrences: 2

Context: ...generalized         scale-invariant IoU loss.     loss_dict (`Dict`, *optional*):         A dictionary contai...

[View in documentation](modeling_owlv2.py_docs.md)

### `loss_for_object_detection`

Occurrences: 4

Context: ...eys()         )   # Copied from transformers.loss.loss_for_object_detection._upcast def _upcast(t: Tensor) -> Tensor:     # P...

[View in documentation](modeling_owlv2.py_docs.md)

### `lru_cache`

Occurrences: 2

Context: ...ataclasses import dataclass from functools import lru_cache from typing import Any, Optional, Union  import t...

[View in documentation](modeling_owlv2.py_docs.md)

### `main_input_name`

Occurrences: 1

Context: ...eTrainedModel):     config: Owlv2VisionConfig     main_input_name = "pixel_values"     input_modalities = "image"  ...

[View in documentation](modeling_owlv2.py_docs.md)

### `max_position_embeddings`

Occurrences: 2

Context: ...    self.position_embedding = nn.Embedding(config.max_position_embeddings, config.hidden_size)          # position_ids (1, ...

[View in documentation](modeling_owlv2.py_docs.md)

### `max_text_queries`

Occurrences: 5

Context: ...idden_dim))          # Reshape from [batch_size * max_text_queries, hidden_dim] -> [batch_size, max_text_queries, hi...

[View in documentation](modeling_owlv2.py_docs.md)

### `mean_embeds`

Occurrences: 2

Context: ...beds[i][selected_inds.squeeze(1)]                 mean_embeds = torch.mean(class_embeds[i], axis=0)            ...

[View in documentation](modeling_owlv2.py_docs.md)

### `mean_sim`

Occurrences: 2

Context: ...rch.mean(class_embeds[i], axis=0)                 mean_sim = torch.einsum("d,id->i", mean_embeds, selected_e...

[View in documentation](modeling_owlv2.py_docs.md)

### `modeling_altclip`

Occurrences: 1

Context: ...tates   # Copied from transformers.models.altclip.modeling_altclip.AltCLIPEncoderLayer with AltCLIP->Owlv2 class Owl...

[View in documentation](modeling_owlv2.py_docs.md)

### `modeling_attn_mask_utils`

Occurrences: 1

Context: ...as init from ...activations import ACT2FN from ...modeling_attn_mask_utils import _create_4d_causal_attention_mask, _prepare...

[View in documentation](modeling_owlv2.py_docs.md)

### `modeling_clip`

Occurrences: 4

Context: ...er=owlv2   # Copied from transformers.models.clip.modeling_clip.contrastive_loss with clip->owlv2 def contrastive...

[View in documentation](modeling_owlv2.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...ttention_mask, _prepare_4d_attention_mask from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modeling_owlv2.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutput, BaseModelOutputWithPoolin...

[View in documentation](modeling_owlv2.py_docs.md)

### `modeling_owlvit`

Occurrences: 20

Context: ...   """ ) # Copied from transformers.models.owlvit.modeling_owlvit.OwlViTImageGuidedObjectDetectionOutput with OwlVi...

[View in documentation](modeling_owlv2.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...seModelOutput, BaseModelOutputWithPooling from ...modeling_utils import PreTrainedModel from ...utils import (    ...

[View in documentation](modeling_owlv2.py_docs.md)

### `new_height`

Occurrences: 2

Context: ... 1:]          dim = embeddings.shape[-1]          new_height = height // self.patch_size         new_width = w...

[View in documentation](modeling_owlv2.py_docs.md)

### `new_size`

Occurrences: 4

Context: ...s_height, num_patches_width, hidden_size]         new_size = (             image_embeds.shape[0],           ...

[View in documentation](modeling_owlv2.py_docs.md)

### `new_width`

Occurrences: 2

Context: ...   new_height = height // self.patch_size         new_width = width // self.patch_size          sqrt_num_posi...

[View in documentation](modeling_owlv2.py_docs.md)

### `nms_threshold`

Occurrences: 1

Context: ...(         ...     outputs=outputs, threshold=0.9, nms_threshold=0.3, target_sizes=target_sizes         ... )     ...

[View in documentation](modeling_owlv2.py_docs.md)

### `no_grad`

Occurrences: 2

Context: ...split_modules = ["Owlv2EncoderLayer"]      @torch.no_grad()     def _init_weights(self, module: nn.Module):...

[View in documentation](modeling_owlv2.py_docs.md)

### `normalize_grid_corner_coordinates`

Occurrences: 3

Context: ...s.owlvit.modeling_owlvit.OwlViTForObjectDetection.normalize_grid_corner_coordinates     def normalize_grid_corner_coordinates(num_pat...

[View in documentation](modeling_owlv2.py_docs.md)

### `num_attention_heads`

Occurrences: 1

Context: ...onfig.hidden_size         self.num_heads = config.num_attention_heads         self.head_dim = self.embed_dim // self.nu...

[View in documentation](modeling_owlv2.py_docs.md)

### `num_boxes`

Occurrences: 1

Context: ...       # Bounding box detection head [batch_size, num_boxes, 4].         pred_boxes = self.box_head(image_fea...

[View in documentation](modeling_owlv2.py_docs.md)

### `num_channels`

Occurrences: 3

Context: ...dding = nn.Conv2d(             in_channels=config.num_channels,             out_channels=self.embed_dim,        ...

[View in documentation](modeling_owlv2.py_docs.md)

### `num_heads`

Occurrences: 19

Context: ... self.embed_dim = config.hidden_size         self.num_heads = config.num_attention_heads         self.head_di...

[View in documentation](modeling_owlv2.py_docs.md)

### `num_hidden_layers`

Occurrences: 4

Context: ... = (module.embed_dim**-0.5) * ((2 * module.config.num_hidden_layers) ** -0.5) * factor             out_proj_std = (mo...

[View in documentation](modeling_owlv2.py_docs.md)

### `num_max_text_queries`

Occurrences: 7

Context: ...beds (`torch.FloatTensor` of shape `(batch_size * num_max_text_queries, output_dim`):         The text embeddings obtain...

[View in documentation](modeling_owlv2.py_docs.md)

### `num_patches`

Occurrences: 18

Context: ...ogits (`torch.FloatTensor` of shape `(batch_size, num_patches, num_queries)`):         Classification logits (i...

[View in documentation](modeling_owlv2.py_docs.md)

### `num_patches_height`

Occurrences: 26

Context: ...gmoid()         self.config = config         self.num_patches_height = self.config.vision_config.image_size // self.co...

[View in documentation](modeling_owlv2.py_docs.md)

### `num_patches_width`

Occurrences: 26

Context: ...self.config.vision_config.patch_size         self.num_patches_width = self.config.vision_config.image_size // self.co...

[View in documentation](modeling_owlv2.py_docs.md)

### `num_positions`

Occurrences: 6

Context: ...mage_size // config.patch_size) ** 2         self.num_positions = self.num_patches + 1         self.position_embe...

[View in documentation](modeling_owlv2.py_docs.md)

### `num_queries`

Occurrences: 5

Context: ....FloatTensor` of shape `(batch_size, num_patches, num_queries)`):         Classification logits (including no-o...

[View in documentation](modeling_owlv2.py_docs.md)

### `num_samples`

Occurrences: 4

Context: ...=input_ids, position_ids=position_ids)          # num_samples, seq_len = input_shape  where num_samples = batch...

[View in documentation](modeling_owlv2.py_docs.md)

### `number_of_boxes`

Occurrences: 1

Context: ...gs:         boxes (`torch.FloatTensor` of shape `(number_of_boxes, 4)`):             Boxes for which the area will ...

[View in documentation](modeling_owlv2.py_docs.md)

### `numerical`

Occurrences: 1

Context: ..._upcast(t: Tensor) -> Tensor:     # Protects from numerical overflows in multiplications by upcasting to the ...

[View in documentation](modeling_owlv2.py_docs.md)

### `objectness_head`

Occurrences: 2

Context: ...ead = Owlv2BoxPredictionHead(config)         self.objectness_head = Owlv2BoxPredictionHead(config, out_dim=1)      ...

[View in documentation](modeling_owlv2.py_docs.md)

### `objectness_logits`

Occurrences: 10

Context: ...logits (including no-object) for all queries.     objectness_logits (`torch.FloatTensor` of shape `(batch_size, num_p...

[View in documentation](modeling_owlv2.py_docs.md)

### `objectness_predictor`

Occurrences: 2

Context: ...w(-1, 2)          return box_coordinates      def objectness_predictor(self, image_features: torch.FloatTensor) -> torch...

[View in documentation](modeling_owlv2.py_docs.md)

### `out_channels`

Occurrences: 1

Context: ...     in_channels=config.num_channels,             out_channels=self.embed_dim,             kernel_size=config.pa...

[View in documentation](modeling_owlv2.py_docs.md)

### `out_dim`

Occurrences: 5

Context: ...ule):     def __init__(self, config: Owlv2Config, out_dim: int = 4):         super().__init__()          wi...

[View in documentation](modeling_owlv2.py_docs.md)

### `out_proj`

Occurrences: 3

Context: ...near(self.embed_dim, self.embed_dim)         self.out_proj = nn.Linear(self.embed_dim, self.embed_dim)      ...

[View in documentation](modeling_owlv2.py_docs.md)

### `out_proj_std`

Occurrences: 2

Context: ....num_hidden_layers) ** -0.5) * factor             out_proj_std = (module.embed_dim**-0.5) * factor             i...

[View in documentation](modeling_owlv2.py_docs.md)

### `output_attentions`

Occurrences: 64

Context: ...tion_mask: Optional[torch.Tensor] = None,         output_attentions: Optional[bool] = False,     ) -> tuple[torch.Ten...

[View in documentation](modeling_owlv2.py_docs.md)

### `output_dim`

Occurrences: 8

Context: ...or` of shape `(batch_size * num_max_text_queries, output_dim`):         The text embeddings obtained by applyi...

[View in documentation](modeling_owlv2.py_docs.md)

### `output_hidden_states`

Occurrences: 57

Context: ...output_attentions: Optional[bool] = None,         output_hidden_states: Optional[bool] = None,         return_dict: Opti...

[View in documentation](modeling_owlv2.py_docs.md)

### `owlv2_loss`

Occurrences: 2

Context: ...clip.modeling_clip.clip_loss with clip->owlv2 def owlv2_loss(similarity: torch.Tensor) -> torch.Tensor:     ca...

[View in documentation](modeling_owlv2.py_docs.md)

### `patch_embedding`

Occurrences: 5

Context: ...er(torch.randn(config.hidden_size))          self.patch_embedding = nn.Conv2d(             in_channels=config.num_c...

[View in documentation](modeling_owlv2.py_docs.md)

### `patch_embeds`

Occurrences: 4

Context: ...ze, _, height, width = pixel_values.shape         patch_embeds = self.patch_embedding(pixel_values)  # shape = [...

[View in documentation](modeling_owlv2.py_docs.md)

### `patch_pos_embed`

Occurrences: 10

Context: ...ass_pos_embed = position_embedding[:, :1]         patch_pos_embed = position_embedding[:, 1:]          dim = embedd...

[View in documentation](modeling_owlv2.py_docs.md)

### `patch_size`

Occurrences: 22

Context: ...         total number of patches is (image_size / patch_size)**2.     pred_boxes (`torch.FloatTensor` of shape...

[View in documentation](modeling_owlv2.py_docs.md)

### `pixel_values`

Occurrences: 32

Context: ..., patch_pos_embed), dim=1)      def forward(self, pixel_values: torch.FloatTensor, interpolate_pos_encoding: boo...

[View in documentation](modeling_owlv2.py_docs.md)

### `pooled_output`

Occurrences: 10

Context: ...oesn't support int64 inputs with opset 14         pooled_output = last_hidden_state[             torch.arange(las...

[View in documentation](modeling_owlv2.py_docs.md)

### `pooler_output`

Occurrences: 6

Context: ... last_hidden_state=last_hidden_state,             pooler_output=pooled_output,             hidden_states=encoder_...

[View in documentation](modeling_owlv2.py_docs.md)

### `position_embedding`

Occurrences: 12

Context: ...num_positions = self.num_patches + 1         self.position_embedding = nn.Embedding(self.num_positions, self.embed_dim...

[View in documentation](modeling_owlv2.py_docs.md)

### `position_embeddings`

Occurrences: 2

Context: ...embeds = self.token_embedding(input_ids)          position_embeddings = self.position_embedding(position_ids)         e...

[View in documentation](modeling_owlv2.py_docs.md)

### `position_ids`

Occurrences: 13

Context: ...ns, self.embed_dim)         self.register_buffer("position_ids", torch.arange(self.num_positions).expand((1, -1)...

[View in documentation](modeling_owlv2.py_docs.md)

### `post_init`

Occurrences: 4

Context: ...e weights and apply final processing         self.post_init()      def get_input_embeddings(self) -> nn.Modul...

[View in documentation](modeling_owlv2.py_docs.md)

### `post_layernorm`

Occurrences: 5

Context: ... self.encoder = Owlv2Encoder(config)         self.post_layernorm = nn.LayerNorm(config.hidden_size, eps=config.lay...

[View in documentation](modeling_owlv2.py_docs.md)

### `post_process_grounded_object_detection`

Occurrences: 1

Context: ...ymin, xmax, ymax)         >>> results = processor.post_process_grounded_object_detection(         ...     outputs=outputs, target_sizes=ta...

[View in documentation](modeling_owlv2.py_docs.md)

### `post_process_image_guided_detection`

Occurrences: 1

Context: ...ymin, xmax, ymax)         >>> results = processor.post_process_image_guided_detection(         ...     outputs=outputs, threshold=0.9, ...

[View in documentation](modeling_owlv2.py_docs.md)

### `post_process_object_detection`

Occurrences: 3

Context: ...ible padding). You can use [`~Owlv2ImageProcessor.post_process_object_detection`] to retrieve the         unnormalized bounding b...

[View in documentation](modeling_owlv2.py_docs.md)

### `pre_layernorm`

Occurrences: 2

Context: ...ings = Owlv2VisionEmbeddings(config)         self.pre_layernorm = nn.LayerNorm(config.hidden_size, eps=config.lay...

[View in documentation](modeling_owlv2.py_docs.md)

### `pred_boxes`

Occurrences: 15

Context: ...r of patches is (image_size / patch_size)**2.     pred_boxes (`torch.FloatTensor` of shape `(batch_size, num_p...

[View in documentation](modeling_owlv2.py_docs.md)

### `pred_boxes_as_corners`

Occurrences: 3

Context: ...ry_feature_map, interpolate_pos_encoding)         pred_boxes_as_corners = center_to_corners_format(pred_boxes)          #...

[View in documentation](modeling_owlv2.py_docs.md)

### `pred_boxes_device`

Occurrences: 2

Context: ...embeds = []         best_box_indices = []         pred_boxes_device = pred_boxes_as_corners.device          for i in ...

[View in documentation](modeling_owlv2.py_docs.md)

### `pred_logits`

Occurrences: 19

Context: ...atches = image_class_embeds.shape[:2]             pred_logits = torch.zeros((batch_size, num_patches, self.quer...

[View in documentation](modeling_owlv2.py_docs.md)

### `prediction`

Occurrences: 2

Context: ...a negative log-likehood (cross-entropy) for class prediction and a         bounding box loss. The latter is de...

[View in documentation](modeling_owlv2.py_docs.md)

### `predictions`

Occurrences: 4

Context: ...im=-1, keepdim=True) + 1e-6)          # Get class predictions         pred_logits = torch.einsum("...pd,...qd->...

[View in documentation](modeling_owlv2.py_docs.md)

### `proj_shape`

Occurrences: 4

Context: ...ape(self.v_proj(hidden_states), -1, bsz)          proj_shape = (bsz * self.num_heads, -1, self.head_dim)      ...

[View in documentation](modeling_owlv2.py_docs.md)

### `projection_dim`

Occurrences: 4

Context: ...ision_config = config.vision_config          self.projection_dim = config.projection_dim         self.text_embed_d...

[View in documentation](modeling_owlv2.py_docs.md)

### `q_proj`

Occurrences: 3

Context: ...near(self.embed_dim, self.embed_dim)         self.q_proj = nn.Linear(self.embed_dim, self.embed_dim)      ...

[View in documentation](modeling_owlv2.py_docs.md)

### `query_dim`

Occurrences: 5

Context: ...dim = config.text_config.hidden_size         self.query_dim = config.vision_config.hidden_size          self....

[View in documentation](modeling_owlv2.py_docs.md)

### `query_embeddings`

Occurrences: 1

Context: ...query_mask:                 Must be provided with query_embeddings. A mask indicating which query embeddings are val...

[View in documentation](modeling_owlv2.py_docs.md)

### `query_embeds`

Occurrences: 22

Context: ...         image_embeds: torch.FloatTensor,         query_embeds: Optional[torch.FloatTensor],         query_mask:...

[View in documentation](modeling_owlv2.py_docs.md)

### `query_feature_map`

Occurrences: 8

Context: ... query_image_features: torch.FloatTensor,         query_feature_map: torch.FloatTensor,         interpolate_pos_encod...

[View in documentation](modeling_owlv2.py_docs.md)

### `query_image`

Occurrences: 2

Context: ...dataset.org/val2017/000000001675.jpg"         >>> query_image = Image.open(requests.get(query_url, stream=True)...

[View in documentation](modeling_owlv2.py_docs.md)

### `query_image_embeds`

Occurrences: 3

Context: ...utes         image embeddings for each patch.     query_image_embeds (`torch.FloatTensor` of shape `(batch_size, patch...

[View in documentation](modeling_owlv2.py_docs.md)

### `query_image_feats`

Occurrences: 2

Context: ...dth, hidden_dim = query_feature_map.shape         query_image_feats = torch.reshape(             query_feature_map, (...

[View in documentation](modeling_owlv2.py_docs.md)

### `query_image_features`

Occurrences: 4

Context: ...     def embed_image_query(         self,         query_image_features: torch.FloatTensor,         query_feature_map: to...

[View in documentation](modeling_owlv2.py_docs.md)

### `query_images`

Occurrences: 1

Context: ...raw)         >>> inputs = processor(images=image, query_images=query_image, return_tensors="pt")          >>> # ...

[View in documentation](modeling_owlv2.py_docs.md)

### `query_mask`

Occurrences: 11

Context: ...uery_embeds: Optional[torch.FloatTensor],         query_mask: Optional[torch.Tensor],     ) -> tuple[torch.Flo...

[View in documentation](modeling_owlv2.py_docs.md)

### `query_pixel_values`

Occurrences: 3

Context: ...         pixel_values: torch.FloatTensor,         query_pixel_values: Optional[torch.FloatTensor] = None,         outp...

[View in documentation](modeling_owlv2.py_docs.md)

### `query_pred_boxes`

Occurrences: 6

Context: ...    retrieve the unnormalized bounding boxes.     query_pred_boxes (`torch.FloatTensor` of shape `(batch_size, num_p...

[View in documentation](modeling_owlv2.py_docs.md)

### `query_states`

Occurrences: 4

Context: ...n_states.size()          # get query proj         query_states = self.q_proj(hidden_states) * self.scale        ...

[View in documentation](modeling_owlv2.py_docs.md)

### `query_url`

Occurrences: 2

Context: ...n(requests.get(url, stream=True).raw)         >>> query_url = "http://images.cocodataset.org/val2017/00000000...

[View in documentation](modeling_owlv2.py_docs.md)

### `register_buffer`

Occurrences: 2

Context: ...(self.num_positions, self.embed_dim)         self.register_buffer("position_ids", torch.arange(self.num_positions)....

[View in documentation](modeling_owlv2.py_docs.md)

### `requests`

Occurrences: 9

Context: ...     >>> from PIL import Image         >>> import requests         >>> from transformers import AutoProcesso...

[View in documentation](modeling_owlv2.py_docs.md)

### `return_base_image_embeds`

Occurrences: 2

Context: ...  interpolate_pos_encoding: bool = False,         return_base_image_embeds: Optional[bool] = None,         return_dict: Opti...

[View in documentation](modeling_owlv2.py_docs.md)

### `return_dict`

Occurrences: 49

Context: ...put_hidden_states: Optional[bool] = None,         return_dict: Optional[bool] = None,     ) -> Union[tuple, Bas...

[View in documentation](modeling_owlv2.py_docs.md)

### `return_loss`

Occurrences: 4

Context: ...nsor` of shape `(1,)`, *optional*, returned when `return_loss` is `True`):         Contrastive loss for image-t...

[View in documentation](modeling_owlv2.py_docs.md)

### `return_tensors`

Occurrences: 7

Context: ..., "a photo of a dog"], ["photo of a astranaut"]], return_tensors="pt"         ... )         >>> outputs = model(**...

[View in documentation](modeling_owlv2.py_docs.md)

### `right_bottom`

Occurrences: 2

Context: ...oxes1[:, None, :2], boxes2[:, :2])  # [N,M,2]     right_bottom = torch.min(boxes1[:, None, 2:], boxes2[:, 2:])  ...

[View in documentation](modeling_owlv2.py_docs.md)

### `selected_embeddings`

Occurrences: 2

Context: ...        if selected_inds.numel():                 selected_embeddings = class_embeds[i][selected_inds.squeeze(1)]      ...

[View in documentation](modeling_owlv2.py_docs.md)

### `selected_inds`

Occurrences: 4

Context: ...ou_threshold = torch.max(ious) * 0.8              selected_inds = (ious[0] >= iou_threshold).nonzero()           ...

[View in documentation](modeling_owlv2.py_docs.md)

### `self_attn`

Occurrences: 2

Context: ... self.embed_dim = config.hidden_size         self.self_attn = Owlv2Attention(config)         self.layer_norm1...

[View in documentation](modeling_owlv2.py_docs.md)

### `seq_len`

Occurrences: 5

Context: ..._dim)      def _shape(self, tensor: torch.Tensor, seq_len: int, bsz: int):         return tensor.view(bsz, ...

[View in documentation](modeling_owlv2.py_docs.md)

### `seq_length`

Occurrences: 2

Context: ...oatTensor] = None,     ) -> torch.Tensor:         seq_length = input_ids.shape[-1] if input_ids is not None el...

[View in documentation](modeling_owlv2.py_docs.md)

### `sequence_length`

Occurrences: 7

Context: ...mbeds (`torch.FloatTensor` of shape `(batch_size, sequence_length, hidden_size)`).             attention_mask (`tor...

[View in documentation](modeling_owlv2.py_docs.md)

### `set_input_embeddings`

Occurrences: 1

Context: ...lf.text_model.embeddings.token_embedding      def set_input_embeddings(self, value):         self.text_model.embeddings....

[View in documentation](modeling_owlv2.py_docs.md)

### `sqrt_num_positions`

Occurrences: 3

Context: ...    new_width = width // self.patch_size          sqrt_num_positions = torch_int(num_positions**0.5)         patch_pos...

[View in documentation](modeling_owlv2.py_docs.md)

### `src_len`

Occurrences: 14

Context: ..._states = value_states.view(*proj_shape)          src_len = key_states.size(1)         attn_weights = torch...

[View in documentation](modeling_owlv2.py_docs.md)

### `src_seq_len`

Occurrences: 1

Context: ...amples, seq_len] -> [num_samples, 1, tgt_seq_len, src_seq_len]             attention_mask = _prepare_4d_attenti...

[View in documentation](modeling_owlv2.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...lv2"     input_modalities = ["image", "text"]     supports_gradient_checkpointing = True     _no_split_modules = ["Owlv2EncoderLaye...

[View in documentation](modeling_owlv2.py_docs.md)

### `target_pred_boxes`

Occurrences: 6

Context: ...utes         image embeddings for each patch.     target_pred_boxes (`torch.FloatTensor` of shape `(batch_size, num_p...

[View in documentation](modeling_owlv2.py_docs.md)

### `target_sizes`

Occurrences: 6

Context: ...del.image_guided_detection(**inputs)          >>> target_sizes = torch.Tensor([image.size[::-1]])          >>> #...

[View in documentation](modeling_owlv2.py_docs.md)

### `text_batch_size`

Occurrences: 2

Context: ...(`torch.FloatTensor` of shape `(image_batch_size, text_batch_size)`):         The scaled dot product scores between...

[View in documentation](modeling_owlv2.py_docs.md)

### `text_config`

Occurrences: 8

Context: ..._init__(config)          if not isinstance(config.text_config, Owlv2TextConfig):             raise TypeError(  ...

[View in documentation](modeling_owlv2.py_docs.md)

### `text_embed_dim`

Occurrences: 3

Context: ...ext_projection.weight,                 std=module.text_embed_dim**-0.5 * factor,             )             init.no...

[View in documentation](modeling_owlv2.py_docs.md)

### `text_embeds`

Occurrences: 18

Context: ...ed dot product scores between `image_embeds` and `text_embeds`. This represents the image-text         similari...

[View in documentation](modeling_owlv2.py_docs.md)

### `text_embeds_norm`

Occurrences: 3

Context: ...mage_embeds, ord=2, dim=-1, keepdim=True)         text_embeds_norm = text_embeds / torch.linalg.norm(text_embeds, or...

[View in documentation](modeling_owlv2.py_docs.md)

### `text_features`

Occurrences: 4

Context: ...glossary#input-ids)          Returns:             text_features (`torch.FloatTensor` of shape `(batch_size, outpu...

[View in documentation](modeling_owlv2.py_docs.md)

### `text_label`

Occurrences: 2

Context: ...result["text_labels"]         >>> for box, score, text_label in zip(boxes, scores, text_labels):         ...  ...

[View in documentation](modeling_owlv2.py_docs.md)

### `text_labels`

Occurrences: 7

Context: ...n(requests.get(url, stream=True).raw)         >>> text_labels = [["a photo of a cat", "a photo of a dog"]]     ...

[View in documentation](modeling_owlv2.py_docs.md)

### `text_model`

Occurrences: 7

Context: ...g):         super().__init__(config)         self.text_model = Owlv2TextTransformer(config)         # Initiali...

[View in documentation](modeling_owlv2.py_docs.md)

### `text_model_last_hidden_state`

Occurrences: 1

Context: ...ther or not to return the last hidden state. See `text_model_last_hidden_state` and             `vision_model_last_hidden_state`...

[View in documentation](modeling_owlv2.py_docs.md)

### `text_model_output`

Occurrences: 13

Context: ...ooled output of         [`Owlv2VisionModel`].     text_model_output (tuple[`BaseModelOutputWithPooling`]):         Th...

[View in documentation](modeling_owlv2.py_docs.md)

### `text_outputs`

Occurrences: 9

Context: ...for all text queries in all batch samples         text_outputs: BaseModelOutputWithPooling = self.text_model(inp...

[View in documentation](modeling_owlv2.py_docs.md)

### `text_projection`

Occurrences: 4

Context: ...             init.normal_(                 module.text_projection.weight,                 std=module.text_embed_dim...

[View in documentation](modeling_owlv2.py_docs.md)

### `tgt_len`

Occurrences: 19

Context: ...ut shape: Batch x Time x Channel"""          bsz, tgt_len, embed_dim = hidden_states.size()          # get ...

[View in documentation](modeling_owlv2.py_docs.md)

### `tgt_seq_len`

Occurrences: 1

Context: ...     # [num_samples, seq_len] -> [num_samples, 1, tgt_seq_len, src_seq_len]             attention_mask = _prepa...

[View in documentation](modeling_owlv2.py_docs.md)

### `to_tuple`

Occurrences: 9

Context: ...utput: BaseModelOutputWithPooling = None      def to_tuple(self) -> tuple[Any]:         return tuple(       ...

[View in documentation](modeling_owlv2.py_docs.md)

### `token`

Occurrences: 8

Context: ...    Mask to avoid performing attention on padding token indices. Mask values selected in `[0, 1]`:       ...

[View in documentation](modeling_owlv2.py_docs.md)

### `token_embedding`

Occurrences: 5

Context: ...tConfig):         super().__init__()         self.token_embedding = nn.Embedding(config.vocab_size, config.hidden_s...

[View in documentation](modeling_owlv2.py_docs.md)

### `tokens`

Occurrences: 11

Context: ...ues selected in `[0, 1]`:                 - 1 for tokens that are **not masked**,                 - 0 for ...

[View in documentation](modeling_owlv2.py_docs.md)

### `top_left`

Occurrences: 2

Context: ...}")     iou, union = box_iou(boxes1, boxes2)      top_left = torch.min(boxes1[:, None, :2], boxes2[:, :2])  ...

[View in documentation](modeling_owlv2.py_docs.md)

### `torch`

Occurrences: 198

Context: ...e from typing import Any, Optional, Union  import torch from torch import Tensor, nn  from ... import ini...

[View in documentation](modeling_owlv2.py_docs.md)

### `torch_int`

Occurrences: 2

Context: ...kwargs,     is_vision_available,     logging,     torch_int, ) from .configuration_owlv2 import Owlv2Config, ...

[View in documentation](modeling_owlv2.py_docs.md)

### `transformers`

Occurrences: 38

Context: ...VisionConfig   if is_vision_available():     from transformers.image_transforms import center_to_corners_format ...

[View in documentation](modeling_owlv2.py_docs.md)

### `transformers.image_transforms`

Occurrences: 1

Context: ...VisionConfig   if is_vision_available():     from transformers.image_transforms import center_to_corners_format   logger = loggin...

[View in documentation](modeling_owlv2.py_docs.md)

### `transformers.image_utils`

Occurrences: 1

Context: ...`python         >>> import torch         >>> from transformers.image_utils import load_image         >>> from transformers i...

[View in documentation](modeling_owlv2.py_docs.md)

### `transformers.loss.loss_for_object_detection._upcast`

Occurrences: 1

Context: ...   for k in self.keys()         )   # Copied from transformers.loss.loss_for_object_detection._upcast def _upcast(t: Tensor) -> Tensor:     # Protects ...

[View in documentation](modeling_owlv2.py_docs.md)

### `transformers.loss.loss_for_object_detection.box_area`

Occurrences: 1

Context: ....int32, torch.int64) else t.int()   # Copied from transformers.loss.loss_for_object_detection.box_area def box_area(boxes: Tensor) -> Tensor:     """   ...

[View in documentation](modeling_owlv2.py_docs.md)

### `transformers.loss.loss_for_object_detection.box_iou`

Occurrences: 1

Context: ...0]) * (boxes[:, 3] - boxes[:, 1])   # Copied from transformers.loss.loss_for_object_detection.box_iou def box_iou(boxes1, boxes2):     area1 = box_area...

[View in documentation](modeling_owlv2.py_docs.md)

### `transformers.loss.loss_for_object_detection.generalized_box_iou`

Occurrences: 1

Context: ...ter / union     return iou, union   # Copied from transformers.loss.loss_for_object_detection.generalized_box_iou def generalized_box_iou(boxes1, boxes2):     """ ...

[View in documentation](modeling_owlv2.py_docs.md)

### `transformers.models.altclip.modeling_altclip.AltCLIPEncoderLayer`

Occurrences: 1

Context: ...tes)         return hidden_states   # Copied from transformers.models.altclip.modeling_altclip.AltCLIPEncoderLayer with AltCLIP->Owlv2 class Owlv2EncoderLayer(Gradi...

[View in documentation](modeling_owlv2.py_docs.md)

### `transformers.models.clip.modeling_clip.CLIPMLP`

Occurrences: 1

Context: ...ttn_output, attn_weights_reshaped   # Copied from transformers.models.clip.modeling_clip.CLIPMLP with CLIP->Owlv2 class Owlv2MLP(nn.Module):     d...

[View in documentation](modeling_owlv2.py_docs.md)

### `transformers.models.clip.modeling_clip.CLIPVisionEmbeddings.interpolate_pos_encoding`

Occurrences: 1

Context: ...nd((1, -1)), persistent=False)      # Copied from transformers.models.clip.modeling_clip.CLIPVisionEmbeddings.interpolate_pos_encoding     def interpolate_pos_encoding(self, embeddings...

[View in documentation](modeling_owlv2.py_docs.md)

### `transformers.models.clip.modeling_clip.clip_loss`

Occurrences: 1

Context: ...n(logits), device=logits.device))   # Copied from transformers.models.clip.modeling_clip.clip_loss with clip->owlv2 def owlv2_loss(similarity: torch...

[View in documentation](modeling_owlv2.py_docs.md)

### `transformers.models.clip.modeling_clip.contrastive_loss`

Occurrences: 1

Context: ...uggingface.co/models?filter=owlv2   # Copied from transformers.models.clip.modeling_clip.contrastive_loss with clip->owlv2 def contrastive_loss(logits: tor...

[View in documentation](modeling_owlv2.py_docs.md)

### `transformers.models.owlvit.modeling_owlvit.OwlViTAttention`

Occurrences: 1

Context: ...ddings          return embeddings   # Copied from transformers.models.owlvit.modeling_owlvit.OwlViTAttention with OwlViT->Owlv2 class Owlv2Attention(nn.Module...

[View in documentation](modeling_owlv2.py_docs.md)

### `transformers.models.owlvit.modeling_owlvit.OwlViTBoxPredictionHead`

Occurrences: 1

Context: ..._output=vision_outputs,         )   # Copied from transformers.models.owlvit.modeling_owlvit.OwlViTBoxPredictionHead with OwlViT->Owlv2 class Owlv2BoxPredictionHead(n...

[View in documentation](modeling_owlv2.py_docs.md)

### `transformers.models.owlvit.modeling_owlvit.OwlViTClassPredictionHead`

Occurrences: 1

Context: ...se2(output)         return output   # Copied from transformers.models.owlvit.modeling_owlvit.OwlViTClassPredictionHead with OwlViT->Owlv2 class Owlv2ClassPredictionHead...

[View in documentation](modeling_owlv2.py_docs.md)

### `transformers.models.owlvit.modeling_owlvit.OwlViTEncoder`

Occurrences: 1

Context: ...         init.zeros_(module.bias)   # Copied from transformers.models.owlvit.modeling_owlvit.OwlViTEncoder with OwlViT->Owlv2 class Owlv2Encoder(nn.Module):...

[View in documentation](modeling_owlv2.py_docs.md)

### `transformers.models.owlvit.modeling_owlvit.OwlViTForObjectDetection.box_predictor`

Occurrences: 1

Context: ...im=-1)         return box_bias      # Copied from transformers.models.owlvit.modeling_owlvit.OwlViTForObjectDetection.box_predictor     def box_predictor(         self,         imag...

[View in documentation](modeling_owlv2.py_docs.md)

### `transformers.models.owlvit.modeling_owlvit.OwlViTForObjectDetection.class_predictor`

Occurrences: 1

Context: ...xes)         return pred_boxes      # Copied from transformers.models.owlvit.modeling_owlvit.OwlViTForObjectDetection.class_predictor     def class_predictor(         self,         im...

[View in documentation](modeling_owlv2.py_docs.md)

### `transformers.models.owlvit.modeling_owlvit.OwlViTForObjectDetection.compute_box_bias`

Occurrences: 1

Context: ...gits      @lru_cache(maxsize=2)     # Copied from transformers.models.owlvit.modeling_owlvit.OwlViTForObjectDetection.compute_box_bias     def compute_box_bias(         self, num_patch...

[View in documentation](modeling_owlv2.py_docs.md)

### `transformers.models.owlvit.modeling_owlvit.OwlViTForObjectDetection.embed_image_query`

Occurrences: 1

Context: ...(image_embeds, vision_outputs)      # Copied from transformers.models.owlvit.modeling_owlvit.OwlViTForObjectDetection.embed_image_query     def embed_image_query(         self,         ...

[View in documentation](modeling_owlv2.py_docs.md)

### `transformers.models.owlvit.modeling_owlvit.OwlViTForObjectDetection.image_embedder`

Occurrences: 1

Context: ...embeds, image_embeds, outputs)      # Copied from transformers.models.owlvit.modeling_owlvit.OwlViTForObjectDetection.image_embedder with owlvit->owlv2, OwlViTModel->Owlv2Model     d...

[View in documentation](modeling_owlv2.py_docs.md)

### `transformers.models.owlvit.modeling_owlvit.OwlViTForObjectDetection.image_text_embedder`

Occurrences: 1

Context: ...ed_logits, image_class_embeds)      # Copied from transformers.models.owlvit.modeling_owlvit.OwlViTForObjectDetection.image_text_embedder with owlvit->owlv2     def image_text_embedder(  ...

[View in documentation](modeling_owlv2.py_docs.md)

### `transformers.models.owlvit.modeling_owlvit.OwlViTForObjectDetection.normalize_grid_corner_coordinates`

Occurrences: 1

Context: ....post_init()      @staticmethod     # Copied from transformers.models.owlvit.modeling_owlvit.OwlViTForObjectDetection.normalize_grid_corner_coordinates     def normalize_grid_corner_coordinates(num_pat...

[View in documentation](modeling_owlv2.py_docs.md)

### `transformers.models.owlvit.modeling_owlvit.OwlViTImageGuidedObjectDetectionOutput`

Occurrences: 1

Context: ...image_guided_detection`].     """ ) # Copied from transformers.models.owlvit.modeling_owlvit.OwlViTImageGuidedObjectDetectionOutput with OwlViT->Owlv2,OWL-ViT->OWLv2 class Owlv2Imag...

[View in documentation](modeling_owlv2.py_docs.md)

### `transformers.models.owlvit.modeling_owlvit.OwlViTModel`

Occurrences: 1

Context: ...n_dict,         )   @auto_docstring # Copied from transformers.models.owlvit.modeling_owlvit.OwlViTModel with google/owlvit-base-patch32->google/owlv2-bas...

[View in documentation](modeling_owlv2.py_docs.md)

### `transformers.models.owlvit.modeling_owlvit.OwlViTPreTrainedModel`

Occurrences: 1

Context: ...   return outputs   @auto_docstring # Copied from transformers.models.owlvit.modeling_owlvit.OwlViTPreTrainedModel with OwlViT->Owlv2,owlvit->owlv2 class Owlv2PreTr...

[View in documentation](modeling_owlv2.py_docs.md)

### `transformers.models.owlvit.modeling_owlvit.OwlViTTextEmbeddings`

Occurrences: 1

Context: ...on_ids)         return embeddings   # Copied from transformers.models.owlvit.modeling_owlvit.OwlViTTextEmbeddings with OwlViT->Owlv2 class Owlv2TextEmbeddings(nn.M...

[View in documentation](modeling_owlv2.py_docs.md)

### `transformers.models.owlvit.modeling_owlvit.OwlViTTextModel`

Occurrences: 1

Context: ...der_outputs.attentions,         )   # Copied from transformers.models.owlvit.modeling_owlvit.OwlViTTextModel with google/owlvit-base-patch32->google/owlv2-bas...

[View in documentation](modeling_owlv2.py_docs.md)

### `transformers.models.owlvit.modeling_owlvit.OwlViTTextTransformer`

Occurrences: 1

Context: ...tentions=all_attentions         )   # Copied from transformers.models.owlvit.modeling_owlvit.OwlViTTextTransformer with OWLVIT->OWLV2,OwlViT->Owlv2 class Owlv2TextT...

[View in documentation](modeling_owlv2.py_docs.md)

### `transformers.models.owlvit.modeling_owlvit.OwlViTVisionEmbeddings`

Occurrences: 1

Context: ...   for k in self.keys()         )   # Copied from transformers.models.owlvit.modeling_owlvit.OwlViTVisionEmbeddings with OwlViT->Owlv2 class Owlv2VisionEmbeddings(nn...

[View in documentation](modeling_owlv2.py_docs.md)

### `transformers.models.owlvit.modeling_owlvit.OwlViTVisionModel`

Occurrences: 1

Context: ...der_outputs.attentions,         )   # Copied from transformers.models.owlvit.modeling_owlvit.OwlViTVisionModel with OWLVIT->OWLV2,OwlViT->Owlv2,google/owlvit-ba...

[View in documentation](modeling_owlv2.py_docs.md)

### `transformers.models.owlvit.modeling_owlvit.OwlViTVisionTransformer`

Occurrences: 1

Context: ...eturn_dict=return_dict,         )   # Copied from transformers.models.owlvit.modeling_owlvit.OwlViTVisionTransformer with OWLVIT->OWLV2,OwlViT->Owlv2 class Owlv2Visio...

[View in documentation](modeling_owlv2.py_docs.md)

### `typing`

Occurrences: 1

Context: ...rt dataclass from functools import lru_cache from typing import Any, Optional, Union  import torch from to...

[View in documentation](modeling_owlv2.py_docs.md)

### `use_return_dict`

Occurrences: 4

Context: ..._dict if return_dict is not None else self.config.use_return_dict          encoder_states = () if output_hidden_sta...

[View in documentation](modeling_owlv2.py_docs.md)

### `v_proj`

Occurrences: 3

Context: ...near(self.embed_dim, self.embed_dim)         self.v_proj = nn.Linear(self.embed_dim, self.embed_dim)      ...

[View in documentation](modeling_owlv2.py_docs.md)

### `value_states`

Occurrences: 5

Context: ...hape(self.k_proj(hidden_states), -1, bsz)         value_states = self._shape(self.v_proj(hidden_states), -1, bsz...

[View in documentation](modeling_owlv2.py_docs.md)

### `vision_config`

Occurrences: 19

Context: ..."             )          if not isinstance(config.vision_config, Owlv2VisionConfig):             raise TypeError(...

[View in documentation](modeling_owlv2.py_docs.md)

### `vision_embed_dim`

Occurrences: 3

Context: ...ual_projection.weight,                 std=module.vision_embed_dim**-0.5 * factor,             )             init.co...

[View in documentation](modeling_owlv2.py_docs.md)

### `vision_model`

Occurrences: 9

Context: ...g):         super().__init__(config)         self.vision_model = Owlv2VisionTransformer(config)         # Initia...

[View in documentation](modeling_owlv2.py_docs.md)

### `vision_model_last_hidden_state`

Occurrences: 1

Context: ...e `text_model_last_hidden_state` and             `vision_model_last_hidden_state` under returned tensors for more detail.         ...

[View in documentation](modeling_owlv2.py_docs.md)

### `vision_model_output`

Occurrences: 14

Context: ...        The output of the [`Owlv2TextModel`].     vision_model_output (`BaseModelOutputWithPooling`):         The outpu...

[View in documentation](modeling_owlv2.py_docs.md)

### `vision_outputs`

Occurrences: 15

Context: ...t_image_features(**inputs)         ```"""         vision_outputs: BaseModelOutputWithPooling = self.vision_model( ...

[View in documentation](modeling_owlv2.py_docs.md)

### `vision_transformer`

Occurrences: 2

Context: ...ino/blob/de9ee3df6cf39fac952ab558447af1fa1365362a/vision_transformer.py#L174-L194, and         - https://github.com/fa...

[View in documentation](modeling_owlv2.py_docs.md)

### `visual_projection`

Occurrences: 4

Context: ...             init.normal_(                 module.visual_projection.weight,                 std=module.vision_embed_d...

[View in documentation](modeling_owlv2.py_docs.md)

### `vocab_size`

Occurrences: 1

Context: ...       self.token_embedding = nn.Embedding(config.vocab_size, config.hidden_size)         self.position_embedd...

[View in documentation](modeling_owlv2.py_docs.md)

### `width_height`

Occurrences: 6

Context: ...xes1[:, None, 2:], boxes2[:, 2:])  # [N,M,2]      width_height = (right_bottom - left_top).clamp(min=0)  # [N,M,...

[View in documentation](modeling_owlv2.py_docs.md)

### `x_coordinates`

Occurrences: 2

Context: ...    # Create grid coordinates using torch         x_coordinates = torch.arange(1, num_patches_width + 1, dtype=to...

[View in documentation](modeling_owlv2.py_docs.md)

### `y_coordinates`

Occurrences: 2

Context: ...m_patches_width + 1, dtype=torch.float32)         y_coordinates = torch.arange(1, num_patches_height + 1, dtype=t...

[View in documentation](modeling_owlv2.py_docs.md)

