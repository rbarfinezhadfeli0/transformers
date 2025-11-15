# Keywords: modeling_dinov2_with_registers.py

**File**: `src/transformers/models/dinov2_with_registers/modeling_dinov2_with_registers.py`
**Keywords extracted**: 175

---

## Keyword Index

### `ACT2FN`

Occurrences: 2

Context: ...initialization as init from ...activations import ACT2FN from ...modeling_layers import GradientCheckpoint...

[View in documentation](modeling_dinov2_with_registers.py_docs.md)

### `ALL_ATTENTION_FUNCTIONS`

Occurrences: 2

Context: ...ageClassifierOutput from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import ...

[View in documentation](modeling_dinov2_with_registers.py_docs.md)

### `AutoBackbone`

Occurrences: 2

Context: ... >>> from transformers import AutoImageProcessor, AutoBackbone         >>> import torch         >>> from PIL imp...

[View in documentation](modeling_dinov2_with_registers.py_docs.md)

### `AutoImageProcessor`

Occurrences: 2

Context: ...   ```python         >>> from transformers import AutoImageProcessor, AutoBackbone         >>> import torch         >>...

[View in documentation](modeling_dinov2_with_registers.py_docs.md)

### `BackboneMixin`

Occurrences: 2

Context: ...ng, torch_int from ...utils.backbone_utils import BackboneMixin from ...utils.generic import can_return_tuple, ch...

[View in documentation](modeling_dinov2_with_registers.py_docs.md)

### `BackboneOutput`

Occurrences: 3

Context: ...heckpointingLayer from ...modeling_outputs import BackboneOutput, BaseModelOutput, BaseModelOutputWithPooling, Ima...

[View in documentation](modeling_dinov2_with_registers.py_docs.md)

### `BaseModelOutput`

Occurrences: 5

Context: ...r from ...modeling_outputs import BackboneOutput, BaseModelOutput, BaseModelOutputWithPooling, ImageClassifierOutpu...

[View in documentation](modeling_dinov2_with_registers.py_docs.md)

### `BaseModelOutputWithPooling`

Occurrences: 4

Context: ...g_outputs import BackboneOutput, BaseModelOutput, BaseModelOutputWithPooling, ImageClassifierOutput from ...modeling_utils imp...

[View in documentation](modeling_dinov2_with_registers.py_docs.md)

### `BoolTensor`

Occurrences: 1

Context: ...ing:         r"""         bool_masked_pos (`torch.BoolTensor` of shape `(batch_size, sequence_length)`):      ...

[View in documentation](modeling_dinov2_with_registers.py_docs.md)

### `Callable`

Occurrences: 2

Context: ...mport collections.abc from collections.abc import Callable from typing import Optional, Union  import torch ...

[View in documentation](modeling_dinov2_with_registers.py_docs.md)

### `ConvNets`

Occurrences: 1

Context: ...m - 1)  # work with diff dim tensors, not just 2D ConvNets     random_tensor = keep_prob + torch.rand(shape,...

[View in documentation](modeling_dinov2_with_registers.py_docs.md)

### `Dinov2WithRegistersAttention`

Occurrences: 2

Context: ...dden_states)         return hidden_states   class Dinov2WithRegistersAttention(nn.Module):     def __init__(self, config: Dinov2...

[View in documentation](modeling_dinov2_with_registers.py_docs.md)

### `Dinov2WithRegistersBackbone`

Occurrences: 2

Context: ...meworks like DETR and MaskFormer.     """ ) class Dinov2WithRegistersBackbone(Dinov2WithRegistersPreTrainedModel, BackboneMixin...

[View in documentation](modeling_dinov2_with_registers.py_docs.md)

### `Dinov2WithRegistersConfig`

Occurrences: 10

Context: ... from .configuration_dinov2_with_registers import Dinov2WithRegistersConfig   class Dinov2WithRegistersPatchEmbeddings(nn.Mod...

[View in documentation](modeling_dinov2_with_registers.py_docs.md)

### `Dinov2WithRegistersDropPath`

Occurrences: 2

Context: ...p_prob) * random_tensor     return output   class Dinov2WithRegistersDropPath(nn.Module):     """Drop paths (Stochastic Depth) ...

[View in documentation](modeling_dinov2_with_registers.py_docs.md)

### `Dinov2WithRegistersEmbeddings`

Occurrences: 4

Context: ...transpose(1, 2)         return embeddings   class Dinov2WithRegistersEmbeddings(nn.Module):     """     Construct the CLS token, ...

[View in documentation](modeling_dinov2_with_registers.py_docs.md)

### `Dinov2WithRegistersEncoder`

Occurrences: 3

Context: ...idden_states          return layer_output   class Dinov2WithRegistersEncoder(nn.Module):     def __init__(self, config: Dinov2...

[View in documentation](modeling_dinov2_with_registers.py_docs.md)

### `Dinov2WithRegistersForImageClassification`

Occurrences: 2

Context: ...e [CLS] token) e.g. for ImageNet.     """ ) class Dinov2WithRegistersForImageClassification(Dinov2WithRegistersPreTrainedModel):     def __in...

[View in documentation](modeling_dinov2_with_registers.py_docs.md)

### `Dinov2WithRegistersLayer`

Occurrences: 4

Context: ...    """     The residual connection is defined in Dinov2WithRegistersLayer instead of here (as is the case with other models...

[View in documentation](modeling_dinov2_with_registers.py_docs.md)

### `Dinov2WithRegistersLayerScale`

Occurrences: 4

Context: ...put, hidden_states)         return output   class Dinov2WithRegistersLayerScale(nn.Module):     def __init__(self, config) -> Non...

[View in documentation](modeling_dinov2_with_registers.py_docs.md)

### `Dinov2WithRegistersMLP`

Occurrences: 2

Context: ...str:         return f"p={self.drop_prob}"   class Dinov2WithRegistersMLP(nn.Module):     def __init__(self, config) -> Non...

[View in documentation](modeling_dinov2_with_registers.py_docs.md)

### `Dinov2WithRegistersModel`

Occurrences: 3

Context: ....config.layerscale_value)   @auto_docstring class Dinov2WithRegistersModel(Dinov2WithRegistersPreTrainedModel):     def __in...

[View in documentation](modeling_dinov2_with_registers.py_docs.md)

### `Dinov2WithRegistersPatchEmbeddings`

Occurrences: 4

Context: ...egisters import Dinov2WithRegistersConfig   class Dinov2WithRegistersPatchEmbeddings(nn.Module):     """     This class turns `pixel_v...

