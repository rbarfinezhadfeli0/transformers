# Keywords: modeling_sam_hq.py

**File**: `src/transformers/models/sam_hq/modeling_sam_hq.py`
**Keywords extracted**: 328

---

## Keyword Index

### `ACT2FN`

Occurrences: 3

Context: ...initialization as init from ...activations import ACT2FN from ...modeling_layers import GradientCheckpoint...

[View in documentation](modeling_sam_hq.py_docs.md)

### `ALL_ATTENTION_FUNCTIONS`

Occurrences: 2

Context: ...ort BaseModelOutput from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import ...

[View in documentation](modeling_sam_hq.py_docs.md)

### `AutoModel`

Occurrences: 2

Context: ...ort requests         >>> from transformers import AutoModel, AutoProcessor          >>> model = AutoModel.fro...

[View in documentation](modeling_sam_hq.py_docs.md)

### `AutoProcessor`

Occurrences: 2

Context: ...s         >>> from transformers import AutoModel, AutoProcessor          >>> model = AutoModel.from_pretrained("s...

[View in documentation](modeling_sam_hq.py_docs.md)

### `BaseModelOutput`

Occurrences: 2

Context: ...heckpointingLayer from ...modeling_outputs import BaseModelOutput from ...modeling_utils import ALL_ATTENTION_FUNCT...

[View in documentation](modeling_sam_hq.py_docs.md)

### `Callable`

Occurrences: 2

Context: ...e. import collections from collections.abc import Callable from dataclasses import dataclass from typing imp...

[View in documentation](modeling_sam_hq.py_docs.md)

### `FloatTensor`

Occurrences: 48

Context: ...t(ModelOutput):     r"""     image_embeds (`torch.FloatTensor` of shape `(batch_size, output_dim)` *optional* r...

[View in documentation](modeling_sam_hq.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ...ions import ACT2FN from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutput f...

[View in documentation](modeling_sam_hq.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...🚨🚨🚨🚨🚨 # coding=utf-8 # Copyright 2025 Google Inc. HuggingFace Inc. team. All rights reserved. # # # Licensed un...

[View in documentation](modeling_sam_hq.py_docs.md)

### `Image`

Occurrences: 3

Context: ...hannels, window_size, window_size)`):             Image embeddings, this is used by the mask decder to ge...

[View in documentation](modeling_sam_hq.py_docs.md)

### `LayerNorm`

Occurrences: 9

Context: ... super().__init__()         self.layer_norm1 = nn.LayerNorm(config.hidden_size, eps=config.layer_norm_eps)   ...

[View in documentation](modeling_sam_hq.py_docs.md)

### `LongTensor`

Occurrences: 7

Context: ...sor] = None,         input_labels: Optional[torch.LongTensor] = None,         input_boxes: Optional[torch.Floa...

[View in documentation](modeling_sam_hq.py_docs.md)

### `ModelOutput`

Occurrences: 4

Context: ...or, nn  from transformers.modeling_outputs import ModelOutput from transformers.utils.generic import OutputReco...

[View in documentation](modeling_sam_hq.py_docs.md)

### `ModuleList`

Occurrences: 5

Context: ...        )             )          self.layers = nn.ModuleList()         for i in range(config.num_hidden_layers...

[View in documentation](modeling_sam_hq.py_docs.md)

### `NotImplementedError`

Occurrences: 1

Context: ...nnels_last", "channels_first"]:             raise NotImplementedError(f"Unsupported data format: {data_format}")       ...

[View in documentation](modeling_sam_hq.py_docs.md)

### `Optional`

Occurrences: 45

Context: ...m dataclasses import dataclass from typing import Optional, Union  import numpy as np import torch import to...

[View in documentation](modeling_sam_hq.py_docs.md)

### `OutputRecorder`

Occurrences: 2

Context: ...odelOutput from transformers.utils.generic import OutputRecorder, TransformersKwargs, check_model_inputs  from ......

[View in documentation](modeling_sam_hq.py_docs.md)

### `PreTrainedModel`

Occurrences: 3

Context: ......modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...ut...

[View in documentation](modeling_sam_hq.py_docs.md)

### `SamHQ`

Occurrences: 1

Context: ...g(     custom_intro="""     The vision model from SamHQ without any head or projection on top.     """ ) ...

[View in documentation](modeling_sam_hq.py_docs.md)

### `SamHQAttention`

Occurrences: 6

Context: ...s()      return attn_output, attn_weights   class SamHQAttention(nn.Module):     """     SAM_HQ's attention layer ...

[View in documentation](modeling_sam_hq.py_docs.md)

### `SamHQConfig`

Occurrences: 3

Context: ...string, logging from .configuration_sam_hq import SamHQConfig, SamHQMaskDecoderConfig, SamHQPromptEncoderConfig...

[View in documentation](modeling_sam_hq.py_docs.md)

### `SamHQFeedForward`

Occurrences: 4

Context: ...ttn(queries)         return queries, keys   class SamHQFeedForward(nn.Module):     def __init__(         self, input...

[View in documentation](modeling_sam_hq.py_docs.md)

### `SamHQImageSegmentationOutput`

Occurrences: 2

Context: ...r Segment-Anything model's output     """ ) class SamHQImageSegmentationOutput(ModelOutput):     r"""     iou_scores (`torch.Flo...

[View in documentation](modeling_sam_hq.py_docs.md)

### `SamHQLayerNorm`

Occurrences: 9

Context: ...el_size=1, bias=False)         self.layer_norm1 = SamHQLayerNorm(config.output_channels, data_format="channels_fir...

[View in documentation](modeling_sam_hq.py_docs.md)

### `SamHQMLPBlock`

Occurrences: 3

Context: ...         return attn_output, attn_weights   class SamHQMLPBlock(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_sam_hq.py_docs.md)

### `SamHQMaskDecoder`

Occurrences: 2

Context: ...dden_states)         return hidden_states   class SamHQMaskDecoder(nn.Module):     def __init__(self, config: SamHQM...

[View in documentation](modeling_sam_hq.py_docs.md)

### `SamHQMaskEmbedding`

Occurrences: 2

Context: ...inates), torch.cos(coordinates)], dim=-1)   class SamHQMaskEmbedding(nn.Module):     def __init__(self, config: SamHQP...

[View in documentation](modeling_sam_hq.py_docs.md)

### `SamHQModel`

Occurrences: 2

Context: ...l 2D location and bounding boxes.     """ ) class SamHQModel(SamHQPreTrainedModel):     input_modalities = ["i...

[View in documentation](modeling_sam_hq.py_docs.md)

### `SamHQPatchEmbeddings`

Occurrences: 2

Context: ...            init.zeros_(module.pos_embed)   class SamHQPatchEmbeddings(nn.Module):     """     This class turns `pixel_v...

[View in documentation](modeling_sam_hq.py_docs.md)

### `SamHQPositionalEmbedding`

Occurrences: 3

Context: ...lf.vision_encoder(pixel_values, **kwargs)   class SamHQPositionalEmbedding(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_sam_hq.py_docs.md)

### `SamHQPreTrainedModel`

Occurrences: 5

Context: ...     return hidden_states   @auto_docstring class SamHQPreTrainedModel(PreTrainedModel):     config: SamHQConfig     bas...

[View in documentation](modeling_sam_hq.py_docs.md)

### `SamHQPromptEncoder`

Occurrences: 2

Context: ...n_states)         return dense_embeddings   class SamHQPromptEncoder(nn.Module):     def __init__(self, config: SamHQC...

[View in documentation](modeling_sam_hq.py_docs.md)

### `SamHQTwoWayAttentionBlock`

Occurrences: 3

Context: ...         return attn_output, attn_weights   class SamHQTwoWayAttentionBlock(nn.Module):     def __init__(self, config, attent...

[View in documentation](modeling_sam_hq.py_docs.md)

### `SamHQTwoWayTransformer`

Occurrences: 2

Context: ...s)         return queries, keys, attn_out   class SamHQTwoWayTransformer(nn.Module):     def __init__(self, config: SamHQM...

[View in documentation](modeling_sam_hq.py_docs.md)

### `SamHQVisionAttention`

Occurrences: 6

Context: ...nal[tuple[torch.FloatTensor, ...]] = None   class SamHQVisionAttention(nn.Module):     """Multi-head Attention block wit...

[View in documentation](modeling_sam_hq.py_docs.md)

### `SamHQVisionEncoder`

Occurrences: 4

Context: ...module.rel_pos_w)         elif isinstance(module, SamHQVisionEncoder):             if self.config.use_abs_pos:        ...

[View in documentation](modeling_sam_hq.py_docs.md)

### `SamHQVisionEncoderOutput`

Occurrences: 4

Context: ...n     layer to the pooler_output.     """ ) class SamHQVisionEncoderOutput(ModelOutput):     r"""     image_embeds (`torch.F...

[View in documentation](modeling_sam_hq.py_docs.md)

### `SamHQVisionLayer`

Occurrences: 3

Context: ...,     "sdpa": SamHQVisionSdpaAttention, }   class SamHQVisionLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_sam_hq.py_docs.md)

### `SamHQVisionModel`

Occurrences: 2

