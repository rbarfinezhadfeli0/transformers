# Keywords: modular_sam_hq.py

**File**: `src/transformers/models/sam_hq/modular_sam_hq.py`
**Keywords extracted**: 198

---

## Keyword Index

### `AutoModel`

Occurrences: 2

Context: ...ort requests         >>> from transformers import AutoModel, AutoProcessor          >>> model = AutoModel.fro...

[View in documentation](modular_sam_hq.py_docs.md)

### `AutoProcessor`

Occurrences: 2

Context: ...s         >>> from transformers import AutoModel, AutoProcessor          >>> model = AutoModel.from_pretrained("s...

[View in documentation](modular_sam_hq.py_docs.md)

### `FloatTensor`

Occurrences: 25

Context: ...EncoderOutput):     r"""     image_embeds (`torch.FloatTensor` of shape `(batch_size, output_dim)` *optional* r...

[View in documentation](modular_sam_hq.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 Google Inc. HuggingFace Inc. team. All rights reserved. # # # Licensed un...

[View in documentation](modular_sam_hq.py_docs.md)

### `Image`

Occurrences: 3

Context: ...hannels, window_size, window_size)`):             Image embeddings, this is used by the mask decder to ge...

[View in documentation](modular_sam_hq.py_docs.md)

### `LongTensor`

Occurrences: 3

Context: ...sor] = None,         input_labels: Optional[torch.LongTensor] = None,         input_boxes: Optional[torch.Floa...

[View in documentation](modular_sam_hq.py_docs.md)

### `MaskDecoder`

Occurrences: 1

Context: ...         The number of channels to be fed to the `MaskDecoder` module.         num_point_embeddings (`int`, *op...

[View in documentation](modular_sam_hq.py_docs.md)

### `ModelOutput`

Occurrences: 2

Context: ...ort nn  from transformers.modeling_outputs import ModelOutput from transformers.utils.generic import Transforme...

[View in documentation](modular_sam_hq.py_docs.md)

### `ModuleList`

Occurrences: 1

Context: ..., 3)]         self.output_hypernetworks_mlps = nn.ModuleList(mlps_list)          self.iou_prediction_head = Sa...

[View in documentation](modular_sam_hq.py_docs.md)

### `Optional`

Occurrences: 21

Context: ...m dataclasses import dataclass from typing import Optional, Union  import torch from torch import nn  from t...

[View in documentation](modular_sam_hq.py_docs.md)

### `PreTrainedConfig`

Occurrences: 6

Context: ...ecture.      Configuration objects inherit from [`PreTrainedConfig`] and can be used to control the model's output.R...

[View in documentation](modular_sam_hq.py_docs.md)

### `SamConfig`

Occurrences: 2

Context: ...ring, logging from ..sam.configuration_sam import SamConfig, SamMaskDecoderConfig, SamPromptEncoderConfig, Sa...

[View in documentation](modular_sam_hq.py_docs.md)

### `SamFeedForward`

Occurrences: 2

Context: ...VisionConfig from ..sam.modeling_sam import (     SamFeedForward,     SamImageSegmentationOutput,     SamLayerNorm...

[View in documentation](modular_sam_hq.py_docs.md)

### `SamHQConfig`

Occurrences: 3

Context: ...er_kwargs)         self.vit_dim = vit_dim   class SamHQConfig(SamConfig):     r"""     [`SamHQConfig`] is the c...

[View in documentation](modular_sam_hq.py_docs.md)

### `SamHQFeedForward`

Occurrences: 4

Context: ...ansformer(SamTwoWayTransformer):     pass   class SamHQFeedForward(SamFeedForward):     pass   class SamHQMaskDecode...

[View in documentation](modular_sam_hq.py_docs.md)

### `SamHQImageSegmentationOutput`

Occurrences: 2

Context: ...tions: Optional[torch.FloatTensor] = None   class SamHQImageSegmentationOutput(SamImageSegmentationOutput):     pass   class Sam...

[View in documentation](modular_sam_hq.py_docs.md)

### `SamHQLayerNorm`

Occurrences: 5

Context: ...ddings=intermediate_embeddings,         )   class SamHQLayerNorm(SamLayerNorm):     pass   class SamHQTwoWayTransf...

[View in documentation](modular_sam_hq.py_docs.md)

### `SamHQMaskDecoder`

Occurrences: 6

Context: ...iguration class to store the configuration of a [`SamHQMaskDecoder`]. It is used to instantiate a SAM_HQ     mask de...

[View in documentation](modular_sam_hq.py_docs.md)

### `SamHQMaskDecoderConfig`

Occurrences: 5

Context: ...HQVisionConfig(SamVisionConfig):     pass   class SamHQMaskDecoderConfig(SamMaskDecoderConfig):     r"""     This is the c...

[View in documentation](modular_sam_hq.py_docs.md)

### `SamHQModel`

Occurrences: 3

Context: ...iguration class to store the configuration of a [`SamHQModel`]. It is used to instantiate a     SAM-HQ model a...

[View in documentation](modular_sam_hq.py_docs.md)

### `SamHQPreTrainedModel`

Occurrences: 3

Context: ...amHQVisionLayer(SamVisionLayer):     pass   class SamHQPreTrainedModel(SamPreTrainedModel):     pass   class SamHQVision...

[View in documentation](modular_sam_hq.py_docs.md)

### `SamHQPromptEncoderConfig`

Occurrences: 4

Context: ...)   logger = logging.get_logger(__name__)   class SamHQPromptEncoderConfig(SamPromptEncoderConfig):     r"""     This is the...

[View in documentation](modular_sam_hq.py_docs.md)

### `SamHQTwoWayTransformer`

Occurrences: 2

Context: ...ss SamHQLayerNorm(SamLayerNorm):     pass   class SamHQTwoWayTransformer(SamTwoWayTransformer):     pass   class SamHQFeed...