[View in documentation](modeling_dinov2_with_registers.py_docs.md)

### `Dinov2WithRegistersPreTrainedModel`

Occurrences: 5

Context: ...ates else None,         )   @auto_docstring class Dinov2WithRegistersPreTrainedModel(PreTrainedModel):     config: Dinov2WithRegisters...

[View in documentation](modeling_dinov2_with_registers.py_docs.md)

### `Dinov2WithRegistersSelfAttention`

Occurrences: 3

Context: ...s()      return attn_output, attn_weights   class Dinov2WithRegistersSelfAttention(nn.Module):     def __init__(self, config: Dinov2...

[View in documentation](modeling_dinov2_with_registers.py_docs.md)

### `Dinov2WithRegistersSelfOutput`

Occurrences: 2

Context: ...    return context_layer, attention_probs   class Dinov2WithRegistersSelfOutput(nn.Module):     """     The residual connection i...

[View in documentation](modeling_dinov2_with_registers.py_docs.md)

### `Dinov2WithRegistersSwiGLUFFN`

Occurrences: 2

Context: ...hidden_state)         return hidden_state   class Dinov2WithRegistersSwiGLUFFN(nn.Module):     def __init__(self, config) -> Non...

[View in documentation](modeling_dinov2_with_registers.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ...ions import ACT2FN from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import BackboneOutput, B...

[View in documentation](modeling_dinov2_with_registers.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2024 Meta Inc. and the HuggingFace Inc. team. All rights reserved. # # # Licensed un...

[View in documentation](modeling_dinov2_with_registers.py_docs.md)

### `Image`

Occurrences: 2

Context: ...     >>> import torch         >>> from PIL import Image         >>> import requests          >>> url = "h...

[View in documentation](modeling_dinov2_with_registers.py_docs.md)

### `ImageClassifierOutput`

Occurrences: 3

Context: ...put, BaseModelOutput, BaseModelOutputWithPooling, ImageClassifierOutput from ...modeling_utils import ALL_ATTENTION_FUNCT...

[View in documentation](modeling_dinov2_with_registers.py_docs.md)

### `ImageNet`

Occurrences: 1

Context: ...nal hidden state     of the [CLS] token) e.g. for ImageNet.     """ ) class Dinov2WithRegistersForImageClass...

[View in documentation](modeling_dinov2_with_registers.py_docs.md)

### `LayerNorm`

Occurrences: 6

Context: ...      super().__init__()          self.norm1 = nn.LayerNorm(config.hidden_size, eps=config.layer_norm_eps)   ...

[View in documentation](modeling_dinov2_with_registers.py_docs.md)

### `LongTensor`

Occurrences: 1

