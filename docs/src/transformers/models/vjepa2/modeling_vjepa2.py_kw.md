# Keywords: modeling_vjepa2.py

**File**: `src/transformers/models/vjepa2/modeling_vjepa2.py`
**Keywords extracted**: 227

---

## Keyword Index

### `ACT2FN`

Occurrences: 2

Context: ...initialization as init from ...activations import ACT2FN from ...modeling_layers import GradientCheckpoint...

[View in documentation](modeling_vjepa2.py_docs.md)

### `ALL_ATTENTION_FUNCTIONS`

Occurrences: 4

Context: ...ageClassifierOutput from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...utils import ModelOutput...

[View in documentation](modeling_vjepa2.py_docs.md)

### `AutoVideoProcessor`

Occurrences: 2

Context: ... numpy as np         >>> from transformers import AutoVideoProcessor, VJEPA2ForVideoClassification          >>> device...

[View in documentation](modeling_vjepa2.py_docs.md)

### `BaseModelOutput`

Occurrences: 7

Context: ...heckpointingLayer from ...modeling_outputs import BaseModelOutput, ImageClassifierOutput from ...modeling_utils imp...

[View in documentation](modeling_vjepa2.py_docs.md)

### `BeitDropPath`

Occurrences: 1

Context: ...apted from transformers.models.beit.modeling_beit.BeitDropPath class VJEPA2DropPath(nn.Module):     """Drop path...

[View in documentation](modeling_vjepa2.py_docs.md)

### `Callable`

Occurrences: 4

Context: ...ns under the License. from collections.abc import Callable from dataclasses import dataclass from typing imp...

[View in documentation](modeling_vjepa2.py_docs.md)

### `ConvNets`

Occurrences: 1

Context: ...m - 1)  # work with diff dim tensors, not just 2D ConvNets     random_tensor = keep_prob + torch.rand(shape,...

[View in documentation](modeling_vjepa2.py_docs.md)

### `FloatTensor`

Occurrences: 14

Context: ...Output):     r"""     masked_hidden_state (`torch.FloatTensor` of shape `(batch_size, sequence_length, hidden_s...

[View in documentation](modeling_vjepa2.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 4

Context: ...ions import ACT2FN from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutput, ...

[View in documentation](modeling_vjepa2.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modeling_vjepa2.py_docs.md)

### `ImageClassifierOutput`

Occurrences: 3

Context: ... from ...modeling_outputs import BaseModelOutput, ImageClassifierOutput from ...modeling_utils import ALL_ATTENTION_FUNCT...

[View in documentation](modeling_vjepa2.py_docs.md)

### `LayerNorm`

Occurrences: 9

Context: ...lf.mlp_ratio = mlp_ratio          self.norm1 = nn.LayerNorm(hidden_size, eps=config.layer_norm_eps)         s...

[View in documentation](modeling_vjepa2.py_docs.md)

### `LongTensor`

Occurrences: 1

Context: ...ifierOutput]:         r"""         labels (`torch.LongTensor` of shape `(batch_size,)`, *optional*):          ...

[View in documentation](modeling_vjepa2.py_docs.md)

### `ModelOutput`

Occurrences: 3

Context: ...N_FUNCTIONS, PreTrainedModel from ...utils import ModelOutput, auto_docstring, can_return_tuple, logging from ....

[View in documentation](modeling_vjepa2.py_docs.md)

### `ModuleList`

Occurrences: 3

Context: ..._hidden_layers)         ]         self.layer = nn.ModuleList(             [                 VJEPA2Layer(      ...

[View in documentation](modeling_vjepa2.py_docs.md)

### `Optional`

Occurrences: 29

Context: ...m dataclasses import dataclass from typing import Optional, Union  import torch from torch import nn  from ....

[View in documentation](modeling_vjepa2.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ......modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...utils import ModelOutput, auto_docstring,...

[View in documentation](modeling_vjepa2.py_docs.md)

### `SiglipEncoderLayer`

Occurrences: 1

Context: ...eturn attn_output, attn_weights   # Modified from SiglipEncoderLayer, but we have to propagate proper hidden_size to V...

[View in documentation](modeling_vjepa2.py_docs.md)

### `VJEPA2AttentivePooler`

Occurrences: 3

Context: ...ple(attn_weights)          return outputs   class VJEPA2AttentivePooler(nn.Module):     """Attentive Pooler"""      def _...

[View in documentation](modeling_vjepa2.py_docs.md)

### `VJEPA2Config`

Occurrences: 17

Context: ..._tuple, logging from .configuration_vjepa2 import VJEPA2Config   logger = logging.get_logger(__name__)   @datacl...

[View in documentation](modeling_vjepa2.py_docs.md)

### `VJEPA2DropPath`

Occurrences: 2

Context: ...mers.models.beit.modeling_beit.BeitDropPath class VJEPA2DropPath(nn.Module):     """Drop paths (Stochastic Depth) ...

[View in documentation](modeling_vjepa2.py_docs.md)

### `VJEPA2Embeddings`

Occurrences: 2

Context: ...atten(2).transpose(1, 2)         return x   class VJEPA2Embeddings(nn.Module):     """     Construct mask token, pos...

[View in documentation](modeling_vjepa2.py_docs.md)

### `VJEPA2Encoder`

Occurrences: 5

Context: ...en `context_mask` is provided which is applied on VJEPA2Encoder outputs):         The masked hidden state of the ...

[View in documentation](modeling_vjepa2.py_docs.md)

### `VJEPA2ForVideoClassification`

Occurrences: 4

Context: ... on top of the attentive pooler).     """ ) class VJEPA2ForVideoClassification(VJEPA2PreTrainedModel):     def __init__(self, co...

[View in documentation](modeling_vjepa2.py_docs.md)

### `VJEPA2Layer`

Occurrences: 4

Context: ...hidden_state)         return hidden_state   class VJEPA2Layer(GradientCheckpointingLayer):     """This correspo...

[View in documentation](modeling_vjepa2.py_docs.md)

### `VJEPA2MLP`

Occurrences: 5

Context: ...str:         return f"p={self.drop_prob}"   class VJEPA2MLP(nn.Module):     def __init__(self, config: VJEPA2...

[View in documentation](modeling_vjepa2.py_docs.md)

### `VJEPA2Model`

Occurrences: 3

Context: ...init.ones_(module.weight)   @auto_docstring class VJEPA2Model(VJEPA2PreTrainedModel):     def __init__(self, co...

[View in documentation](modeling_vjepa2.py_docs.md)

### `VJEPA2PatchEmbeddings3D`

Occurrences: 3

Context: ...].to_tuple()         return tuple(output)   class VJEPA2PatchEmbeddings3D(nn.Module):     """     Image to Patch Embedding ...

[View in documentation](modeling_vjepa2.py_docs.md)

### `VJEPA2PoolerCrossAttention`

Occurrences: 2

Context: ...         return attn_output, attn_weights   class VJEPA2PoolerCrossAttention(nn.Module):     """It's different from other cros...

[View in documentation](modeling_vjepa2.py_docs.md)

### `VJEPA2PoolerCrossAttentionLayer`

Occurrences: 3

Context: ...= (attn_weights,)          return outputs   class VJEPA2PoolerCrossAttentionLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_vjepa2.py_docs.md)

### `VJEPA2PoolerSelfAttention`

Occurrences: 2

Context: ...attentions=all_self_attentions,         )   class VJEPA2PoolerSelfAttention(nn.Module):     """Multi-headed attention from 'A...

[View in documentation](modeling_vjepa2.py_docs.md)

### `VJEPA2PoolerSelfAttentionLayer`

Occurrences: 3

Context: ...o propagate proper hidden_size to VJEPA2MLP class VJEPA2PoolerSelfAttentionLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_vjepa2.py_docs.md)

### `VJEPA2PreTrainedModel`

Occurrences: 4

Context: ...n hidden_state.squeeze(1)   @auto_docstring class VJEPA2PreTrainedModel(PreTrainedModel):     config: VJEPA2Config     ba...

[View in documentation](modeling_vjepa2.py_docs.md)

### `VJEPA2Predictor`

Occurrences: 2

Context: ... dim=1)          return embeddings, masks   class VJEPA2Predictor(nn.Module):     def __init__(self, config: VJEPA2...

[View in documentation](modeling_vjepa2.py_docs.md)

### `VJEPA2PredictorEmbeddings`

Occurrences: 4

Context: ...turn torch.cat(all_masked_tensors, dim=0)   class VJEPA2PredictorEmbeddings(nn.Module):     """     Construct mask token, pos...

[View in documentation](modeling_vjepa2.py_docs.md)

### `VJEPA2RopeAttention`

Occurrences: 2

Context: ...     return (x * emb_cos) + (y * emb_sin)   class VJEPA2RopeAttention(nn.Module):     def __init__(         self,      ...

[View in documentation](modeling_vjepa2.py_docs.md)

### `VJEPA2WithMaskedInputModelOutput`

Occurrences: 3

Context: ...ly contains the predictor outputs     """ ) class VJEPA2WithMaskedInputModelOutput(ModelOutput):     r"""     masked_hidden_state (`...

[View in documentation](modeling_vjepa2.py_docs.md)

### `VJEPA2WithMaskedInputPredictorOutput`

Occurrences: 5

Context: ...ntains the masked encoder outputs     """ ) class VJEPA2WithMaskedInputPredictorOutput(ModelOutput):     r"""     masked_hidden_state (`...

[View in documentation](modeling_vjepa2.py_docs.md)

### `ValueError`

Occurrences: 4

Context: ...ize % num_attention_heads != 0:             raise ValueError(                 f"The hidden size {(hidden_size,...

[View in documentation](modeling_vjepa2.py_docs.md)

### `__init__`

Occurrences: 32

Context: ..."""     Image to Patch Embedding     """      def __init__(         self,         config: VJEPA2Config,     ...

[View in documentation](modeling_vjepa2.py_docs.md)

### `_get_frame_pos`

Occurrences: 3

Context: ...ize**-0.5         self.is_causal = False      def _get_frame_pos(self, ids):         tokens_per_frame = int(self.g...

[View in documentation](modeling_vjepa2.py_docs.md)

### `_get_height_pos`

Occurrences: 2

Context: ...)         return ids // tokens_per_frame      def _get_height_pos(self, ids):         # Remove frame component from...

[View in documentation](modeling_vjepa2.py_docs.md)

### `_init_weights`

Occurrences: 1

Context: ...s_flash_attn = True      @torch.no_grad()     def _init_weights(self, module):         """Initialize the weights"...

[View in documentation](modeling_vjepa2.py_docs.md)

### `all_head_size`

Occurrences: 5

Context: ...t(hidden_size / num_attention_heads)         self.all_head_size = self.num_attention_heads * self.attention_head_...

[View in documentation](modeling_vjepa2.py_docs.md)

### `all_hidden_states`

Occurrences: 12

Context: ...      **kwargs,     ) -> BaseModelOutput:         all_hidden_states = () if output_hidden_states else None         al...

[View in documentation](modeling_vjepa2.py_docs.md)

### `all_masked_tensors`

Occurrences: 3

Context: ...containing indices of patches to keep     """     all_masked_tensors = []     for mask in masks:         mask = mask.t...

[View in documentation](modeling_vjepa2.py_docs.md)

### `all_self_attentions`

Occurrences: 8

Context: ...es = () if output_hidden_states else None         all_self_attentions = () if output_attentions else None          hidd...

[View in documentation](modeling_vjepa2.py_docs.md)

### `apply_masks`

Occurrences: 5

Context: ...  attentions=all_self_attentions,         )   def apply_masks(tensor: torch.Tensor, masks: list[torch.Tensor]) ...

[View in documentation](modeling_vjepa2.py_docs.md)

### `apply_rotary_embeddings`

Occurrences: 3

Context: ... return frame_ids, height_ids, width_ids      def apply_rotary_embeddings(self, qk, pos_ids):         d_mask, h_mask, w_mas...

[View in documentation](modeling_vjepa2.py_docs.md)

### `attention_dropout`

Occurrences: 2

Context: ...self.head_dim**-0.5         self.dropout = config.attention_dropout         self.is_causal = False          self.k_pr...

[View in documentation](modeling_vjepa2.py_docs.md)

### `attention_head_size`

Occurrences: 10

Context: ...um_attention_heads}."             )          self.attention_head_size = int(hidden_size / num_attention_heads)         ...

[View in documentation](modeling_vjepa2.py_docs.md)

### `attention_interface`

Occurrences: 9

Context: ..._rotary_embeddings(query_layer, pos_ids)          attention_interface: Callable = eager_attention_forward         if se...

[View in documentation](modeling_vjepa2.py_docs.md)

### `attention_mask`

Occurrences: 13

Context: ...  key: torch.Tensor,     value: torch.Tensor,     attention_mask: Optional[torch.Tensor],     scaling: float,     ...

[View in documentation](modeling_vjepa2.py_docs.md)

### `attention_output`

Occurrences: 2

Context: ...t_attentions=output_attentions,         )         attention_output = self_attention_outputs[0]         hidden_states...

[View in documentation](modeling_vjepa2.py_docs.md)

### `attention_probs`

Occurrences: 2

Context: ...fig._attn_implementation]          context_layer, attention_probs = attention_interface(             self,         ...

[View in documentation](modeling_vjepa2.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 1

Context: ..., hidden_size)         self.dropout_prob = config.attention_probs_dropout_prob         self.dropout = nn.Dropout(self.dropout_pr...

[View in documentation](modeling_vjepa2.py_docs.md)

### `attn_output`

Occurrences: 14

Context: ...eights, p=dropout, training=module.training)      attn_output = torch.matmul(attn_weights, value)     attn_outp...

[View in documentation](modeling_vjepa2.py_docs.md)

### `attn_weights`

Occurrences: 17

Context: ...y" and "key" to get the raw attention scores.     attn_weights = torch.matmul(query, key.transpose(-1, -2)) * sc...

[View in documentation](modeling_vjepa2.py_docs.md)

### `auto_docstring`

Occurrences: 8

Context: ...PreTrainedModel from ...utils import ModelOutput, auto_docstring, can_return_tuple, logging from .configuration_vj...

[View in documentation](modeling_vjepa2.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...el(PreTrainedModel):     config: VJEPA2Config     base_model_prefix = "vjepa2"     main_input_name = "pixel_values_vi...

[View in documentation](modeling_vjepa2.py_docs.md)

### `batch_size`

Occurrences: 23

Context: ...sked_hidden_state (`torch.FloatTensor` of shape `(batch_size, sequence_length, hidden_size)`, *optional*, retu...

[View in documentation](modeling_vjepa2.py_docs.md)

### `can_return_tuple`

Occurrences: 5

Context: ...from ...utils import ModelOutput, auto_docstring, can_return_tuple, logging from .configuration_vjepa2 import VJEPA2...

[View in documentation](modeling_vjepa2.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...issions and # limitations under the License. from collections.abc import Callable from dataclasses import dataclass...

[View in documentation](modeling_vjepa2.py_docs.md)

### `context_layer`

Occurrences: 6

Context: ...CTIONS[self.config._attn_implementation]          context_layer, attention_probs = attention_interface(          ...

[View in documentation](modeling_vjepa2.py_docs.md)

### `context_mask`

Occurrences: 16

Context: ...length, hidden_size)`, *optional*, returned when `context_mask` is provided which is applied on VJEPA2Encoder ou...

[View in documentation](modeling_vjepa2.py_docs.md)

### `crop_size`

Occurrences: 7

Context: ...lip // config.tubelet_size)             * (config.crop_size // config.patch_size)             * (config.crop_...

[View in documentation](modeling_vjepa2.py_docs.md)

### `cross_attention_layer`

Occurrences: 3

Context: ...rch.zeros(1, 1, config.hidden_size))         self.cross_attention_layer = VJEPA2PoolerCrossAttentionLayer(config)        ...

[View in documentation](modeling_vjepa2.py_docs.md)

### `cross_attn`

Occurrences: 2

Context: ...den_size, eps=config.layer_norm_eps)         self.cross_attn = VJEPA2PoolerCrossAttention(config)         self...

