# Keywords: modeling_yolos.py

**File**: `src/transformers/models/yolos/modeling_yolos.py`
**Keywords extracted**: 194

---

## Keyword Index

### `ACT2FN`

Occurrences: 2

Context: ... from torch import nn  from ...activations import ACT2FN from ...modeling_layers import GradientCheckpoint...

[View in documentation](modeling_yolos.py_docs.md)

### `ALL_ATTENTION_FUNCTIONS`

Occurrences: 2

Context: ...elOutputWithPooling from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import ...

[View in documentation](modeling_yolos.py_docs.md)

### `AutoImageProcessor`

Occurrences: 2

Context: ...   ```python         >>> from transformers import AutoImageProcessor, AutoModelForObjectDetection         >>> import t...

[View in documentation](modeling_yolos.py_docs.md)

### `AutoModelForObjectDetection`

Occurrences: 2

Context: ... >>> from transformers import AutoImageProcessor, AutoModelForObjectDetection         >>> import torch         >>> from PIL imp...

[View in documentation](modeling_yolos.py_docs.md)

### `BaseModelOutput`

Occurrences: 4

Context: ...heckpointingLayer from ...modeling_outputs import BaseModelOutput, BaseModelOutputWithPooling from ...modeling_util...

[View in documentation](modeling_yolos.py_docs.md)

### `BaseModelOutputWithPooling`

Occurrences: 4

Context: ... from ...modeling_outputs import BaseModelOutput, BaseModelOutputWithPooling from ...modeling_utils import ALL_ATTENTION_FUNCT...

[View in documentation](modeling_yolos.py_docs.md)

### `Callable`

Occurrences: 2

Context: ...mport collections.abc from collections.abc import Callable from dataclasses import dataclass from typing imp...

[View in documentation](modeling_yolos.py_docs.md)

### `FloatTensor`

Occurrences: 12

Context: ...ionOutput(ModelOutput):     r"""     loss (`torch.FloatTensor` of shape `(1,)`, *optional*, returned when `labe...

[View in documentation](modeling_yolos.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ...ions import ACT2FN from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutput, ...

[View in documentation](modeling_yolos.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...azhong University of Science & Technology and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modeling_yolos.py_docs.md)

### `Image`

Occurrences: 2

Context: ...     >>> import torch         >>> from PIL import Image         >>> import requests          >>> url = "h...

[View in documentation](modeling_yolos.py_docs.md)

### `InterpolateInitialPositionEmbeddings`

Occurrences: 2

Context: ...hidden_dropout_prob)         self.interpolation = InterpolateInitialPositionEmbeddings(config)         self.config = config      def for...

[View in documentation](modeling_yolos.py_docs.md)

### `InterpolateMidPositionEmbeddings`

Occurrences: 2

Context: ...d), dim=1)         return scale_pos_embed   class InterpolateMidPositionEmbeddings(nn.Module):     def __init__(self, config) -> Non...

[View in documentation](modeling_yolos.py_docs.md)

### `LayerNorm`

Occurrences: 3

Context: ...Output(config)         self.layernorm_before = nn.LayerNorm(config.hidden_size, eps=config.layer_norm_eps)   ...

[View in documentation](modeling_yolos.py_docs.md)

### `LongTensor`

Occurrences: 1