Context: ...sifierOutput:         r"""         labels (`torch.LongTensor` of shape `(batch_size,)`, *optional*):          ...

[View in documentation](modeling_dinov2_with_registers.py_docs.md)

### `MaskFormer`

Occurrences: 1

Context: ...ackbone, to be used with frameworks like DETR and MaskFormer.     """ ) class Dinov2WithRegistersBackbone(Dino...

[View in documentation](modeling_dinov2_with_registers.py_docs.md)

### `ModuleList`

Occurrences: 1

Context: ...     self.config = config         self.layer = nn.ModuleList([Dinov2WithRegistersLayer(config) for _ in range(...

[View in documentation](modeling_dinov2_with_registers.py_docs.md)

### `Optional`

Occurrences: 11

Context: ...ollections.abc import Callable from typing import Optional, Union  import torch from torch import nn  from ....

[View in documentation](modeling_dinov2_with_registers.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ......modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...ut...

[View in documentation](modeling_dinov2_with_registers.py_docs.md)

### `TransformersKwargs`

Occurrences: 3

Context: ...ocessing_utils import Unpack from ...utils import TransformersKwargs, auto_docstring, torch_int from ...utils.backbone...

[View in documentation](modeling_dinov2_with_registers.py_docs.md)

### `Unpack`

Occurrences: 3

Context: ..., PreTrainedModel from ...processing_utils import Unpack from ...utils import TransformersKwargs, auto_doc...

[View in documentation](modeling_dinov2_with_registers.py_docs.md)

### `ValueError`

Occurrences: 4

Context: ..._channels != self.num_channels:             raise ValueError(                 "Make sure that the channel dime...

[View in documentation](modeling_dinov2_with_registers.py_docs.md)

### `__init__`

Occurrences: 28

Context: ...e consumed by a     Transformer.     """      def __init__(self, config):         super().__init__()        ...

[View in documentation](modeling_dinov2_with_registers.py_docs.md)

### `_init_weights`

Occurrences: 1

Context: ...elfAttention,     }      @torch.no_grad()     def _init_weights(self, module: Union[nn.Linear, nn.Conv2d, nn.Laye...

[View in documentation](modeling_dinov2_with_registers.py_docs.md)

### `align_corners`

Occurrences: 1

Context: ...le_factor             mode="bicubic",             align_corners=False,             antialias=True,         ).to(d...

[View in documentation](modeling_dinov2_with_registers.py_docs.md)

### `all_head_size`

Occurrences: 5

Context: ...n_size / config.num_attention_heads)         self.all_head_size = self.num_attention_heads * self.attention_head_...

[View in documentation](modeling_dinov2_with_registers.py_docs.md)

### `all_hidden_states`

Occurrences: 5

Context: ...states: bool = False) -> BaseModelOutput:         all_hidden_states = [hidden_states] if output_hidden_states else No...

[View in documentation](modeling_dinov2_with_registers.py_docs.md)

### `apply_layernorm`

Occurrences: 1

Context: ...self.out_features:                 if self.config.apply_layernorm:                     hidden_state = self.layernor...

[View in documentation](modeling_dinov2_with_registers.py_docs.md)

### `attention_head_size`

Occurrences: 4

Context: ...n_heads = config.num_attention_heads         self.attention_head_size = int(config.hidden_size / config.num_attention_h...

[View in documentation](modeling_dinov2_with_registers.py_docs.md)

### `attention_interface`

Occurrences: 3

Context: ...states).view(*new_shape).transpose(1, 2)          attention_interface: Callable = eager_attention_forward         if se...

[View in documentation](modeling_dinov2_with_registers.py_docs.md)

### `attention_mask`

Occurrences: 5

Context: ...  key: torch.Tensor,     value: torch.Tensor,     attention_mask: Optional[torch.Tensor],     scaling: Optional[fl...

[View in documentation](modeling_dinov2_with_registers.py_docs.md)

### `attention_probs`

Occurrences: 2

Context: ...fig._attn_implementation]          context_layer, attention_probs = attention_interface(             self,         ...

[View in documentation](modeling_dinov2_with_registers.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 1

Context: ...tion_head_size         self.dropout_prob = config.attention_probs_dropout_prob         self.scaling = self.attention_head_size**...

[View in documentation](modeling_dinov2_with_registers.py_docs.md)

### `attn_output`

Occurrences: 4

Context: ...eights, p=dropout, training=module.training)      attn_output = torch.matmul(attn_weights, value)     attn_outp...

[View in documentation](modeling_dinov2_with_registers.py_docs.md)

### `attn_weights`

Occurrences: 9

Context: ...y" and "key" to get the raw attention scores.     attn_weights = torch.matmul(query, key.transpose(2, 3)) * scal...

[View in documentation](modeling_dinov2_with_registers.py_docs.md)

### `auto_docstring`

Occurrences: 8

Context: ...t Unpack from ...utils import TransformersKwargs, auto_docstring, torch_int from ...utils.backbone_utils import Ba...

[View in documentation](modeling_dinov2_with_registers.py_docs.md)

### `backbone_utils`

Occurrences: 1

Context: ...rsKwargs, auto_docstring, torch_int from ...utils.backbone_utils import BackboneMixin from ...utils.generic import...

[View in documentation](modeling_dinov2_with_registers.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...Model):     config: Dinov2WithRegistersConfig     base_model_prefix = "dinov2_with_registers"     main_input_name = "...

[View in documentation](modeling_dinov2_with_registers.py_docs.md)

### `batch_size`

Occurrences: 11

Context: ...""     This class turns `pixel_values` of shape `(batch_size, num_channels, height, width)` into the initial  ...

[View in documentation](modeling_dinov2_with_registers.py_docs.md)

### `bool_masked_pos`

Occurrences: 7

Context: ...    def forward(self, pixel_values: torch.Tensor, bool_masked_pos: Optional[torch.Tensor] = None) -> torch.Tensor: ...

[View in documentation](modeling_dinov2_with_registers.py_docs.md)

### `can_return_tuple`

Occurrences: 2

Context: ...import BackboneMixin from ...utils.generic import can_return_tuple, check_model_inputs from .configuration_dinov2_wi...

[View in documentation](modeling_dinov2_with_registers.py_docs.md)

### `check_model_inputs`

Occurrences: 3

Context: ...in from ...utils.generic import can_return_tuple, check_model_inputs from .configuration_dinov2_with_registers import ...

[View in documentation](modeling_dinov2_with_registers.py_docs.md)

### `class_pos_embed`

Occurrences: 2

Context: ...ass token and patch embeddings separately         class_pos_embed = self.position_embeddings[:, 0]         patch_po...

[View in documentation](modeling_dinov2_with_registers.py_docs.md)

### `cls_token`

Occurrences: 5

Context: ...-> None:         super().__init__()          self.cls_token = nn.Parameter(torch.randn(1, 1, config.hidden_si...

[View in documentation](modeling_dinov2_with_registers.py_docs.md)

### `cls_tokens`

Occurrences: 2

Context: ... [CLS] token to the embedded patch tokens         cls_tokens = self.cls_token.expand(batch_size, -1, -1)      ...

[View in documentation](modeling_dinov2_with_registers.py_docs.md)

### `collections.abc`

Occurrences: 4

Context: ...ions and # limitations under the License.  import collections.abc from collections.abc import Callable from typing ...

[View in documentation](modeling_dinov2_with_registers.py_docs.md)

### `context_layer`

Occurrences: 5

Context: ...CTIONS[self.config._attn_implementation]          context_layer, attention_probs = attention_interface(          ...

[View in documentation](modeling_dinov2_with_registers.py_docs.md)

### `custom_intro`

Occurrences: 2

Context: ...s.hidden_states,         )   @auto_docstring(     custom_intro="""     Dinov2WithRegisters Model transformer wit...

[View in documentation](modeling_dinov2_with_registers.py_docs.md)

### `drop_path`

Occurrences: 5

Context: ...         return hidden_state * self.lambda1   def drop_path(input: torch.Tensor, drop_prob: float = 0.0, trai...

[View in documentation](modeling_dinov2_with_registers.py_docs.md)

### `drop_path_rate`

Occurrences: 2

Context: ... (             Dinov2WithRegistersDropPath(config.drop_path_rate) if config.drop_path_rate > 0.0 else nn.Identity(...

[View in documentation](modeling_dinov2_with_registers.py_docs.md)

### `drop_prob`

Occurrences: 8

Context: ...self.lambda1   def drop_path(input: torch.Tensor, drop_prob: float = 0.0, training: bool = False) -> torch.Te...

[View in documentation](modeling_dinov2_with_registers.py_docs.md)

### `dropout_prob`

Occurrences: 2

Context: ...ion_heads * self.attention_head_size         self.dropout_prob = config.attention_probs_dropout_prob         sel...

[View in documentation](modeling_dinov2_with_registers.py_docs.md)

### `eager_attention_forward`

Occurrences: 2

Context: ...pout(embeddings)          return embeddings   def eager_attention_forward(     module: nn.Module,     query: torch.Tensor, ...

[View in documentation](modeling_dinov2_with_registers.py_docs.md)

### `embedding_output`

Occurrences: 4

Context: ...rror("You have to specify pixel_values")          embedding_output = self.embeddings(pixel_values, bool_masked_pos=b...

[View in documentation](modeling_dinov2_with_registers.py_docs.md)

### `embedding_size`

Occurrences: 1

Context: ...num_attention_heads != 0 and not hasattr(config, "embedding_size"):             raise ValueError(                 ...

[View in documentation](modeling_dinov2_with_registers.py_docs.md)

### `encoder_outputs`

Occurrences: 3

Context: ...values, bool_masked_pos=bool_masked_pos)          encoder_outputs: BaseModelOutput = self.encoder(embedding_output,...

[View in documentation](modeling_dinov2_with_registers.py_docs.md)

### `extra_repr`

Occurrences: 1

Context: ...n_states, self.drop_prob, self.training)      def extra_repr(self) -> str:         return f"p={self.drop_prob}...

[View in documentation](modeling_dinov2_with_registers.py_docs.md)

### `feature_maps`

Occurrences: 7

Context: ...        >>> outputs = model(**inputs)         >>> feature_maps = outputs.feature_maps         >>> list(feature_m...

[View in documentation](modeling_dinov2_with_registers.py_docs.md)

### `forward`

Occurrences: 14

Context: ...rnel_size=patch_size, stride=patch_size)      def forward(self, pixel_values: torch.Tensor) -> torch.Tensor...

[View in documentation](modeling_dinov2_with_registers.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ....raw)          >>> processor = AutoImageProcessor.from_pretrained("facebook/dinov2-with-registers-base")         >>...

[View in documentation](modeling_dinov2_with_registers.py_docs.md)

### `get_input_embeddings`

Occurrences: 2

Context: ...inal processing         self.post_init()      def get_input_embeddings(self) -> Dinov2WithRegistersPatchEmbeddings:     ...

[View in documentation](modeling_dinov2_with_registers.py_docs.md)

### `gradient_checkpointing`

Occurrences: 1

Context: ...in range(config.num_hidden_layers)])         self.gradient_checkpointing = False      def forward(self, hidden_states: tor...

[View in documentation](modeling_dinov2_with_registers.py_docs.md)

### `hidden_act`

Occurrences: 3

Context: ...features, bias=True)         if isinstance(config.hidden_act, str):             self.activation = ACT2FN[confi...

[View in documentation](modeling_dinov2_with_registers.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 2

Context: ...n_size))         self.dropout = nn.Dropout(config.hidden_dropout_prob)         self.patch_size = config.patch_size     ...

[View in documentation](modeling_dinov2_with_registers.py_docs.md)

### `hidden_features`

Occurrences: 8

Context: ...tures = out_features = config.hidden_size         hidden_features = int(config.hidden_size * config.mlp_ratio)     ...

[View in documentation](modeling_dinov2_with_registers.py_docs.md)

### `hidden_size`

Occurrences: 28

Context: ...ch embeddings) of shape `(batch_size, seq_length, hidden_size)` to be consumed by a     Transformer.     """   ...

[View in documentation](modeling_dinov2_with_registers.py_docs.md)

### `hidden_state`

Occurrences: 24

Context: ....ones(config.hidden_size))      def forward(self, hidden_state: torch.Tensor) -> torch.Tensor:         return hi...

[View in documentation](modeling_dinov2_with_registers.py_docs.md)

### `hidden_states`

Occurrences: 39

Context: ...m_channels, height, width)` into the initial     `hidden_states` (patch embeddings) of shape `(batch_size, seq_le...

[View in documentation](modeling_dinov2_with_registers.py_docs.md)

### `hidden_states_norm`

Occurrences: 2

Context: ...tes: torch.Tensor,     ) -> torch.Tensor:         hidden_states_norm = self.norm1(hidden_states)         self_attentio...

[View in documentation](modeling_dinov2_with_registers.py_docs.md)

### `image_size`

Occurrences: 11

Context: ...self, config):         super().__init__()         image_size, patch_size = config.image_size, config.patch_siz...

[View in documentation](modeling_dinov2_with_registers.py_docs.md)

### `in_features`

Occurrences: 4

Context: ...nfig) -> None:         super().__init__()         in_features = out_features = config.hidden_size         hidde...

[View in documentation](modeling_dinov2_with_registers.py_docs.md)

### `initialization`

Occurrences: 1

Context: ...mport torch from torch import nn  from ... import initialization as init from ...activations import ACT2FN from .....

[View in documentation](modeling_dinov2_with_registers.py_docs.md)

### `initializer_range`

Occurrences: 3

Context: ..._normal_(module.weight, mean=0.0, std=self.config.initializer_range)             if module.bias is not None:         ...

[View in documentation](modeling_dinov2_with_registers.py_docs.md)

### `input_modalities`

Occurrences: 1

Context: ...gisters"     main_input_name = "pixel_values"     input_modalities = "image"     supports_gradient_checkpointing = T...

[View in documentation](modeling_dinov2_with_registers.py_docs.md)

### `input_tensor`

Occurrences: 1

Context: ...   def forward(self, hidden_states: torch.Tensor, input_tensor: torch.Tensor) -> torch.Tensor:         hidden_st...

[View in documentation](modeling_dinov2_with_registers.py_docs.md)

### `interpolate_pos_encoding`

Occurrences: 2

Context: ....patch_size         self.config = config      def interpolate_pos_encoding(self, embeddings: torch.Tensor, height: int, widt...

[View in documentation](modeling_dinov2_with_registers.py_docs.md)

### `is_causal`

Occurrences: 3

Context: ...ing = self.attention_head_size**-0.5         self.is_causal = False          self.query = nn.Linear(config.hi...

[View in documentation](modeling_dinov2_with_registers.py_docs.md)

### `is_tracing`

Occurrences: 2

Context: ...ensions (unless tracing)         if not torch.jit.is_tracing() and num_patches == num_positions and height == ...

[View in documentation](modeling_dinov2_with_registers.py_docs.md)

### `keep_prob`

Occurrences: 3

Context: ... == 0.0 or not training:         return input     keep_prob = 1 - drop_prob     shape = (input.shape[0],) + (...

[View in documentation](modeling_dinov2_with_registers.py_docs.md)

### `kernel_size`

Occurrences: 1

Context: ...projection = nn.Conv2d(num_channels, hidden_size, kernel_size=patch_size, stride=patch_size)      def forward(s...

[View in documentation](modeling_dinov2_with_registers.py_docs.md)

### `key_layer`

Occurrences: 2

Context: ...ttention_heads, self.attention_head_size          key_layer = self.key(hidden_states).view(*new_shape).transp...

[View in documentation](modeling_dinov2_with_registers.py_docs.md)

### `last_hidden_state`

Occurrences: 4

Context: ...tes)          return BaseModelOutput(             last_hidden_state=hidden_states,             hidden_states=tuple(al...

[View in documentation](modeling_dinov2_with_registers.py_docs.md)

### `layer_module`

Occurrences: 2

Context: ... if output_hidden_states else None         for i, layer_module in enumerate(self.layer):             hidden_stat...

[View in documentation](modeling_dinov2_with_registers.py_docs.md)

### `layer_norm_eps`

Occurrences: 4

Context: ...rm1 = nn.LayerNorm(config.hidden_size, eps=config.layer_norm_eps)         self.attention = Dinov2WithRegistersAtte...

[View in documentation](modeling_dinov2_with_registers.py_docs.md)

### `layer_output`

Occurrences: 8

Context: ...norm is also applied after self-attention         layer_output = self.norm2(hidden_states)         layer_output ...

[View in documentation](modeling_dinov2_with_registers.py_docs.md)

### `layerscale_value`

Occurrences: 2

Context: ...it__()         self.lambda1 = nn.Parameter(config.layerscale_value * torch.ones(config.hidden_size))      def forwar...

[View in documentation](modeling_dinov2_with_registers.py_docs.md)

### `linear_input`

Occurrences: 2

Context: ..., 1 + self.config.num_register_tokens :]          linear_input = torch.cat([cls_token, patch_tokens.mean(dim=1)]...

[View in documentation](modeling_dinov2_with_registers.py_docs.md)

### `loss_function`

Occurrences: 1

Context: ...   if labels is not None:             loss = self.loss_function(labels, logits, self.config, **kwargs)          r...

[View in documentation](modeling_dinov2_with_registers.py_docs.md)

### `main_input_name`

Occurrences: 1

Context: ...  base_model_prefix = "dinov2_with_registers"     main_input_name = "pixel_values"     input_modalities = "image"  ...

[View in documentation](modeling_dinov2_with_registers.py_docs.md)

### `mask_token`

Occurrences: 3

Context: ...rch.randn(1, 1, config.hidden_size))         self.mask_token = nn.Parameter(torch.zeros(1, config.hidden_size)...

[View in documentation](modeling_dinov2_with_registers.py_docs.md)

### `mlp_ratio`

Occurrences: 2

Context: ...hidden_features = int(config.hidden_size * config.mlp_ratio)         self.fc1 = nn.Linear(in_features, hidden...

[View in documentation](modeling_dinov2_with_registers.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...as init from ...activations import ACT2FN from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modeling_dinov2_with_registers.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import BackboneOutput, BaseModelOutput, BaseModel...

[View in documentation](modeling_dinov2_with_registers.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...lOutputWithPooling, ImageClassifierOutput from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel f...

[View in documentation](modeling_dinov2_with_registers.py_docs.md)

### `new_context_layer_shape`

Occurrences: 2

Context: ...aining else self.dropout_prob,         )          new_context_layer_shape = context_layer.size()[:-2] + (self.all_head_size...

[View in documentation](modeling_dinov2_with_registers.py_docs.md)

### `new_shape`

Occurrences: 4

Context: ...      batch_size = hidden_states.shape[0]         new_shape = batch_size, -1, self.num_attention_heads, self....

[View in documentation](modeling_dinov2_with_registers.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...nov2WithRegistersSelfAttention,     }      @torch.no_grad()     def _init_weights(self, module: Union[nn.Li...

[View in documentation](modeling_dinov2_with_registers.py_docs.md)

### `num_attention_heads`

Occurrences: 7

Context: ...__init__()         if config.hidden_size % config.num_attention_heads != 0 and not hasattr(config, "embedding_size"):  ...

[View in documentation](modeling_dinov2_with_registers.py_docs.md)

### `num_channels`

Occurrences: 11

Context: ...class turns `pixel_values` of shape `(batch_size, num_channels, height, width)` into the initial     `hidden_sta...

[View in documentation](modeling_dinov2_with_registers.py_docs.md)

### `num_features`

Occurrences: 1

Context: ...      super()._init_backbone(config)         self.num_features = [config.hidden_size for _ in range(config.num_h...

[View in documentation](modeling_dinov2_with_registers.py_docs.md)

### `num_hidden_layers`

Occurrences: 2

Context: ...2WithRegistersLayer(config) for _ in range(config.num_hidden_layers)])         self.gradient_checkpointing = False   ...

[View in documentation](modeling_dinov2_with_registers.py_docs.md)

### `num_labels`

Occurrences: 7

Context: ...e:         super().__init__(config)          self.num_labels = config.num_labels         self.dinov2_with_regi...

[View in documentation](modeling_dinov2_with_registers.py_docs.md)

### `num_patches`

Occurrences: 8

Context: ...c.Iterable) else (patch_size, patch_size)         num_patches = (image_size[1] // patch_size[1]) * (image_size[...

[View in documentation](modeling_dinov2_with_registers.py_docs.md)

### `num_positions`

Occurrences: 3

Context: ...    num_patches = embeddings.shape[1] - 1         num_positions = self.position_embeddings.shape[1] - 1          ...

[View in documentation](modeling_dinov2_with_registers.py_docs.md)

### `num_register_tokens`

Occurrences: 5

Context: ...ister_tokens = nn.Parameter(torch.zeros(1, config.num_register_tokens, config.hidden_size))         self.patch_embeddin...

[View in documentation](modeling_dinov2_with_registers.py_docs.md)

### `out_features`

Occurrences: 6

Context: ...         super().__init__()         in_features = out_features = config.hidden_size         hidden_features = in...

[View in documentation](modeling_dinov2_with_registers.py_docs.md)

### `output_hidden_states`

Occurrences: 14

Context: ...   def forward(self, hidden_states: torch.Tensor, output_hidden_states: bool = False) -> BaseModelOutput:         all_hi...

[View in documentation](modeling_dinov2_with_registers.py_docs.md)

### `patch_embeddings`

Occurrences: 6

Context: ...egister_tokens, config.hidden_size))         self.patch_embeddings = Dinov2WithRegistersPatchEmbeddings(config)     ...

[View in documentation](modeling_dinov2_with_registers.py_docs.md)

### `patch_pos_embed`

Occurrences: 13

Context: ...os_embed = self.position_embeddings[:, 0]         patch_pos_embed = self.position_embeddings[:, 1:]         dim = e...

[View in documentation](modeling_dinov2_with_registers.py_docs.md)

### `patch_size`

Occurrences: 21

Context: ...):         super().__init__()         image_size, patch_size = config.image_size, config.patch_size         nu...

[View in documentation](modeling_dinov2_with_registers.py_docs.md)

### `patch_tokens`

Occurrences: 2

Context: ... not be included in patch tokens variable         patch_tokens = sequence_output[:, 1 + self.config.num_register...

[View in documentation](modeling_dinov2_with_registers.py_docs.md)

### `pixel_values`

Occurrences: 17

Context: ...eddings(nn.Module):     """     This class turns `pixel_values` of shape `(batch_size, num_channels, height, wid...

[View in documentation](modeling_dinov2_with_registers.py_docs.md)

### `pooled_output`

Occurrences: 2

Context: ..._output = self.layernorm(sequence_output)         pooled_output = sequence_output[:, 0, :]          return BaseMo...

[View in documentation](modeling_dinov2_with_registers.py_docs.md)

### `pooler_output`

Occurrences: 1

Context: ...   last_hidden_state=sequence_output,             pooler_output=pooled_output,             hidden_states=encoder_...

[View in documentation](modeling_dinov2_with_registers.py_docs.md)

### `position_embeddings`

Occurrences: 6

Context: ... = self.patch_embeddings.num_patches         self.position_embeddings = nn.Parameter(torch.randn(1, num_patches + 1, co...

[View in documentation](modeling_dinov2_with_registers.py_docs.md)

### `post_init`

Occurrences: 3

Context: ...e weights and apply final processing         self.post_init()      def get_input_embeddings(self) -> Dinov2Wi...

[View in documentation](modeling_dinov2_with_registers.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ... ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...utils import TransformersKw...

[View in documentation](modeling_dinov2_with_registers.py_docs.md)

### `qkv_bias`

Occurrences: 3

Context: ...nfig.hidden_size, self.all_head_size, bias=config.qkv_bias)         self.key = nn.Linear(config.hidden_size,...

[View in documentation](modeling_dinov2_with_registers.py_docs.md)

### `query_layer`

Occurrences: 2

Context: ..._states).view(*new_shape).transpose(1, 2)         query_layer = self.query(hidden_states).view(*new_shape).tran...

[View in documentation](modeling_dinov2_with_registers.py_docs.md)

### `random_tensor`

Occurrences: 3

Context: ...k with diff dim tensors, not just 2D ConvNets     random_tensor = keep_prob + torch.rand(shape, dtype=input.dtype...

[View in documentation](modeling_dinov2_with_registers.py_docs.md)

### `register_tokens`

Occurrences: 3

Context: ...(torch.zeros(1, config.hidden_size))         self.register_tokens = nn.Parameter(torch.zeros(1, config.num_register...

[View in documentation](modeling_dinov2_with_registers.py_docs.md)

### `requests`

Occurrences: 2

Context: ...     >>> from PIL import Image         >>> import requests          >>> url = "http://images.cocodataset.org...

[View in documentation](modeling_dinov2_with_registers.py_docs.md)

### `reshape_hidden_states`

Occurrences: 1

Context: ...norm(hidden_state)                 if self.config.reshape_hidden_states:                     hidden_state = hidden_state[...

[View in documentation](modeling_dinov2_with_registers.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...     ... )          >>> inputs = processor(image, return_tensors="pt")          >>> outputs = model(**inputs)     ...

[View in documentation](modeling_dinov2_with_registers.py_docs.md)

### `scale_factor`

Occurrences: 1

Context: ...), torch_int(width)),  # Explicit size instead of scale_factor             mode="bicubic",             align_cor...

[View in documentation](modeling_dinov2_with_registers.py_docs.md)

### `self_attention_output`

Occurrences: 4

Context: ...n_states_norm = self.norm1(hidden_states)         self_attention_output = self.attention(hidden_states_norm)         self...

[View in documentation](modeling_dinov2_with_registers.py_docs.md)

### `self_attn_output`

Occurrences: 2

Context: ...en_states: torch.Tensor) -> torch.Tensor:         self_attn_output, _ = self.attention(hidden_states)         output...

[View in documentation](modeling_dinov2_with_registers.py_docs.md)

### `seq_length`

Occurrences: 1

Context: ...states` (patch embeddings) of shape `(batch_size, seq_length, hidden_size)` to be consumed by a     Transforme...

[View in documentation](modeling_dinov2_with_registers.py_docs.md)

### `sequence_length`

Occurrences: 2

Context: ...ed_pos (`torch.BoolTensor` of shape `(batch_size, sequence_length)`):             Boolean masked positions. Indicat...

[View in documentation](modeling_dinov2_with_registers.py_docs.md)

### `sequence_output`

Occurrences: 8

Context: ...utput_hidden_states=output_hidden_states)         sequence_output = encoder_outputs.last_hidden_state         seque...

[View in documentation](modeling_dinov2_with_registers.py_docs.md)

### `sqrt_num_positions`

Occurrences: 3

Context: ...size          # Reshape for interpolation         sqrt_num_positions = torch_int(num_positions**0.5)         patch_pos...

[View in documentation](modeling_dinov2_with_registers.py_docs.md)

### `stage_names`

Occurrences: 1

Context: ... = []         for stage, hidden_state in zip(self.stage_names, hidden_states):             if stage in self.out...

[View in documentation](modeling_dinov2_with_registers.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ..."pixel_values"     input_modalities = "image"     supports_gradient_checkpointing = True     _no_split_modules = ["Dinov2WithRegist...

[View in documentation](modeling_dinov2_with_registers.py_docs.md)

### `target_dtype`

Occurrences: 4

Context: ...dtype for restoration after interpolation         target_dtype = patch_pos_embed.dtype          # Interpolate at...

[View in documentation](modeling_dinov2_with_registers.py_docs.md)

### `tie_last_hidden_states`

Occurrences: 1

Context: ...eddings.patch_embeddings      @check_model_inputs(tie_last_hidden_states=False)     @auto_docstring     def forward(      ...

[View in documentation](modeling_dinov2_with_registers.py_docs.md)

### `token`

Occurrences: 6

Context: ...eddings(nn.Module):     """     Construct the CLS token, mask token, register tokens, position and patch ...

[View in documentation](modeling_dinov2_with_registers.py_docs.md)

### `torch`

Occurrences: 60

Context: ...llable from typing import Optional, Union  import torch from torch import nn  from ... import initializat...

[View in documentation](modeling_dinov2_with_registers.py_docs.md)

### `torch_int`

Occurrences: 4

Context: ....utils import TransformersKwargs, auto_docstring, torch_int from ...utils.backbone_utils import BackboneMixin...

[View in documentation](modeling_dinov2_with_registers.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...   This file was automatically generated from src/transformers/models/dinov2_with_registers/modular_dinov2_with_...

[View in documentation](modeling_dinov2_with_registers.py_docs.md)

### `trunc_normal_`

Occurrences: 3

Context: ...module, (nn.Linear, nn.Conv2d)):             init.trunc_normal_(module.weight, mean=0.0, std=self.config.initiali...

[View in documentation](modeling_dinov2_with_registers.py_docs.md)

### `turns`

Occurrences: 1

Context: ...atchEmbeddings(nn.Module):     """     This class turns `pixel_values` of shape `(batch_size, num_channel...

[View in documentation](modeling_dinov2_with_registers.py_docs.md)

### `typing`

Occurrences: 1

Context: ...ons.abc from collections.abc import Callable from typing import Optional, Union  import torch from torch i...

[View in documentation](modeling_dinov2_with_registers.py_docs.md)

### `use_swiglu_ffn`

Occurrences: 1

Context: ...ze, eps=config.layer_norm_eps)          if config.use_swiglu_ffn:             self.mlp = Dinov2WithRegistersSwiGLU...

[View in documentation](modeling_dinov2_with_registers.py_docs.md)

### `value_layer`

Occurrences: 2

Context: ..._states).view(*new_shape).transpose(1, 2)         value_layer = self.value(hidden_states).view(*new_shape).tran...

[View in documentation](modeling_dinov2_with_registers.py_docs.md)

### `vision_transformer`

Occurrences: 2

Context: ...ttps://github.com/facebookresearch/dino/blob/main/vision_transformer.py         - https://github.com/facebookresearch/...

[View in documentation](modeling_dinov2_with_registers.py_docs.md)

### `weights_in`

Occurrences: 2

Context: ...den_features * 2 / 3) + 7) // 8 * 8          self.weights_in = nn.Linear(in_features, 2 * hidden_features, bia...

[View in documentation](modeling_dinov2_with_registers.py_docs.md)

### `weights_out`

Occurrences: 2

Context: ...res, 2 * hidden_features, bias=True)         self.weights_out = nn.Linear(hidden_features, out_features, bias=T...

[View in documentation](modeling_dinov2_with_registers.py_docs.md)

