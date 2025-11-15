# Keywords: modeling_vit_hybrid.py

**File**: `src/transformers/models/deprecated/vit_hybrid/modeling_vit_hybrid.py`
**Keywords extracted**: 172

---

## Keyword Index

### `ACT2FN`

Occurrences: 2

Context: ...nitialization as init from ....activations import ACT2FN from ....modeling_layers import GradientCheckpoin...

[View in documentation](modeling_vit_hybrid.py_docs.md)

### `AutoImageProcessor`

Occurrences: 1

Context: ...ixel values. Pixel values can be obtained using [`AutoImageProcessor`]. See             [`ViTHybridImageProcessor.__ca...

[View in documentation](modeling_vit_hybrid.py_docs.md)

### `BaseModelOutput`

Occurrences: 3

Context: ...eckpointingLayer from ....modeling_outputs import BaseModelOutput, BaseModelOutputWithPooling, ImageClassifierOutpu...

[View in documentation](modeling_vit_hybrid.py_docs.md)

### `BaseModelOutputWithPooling`

Occurrences: 4

Context: ...from ....modeling_outputs import BaseModelOutput, BaseModelOutputWithPooling, ImageClassifierOutput from ....modeling_utils im...

[View in documentation](modeling_vit_hybrid.py_docs.md)

### `BoolTensor`

Occurrences: 3

Context: ...h.Tensor,         bool_masked_pos: Optional[torch.BoolTensor] = None,         interpolate_pos_encoding: bool =...

[View in documentation](modeling_vit_hybrid.py_docs.md)

### `FloatTensor`

Occurrences: 1

Context: ...ING = r"""     Args:         pixel_values (`torch.FloatTensor` of shape `(batch_size, num_channels, height, wid...

[View in documentation](modeling_vit_hybrid.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ...ons import ACT2FN from ....modeling_layers import GradientCheckpointingLayer from ....modeling_outputs import BaseModelOutput,...

[View in documentation](modeling_vit_hybrid.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...-8 # Copyright 2022 Google AI, Ross Wightman, The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modeling_vit_hybrid.py_docs.md)

### `ImageClassifierOutput`

Occurrences: 4

Context: ...port BaseModelOutput, BaseModelOutputWithPooling, ImageClassifierOutput from ....modeling_utils import PreTrainedModel fr...

[View in documentation](modeling_vit_hybrid.py_docs.md)

### `ImageNet`

Occurrences: 1

Context: ...nal hidden     state of the [CLS] token) e.g. for ImageNet.     """,     VIT_START_DOCSTRING, ) class ViTHyb...

[View in documentation](modeling_vit_hybrid.py_docs.md)

### `ImageProcessor`

Occurrences: 1

Context: ...maybe have a cleaner way to cast the input (from `ImageProcessor` side?)         expected_dtype = self.embeddings....

[View in documentation](modeling_vit_hybrid.py_docs.md)

### `LayerNorm`

Occurrences: 5

Context: ...Output(config)         self.layernorm_before = nn.LayerNorm(config.hidden_size, eps=config.layer_norm_eps)   ...

[View in documentation](modeling_vit_hybrid.py_docs.md)

### `LongTensor`

Occurrences: 1

Context: ...ifierOutput]:         r"""         labels (`torch.LongTensor` of shape `(batch_size,)`, *optional*):          ...

[View in documentation](modeling_vit_hybrid.py_docs.md)

### `ModelOutput`

Occurrences: 1

Context: ...:             Whether or not to return a [`~utils.ModelOutput`] instead of a plain tuple. """   @add_start_docs...

[View in documentation](modeling_vit_hybrid.py_docs.md)

### `ModuleList`

Occurrences: 1

Context: ...     self.config = config         self.layer = nn.ModuleList([ViTHybridLayer(config) for _ in range(config.num...

[View in documentation](modeling_vit_hybrid.py_docs.md)

### `Optional`

Occurrences: 16

Context: ...rt collections.abc import math from typing import Optional, Union  import torch from torch import nn  from ....

[View in documentation](modeling_vit_hybrid.py_docs.md)

### `PreTrainedModel`

Occurrences: 4

Context: ...geClassifierOutput from ....modeling_utils import PreTrainedModel from ....utils import (     add_code_sample_docst...

[View in documentation](modeling_vit_hybrid.py_docs.md)

### `PyTorch`

Occurrences: 4

Context: ...rmissions and # limitations under the License. """PyTorch ViT Hybrid model."""  import collections.abc impo...

[View in documentation](modeling_vit_hybrid.py_docs.md)

### `ValueError`

Occurrences: 5

Context: ...one.config.model_type != "bit":             raise ValueError(f"Backbone model type {self.backbone.model_type} ...

[View in documentation](modeling_vit_hybrid.py_docs.md)

### `ViTHybridAttention`

Occurrences: 3

Context: ...den_states)          return hidden_states   class ViTHybridAttention(nn.Module):     def __init__(self, config: ViTHyb...

[View in documentation](modeling_vit_hybrid.py_docs.md)

### `ViTHybridConfig`

Occurrences: 17

Context: ...ad_backbone from .configuration_vit_hybrid import ViTHybridConfig   logger = logging.get_logger(__name__)  # Genera...

[View in documentation](modeling_vit_hybrid.py_docs.md)

### `ViTHybridEmbeddings`

Occurrences: 4

Context: ...LASS_EXPECTED_OUTPUT = "tabby, tabby cat"   class ViTHybridEmbeddings(nn.Module):     """     Construct the CLS token, ...

[View in documentation](modeling_vit_hybrid.py_docs.md)

### `ViTHybridEncoder`

Occurrences: 2

Context: ...utput,) + outputs          return outputs   class ViTHybridEncoder(nn.Module):     def __init__(self, config: ViTHyb...

[View in documentation](modeling_vit_hybrid.py_docs.md)

### `ViTHybridForImageClassification`

Occurrences: 2

Context: ...ageNet.     """,     VIT_START_DOCSTRING, ) class ViTHybridForImageClassification(ViTHybridPreTrainedModel):     def __init__(self,...

[View in documentation](modeling_vit_hybrid.py_docs.md)

### `ViTHybridIntermediate`

Occurrences: 2

Context: ...tion = ViTHybridSdpaSelfAttention(config)   class ViTHybridIntermediate(nn.Module):     def __init__(self, config: ViTHyb...

[View in documentation](modeling_vit_hybrid.py_docs.md)

### `ViTHybridLayer`

Occurrences: 4

Context: ...    """     The residual connection is defined in ViTHybridLayer instead of here (as is the case with other models...

[View in documentation](modeling_vit_hybrid.py_docs.md)

### `ViTHybridModel`

Occurrences: 3

Context: ...c head on top.",     VIT_START_DOCSTRING, ) class ViTHybridModel(ViTHybridPreTrainedModel):     def __init__(self,...

[View in documentation](modeling_vit_hybrid.py_docs.md)

### `ViTHybridOutput`

Occurrences: 2

Context: ...den_states)          return hidden_states   class ViTHybridOutput(nn.Module):     def __init__(self, config: ViTHyb...

[View in documentation](modeling_vit_hybrid.py_docs.md)

### `ViTHybridPatchEmbeddings`

Occurrences: 3

Context: ...k_token else None         self.patch_embeddings = ViTHybridPatchEmbeddings(config)         num_patches = self.patch_embeddin...

[View in documentation](modeling_vit_hybrid.py_docs.md)

### `ViTHybridPooler`

Occurrences: 2

Context: ... eps=config.layer_norm_eps)         self.pooler = ViTHybridPooler(config) if add_pooling_layer else None          #...

[View in documentation](modeling_vit_hybrid.py_docs.md)

### `ViTHybridPreTrainedModel`

Occurrences: 4

Context: ...attentions=all_self_attentions,         )   class ViTHybridPreTrainedModel(PreTrainedModel):     """     An abstract class t...

[View in documentation](modeling_vit_hybrid.py_docs.md)

### `ViTHybridSdpaAttention`

Occurrences: 2

Context: ... if we output them         return outputs   class ViTHybridSdpaAttention(ViTHybridAttention):     def __init__(self, confi...

[View in documentation](modeling_vit_hybrid.py_docs.md)

### `ViTHybridSdpaSelfAttention`

Occurrences: 2

Context: ... (context_layer,)          return outputs   class ViTHybridSdpaSelfAttention(ViTHybridSelfAttention):     def __init__(self, c...

[View in documentation](modeling_vit_hybrid.py_docs.md)

### `ViTHybridSelfAttention`

Occurrences: 3

Context: ...ranspose(1, 2)          return embeddings   class ViTHybridSelfAttention(nn.Module):     def __init__(self, config: ViTHyb...

[View in documentation](modeling_vit_hybrid.py_docs.md)

### `ViTHybridSelfOutput`

Occurrences: 2

Context: ...hape)          return context_layer, None   class ViTHybridSelfOutput(nn.Module):     """     The residual connection i...

[View in documentation](modeling_vit_hybrid.py_docs.md)

### `__init__`

Occurrences: 28

Context: ...Optionally, also the mask token.     """      def __init__(self, config: ViTHybridConfig, use_mask_token: bo...

[View in documentation](modeling_vit_hybrid.py_docs.md)

### `_init_weights`

Occurrences: 1

Context: ...upports_sdpa = True      @torch.no_grad()     def _init_weights(self, module: Union[nn.Linear, nn.Conv2d, nn.Laye...

[View in documentation](modeling_vit_hybrid.py_docs.md)

### `_prune_heads`

Occurrences: 1

Context: ... return self.embeddings.patch_embeddings      def _prune_heads(self, heads_to_prune: dict[int, list[int]]) -> No...

[View in documentation](modeling_vit_hybrid.py_docs.md)

### `add_code_sample_docstrings`

Occurrences: 3

Context: ...mport PreTrainedModel from ....utils import (     add_code_sample_docstrings,     add_start_docstrings,     add_start_docstrin...

[View in documentation](modeling_vit_hybrid.py_docs.md)

### `add_pooling_layer`

Occurrences: 3

Context: ...:     def __init__(self, config: ViTHybridConfig, add_pooling_layer: bool = True, use_mask_token: bool = False):     ...

[View in documentation](modeling_vit_hybrid.py_docs.md)

### `add_start_docstrings`

Occurrences: 3

Context: ...tils import (     add_code_sample_docstrings,     add_start_docstrings,     add_start_docstrings_to_model_forward,     l...

[View in documentation](modeling_vit_hybrid.py_docs.md)

### `add_start_docstrings_to_model_forward`

Occurrences: 3

Context: ..._sample_docstrings,     add_start_docstrings,     add_start_docstrings_to_model_forward,     logging,     torch_int, ) from ....utils.bac...

[View in documentation](modeling_vit_hybrid.py_docs.md)

### `align_corners`

Occurrences: 1

Context: ...w_width),             mode="bicubic",             align_corners=False,         )          patch_pos_embed = patch...

[View in documentation](modeling_vit_hybrid.py_docs.md)

### `all_head_size`

Occurrences: 6

Context: ...n_size / config.num_attention_heads)         self.all_head_size = self.num_attention_heads * self.attention_head_...

[View in documentation](modeling_vit_hybrid.py_docs.md)

### `all_hidden_states`

Occurrences: 7

Context: ...,     ) -> Union[tuple, BaseModelOutput]:         all_hidden_states = () if output_hidden_states else None         al...

[View in documentation](modeling_vit_hybrid.py_docs.md)

### `all_self_attentions`

Occurrences: 5

Context: ...es = () if output_hidden_states else None         all_self_attentions = () if output_attentions else None          for ...

[View in documentation](modeling_vit_hybrid.py_docs.md)

### `attention_head_size`

Occurrences: 4

Context: ...n_heads = config.num_attention_heads         self.attention_head_size = int(config.hidden_size / config.num_attention_h...

[View in documentation](modeling_vit_hybrid.py_docs.md)

### `attention_output`

Occurrences: 5

Context: ...ention(hidden_states, output_attentions)          attention_output = self.output(self_outputs[0], hidden_states)    ...

[View in documentation](modeling_vit_hybrid.py_docs.md)

### `attention_probs`

Occurrences: 5

Context: ...ze the attention scores to probabilities.         attention_probs = nn.functional.softmax(attention_scores, dim=-1)...

[View in documentation](modeling_vit_hybrid.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 4

Context: ...v_bias)          self.dropout = nn.Dropout(config.attention_probs_dropout_prob)      def transpose_for_scores(self, x: torch.Ten...

[View in documentation](modeling_vit_hybrid.py_docs.md)

### `attention_scores`

Occurrences: 4

Context: ...nd "key" to get the raw attention scores.         attention_scores = torch.matmul(query_layer, key_layer.transpose(-...

[View in documentation](modeling_vit_hybrid.py_docs.md)

### `backbone_featmap_shape`

Occurrences: 1

Context: ...re_size is None:             feature_map = config.backbone_featmap_shape              feature_size = feature_map[-2:]     ...

[View in documentation](modeling_vit_hybrid.py_docs.md)

### `backbone_utils`

Occurrences: 1

Context: ...ard,     logging,     torch_int, ) from ....utils.backbone_utils import load_backbone from .configuration_vit_hybr...

[View in documentation](modeling_vit_hybrid.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ... models.     """      config: ViTHybridConfig     base_model_prefix = "vit"     main_input_name = "pixel_values"     ...

[View in documentation](modeling_vit_hybrid.py_docs.md)

### `batch_size`

Occurrences: 8

Context: ...ing: bool = False,     ) -> torch.Tensor:         batch_size, num_channels, height, width = pixel_values.shape...

[View in documentation](modeling_vit_hybrid.py_docs.md)

### `bool_masked_pos`

Occurrences: 7

Context: ...self,         pixel_values: torch.Tensor,         bool_masked_pos: Optional[torch.BoolTensor] = None,         inter...

[View in documentation](modeling_vit_hybrid.py_docs.md)

### `chunk_size_feed_forward`

Occurrences: 2

Context: ... -> None:         super().__init__()         self.chunk_size_feed_forward = config.chunk_size_feed_forward         self.seq...

[View in documentation](modeling_vit_hybrid.py_docs.md)

### `class_pos_embed`

Occurrences: 2

Context: ...         return self.position_embeddings          class_pos_embed = self.position_embeddings[:, :1]         patch_p...

[View in documentation](modeling_vit_hybrid.py_docs.md)

### `cls_token`

Occurrences: 3

Context: ...-> None:         super().__init__()          self.cls_token = nn.Parameter(torch.randn(1, 1, config.hidden_si...

[View in documentation](modeling_vit_hybrid.py_docs.md)

### `cls_tokens`

Occurrences: 2

Context: ... [CLS] token to the embedded patch tokens         cls_tokens = self.cls_token.expand(batch_size, -1, -1)      ...

[View in documentation](modeling_vit_hybrid.py_docs.md)

### `collections.abc`

Occurrences: 4

Context: ... License. """PyTorch ViT Hybrid model."""  import collections.abc import math from typing import Optional, Union  i...

[View in documentation](modeling_vit_hybrid.py_docs.md)

### `config_class`

Occurrences: 2

Context: ...  output_type=BaseModelOutputWithPooling,         config_class=_CONFIG_FOR_DOC,         modality="vision",      ...

[View in documentation](modeling_vit_hybrid.py_docs.md)

### `configuration_vit_hybrid`

Occurrences: 1

Context: .....utils.backbone_utils import load_backbone from .configuration_vit_hybrid import ViTHybridConfig   logger = logging.get_log...

[View in documentation](modeling_vit_hybrid.py_docs.md)

### `context_layer`

Occurrences: 15

Context: ...on_probs = self.dropout(attention_probs)          context_layer = torch.matmul(attention_probs, value_layer)     ...

[View in documentation](modeling_vit_hybrid.py_docs.md)

### `embedding_output`

Occurrences: 2

Context: ...values = pixel_values.to(expected_dtype)          embedding_output = self.embeddings(             pixel_values, bool...

[View in documentation](modeling_vit_hybrid.py_docs.md)

### `embedding_size`

Occurrences: 1

Context: ...num_attention_heads != 0 and not hasattr(config, "embedding_size"):             raise ValueError(                 ...

[View in documentation](modeling_vit_hybrid.py_docs.md)

### `encoder_outputs`

Occurrences: 5

Context: ...oding=interpolate_pos_encoding         )          encoder_outputs = self.encoder(             embedding_output,    ...

[View in documentation](modeling_vit_hybrid.py_docs.md)

### `expected_dtype`

Occurrences: 3

Context: ...t the input (from `ImageProcessor` side?)         expected_dtype = self.embeddings.patch_embeddings.projection.wei...

[View in documentation](modeling_vit_hybrid.py_docs.md)

### `expected_output`

Occurrences: 2

Context: ...ONFIG_FOR_DOC,         modality="vision",         expected_output=_EXPECTED_OUTPUT_SHAPE,     )     def forward(   ...

[View in documentation](modeling_vit_hybrid.py_docs.md)

### `feature_dim`

Occurrences: 4

Context: ....backbone.model_type} is not supported.")         feature_dim = self.backbone.channels[-1]          if feature_...

[View in documentation](modeling_vit_hybrid.py_docs.md)

### `feature_map`

Occurrences: 3

Context: ...-1]          if feature_size is None:             feature_map = config.backbone_featmap_shape              feat...

[View in documentation](modeling_vit_hybrid.py_docs.md)

### `feature_maps`

Occurrences: 1

Context: ...)          features = self.backbone(pixel_values).feature_maps[-1]         embeddings = self.projection(features...

[View in documentation](modeling_vit_hybrid.py_docs.md)

### `feature_size`

Occurrences: 10

Context: ...nsformer.     """      def __init__(self, config, feature_size=None):         super().__init__()         image_s...

[View in documentation](modeling_vit_hybrid.py_docs.md)

### `first_token_tensor`

Occurrences: 2

Context: ...rresponding         # to the first token.         first_token_tensor = hidden_states[:, 0]         pooled_output = sel...

[View in documentation](modeling_vit_hybrid.py_docs.md)

### `forward`

Occurrences: 13

Context: ...lass_pos_embed, patch_pos_embed), dim=1)      def forward(         self,         pixel_values: torch.Tensor...

[View in documentation](modeling_vit_hybrid.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ...  configuration. Check out the [`~PreTrainedModel.from_pretrained`] method to load the model weights. """  VIT_INPU...

[View in documentation](modeling_vit_hybrid.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ...inal processing         self.post_init()      def get_input_embeddings(self) -> ViTHybridPatchEmbeddings:         return...

[View in documentation](modeling_vit_hybrid.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ..._hybrid import ViTHybridConfig   logger = logging.get_logger(__name__)  # General docstring _CONFIG_FOR_DOC = ...

[View in documentation](modeling_vit_hybrid.py_docs.md)

### `gradient_checkpointing`

Occurrences: 1

Context: ...in range(config.num_hidden_layers)])         self.gradient_checkpointing = False      def forward(         self,         h...

[View in documentation](modeling_vit_hybrid.py_docs.md)

### `grid_size`

Occurrences: 3

Context: ...re_dim = self.backbone.channels[-1]          self.grid_size = (feature_size[0] // patch_size[0], feature_size...

[View in documentation](modeling_vit_hybrid.py_docs.md)

### `head_outputs`

Occurrences: 2

Context: ...lse None          if not return_dict:             head_outputs = (sequence_output, pooled_output) if pooled_outp...

[View in documentation](modeling_vit_hybrid.py_docs.md)

### `heads_to_prune`

Occurrences: 3

Context: ...ings.patch_embeddings      def _prune_heads(self, heads_to_prune: dict[int, list[int]]) -> None:         """      ...

[View in documentation](modeling_vit_hybrid.py_docs.md)

### `hidden_act`

Occurrences: 3

Context: ...g.intermediate_size)         if isinstance(config.hidden_act, str):             self.intermediate_act_fn = ACT...

[View in documentation](modeling_vit_hybrid.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 3

Context: ...n_size))         self.dropout = nn.Dropout(config.hidden_dropout_prob)         self.patch_size = config.patch_size     ...

[View in documentation](modeling_vit_hybrid.py_docs.md)

### `hidden_size`

Occurrences: 23

Context: ...cls_token = nn.Parameter(torch.randn(1, 1, config.hidden_size))         self.mask_token = nn.Parameter(torch.ze...

[View in documentation](modeling_vit_hybrid.py_docs.md)

### `hidden_states`

Occurrences: 53

Context: ...m_channels, height, width)` into the initial     `hidden_states` (patch embeddings) of shape `(batch_size, seq_le...

[View in documentation](modeling_vit_hybrid.py_docs.md)

### `image_size`

Occurrences: 13

Context: ...re_size=None):         super().__init__()         image_size, patch_size = config.image_size, config.patch_siz...

[View in documentation](modeling_vit_hybrid.py_docs.md)

### `initialization`

Occurrences: 2

Context: ...port torch from torch import nn  from .... import initialization as init from ....activations import ACT2FN from ....

[View in documentation](modeling_vit_hybrid.py_docs.md)

### `initializer_range`

Occurrences: 3

Context: ..._normal_(module.weight, mean=0.0, std=self.config.initializer_range)             if module.bias is not None:         ...

[View in documentation](modeling_vit_hybrid.py_docs.md)

### `input_tensor`

Occurrences: 3

Context: ...   def forward(self, hidden_states: torch.Tensor, input_tensor: torch.Tensor) -> torch.Tensor:         hidden_st...

[View in documentation](modeling_vit_hybrid.py_docs.md)

### `intermediate_act_fn`

Occurrences: 3

Context: ...nstance(config.hidden_act, str):             self.intermediate_act_fn = ACT2FN[config.hidden_act]         else:        ...

[View in documentation](modeling_vit_hybrid.py_docs.md)

### `intermediate_size`

Occurrences: 2

Context: ...self.dense = nn.Linear(config.hidden_size, config.intermediate_size)         if isinstance(config.hidden_act, str):  ...

[View in documentation](modeling_vit_hybrid.py_docs.md)

### `interpolate_pos_encoding`

Occurrences: 15

Context: ...ransformers.models.vit.modeling_vit.ViTEmbeddings.interpolate_pos_encoding     def interpolate_pos_encoding(self, embeddings...

[View in documentation](modeling_vit_hybrid.py_docs.md)

### `is_causal`

Occurrences: 1

Context: ...opout_prob if self.training else 0.0,             is_causal=False,             scale=None,         )         ...

[View in documentation](modeling_vit_hybrid.py_docs.md)

### `is_tracing`

Occurrences: 1

Context: ...for dynamic input shapes         if not torch.jit.is_tracing() and num_patches == num_positions and height == ...

[View in documentation](modeling_vit_hybrid.py_docs.md)

### `kernel_size`

Occurrences: 1

Context: ....projection = nn.Conv2d(feature_dim, hidden_size, kernel_size=patch_size, stride=patch_size)      def forward(s...

[View in documentation](modeling_vit_hybrid.py_docs.md)

### `key_layer`

Occurrences: 4

Context: ..._query_layer = self.query(hidden_states)          key_layer = self.transpose_for_scores(self.key(hidden_state...

[View in documentation](modeling_vit_hybrid.py_docs.md)

### `last_hidden_state`

Occurrences: 2

Context: ...None)         return BaseModelOutput(             last_hidden_state=hidden_states,             hidden_states=all_hidd...

[View in documentation](modeling_vit_hybrid.py_docs.md)

### `layer_module`

Occurrences: 2

Context: ...() if output_attentions else None          for i, layer_module in enumerate(self.layer):             if output_h...

[View in documentation](modeling_vit_hybrid.py_docs.md)

### `layer_norm_eps`

Occurrences: 3

Context: ...ore = nn.LayerNorm(config.hidden_size, eps=config.layer_norm_eps)         self.layernorm_after = nn.LayerNorm(conf...

[View in documentation](modeling_vit_hybrid.py_docs.md)

### `layer_num`

Occurrences: 1

Context: ...unes heads of the model. heads_to_prune: dict of {layer_num: list of heads to prune in this layer} See base  ...

[View in documentation](modeling_vit_hybrid.py_docs.md)

### `layer_output`

Occurrences: 6

Context: ...norm is also applied after self-attention         layer_output = self.layernorm_after(hidden_states)         lay...

[View in documentation](modeling_vit_hybrid.py_docs.md)

### `layer_outputs`

Occurrences: 3

Context: ...all_hidden_states + (hidden_states,)              layer_outputs = layer_module(hidden_states, output_attentions) ...

[View in documentation](modeling_vit_hybrid.py_docs.md)

### `layernorm_after`

Occurrences: 2

Context: ...den_size, eps=config.layer_norm_eps)         self.layernorm_after = nn.LayerNorm(config.hidden_size, eps=config.lay...

[View in documentation](modeling_vit_hybrid.py_docs.md)

### `layernorm_before`

Occurrences: 2

Context: ...elf.output = ViTHybridOutput(config)         self.layernorm_before = nn.LayerNorm(config.hidden_size, eps=config.lay...

[View in documentation](modeling_vit_hybrid.py_docs.md)

### `load_backbone`

Occurrences: 2

Context: ...torch_int, ) from ....utils.backbone_utils import load_backbone from .configuration_vit_hybrid import ViTHybridCo...

[View in documentation](modeling_vit_hybrid.py_docs.md)

### `loss_function`

Occurrences: 1

Context: ...   if labels is not None:             loss = self.loss_function(labels, logits, self.config)          if not retu...

[View in documentation](modeling_vit_hybrid.py_docs.md)

### `main_input_name`

Occurrences: 1

Context: ...ViTHybridConfig     base_model_prefix = "vit"     main_input_name = "pixel_values"     supports_gradient_checkpoint...

[View in documentation](modeling_vit_hybrid.py_docs.md)

### `mask_token`

Occurrences: 3

Context: ...rch.randn(1, 1, config.hidden_size))         self.mask_token = nn.Parameter(torch.zeros(1, 1, config.hidden_si...

[View in documentation](modeling_vit_hybrid.py_docs.md)

### `mask_tokens`

Occurrences: 4

Context: ...     seq_length = embeddings.shape[1]             mask_tokens = self.mask_token.expand(batch_size, seq_length, ...

[View in documentation](modeling_vit_hybrid.py_docs.md)

### `math`

Occurrences: 2

Context: ...T Hybrid model."""  import collections.abc import math from typing import Optional, Union  import torch ...

[View in documentation](modeling_vit_hybrid.py_docs.md)

### `mixed_query_layer`

Occurrences: 4

Context: ...sor, torch.Tensor], tuple[torch.Tensor]]:         mixed_query_layer = self.query(hidden_states)          key_layer = ...

[View in documentation](modeling_vit_hybrid.py_docs.md)

### `model_type`

Occurrences: 2

Context: ..._backbone(config)         if self.backbone.config.model_type != "bit":             raise ValueError(f"Backbone...

[View in documentation](modeling_vit_hybrid.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ... init from ....activations import ACT2FN from ....modeling_layers import GradientCheckpointingLayer from ....modeli...

[View in documentation](modeling_vit_hybrid.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ...layers import GradientCheckpointingLayer from ....modeling_outputs import BaseModelOutput, BaseModelOutputWithPoolin...

[View in documentation](modeling_vit_hybrid.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...OutputWithPooling, ImageClassifierOutput from ....modeling_utils import PreTrainedModel from ....utils import (   ...

[View in documentation](modeling_vit_hybrid.py_docs.md)

### `modeling_vit`

Occurrences: 1

Context: ...config      # Copied from transformers.models.vit.modeling_vit.ViTEmbeddings.interpolate_pos_encoding     def in...

[View in documentation](modeling_vit_hybrid.py_docs.md)

### `new_context_layer_shape`

Occurrences: 4

Context: ...xt_layer.permute(0, 2, 1, 3).contiguous()         new_context_layer_shape = context_layer.size()[:-2] + (self.all_head_size...

[View in documentation](modeling_vit_hybrid.py_docs.md)

### `new_height`

Occurrences: 2

Context: ... 1:]          dim = embeddings.shape[-1]          new_height = height // self.patch_size         new_width = w...

[View in documentation](modeling_vit_hybrid.py_docs.md)

### `new_width`

Occurrences: 2

Context: ...   new_height = height // self.patch_size         new_width = width // self.patch_size          sqrt_num_posi...

[View in documentation](modeling_vit_hybrid.py_docs.md)

### `new_x_shape`

Occurrences: 2

Context: ...s(self, x: torch.Tensor) -> torch.Tensor:         new_x_shape = x.size()[:-1] + (self.num_attention_heads, self...

[View in documentation](modeling_vit_hybrid.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...bridLayer"]     _supports_sdpa = True      @torch.no_grad()     def _init_weights(self, module: Union[nn.Li...

[View in documentation](modeling_vit_hybrid.py_docs.md)

### `num_attention_heads`

Occurrences: 7

Context: ...__init__()         if config.hidden_size % config.num_attention_heads != 0 and not hasattr(config, "embedding_size"):  ...

[View in documentation](modeling_vit_hybrid.py_docs.md)

### `num_channels`

Occurrences: 10

Context: ...False,     ) -> torch.Tensor:         batch_size, num_channels, height, width = pixel_values.shape         embed...

[View in documentation](modeling_vit_hybrid.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...ist([ViTHybridLayer(config) for _ in range(config.num_hidden_layers)])         self.gradient_checkpointing = False   ...

[View in documentation](modeling_vit_hybrid.py_docs.md)

### `num_labels`

Occurrences: 7

Context: ...e:         super().__init__(config)          self.num_labels = config.num_labels         self.vit = ViTHybridM...

[View in documentation](modeling_vit_hybrid.py_docs.md)

### `num_patches`

Occurrences: 7

Context: ...ddings = ViTHybridPatchEmbeddings(config)         num_patches = self.patch_embeddings.num_patches         self....

[View in documentation](modeling_vit_hybrid.py_docs.md)

### `num_positions`

Occurrences: 3

Context: ...    num_patches = embeddings.shape[1] - 1         num_positions = self.position_embeddings.shape[1] - 1          ...

[View in documentation](modeling_vit_hybrid.py_docs.md)

### `output_attentions`

Occurrences: 23

Context: ...lf, hidden_states: Optional[torch.Tensor] = None, output_attentions: bool = False     ) -> Union[tuple[torch.Tensor, ...

[View in documentation](modeling_vit_hybrid.py_docs.md)

### `output_hidden_states`

Occurrences: 15

Context: ...         output_attentions: bool = False,         output_hidden_states: bool = False,         return_dict: bool = True, ...

[View in documentation](modeling_vit_hybrid.py_docs.md)

### `output_type`

Occurrences: 2

Context: ...(         checkpoint=_CHECKPOINT_FOR_DOC,         output_type=BaseModelOutputWithPooling,         config_class=...

[View in documentation](modeling_vit_hybrid.py_docs.md)

### `patch_embeddings`

Occurrences: 5

Context: ...n_size)) if use_mask_token else None         self.patch_embeddings = ViTHybridPatchEmbeddings(config)         num_pa...

[View in documentation](modeling_vit_hybrid.py_docs.md)

### `patch_pos_embed`

Occurrences: 10

Context: ...s_embed = self.position_embeddings[:, :1]         patch_pos_embed = self.position_embeddings[:, 1:]          dim = ...

[View in documentation](modeling_vit_hybrid.py_docs.md)

### `patch_size`

Occurrences: 17

Context: ....Dropout(config.hidden_dropout_prob)         self.patch_size = config.patch_size         self.config = config ...

[View in documentation](modeling_vit_hybrid.py_docs.md)

### `pixel_values`

Occurrences: 18

Context: ...), dim=1)      def forward(         self,         pixel_values: torch.Tensor,         bool_masked_pos: Optional[...

[View in documentation](modeling_vit_hybrid.py_docs.md)

### `pooled_output`

Occurrences: 8

Context: ..._output = self.layernorm(sequence_output)         pooled_output = self.pooler(sequence_output) if self.pooler is ...

[View in documentation](modeling_vit_hybrid.py_docs.md)

### `pooler_output`

Occurrences: 1

Context: ...   last_hidden_state=sequence_output,             pooler_output=pooled_output,             hidden_states=encoder_...

[View in documentation](modeling_vit_hybrid.py_docs.md)

### `position_embeddings`

Occurrences: 7

Context: ... = self.patch_embeddings.num_patches         self.position_embeddings = nn.Parameter(torch.randn(1, num_patches + 1, co...

[View in documentation](modeling_vit_hybrid.py_docs.md)

### `post_init`

Occurrences: 2

Context: ...e weights and apply final processing         self.post_init()      def get_input_embeddings(self) -> ViTHybri...

[View in documentation](modeling_vit_hybrid.py_docs.md)

### `prune_heads`

Occurrences: 1

Context: ...:             self.encoder.layer[layer].attention.prune_heads(heads)      @add_start_docstrings_to_model_forwar...

[View in documentation](modeling_vit_hybrid.py_docs.md)

### `qkv_bias`

Occurrences: 3

Context: ...nfig.hidden_size, self.all_head_size, bias=config.qkv_bias)         self.key = nn.Linear(config.hidden_size,...

[View in documentation](modeling_vit_hybrid.py_docs.md)

### `query_layer`

Occurrences: 4

Context: ...ose_for_scores(self.value(hidden_states))         query_layer = self.transpose_for_scores(mixed_query_layer)   ...

[View in documentation](modeling_vit_hybrid.py_docs.md)

### `return_dict`

Occurrences: 17

Context: ...      output_hidden_states: bool = False,         return_dict: bool = True,     ) -> Union[tuple, BaseModelOutp...

[View in documentation](modeling_vit_hybrid.py_docs.md)

### `scaled_dot_product_attention`

Occurrences: 1

Context: ...yer)          context_layer = torch.nn.functional.scaled_dot_product_attention(             query_layer,             key_layer, ...

[View in documentation](modeling_vit_hybrid.py_docs.md)

### `self_attention_outputs`

Occurrences: 3

Context: ...sor, torch.Tensor], tuple[torch.Tensor]]:         self_attention_outputs = self.attention(             self.layernorm_befo...

[View in documentation](modeling_vit_hybrid.py_docs.md)

### `self_outputs`

Occurrences: 3

Context: ...sor, torch.Tensor], tuple[torch.Tensor]]:         self_outputs = self.attention(hidden_states, output_attentions...

[View in documentation](modeling_vit_hybrid.py_docs.md)

### `seq_len_dim`

Occurrences: 1

Context: ...ard = config.chunk_size_feed_forward         self.seq_len_dim = 1         self.attention = VIT_HYBRID_ATTENTION...

[View in documentation](modeling_vit_hybrid.py_docs.md)

### `seq_length`

Occurrences: 3

Context: ...      if bool_masked_pos is not None:             seq_length = embeddings.shape[1]             mask_tokens = s...

[View in documentation](modeling_vit_hybrid.py_docs.md)

### `sequence_output`

Occurrences: 9

Context: ...       return_dict=return_dict,         )         sequence_output = encoder_outputs[0]         sequence_output = se...

[View in documentation](modeling_vit_hybrid.py_docs.md)

### `sqrt_num_positions`

Occurrences: 3

Context: ...    new_width = width // self.patch_size          sqrt_num_positions = torch_int(num_positions**0.5)         patch_pos...

[View in documentation](modeling_vit_hybrid.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ... = "vit"     main_input_name = "pixel_values"     supports_gradient_checkpointing = True     _no_split_modules = ["ViTHybridEmbeddi...

[View in documentation](modeling_vit_hybrid.py_docs.md)

### `torch`

Occurrences: 56

Context: ...t math from typing import Optional, Union  import torch from torch import nn  from .... import initializa...

[View in documentation](modeling_vit_hybrid.py_docs.md)

### `torch_int`

Occurrences: 2

Context: ...art_docstrings_to_model_forward,     logging,     torch_int, ) from ....utils.backbone_utils import load_back...

[View in documentation](modeling_vit_hybrid.py_docs.md)

### `transformers.models.vit.modeling_vit.ViTEmbeddings.interpolate_pos_encoding`

Occurrences: 1

Context: ...e         self.config = config      # Copied from transformers.models.vit.modeling_vit.ViTEmbeddings.interpolate_pos_encoding     def interpolate_pos_encoding(self, embeddings...

[View in documentation](modeling_vit_hybrid.py_docs.md)

### `transpose_for_scores`

Occurrences: 7

Context: ...out(config.attention_probs_dropout_prob)      def transpose_for_scores(self, x: torch.Tensor) -> torch.Tensor:         n...

[View in documentation](modeling_vit_hybrid.py_docs.md)

### `trunc_normal_`

Occurrences: 3

Context: ...module, (nn.Linear, nn.Conv2d)):             init.trunc_normal_(module.weight, mean=0.0, std=self.config.initiali...

[View in documentation](modeling_vit_hybrid.py_docs.md)

### `turns`

Occurrences: 1

Context: ...atchEmbeddings(nn.Module):     """     This class turns `pixel_values` of shape `(batch_size, num_channel...

[View in documentation](modeling_vit_hybrid.py_docs.md)

### `type_as`

Occurrences: 1

Context: ...             mask = bool_masked_pos.unsqueeze(-1).type_as(mask_tokens)             embeddings = embeddings ...

[View in documentation](modeling_vit_hybrid.py_docs.md)

### `typing`

Occurrences: 1

Context: ...odel."""  import collections.abc import math from typing import Optional, Union  import torch from torch i...

[View in documentation](modeling_vit_hybrid.py_docs.md)

### `use_mask_token`

Occurrences: 5

Context: ...      def __init__(self, config: ViTHybridConfig, use_mask_token: bool = False) -> None:         super().__init__(...

[View in documentation](modeling_vit_hybrid.py_docs.md)

### `use_return_dict`

Occurrences: 2

Context: ..._dict if return_dict is not None else self.config.use_return_dict          if pixel_values is None:             rai...

[View in documentation](modeling_vit_hybrid.py_docs.md)

### `value_layer`

Occurrences: 4

Context: ...spose_for_scores(self.key(hidden_states))         value_layer = self.transpose_for_scores(self.value(hidden_sta...

[View in documentation](modeling_vit_hybrid.py_docs.md)

### `vision_transformer`

Occurrences: 2

Context: ...ino/blob/de9ee3df6cf39fac952ab558447af1fa1365362a/vision_transformer.py#L174-L194, and         - https://github.com/fa...

[View in documentation](modeling_vit_hybrid.py_docs.md)

### `with`

Occurrences: 7

Context: ... # you may not use this file except in compliance with the License. # You may obtain a copy of the Licen...

[View in documentation](modeling_vit_hybrid.py_docs.md)