[View in documentation](modeling_vjepa2.py_docs.md)

### `custom_intro`

Occurrences: 3

Context: ...ogger(__name__)   @dataclass @auto_docstring(     custom_intro="""     VJEPA Predictor outputs that also contain...

[View in documentation](modeling_vjepa2.py_docs.md)

### `d_dim`

Occurrences: 3

Context: ...er_clip // self.config.tubelet_size          self.d_dim = int(2 * ((self.attention_head_size // 3) // 2))...

[View in documentation](modeling_vjepa2.py_docs.md)

### `d_mask`

Occurrences: 2

Context: ...ply_rotary_embeddings(self, qk, pos_ids):         d_mask, h_mask, w_mask = pos_ids         s = 0         q...

[View in documentation](modeling_vjepa2.py_docs.md)

### `dataclass`

Occurrences: 3

Context: ...tions.abc import Callable from dataclasses import dataclass from typing import Optional, Union  import torch ...

[View in documentation](modeling_vjepa2.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...icense. from collections.abc import Callable from dataclasses import dataclass from typing import Optional, Uni...

[View in documentation](modeling_vjepa2.py_docs.md)

### `drop_path`

Occurrences: 6

Context: ...ted from transformers.models.beit.modeling_dinov2.drop_path def drop_path(input: torch.Tensor, drop_prob: flo...

[View in documentation](modeling_vjepa2.py_docs.md)

### `drop_path_rate`

Occurrences: 7

Context: ...      self,         config: VJEPA2Config,         drop_path_rate: float = 0.0,         hidden_size: int = 1024,   ...

[View in documentation](modeling_vjepa2.py_docs.md)

### `drop_path_rates`

Occurrences: 4

Context: ...s(config, hidden_size=config.hidden_size)         drop_path_rates = [             (config.drop_path_rate * i / (con...

[View in documentation](modeling_vjepa2.py_docs.md)

### `drop_prob`

Occurrences: 8

Context: ...nov2.drop_path def drop_path(input: torch.Tensor, drop_prob: float = 0.0, training: bool = False) -> torch.Te...

[View in documentation](modeling_vjepa2.py_docs.md)

### `dropout_prob`

Occurrences: 3

Context: ... nn.Linear(hidden_size, hidden_size)         self.dropout_prob = config.attention_probs_dropout_prob         sel...

[View in documentation](modeling_vjepa2.py_docs.md)

### `eager_attention_forward`

Occurrences: 5

Context: ...Adapted from transformers.models.vit.modeling_vit.eager_attention_forward def eager_attention_forward(     module: nn.Modul...

[View in documentation](modeling_vjepa2.py_docs.md)

### `emb_cos`

Occurrences: 4

Context: ...ply     emb_sin = freq.sin()  # (..., N, D/2)     emb_cos = freq.cos()  # (..., N, D/2)      emb_sin = emb_...

[View in documentation](modeling_vjepa2.py_docs.md)

### `emb_sin`

Occurrences: 4

Context: ...uct      # -- build rotation matrix and apply     emb_sin = freq.sin()  # (..., N, D/2)     emb_cos = freq....

[View in documentation](modeling_vjepa2.py_docs.md)

### `embed_dim`

Occurrences: 31

Context: ...nit__()         self.config = config         self.embed_dim = config.hidden_size         self.num_heads = con...

[View in documentation](modeling_vjepa2.py_docs.md)

### `encoder_hidden_states`

Occurrences: 6

Context: ...turn_tuple     def forward(         self,         encoder_hidden_states: torch.Tensor,         context_mask: list[torch.T...

[View in documentation](modeling_vjepa2.py_docs.md)

### `encoder_output`

Occurrences: 4

Context: ...lse:             predictor_output = None          encoder_output = VJEPA2WithMaskedInputModelOutput(             l...

[View in documentation](modeling_vjepa2.py_docs.md)

### `encoder_outputs`

Occurrences: 4

Context: ...ou have to specify pixel_values_videos")          encoder_outputs: BaseModelOutput = self.encoder(             pixe...

[View in documentation](modeling_vjepa2.py_docs.md)

### `extra_repr`

Occurrences: 1

Context: ...n_states, self.drop_prob, self.training)      def extra_repr(self) -> str:         return f"p={self.drop_prob}...

[View in documentation](modeling_vjepa2.py_docs.md)

### `feature_dim`

Occurrences: 1

Context: ...        Tensor of shape [batch_size, num_patches, feature_dim]         masks (`List[torch.Tensor]`):           ...

[View in documentation](modeling_vjepa2.py_docs.md)

### `forward`

Occurrences: 18

Context: ...rop_size // config.patch_size)         )      def forward(self, pixel_values_videos: torch.Tensor) -> torch...

[View in documentation](modeling_vjepa2.py_docs.md)

### `frame_ids`

Occurrences: 5

Context: ...me = int(self.grid_size * self.grid_size)         frame_ids = self._get_frame_pos(ids)         ids = ids - to...

[View in documentation](modeling_vjepa2.py_docs.md)

### `frames_per_clip`

Occurrences: 5

Context: ...hes(config):         return (             (config.frames_per_clip // config.tubelet_size)             * (config.cro...

[View in documentation](modeling_vjepa2.py_docs.md)

### `from`

Occurrences: 23

Context: ... permissions and # limitations under the License. from collections.abc import Callable from dataclasses ...

[View in documentation](modeling_vjepa2.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...         >>> video_processor = AutoVideoProcessor.from_pretrained("facebook/vjepa2-vitl-fpc16-256-ssv2")         >>...

[View in documentation](modeling_vjepa2.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ...inal processing         self.post_init()      def get_input_embeddings(self) -> VJEPA2PatchEmbeddings3D:         return ...

[View in documentation](modeling_vjepa2.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...ion_vjepa2 import VJEPA2Config   logger = logging.get_logger(__name__)   @dataclass @auto_docstring(     custo...

[View in documentation](modeling_vjepa2.py_docs.md)

### `get_position_ids`

Occurrences: 2

Context: ...ize         return ids // tokens_per_row      def get_position_ids(self, x, masks=None):         device = x.device  ...

[View in documentation](modeling_vjepa2.py_docs.md)

### `get_vision_features`

Occurrences: 1

Context: ...        )          return encoder_output      def get_vision_features(self, pixel_values_videos) -> torch.Tensor:      ...

[View in documentation](modeling_vjepa2.py_docs.md)

### `gradient_checkpointing`

Occurrences: 2

Context: ...den_size, eps=config.layer_norm_eps)         self.gradient_checkpointing = False      @can_return_tuple     def forward(  ...

[View in documentation](modeling_vjepa2.py_docs.md)

### `grid_depth`

Occurrences: 1

Context: ....crop_size // self.config.patch_size         self.grid_depth = self.config.frames_per_clip // self.config.tube...

[View in documentation](modeling_vjepa2.py_docs.md)

### `grid_size`

Occurrences: 9

Context: ...out = nn.Dropout(self.dropout_prob)          self.grid_size = self.config.crop_size // self.config.patch_size...

[View in documentation](modeling_vjepa2.py_docs.md)

### `h_dim`

Occurrences: 3

Context: ...elf.attention_head_size // 3) // 2))         self.h_dim = int(2 * ((self.attention_head_size // 3) // 2))...

[View in documentation](modeling_vjepa2.py_docs.md)

### `h_mask`

Occurrences: 2

Context: ...ry_embeddings(self, qk, pos_ids):         d_mask, h_mask, w_mask = pos_ids         s = 0         qkd = rot...

[View in documentation](modeling_vjepa2.py_docs.md)

### `head_dim`

Occurrences: 12

Context: ...m_heads = config.num_attention_heads         self.head_dim = self.embed_dim // self.num_heads         if sel...

[View in documentation](modeling_vjepa2.py_docs.md)

### `height_ids`

Occurrences: 3

Context: ...-         tokens_per_row = self.grid_size         height_ids = self._get_height_pos(ids)         # --         ...

[View in documentation](modeling_vjepa2.py_docs.md)

### `hidden_act`

Occurrences: 1

Context: ...ias=True)         self.activation = ACT2FN[config.hidden_act]         self.fc2 = nn.Linear(hidden_features, ou...

[View in documentation](modeling_vjepa2.py_docs.md)

### `hidden_features`

Occurrences: 3

Context: ... in_features = out_features = hidden_size         hidden_features = int(hidden_size * mlp_ratio)         self.fc1 =...

[View in documentation](modeling_vjepa2.py_docs.md)

### `hidden_size`

Occurrences: 55

Context: ...atTensor` of shape `(batch_size, sequence_length, hidden_size)`, *optional*, returned when `context_mask` is pr...

[View in documentation](modeling_vjepa2.py_docs.md)

### `hidden_state`

Occurrences: 31

Context: ..., out_features, bias=True)      def forward(self, hidden_state: torch.Tensor) -> torch.Tensor:         hidden_st...

[View in documentation](modeling_vjepa2.py_docs.md)

### `hidden_states`

Occurrences: 95

Context: ...den_state: Optional[torch.FloatTensor] = None     hidden_states: Optional[tuple[torch.FloatTensor, ...]] = None  ...

[View in documentation](modeling_vjepa2.py_docs.md)

### `hidden_states_argsort`

Occurrences: 2

Context: ...rgsort = argsort.to(hidden_states.device)         hidden_states_argsort = argsort.unsqueeze(-1).expand(-1, -1, hidden_sta...

[View in documentation](modeling_vjepa2.py_docs.md)

### `in_channels`

Occurrences: 1

Context: ..._size          self.proj = nn.Conv3d(             in_channels=config.in_chans,             out_channels=hidden_...

[View in documentation](modeling_vjepa2.py_docs.md)

### `in_chans`

Occurrences: 1

Context: ....proj = nn.Conv3d(             in_channels=config.in_chans,             out_channels=hidden_size,           ...

[View in documentation](modeling_vjepa2.py_docs.md)

### `in_features`

Occurrences: 2

Context: ... float = 4.0):         super().__init__()         in_features = out_features = hidden_size         hidden_featu...

[View in documentation](modeling_vjepa2.py_docs.md)

### `init_std`

Occurrences: 6

Context: ...e):         """Initialize the weights"""          init_std = self.config.initializer_range         if isinst...

[View in documentation](modeling_vjepa2.py_docs.md)

### `initialization`

Occurrences: 1

Context: ...mport torch from torch import nn  from ... import initialization as init from ...activations import ACT2FN from .....

[View in documentation](modeling_vjepa2.py_docs.md)

### `initializer_range`

Occurrences: 1

Context: ...ze the weights"""          init_std = self.config.initializer_range         if isinstance(module, VJEPA2AttentivePool...

[View in documentation](modeling_vjepa2.py_docs.md)

### `input_modalities`

Occurrences: 1

Context: ..."     main_input_name = "pixel_values_videos"     input_modalities = "video"     supports_gradient_checkpointing = T...

[View in documentation](modeling_vjepa2.py_docs.md)

### `inv_freq`

Occurrences: 2

Context: ...  B, num_heads, N, D = x.size()      # similar to inv_freq = 1.0 / (theta ** (torch.arange(0, dim, 2, dtype=...

[View in documentation](modeling_vjepa2.py_docs.md)

### `is_causal`

Occurrences: 9

Context: ...ing = self.attention_head_size**-0.5         self.is_causal = False      def _get_frame_pos(self, ids):      ...

[View in documentation](modeling_vjepa2.py_docs.md)

### `k_proj`

Occurrences: 4

Context: ...pout         self.is_causal = False          self.k_proj = nn.Linear(self.embed_dim, self.embed_dim)      ...

[View in documentation](modeling_vjepa2.py_docs.md)

### `k_v_seq_len`

Occurrences: 1

Context: ...       Attention mask of shape `(batch, 1, q_len, k_v_seq_len)` where padding elements are indicated by very la...

[View in documentation](modeling_vjepa2.py_docs.md)

### `keep_prob`

Occurrences: 3

Context: ... == 0.0 or not training:         return input     keep_prob = 1 - drop_prob     shape = (input.shape[0],) + (...

[View in documentation](modeling_vjepa2.py_docs.md)

### `kernel_size`

Occurrences: 1

Context: ...            out_channels=hidden_size,             kernel_size=(config.tubelet_size, config.patch_size, config.p...

[View in documentation](modeling_vjepa2.py_docs.md)

### `key_layer`

Occurrences: 4

Context: ...e)             .transpose(1, 2)         )         key_layer = (             self.key(hidden_states)          ...

[View in documentation](modeling_vjepa2.py_docs.md)

### `kv_seq_length`

Occurrences: 3

Context: ..., q_seq_length, embed_dim = queries.shape         kv_seq_length = keys.shape[1]          queries = self.q_proj(qu...

[View in documentation](modeling_vjepa2.py_docs.md)

### `last_hidden_state`

Occurrences: 12

Context: ...he target hidden state of the model.     """      last_hidden_state: torch.FloatTensor     masked_hidden_state: Optio...

[View in documentation](modeling_vjepa2.py_docs.md)

### `layer_module`

Occurrences: 4

Context: ...f.embeddings(pixel_values_videos)          for i, layer_module in enumerate(self.layer):             if output_h...

[View in documentation](modeling_vjepa2.py_docs.md)

### `layer_norm_eps`

Occurrences: 8

Context: ...self.norm1 = nn.LayerNorm(hidden_size, eps=config.layer_norm_eps)         self.attention = VJEPA2RopeAttention(con...

[View in documentation](modeling_vjepa2.py_docs.md)

### `layer_outputs`

Occurrences: 6

Context: ...all_hidden_states + (hidden_states,)              layer_outputs = layer_module(hidden_states, None, output_attent...

[View in documentation](modeling_vjepa2.py_docs.md)

### `loss_function`

Occurrences: 1

Context: ...   if labels is not None:             loss = self.loss_function(pooled_logits=logits, labels=labels, config=self....

[View in documentation](modeling_vjepa2.py_docs.md)

### `main_input_name`

Occurrences: 1

Context: ...VJEPA2Config     base_model_prefix = "vjepa2"     main_input_name = "pixel_values_videos"     input_modalities = "v...

[View in documentation](modeling_vjepa2.py_docs.md)

### `mask_index`

Occurrences: 5

Context: ...         target_mask: list[torch.Tensor],         mask_index: int = 1,     ) -> tuple[torch.Tensor, torch.Tens...

[View in documentation](modeling_vjepa2.py_docs.md)

### `mask_keep`

Occurrences: 2

Context: ...ks:         mask = mask.to(tensor.device)         mask_keep = mask.unsqueeze(-1).repeat(1, 1, tensor.size(-1)...

[View in documentation](modeling_vjepa2.py_docs.md)

### `mask_tokens`

Occurrences: 4

Context: ...tokens = config.pred_num_mask_tokens         self.mask_tokens = nn.Parameter(torch.zeros(self.num_mask_tokens, ...

[View in documentation](modeling_vjepa2.py_docs.md)

### `masked_hidden_state`

Occurrences: 5

Context: ...edInputPredictorOutput(ModelOutput):     r"""     masked_hidden_state (`torch.FloatTensor` of shape `(batch_size, seque...

[View in documentation](modeling_vjepa2.py_docs.md)

### `max_patch_num`

Occurrences: 2

Context: ...ided target mask to get the max patch num         max_patch_num = target_mask[0].max() + 1  # one extra to includ...

[View in documentation](modeling_vjepa2.py_docs.md)

### `mlp_ratio`

Occurrences: 10

Context: ...f, config: VJEPA2Config, hidden_size: int = 1024, mlp_ratio: float = 4.0):         super().__init__()        ...

[View in documentation](modeling_vjepa2.py_docs.md)

### `modeling_beit`

Occurrences: 1

Context: ... output   # Adapted from transformers.models.beit.modeling_beit.BeitDropPath class VJEPA2DropPath(nn.Module):    ...

[View in documentation](modeling_vjepa2.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...as init from ...activations import ACT2FN from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modeling_vjepa2.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutput, ImageClassifierOutput fro...

[View in documentation](modeling_vjepa2.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...rt BaseModelOutput, ImageClassifierOutput from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel f...

[View in documentation](modeling_vjepa2.py_docs.md)

### `modeling_vit`

Occurrences: 1

Context: ...beddings   # Adapted from transformers.models.vit.modeling_vit.eager_attention_forward def eager_attention_forwa...

[View in documentation](modeling_vjepa2.py_docs.md)

### `new_context_layer_shape`

Occurrences: 2

Context: ...aining else self.dropout_prob,         )          new_context_layer_shape = context_layer.size()[:-2] + (self.all_head_size...

[View in documentation](modeling_vjepa2.py_docs.md)

### `no_grad`

Occurrences: 2

Context: ... True     _supports_flash_attn = True      @torch.no_grad()     def _init_weights(self, module):         ""...

[View in documentation](modeling_vjepa2.py_docs.md)

### `num_attention_heads`

Occurrences: 20

Context: ...2Config,         hidden_size: int = 1024,         num_attention_heads: int = 16,     ):         super().__init__()     ...

[View in documentation](modeling_vjepa2.py_docs.md)

### `num_frames`

Occurrences: 4

Context: ...es_videos: torch.Tensor) -> torch.Tensor:         num_frames = pixel_values_videos.shape[1]          # Swap `f...

[View in documentation](modeling_vjepa2.py_docs.md)

### `num_heads`

Occurrences: 19

Context: ...ghts   def rotate_queries_or_keys(x, pos):     B, num_heads, N, D = x.size()      # similar to inv_freq = 1.0...

[View in documentation](modeling_vjepa2.py_docs.md)

### `num_hidden_layers`

Occurrences: 4

Context: ...             (config.drop_path_rate * i / (config.num_hidden_layers - 1) if config.num_hidden_layers > 1 else 0.0)   ...

[View in documentation](modeling_vjepa2.py_docs.md)

### `num_labels`

Occurrences: 6

Context: ...):         super().__init__(config)          self.num_labels = config.num_labels         self.vjepa2 = VJEPA2M...

[View in documentation](modeling_vjepa2.py_docs.md)

### `num_mask_tokens`

Occurrences: 4

Context: ...idden_size, config.pred_hidden_size)         self.num_mask_tokens = 0         self.zero_init_mask_tokens = config.p...

[View in documentation](modeling_vjepa2.py_docs.md)

### `num_patches`

Occurrences: 7

Context: ...patch_size),         )      @staticmethod     def num_patches(config):         return (             (config.fra...

[View in documentation](modeling_vjepa2.py_docs.md)

### `num_pooler_layers`

Occurrences: 1

Context: ...rSelfAttentionLayer(config) for _ in range(config.num_pooler_layers)]         )      def forward(self, hidden_state: ...

[View in documentation](modeling_vjepa2.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...ython         >>> import torch         >>> import numpy as np         >>> from transformers import AutoVi...

[View in documentation](modeling_vjepa2.py_docs.md)

### `o_proj`

Occurrences: 2

Context: ...ion layers, doesn't have output projection layer (o_proj)"""      # in case of modular refactoring - o_pro...

[View in documentation](modeling_vjepa2.py_docs.md)

### `other`

Occurrences: 1

Context: ...sAttention(nn.Module):     """It's different from other cross-attention layers, doesn't have output proje...

[View in documentation](modeling_vjepa2.py_docs.md)

### `out_channels`

Occurrences: 1

Context: ...         in_channels=config.in_chans,             out_channels=hidden_size,             kernel_size=(config.tube...

[View in documentation](modeling_vjepa2.py_docs.md)

### `out_features`

Occurrences: 2

Context: ...         super().__init__()         in_features = out_features = hidden_size         hidden_features = int(hidde...

[View in documentation](modeling_vjepa2.py_docs.md)

### `out_proj`

Occurrences: 3

Context: ...near(self.embed_dim, self.embed_dim)         self.out_proj = nn.Linear(self.embed_dim, self.embed_dim)      ...

[View in documentation](modeling_vjepa2.py_docs.md)

### `output_attentions`

Occurrences: 38

Context: ...tion_mask: Optional[torch.Tensor] = None,         output_attentions: bool = False,     ) -> Union[tuple[torch.Tensor,...

[View in documentation](modeling_vjepa2.py_docs.md)

### `output_hidden_states`

Occurrences: 20

Context: ...         output_attentions: bool = False,         output_hidden_states: bool = False,         **kwargs,     ) -> BaseMod...

[View in documentation](modeling_vjepa2.py_docs.md)

### `patch_embeddings`

Occurrences: 5

Context: ...      self.hidden_size = hidden_size         self.patch_embeddings = VJEPA2PatchEmbeddings3D(config, hidden_size=hid...

[View in documentation](modeling_vjepa2.py_docs.md)

### `patch_size`

Occurrences: 19

Context: ...4,     ):         super().__init__()         self.patch_size = config.patch_size         self.tubelet_size = c...

[View in documentation](modeling_vjepa2.py_docs.md)

### `pixel_values_videos`

Occurrences: 27

Context: ...nfig.patch_size)         )      def forward(self, pixel_values_videos: torch.Tensor) -> torch.Tensor:         x = self....

[View in documentation](modeling_vjepa2.py_docs.md)

### `pooled_logits`

Occurrences: 1

Context: ...s not None:             loss = self.loss_function(pooled_logits=logits, labels=labels, config=self.config)       ...

[View in documentation](modeling_vjepa2.py_docs.md)

### `pooler_output`

Occurrences: 2

Context: ..._hidden_state = outputs.last_hidden_state         pooler_output = self.pooler(last_hidden_state)         logits =...

[View in documentation](modeling_vjepa2.py_docs.md)

### `pos_ids`

Occurrences: 5

Context: ...th_ids      def apply_rotary_embeddings(self, qk, pos_ids):         d_mask, h_mask, w_mask = pos_ids       ...

[View in documentation](modeling_vjepa2.py_docs.md)

### `position_mask`

Occurrences: 5

Context: ...ard(         self,         hidden_states,         position_mask: Optional[torch.Tensor] = None,         output_at...

[View in documentation](modeling_vjepa2.py_docs.md)

### `position_masks`

Occurrences: 10

Context: ...s=True)      def sort_tokens(self, hidden_states, position_masks, argsort):         # gather position masks       ...

[View in documentation](modeling_vjepa2.py_docs.md)

### `post_init`

Occurrences: 2

Context: ...e weights and apply final processing         self.post_init()      def get_input_embeddings(self) -> VJEPA2Pa...

[View in documentation](modeling_vjepa2.py_docs.md)

### `pred_hidden_size`

Occurrences: 5

Context: ...embeddings = nn.Linear(config.hidden_size, config.pred_hidden_size)         self.num_mask_tokens = 0         self.ze...

[View in documentation](modeling_vjepa2.py_docs.md)

### `pred_mlp_ratio`

Occurrences: 1

Context: ...ntion_heads,                     mlp_ratio=config.pred_mlp_ratio,                 )                 for i in range...

[View in documentation](modeling_vjepa2.py_docs.md)

### `pred_num_attention_heads`

Occurrences: 1

Context: ...e,                     num_attention_heads=config.pred_num_attention_heads,                     mlp_ratio=config.pred_mlp_ra...

[View in documentation](modeling_vjepa2.py_docs.md)

### `pred_num_hidden_layers`

Occurrences: 4

Context: ...              config.drop_path_rate * i / (config.pred_num_hidden_layers - 1)                 if config.pred_num_hidden_la...

[View in documentation](modeling_vjepa2.py_docs.md)

### `pred_num_mask_tokens`

Occurrences: 1

Context: ...mask_tokens         self.num_mask_tokens = config.pred_num_mask_tokens         self.mask_tokens = nn.Parameter(torch.zer...

[View in documentation](modeling_vjepa2.py_docs.md)

### `pred_zero_init_mask_tokens`

Occurrences: 1

Context: ...s = 0         self.zero_init_mask_tokens = config.pred_zero_init_mask_tokens         self.num_mask_tokens = config.pred_num_ma...

[View in documentation](modeling_vjepa2.py_docs.md)

### `predicted_label`

Occurrences: 2

Context: ...         >>> logits = outputs.logits          >>> predicted_label = logits.argmax(-1).item()         >>> print(mode...

[View in documentation](modeling_vjepa2.py_docs.md)

### `predictor_embeddings`

Occurrences: 2

Context: ...it__()          self.config = config         self.predictor_embeddings = nn.Linear(config.hidden_size, config.pred_hidde...

[View in documentation](modeling_vjepa2.py_docs.md)

### `predictor_output`

Occurrences: 6

Context: ...        The masked hidden state of the model.     predictor_output (`VJEPA2WithMaskedInputPredictorOutput`, *optiona...

[View in documentation](modeling_vjepa2.py_docs.md)

### `predictor_outputs`

Occurrences: 4

Context: ... 1))]          if not skip_predictor:             predictor_outputs: BaseModelOutput = self.predictor(               ...

[View in documentation](modeling_vjepa2.py_docs.md)

### `q_len`

Occurrences: 1

Context: ...              Attention mask of shape `(batch, 1, q_len, k_v_seq_len)` where padding elements are indicat...

[View in documentation](modeling_vjepa2.py_docs.md)

### `q_proj`

Occurrences: 4

Context: ...near(self.embed_dim, self.embed_dim)         self.q_proj = nn.Linear(self.embed_dim, self.embed_dim)      ...

[View in documentation](modeling_vjepa2.py_docs.md)

### `q_seq_length`

Occurrences: 3

Context: ...e: Batch x Time x Channel"""          batch_size, q_seq_length, embed_dim = queries.shape         kv_seq_length ...

[View in documentation](modeling_vjepa2.py_docs.md)

### `qkv_bias`

Occurrences: 3

Context: ...near(hidden_size, self.all_head_size, bias=config.qkv_bias)         self.key = nn.Linear(hidden_size, self.a...

[View in documentation](modeling_vjepa2.py_docs.md)

### `query_layer`

Occurrences: 4

Context: ...size, seq_length, _ = hidden_states.shape         query_layer = (             self.query(hidden_states)        ...

[View in documentation](modeling_vjepa2.py_docs.md)

### `query_tokens`

Occurrences: 3

Context: ...2Config):         super().__init__()         self.query_tokens = nn.Parameter(torch.zeros(1, 1, config.hidden_si...

[View in documentation](modeling_vjepa2.py_docs.md)

### `random_tensor`

Occurrences: 3

Context: ...k with diff dim tensors, not just 2D ConvNets     random_tensor = keep_prob + torch.rand(shape, dtype=input.dtype...

[View in documentation](modeling_vjepa2.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...6 RGB         >>> inputs = video_processor(video, return_tensors="pt").to(device)          >>> # For inference    ...

[View in documentation](modeling_vjepa2.py_docs.md)

### `reverse_argsort`

Occurrences: 4

Context: ...rgsort = argsort.to(hidden_states.device)         reverse_argsort = torch.argsort(argsort, dim=1)         reverse_a...

[View in documentation](modeling_vjepa2.py_docs.md)

### `rotate_queries_or_keys`

Occurrences: 4

Context: ...ous()      return attn_output, attn_weights   def rotate_queries_or_keys(x, pos):     B, num_heads, N, D = x.size()      #...

[View in documentation](modeling_vjepa2.py_docs.md)

### `self_attention_layers`

Occurrences: 4

Context: ...PA2PoolerCrossAttentionLayer(config)         self.self_attention_layers = nn.ModuleList(             [VJEPA2PoolerSelfAtt...

[View in documentation](modeling_vjepa2.py_docs.md)

### `self_attention_outputs`

Occurrences: 3

Context: ...hidden_states = self.norm1(hidden_states)         self_attention_outputs = self.attention(             hidden_states,     ...

[View in documentation](modeling_vjepa2.py_docs.md)

### `self_attn`

Occurrences: 3

Context: ...den_size, eps=config.layer_norm_eps)         self.self_attn = VJEPA2PoolerSelfAttention(config)         self....

[View in documentation](modeling_vjepa2.py_docs.md)

### `seq_len`

Occurrences: 1

Context: ...             Input to the layer of shape `(batch, seq_len, embed_dim)`.             attention_mask (`torch....

[View in documentation](modeling_vjepa2.py_docs.md)

### `seq_length`

Occurrences: 6

Context: ...ensor], tuple[torch.Tensor]]:         batch_size, seq_length, _ = hidden_states.shape         query_layer = ( ...

[View in documentation](modeling_vjepa2.py_docs.md)

### `sequence_length`

Occurrences: 3

Context: ...state (`torch.FloatTensor` of shape `(batch_size, sequence_length, hidden_size)`, *optional*, returned when `contex...

[View in documentation](modeling_vjepa2.py_docs.md)

### `sequence_output`

Occurrences: 6

Context: ...en_states=output_hidden_states,         )         sequence_output = encoder_outputs.last_hidden_state          if c...

[View in documentation](modeling_vjepa2.py_docs.md)

### `skip_predictor`

Occurrences: 5

Context: ...ask: Optional[list[torch.Tensor]] = None,         skip_predictor: bool = False,         output_attentions: Optiona...

[View in documentation](modeling_vjepa2.py_docs.md)

### `sort_tokens`

Occurrences: 2

Context: ...den_size, config.hidden_size, bias=True)      def sort_tokens(self, hidden_states, position_masks, argsort):   ...

[View in documentation](modeling_vjepa2.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...values_videos"     input_modalities = "video"     supports_gradient_checkpointing = True     _no_split_modules = [         "VJEPA2L...

[View in documentation](modeling_vjepa2.py_docs.md)

### `target_dtype`

Occurrences: 2

Context: ...at(1, 1, self.config.tubelet_size, 1, 1)          target_dtype = self.patch_embeddings.proj.weight.dtype        ...

[View in documentation](modeling_vjepa2.py_docs.md)

### `target_hidden_state`

Occurrences: 3

Context: ...        The masked hidden state of the model.     target_hidden_state (`torch.FloatTensor` of shape `(batch_size, seque...

[View in documentation](modeling_vjepa2.py_docs.md)

### `target_mask`

Occurrences: 15

Context: ...length, hidden_size)`, *optional*, returned when `target_mask` is provided which is applied on VJEPA2Encoder ou...

[View in documentation](modeling_vjepa2.py_docs.md)

### `to_tuple`

Occurrences: 3

Context: ...A2WithMaskedInputPredictorOutput] = None      def to_tuple(self):         output = list(super().to_tuple()) ...

[View in documentation](modeling_vjepa2.py_docs.md)

### `token_size`

Occurrences: 2

Context: ...x, masks=None):         device = x.device         token_size = x.size(1)          # Note: when masks is none, ...

[View in documentation](modeling_vjepa2.py_docs.md)

### `tokens_per_frame`

Occurrences: 6

Context: ...False      def _get_frame_pos(self, ids):         tokens_per_frame = int(self.grid_size * self.grid_size)         re...

[View in documentation](modeling_vjepa2.py_docs.md)

### `tokens_per_row`

Occurrences: 4

Context: ...tokens_per_frame * frame_ids         # --         tokens_per_row = self.grid_size         return ids // tokens_per...

[View in documentation](modeling_vjepa2.py_docs.md)

### `torch`

Occurrences: 112

Context: ...aclass from typing import Optional, Union  import torch from torch import nn  from ... import initializat...

[View in documentation](modeling_vjepa2.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...deos)          return embeddings   # Adapted from transformers.models.vit.modeling_vit.eager_attention_forward d...

[View in documentation](modeling_vjepa2.py_docs.md)

### `transformers.models.beit.modeling_beit.BeitDropPath`

Occurrences: 1

Context: ... random_tensor     return output   # Adapted from transformers.models.beit.modeling_beit.BeitDropPath class VJEPA2DropPath(nn.Module):     """Drop path...

[View in documentation](modeling_vjepa2.py_docs.md)

### `transformers.models.beit.modeling_dinov2.drop_path`

Occurrences: 1

Context: ..._layer,)          return outputs   # Adapted from transformers.models.beit.modeling_dinov2.drop_path def drop_path(input: torch.Tensor, drop_prob: flo...

[View in documentation](modeling_vjepa2.py_docs.md)

### `transformers.models.vit.modeling_vit.eager_attention_forward`

Occurrences: 1

Context: ...deos)          return embeddings   # Adapted from transformers.models.vit.modeling_vit.eager_attention_forward def eager_attention_forward(     module: nn.Modul...

[View in documentation](modeling_vjepa2.py_docs.md)

### `trunc_normal_`

Occurrences: 6

Context: ...(module, VJEPA2AttentivePooler):             init.trunc_normal_(module.query_tokens, std=init_std)             fo...

[View in documentation](modeling_vjepa2.py_docs.md)

### `tubelet_size`

Occurrences: 10

Context: ... self.patch_size = config.patch_size         self.tubelet_size = config.tubelet_size         self.hidden_size = ...

[View in documentation](modeling_vjepa2.py_docs.md)

### `typing`

Occurrences: 1

Context: ...t Callable from dataclasses import dataclass from typing import Optional, Union  import torch from torch i...

[View in documentation](modeling_vjepa2.py_docs.md)

### `unsort_tokens`

Occurrences: 2

Context: ...    return hidden_states, position_masks      def unsort_tokens(self, hidden_states, argsort):         argsort = ...

[View in documentation](modeling_vjepa2.py_docs.md)

### `v_proj`

Occurrences: 4

Context: ...near(self.embed_dim, self.embed_dim)         self.v_proj = nn.Linear(self.embed_dim, self.embed_dim)      ...

[View in documentation](modeling_vjepa2.py_docs.md)

### `value_layer`

Occurrences: 2

Context: ...e)             .transpose(1, 2)         )         value_layer = (             self.value(hidden_states)        ...

[View in documentation](modeling_vjepa2.py_docs.md)

### `video_processor`

Occurrences: 2

Context: ...ication          >>> device = "cuda"          >>> video_processor = AutoVideoProcessor.from_pretrained("facebook/vj...

[View in documentation](modeling_vjepa2.py_docs.md)

### `w_dim`

Occurrences: 3

Context: ...elf.attention_head_size // 3) // 2))         self.w_dim = int(2 * ((self.attention_head_size // 3) // 2))...

[View in documentation](modeling_vjepa2.py_docs.md)

### `w_mask`

Occurrences: 2

Context: ...dings(self, qk, pos_ids):         d_mask, h_mask, w_mask = pos_ids         s = 0         qkd = rotate_quer...

[View in documentation](modeling_vjepa2.py_docs.md)

### `width_ids`

Occurrences: 2

Context: ...1st term) and height component (2nd term)         width_ids = (ids - tokens_per_frame * frame_ids) - tokens_p...

[View in documentation](modeling_vjepa2.py_docs.md)

### `zero_init_mask_tokens`

Occurrences: 2

Context: ...ze)         self.num_mask_tokens = 0         self.zero_init_mask_tokens = config.pred_zero_init_mask_tokens         self....

[View in documentation](modeling_vjepa2.py_docs.md)