Context: ...). The class labels themselves should be a `torch.LongTensor` of len `(number of bounding             boxes in...

[View in documentation](modeling_yolos.py_docs.md)

### `ModelOutput`

Occurrences: 2

Context: ...ocessing_utils import Unpack from ...utils import ModelOutput, TransformersKwargs, auto_docstring, logging from...

[View in documentation](modeling_yolos.py_docs.md)

### `ModuleList`

Occurrences: 2

Context: ...     self.config = config         self.layer = nn.ModuleList([YolosLayer(config) for _ in range(config.num_hid...

[View in documentation](modeling_yolos.py_docs.md)

### `Optional`

Occurrences: 14

Context: ...m dataclasses import dataclass from typing import Optional  import torch from torch import nn  from ...activ...

[View in documentation](modeling_yolos.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ......modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...ut...

[View in documentation](modeling_yolos.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch YOLOS model."""  import collections.abc from coll...

[View in documentation](modeling_yolos.py_docs.md)

### `TransformersKwargs`

Occurrences: 4

Context: ...s import Unpack from ...utils import ModelOutput, TransformersKwargs, auto_docstring, logging from ...utils.generic im...

[View in documentation](modeling_yolos.py_docs.md)

### `Unpack`

Occurrences: 4

Context: ..., PreTrainedModel from ...processing_utils import Unpack from ...utils import ModelOutput, TransformersKwa...

[View in documentation](modeling_yolos.py_docs.md)

### `ValueError`

Occurrences: 3

Context: ..._channels != self.num_channels:             raise ValueError(                 "Make sure that the channel dime...

[View in documentation](modeling_yolos.py_docs.md)

### `YolosAttention`

Occurrences: 2

Context: ...t.modeling_vit.ViTAttention with ViT->Yolos class YolosAttention(nn.Module):     def __init__(self, config: YolosC...

[View in documentation](modeling_yolos.py_docs.md)

### `YolosConfig`

Occurrences: 13

Context: ...eck_model_inputs from .configuration_yolos import YolosConfig   logger = logging.get_logger(__name__)   @datacl...

[View in documentation](modeling_yolos.py_docs.md)

### `YolosEmbeddings`

Occurrences: 2

Context: ...Optional[tuple[torch.FloatTensor]] = None   class YolosEmbeddings(nn.Module):     """     Construct the CLS token, ...

[View in documentation](modeling_yolos.py_docs.md)

### `YolosEncoder`

Occurrences: 2

Context: ...dden_states)          return layer_output   class YolosEncoder(nn.Module):     def __init__(self, config: YolosC...

[View in documentation](modeling_yolos.py_docs.md)

### `YolosForObjectDetection`

Occurrences: 3

Context: ...string(     custom_intro="""     Output type of [`YolosForObjectDetection`].     """ ) class YolosObjectDetectionOutput(Mod...

[View in documentation](modeling_yolos.py_docs.md)

### `YolosImageProcessor`

Occurrences: 1

Context: ...garding         possible padding). You can use [`~YolosImageProcessor.post_process`] to retrieve the unnormalized bound...

[View in documentation](modeling_yolos.py_docs.md)

### `YolosIntermediate`

Occurrences: 2

Context: ...odeling_vit.ViTIntermediate with ViT->Yolos class YolosIntermediate(nn.Module):     def __init__(self, config: YolosC...

[View in documentation](modeling_yolos.py_docs.md)

### `YolosLayer`

Occurrences: 4

Context: ...    """     The residual connection is defined in YolosLayer instead of here (as is the case with other models...

[View in documentation](modeling_yolos.py_docs.md)

### `YolosMLPPredictionHead`

Occurrences: 3

Context: ...detr.DetrMLPPredictionHead with Detr->Yolos class YolosMLPPredictionHead(nn.Module):     """     Very simple multi-layer p...

[View in documentation](modeling_yolos.py_docs.md)

### `YolosModel`

Occurrences: 3

Context: ...YolosSelfAttention,     }   @auto_docstring class YolosModel(YolosPreTrainedModel):     def __init__(self, con...

[View in documentation](modeling_yolos.py_docs.md)

### `YolosObjectDetectionOutput`

Occurrences: 3

Context: ...e of [`YolosForObjectDetection`].     """ ) class YolosObjectDetectionOutput(ModelOutput):     r"""     loss (`torch.FloatTens...

[View in documentation](modeling_yolos.py_docs.md)

### `YolosOutput`

Occurrences: 2

Context: ....vit.modeling_vit.ViTOutput with ViT->Yolos class YolosOutput(nn.Module):     def __init__(self, config: YolosC...

[View in documentation](modeling_yolos.py_docs.md)

### `YolosPatchEmbeddings`

Occurrences: 3

Context: ...fig.hidden_size))         self.patch_embeddings = YolosPatchEmbeddings(config)         num_patches = self.patch_embeddin...

[View in documentation](modeling_yolos.py_docs.md)

### `YolosPooler`

Occurrences: 2

Context: ... eps=config.layer_norm_eps)         self.pooler = YolosPooler(config) if add_pooling_layer else None          #...

[View in documentation](modeling_yolos.py_docs.md)

### `YolosPreTrainedModel`

Occurrences: 4

Context: ...dden_state=hidden_states)   @auto_docstring class YolosPreTrainedModel(PreTrainedModel):     config: YolosConfig     bas...

[View in documentation](modeling_yolos.py_docs.md)

### `YolosSelfAttention`

Occurrences: 3