Context: ...ut any head or projection on top.     """ ) class SamHQVisionModel(SamHQPreTrainedModel):     config: SamHQVisionCon...

[View in documentation](modeling_sam_hq.py_docs.md)

### `SamHQVisionNeck`

Occurrences: 2

Context: ...ute(0, 2, 3, 1)         return embeddings   class SamHQVisionNeck(nn.Module):     def __init__(self, config: SamHQV...

[View in documentation](modeling_sam_hq.py_docs.md)

### `SamHQVisionSdpaAttention`

Occurrences: 2

Context: ...dden_states)         return hidden_states   class SamHQVisionSdpaAttention(SamHQVisionAttention):     """     Multi-head Att...

[View in documentation](modeling_sam_hq.py_docs.md)

### `Tensor`

Occurrences: 82

Context: ...import torch.nn.functional as F from torch import Tensor, nn  from transformers.modeling_outputs import Mo...

[View in documentation](modeling_sam_hq.py_docs.md)

### `TransformersKwargs`

Occurrences: 7

Context: ...transformers.utils.generic import OutputRecorder, TransformersKwargs, check_model_inputs  from ... import initializati...

[View in documentation](modeling_sam_hq.py_docs.md)

### `Unpack`

Occurrences: 7

Context: ..., PreTrainedModel from ...processing_utils import Unpack from ...utils import auto_docstring, logging from...

[View in documentation](modeling_sam_hq.py_docs.md)

### `ValueError`

Occurrences: 12

