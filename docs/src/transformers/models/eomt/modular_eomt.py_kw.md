# Keywords: modular_eomt.py

**File**: `src/transformers/models/eomt/modular_eomt.py`
**Keywords extracted**: 182

---

## Keyword Index

### `ACT2FN`

Occurrences: 3

Context: ...initialization as init from ...activations import ACT2FN from ...file_utils import (     ModelOutput, ) fr...

[View in documentation](modular_eomt.py_docs.md)

### `AttributeError`

Occurrences: 2

Context: ...def interpolate_pos_encoding(self):         raise AttributeError("Not needed for Eomt Model")      def forward(sel...

[View in documentation](modular_eomt.py_docs.md)

### `EomtAttention`

Occurrences: 2

Context: ...ut(embeddings)          return embeddings   class EomtAttention(SiglipAttention):     pass   class EomtLayerScale...

[View in documentation](modular_eomt.py_docs.md)

### `EomtConfig`

Occurrences: 10

Context: ...g   logger = logging.get_logger(__name__)   class EomtConfig(ViTConfig):     r"""     This is the configuratio...

[View in documentation](modular_eomt.py_docs.md)

### `EomtEmbeddings`

Occurrences: 3

Context: ...beddings(Dinov2PatchEmbeddings):     pass   class EomtEmbeddings(Dinov2Embeddings):     def __init__(self, config:...

[View in documentation](modular_eomt.py_docs.md)

### `EomtForUniversalSegmentation`

Occurrences: 5

Context: ...iguration class to store the configuration of a [`EomtForUniversalSegmentation`]. It is used to instantiate an EoMT model     ac...

[View in documentation](modular_eomt.py_docs.md)

### `EomtForUniversalSegmentationOutput`

Occurrences: 4

Context: ...(     custom_intro="""     Class for outputs of [`EomtForUniversalSegmentationOutput`].      This output can be directly passed to [`~...

[View in documentation](modular_eomt.py_docs.md)

### `EomtImageProcessor`

Occurrences: 4

Context: ...`].      This output can be directly passed to [`~EomtImageProcessor.post_process_semantic_segmentation`] or     [`~Eo...

[View in documentation](modular_eomt.py_docs.md)

### `EomtLayer`

Occurrences: 4

Context: ...omtLayerScale(Dinov2LayerScale):     pass   class EomtLayer(Dinov2Layer):     def forward(         self,     ...

[View in documentation](modular_eomt.py_docs.md)

### `EomtLayerNorm2d`

Occurrences: 2

Context: ...idden_states          return layer_output   class EomtLayerNorm2d(nn.LayerNorm):     def __init__(self, num_channel...

[View in documentation](modular_eomt.py_docs.md)

### `EomtLayerScale`

Occurrences: 2

Context: ... EomtAttention(SiglipAttention):     pass   class EomtLayerScale(Dinov2LayerScale):     pass   class EomtLayer(Din...

[View in documentation](modular_eomt.py_docs.md)

### `EomtLoss`

Occurrences: 2

Context: ...sets: Optional[list[torch.Tensor]] = None   class EomtLoss(Mask2FormerLoss):     pass   class EomtPatchEmbed...

[View in documentation](modular_eomt.py_docs.md)

### `EomtMaskHead`

Occurrences: 2

Context: ...dden_states)         return hidden_states   class EomtMaskHead(nn.Module):     def __init__(self, config: EomtCo...

[View in documentation](modular_eomt.py_docs.md)

### `EomtPatchEmbeddings`

Occurrences: 2

Context: ...class EomtLoss(Mask2FormerLoss):     pass   class EomtPatchEmbeddings(Dinov2PatchEmbeddings):     pass   class EomtEmbe...

[View in documentation](modular_eomt.py_docs.md)

### `EomtPreTrainedModel`

Occurrences: 2

Context: ...     return hidden_states   @auto_docstring class EomtPreTrainedModel(PreTrainedModel):     """     An abstract class t...

[View in documentation](modular_eomt.py_docs.md)

### `EomtScaleBlock`

Occurrences: 2

Context: ...dden_states)         return hidden_states   class EomtScaleBlock(nn.Module):     def __init__(self, config: EomtCo...

[View in documentation](modular_eomt.py_docs.md)

### `EomtScaleLayer`

Occurrences: 2

Context: ...e(0, 3, 1, 2)         return hidden_state   class EomtScaleLayer(nn.Module):     def __init__(self, config: EomtCo...

[View in documentation](modular_eomt.py_docs.md)

### `FloatTensor`

Occurrences: 13

Context: ...els are present.     class_queries_logits (`torch.FloatTensor`):         A tensor of shape `(batch_size, num_qu...

[View in documentation](modular_eomt.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...025 Mobile Perception Systems Lab at TU/e and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modular_eomt.py_docs.md)

### `LayerNorm`

Occurrences: 3

Context: ...   return layer_output   class EomtLayerNorm2d(nn.LayerNorm):     def __init__(self, num_channels, eps=1e-6, ...

[View in documentation](modular_eomt.py_docs.md)

### `LayerScale`

Occurrences: 1

Context: ...faults to 1.0):             Initial value for the LayerScale parameter.         drop_path_rate (`float`, *opti...

[View in documentation](modular_eomt.py_docs.md)

### `LongTensor`

Occurrences: 1

Context: ... fed to a model         class_labels (`list[torch.LongTensor]`, *optional*):             list of target class ...

[View in documentation](modular_eomt.py_docs.md)

### `Mask2FormerForUniversalSegmentation`

Occurrences: 2

Context: ... ) from ..mask2former.modeling_mask2former import Mask2FormerForUniversalSegmentation, Mask2FormerLoss from ..siglip.modeling_siglip im...

[View in documentation](modular_eomt.py_docs.md)

### `ModelOutput`

Occurrences: 2

Context: ...ons import ACT2FN from ...file_utils import (     ModelOutput, ) from ...modeling_utils import PreTrainedModel ...

[View in documentation](modular_eomt.py_docs.md)

### `ModuleList`

Occurrences: 2

Context: ...config.num_upscale_blocks         self.block = nn.ModuleList([EomtScaleLayer(config) for _ in range(self.num_b...

[View in documentation](modular_eomt.py_docs.md)

### `Optional`

Occurrences: 12

Context: ...m dataclasses import dataclass from typing import Optional  import torch import torch.nn.functional as F fro...

[View in documentation](modular_eomt.py_docs.md)

### `PreTrainedConfig`

Occurrences: 2

Context: ...ecture.      Configuration objects inherit from [`PreTrainedConfig`] and can be used to control the model outputs. R...

[View in documentation](modular_eomt.py_docs.md)

### `PreTrainedModel`

Occurrences: 3

Context: ...     ModelOutput, ) from ...modeling_utils import PreTrainedModel from ...processing_utils import Unpack from ...ut...

[View in documentation](modular_eomt.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch EoMT model."""  import math from dataclasses impo...

[View in documentation](modular_eomt.py_docs.md)

### `SiglipAttention`

Occurrences: 2

Context: ...k2FormerLoss from ..siglip.modeling_siglip import SiglipAttention from ..vit.configuration_vit import ViTConfig   l...

[View in documentation](modular_eomt.py_docs.md)

### `Tensor`

Occurrences: 24

Context: ...import torch.nn.functional as F from torch import Tensor, nn  from ... import initialization as init from ...

[View in documentation](modular_eomt.py_docs.md)

### `TransformersKwargs`

Occurrences: 2

Context: ...ng_utils import Unpack from ...utils import (     TransformersKwargs,     auto_docstring,     logging, ) from ...utils...

[View in documentation](modular_eomt.py_docs.md)

### `Unpack`

Occurrences: 2

Context: ...t PreTrainedModel from ...processing_utils import Unpack from ...utils import (     TransformersKwargs,   ...

[View in documentation](modular_eomt.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...       if pixel_values is None:             raise ValueError("You have to specify pixel_values")          hidd...

[View in documentation](modular_eomt.py_docs.md)

### `ViTConfig`

Occurrences: 2

Context: ...glipAttention from ..vit.configuration_vit import ViTConfig   logger = logging.get_logger(__name__)   class E...

[View in documentation](modular_eomt.py_docs.md)

### `__init__`

Occurrences: 14

Context: ...nfig     ```"""      model_type = "eomt"      def __init__(         self,         hidden_size=1024,         ...

[View in documentation](modular_eomt.py_docs.md)

### `_disable_attention_mask`

Occurrences: 2

Context: ...k_logits, class_logits      @staticmethod     def _disable_attention_mask(attn_mask, prob, num_query_tokens, encoder_start_...

[View in documentation](modular_eomt.py_docs.md)

### `_init_weights`

Occurrences: 1

Context: ...omtAttention,     }      @torch.no_grad()     def _init_weights(self, module: nn.Module) -> None:         std = s...

[View in documentation](modular_eomt.py_docs.md)

### `attention_dropout`

Occurrences: 4

Context: ...used in the decoder or segmentation head.         attention_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](modular_eomt.py_docs.md)

### `attention_mask`

Occurrences: 14

Context: ...elf,         hidden_states: torch.Tensor,         attention_mask: Optional[torch.Tensor] = None,     ) -> torch.Te...

[View in documentation](modular_eomt.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 1

Context: ...         del self.encoder_stride         del self.attention_probs_dropout_prob          self.mlp_ratio = mlp_ratio         self....

[View in documentation](modular_eomt.py_docs.md)

### `attn_mask`

Occurrences: 4

Context: ...    @staticmethod     def _disable_attention_mask(attn_mask, prob, num_query_tokens, encoder_start_tokens, de...

[View in documentation](modular_eomt.py_docs.md)

### `attn_mask_probs`

Occurrences: 3

Context: ...=self.weight_dict)          self.register_buffer("attn_mask_probs", torch.ones(config.num_blocks))          self.po...

[View in documentation](modular_eomt.py_docs.md)

### `auto_docstring`

Occurrences: 5

Context: ...rom ...utils import (     TransformersKwargs,     auto_docstring,     logging, ) from ...utils.generic import chec...

[View in documentation](modular_eomt.py_docs.md)

### `auxiliary_predictions`

Occurrences: 1

Context: ...   class_labels=class_labels,                     auxiliary_predictions=None,                 )                 loss += s...

[View in documentation](modular_eomt.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...d     models.     """      config: EomtConfig     base_model_prefix = "eomt"     main_input_name = "pixel_values"    ...

[View in documentation](modular_eomt.py_docs.md)

### `batch_size`

Occurrences: 8

Context: ...`torch.FloatTensor`):         A tensor of shape `(batch_size, num_queries, num_labels + 1)` representing the p...

[View in documentation](modular_eomt.py_docs.md)

### `check_model_inputs`

Occurrences: 2

Context: ...ring,     logging, ) from ...utils.generic import check_model_inputs from ..dinov2.modeling_dinov2 import (     Dinov2...

[View in documentation](modular_eomt.py_docs.md)

### `class_labels`

Occurrences: 6

Context: ...sk_labels: Optional[list[Tensor]] = None,         class_labels: Optional[list[Tensor]] = None,         patch_off...

[View in documentation](modular_eomt.py_docs.md)

### `class_logits`

Occurrences: 2

Context: ...= logits[:, : self.config.num_queries, :]         class_logits = self.class_predictor(query_tokens)          pre...

[View in documentation](modular_eomt.py_docs.md)

### `class_predictor`

Occurrences: 2

Context: ...lf.mask_head = EomtMaskHead(config)          self.class_predictor = nn.Linear(config.hidden_size, config.num_labels...

[View in documentation](modular_eomt.py_docs.md)

### `class_queries_logits`

Occurrences: 11

Context: ...puted loss, returned when labels are present.     class_queries_logits (`torch.FloatTensor`):         A tensor of shape ...

[View in documentation](modular_eomt.py_docs.md)

### `class_queries_logits_per_layer`

Occurrences: 4

Context: ...     """          masks_queries_logits_per_layer, class_queries_logits_per_layer = (), ()         attention_mask = None          i...

[View in documentation](modular_eomt.py_docs.md)

### `class_weight`

Occurrences: 5

Context: ... class in panoptic/instance segmentation.         class_weight (`float`, *optional*, defaults to 2.0):          ...

[View in documentation](modular_eomt.py_docs.md)

### `cls_token`

Occurrences: 3

Context: ...self.patch_size = config.patch_size          self.cls_token = nn.Parameter(torch.randn(1, 1, config.hidden_si...

[View in documentation](modular_eomt.py_docs.md)

### `cls_tokens`

Occurrences: 2

Context: ...ngs(pixel_values.to(dtype=target_dtype))          cls_tokens = self.cls_token.expand(batch_size, -1, -1)      ...

[View in documentation](modular_eomt.py_docs.md)

### `configuration_vit`

Occurrences: 1

Context: ...modeling_siglip import SiglipAttention from ..vit.configuration_vit import ViTConfig   logger = logging.get_logger(__...

[View in documentation](modular_eomt.py_docs.md)

### `custom_intro`

Occurrences: 2

Context: ...register_tokens   @dataclass @auto_docstring(     custom_intro="""     Class for outputs of [`EomtForUniversalSe...

[View in documentation](modular_eomt.py_docs.md)

### `dataclass`

Occurrences: 2

Context: ...MT model."""  import math from dataclasses import dataclass from typing import Optional  import torch import ...

[View in documentation](modular_eomt.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...ense. """PyTorch EoMT model."""  import math from dataclasses import dataclass from typing import Optional  imp...

[View in documentation](modular_eomt.py_docs.md)

### `dice_weight`

Occurrences: 5

Context: ...         Loss weight for mask prediction.         dice_weight (`float`, *optional*, defaults to 5.0):          ...

[View in documentation](modular_eomt.py_docs.md)

### `drop_path`

Occurrences: 2

Context: ... residual connection         hidden_states = self.drop_path(self_attention_output) + hidden_states          #...

[View in documentation](modular_eomt.py_docs.md)

### `drop_path_rate`

Occurrences: 4

Context: ...itial value for the LayerScale parameter.         drop_path_rate (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](modular_eomt.py_docs.md)

### `elementwise_affine`

Occurrences: 1

Context: ...:         super().__init__(num_channels, eps=eps, elementwise_affine=affine)      def forward(self, hidden_state: torc...

[View in documentation](modular_eomt.py_docs.md)

### `encoder_start_tokens`

Occurrences: 6

Context: ...attention_mask(attn_mask, prob, num_query_tokens, encoder_start_tokens, device):         if prob < 1:             # Gene...

[View in documentation](modular_eomt.py_docs.md)

### `encoder_stride`

Occurrences: 1

Context: ...     del self.pooler_output_size         del self.encoder_stride         del self.attention_probs_dropout_prob    ...

[View in documentation](modular_eomt.py_docs.md)

### `fan_in`

Occurrences: 3

Context: ...      if module.bias is not None:                 fan_in, _ = torch.nn.init._calculate_fan_in_and_fan_out(...

[View in documentation](modular_eomt.py_docs.md)

### `file_utils`

Occurrences: 1

Context: ...as init from ...activations import ACT2FN from ...file_utils import (     ModelOutput, ) from ...modeling_util...

[View in documentation](modular_eomt.py_docs.md)

### `forward`

Occurrences: 7

Context: ...ributeError("Not needed for Eomt Model")      def forward(self, pixel_values: torch.Tensor) -> torch.Tensor...

[View in documentation](modular_eomt.py_docs.md)

### `from`

Occurrences: 18

Context: ...e License. """PyTorch EoMT model."""  import math from dataclasses import dataclass from typing import O...

[View in documentation](modular_eomt.py_docs.md)

### `get_auxiliary_logits`

Occurrences: 1

Context: ... return self.embeddings.patch_embeddings      def get_auxiliary_logits(self):         raise AttributeError("Note needed ...

[View in documentation](modular_eomt.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ...g.num_blocks))          self.post_init()      def get_input_embeddings(self):         return self.embeddings.patch_embed...

[View in documentation](modular_eomt.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...iguration_vit import ViTConfig   logger = logging.get_logger(__name__)   class EomtConfig(ViTConfig):     r"""...

[View in documentation](modular_eomt.py_docs.md)

### `get_loss`

Occurrences: 1

Context: ...e,                 )                 loss += self.get_loss(loss_dict)          return EomtForUniversalSegmen...

[View in documentation](modular_eomt.py_docs.md)

### `get_loss_dict`

Occurrences: 1

Context: ...r             ):                 loss_dict = self.get_loss_dict(                     masks_queries_logits=masks_q...

[View in documentation](modular_eomt.py_docs.md)

### `grid_size`

Occurrences: 3

Context: ...hidden_size, config.num_labels + 1)          self.grid_size = (config.image_size // config.patch_size, config...

[View in documentation](modular_eomt.py_docs.md)

### `hidden_act`

Occurrences: 6

Context: ...hidden dimensionality to the hidden size.         hidden_act (`str` or `function`, *optional*, defaults to `"g...

[View in documentation](modular_eomt.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 5

Context: ...tion (function or string) in the encoder.         hidden_dropout_prob (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](modular_eomt.py_docs.md)

### `hidden_size`

Occurrences: 27

Context: ...Config`] for more information.      Args:         hidden_size (`int`, *optional*, defaults to 1024):           ...

[View in documentation](modular_eomt.py_docs.md)

### `hidden_state`

Occurrences: 8

Context: ...elementwise_affine=affine)      def forward(self, hidden_state: torch.Tensor) -> torch.Tensor:         hidden_st...

[View in documentation](modular_eomt.py_docs.md)

### `hidden_states`

Occurrences: 44

Context: ...states (final feature map) of the last layer.     hidden_states (`tuple(torch.FloatTensor)`, *optional*, returned...

[View in documentation](modular_eomt.py_docs.md)

### `hidden_states_norm`

Occurrences: 2

Context: ...ch.Tensor] = None,     ) -> torch.Tensor:         hidden_states_norm = self.norm1(hidden_states)         self_attentio...

[View in documentation](modular_eomt.py_docs.md)

### `image_size`

Occurrences: 6

Context: ...n used by the layer normalization layers.         image_size (`int`, *optional*, defaults to 640):            ...

[View in documentation](modular_eomt.py_docs.md)

### `importance_sample_ratio`

Occurrences: 4

Context: ...used in point sampling for mask training.         importance_sample_ratio (`float`, *optional*, defaults to 0.75):         ...

[View in documentation](modular_eomt.py_docs.md)

### `initialization`

Occurrences: 2

Context: ...s F from torch import Tensor, nn  from ... import initialization as init from ...activations import ACT2FN from .....

[View in documentation](modular_eomt.py_docs.md)

### `initializer_range`

Occurrences: 5

Context: ...ted layers in the embeddings and encoder.         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](modular_eomt.py_docs.md)

### `input_modalities`

Occurrences: 1

Context: ...= "eomt"     main_input_name = "pixel_values"     input_modalities = "image"     supports_gradient_checkpointing = F...

[View in documentation](modular_eomt.py_docs.md)

### `intermediate_size`

Occurrences: 1

Context: ...            **kwargs,         )          del self.intermediate_size         del self.qkv_bias         del self.pooler...

[View in documentation](modular_eomt.py_docs.md)

### `interpolate_pos_encoding`

Occurrences: 1

Context: ...ches).expand((1, -1)), persistent=False)      def interpolate_pos_encoding(self):         raise AttributeError("Not needed f...

[View in documentation](modular_eomt.py_docs.md)

### `interpolated_logits`

Occurrences: 6

Context: ...pe=torch.bool,                 )                  interpolated_logits = F.interpolate(masks_queries_logits, size=self.g...

[View in documentation](modular_eomt.py_docs.md)

### `kaiming_uniform_`

Occurrences: 1

Context: ...nn.Conv2d, nn.ConvTranspose2d)):             init.kaiming_uniform_(module.weight, a=math.sqrt(5))             if mod...

[View in documentation](modular_eomt.py_docs.md)

### `kernel_size`

Occurrences: 2

Context: ...v1 = nn.ConvTranspose2d(hidden_size, hidden_size, kernel_size=2, stride=2)         self.activation = ACT2FN[con...

[View in documentation](modular_eomt.py_docs.md)

### `labels`

Occurrences: 4

Context: ...ional*):         The computed loss, returned when labels are present.     class_queries_logits (`torch.Flo...

[View in documentation](modular_eomt.py_docs.md)

### `last_hidden_state`

Occurrences: 3

Context: ...ng the proposed masks for each         query.     last_hidden_state (`torch.FloatTensor` of shape `(batch_size, num_c...

[View in documentation](modular_eomt.py_docs.md)

### `layer_module`

Occurrences: 2

Context: ...= self.embeddings(pixel_values)          for idx, layer_module in enumerate(self.layers):             if idx == ...

[View in documentation](modular_eomt.py_docs.md)

### `layer_norm`

Occurrences: 1

Context: ...tate.permute(0, 2, 3, 1)         hidden_state = F.layer_norm(hidden_state, self.normalized_shape, self.weight,...

[View in documentation](modular_eomt.py_docs.md)

### `layer_norm_eps`

Occurrences: 5

Context: ...zer for initializing all weight matrices.         layer_norm_eps (`float`, *optional*, defaults to 1e-06):        ...

[View in documentation](modular_eomt.py_docs.md)

### `layer_output`

Occurrences: 8

Context: ...norm is also applied after self-attention         layer_output = self.norm2(hidden_states)         layer_output ...

[View in documentation](modular_eomt.py_docs.md)

### `layerscale_value`

Occurrences: 5

Context: ...            The number of input channels.         layerscale_value (`float`, *optional*, defaults to 1.0):          ...

[View in documentation](modular_eomt.py_docs.md)

### `loss_cross_entropy`

Occurrences: 1

Context: ...lf.weight_dict: dict[str, float] = {             "loss_cross_entropy": config.class_weight,             "loss_mask": c...

[View in documentation](modular_eomt.py_docs.md)

### `loss_dice`

Occurrences: 1

Context: ...    "loss_mask": config.mask_weight,             "loss_dice": config.dice_weight,         }          self.cri...

[View in documentation](modular_eomt.py_docs.md)

### `loss_dict`

Occurrences: 2

Context: ...s_logits_per_layer             ):                 loss_dict = self.get_loss_dict(                     masks_q...

[View in documentation](modular_eomt.py_docs.md)

### `loss_mask`

Occurrences: 1

Context: ...cross_entropy": config.class_weight,             "loss_mask": config.mask_weight,             "loss_dice": co...

[View in documentation](modular_eomt.py_docs.md)

### `main_input_name`

Occurrences: 1

Context: ...ig: EomtConfig     base_model_prefix = "eomt"     main_input_name = "pixel_values"     input_modalities = "image"  ...

[View in documentation](modular_eomt.py_docs.md)

### `mask_head`

Occurrences: 2

Context: ...scale_block = EomtScaleBlock(config)         self.mask_head = EomtMaskHead(config)          self.class_predic...

[View in documentation](modular_eomt.py_docs.md)

### `mask_labels`

Occurrences: 7

Context: ...      self,         pixel_values: Tensor,         mask_labels: Optional[list[Tensor]] = None,         class_lab...

[View in documentation](modular_eomt.py_docs.md)

### `mask_logits`

Occurrences: 2

Context: ...kens = self.upscale_block(prefix_tokens)          mask_logits = torch.einsum("bqc, bchw -> bqhw", query_tokens,...

[View in documentation](modular_eomt.py_docs.md)

### `mask_weight`

Occurrences: 5

Context: ...  Loss weight for classification targets.         mask_weight (`float`, *optional*, defaults to 5.0):          ...

[View in documentation](modular_eomt.py_docs.md)

### `masked_fill`

Occurrences: 1

Context: ...          attention_mask = attention_mask.float().masked_fill(~attention_mask, -1e9)              hidden_states...

[View in documentation](modular_eomt.py_docs.md)

### `masks_queries_logits`

Occurrences: 12

Context: ...needed because we incorporate the null class.     masks_queries_logits (`torch.FloatTensor`):         A tensor of shape ...

[View in documentation](modular_eomt.py_docs.md)

### `masks_queries_logits_per_layer`

Occurrences: 4

Context: ...s for semantic segmentation.         """          masks_queries_logits_per_layer, class_queries_logits_per_layer = (), ()         ...

[View in documentation](modular_eomt.py_docs.md)

### `math`

Occurrences: 3

Context: ...er the License. """PyTorch EoMT model."""  import math from dataclasses import dataclass from typing imp...

[View in documentation](modular_eomt.py_docs.md)

### `mlp_ratio`

Occurrences: 4

Context: ... attention heads in each attention layer.         mlp_ratio (`int`, *optional*, defaults to 4):             R...

[View in documentation](modular_eomt.py_docs.md)

### `model_type`

Occurrences: 1

Context: ...fig     >>> config = model.config     ```"""      model_type = "eomt"      def __init__(         self,        ...

[View in documentation](modular_eomt.py_docs.md)

### `modeling_siglip`

Occurrences: 1

Context: ...versalSegmentation, Mask2FormerLoss from ..siglip.modeling_siglip import SiglipAttention from ..vit.configuration_v...

[View in documentation](modular_eomt.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ......file_utils import (     ModelOutput, ) from ...modeling_utils import PreTrainedModel from ...processing_utils i...

[View in documentation](modular_eomt.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...   "attentions": EomtAttention,     }      @torch.no_grad()     def _init_weights(self, module: nn.Module) ...

[View in documentation](modular_eomt.py_docs.md)

### `no_object_weight`

Occurrences: 4

Context: ...ure blocks or stages in the architecture.         no_object_weight (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](modular_eomt.py_docs.md)

### `norm_hidden_states`

Occurrences: 2

Context: ...ig.num_blocks] > 0             ):                 norm_hidden_states = self.layernorm(hidden_states)                 m...

[View in documentation](modular_eomt.py_docs.md)

### `normalized_shape`

Occurrences: 1

Context: ...   hidden_state = F.layer_norm(hidden_state, self.normalized_shape, self.weight, self.bias, self.eps)         hidden...

[View in documentation](modular_eomt.py_docs.md)

### `num_attention_heads`

Occurrences: 5

Context: ...hidden layers in the Transformer encoder.         num_attention_heads (`int`, *optional*, defaults to 16):             ...

[View in documentation](modular_eomt.py_docs.md)

### `num_blocks`

Occurrences: 11

Context: ...se the SwiGLU feedforward neural network.         num_blocks (`int`, *optional*, defaults to 4):             N...

[View in documentation](modular_eomt.py_docs.md)

### `num_channels`

Occurrences: 7

Context: ...     The size (resolution) of each patch.         num_channels (`int`, *optional*, defaults to 3):             T...

[View in documentation](modular_eomt.py_docs.md)

### `num_heads`

Occurrences: 1

Context: ...sor)` (one for each layer) of shape `(batch_size, num_heads, sequence_length,         sequence_length)`. Self...

[View in documentation](modular_eomt.py_docs.md)

### `num_hidden_layers`

Occurrences: 11

Context: ...nsionality of the hidden representations.         num_hidden_layers (`int`, *optional*, defaults to 24):             ...

[View in documentation](modular_eomt.py_docs.md)

### `num_labels`

Occurrences: 4

Context: ...     A tensor of shape `(batch_size, num_queries, num_labels + 1)` representing the proposed classes for each ...

[View in documentation](modular_eomt.py_docs.md)

### `num_patches`

Occurrences: 4

Context: ..._embeddings = EomtPatchEmbeddings(config)         num_patches = self.patch_embeddings.num_patches         self....

[View in documentation](modular_eomt.py_docs.md)

### `num_prefix_tokens`

Occurrences: 3

Context: ....Dropout(config.hidden_dropout_prob)         self.num_prefix_tokens = 1 + config.num_register_tokens  # 1 for [CLS]  ...

[View in documentation](modular_eomt.py_docs.md)

### `num_queries`

Occurrences: 10

Context: ...mple based on importance during training.         num_queries (`int`, *optional*, defaults to 200):            ...

[View in documentation](modular_eomt.py_docs.md)

### `num_query_tokens`

Occurrences: 8

Context: ...     def _disable_attention_mask(attn_mask, prob, num_query_tokens, encoder_start_tokens, device):         if prob <...

[View in documentation](modular_eomt.py_docs.md)

### `num_register_tokens`

Occurrences: 6

Context: ...ber of object queries in the Transformer.         num_register_tokens (`int`, *optional*, defaults to 4):             N...

[View in documentation](modular_eomt.py_docs.md)

### `num_upscale_blocks`

Occurrences: 5

Context: ...th rate (drop path) used during training.         num_upscale_blocks (`int`, *optional*, defaults to 2):             N...

[View in documentation](modular_eomt.py_docs.md)

### `output_attentions`

Occurrences: 2

Context: ...(torch.FloatTensor))`, *optional*, returned when `output_attentions=True` is passed or when `config.output_attentions...

[View in documentation](modular_eomt.py_docs.md)

### `output_hidden_states`

Occurrences: 2

Context: ...e(torch.FloatTensor)`, *optional*, returned when `output_hidden_states=True` is passed or when `config.output_hidden_sta...

[View in documentation](modular_eomt.py_docs.md)

### `oversample_ratio`

Occurrences: 4

Context: ...or mask loss computation during training.         oversample_ratio (`float`, *optional*, defaults to 3.0):          ...

[View in documentation](modular_eomt.py_docs.md)

### `padding_idx`

Occurrences: 2

Context: ...call, so it looses the flag             if module.padding_idx is not None and not getattr(module.weight, "_is_h...

[View in documentation](modular_eomt.py_docs.md)

### `patch_embeddings`

Occurrences: 5

Context: ...gister_tokens, config.hidden_size))          self.patch_embeddings = EomtPatchEmbeddings(config)         num_patches...

[View in documentation](modular_eomt.py_docs.md)

### `patch_offsets`

Occurrences: 6

Context: ... Attentions weights from transformer decoder.     patch_offsets (`list[torch.Tensor]`, *optional*):         list ...

[View in documentation](modular_eomt.py_docs.md)

### `patch_size`

Occurrences: 8

Context: ...he size (resolution) of each input image.         patch_size (`int`, *optional*, defaults to 16):             ...

[View in documentation](modular_eomt.py_docs.md)

### `pixel_values`

Occurrences: 8

Context: ...ot needed for Eomt Model")      def forward(self, pixel_values: torch.Tensor) -> torch.Tensor:         batch_siz...

[View in documentation](modular_eomt.py_docs.md)

### `pooler_act`

Occurrences: 1

Context: ...e_size         del self.qkv_bias         del self.pooler_act         del self.pooler_output_size         del s...

[View in documentation](modular_eomt.py_docs.md)

### `pooler_output_size`

Occurrences: 1

Context: ...bias         del self.pooler_act         del self.pooler_output_size         del self.encoder_stride         del self....

[View in documentation](modular_eomt.py_docs.md)

### `position_embeddings`

Occurrences: 2

Context: ...g.num_register_tokens  # 1 for [CLS]         self.position_embeddings = nn.Embedding(num_patches, config.hidden_size)  ...

[View in documentation](modular_eomt.py_docs.md)

### `position_ids`

Occurrences: 2

Context: ...config.hidden_size)         self.register_buffer("position_ids", torch.arange(num_patches).expand((1, -1)), pers...

[View in documentation](modular_eomt.py_docs.md)

### `post_init`

Occurrences: 1

Context: ...bs", torch.ones(config.num_blocks))          self.post_init()      def get_input_embeddings(self):         re...

[View in documentation](modular_eomt.py_docs.md)

### `post_process_instance_segmentation`

Occurrences: 1

Context: ...antic_segmentation`] or     [`~EomtImageProcessor.post_process_instance_segmentation`] or     [`~EomtImageProcessor.post_process_panop...

[View in documentation](modular_eomt.py_docs.md)

### `post_process_panoptic_segmentation`

Occurrences: 1

Context: ...tance_segmentation`] or     [`~EomtImageProcessor.post_process_panoptic_segmentation`] to compute final segmentation maps. Please, see...

[View in documentation](modular_eomt.py_docs.md)

### `post_process_semantic_segmentation`

Occurrences: 1

Context: ...t can be directly passed to [`~EomtImageProcessor.post_process_semantic_segmentation`] or     [`~EomtImageProcessor.post_process_insta...

[View in documentation](modular_eomt.py_docs.md)

### `predict`

Occurrences: 3

Context: ...buteError("Note needed for Eomt Model.")      def predict(self, logits: torch.Tensor):         query_tokens...

[View in documentation](modular_eomt.py_docs.md)

### `prefix_tokens`

Occurrences: 9

Context: ...its = self.class_predictor(query_tokens)          prefix_tokens = logits[:, self.config.num_queries + self.embedd...

[View in documentation](modular_eomt.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ... ...modeling_utils import PreTrainedModel from ...processing_utils import Unpack from ...utils import (     Transfor...

[View in documentation](modular_eomt.py_docs.md)

### `qkv_bias`

Occurrences: 1

Context: ...      del self.intermediate_size         del self.qkv_bias         del self.pooler_act         del self.pool...

[View in documentation](modular_eomt.py_docs.md)

### `query_tokens`

Occurrences: 5

Context: ... def predict(self, logits: torch.Tensor):         query_tokens = logits[:, : self.config.num_queries, :]        ...

[View in documentation](modular_eomt.py_docs.md)

### `random_queries`

Occurrences: 2

Context: ...queries to disable based on the probs             random_queries = torch.rand(attn_mask.shape[0], num_query_tokens...

[View in documentation](modular_eomt.py_docs.md)

### `register_buffer`

Occurrences: 2

Context: ...ing(num_patches, config.hidden_size)         self.register_buffer("position_ids", torch.arange(num_patches).expand(...

[View in documentation](modular_eomt.py_docs.md)

### `register_tokens`

Occurrences: 5

Context: ...rch.randn(1, 1, config.hidden_size))         self.register_tokens = nn.Parameter(torch.zeros(1, config.num_register...

[View in documentation](modular_eomt.py_docs.md)

### `self_attention_output`

Occurrences: 4

Context: ...n_states_norm = self.norm1(hidden_states)         self_attention_output, _ = self.attention(hidden_states_norm, attention...

[View in documentation](modular_eomt.py_docs.md)

### `sequence_length`

Occurrences: 3

Context: ...put of each stage) of         shape `(batch_size, sequence_length, hidden_size)`. Hidden-states all layers of the m...

[View in documentation](modular_eomt.py_docs.md)

### `sequence_output`

Occurrences: 3

Context: ...er_module(hidden_states, attention_mask)          sequence_output = self.layernorm(hidden_states)          masks_qu...

[View in documentation](modular_eomt.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ..."pixel_values"     input_modalities = "image"     supports_gradient_checkpointing = False     _no_split_modules = ["EomtLayer"]    ...

[View in documentation](modular_eomt.py_docs.md)

### `target_dtype`

Occurrences: 2

Context: ... batch_size, _, _, _ = pixel_values.shape         target_dtype = self.patch_embeddings.projection.weight.dtype  ...

[View in documentation](modular_eomt.py_docs.md)

### `torch`

Occurrences: 48

Context: ...ort dataclass from typing import Optional  import torch import torch.nn.functional as F from torch import...

[View in documentation](modular_eomt.py_docs.md)

### `torch.nn.functional`

Occurrences: 1

Context: ... from typing import Optional  import torch import torch.nn.functional as F from torch import Tensor, nn  from ... impor...

[View in documentation](modular_eomt.py_docs.md)

### `train_num_points`

Occurrences: 4

Context: ... Loss weight for the dice loss component.         train_num_points (`int`, *optional*, defaults to 12544):          ...

[View in documentation](modular_eomt.py_docs.md)

### `transformer`

Occurrences: 2

Context: ... Number of learnable register tokens added to the transformer input.      Example:      ```python     >>> from ...

[View in documentation](modular_eomt.py_docs.md)

### `transformers`

Occurrences: 1

Context: ... input.      Example:      ```python     >>> from transformers import EomtConfig, EomtForUniversalSegmentation  ...

[View in documentation](modular_eomt.py_docs.md)

### `trunc_normal_`

Occurrences: 1

Context: ...nstance(module, EomtEmbeddings):             init.trunc_normal_(module.cls_token, mean=0.0, std=std)             ...

[View in documentation](modular_eomt.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         lay...

[View in documentation](modular_eomt.py_docs.md)

### `typing`

Occurrences: 1

Context: ...mport math from dataclasses import dataclass from typing import Optional  import torch import torch.nn.fun...

[View in documentation](modular_eomt.py_docs.md)

### `upscale_block`

Occurrences: 2

Context: ...n range(config.num_hidden_layers)])          self.upscale_block = EomtScaleBlock(config)         self.mask_head =...

[View in documentation](modular_eomt.py_docs.md)

### `use_swiglu_ffn`

Occurrences: 4

Context: ...ility applied after attention projection.         use_swiglu_ffn (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](modular_eomt.py_docs.md)

### `weight_dict`

Occurrences: 3

Context: ...fig.image_size // config.patch_size)         self.weight_dict: dict[str, float] = {             "loss_cross_ent...

[View in documentation](modular_eomt.py_docs.md)