[View in documentation](modular_sam_hq.py_docs.md)

### `SamHQVisionAttention`

Occurrences: 2

Context: ...put(SamImageSegmentationOutput):     pass   class SamHQVisionAttention(SamVisionAttention):     pass   class SamHQVision...

[View in documentation](modular_sam_hq.py_docs.md)

### `SamHQVisionConfig`

Occurrences: 4

Context: ...nction in the encoder and pooler.     """   class SamHQVisionConfig(SamVisionConfig):     pass   class SamHQMaskDecod...

[View in documentation](modular_sam_hq.py_docs.md)

### `SamHQVisionEncoder`

Occurrences: 2

Context: ...rainedModel(SamPreTrainedModel):     pass   class SamHQVisionEncoder(SamVisionEncoder, SamHQPreTrainedModel):     _can...

[View in documentation](modular_sam_hq.py_docs.md)

### `SamHQVisionEncoderOutput`

Occurrences: 3

Context: ... Dictionary of keyword arguments.     """   class SamHQVisionEncoderOutput(SamVisionEncoderOutput):     r"""     image_embed...

[View in documentation](modular_sam_hq.py_docs.md)

### `SamHQVisionLayer`

Occurrences: 2

Context: ...onAttention(SamVisionAttention):     pass   class SamHQVisionLayer(SamVisionLayer):     pass   class SamHQPreTrained...

[View in documentation](modular_sam_hq.py_docs.md)

### `SamHQVisionModel`

Occurrences: 2

Context: ... masks_hq          return masks, iou_pred   class SamHQVisionModel(SamVisionModel):     pass   @auto_docstring(     ...

[View in documentation](modular_sam_hq.py_docs.md)

### `SamImageSegmentationOutput`

Occurrences: 2

Context: ...sam.modeling_sam import (     SamFeedForward,     SamImageSegmentationOutput,     SamLayerNorm,     SamModel,     SamPreTraine...

[View in documentation](modular_sam_hq.py_docs.md)

### `SamLayerNorm`

Occurrences: 2

Context: ...mFeedForward,     SamImageSegmentationOutput,     SamLayerNorm,     SamModel,     SamPreTrainedModel,     SamTwo...

[View in documentation](modular_sam_hq.py_docs.md)

### `SamMaskDecoderConfig`

Occurrences: 2

Context: ...ng from ..sam.configuration_sam import SamConfig, SamMaskDecoderConfig, SamPromptEncoderConfig, SamVisionConfig from ..s...

[View in documentation](modular_sam_hq.py_docs.md)

### `SamModel`

Occurrences: 2

Context: ...SamImageSegmentationOutput,     SamLayerNorm,     SamModel,     SamPreTrainedModel,     SamTwoWayTransformer...

[View in documentation](modular_sam_hq.py_docs.md)

### `SamPreTrainedModel`

Occurrences: 2

Context: ...tationOutput,     SamLayerNorm,     SamModel,     SamPreTrainedModel,     SamTwoWayTransformer,     SamVisionAttention...

[View in documentation](modular_sam_hq.py_docs.md)

### `SamPromptEncoderConfig`

Occurrences: 2

Context: ...ation_sam import SamConfig, SamMaskDecoderConfig, SamPromptEncoderConfig, SamVisionConfig from ..sam.modeling_sam import (...

[View in documentation](modular_sam_hq.py_docs.md)

### `SamTwoWayTransformer`

Occurrences: 2

Context: ...erNorm,     SamModel,     SamPreTrainedModel,     SamTwoWayTransformer,     SamVisionAttention,     SamVisionEncoder,   ...

[View in documentation](modular_sam_hq.py_docs.md)

### `SamVisionAttention`

Occurrences: 2

Context: ...SamPreTrainedModel,     SamTwoWayTransformer,     SamVisionAttention,     SamVisionEncoder,     SamVisionEncoderOutput...

[View in documentation](modular_sam_hq.py_docs.md)

### `SamVisionConfig`

Occurrences: 2

Context: ...ig, SamMaskDecoderConfig, SamPromptEncoderConfig, SamVisionConfig from ..sam.modeling_sam import (     SamFeedForwa...

[View in documentation](modular_sam_hq.py_docs.md)

### `SamVisionEncoder`

Occurrences: 2

Context: ...SamTwoWayTransformer,     SamVisionAttention,     SamVisionEncoder,     SamVisionEncoderOutput,     SamVisionLayer, ...

[View in documentation](modular_sam_hq.py_docs.md)

### `SamVisionEncoderOutput`

Occurrences: 2

Context: ...    SamVisionAttention,     SamVisionEncoder,     SamVisionEncoderOutput,     SamVisionLayer,     SamVisionModel, )   logg...

[View in documentation](modular_sam_hq.py_docs.md)

### `SamVisionLayer`

Occurrences: 2

Context: ...SamVisionEncoder,     SamVisionEncoderOutput,     SamVisionLayer,     SamVisionModel, )   logger = logging.get_log...

[View in documentation](modular_sam_hq.py_docs.md)

### `SamVisionModel`

Occurrences: 2

Context: ...  SamVisionEncoderOutput,     SamVisionLayer,     SamVisionModel, )   logger = logging.get_logger(__name__)   clas...

[View in documentation](modular_sam_hq.py_docs.md)

### `TransformersKwargs`

Occurrences: 3

Context: ...odelOutput from transformers.utils.generic import TransformersKwargs, check_model_inputs  from ...processing_utils imp...

[View in documentation](modular_sam_hq.py_docs.md)

### `Unpack`

Occurrences: 3

Context: ...eck_model_inputs  from ...processing_utils import Unpack from ...utils import auto_docstring, logging from...

[View in documentation](modular_sam_hq.py_docs.md)

### `ValueError`

Occurrences: 6

Context: ...       if pixel_values is None:             raise ValueError("You have to specify pixel_values")          hidd...

[View in documentation](modular_sam_hq.py_docs.md)

### `__init__`

Occurrences: 6

Context: ...n the `SamHQMaskDecoder` module.     """      def __init__(         self,         vit_dim=768,         **sup...

[View in documentation](modular_sam_hq.py_docs.md)

### `attention_downsample_rate`

Occurrences: 1

Context: ...tention layer in the Transformer encoder.         attention_downsample_rate (`int`, *optional*, defaults to 2):             T...

[View in documentation](modular_sam_hq.py_docs.md)

### `attention_similarity`

Occurrences: 8

Context: ...ngs: Optional[list[torch.Tensor]] = None,         attention_similarity: Optional[torch.Tensor] = None,         target_em...

[View in documentation](modular_sam_hq.py_docs.md)

### `auto_docstring`

Occurrences: 2

Context: ...ocessing_utils import Unpack from ...utils import auto_docstring, logging from ..sam.configuration_sam import SamC...

[View in documentation](modular_sam_hq.py_docs.md)

### `batch_size`

Occurrences: 30

Context: ...     image_embeds (`torch.FloatTensor` of shape `(batch_size, output_dim)` *optional* returned when model is i...

[View in documentation](modular_sam_hq.py_docs.md)

### `box_batch_size`

Occurrences: 3

Context: ...nt_batch_size = input_points.shape[1]             box_batch_size = input_boxes.shape[1]             if point_batch...

[View in documentation](modular_sam_hq.py_docs.md)

### `certain`

Occurrences: 1

Context: ... A list of intermediate embeddings collected from certain blocks within the model, typically those without ...

[View in documentation](modular_sam_hq.py_docs.md)

### `channels_first`

Occurrences: 4

Context: ...amHQLayerNorm(self.hidden_size // 4, data_format="channels_first")         self.activation = nn.GELU()          ml...

[View in documentation](modular_sam_hq.py_docs.md)

### `check_model_inputs`

Occurrences: 2

Context: ...sformers.utils.generic import TransformersKwargs, check_model_inputs  from ...processing_utils import Unpack from ...u...

[View in documentation](modular_sam_hq.py_docs.md)

### `class`

Occurrences: 20

Context: ...odel, )   logger = logging.get_logger(__name__)   class SamHQPromptEncoderConfig(SamPromptEncoderConfig):...

[View in documentation](modular_sam_hq.py_docs.md)

### `compress_vit_norm`

Occurrences: 2

Context: ...idden_size, kernel_size=2, stride=2)         self.compress_vit_norm = SamHQLayerNorm(self.hidden_size, data_format="c...

[View in documentation](modular_sam_hq.py_docs.md)

### `compressed_vit_features`

Occurrences: 6

Context: ...encode)          if has_intermediate:             compressed_vit_features = self.compress_vit_conv1(vit_features)          ...

[View in documentation](modular_sam_hq.py_docs.md)

### `configuration_sam`

Occurrences: 1

Context: .....utils import auto_docstring, logging from ..sam.configuration_sam import SamConfig, SamMaskDecoderConfig, SamPrompt...

[View in documentation](modular_sam_hq.py_docs.md)

### `current_mlp`

Occurrences: 3

Context: ...index < self.num_mask_tokens - 1:                 current_mlp = self.output_hypernetworks_mlps[mask_token_index...

[View in documentation](modular_sam_hq.py_docs.md)

### `custom_intro`

Occurrences: 1

Context: ...(SamVisionModel):     pass   @auto_docstring(     custom_intro="""     Segment Anything Model HQ (SAM-HQ) for ge...

[View in documentation](modular_sam_hq.py_docs.md)

### `data_format`

Occurrences: 4

Context: ...ayer_norm = SamHQLayerNorm(self.hidden_size // 4, data_format="channels_first")         self.activation = nn.GE...

[View in documentation](modular_sam_hq.py_docs.md)

### `dataclass`

Occurrences: 2

Context: ...ations under the License. from dataclasses import dataclass from typing import Optional, Union  import torch ...

[View in documentation](modular_sam_hq.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...issions and # limitations under the License. from dataclasses import dataclass from typing import Optional, Uni...

[View in documentation](modular_sam_hq.py_docs.md)

### `dense_embeddings`

Occurrences: 2

Context: ...=input_points.device)          sparse_embeddings, dense_embeddings = self.prompt_encoder(             input_points=i...

[View in documentation](modular_sam_hq.py_docs.md)

### `dense_prompt_embeddings`

Occurrences: 4

Context: ...  sparse_prompt_embeddings: torch.Tensor,         dense_prompt_embeddings: torch.Tensor,         multimask_output: bool,   ...

[View in documentation](modular_sam_hq.py_docs.md)

### `embed_encode`

Occurrences: 7

Context: ...ings[0].permute(0, 3, 1, 2).contiguous()          embed_encode = self.encoder_conv1(image_embeddings)         em...

[View in documentation](modular_sam_hq.py_docs.md)

### `encoder_norm`

Occurrences: 2

Context: ..._size // 4, kernel_size=2, stride=2)         self.encoder_norm = SamHQLayerNorm(self.hidden_size // 4, data_form...

[View in documentation](modular_sam_hq.py_docs.md)

### `forward`

Occurrences: 6

Context: ... Dimensionality of the "intermediate" (i.e., feed-forward) layer in the Transformer encoder.         num_hi...

[View in documentation](modular_sam_hq.py_docs.md)

### `from`

Occurrences: 24

Context: ... permissions and # limitations under the License. from dataclasses import dataclass from typing import O...

[View in documentation](modular_sam_hq.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...del, AutoProcessor          >>> model = AutoModel.from_pretrained("sushmanth/sam_hq_vit_b")         >>> processor =...

[View in documentation](modular_sam_hq.py_docs.md)

### `get_image_embeddings`

Occurrences: 2

Context: ...   self.post_init()      @torch.no_grad()     def get_image_embeddings(         self,         pixel_values,     ):      ...

[View in documentation](modular_sam_hq.py_docs.md)

### `get_image_wide_positional_embeddings`

Occurrences: 1

Context: ...    )          image_positional_embeddings = self.get_image_wide_positional_embeddings()         # repeat with batch size         batch_...

[View in documentation](modular_sam_hq.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...onLayer,     SamVisionModel, )   logger = logging.get_logger(__name__)   class SamHQPromptEncoderConfig(SamPro...

[View in documentation](modular_sam_hq.py_docs.md)

### `has_intermediate`

Occurrences: 3

Context: ...rse_prompt_embeddings is not None else 1          has_intermediate = intermediate_embeddings is not None and len(int...

[View in documentation](modular_sam_hq.py_docs.md)

### `hidden_act`

Occurrences: 2

Context: ...he number of point embeddings to be used.         hidden_act (`str`, *optional*, defaults to `"gelu"`):       ...

[View in documentation](modular_sam_hq.py_docs.md)

### `hidden_size`

Occurrences: 34

Context: ...Config`] for more information.      Args:         hidden_size (`int`, *optional*, defaults to 256):            ...

[View in documentation](modular_sam_hq.py_docs.md)

### `hidden_states`

Occurrences: 11

Context: ...ainedModel):     _can_record_outputs = {         "hidden_states": SamHQVisionLayer,         "attentions": SamHQVi...

[View in documentation](modular_sam_hq.py_docs.md)

### `hq_features`

Occurrences: 9

Context: ...s_vit_conv2(compressed_vit_features)              hq_features = embed_encode + compressed_vit_features         ...

[View in documentation](modular_sam_hq.py_docs.md)

### `hq_mask_mlp`

Occurrences: 2

Context: ... = nn.Embedding(1, self.hidden_size)         self.hq_mask_mlp = SamHQFeedForward(self.hidden_size, self.hidden_...

[View in documentation](modular_sam_hq.py_docs.md)

### `hq_token`

Occurrences: 2

Context: ...ns, config.iou_head_depth         )          self.hq_token = nn.Embedding(1, self.hidden_size)         self....

[View in documentation](modular_sam_hq.py_docs.md)

### `hq_token_only`

Occurrences: 8

Context: ...h.Tensor,         multimask_output: bool,         hq_token_only: bool,         intermediate_embeddings: Optional[...

[View in documentation](modular_sam_hq.py_docs.md)

### `hyper_in`

Occurrences: 3

Context: ..._tokens_out[:, :, mask_token_index, :])]          hyper_in = torch.stack(hyper_in_list, dim=2)         _, nu...

[View in documentation](modular_sam_hq.py_docs.md)

### `hyper_in_list`

Occurrences: 3

Context: ...hq = upscaled_embedding_hq + hq_features          hyper_in_list = []         for mask_token_index in range(self.n...

[View in documentation](modular_sam_hq.py_docs.md)

### `image_embeddings`

Occurrences: 27

Context: ...adding=1)      def forward(         self,         image_embeddings: torch.Tensor,         image_positional_embedding...

[View in documentation](modular_sam_hq.py_docs.md)

### `image_embeds`

Occurrences: 1

Context: ...coderOutput(SamVisionEncoderOutput):     r"""     image_embeds (`torch.FloatTensor` of shape `(batch_size, outpu...

[View in documentation](modular_sam_hq.py_docs.md)

### `image_positional_embedding`

Occurrences: 1

Context: ...he embeddings from the image encoder.             image_positional_embedding (`torch.Tensor`):                 Positional enco...

[View in documentation](modular_sam_hq.py_docs.md)

### `image_positional_embeddings`

Occurrences: 10

Context: ...,         image_embeddings: torch.Tensor,         image_positional_embeddings: torch.Tensor,         sparse_prompt_embeddings: ...

[View in documentation](modular_sam_hq.py_docs.md)

### `image_size`

Occurrences: 5

Context: ...     Dimensionality of the hidden states.         image_size (`int`, *optional*, defaults to 1024):           ...

[View in documentation](modular_sam_hq.py_docs.md)

### `img_url`

Occurrences: 2

Context: ...pretrained("sushmanth/sam_hq_vit_b")          >>> img_url = "https://huggingface.co/datasets/huggingface/do...

[View in documentation](modular_sam_hq.py_docs.md)

### `input_boxes`

Occurrences: 10

Context: ...abels: Optional[torch.LongTensor] = None,         input_boxes: Optional[torch.FloatTensor] = None,         inpu...

[View in documentation](modular_sam_hq.py_docs.md)

### `input_labels`

Occurrences: 6

Context: ...ints: Optional[torch.FloatTensor] = None,         input_labels: Optional[torch.LongTensor] = None,         input...

[View in documentation](modular_sam_hq.py_docs.md)

### `input_masks`

Occurrences: 4

Context: ...oxes: Optional[torch.FloatTensor] = None,         input_masks: Optional[torch.LongTensor] = None,         image...

[View in documentation](modular_sam_hq.py_docs.md)

### `input_points`

Occurrences: 16

Context: ...lues: Optional[torch.FloatTensor] = None,         input_points: Optional[torch.FloatTensor] = None,         inpu...

[View in documentation](modular_sam_hq.py_docs.md)

### `intermediate_embeddings`

Occurrences: 19

Context: ...ng the projection layer to the pooler_output.     intermediate_embeddings (`list(torch.FloatTensor)`, *optional*):         ...

[View in documentation](modular_sam_hq.py_docs.md)

### `iou_head_depth`

Occurrences: 2

Context: ...Segment Anything paper, this is set to 3.         iou_head_depth (`int`, *optional*, defaults to 3):             T...

[View in documentation](modular_sam_hq.py_docs.md)

### `iou_head_hidden_dim`

Occurrences: 2

Context: ... number of layers in the IoU head module.         iou_head_hidden_dim (`int`, *optional*, defaults to 256):            ...

[View in documentation](modular_sam_hq.py_docs.md)

### `iou_pred`

Occurrences: 9

Context: ... torch.cat([masks_sam, masks_hq], dim=2)          iou_pred = self.iou_prediction_head(iou_token_out)        ...

[View in documentation](modular_sam_hq.py_docs.md)

### `iou_pred_sorted`

Occurrences: 2

Context: ...s in descending order and get indices             iou_pred_sorted, sort_indices = torch.sort(iou_pred, dim=2, desce...

[View in documentation](modular_sam_hq.py_docs.md)

### `iou_prediction_head`

Occurrences: 2

Context: ...rks_mlps = nn.ModuleList(mlps_list)          self.iou_prediction_head = SamHQFeedForward(             self.hidden_size,...

[View in documentation](modular_sam_hq.py_docs.md)

### `iou_scores`

Occurrences: 3

Context: ...ize, num_prompts, num_masks, height, width)`.     iou_scores (`torch.FloatTensor` of shape `(batch_size, num_p...

[View in documentation](modular_sam_hq.py_docs.md)

### `iou_token`

Occurrences: 3

Context: ... = config.num_multimask_outputs + 1          self.iou_token = nn.Embedding(1, self.hidden_size)         self....

[View in documentation](modular_sam_hq.py_docs.md)

### `iou_token_out`

Occurrences: 3

Context: ...ve(point_batch_size, 0)          point_embedding, iou_token_out = self.transformer(             point_embeddings=...

[View in documentation](modular_sam_hq.py_docs.md)

### `kernel_size`

Occurrences: 8

Context: ...nspose2d(self.hidden_size, self.hidden_size // 4, kernel_size=2, stride=2)         self.upscale_conv2 = nn.Conv...

[View in documentation](modular_sam_hq.py_docs.md)

### `last_hidden_state`

Occurrences: 2

Context: ...     return SamHQVisionEncoderOutput(             last_hidden_state=hidden_states,             intermediate_embedding...

[View in documentation](modular_sam_hq.py_docs.md)

### `layer_module`

Occurrences: 4

Context: ...        intermediate_embeddings = []          for layer_module in self.layers:             hidden_states = layer...

[View in documentation](modular_sam_hq.py_docs.md)

### `layer_norm_eps`

Occurrences: 1

Context: ...the hidden states in the IoU head module.         layer_norm_eps (`float`, *optional*, defaults to 1e-06):        ...

[View in documentation](modular_sam_hq.py_docs.md)

### `mask_decoder`

Occurrences: 2

Context: ...VisionEncoder(config.vision_config)          self.mask_decoder = SamHQMaskDecoder(config.mask_decoder_config)   ...

[View in documentation](modular_sam_hq.py_docs.md)

### `mask_decoder_attentions`

Occurrences: 2

Context: ...shape `(batch_size, num_prompts, num_masks)`.     mask_decoder_attentions (`torch.FloatTensor`, *optional*):         The at...

[View in documentation](modular_sam_hq.py_docs.md)

### `mask_decoder_config`

Occurrences: 2

Context: ... initialize [`SamHQPromptEncoderConfig`].         mask_decoder_config (Union[`dict`, `SamHQMaskDecoderConfig`], *option...

[View in documentation](modular_sam_hq.py_docs.md)

### `mask_decoder_output`

Occurrences: 3

Context: ...masks,         )          # Predict masks         mask_decoder_output = self.mask_decoder(             image_embeddings...

[View in documentation](modular_sam_hq.py_docs.md)

### `mask_input_channels`

Occurrences: 1

Context: ...     The size (resolution) of each patch.         mask_input_channels (`int`, *optional*, defaults to 16):             ...

[View in documentation](modular_sam_hq.py_docs.md)

### `mask_norm`

Occurrences: 2

Context: ... kernel_size=3, stride=1, padding=1)         self.mask_norm = SamHQLayerNorm(self.hidden_size // 4, data_form...

[View in documentation](modular_sam_hq.py_docs.md)

### `mask_slice`

Occurrences: 6

Context: ...en_out)          if multimask_output:             mask_slice = slice(1, self.num_mask_tokens - 1)             ...

[View in documentation](modular_sam_hq.py_docs.md)

### `mask_token_index`

Occurrences: 4

Context: ..._features          hyper_in_list = []         for mask_token_index in range(self.num_mask_tokens):             if ma...

[View in documentation](modular_sam_hq.py_docs.md)

### `mask_tokens`

Occurrences: 2

Context: ... = nn.Embedding(1, self.hidden_size)         self.mask_tokens = nn.Embedding(self.num_mask_tokens, self.hidden_...

[View in documentation](modular_sam_hq.py_docs.md)

### `mask_tokens_out`

Occurrences: 2

Context: ...u_token_out = point_embedding[:, :, 0, :]         mask_tokens_out = point_embedding[:, :, 1 : (1 + self.num_mask_to...

[View in documentation](modular_sam_hq.py_docs.md)

### `masks_hq`

Occurrences: 5

Context: ...t_batch_size, -1, height, width         )         masks_hq = (hyper_in[:, :, self.num_mask_tokens - 1 :] @ u...

[View in documentation](modular_sam_hq.py_docs.md)

### `masks_sam`

Occurrences: 9

Context: ..., num_channels, height * width         )          masks_sam = (hyper_in[:, :, : self.num_mask_tokens - 1] @ u...

[View in documentation](modular_sam_hq.py_docs.md)

### `mlp_dim`

Occurrences: 1

Context: ...sed inside the `SamHQMaskDecoder` module.         mlp_dim (`int`, *optional*, defaults to 2048):           ...

[View in documentation](modular_sam_hq.py_docs.md)

### `mlps_list`

Occurrences: 3

Context: ...st")         self.activation = nn.GELU()          mlps_list = []         for _ in range(self.num_mask_tokens)...

[View in documentation](modular_sam_hq.py_docs.md)

### `model_doc`

Occurrences: 1

Context: ...ce/documentation-images/resolve/main/transformers/model_doc/sam-car.png"         >>> raw_image = Image.open(r...

[View in documentation](modular_sam_hq.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ...ort torch from torch import nn  from transformers.modeling_outputs import ModelOutput from transformers.utils.generi...

[View in documentation](modular_sam_hq.py_docs.md)

### `modeling_sam`

Occurrences: 1

Context: ...amPromptEncoderConfig, SamVisionConfig from ..sam.modeling_sam import (     SamFeedForward,     SamImageSegmenta...

[View in documentation](modular_sam_hq.py_docs.md)

### `multimask_output`

Occurrences: 8

Context: ...   dense_prompt_embeddings: torch.Tensor,         multimask_output: bool,         hq_token_only: bool,         inter...

[View in documentation](modular_sam_hq.py_docs.md)

### `nb_boxes`

Occurrences: 1

Context: ...oxes must be a 3D tensor. Of shape `batch_size`, `nb_boxes`, `4`."                 f" got {input_boxes.shape...

[View in documentation](modular_sam_hq.py_docs.md)

### `nb_points_per_image`

Occurrences: 1

Context: ...nsor. Of shape `batch_size`, `point_batch_size`, `nb_points_per_image`, `2`."                 f" got {input_points.shap...

[View in documentation](modular_sam_hq.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...der_config)          self.post_init()      @torch.no_grad()     def get_image_embeddings(         self,    ...

[View in documentation](modular_sam_hq.py_docs.md)

### `num_attention_heads`

Occurrences: 1

Context: ...hidden layers in the Transformer encoder.         num_attention_heads (`int`, *optional*, defaults to 8):             N...

[View in documentation](modular_sam_hq.py_docs.md)

### `num_boxes`

Occurrences: 1

Context: ...boxes (`torch.FloatTensor` of shape `(batch_size, num_boxes, 4)`):             Input boxes for the points, th...

[View in documentation](modular_sam_hq.py_docs.md)

### `num_channels`

Occurrences: 6

Context: ...tentions is True.         """         batch_size, num_channels, height, width = image_embeddings.shape         p...

[View in documentation](modular_sam_hq.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...orward) layer in the Transformer encoder.         num_hidden_layers (`int`, *optional*, defaults to 2):             N...

[View in documentation](modular_sam_hq.py_docs.md)

### `num_mask_tokens`

Occurrences: 14

Context: ...tputs = config.num_multimask_outputs         self.num_mask_tokens = config.num_multimask_outputs + 1          self....

[View in documentation](modular_sam_hq.py_docs.md)

### `num_masks`

Occurrences: 6

Context: ....FloatTensor` of shape `(batch_size, num_prompts, num_masks, height, width)`):         The predicted masks fo...

[View in documentation](modular_sam_hq.py_docs.md)

### `num_multimask_outputs`

Occurrences: 4

Context: ...downsampling rate of the attention layer.         num_multimask_outputs (`int`, *optional*, defaults to 3):             T...

[View in documentation](modular_sam_hq.py_docs.md)

### `num_point_embeddings`

Occurrences: 1

Context: ...ls to be fed to the `MaskDecoder` module.         num_point_embeddings (`int`, *optional*, defaults to 4):             T...

[View in documentation](modular_sam_hq.py_docs.md)

### `num_points`

Occurrences: 2

Context: ...oints (`torch.FloatTensor` of shape `(batch_size, num_points, 2)`):             Input 2D spatial points, this ...

[View in documentation](modular_sam_hq.py_docs.md)

### `num_prompts`

Occurrences: 6

Context: ...masks (`torch.FloatTensor` of shape `(batch_size, num_prompts, num_masks, height, width)`):         The predict...

[View in documentation](modular_sam_hq.py_docs.md)

### `ones_like`

Occurrences: 1

Context: ..._labels is None:             input_labels = torch.ones_like(input_points[:, :, :, 0], dtype=torch.int, device...

[View in documentation](modular_sam_hq.py_docs.md)

### `original_sizes`

Occurrences: 1

Context: ...asks(         ...     outputs.pred_masks, inputs["original_sizes"], inputs["reshaped_input_sizes"]         ... )  ...

[View in documentation](modular_sam_hq.py_docs.md)

### `output_attentions`

Occurrences: 2

Context: ... The attention weights from the mask decoder, if `output_attentions=True` was passed during the forward pass.        ...

[View in documentation](modular_sam_hq.py_docs.md)

### `output_channels`

Occurrences: 1

Context: ...dings (`torch.FloatTensor` of shape `(batch_size, output_channels, window_size, window_size)`):             Image e...

[View in documentation](modular_sam_hq.py_docs.md)

### `output_dim`

Occurrences: 1

Context: ...mbeds (`torch.FloatTensor` of shape `(batch_size, output_dim)` *optional* returned when model is initialized w...

[View in documentation](modular_sam_hq.py_docs.md)

### `output_hypernetworks_mlps`

Occurrences: 2

Context: ...den_size, self.hidden_size // 8, 3)]         self.output_hypernetworks_mlps = nn.ModuleList(mlps_list)          self.iou_pred...

[View in documentation](modular_sam_hq.py_docs.md)

### `output_tokens`

Occurrences: 5

Context: ...:             hq_features = embed_encode          output_tokens = torch.cat([self.iou_token.weight, self.mask_tok...

[View in documentation](modular_sam_hq.py_docs.md)

### `patch_embed`

Occurrences: 1

Context: ...cify pixel_values")          hidden_states = self.patch_embed(pixel_values)         if self.pos_embed is not No...

[View in documentation](modular_sam_hq.py_docs.md)

### `patch_size`

Occurrences: 1

Context: ... expected output resolution of the image.         patch_size (`int`, *optional*, defaults to 16):             ...

[View in documentation](modular_sam_hq.py_docs.md)

### `pixel_values`

Occurrences: 21

Context: ...dden_states=False)     def forward(         self, pixel_values: Optional[torch.FloatTensor] = None, **kwargs: Un...

[View in documentation](modular_sam_hq.py_docs.md)

### `point_batch_size`

Occurrences: 17

Context: ...s, height, width = image_embeddings.shape         point_batch_size = sparse_prompt_embeddings.shape[1] if sparse_pro...

[View in documentation](modular_sam_hq.py_docs.md)

### `point_embedding`

Occurrences: 3

Context: ...s.repeat_interleave(point_batch_size, 0)          point_embedding, iou_token_out = self.transformer(             po...

[View in documentation](modular_sam_hq.py_docs.md)

### `point_embeddings`

Occurrences: 3

Context: ... else:             tokens = output_tokens         point_embeddings = tokens.to(self.iou_token.weight.dtype)         ...

[View in documentation](modular_sam_hq.py_docs.md)

### `pooler_output`

Occurrences: 1

Context: ... obtained by applying the projection layer to the pooler_output.     intermediate_embeddings (`list(torch.FloatTe...

[View in documentation](modular_sam_hq.py_docs.md)

### `pos_embed`

Occurrences: 2

Context: ... = self.patch_embed(pixel_values)         if self.pos_embed is not None:             hidden_states = hidden_s...

[View in documentation](modular_sam_hq.py_docs.md)

### `positional_embedding`

Occurrences: 1

Context: ..._load_missing = ["prompt_encoder.shared_embedding.positional_embedding"]      def __init__(self, config):         super(...

[View in documentation](modular_sam_hq.py_docs.md)

### `post_init`

Occurrences: 1

Context: ...Decoder(config.mask_decoder_config)          self.post_init()      @torch.no_grad()     def get_image_embeddi...

[View in documentation](modular_sam_hq.py_docs.md)

### `post_process_masks`

Occurrences: 1

Context: ...# Postprocess masks         >>> masks = processor.post_process_masks(         ...     outputs.pred_masks, inputs["orig...

[View in documentation](modular_sam_hq.py_docs.md)

### `pred_masks`

Occurrences: 2

Context: ...essor.post_process_masks(         ...     outputs.pred_masks, inputs["original_sizes"], inputs["reshaped_input...

[View in documentation](modular_sam_hq.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...t TransformersKwargs, check_model_inputs  from ...processing_utils import Unpack from ...utils import auto_docstring...

[View in documentation](modular_sam_hq.py_docs.md)

### `prompt_encoder`

Occurrences: 2

Context: ...amModel):     _keys_to_ignore_on_load_missing = ["prompt_encoder.shared_embedding.positional_embedding"]      def ...

[View in documentation](modular_sam_hq.py_docs.md)

### `prompt_encoder_config`

Occurrences: 1

Context: ...used to initialize [`SamHQVisionConfig`].         prompt_encoder_config (Union[`dict`, `SamHQPromptEncoderConfig`], *opti...

[View in documentation](modular_sam_hq.py_docs.md)

### `raw_image`

Occurrences: 2

Context: ...n/transformers/model_doc/sam-car.png"         >>> raw_image = Image.open(requests.get(img_url, stream=True).r...

[View in documentation](modular_sam_hq.py_docs.md)

### `repeat_interleave`

Occurrences: 3

Context: ...dings         image_embeddings = image_embeddings.repeat_interleave(point_batch_size, 0)         image_positional_emb...

[View in documentation](modular_sam_hq.py_docs.md)

### `requests`

Occurrences: 2

Context: ...     >>> from PIL import Image         >>> import requests         >>> from transformers import AutoModel, A...

[View in documentation](modular_sam_hq.py_docs.md)

### `reshaped_input_sizes`

Occurrences: 1

Context: ...uts.pred_masks, inputs["original_sizes"], inputs["reshaped_input_sizes"]         ... )         ```         """         i...

[View in documentation](modular_sam_hq.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...ssor(images=raw_image, input_points=input_points, return_tensors="pt")          >>> # Get high-quality segmentatio...

[View in documentation](modular_sam_hq.py_docs.md)

### `sam_hq`

Occurrences: 2

Context: ...uration to that of the SAM_HQ-vit-h     [facebook/sam_hq-vit-huge](https://huggingface.co/facebook/sam_hq-...

[View in documentation](modular_sam_hq.py_docs.md)

### `sam_hq_vit_b`

Occurrences: 2

Context: ... >>> model = AutoModel.from_pretrained("sushmanth/sam_hq_vit_b")         >>> processor = AutoProcessor.from_pret...

[View in documentation](modular_sam_hq.py_docs.md)

### `sam_hq_vit_h`

Occurrences: 2

Context: ...ration to that of the     SAM-HQ-ViT-H [sushmanth/sam_hq_vit_h](https://huggingface.co/sushmanth/sam_hq_vit_h) a...

[View in documentation](modular_sam_hq.py_docs.md)

### `sequence_length`

Occurrences: 1

Context: ...ach element in the list is of shape `(batch_size, sequence_length, hidden_size)`.         This is specific to SAM-H...

[View in documentation](modular_sam_hq.py_docs.md)

### `shared_embedding`

Occurrences: 1

Context: ...keys_to_ignore_on_load_missing = ["prompt_encoder.shared_embedding.positional_embedding"]      def __init__(self, co...

[View in documentation](modular_sam_hq.py_docs.md)

### `sort_indices`

Occurrences: 2

Context: ...rder and get indices             iou_pred_sorted, sort_indices = torch.sort(iou_pred, dim=2, descending=True)   ...

[View in documentation](modular_sam_hq.py_docs.md)

### `sparse_embeddings`

Occurrences: 2

Context: ...e=torch.int, device=input_points.device)          sparse_embeddings, dense_embeddings = self.prompt_encoder(         ...

[View in documentation](modular_sam_hq.py_docs.md)

### `sparse_prompt_embeddings`

Occurrences: 7

Context: ...mage_positional_embeddings: torch.Tensor,         sparse_prompt_embeddings: torch.Tensor,         dense_prompt_embeddings: t...

[View in documentation](modular_sam_hq.py_docs.md)

### `super_kwargs`

Occurrences: 2

Context: ...t__(         self,         vit_dim=768,         **super_kwargs,     ):         super().__init__(**super_kwargs) ...

[View in documentation](modular_sam_hq.py_docs.md)

### `target_embedding`

Occurrences: 8

Context: ...imilarity: Optional[torch.Tensor] = None,         target_embedding: Optional[torch.Tensor] = None,     ) -> SamHQMMa...

[View in documentation](modular_sam_hq.py_docs.md)

### `tie_last_hidden_states`

Occurrences: 1

Context: ...HQVisionAttention,     }      @check_model_inputs(tie_last_hidden_states=False)     def forward(         self, pixel_value...

[View in documentation](modular_sam_hq.py_docs.md)

### `torch`

Occurrences: 59

Context: ...aclass from typing import Optional, Union  import torch from torch import nn  from transformers.modeling_...

[View in documentation](modular_sam_hq.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...l, Union  import torch from torch import nn  from transformers.modeling_outputs import ModelOutput from transfor...

[View in documentation](modular_sam_hq.py_docs.md)

### `transformers.modeling_outputs`

Occurrences: 1

Context: ...l, Union  import torch from torch import nn  from transformers.modeling_outputs import ModelOutput from transformers.utils.generi...

[View in documentation](modular_sam_hq.py_docs.md)

### `transformers.utils.generic`

Occurrences: 1

Context: ...sformers.modeling_outputs import ModelOutput from transformers.utils.generic import TransformersKwargs, check_model_inputs  fr...

[View in documentation](modular_sam_hq.py_docs.md)

### `typing`

Occurrences: 1

Context: ...e License. from dataclasses import dataclass from typing import Optional, Union  import torch from torch i...

[View in documentation](modular_sam_hq.py_docs.md)

### `upscale_layer_norm`

Occurrences: 2

Context: ..._size // 8, kernel_size=2, stride=2)         self.upscale_layer_norm = SamHQLayerNorm(self.hidden_size // 4, data_form...

[View in documentation](modular_sam_hq.py_docs.md)

### `upscaled_embedding`

Occurrences: 10

Context: ...e, num_channels, height, width         )          upscaled_embedding = self.upscale_conv1(image_embeddings)         up...

[View in documentation](modular_sam_hq.py_docs.md)

### `upscaled_embedding_hq`

Occurrences: 10

Context: ...(self.upscale_conv2(upscaled_embedding))          upscaled_embedding_hq = self.mask_conv1(upscaled_embedding)         ups...

[View in documentation](modular_sam_hq.py_docs.md)

### `vision`

Occurrences: 4

Context: ...ccording to the specified arguments, defining the vision model, prompt-encoder model and mask decoder     ...

[View in documentation](modular_sam_hq.py_docs.md)

### `vision_attentions`

Occurrences: 1

Context: ...f pixel_values is not None else None,             vision_attentions=vision_outputs.attentions if pixel_values is not ...

[View in documentation](modular_sam_hq.py_docs.md)

### `vision_config`

Occurrences: 2

Context: ...Config`] for more information.      Args:         vision_config (Union[`dict`, `SamHQVisionConfig`], *optional*):...

[View in documentation](modular_sam_hq.py_docs.md)

### `vision_encoder`

Occurrences: 3

Context: ...g):         super().__init__(config)         self.vision_encoder = SamHQVisionEncoder(config.vision_config)       ...

[View in documentation](modular_sam_hq.py_docs.md)

### `vision_hidden_states`

Occurrences: 1

Context: ...   pred_masks=mask_decoder_output[0],             vision_hidden_states=vision_outputs.hidden_states if pixel_values is n...

[View in documentation](modular_sam_hq.py_docs.md)

### `vision_output`

Occurrences: 3

Context: ...           Input pixel values         """         vision_output = self.vision_encoder(pixel_values=pixel_values) ...

[View in documentation](modular_sam_hq.py_docs.md)

### `vision_outputs`

Occurrences: 5

Context: ...         if pixel_values is not None:             vision_outputs = self.vision_encoder(pixel_values, **kwargs)    ...

[View in documentation](modular_sam_hq.py_docs.md)

### `vit_dim`

Occurrences: 5

Context: ...n used by the layer normalization layers.         vit_dim (`int`, *optional*, defaults to 768):            ...

[View in documentation](modular_sam_hq.py_docs.md)

### `vit_features`

Occurrences: 2

Context: ...gs) > 0          if has_intermediate:             vit_features = intermediate_embeddings[0].permute(0, 3, 1, 2)....

[View in documentation](modular_sam_hq.py_docs.md)

### `window_size`

Occurrences: 4

Context: ...owed blocks             if hasattr(layer_module, "window_size") and layer_module.window_size == 0:             ...

[View in documentation](modular_sam_hq.py_docs.md)

### `with_projection`

Occurrences: 1

Context: ...ptional* returned when model is initialized with `with_projection=True`):         The image embeddings obtained by ...

[View in documentation](modular_sam_hq.py_docs.md)