Context: ...deling_vit.ViTSelfAttention with ViT->Yolos class YolosSelfAttention(nn.Module):     def __init__(self, config: YolosC...

[View in documentation](modeling_yolos.py_docs.md)

### `YolosSelfOutput`

Occurrences: 2

Context: ....modeling_vit.ViTSelfOutput with ViT->Yolos class YolosSelfOutput(nn.Module):     """     The residual connection i...

[View in documentation](modeling_yolos.py_docs.md)

### `__init__`

Occurrences: 30

Context: ... position and patch embeddings.      """      def __init__(self, config: YolosConfig) -> None:         super...

[View in documentation](modeling_yolos.py_docs.md)

### `_set_aux_loss`

Occurrences: 1

Context: ...kresearch/detr/blob/master/models/detr.py     def _set_aux_loss(self, outputs_class, outputs_coord):         retu...

[View in documentation](modeling_yolos.py_docs.md)

### `add_pooling_layer`

Occurrences: 4

Context: ...del):     def __init__(self, config: YolosConfig, add_pooling_layer: bool = True):         r"""         add_pooling_l...

[View in documentation](modeling_yolos.py_docs.md)

### `align_corners`

Occurrences: 2

Context: ...w_patch_height, new_patch_width), mode="bicubic", align_corners=False         )         patch_pos_embed = patch_p...

[View in documentation](modeling_yolos.py_docs.md)

### `all_head_size`

Occurrences: 5

Context: ...n_size / config.num_attention_heads)         self.all_head_size = self.num_attention_heads * self.attention_head_...

[View in documentation](modeling_yolos.py_docs.md)

### `attention_head_size`

Occurrences: 4

Context: ...n_heads = config.num_attention_heads         self.attention_head_size = int(config.hidden_size / config.num_attention_h...

[View in documentation](modeling_yolos.py_docs.md)

### `attention_interface`

Occurrences: 3

Context: ...states).view(*new_shape).transpose(1, 2)          attention_interface: Callable = eager_attention_forward         if se...

[View in documentation](modeling_yolos.py_docs.md)

### `attention_mask`

Occurrences: 5

Context: ...  key: torch.Tensor,     value: torch.Tensor,     attention_mask: Optional[torch.Tensor],     scaling: Optional[fl...

[View in documentation](modeling_yolos.py_docs.md)

### `attention_output`

Occurrences: 2

Context: ...rm = self.layernorm_before(hidden_states)         attention_output = self.attention(hidden_states_norm)          # f...

[View in documentation](modeling_yolos.py_docs.md)

### `attention_probs`

Occurrences: 2

Context: ...fig._attn_implementation]          context_layer, attention_probs = attention_interface(             self,         ...

[View in documentation](modeling_yolos.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 1

Context: ...tion_head_size         self.dropout_prob = config.attention_probs_dropout_prob         self.scaling = self.attention_head_size**...

[View in documentation](modeling_yolos.py_docs.md)

### `attn_output`

Occurrences: 4

Context: ...eights, p=dropout, training=module.training)      attn_output = torch.matmul(attn_weights, value)     attn_outp...

[View in documentation](modeling_yolos.py_docs.md)

### `attn_weights`

Occurrences: 9

Context: ...y" and "key" to get the raw attention scores.     attn_weights = torch.matmul(query, key.transpose(2, 3)) * scal...

[View in documentation](modeling_yolos.py_docs.md)

### `auto_docstring`

Occurrences: 7

Context: ... ...utils import ModelOutput, TransformersKwargs, auto_docstring, logging from ...utils.generic import can_return_...

[View in documentation](modeling_yolos.py_docs.md)

### `auxiliary_loss`

Occurrences: 2

Context: ...when auxiliary losses are activated (i.e. `config.auxiliary_loss` is set to `True`)         and labels are provide...

[View in documentation](modeling_yolos.py_docs.md)

### `auxiliary_outputs`

Occurrences: 6

Context: ...ieve the unnormalized bounding         boxes.     auxiliary_outputs (`list[Dict]`, *optional*):         Optional, onl...

[View in documentation](modeling_yolos.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...del(PreTrainedModel):     config: YolosConfig     base_model_prefix = "vit"     main_input_name = "pixel_values"     ...

[View in documentation](modeling_yolos.py_docs.md)

### `batch_size`

Occurrences: 18

Context: ...gging.     logits (`torch.FloatTensor` of shape `(batch_size, num_queries, num_classes + 1)`):         Classif...

[View in documentation](modeling_yolos.py_docs.md)

### `bbox_predictor`

Occurrences: 3

Context: ...m_labels + 1, num_layers=3         )         self.bbox_predictor = YolosMLPPredictionHead(             input_dim=c...

[View in documentation](modeling_yolos.py_docs.md)

### `can_return_tuple`

Occurrences: 2

Context: ...o_docstring, logging from ...utils.generic import can_return_tuple, check_model_inputs from .configuration_yolos imp...

[View in documentation](modeling_yolos.py_docs.md)

### `center_x`

Occurrences: 1

Context: ...oxes coordinates for all queries, represented as (center_x, center_y, width, height). These         values a...

[View in documentation](modeling_yolos.py_docs.md)

### `center_y`

Occurrences: 1

Context: ...inates for all queries, represented as (center_x, center_y, width, height). These         values are normali...

[View in documentation](modeling_yolos.py_docs.md)

### `check_model_inputs`

Occurrences: 2

Context: ...ng from ...utils.generic import can_return_tuple, check_model_inputs from .configuration_yolos import YolosConfig   lo...

[View in documentation](modeling_yolos.py_docs.md)

### `chunk_size_feed_forward`

Occurrences: 2

Context: ...sConfig):         super().__init__()         self.chunk_size_feed_forward = config.chunk_size_feed_forward         self.seq...

[View in documentation](modeling_yolos.py_docs.md)

### `class_labels`

Occurrences: 1

Context: ...ning at least the             following 2 keys: `'class_labels'` and `'boxes'` (the class labels and bounding bo...

[View in documentation](modeling_yolos.py_docs.md)

### `class_labels_classifier`

Occurrences: 3

Context: ...We add one for the "no object" class         self.class_labels_classifier = YolosMLPPredictionHead(             input_dim=c...

[View in documentation](modeling_yolos.py_docs.md)

### `cls_pos_embed`

Occurrences: 8

Context: ...d, img_size=(800, 1344)) -> torch.Tensor:         cls_pos_embed = pos_embed[:, 0, :]         cls_pos_embed = cls_...

[View in documentation](modeling_yolos.py_docs.md)

### `cls_token`

Occurrences: 2

Context: ...-> None:         super().__init__()          self.cls_token = nn.Parameter(torch.zeros(1, 1, config.hidden_si...

[View in documentation](modeling_yolos.py_docs.md)

### `cls_tokens`

Occurrences: 2

Context: ...ction tokens to the embedded patch tokens         cls_tokens = self.cls_token.expand(batch_size, -1, -1)      ...

[View in documentation](modeling_yolos.py_docs.md)

### `collections.abc`

Occurrences: 4

Context: ...r the License. """PyTorch YOLOS model."""  import collections.abc from collections.abc import Callable from datacla...

[View in documentation](modeling_yolos.py_docs.md)

### `configuration_yolos`

Occurrences: 1

Context: ...import can_return_tuple, check_model_inputs from .configuration_yolos import YolosConfig   logger = logging.get_logger(...

[View in documentation](modeling_yolos.py_docs.md)

### `context_layer`

Occurrences: 5

Context: ...CTIONS[self.config._attn_implementation]          context_layer, attention_probs = attention_interface(          ...

[View in documentation](modeling_yolos.py_docs.md)

### `custom_intro`

Occurrences: 2

Context: ...ogger(__name__)   @dataclass @auto_docstring(     custom_intro="""     Output type of [`YolosForObjectDetection`...

[View in documentation](modeling_yolos.py_docs.md)

### `dataclass`

Occurrences: 2

Context: ...tions.abc import Callable from dataclasses import dataclass from typing import Optional  import torch from to...

[View in documentation](modeling_yolos.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...ons.abc from collections.abc import Callable from dataclasses import dataclass from typing import Optional  imp...

[View in documentation](modeling_yolos.py_docs.md)

### `det_pos_embed`

Occurrences: 4

Context: ...   cls_pos_embed = cls_pos_embed[:, None]         det_pos_embed = pos_embed[:, -self.config.num_detection_tokens ...

[View in documentation](modeling_yolos.py_docs.md)

### `detection_tokens`

Occurrences: 4

Context: ...rch.zeros(1, 1, config.hidden_size))         self.detection_tokens = nn.Parameter(torch.zeros(1, config.num_detectio...

[View in documentation](modeling_yolos.py_docs.md)

### `dropout_prob`

Occurrences: 2

Context: ...ion_heads * self.attention_head_size         self.dropout_prob = config.attention_probs_dropout_prob         sel...

[View in documentation](modeling_yolos.py_docs.md)

### `eager_attention_forward`

Occurrences: 3

Context: ...opied from transformers.models.bert.modeling_bert.eager_attention_forward def eager_attention_forward(     module: nn.Modul...

[View in documentation](modeling_yolos.py_docs.md)

### `embedding_output`

Occurrences: 2

Context: ...rror("You have to specify pixel_values")          embedding_output = self.embeddings(pixel_values)          height, ...

[View in documentation](modeling_yolos.py_docs.md)

### `embedding_size`

Occurrences: 1

Context: ...num_attention_heads != 0 and not hasattr(config, "embedding_size"):             raise ValueError(                 ...

[View in documentation](modeling_yolos.py_docs.md)

### `encoder_outputs`

Occurrences: 2

Context: ...  height, width = pixel_values.shape[-2:]         encoder_outputs: BaseModelOutput = self.encoder(embedding_output,...

[View in documentation](modeling_yolos.py_docs.md)

### `first_token_tensor`

Occurrences: 2

Context: ...rresponding         # to the first token.         first_token_tensor = hidden_states[:, 0]         pooled_output = sel...

[View in documentation](modeling_yolos.py_docs.md)

### `forward`

Occurrences: 15

Context: ...ngs(config)         self.config = config      def forward(self, pixel_values: torch.Tensor) -> torch.Tensor...

[View in documentation](modeling_yolos.py_docs.md)

### `from`

Occurrences: 24

Context: ...""PyTorch YOLOS model."""  import collections.abc from collections.abc import Callable from dataclasses ...

[View in documentation](modeling_yolos.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...         >>> image_processor = AutoImageProcessor.from_pretrained("hustvl/yolos-tiny")         >>> model = AutoMode...

[View in documentation](modeling_yolos.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ...inal processing         self.post_init()      def get_input_embeddings(self) -> YolosPatchEmbeddings:         return sel...

[View in documentation](modeling_yolos.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...ation_yolos import YolosConfig   logger = logging.get_logger(__name__)   @dataclass @auto_docstring(     custo...

[View in documentation](modeling_yolos.py_docs.md)

### `gradient_checkpointing`

Occurrences: 1

Context: ...in range(config.num_hidden_layers)])         self.gradient_checkpointing = False          seq_length = (             1 + (...

[View in documentation](modeling_yolos.py_docs.md)

### `hidden_act`

Occurrences: 3

Context: ...g.intermediate_size)         if isinstance(config.hidden_act, str):             self.intermediate_act_fn = ACT...

[View in documentation](modeling_yolos.py_docs.md)

### `hidden_dim`

Occurrences: 4

Context: ...tr.py      """      def __init__(self, input_dim, hidden_dim, output_dim, num_layers):         super().__init_...

[View in documentation](modeling_yolos.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 3

Context: ...      )          self.dropout = nn.Dropout(config.hidden_dropout_prob)         self.interpolation = InterpolateInitialP...

[View in documentation](modeling_yolos.py_docs.md)

### `hidden_size`

Occurrences: 33

Context: ...atTensor` of shape `(batch_size, sequence_length, hidden_size)`, *optional*):         Sequence of hidden-states...

[View in documentation](modeling_yolos.py_docs.md)

### `hidden_states`

Occurrences: 48

Context: ...den_state: Optional[torch.FloatTensor] = None     hidden_states: Optional[tuple[torch.FloatTensor]] = None     at...

[View in documentation](modeling_yolos.py_docs.md)

### `hidden_states_norm`

Occurrences: 2

Context: ...en_states: torch.Tensor) -> torch.Tensor:         hidden_states_norm = self.layernorm_before(hidden_states)         at...

[View in documentation](modeling_yolos.py_docs.md)

### `https`

Occurrences: 2

Context: ... a bounding box w.r.t. an image.      Copied from https://github.com/facebookresearch/detr/blob/master/mo...

[View in documentation](modeling_yolos.py_docs.md)

### `image_processor`

Occurrences: 3

Context: ...(requests.get(url, stream=True).raw)          >>> image_processor = AutoImageProcessor.from_pretrained("hustvl/yolo...

[View in documentation](modeling_yolos.py_docs.md)

### `image_size`

Occurrences: 17

Context: ...h_height, patch_width = (             self.config.image_size[0] // self.config.patch_size,             self.co...

[View in documentation](modeling_yolos.py_docs.md)

### `img_size`

Occurrences: 4

Context: ...config = config      def forward(self, pos_embed, img_size=(800, 1344)) -> torch.Tensor:         cls_pos_emb...

[View in documentation](modeling_yolos.py_docs.md)

### `input_dim`

Occurrences: 4

Context: ...r/models/detr.py      """      def __init__(self, input_dim, hidden_dim, output_dim, num_layers):         sup...

[View in documentation](modeling_yolos.py_docs.md)

### `input_modalities`

Occurrences: 1

Context: ... = "vit"     main_input_name = "pixel_values"     input_modalities = "image"     supports_gradient_checkpointing = T...

[View in documentation](modeling_yolos.py_docs.md)

### `input_tensor`

Occurrences: 3

Context: ...   def forward(self, hidden_states: torch.Tensor, input_tensor: torch.Tensor) -> torch.Tensor:         hidden_st...

[View in documentation](modeling_yolos.py_docs.md)

### `intermediate_act_fn`

Occurrences: 3

Context: ...nstance(config.hidden_act, str):             self.intermediate_act_fn = ACT2FN[config.hidden_act]         else:        ...

[View in documentation](modeling_yolos.py_docs.md)

### `intermediate_size`

Occurrences: 2

Context: ...self.dense = nn.Linear(config.hidden_size, config.intermediate_size)         if isinstance(config.hidden_act, str):  ...

[View in documentation](modeling_yolos.py_docs.md)

### `interpolated_mid_position_embeddings`

Occurrences: 2

Context: ...f.config.use_mid_position_embeddings:             interpolated_mid_position_embeddings = self.interpolation(self.mid_position_embeddings...

[View in documentation](modeling_yolos.py_docs.md)

### `is_causal`

Occurrences: 3

Context: ...ing = self.attention_head_size**-0.5         self.is_causal = False          self.query = nn.Linear(config.hi...

[View in documentation](modeling_yolos.py_docs.md)

### `kernel_size`

Occurrences: 1

Context: ...projection = nn.Conv2d(num_channels, hidden_size, kernel_size=patch_size, stride=patch_size)      def forward(s...

[View in documentation](modeling_yolos.py_docs.md)

### `key_layer`

Occurrences: 2

Context: ...ttention_heads, self.attention_head_size          key_layer = self.key(hidden_states).view(*new_shape).transp...

[View in documentation](modeling_yolos.py_docs.md)

### `labels`

Occurrences: 9

Context: ...nsor` of shape `(1,)`, *optional*, returned when `labels` are provided)):         Total loss as a linear c...

[View in documentation](modeling_yolos.py_docs.md)

### `last_hidden_state`

Occurrences: 8

Context: ...        `pred_boxes`) for each decoder layer.     last_hidden_state (`torch.FloatTensor` of shape `(batch_size, seque...

[View in documentation](modeling_yolos.py_docs.md)

### `layer_module`

Occurrences: 2

Context: ...tion_embeddings, (height, width))          for i, layer_module in enumerate(self.layer):             hidden_stat...

[View in documentation](modeling_yolos.py_docs.md)

### `layer_norm_eps`

Occurrences: 3

Context: ...ore = nn.LayerNorm(config.hidden_size, eps=config.layer_norm_eps)         self.layernorm_after = nn.LayerNorm(conf...

[View in documentation](modeling_yolos.py_docs.md)

### `layer_output`

Occurrences: 6

Context: ...norm is also applied after self-attention         layer_output = self.layernorm_after(hidden_states)         lay...

[View in documentation](modeling_yolos.py_docs.md)

### `layernorm_after`

Occurrences: 2

Context: ...den_size, eps=config.layer_norm_eps)         self.layernorm_after = nn.LayerNorm(config.hidden_size, eps=config.lay...

[View in documentation](modeling_yolos.py_docs.md)

### `layernorm_before`

Occurrences: 2

Context: ...   self.output = YolosOutput(config)         self.layernorm_before = nn.LayerNorm(config.hidden_size, eps=config.lay...

[View in documentation](modeling_yolos.py_docs.md)

### `logits`

Occurrences: 11

Context: ...ng the individual losses. Useful for logging.     logits (`torch.FloatTensor` of shape `(batch_size, num_q...

[View in documentation](modeling_yolos.py_docs.md)

### `loss_dict`

Occurrences: 6

Context: ...generalized         scale-invariant IoU loss.     loss_dict (`Dict`, *optional*):         A dictionary contai...

[View in documentation](modeling_yolos.py_docs.md)

### `loss_function`

Occurrences: 1

Context: ...        loss, loss_dict, auxiliary_outputs = self.loss_function(                 logits, labels, self.device, pre...

[View in documentation](modeling_yolos.py_docs.md)

### `main_input_name`

Occurrences: 1

Context: ...ig: YolosConfig     base_model_prefix = "vit"     main_input_name = "pixel_values"     input_modalities = "image"  ...

[View in documentation](modeling_yolos.py_docs.md)

### `mid_position_embeddings`

Occurrences: 2

Context: ...onfig.num_detection_tokens         )         self.mid_position_embeddings = (             nn.Parameter(                 tor...

[View in documentation](modeling_yolos.py_docs.md)

### `modeling_bert`

Occurrences: 1

Context: ...beddings   # Copied from transformers.models.bert.modeling_bert.eager_attention_forward def eager_attention_forwa...

[View in documentation](modeling_yolos.py_docs.md)

### `modeling_detr`

Occurrences: 1

Context: ...d_output   # Copied from transformers.models.detr.modeling_detr.DetrMLPPredictionHead with Detr->Yolos class Yolo...

[View in documentation](modeling_yolos.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...ort nn  from ...activations import ACT2FN from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modeling_yolos.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutput, BaseModelOutputWithPoolin...

[View in documentation](modeling_yolos.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...seModelOutput, BaseModelOutputWithPooling from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel f...

[View in documentation](modeling_yolos.py_docs.md)

### `modeling_vit`

Occurrences: 6

Context: ...n_weights   # Copied from transformers.models.vit.modeling_vit.ViTSelfAttention with ViT->Yolos class YolosSelfA...

[View in documentation](modeling_yolos.py_docs.md)

### `new_context_layer_shape`

Occurrences: 2

Context: ...aining else self.dropout_prob,         )          new_context_layer_shape = context_layer.size()[:-2] + (self.all_head_size...

[View in documentation](modeling_yolos.py_docs.md)

### `new_patch_height`

Occurrences: 5

Context: ..._width)          height, width = img_size         new_patch_height, new_patch_width = height // self.config.patch_si...

[View in documentation](modeling_yolos.py_docs.md)

### `new_patch_width`

Occurrences: 5

Context: ...eight, width = img_size         new_patch_height, new_patch_width = height // self.config.patch_size, width // self...

[View in documentation](modeling_yolos.py_docs.md)

### `new_shape`

Occurrences: 4

Context: ...      batch_size = hidden_states.shape[0]         new_shape = batch_size, -1, self.num_attention_heads, self....

[View in documentation](modeling_yolos.py_docs.md)

### `num_attention_heads`

Occurrences: 7

Context: ...__init__()         if config.hidden_size % config.num_attention_heads != 0 and not hasattr(config, "embedding_size"):  ...

[View in documentation](modeling_yolos.py_docs.md)

### `num_channels`

Occurrences: 10

Context: ...orch.Tensor) -> torch.Tensor:         batch_size, num_channels, height, width = pixel_values.shape         embed...

[View in documentation](modeling_yolos.py_docs.md)

### `num_classes`

Occurrences: 1

Context: ....FloatTensor` of shape `(batch_size, num_queries, num_classes + 1)`):         Classification logits (including ...

[View in documentation](modeling_yolos.py_docs.md)

### `num_detection_tokens`

Occurrences: 8

Context: ...ction_tokens = nn.Parameter(torch.zeros(1, config.num_detection_tokens, config.hidden_size))         self.patch_embeddin...

[View in documentation](modeling_yolos.py_docs.md)

### `num_hidden_layers`

Occurrences: 3

Context: ...uleList([YolosLayer(config) for _ in range(config.num_hidden_layers)])         self.gradient_checkpointing = False   ...

[View in documentation](modeling_yolos.py_docs.md)

### `num_labels`

Occurrences: 1

Context: ... hidden_dim=config.hidden_size, output_dim=config.num_labels + 1, num_layers=3         )         self.bbox_pre...

[View in documentation](modeling_yolos.py_docs.md)

### `num_layers`

Occurrences: 7

Context: ...__init__(self, input_dim, hidden_dim, output_dim, num_layers):         super().__init__()         self.num_lay...

[View in documentation](modeling_yolos.py_docs.md)

### `num_patches`

Occurrences: 6

Context: ...embeddings = YolosPatchEmbeddings(config)         num_patches = self.patch_embeddings.num_patches         self....

[View in documentation](modeling_yolos.py_docs.md)

### `num_queries`

Occurrences: 2

Context: ...ogits (`torch.FloatTensor` of shape `(batch_size, num_queries, num_classes + 1)`):         Classification logit...

[View in documentation](modeling_yolos.py_docs.md)

### `output_dim`

Occurrences: 4

Context: ...""      def __init__(self, input_dim, hidden_dim, output_dim, num_layers):         super().__init__()         ...

[View in documentation](modeling_yolos.py_docs.md)

### `outputs_class`

Occurrences: 5

Context: ...master/models/detr.py     def _set_aux_loss(self, outputs_class, outputs_coord):         return [{"logits": a, "p...

[View in documentation](modeling_yolos.py_docs.md)

### `outputs_coord`

Occurrences: 5

Context: ...etr.py     def _set_aux_loss(self, outputs_class, outputs_coord):         return [{"logits": a, "pred_boxes": b} ...

[View in documentation](modeling_yolos.py_docs.md)

### `patch_embeddings`

Occurrences: 4

Context: ...tection_tokens, config.hidden_size))         self.patch_embeddings = YolosPatchEmbeddings(config)         num_patche...

[View in documentation](modeling_yolos.py_docs.md)

### `patch_height`

Occurrences: 4

Context: ...en_size, seq_len = patch_pos_embed.shape          patch_height, patch_width = (             self.config.image_si...

[View in documentation](modeling_yolos.py_docs.md)

### `patch_pos_embed`

Occurrences: 22

Context: ..., -self.config.num_detection_tokens :, :]         patch_pos_embed = pos_embed[:, 1 : -self.config.num_detection_tok...

[View in documentation](modeling_yolos.py_docs.md)

### `patch_size`

Occurrences: 22

Context: ...         self.config.image_size[0] // self.config.patch_size,             self.config.image_size[1] // self.co...

[View in documentation](modeling_yolos.py_docs.md)

### `patch_width`

Occurrences: 4

Context: ...en = patch_pos_embed.shape          patch_height, patch_width = (             self.config.image_size[0] // self...

[View in documentation](modeling_yolos.py_docs.md)

### `pixel_values`

Occurrences: 15

Context: ...      self.config = config      def forward(self, pixel_values: torch.Tensor) -> torch.Tensor:         batch_siz...

[View in documentation](modeling_yolos.py_docs.md)

### `pooled_output`

Occurrences: 6

Context: ..._output = self.layernorm(sequence_output)         pooled_output = self.pooler(sequence_output) if self.pooler is ...

[View in documentation](modeling_yolos.py_docs.md)

### `pooler_output`

Occurrences: 1

Context: ...putWithPooling(last_hidden_state=sequence_output, pooler_output=pooled_output)   class YolosPooler(nn.Module):   ...

[View in documentation](modeling_yolos.py_docs.md)

### `pos_embed`

Occurrences: 8

Context: ...      self.config = config      def forward(self, pos_embed, img_size=(800, 1344)) -> torch.Tensor:         c...

[View in documentation](modeling_yolos.py_docs.md)

### `position_embeddings`

Occurrences: 4

Context: ... = self.patch_embeddings.num_patches         self.position_embeddings = nn.Parameter(             torch.zeros(1, num_pa...

[View in documentation](modeling_yolos.py_docs.md)

### `post_init`

Occurrences: 2

Context: ...e weights and apply final processing         self.post_init()      def get_input_embeddings(self) -> YolosPat...

[View in documentation](modeling_yolos.py_docs.md)

### `post_process`

Occurrences: 1

Context: ...ible padding). You can use [`~YolosImageProcessor.post_process`] to retrieve the unnormalized bounding         b...

[View in documentation](modeling_yolos.py_docs.md)

### `post_process_object_detection`

Occurrences: 1

Context: ...ize[::-1]])         >>> results = image_processor.post_process_object_detection(outputs, threshold=0.9, target_sizes=target_sizes...

[View in documentation](modeling_yolos.py_docs.md)

### `pred_boxes`

Occurrences: 8

Context: ...logits (including no-object) for all queries.     pred_boxes (`torch.FloatTensor` of shape `(batch_size, num_q...

[View in documentation](modeling_yolos.py_docs.md)

### `prediction`

Occurrences: 1

Context: ...a negative log-likehood (cross-entropy) for class prediction and a         bounding box loss. The latter is de...

[View in documentation](modeling_yolos.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ... ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...utils import ModelOutput, T...

[View in documentation](modeling_yolos.py_docs.md)

### `qkv_bias`

Occurrences: 3

Context: ...nfig.hidden_size, self.all_head_size, bias=config.qkv_bias)         self.key = nn.Linear(config.hidden_size,...

[View in documentation](modeling_yolos.py_docs.md)

### `query_layer`

Occurrences: 2

Context: ..._states).view(*new_shape).transpose(1, 2)         query_layer = self.query(hidden_states).view(*new_shape).tran...

[View in documentation](modeling_yolos.py_docs.md)

### `requests`

Occurrences: 2

Context: ...     >>> from PIL import Image         >>> import requests          >>> url = "http://images.cocodataset.org...

[View in documentation](modeling_yolos.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...       >>> inputs = image_processor(images=image, return_tensors="pt")         >>> outputs = model(**inputs)      ...

[View in documentation](modeling_yolos.py_docs.md)

### `scale_pos_embed`

Occurrences: 4

Context: ...atch_pos_embed.flatten(2).transpose(1, 2)         scale_pos_embed = torch.cat((cls_pos_embed, patch_pos_embed, det_...

[View in documentation](modeling_yolos.py_docs.md)

### `self_attn_output`

Occurrences: 2

Context: ...en_states: torch.Tensor) -> torch.Tensor:         self_attn_output, _ = self.attention(hidden_states)         output...

[View in documentation](modeling_yolos.py_docs.md)

### `seq_len`

Occurrences: 3

Context: ...tch_embeddings(pixel_values)          batch_size, seq_len, _ = embeddings.size()          # add the [CLS] a...

[View in documentation](modeling_yolos.py_docs.md)

### `seq_len_dim`

Occurrences: 1

Context: ...ard = config.chunk_size_feed_forward         self.seq_len_dim = 1         self.attention = YolosAttention(confi...

[View in documentation](modeling_yolos.py_docs.md)

### `seq_length`

Occurrences: 3

Context: ...states` (patch embeddings) of shape `(batch_size, seq_length, hidden_size)` to be consumed by a     Transforme...

[View in documentation](modeling_yolos.py_docs.md)

### `sequence_length`

Occurrences: 1

Context: ...state (`torch.FloatTensor` of shape `(batch_size, sequence_length, hidden_size)`, *optional*):         Sequence of ...

[View in documentation](modeling_yolos.py_docs.md)

### `sequence_output`

Occurrences: 10

Context: ...dding_output, height=height, width=width)         sequence_output = encoder_outputs.last_hidden_state         seque...

[View in documentation](modeling_yolos.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ..."pixel_values"     input_modalities = "image"     supports_gradient_checkpointing = True     _no_split_modules = []     _supports_s...

[View in documentation](modeling_yolos.py_docs.md)

### `target_sizes`

Occurrences: 3

Context: ...l VOC format (xmin, ymin, xmax, ymax)         >>> target_sizes = torch.tensor([image.size[::-1]])         >>> re...

[View in documentation](modeling_yolos.py_docs.md)

### `tie_last_hidden_states`

Occurrences: 1

Context: ...eddings.patch_embeddings      @check_model_inputs(tie_last_hidden_states=False)     @auto_docstring     def forward(      ...

[View in documentation](modeling_yolos.py_docs.md)

### `torch`

Occurrences: 55

Context: ...ort dataclass from typing import Optional  import torch from torch import nn  from ...activations import ...

[View in documentation](modeling_yolos.py_docs.md)

### `transformers`

Occurrences: 9

Context: ...e(1, 2)         return embeddings   # Copied from transformers.models.bert.modeling_bert.eager_attention_forward...

[View in documentation](modeling_yolos.py_docs.md)

### `transformers.models.bert.modeling_bert.eager_attention_forward`

Occurrences: 1

Context: ...e(1, 2)         return embeddings   # Copied from transformers.models.bert.modeling_bert.eager_attention_forward def eager_attention_forward(     module: nn.Modul...

[View in documentation](modeling_yolos.py_docs.md)

### `transformers.models.detr.modeling_detr.DetrMLPPredictionHead`

Occurrences: 1

Context: ...put)         return pooled_output   # Copied from transformers.models.detr.modeling_detr.DetrMLPPredictionHead with Detr->Yolos class YolosMLPPredictionHead(nn....

[View in documentation](modeling_yolos.py_docs.md)

### `transformers.models.vit.modeling_vit.ViTAttention`

Occurrences: 1

Context: ...tes)         return hidden_states   # Copied from transformers.models.vit.modeling_vit.ViTAttention with ViT->Yolos class YolosAttention(nn.Module): ...

[View in documentation](modeling_yolos.py_docs.md)

### `transformers.models.vit.modeling_vit.ViTIntermediate`

Occurrences: 1

Context: ...den_states)         return output   # Copied from transformers.models.vit.modeling_vit.ViTIntermediate with ViT->Yolos class YolosIntermediate(nn.Module...

[View in documentation](modeling_yolos.py_docs.md)

### `transformers.models.vit.modeling_vit.ViTLayer`

Occurrences: 1

Context: ...nsor         return hidden_states   # Copied from transformers.models.vit.modeling_vit.ViTLayer with ViT->Yolos,VIT->YOLOS class YolosLayer(Gradi...

[View in documentation](modeling_yolos.py_docs.md)

### `transformers.models.vit.modeling_vit.ViTOutput`

Occurrences: 1

Context: ...tes)         return hidden_states   # Copied from transformers.models.vit.modeling_vit.ViTOutput with ViT->Yolos class YolosOutput(nn.Module):    ...

[View in documentation](modeling_yolos.py_docs.md)

### `transformers.models.vit.modeling_vit.ViTSelfAttention`

Occurrences: 1

Context: ... return attn_output, attn_weights   # Copied from transformers.models.vit.modeling_vit.ViTSelfAttention with ViT->Yolos class YolosSelfAttention(nn.Modul...

[View in documentation](modeling_yolos.py_docs.md)

### `transformers.models.vit.modeling_vit.ViTSelfOutput`

Occurrences: 1

Context: ...rn context_layer, attention_probs   # Copied from transformers.models.vit.modeling_vit.ViTSelfOutput with ViT->Yolos class YolosSelfOutput(nn.Module):...

[View in documentation](modeling_yolos.py_docs.md)

### `turns`

Occurrences: 1

Context: ...atchEmbeddings(nn.Module):     """     This class turns `pixel_values` of shape `(batch_size, num_channel...

[View in documentation](modeling_yolos.py_docs.md)

### `typing`

Occurrences: 1

Context: ...t Callable from dataclasses import dataclass from typing import Optional  import torch from torch import n...

[View in documentation](modeling_yolos.py_docs.md)

### `use_mid_position_embeddings`

Occurrences: 4

Context: ...            )             )             if config.use_mid_position_embeddings             else None         )          self.int...

[View in documentation](modeling_yolos.py_docs.md)

### `value_layer`

Occurrences: 2

Context: ..._states).view(*new_shape).transpose(1, 2)         value_layer = self.value(hidden_states).view(*new_shape).tran...

[View in documentation](modeling_yolos.py_docs.md)