Context: ...     if input_size is None:                 raise ValueError("Input size must be provided if using relative po...

[View in documentation](modeling_sam_hq.py_docs.md)

### `__init__`

Occurrences: 36

Context: ...ck with relative position embeddings."""      def __init__(self, config, window_size):         super().__ini...

[View in documentation](modeling_sam_hq.py_docs.md)

### `_embed_boxes`

Occurrences: 2

Context: ...       )          return point_embedding      def _embed_boxes(self, boxes: torch.Tensor) -> torch.Tensor:      ...

[View in documentation](modeling_sam_hq.py_docs.md)

### `_embed_points`

Occurrences: 2

Context: ...ed = nn.Embedding(1, config.hidden_size)      def _embed_points(self, points: torch.Tensor, labels: torch.Tensor,...

[View in documentation](modeling_sam_hq.py_docs.md)

### `_init_weights`

Occurrences: 2

Context: ...upports_sdpa = True      @torch.no_grad()     def _init_weights(self, module: nn.Module):         super()._init_w...

[View in documentation](modeling_sam_hq.py_docs.md)

### `_recombine_heads`

Occurrences: 2

Context: ...    return hidden_states.transpose(1, 2)      def _recombine_heads(self, hidden_states: Tensor, point_batch_size: in...

[View in documentation](modeling_sam_hq.py_docs.md)

### `_separate_heads`

Occurrences: 4

Context: ...en_size)          self.is_causal = False      def _separate_heads(self, hidden_states: Tensor, num_attention_heads:...

[View in documentation](modeling_sam_hq.py_docs.md)

### `attention_downsample_rate`

Occurrences: 5

Context: ...fig.hidden_size          downsample_rate = config.attention_downsample_rate if downsample_rate is None else downsample_rate  ...

[View in documentation](modeling_sam_hq.py_docs.md)

### `attention_dropout`

Occurrences: 1

Context: ...le = head_dim**-0.5         self.dropout = config.attention_dropout          self.qkv = nn.Linear(config.hidden_size,...

[View in documentation](modeling_sam_hq.py_docs.md)

### `attention_interface`

Occurrences: 3

Context: ...ttention_heads)          # SamHQAttention         attention_interface: Callable = eager_attention_forward         if se...

[View in documentation](modeling_sam_hq.py_docs.md)

### `attention_mask`

Occurrences: 4

Context: ...  key: torch.Tensor,     value: torch.Tensor,     attention_mask: Optional[torch.Tensor],     scaling: float,     ...

[View in documentation](modeling_sam_hq.py_docs.md)

### `attention_similarity`

Occurrences: 16

Context: ...      key: Tensor,         value: Tensor,         attention_similarity: Optional[Tensor] = None,         **kwargs: Unpac...

[View in documentation](modeling_sam_hq.py_docs.md)

### `attn_bias`

Occurrences: 3

Context: ...ion_heads, height * width, -1).unbind(0)          attn_bias = None         if self.use_rel_pos:             d...

[View in documentation](modeling_sam_hq.py_docs.md)

### `attn_implementation`

Occurrences: 1

Context: ...If you want to get attention weights, please set `attn_implementation='eager'` when loading the model."             )  ...

[View in documentation](modeling_sam_hq.py_docs.md)

### `attn_mask`

Occurrences: 1

Context: ...l.scaled_dot_product_attention(query, key, value, attn_mask=attn_bias)          attn_output = (             a...

[View in documentation](modeling_sam_hq.py_docs.md)

### `attn_out`

Occurrences: 9

Context: ...ery = queries + query_point_embedding             attn_out, _ = self.self_attn(query=query, key=query, value...

[View in documentation](modeling_sam_hq.py_docs.md)

### `attn_output`

Occurrences: 22

Context: ... p=self.dropout, training=self.training)          attn_output = (attn_probs @ value).reshape(batch_size, self.n...

[View in documentation](modeling_sam_hq.py_docs.md)

### `attn_probs`

Occurrences: 2

Context: ...e=torch.float32, dim=-1).to(query.dtype)          attn_probs = nn.functional.dropout(attn_weights, p=self.drop...

[View in documentation](modeling_sam_hq.py_docs.md)

### `attn_weights`

Occurrences: 20

Context: ...ion_heads, height * width, -1).unbind(0)          attn_weights = (query * self.scale) @ key.transpose(-2, -1)   ...

[View in documentation](modeling_sam_hq.py_docs.md)

### `auto_docstring`

Occurrences: 8

Context: ...ocessing_utils import Unpack from ...utils import auto_docstring, logging from .configuration_sam_hq import SamHQC...

[View in documentation](modeling_sam_hq.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...del(PreTrainedModel):     config: SamHQConfig     base_model_prefix = "sam_hq"     main_input_name = "pixel_values"  ...

[View in documentation](modeling_sam_hq.py_docs.md)

### `batch_size`

Occurrences: 80

Context: ...     image_embeds (`torch.FloatTensor` of shape `(batch_size, output_dim)` *optional* returned when model is i...

[View in documentation](modeling_sam_hq.py_docs.md)

### `box_batch_size`

Occurrences: 3

Context: ...nt_batch_size = input_points.shape[1]             box_batch_size = input_boxes.shape[1]             if point_batch...

[View in documentation](modeling_sam_hq.py_docs.md)

### `box_embeddings`

Occurrences: 3

Context: ...    batch_size = input_boxes.shape[0]             box_embeddings = self._embed_boxes(input_boxes)             if s...

[View in documentation](modeling_sam_hq.py_docs.md)

### `c_per_head`

Occurrences: 4

Context: ..., n_tokens, channel = hidden_states.shape         c_per_head = channel // num_attention_heads         hidden_s...

[View in documentation](modeling_sam_hq.py_docs.md)

### `certain`

Occurrences: 1

Context: ... A list of intermediate embeddings collected from certain blocks within the model, typically those without ...

[View in documentation](modeling_sam_hq.py_docs.md)

### `channels_first`

Occurrences: 12

Context: ...mHQLayerNorm(config.output_channels, data_format="channels_first")         self.conv2 = nn.Conv2d(config.output_ch...

[View in documentation](modeling_sam_hq.py_docs.md)

### `channels_last`

Occurrences: 4

Context: ...    r"""LayerNorm that supports two data formats: channels_last (default) or channels_first.     The ordering of ...

[View in documentation](modeling_sam_hq.py_docs.md)

### `check_model_inputs`

Occurrences: 3

Context: ...eneric import OutputRecorder, TransformersKwargs, check_model_inputs  from ... import initialization as init from ...a...

[View in documentation](modeling_sam_hq.py_docs.md)

### `class`

Occurrences: 25

Context: ...ss @auto_docstring(     custom_intro="""     Base class for sam_hq vision model's outputs that also conta...

[View in documentation](modeling_sam_hq.py_docs.md)

### `collections`

Occurrences: 4

Context: ...sions and # limitations under the License. import collections from collections.abc import Callable from datacla...

[View in documentation](modeling_sam_hq.py_docs.md)

### `collections.abc`

Occurrences: 3

Context: ...ations under the License. import collections from collections.abc import Callable from dataclasses import dataclass...

[View in documentation](modeling_sam_hq.py_docs.md)

### `compress_vit_norm`

Occurrences: 2

Context: ...idden_size, kernel_size=2, stride=2)         self.compress_vit_norm = SamHQLayerNorm(self.hidden_size, data_format="c...

[View in documentation](modeling_sam_hq.py_docs.md)

### `compressed_vit_features`

Occurrences: 6

Context: ...encode)          if has_intermediate:             compressed_vit_features = self.compress_vit_conv1(vit_features)          ...

[View in documentation](modeling_sam_hq.py_docs.md)

### `configuration_sam_hq`

Occurrences: 1

Context: ...rom ...utils import auto_docstring, logging from .configuration_sam_hq import SamHQConfig, SamHQMaskDecoderConfig, SamHQ...

[View in documentation](modeling_sam_hq.py_docs.md)

### `corner_embedding`

Occurrences: 4

Context: ....input_image_size, self.input_image_size)         corner_embedding = self.shared_embedding(coords, input_shape)     ...

[View in documentation](modeling_sam_hq.py_docs.md)

### `cross_attn_image_to_token`

Occurrences: 2

Context: ...idden_size, eps=self.layer_norm_eps)         self.cross_attn_image_to_token = SamHQAttention(config, downsample_rate=attentio...

[View in documentation](modeling_sam_hq.py_docs.md)

### `cross_attn_token_to_image`

Occurrences: 2

Context: ...dden_size, eps=self.layer_norm_eps)          self.cross_attn_token_to_image = SamHQAttention(config, downsample_rate=attentio...

[View in documentation](modeling_sam_hq.py_docs.md)

### `current_mlp`

Occurrences: 3

Context: ...index < self.num_mask_tokens - 1:                 current_mlp = self.output_hypernetworks_mlps[mask_token_index...

[View in documentation](modeling_sam_hq.py_docs.md)

### `custom_intro`

Occurrences: 4

Context: ...ogger(__name__)   @dataclass @auto_docstring(     custom_intro="""     Base class for sam_hq vision model's outp...

[View in documentation](modeling_sam_hq.py_docs.md)

### `data_format`

Occurrences: 14

Context: ...er_norm1 = SamHQLayerNorm(config.output_channels, data_format="channels_first")         self.conv2 = nn.Conv2d(...

[View in documentation](modeling_sam_hq.py_docs.md)

### `dataclass`

Occurrences: 4

Context: ...tions.abc import Callable from dataclasses import dataclass from typing import Optional, Union  import numpy ...

[View in documentation](modeling_sam_hq.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...ections from collections.abc import Callable from dataclasses import dataclass from typing import Optional, Uni...

[View in documentation](modeling_sam_hq.py_docs.md)

### `decomposed_rel_pos`

Occurrences: 11

Context: ...height, key_width).          Returns:             decomposed_rel_pos (`torch.Tensor`):                 decomposed rela...

[View in documentation](modeling_sam_hq.py_docs.md)

### `dense_embeddings`

Occurrences: 7

Context: ...n_states = self.activation(hidden_states)         dense_embeddings = self.conv3(hidden_states)         return dense_...

[View in documentation](modeling_sam_hq.py_docs.md)

### `dense_prompt_embeddings`

Occurrences: 4

Context: ...  sparse_prompt_embeddings: torch.Tensor,         dense_prompt_embeddings: torch.Tensor,         multimask_output: bool,   ...

[View in documentation](modeling_sam_hq.py_docs.md)

### `downsample_rate`

Occurrences: 8

Context: ...  values.     """      def __init__(self, config, downsample_rate=None):         super().__init__()         self.co...

[View in documentation](modeling_sam_hq.py_docs.md)

### `eager_attention_forward`

Occurrences: 2

Context: ...).forward(features)         return features   def eager_attention_forward(     module: nn.Module,     query: torch.Tensor, ...

[View in documentation](modeling_sam_hq.py_docs.md)

### `embed_encode`

Occurrences: 7

Context: ...ings[0].permute(0, 3, 1, 2).contiguous()          embed_encode = self.encoder_conv1(image_embeddings)         em...

[View in documentation](modeling_sam_hq.py_docs.md)

### `encoder_norm`

Occurrences: 2

Context: ..._size // 4, kernel_size=2, stride=2)         self.encoder_norm = SamHQLayerNorm(self.hidden_size // 4, data_form...

[View in documentation](modeling_sam_hq.py_docs.md)

### `final_attn_token_to_image`

Occurrences: 2

Context: ...fig, skip_first_layer_pe=(i == 0)))          self.final_attn_token_to_image = SamHQAttention(config)         self.layer_norm_...

[View in documentation](modeling_sam_hq.py_docs.md)

### `forward`

Occurrences: 22

Context: ...if `output_attentions=True` was passed during the forward pass.         This is specific to SAM-HQ and not ...

[View in documentation](modeling_sam_hq.py_docs.md)

### `from`

Occurrences: 27

Context: ...#           This file was automatically generated from src/transformers/models/sam_hq/modular_sam_hq.py....

[View in documentation](modeling_sam_hq.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...del, AutoProcessor          >>> model = AutoModel.from_pretrained("sushmanth/sam_hq_vit_b")         >>> processor =...

[View in documentation](modeling_sam_hq.py_docs.md)

### `get_decomposed_rel_pos`

Occurrences: 3

Context: ... rel_pos_resized[relative_coords.long()]      def get_decomposed_rel_pos(         self,         query: torch.Tensor,      ...

[View in documentation](modeling_sam_hq.py_docs.md)

### `get_image_embeddings`

Occurrences: 2

Context: ...el x height x width      @torch.no_grad()     def get_image_embeddings(         self,         pixel_values,     ):      ...

[View in documentation](modeling_sam_hq.py_docs.md)

### `get_image_wide_positional_embeddings`

Occurrences: 2

Context: ...lf.vision_encoder.get_input_embeddings()      def get_image_wide_positional_embeddings(self):         size = self.config.prompt_encoder_...

[View in documentation](modeling_sam_hq.py_docs.md)

### `get_input_embeddings`

Occurrences: 4

Context: ...     self.gradient_checkpointing = False      def get_input_embeddings(self):         return self.patch_embed      @chec...

[View in documentation](modeling_sam_hq.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...coderConfig, SamHQVisionConfig   logger = logging.get_logger(__name__)   @dataclass @auto_docstring(     custo...

[View in documentation](modeling_sam_hq.py_docs.md)

### `get_prompt_embeddings`

Occurrences: 1

Context: ...rmediate_embeddings      @torch.no_grad()     def get_prompt_embeddings(         self,         input_points: Optional[tor...

[View in documentation](modeling_sam_hq.py_docs.md)

### `get_rel_pos`

Occurrences: 3

Context: ....zeros(2 * input_size[1] - 1, head_dim))      def get_rel_pos(self, q_size: int, k_size: int, rel_pos: torch.Te...

[View in documentation](modeling_sam_hq.py_docs.md)

### `global_attn_indexes`

Occurrences: 1

Context: ...window_size=config.window_size if i not in config.global_attn_indexes else 0,             )             self.layers.app...

[View in documentation](modeling_sam_hq.py_docs.md)

### `gradient_checkpointing`

Occurrences: 1

Context: ...self.neck = SamHQVisionNeck(config)          self.gradient_checkpointing = False      def get_input_embeddings(self):     ...

[View in documentation](modeling_sam_hq.py_docs.md)

### `has_intermediate`

Occurrences: 3

Context: ...rse_prompt_embeddings is not None else 1          has_intermediate = intermediate_embeddings is not None and len(int...

[View in documentation](modeling_sam_hq.py_docs.md)

### `head_dim`

Occurrences: 4

Context: ...ention_heads = config.num_attention_heads         head_dim = config.hidden_size // config.num_attention_head...

[View in documentation](modeling_sam_hq.py_docs.md)

### `hidden_act`

Occurrences: 2

Context: ...fig.hidden_size)         self.act = ACT2FN[config.hidden_act]      def forward(self, hidden_states: torch.Tens...

[View in documentation](modeling_sam_hq.py_docs.md)

### `hidden_dim`

Occurrences: 5

Context: ...:     def __init__(         self, input_dim: int, hidden_dim: int, output_dim: int, num_layers: int, sigmoid_o...

[View in documentation](modeling_sam_hq.py_docs.md)

### `hidden_size`

Occurrences: 70

Context: ...e list is of shape `(batch_size, sequence_length, hidden_size)`.         This is specific to SAM-HQ and not pre...

[View in documentation](modeling_sam_hq.py_docs.md)

### `hidden_states`

Occurrences: 106

Context: ...den_state: Optional[torch.FloatTensor] = None     hidden_states: Optional[tuple[torch.FloatTensor, ...]] = None  ...

[View in documentation](modeling_sam_hq.py_docs.md)

### `hq_features`

Occurrences: 9

Context: ...s_vit_conv2(compressed_vit_features)              hq_features = embed_encode + compressed_vit_features         ...

[View in documentation](modeling_sam_hq.py_docs.md)

### `hq_mask_mlp`

Occurrences: 2

Context: ... = nn.Embedding(1, self.hidden_size)         self.hq_mask_mlp = SamHQFeedForward(self.hidden_size, self.hidden_...

[View in documentation](modeling_sam_hq.py_docs.md)

### `hq_token`

Occurrences: 2

Context: ...ns, config.iou_head_depth         )          self.hq_token = nn.Embedding(1, self.hidden_size)         self....

[View in documentation](modeling_sam_hq.py_docs.md)

### `hq_token_only`

Occurrences: 8

Context: ...h.Tensor,         multimask_output: bool,         hq_token_only: bool,         intermediate_embeddings: Optional[...

[View in documentation](modeling_sam_hq.py_docs.md)

### `hyper_in`

Occurrences: 3

Context: ..._tokens_out[:, :, mask_token_index, :])]          hyper_in = torch.stack(hyper_in_list, dim=2)         _, nu...

[View in documentation](modeling_sam_hq.py_docs.md)

### `hyper_in_list`

Occurrences: 3

Context: ...hq = upscaled_embedding_hq + hq_features          hyper_in_list = []         for mask_token_index in range(self.n...

[View in documentation](modeling_sam_hq.py_docs.md)

### `image_embedding`

Occurrences: 1

Context: ...         raise ValueError("You have to specify an image_embedding")          image_embeddings = image_embeddings.fl...

[View in documentation](modeling_sam_hq.py_docs.md)

### `image_embedding_size`

Occurrences: 6

Context: ...nn.Embedding(1, config.hidden_size)          self.image_embedding_size = (config.image_embedding_size, config.image_embe...

[View in documentation](modeling_sam_hq.py_docs.md)

### `image_embeddings`

Occurrences: 32

Context: ...  self,         point_embeddings: Tensor,         image_embeddings: Tensor,         image_positional_embeddings: Ten...

[View in documentation](modeling_sam_hq.py_docs.md)

### `image_embeds`

Occurrences: 2

Context: ...mHQVisionEncoderOutput(ModelOutput):     r"""     image_embeds (`torch.FloatTensor` of shape `(batch_size, outpu...

[View in documentation](modeling_sam_hq.py_docs.md)

### `image_positional_embedding`

Occurrences: 1

Context: ...he embeddings from the image encoder.             image_positional_embedding (`torch.Tensor`):                 Positional enco...

[View in documentation](modeling_sam_hq.py_docs.md)

### `image_positional_embeddings`

Occurrences: 15

Context: ...Tensor,         image_embeddings: Tensor,         image_positional_embeddings: Tensor,         attention_similarity: Tensor,   ...

[View in documentation](modeling_sam_hq.py_docs.md)

### `image_size`

Occurrences: 28

Context: ...it__()         input_size = (             (config.image_size // config.patch_size, config.image_size // config...

[View in documentation](modeling_sam_hq.py_docs.md)

### `img_url`

Occurrences: 2

Context: ...pretrained("sushmanth/sam_hq_vit_b")          >>> img_url = "https://huggingface.co/datasets/huggingface/do...

[View in documentation](modeling_sam_hq.py_docs.md)

### `initialization`

Occurrences: 1

Context: ...ormersKwargs, check_model_inputs  from ... import initialization as init from ...activations import ACT2FN from .....

[View in documentation](modeling_sam_hq.py_docs.md)

### `input_boxes`

Occurrences: 19

Context: ...    input_labels: Optional[torch.Tensor],         input_boxes: Optional[torch.Tensor],         input_masks: Opt...

[View in documentation](modeling_sam_hq.py_docs.md)

### `input_coords`

Occurrences: 2

Context: ...2, config.num_pos_feats)))      def forward(self, input_coords, input_shape=None):         """Positionally encod...

[View in documentation](modeling_sam_hq.py_docs.md)

### `input_dim`

Occurrences: 2

Context: ...rward(nn.Module):     def __init__(         self, input_dim: int, hidden_dim: int, output_dim: int, num_layer...

[View in documentation](modeling_sam_hq.py_docs.md)

### `input_image_size`

Occurrences: 5

Context: ...g_size, config.image_embedding_size)         self.input_image_size = config.image_size          self.point_embed = n...

[View in documentation](modeling_sam_hq.py_docs.md)

### `input_labels`

Occurrences: 13

Context: ...ional[tuple[torch.Tensor, torch.Tensor]],         input_labels: Optional[torch.Tensor],         input_boxes: Opt...

[View in documentation](modeling_sam_hq.py_docs.md)

### `input_masks`

Occurrences: 11

Context: ...     input_boxes: Optional[torch.Tensor],         input_masks: Optional[torch.Tensor],     ) -> tuple[torch.Ten...

[View in documentation](modeling_sam_hq.py_docs.md)

### `input_modalities`

Occurrences: 2

Context: ..."sam_hq"     main_input_name = "pixel_values"     input_modalities = "image"     _no_split_modules = ["SamHQVisionAt...

[View in documentation](modeling_sam_hq.py_docs.md)

### `input_points`

Occurrences: 24

Context: ...embedding      def forward(         self,         input_points: Optional[tuple[torch.Tensor, torch.Tensor]],    ...

[View in documentation](modeling_sam_hq.py_docs.md)

### `input_shape`

Occurrences: 8

Context: ...pos_feats)))      def forward(self, input_coords, input_shape=None):         """Positionally encode points that...

[View in documentation](modeling_sam_hq.py_docs.md)

### `input_size`

Occurrences: 4

Context: ... window_size):         super().__init__()         input_size = (             (config.image_size // config.patc...

[View in documentation](modeling_sam_hq.py_docs.md)

### `intermediate_embeddings`

Occurrences: 19

Context: ...ng the projection layer to the pooler_output.     intermediate_embeddings (`list(torch.FloatTensor)`, *optional*):         ...

[View in documentation](modeling_sam_hq.py_docs.md)

### `internal_dim`

Occurrences: 7

Context: ...e_rate is None else downsample_rate          self.internal_dim = config.hidden_size // downsample_rate         s...

[View in documentation](modeling_sam_hq.py_docs.md)

### `iou_head_depth`

Occurrences: 1

Context: ...iou_head_hidden_dim, self.num_mask_tokens, config.iou_head_depth         )          self.hq_token = nn.Embedding(1...

[View in documentation](modeling_sam_hq.py_docs.md)

### `iou_head_hidden_dim`

Occurrences: 1

Context: ...FeedForward(             self.hidden_size, config.iou_head_hidden_dim, self.num_mask_tokens, config.iou_head_depth     ...

[View in documentation](modeling_sam_hq.py_docs.md)

### `iou_pred`

Occurrences: 9

Context: ... torch.cat([masks_sam, masks_hq], dim=2)          iou_pred = self.iou_prediction_head(iou_token_out)        ...

[View in documentation](modeling_sam_hq.py_docs.md)

### `iou_pred_sorted`

Occurrences: 2

Context: ...s in descending order and get indices             iou_pred_sorted, sort_indices = torch.sort(iou_pred, dim=2, desce...

[View in documentation](modeling_sam_hq.py_docs.md)

### `iou_prediction_head`

Occurrences: 2

Context: ...rks_mlps = nn.ModuleList(mlps_list)          self.iou_prediction_head = SamHQFeedForward(             self.hidden_size,...

[View in documentation](modeling_sam_hq.py_docs.md)

### `iou_scores`

Occurrences: 5

Context: ...ize, num_prompts, num_masks, height, width)`.     iou_scores (`torch.FloatTensor` of shape `(batch_size, num_p...

[View in documentation](modeling_sam_hq.py_docs.md)

### `iou_token`

Occurrences: 3

Context: ... = config.num_multimask_outputs + 1          self.iou_token = nn.Embedding(1, self.hidden_size)         self....

[View in documentation](modeling_sam_hq.py_docs.md)

### `iou_token_out`

Occurrences: 3

Context: ...ve(point_batch_size, 0)          point_embedding, iou_token_out = self.transformer(             point_embeddings=...

[View in documentation](modeling_sam_hq.py_docs.md)

### `is_causal`

Occurrences: 3

Context: ...elf.internal_dim, self.hidden_size)          self.is_causal = False      def _separate_heads(self, hidden_sta...

[View in documentation](modeling_sam_hq.py_docs.md)

### `k_coords`

Occurrences: 2

Context: ...ize)[:, None] * max(k_size / q_size, 1.0)         k_coords = torch.arange(k_size)[None, :] * max(q_size / k_...

[View in documentation](modeling_sam_hq.py_docs.md)

### `k_proj`

Occurrences: 2

Context: ...self.hidden_size, self.internal_dim)         self.k_proj = nn.Linear(self.hidden_size, self.internal_dim) ...

[View in documentation](modeling_sam_hq.py_docs.md)

### `k_size`

Occurrences: 11

Context: ...ead_dim))      def get_rel_pos(self, q_size: int, k_size: int, rel_pos: torch.Tensor) -> torch.Tensor:    ...

[View in documentation](modeling_sam_hq.py_docs.md)

### `kernel_size`

Occurrences: 14

Context: ...projection = nn.Conv2d(num_channels, hidden_size, kernel_size=patch_size, stride=patch_size)      def forward(s...

[View in documentation](modeling_sam_hq.py_docs.md)

### `key_height`

Occurrences: 3

Context: ...             spatial sequence size of key k with (key_height, key_width).          Returns:             decomp...

[View in documentation](modeling_sam_hq.py_docs.md)

### `key_point_embedding`

Occurrences: 4

Context: ...r,         query_point_embedding: Tensor,         key_point_embedding: Tensor,         attention_similarity: Tensor,   ...

[View in documentation](modeling_sam_hq.py_docs.md)

### `key_width`

Occurrences: 3

Context: ... spatial sequence size of key k with (key_height, key_width).          Returns:             decomposed_rel_po...

[View in documentation](modeling_sam_hq.py_docs.md)

### `last_hidden_state`

Occurrences: 3

Context: ...ge_embeds: Optional[torch.FloatTensor] = None     last_hidden_state: Optional[torch.FloatTensor] = None     hidden_st...

[View in documentation](modeling_sam_hq.py_docs.md)

### `layer_module`

Occurrences: 4

Context: ...        intermediate_embeddings = []          for layer_module in self.layers:             hidden_states = layer...

[View in documentation](modeling_sam_hq.py_docs.md)

### `layer_norm_eps`

Occurrences: 10

Context: ...rm1 = nn.LayerNorm(config.hidden_size, eps=config.layer_norm_eps)         self.attn = SAM_HQ_VISION_ATTENTION_CLAS...

[View in documentation](modeling_sam_hq.py_docs.md)

### `layer_norm_final_attn`

Occurrences: 2

Context: ...en_to_image = SamHQAttention(config)         self.layer_norm_final_attn = nn.LayerNorm(config.hidden_size)      def forwa...

[View in documentation](modeling_sam_hq.py_docs.md)

### `layernorm_output`

Occurrences: 2

Context: ... hidden_states = residual + hidden_states         layernorm_output = self.layer_norm2(hidden_states)         hidden_...

[View in documentation](modeling_sam_hq.py_docs.md)

### `main_input_name`

Occurrences: 2

Context: ... SamHQConfig     base_model_prefix = "sam_hq"     main_input_name = "pixel_values"     input_modalities = "image"  ...

[View in documentation](modeling_sam_hq.py_docs.md)

### `mask_decoder`

Occurrences: 2

Context: ...ation = config._attn_implementation          self.mask_decoder = SamHQMaskDecoder(config.mask_decoder_config)   ...

[View in documentation](modeling_sam_hq.py_docs.md)

### `mask_decoder_attentions`

Occurrences: 5

Context: ...shape `(batch_size, num_prompts, num_masks)`.     mask_decoder_attentions (`torch.FloatTensor`, *optional*):         The at...

[View in documentation](modeling_sam_hq.py_docs.md)

### `mask_decoder_config`

Occurrences: 2

Context: ...inedModel subclass so we need this         config.mask_decoder_config._attn_implementation = config._attn_implementatio...

[View in documentation](modeling_sam_hq.py_docs.md)

### `mask_decoder_output`

Occurrences: 3

Context: ...masks,         )          # Predict masks         mask_decoder_output = self.mask_decoder(             image_embeddings...

[View in documentation](modeling_sam_hq.py_docs.md)

### `mask_embed`

Occurrences: 2

Context: ...onfig = config.prompt_encoder_config         self.mask_embed = SamHQMaskEmbedding(config)         self.no_mask...

[View in documentation](modeling_sam_hq.py_docs.md)

### `mask_input_channels`

Occurrences: 8

Context: ...rConfig):         super().__init__()         self.mask_input_channels = config.mask_input_channels // 4         self.ac...

[View in documentation](modeling_sam_hq.py_docs.md)

### `mask_norm`

Occurrences: 2

Context: ... kernel_size=3, stride=1, padding=1)         self.mask_norm = SamHQLayerNorm(self.hidden_size // 4, data_form...

[View in documentation](modeling_sam_hq.py_docs.md)

### `mask_slice`

Occurrences: 6

Context: ...en_out)          if multimask_output:             mask_slice = slice(1, self.num_mask_tokens - 1)             ...

[View in documentation](modeling_sam_hq.py_docs.md)

### `mask_token_index`

Occurrences: 4

Context: ..._features          hyper_in_list = []         for mask_token_index in range(self.num_mask_tokens):             if ma...

[View in documentation](modeling_sam_hq.py_docs.md)

### `mask_tokens`

Occurrences: 2

Context: ... = nn.Embedding(1, self.hidden_size)         self.mask_tokens = nn.Embedding(self.num_mask_tokens, self.hidden_...

[View in documentation](modeling_sam_hq.py_docs.md)

### `mask_tokens_out`

Occurrences: 2

Context: ...u_token_out = point_embedding[:, :, 0, :]         mask_tokens_out = point_embedding[:, :, 1 : (1 + self.num_mask_to...

[View in documentation](modeling_sam_hq.py_docs.md)

### `masks_hq`

Occurrences: 5

Context: ...t_batch_size, -1, height, width         )         masks_hq = (hyper_in[:, :, self.num_mask_tokens - 1 :] @ u...

[View in documentation](modeling_sam_hq.py_docs.md)

### `masks_sam`

Occurrences: 9

Context: ..., num_channels, height * width         )          masks_sam = (hyper_in[:, :, : self.num_mask_tokens - 1] @ u...

[View in documentation](modeling_sam_hq.py_docs.md)

### `max_rel_dist`

Occurrences: 3

Context: ...ording to relative positions.         """         max_rel_dist = int(2 * max(q_size, k_size) - 1)         # Inte...

[View in documentation](modeling_sam_hq.py_docs.md)

### `mlp_dim`

Occurrences: 2

Context: ... self.lin1 = nn.Linear(config.hidden_size, config.mlp_dim)         self.lin2 = nn.Linear(config.mlp_dim, co...

[View in documentation](modeling_sam_hq.py_docs.md)

### `mlp_out`

Occurrences: 2

Context: ...layer_norm2(queries)          # MLP block         mlp_out = self.mlp(queries)         queries = queries + m...

[View in documentation](modeling_sam_hq.py_docs.md)

### `mlps_list`

Occurrences: 3

Context: ...st")         self.activation = nn.GELU()          mlps_list = []         for _ in range(self.num_mask_tokens)...

[View in documentation](modeling_sam_hq.py_docs.md)

### `model_doc`

Occurrences: 1

Context: ...ce/documentation-images/resolve/main/transformers/model_doc/sam-car.png"         >>> raw_image = Image.open(r...

[View in documentation](modeling_sam_hq.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...as init from ...activations import ACT2FN from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modeling_sam_hq.py_docs.md)

### `modeling_outputs`

Occurrences: 2

Context: ...F from torch import Tensor, nn  from transformers.modeling_outputs import ModelOutput from transformers.utils.generi...

[View in documentation](modeling_sam_hq.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: .....modeling_outputs import BaseModelOutput from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel f...

[View in documentation](modeling_sam_hq.py_docs.md)

### `modular_sam_hq`

Occurrences: 2

Context: ...lly generated from src/transformers/models/sam_hq/modular_sam_hq.py. #               Do NOT edit this file manuall...

[View in documentation](modeling_sam_hq.py_docs.md)

### `multimask_output`

Occurrences: 8

Context: ...   dense_prompt_embeddings: torch.Tensor,         multimask_output: bool,         hq_token_only: bool,         inter...

[View in documentation](modeling_sam_hq.py_docs.md)

### `n_heads`

Occurrences: 2

Context: ...ch_size: int) -> Tensor:         batch, n_tokens, n_heads, c_per_head = hidden_states.shape         return ...

[View in documentation](modeling_sam_hq.py_docs.md)

### `n_tokens`

Occurrences: 4

Context: ... int) -> Tensor:         batch, point_batch_size, n_tokens, channel = hidden_states.shape         c_per_head...

[View in documentation](modeling_sam_hq.py_docs.md)

### `nb_boxes`

Occurrences: 3

Context: ...5  # Shift to center of pixel         batch_size, nb_boxes = boxes.shape[:2]         coords = boxes.reshape(...

[View in documentation](modeling_sam_hq.py_docs.md)

### `nb_points_per_image`

Occurrences: 1

Context: ...nsor. Of shape `batch_size`, `point_batch_size`, `nb_points_per_image`, `2`."                 f" got {input_points.shap...

[View in documentation](modeling_sam_hq.py_docs.md)

### `no_grad`

Occurrences: 3

Context: ...ting = True     _supports_sdpa = True      @torch.no_grad()     def _init_weights(self, module: nn.Module):...

[View in documentation](modeling_sam_hq.py_docs.md)

### `no_mask_embed`

Occurrences: 2

Context: ...k_embed = SamHQMaskEmbedding(config)         self.no_mask_embed = nn.Embedding(1, config.hidden_size)          se...

[View in documentation](modeling_sam_hq.py_docs.md)

### `normalized_shape`

Occurrences: 2

Context: ..., height, width).     """      def __init__(self, normalized_shape, *, eps=1e-6, data_format="channels_last", **kwar...

[View in documentation](modeling_sam_hq.py_docs.md)

### `not_a_point_embed`

Occurrences: 2

Context: ...elf.hidden_size = config.hidden_size         self.not_a_point_embed = nn.Embedding(1, config.hidden_size)      def _e...

[View in documentation](modeling_sam_hq.py_docs.md)

### `num_attention_heads`

Occurrences: 24

Context: ...window_size, window_size)         )          self.num_attention_heads = config.num_attention_heads         head_dim = c...

[View in documentation](modeling_sam_hq.py_docs.md)

### `num_boxes`

Occurrences: 1

Context: ...boxes (`torch.FloatTensor` of shape `(batch_size, num_boxes, 4)`):             Input boxes for the points, th...

[View in documentation](modeling_sam_hq.py_docs.md)

### `num_boxes_per_image`

Occurrences: 1

Context: ...boxes (`torch.FloatTensor` of shape `(batch_size, num_boxes_per_image, 4)`):                 Optional input boxes for t...

[View in documentation](modeling_sam_hq.py_docs.md)

### `num_channels`

Occurrences: 15

Context: ...class turns `pixel_values` of shape `(batch_size, num_channels, height, width)` into the initial     `hidden_sta...

[View in documentation](modeling_sam_hq.py_docs.md)

### `num_heads`

Occurrences: 2

Context: ...nsor` (one for each layer) of shape `(batch_size, num_heads, sequence_length,         sequence_length)`.     ...

[View in documentation](modeling_sam_hq.py_docs.md)

### `num_hidden_layers`

Occurrences: 4

Context: ...s = nn.ModuleList()         for i in range(config.num_hidden_layers):             layer = SamHQVisionLayer(          ...

[View in documentation](modeling_sam_hq.py_docs.md)

### `num_layers`

Occurrences: 4

Context: ...input_dim: int, hidden_dim: int, output_dim: int, num_layers: int, sigmoid_output: bool = False     ):        ...

[View in documentation](modeling_sam_hq.py_docs.md)

### `num_mask_tokens`

Occurrences: 14

Context: ...tputs = config.num_multimask_outputs         self.num_mask_tokens = config.num_multimask_outputs + 1          self....

[View in documentation](modeling_sam_hq.py_docs.md)

### `num_masks`

Occurrences: 8

Context: ....FloatTensor` of shape `(batch_size, num_prompts, num_masks, height, width)`):         The predicted masks fo...

[View in documentation](modeling_sam_hq.py_docs.md)

### `num_multimask_outputs`

Occurrences: 3

Context: ...lf.hidden_size = config.hidden_size          self.num_multimask_outputs = config.num_multimask_outputs         self.num_m...

[View in documentation](modeling_sam_hq.py_docs.md)

### `num_patches`

Occurrences: 3

Context: ...c.Iterable) else (patch_size, patch_size)         num_patches = (image_size[1] // patch_size[1]) * (image_size[...

[View in documentation](modeling_sam_hq.py_docs.md)

### `num_point_embeddings`

Occurrences: 1

Context: ...ding(1, config.hidden_size) for i in range(config.num_point_embeddings)]         )         self.hidden_size = config.hid...

[View in documentation](modeling_sam_hq.py_docs.md)

### `num_points`

Occurrences: 2

Context: ...oints (`torch.FloatTensor` of shape `(batch_size, num_points, 2)`):             Input 2D spatial points, this ...

[View in documentation](modeling_sam_hq.py_docs.md)

### `num_points_per_image`

Occurrences: 2

Context: ...tTensor` of shape `(batch_size, point_batch_size, num_points_per_image, 2)`):                 Optional input points for ...

[View in documentation](modeling_sam_hq.py_docs.md)

### `num_pos_feats`

Occurrences: 1

Context: ...l_embedding", self.scale * torch.randn((2, config.num_pos_feats)))      def forward(self, input_coords, input_sha...

[View in documentation](modeling_sam_hq.py_docs.md)

### `num_prompts`

Occurrences: 6

Context: ...masks (`torch.FloatTensor` of shape `(batch_size, num_prompts, num_masks, height, width)`):         The predict...

[View in documentation](modeling_sam_hq.py_docs.md)

### `num_windows`

Occurrences: 2

Context: ...ndows: windows after partition with [batch_size * num_windows, window_size, window_size, channel].             ...

[View in documentation](modeling_sam_hq.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...aclass from typing import Optional, Union  import numpy as np import torch import torch.nn.functional as ...

[View in documentation](modeling_sam_hq.py_docs.md)

### `ones_like`

Occurrences: 1

Context: ..._labels is None:             input_labels = torch.ones_like(input_points[:, :, :, 0], dtype=torch.int, device...

[View in documentation](modeling_sam_hq.py_docs.md)

### `original_shape`

Occurrences: 3

Context: ...window_size: int, padding_shape: tuple[int, int], original_shape: tuple[int, int]     ) -> torch.Tensor:         "...

[View in documentation](modeling_sam_hq.py_docs.md)

### `original_sizes`

Occurrences: 1

Context: ...asks(         ...     outputs.pred_masks, inputs["original_sizes"], inputs["reshaped_input_sizes"]         ... )  ...

[View in documentation](modeling_sam_hq.py_docs.md)

### `out_proj`

Occurrences: 2

Context: ...self.hidden_size, self.internal_dim)         self.out_proj = nn.Linear(self.internal_dim, self.hidden_size) ...

[View in documentation](modeling_sam_hq.py_docs.md)

### `output_attentions`

Occurrences: 10

Context: ... The attention weights from the mask decoder, if `output_attentions=True` was passed during the forward pass.        ...

[View in documentation](modeling_sam_hq.py_docs.md)

### `output_channels`

Occurrences: 6

Context: ...self.conv1 = nn.Conv2d(config.hidden_size, config.output_channels, kernel_size=1, bias=False)         self.layer_no...

[View in documentation](modeling_sam_hq.py_docs.md)

### `output_dim`

Occurrences: 3

Context: ...mbeds (`torch.FloatTensor` of shape `(batch_size, output_dim)` *optional* returned when model is initialized w...

[View in documentation](modeling_sam_hq.py_docs.md)

### `output_hidden_states`

Occurrences: 2

Context: ...e(torch.FloatTensor)`, *optional*, returned when `output_hidden_states=True` is passed or when `config.output_hidden_sta...

[View in documentation](modeling_sam_hq.py_docs.md)

### `output_hypernetworks_mlps`

Occurrences: 2

Context: ...den_size, self.hidden_size // 8, 3)]         self.output_hypernetworks_mlps = nn.ModuleList(mlps_list)          self.iou_pred...

[View in documentation](modeling_sam_hq.py_docs.md)

### `output_tokens`

Occurrences: 5

Context: ...:             hq_features = embed_encode          output_tokens = torch.cat([self.iou_token.weight, self.mask_tok...

[View in documentation](modeling_sam_hq.py_docs.md)

### `pad_h`

Occurrences: 3

Context: ...ht, width, channel = hidden_states.shape          pad_h = (window_size - height % window_size) % window_s...

[View in documentation](modeling_sam_hq.py_docs.md)

### `pad_height`

Occurrences: 9

Context: ... window_size, window_size, channel].             (pad_height, pad_width): padded height and width before parti...

[View in documentation](modeling_sam_hq.py_docs.md)

### `pad_w`

Occurrences: 3

Context: ...ize - height % window_size) % window_size         pad_w = (window_size - width % window_size) % window_si...

[View in documentation](modeling_sam_hq.py_docs.md)

### `pad_width`

Occurrences: 9

Context: ..., window_size, channel].             (pad_height, pad_width): padded height and width before partition       ...

[View in documentation](modeling_sam_hq.py_docs.md)

### `padding_label`

Occurrences: 2

Context: ...et_point_shape, device=points.device)             padding_label = -torch.ones(target_labels_shape, device=labels....

[View in documentation](modeling_sam_hq.py_docs.md)

### `padding_point`

Occurrences: 2

Context: ...(points.shape[0], points.shape[1], 1)             padding_point = torch.zeros(target_point_shape, device=points.d...

[View in documentation](modeling_sam_hq.py_docs.md)

### `padding_shape`

Occurrences: 5

Context: ...   self, windows: torch.Tensor, window_size: int, padding_shape: tuple[int, int], original_shape: tuple[int, int]...

[View in documentation](modeling_sam_hq.py_docs.md)

### `patch_embed`

Occurrences: 4

Context: ... self.image_size = config.image_size         self.patch_embed = SamHQPatchEmbeddings(config)          self.pos_...

[View in documentation](modeling_sam_hq.py_docs.md)

### `patch_size`

Occurrences: 17

Context: ...size = (             (config.image_size // config.patch_size, config.image_size // config.patch_size)         ...

[View in documentation](modeling_sam_hq.py_docs.md)

### `pixel_values`

Occurrences: 29

Context: ...se_model_prefix = "sam_hq"     main_input_name = "pixel_values"     input_modalities = "image"     _no_split_mod...

[View in documentation](modeling_sam_hq.py_docs.md)

### `point_batch_size`

Occurrences: 28

Context: ...m_attention_heads: int) -> Tensor:         batch, point_batch_size, n_tokens, channel = hidden_states.shape         ...

[View in documentation](modeling_sam_hq.py_docs.md)

### `point_embed`

Occurrences: 5

Context: ...nput_image_size = config.image_size          self.point_embed = nn.ModuleList(             [nn.Embedding(1, con...

[View in documentation](modeling_sam_hq.py_docs.md)

### `point_embedding`

Occurrences: 16

Context: ...s.repeat_interleave(point_batch_size, 0)          point_embedding, iou_token_out = self.transformer(             po...

[View in documentation](modeling_sam_hq.py_docs.md)

### `point_embeddings`

Occurrences: 9

Context: ...den_size)      def forward(         self,         point_embeddings: Tensor,         image_embeddings: Tensor,       ...

[View in documentation](modeling_sam_hq.py_docs.md)

### `pooler_output`

Occurrences: 2

Context: ...ained by applying the projection     layer to the pooler_output.     """ ) class SamHQVisionEncoderOutput(ModelOu...

[View in documentation](modeling_sam_hq.py_docs.md)

### `pos_embed`

Occurrences: 5

Context: ...g.use_abs_pos:                 init.zeros_(module.pos_embed)   class SamHQPatchEmbeddings(nn.Module):     """...

[View in documentation](modeling_sam_hq.py_docs.md)

### `positional_embedding`

Occurrences: 8

Context: ...ig.hidden_size // 2         self.register_buffer("positional_embedding", self.scale * torch.randn((2, config.num_pos_fea...

[View in documentation](modeling_sam_hq.py_docs.md)

### `post_init`

Occurrences: 2

Context: ...encoder = SamHQVisionEncoder(config)         self.post_init()      def get_input_embeddings(self) -> nn.Modul...

[View in documentation](modeling_sam_hq.py_docs.md)

### `post_process_masks`

Occurrences: 1

Context: ...# Postprocess masks         >>> masks = processor.post_process_masks(         ...     outputs.pred_masks, inputs["orig...

[View in documentation](modeling_sam_hq.py_docs.md)

### `pred_masks`

Occurrences: 4

Context: ...       The iou scores of the predicted masks.     pred_masks (`torch.FloatTensor` of shape `(batch_size, num_m...

[View in documentation](modeling_sam_hq.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ... ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...utils import auto_docstring...

[View in documentation](modeling_sam_hq.py_docs.md)

### `proj_in`

Occurrences: 2

Context: ...         self.activation = nn.ReLU()         self.proj_in = nn.Linear(input_dim, hidden_dim)         self.p...

[View in documentation](modeling_sam_hq.py_docs.md)

### `proj_out`

Occurrences: 2

Context: ...n = nn.Linear(input_dim, hidden_dim)         self.proj_out = nn.Linear(hidden_dim, output_dim)         self....

[View in documentation](modeling_sam_hq.py_docs.md)

### `prompt_encoder`

Occurrences: 4

Context: ...index=2)}     _keys_to_ignore_on_load_missing = ["prompt_encoder.shared_embedding.positional_embedding"]      def ...

[View in documentation](modeling_sam_hq.py_docs.md)

### `prompt_encoder_config`

Occurrences: 2

Context: ...ing(config.vision_config)         config = config.prompt_encoder_config         self.mask_embed = SamHQMaskEmbedding(conf...

[View in documentation](modeling_sam_hq.py_docs.md)

### `prompt_output`

Occurrences: 2

Context: ...masks for the prompt encoder.         """         prompt_output = self.prompt_encoder(             input_points=i...

[View in documentation](modeling_sam_hq.py_docs.md)

### `q_coords`

Occurrences: 2

Context: ...ngth if shapes for q and k are different.         q_coords = torch.arange(q_size)[:, None] * max(k_size / q_...

[View in documentation](modeling_sam_hq.py_docs.md)

### `q_proj`

Occurrences: 2

Context: ...config.num_attention_heads) ** -0.5          self.q_proj = nn.Linear(self.hidden_size, self.internal_dim) ...

[View in documentation](modeling_sam_hq.py_docs.md)

### `q_size`

Occurrences: 10

Context: ...ize[1] - 1, head_dim))      def get_rel_pos(self, q_size: int, k_size: int, rel_pos: torch.Tensor) -> torc...

[View in documentation](modeling_sam_hq.py_docs.md)

### `qkv_bias`

Occurrences: 1

Context: ....hidden_size, config.hidden_size * 3, bias=config.qkv_bias)         self.proj = nn.Linear(config.hidden_size...

[View in documentation](modeling_sam_hq.py_docs.md)

### `query_height`

Occurrences: 5

Context: ... q in the attention layer with shape (batch_size, query_height * query_width, channel).             rel_pos_h (`...

[View in documentation](modeling_sam_hq.py_docs.md)

### `query_point_embedding`

Occurrences: 6

Context: ...       Whether or not to skip the addition of the query_point_embedding on the first layer.         """         super()._...

[View in documentation](modeling_sam_hq.py_docs.md)

### `query_width`

Occurrences: 5

Context: ...tion layer with shape (batch_size, query_height * query_width, channel).             rel_pos_h (`torch.Tensor`)...

[View in documentation](modeling_sam_hq.py_docs.md)

### `raw_image`

Occurrences: 2

Context: ...n/transformers/model_doc/sam-car.png"         >>> raw_image = Image.open(requests.get(img_url, stream=True).r...

[View in documentation](modeling_sam_hq.py_docs.md)

### `register_buffer`

Occurrences: 1

Context: ...self.scale = config.hidden_size // 2         self.register_buffer("positional_embedding", self.scale * torch.randn(...

[View in documentation](modeling_sam_hq.py_docs.md)

### `rel_h`

Occurrences: 2

Context: ...tch_size, query_height, query_width, dim)         rel_h = torch.einsum("bhwc,hkc->bhwk", reshaped_query, ...

[View in documentation](modeling_sam_hq.py_docs.md)

### `rel_pos`

Occurrences: 4

Context: ...  def get_rel_pos(self, q_size: int, k_size: int, rel_pos: torch.Tensor) -> torch.Tensor:         """      ...

[View in documentation](modeling_sam_hq.py_docs.md)

### `rel_pos_h`

Occurrences: 7

Context: ...e relative positional embeddings             self.rel_pos_h = nn.Parameter(torch.zeros(2 * input_size[0] - 1,...

[View in documentation](modeling_sam_hq.py_docs.md)

### `rel_pos_resized`

Occurrences: 4

Context: ...size) - 1)         # Interpolate rel pos.         rel_pos_resized = F.interpolate(             rel_pos.reshape(1, r...

[View in documentation](modeling_sam_hq.py_docs.md)

### `rel_pos_w`

Occurrences: 7

Context: ... * input_size[0] - 1, head_dim))             self.rel_pos_w = nn.Parameter(torch.zeros(2 * input_size[1] - 1,...

[View in documentation](modeling_sam_hq.py_docs.md)

### `rel_w`

Occurrences: 2

Context: ...reshaped_query, relative_position_height)         rel_w = torch.einsum("bhwc,wkc->bhwk", reshaped_query, ...

[View in documentation](modeling_sam_hq.py_docs.md)

### `relative_coords`

Occurrences: 2

Context: ...ize)[None, :] * max(q_size / k_size, 1.0)         relative_coords = (q_coords - k_coords) + (k_size - 1) * max(q_si...

[View in documentation](modeling_sam_hq.py_docs.md)

### `relative_position_height`

Occurrences: 2

Context: ...ze         key_height, key_width = k_size         relative_position_height = self.get_rel_pos(query_height, key_height, rel_...

[View in documentation](modeling_sam_hq.py_docs.md)

### `relative_position_width`

Occurrences: 2

Context: ..._pos(query_height, key_height, rel_pos_h)         relative_position_width = self.get_rel_pos(query_width, key_width, rel_po...

[View in documentation](modeling_sam_hq.py_docs.md)

### `repeat_interleave`

Occurrences: 3

Context: ...dings         image_embeddings = image_embeddings.repeat_interleave(point_batch_size, 0)         image_positional_emb...

[View in documentation](modeling_sam_hq.py_docs.md)

### `requests`

Occurrences: 2

Context: ...     >>> from PIL import Image         >>> import requests         >>> from transformers import AutoModel, A...

[View in documentation](modeling_sam_hq.py_docs.md)

### `reshape_as`

Occurrences: 1

Context: ...          decomposed_rel_pos = decomposed_rel_pos.reshape_as(attn_weights)             attn_weights = attn_wei...

[View in documentation](modeling_sam_hq.py_docs.md)

### `reshaped_input_sizes`

Occurrences: 1

Context: ...uts.pred_masks, inputs["original_sizes"], inputs["reshaped_input_sizes"]         ... )         ```         """         i...

[View in documentation](modeling_sam_hq.py_docs.md)

### `reshaped_query`

Occurrences: 3

Context: ...         batch_size, _, dim = query.shape         reshaped_query = query.reshape(batch_size, query_height, query_w...

[View in documentation](modeling_sam_hq.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...ssor(images=raw_image, input_points=input_points, return_tensors="pt")          >>> # Get high-quality segmentatio...

[View in documentation](modeling_sam_hq.py_docs.md)

### `sam_hq`

Occurrences: 3

Context: ...omatically generated from src/transformers/models/sam_hq/modular_sam_hq.py. #               Do NOT edit th...

[View in documentation](modeling_sam_hq.py_docs.md)

### `sam_hq_vit_b`

Occurrences: 2

Context: ... >>> model = AutoModel.from_pretrained("sushmanth/sam_hq_vit_b")         >>> processor = AutoProcessor.from_pret...

[View in documentation](modeling_sam_hq.py_docs.md)

### `scaled_dot_product_attention`

Occurrences: 1

Context: ...h, -1)          attn_output = torch.nn.functional.scaled_dot_product_attention(query, key, value, attn_mask=attn_bias)          ...

[View in documentation](modeling_sam_hq.py_docs.md)

### `self_attn`

Occurrences: 3

Context: ...er_norm_eps = config.layer_norm_eps          self.self_attn = SamHQAttention(config, downsample_rate=1)      ...

[View in documentation](modeling_sam_hq.py_docs.md)

### `seq_length`

Occurrences: 1

Context: ...states` (patch embeddings) of shape `(batch_size, seq_length, hidden_size)` to be consumed by a     Transforme...

[View in documentation](modeling_sam_hq.py_docs.md)

### `sequence_length`

Occurrences: 6

Context: ...ach element in the list is of shape `(batch_size, sequence_length, hidden_size)`.         This is specific to SAM-H...

[View in documentation](modeling_sam_hq.py_docs.md)

### `shared_embedding`

Occurrences: 4

Context: ...QConfig):         super().__init__()         self.shared_embedding = SamHQPositionalEmbedding(config.vision_config) ...

[View in documentation](modeling_sam_hq.py_docs.md)

### `shared_image_embedding`

Occurrences: 4

Context: ...g):         super().__init__(config)         self.shared_image_embedding = SamHQPositionalEmbedding(config.vision_config) ...

[View in documentation](modeling_sam_hq.py_docs.md)

### `sigmoid_output`

Occurrences: 4

Context: ...idden_dim: int, output_dim: int, num_layers: int, sigmoid_output: bool = False     ):         super().__init__()  ...

[View in documentation](modeling_sam_hq.py_docs.md)

### `skip_first_layer_pe`

Occurrences: 6

Context: ...self, config, attention_downsample_rate: int = 2, skip_first_layer_pe: bool = False):         """         A transformer...

[View in documentation](modeling_sam_hq.py_docs.md)

### `sort_indices`

Occurrences: 2

Context: ...rder and get indices             iou_pred_sorted, sort_indices = torch.sort(iou_pred, dim=2, descending=True)   ...

[View in documentation](modeling_sam_hq.py_docs.md)

### `sparse_embeddings`

Occurrences: 9

Context: ...               masks to embed         """         sparse_embeddings = None         batch_size = 1         if input_po...

[View in documentation](modeling_sam_hq.py_docs.md)

### `sparse_prompt_embeddings`

Occurrences: 7

Context: ...mage_positional_embeddings: torch.Tensor,         sparse_prompt_embeddings: torch.Tensor,         dense_prompt_embeddings: t...

[View in documentation](modeling_sam_hq.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ... _no_split_modules = ["SamHQVisionAttention"]     supports_gradient_checkpointing = True     _supports_sdpa = True      @torch.no_g...

[View in documentation](modeling_sam_hq.py_docs.md)

### `target_device`

Occurrences: 2

Context: ...rompt_encoder_config.image_embedding_size         target_device = self.shared_image_embedding.positional_embeddin...

[View in documentation](modeling_sam_hq.py_docs.md)

### `target_dtype`

Occurrences: 2

Context: ...age_embedding.positional_embedding.device         target_dtype = self.shared_image_embedding.positional_embeddin...

[View in documentation](modeling_sam_hq.py_docs.md)

### `target_embedding`

Occurrences: 11

Context: ...or,         attention_similarity: Tensor,         target_embedding=None,         **kwargs: Unpack[TransformersKwargs...

[View in documentation](modeling_sam_hq.py_docs.md)

### `target_labels_shape`

Occurrences: 2

Context: ...points.shape[1], 1, points.shape[-1])             target_labels_shape = (points.shape[0], points.shape[1], 1)          ...

[View in documentation](modeling_sam_hq.py_docs.md)

### `target_point_shape`

Occurrences: 2

Context: ...ft to center of pixel         if pad:             target_point_shape = (points.shape[0], points.shape[1], 1, points.sh...

[View in documentation](modeling_sam_hq.py_docs.md)

### `tie_last_hidden_states`

Occurrences: 1

Context: ... return self.patch_embed      @check_model_inputs(tie_last_hidden_states=False)     def forward(         self, pixel_value...

[View in documentation](modeling_sam_hq.py_docs.md)

### `torch`

Occurrences: 164

Context: ...import Optional, Union  import numpy as np import torch import torch.nn.functional as F from torch import...

[View in documentation](modeling_sam_hq.py_docs.md)

### `torch.nn.functional`

Occurrences: 3

Context: ...al, Union  import numpy as np import torch import torch.nn.functional as F from torch import Tensor, nn  from transform...

[View in documentation](modeling_sam_hq.py_docs.md)

### `transformers`

Occurrences: 5

Context: ...   This file was automatically generated from src/transformers/models/sam_hq/modular_sam_hq.py. #               ...

[View in documentation](modeling_sam_hq.py_docs.md)

### `transformers.modeling_outputs`

Occurrences: 1

Context: ...unctional as F from torch import Tensor, nn  from transformers.modeling_outputs import ModelOutput from transformers.utils.generi...

[View in documentation](modeling_sam_hq.py_docs.md)

### `transformers.utils.generic`

Occurrences: 1

Context: ...sformers.modeling_outputs import ModelOutput from transformers.utils.generic import OutputRecorder, TransformersKwargs, check_...

[View in documentation](modeling_sam_hq.py_docs.md)

### `turns`

Occurrences: 1

Context: ...atchEmbeddings(nn.Module):     """     This class turns `pixel_values` of shape `(batch_size, num_channel...

[View in documentation](modeling_sam_hq.py_docs.md)

### `typing`

Occurrences: 1

Context: ...t Callable from dataclasses import dataclass from typing import Optional, Union  import numpy as np import...

[View in documentation](modeling_sam_hq.py_docs.md)

### `upscale_layer_norm`

Occurrences: 2

Context: ..._size // 8, kernel_size=2, stride=2)         self.upscale_layer_norm = SamHQLayerNorm(self.hidden_size // 4, data_form...

[View in documentation](modeling_sam_hq.py_docs.md)

### `upscaled_embedding`

Occurrences: 10

Context: ...e, num_channels, height, width         )          upscaled_embedding = self.upscale_conv1(image_embeddings)         up...

[View in documentation](modeling_sam_hq.py_docs.md)

### `upscaled_embedding_hq`

Occurrences: 10

Context: ...(self.upscale_conv2(upscaled_embedding))          upscaled_embedding_hq = self.mask_conv1(upscaled_embedding)         ups...

[View in documentation](modeling_sam_hq.py_docs.md)

### `use_abs_pos`

Occurrences: 2

Context: ..., SamHQVisionEncoder):             if self.config.use_abs_pos:                 init.zeros_(module.pos_embed)   ...

[View in documentation](modeling_sam_hq.py_docs.md)

### `use_rel_pos`

Occurrences: 6

Context: ...ig.hidden_size, config.hidden_size)          self.use_rel_pos = config.use_rel_pos         if self.use_rel_pos:...

[View in documentation](modeling_sam_hq.py_docs.md)

### `v_proj`

Occurrences: 2

Context: ...self.hidden_size, self.internal_dim)         self.v_proj = nn.Linear(self.hidden_size, self.internal_dim) ...

[View in documentation](modeling_sam_hq.py_docs.md)

### `vision`

Occurrences: 6

Context: ...g(     custom_intro="""     Base class for sam_hq vision model's outputs that also contains image embeddin...

[View in documentation](modeling_sam_hq.py_docs.md)

### `vision_attentions`

Occurrences: 3

Context: ... plus the optional initial embedding outputs.     vision_attentions (`tuple(torch.FloatTensor)`, *optional*, returned...

[View in documentation](modeling_sam_hq.py_docs.md)

### `vision_config`

Occurrences: 3

Context: ...hared_embedding = SamHQPositionalEmbedding(config.vision_config)         config = config.prompt_encoder_config   ...

[View in documentation](modeling_sam_hq.py_docs.md)

### `vision_encoder`

Occurrences: 7

Context: ...g):         super().__init__(config)         self.vision_encoder = SamHQVisionEncoder(config)         self.post_in...

[View in documentation](modeling_sam_hq.py_docs.md)

### `vision_hidden_states`

Occurrences: 3

Context: .... Needs to be post-processed by the processor     vision_hidden_states (`tuple(torch.FloatTensor)`, *optional*, returned...

[View in documentation](modeling_sam_hq.py_docs.md)

### `vision_output`

Occurrences: 3

Context: ...           Input pixel values         """         vision_output = self.vision_encoder(pixel_values=pixel_values) ...

[View in documentation](modeling_sam_hq.py_docs.md)

### `vision_outputs`

Occurrences: 5

Context: ...         if pixel_values is not None:             vision_outputs = self.vision_encoder(pixel_values, **kwargs)    ...

[View in documentation](modeling_sam_hq.py_docs.md)

### `vit_dim`

Occurrences: 1

Context: ...lf.compress_vit_conv1 = nn.ConvTranspose2d(config.vit_dim, self.hidden_size, kernel_size=2, stride=2)      ...

[View in documentation](modeling_sam_hq.py_docs.md)

### `vit_features`

Occurrences: 2

Context: ...gs) > 0          if has_intermediate:             vit_features = intermediate_embeddings[0].permute(0, 3, 1, 2)....

[View in documentation](modeling_sam_hq.py_docs.md)

### `warning_once`

Occurrences: 1

Context: ...         if output_attentions:             logger.warning_once(                 f"{self.__class__.__name__} does...

[View in documentation](modeling_sam_hq.py_docs.md)

### `window_partition`

Occurrences: 2

Context: ...)         self.window_size = window_size      def window_partition(self, hidden_states: torch.Tensor, window_size: i...

[View in documentation](modeling_sam_hq.py_docs.md)

### `window_size`

Occurrences: 46

Context: ...on embeddings."""      def __init__(self, config, window_size):         super().__init__()         input_size =...

[View in documentation](modeling_sam_hq.py_docs.md)

### `window_unpartition`

Occurrences: 2

Context: ... return windows, (pad_height, pad_width)      def window_unpartition(         self, windows: torch.Tensor, window_size...

[View in documentation](modeling_sam_hq.py_docs.md)

### `with_projection`

Occurrences: 1

Context: ...ptional* returned when model is initialized with `with_projection=True`):         The image embeddings obtained by ...

[View in documentation](modeling_sam_hq.py_docs.md)

### `x_embed`

Occurrences: 4

Context: ...       y_embed = grid.cumsum(dim=0) - 0.5         x_embed = grid.cumsum(dim=1) - 0.5         y_embed = y_em...

[View in documentation](modeling_sam_hq.py_docs.md)

### `y_embed`

Occurrences: 4

Context: ...device=target_device, dtype=target_dtype)         y_embed = grid.cumsum(dim=0) - 0.5         x_embed = grid...

[View in documentation](modeling_sam_hq.py_docs.md)

### `zeros_like`

Occurrences: 1

Context: ...(labels[..., None] != -10, point_embedding, torch.zeros_like(point_embedding))          point_embedding = torc...

[View in documentation](modeling_sam_hq.py_docs.md)

