# Keywords: modular_dinov2_with_registers.py

**File**: `src/transformers/models/dinov2_with_registers/modular_dinov2_with_registers.py`
**Keywords extracted**: 111

---

## Keyword Index

### `AutoBackbone`

Occurrences: 2

Context: ... >>> from transformers import AutoImageProcessor, AutoBackbone         >>> import torch         >>> from PIL imp...

[View in documentation](modular_dinov2_with_registers.py_docs.md)

### `AutoImageProcessor`

Occurrences: 2

Context: ...   ```python         >>> from transformers import AutoImageProcessor, AutoBackbone         >>> import torch         >>...

[View in documentation](modular_dinov2_with_registers.py_docs.md)

### `BackboneConfigMixin`

Occurrences: 2

Context: ...ng, torch_int from ...utils.backbone_utils import BackboneConfigMixin, get_aligned_output_features_output_indices   log...

[View in documentation](modular_dinov2_with_registers.py_docs.md)

### `BackboneOutput`

Occurrences: 3

Context: ... PreTrainedConfig from ...modeling_outputs import BackboneOutput, BaseModelOutput, BaseModelOutputWithPooling, Ima...

[View in documentation](modular_dinov2_with_registers.py_docs.md)

### `BaseModelOutput`

Occurrences: 2

Context: ...g from ...modeling_outputs import BackboneOutput, BaseModelOutput, BaseModelOutputWithPooling, ImageClassifierOutpu...

[View in documentation](modular_dinov2_with_registers.py_docs.md)

### `BaseModelOutputWithPooling`

Occurrences: 2

Context: ...g_outputs import BackboneOutput, BaseModelOutput, BaseModelOutputWithPooling, ImageClassifierOutput from ...processing_utils i...

[View in documentation](modular_dinov2_with_registers.py_docs.md)

### `Dinov2WithRegistersBackbone`

Occurrences: 2

Context: ... attentions=outputs.attentions,         )   class Dinov2WithRegistersBackbone(Dinov2Backbone):     def __init__(self, config): ...

[View in documentation](modular_dinov2_with_registers.py_docs.md)

### `Dinov2WithRegistersConfig`

Occurrences: 5

Context: ...s   logger = logging.get_logger(__name__)   class Dinov2WithRegistersConfig(BackboneConfigMixin, PreTrainedConfig):     r""" ...

[View in documentation](modular_dinov2_with_registers.py_docs.md)

### `Dinov2WithRegistersEmbeddings`

Occurrences: 3

Context: ...beddings(Dinov2PatchEmbeddings):     pass   class Dinov2WithRegistersEmbeddings(nn.Module):     """     Construct the CLS token, ...

[View in documentation](modular_dinov2_with_registers.py_docs.md)

### `Dinov2WithRegistersEncoder`

Occurrences: 2

Context: ...ut(embeddings)          return embeddings   class Dinov2WithRegistersEncoder(Dinov2Encoder):     pass   class Dinov2WithRegist...

[View in documentation](modular_dinov2_with_registers.py_docs.md)

### `Dinov2WithRegistersForImageClassification`

Occurrences: 2

Context: ...WithRegistersModel(Dinov2Model):     pass   class Dinov2WithRegistersForImageClassification(Dinov2ForImageClassification):     def forward(  ...

[View in documentation](modular_dinov2_with_registers.py_docs.md)

### `Dinov2WithRegistersModel`

Occurrences: 5

Context: ...iguration class to store the configuration of a [`Dinov2WithRegistersModel`]. It is used to instantiate an     Dinov2WithReg...

[View in documentation](modular_dinov2_with_registers.py_docs.md)

### `Dinov2WithRegistersPatchEmbeddings`

Occurrences: 3

Context: ...ape_hidden_states = reshape_hidden_states   class Dinov2WithRegistersPatchEmbeddings(Dinov2PatchEmbeddings):     pass   class Dinov2Wi...

[View in documentation](modular_dinov2_with_registers.py_docs.md)

### `Dinov2WithRegistersPreTrainedModel`

Occurrences: 2

Context: ...RegistersEncoder(Dinov2Encoder):     pass   class Dinov2WithRegistersPreTrainedModel(Dinov2PreTrainedModel):     @torch.no_grad()     ...

[View in documentation](modular_dinov2_with_registers.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2024 Meta Inc. and the HuggingFace Inc. team. All rights reserved. # # # Licensed un...

[View in documentation](modular_dinov2_with_registers.py_docs.md)

### `Image`

Occurrences: 2

Context: ...     >>> import torch         >>> from PIL import Image         >>> import requests          >>> url = "h...

[View in documentation](modular_dinov2_with_registers.py_docs.md)

### `ImageClassifierOutput`

Occurrences: 3

Context: ...put, BaseModelOutput, BaseModelOutputWithPooling, ImageClassifierOutput from ...processing_utils import Unpack from ...ut...

[View in documentation](modular_dinov2_with_registers.py_docs.md)

### `LayerNorm`

Occurrences: 3

Context: ...ghts(self, module: Union[nn.Linear, nn.Conv2d, nn.LayerNorm]) -> None:         """Initialize the weights"""  ...

[View in documentation](modular_dinov2_with_registers.py_docs.md)

### `LongTensor`

Occurrences: 1

Context: ...sifierOutput:         r"""         labels (`torch.LongTensor` of shape `(batch_size,)`, *optional*):          ...

[View in documentation](modular_dinov2_with_registers.py_docs.md)

### `Optional`

Occurrences: 5

Context: ...imitations under the License.  from typing import Optional, Union  import torch from torch import nn  from ....

[View in documentation](modular_dinov2_with_registers.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ...zation as init from ...configuration_utils import PreTrainedConfig from ...modeling_outputs import BackboneOutput, B...

[View in documentation](modular_dinov2_with_registers.py_docs.md)

### `TransformersKwargs`

Occurrences: 2

Context: ...ocessing_utils import Unpack from ...utils import TransformersKwargs, logging, torch_int from ...utils.backbone_utils ...

[View in documentation](modular_dinov2_with_registers.py_docs.md)

### `Unpack`

Occurrences: 2

Context: ...eClassifierOutput from ...processing_utils import Unpack from ...utils import TransformersKwargs, logging,...

[View in documentation](modular_dinov2_with_registers.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ... patch_pos_embed.shape[-1]:                 raise ValueError("Width or height does not match with the interpol...

[View in documentation](modular_dinov2_with_registers.py_docs.md)

### `__init__`

Occurrences: 6

Context: ...    model_type = "dinov2_with_registers"      def __init__(         self,         hidden_size=768,         n...

[View in documentation](modular_dinov2_with_registers.py_docs.md)

### `_init_weights`

Occurrences: 1

Context: ...ov2PreTrainedModel):     @torch.no_grad()     def _init_weights(self, module: Union[nn.Linear, nn.Conv2d, nn.Laye...

[View in documentation](modular_dinov2_with_registers.py_docs.md)

### `align_corners`

Occurrences: 1

Context: ...le_factor             mode="bicubic",             align_corners=False,             antialias=True,         ).to(d...

[View in documentation](modular_dinov2_with_registers.py_docs.md)

### `apply_layernorm`

Occurrences: 5

Context: ...s defined in the `stage_names` attribute.         apply_layernorm (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](modular_dinov2_with_registers.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 4

Context: ...s in the embeddings, encoder, and pooler.         attention_probs_dropout_prob (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](modular_dinov2_with_registers.py_docs.md)

### `backbone_utils`

Occurrences: 1

Context: ...nsformersKwargs, logging, torch_int from ...utils.backbone_utils import BackboneConfigMixin, get_aligned_output_fe...

[View in documentation](modular_dinov2_with_registers.py_docs.md)

### `batch_size`

Occurrences: 8

Context: ...reshape the feature maps to 4D tensors of shape `(batch_size, hidden_size, height, width)` in             case...

[View in documentation](modular_dinov2_with_registers.py_docs.md)

### `bool_masked_pos`

Occurrences: 3

Context: ...    def forward(self, pixel_values: torch.Tensor, bool_masked_pos: Optional[torch.Tensor] = None) -> torch.Tensor: ...

[View in documentation](modular_dinov2_with_registers.py_docs.md)

### `class_pos_embed`

Occurrences: 2

Context: ...ass token and patch embeddings separately         class_pos_embed = self.position_embeddings[:, 0]         patch_po...

[View in documentation](modular_dinov2_with_registers.py_docs.md)

### `cls_token`

Occurrences: 5

Context: ...-> None:         super().__init__()          self.cls_token = nn.Parameter(torch.randn(1, 1, config.hidden_si...

[View in documentation](modular_dinov2_with_registers.py_docs.md)

### `cls_tokens`

Occurrences: 2

Context: ... [CLS] token to the embedded patch tokens         cls_tokens = self.cls_token.expand(batch_size, -1, -1)      ...

[View in documentation](modular_dinov2_with_registers.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ... ) from ... import initialization as init from ...configuration_utils import PreTrainedConfig from ...modeling_outputs ...

[View in documentation](modular_dinov2_with_registers.py_docs.md)

### `drop_path_rate`

Occurrences: 4

Context: ...    Initial value to use for layer scale.         drop_path_rate (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](modular_dinov2_with_registers.py_docs.md)

### `embedding_output`

Occurrences: 2

Context: ...tates = self.config.output_hidden_states          embedding_output = self.embeddings(pixel_values)         output: B...

[View in documentation](modular_dinov2_with_registers.py_docs.md)

### `feature_maps`

Occurrences: 7

Context: ...        >>> outputs = model(**inputs)         >>> feature_maps = outputs.feature_maps         >>> list(feature_m...

[View in documentation](modular_dinov2_with_registers.py_docs.md)

### `forward`

Occurrences: 3

Context: ...d.unsqueeze(0), patch_pos_embed), dim=1)      def forward(self, pixel_values: torch.Tensor, bool_masked_pos...

[View in documentation](modular_dinov2_with_registers.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ....raw)          >>> processor = AutoImageProcessor.from_pretrained("facebook/dinov2-with-registers-base")         >>...

[View in documentation](modular_dinov2_with_registers.py_docs.md)

### `gelu_new`

Occurrences: 1

Context: ...g, `"gelu"`,             `"relu"`, `"selu"` and `"gelu_new"` are supported.         hidden_dropout_prob (`fl...

[View in documentation](modular_dinov2_with_registers.py_docs.md)

### `get_aligned_output_features_output_indices`

Occurrences: 2

Context: ....utils.backbone_utils import BackboneConfigMixin, get_aligned_output_features_output_indices   logger = logging.get_logger(__name__)   class D...

[View in documentation](modular_dinov2_with_registers.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ...inal processing         self.post_init()      def get_input_embeddings(self) -> Dinov2WithRegistersPatchEmbeddings:     ...

[View in documentation](modular_dinov2_with_registers.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...output_features_output_indices   logger = logging.get_logger(__name__)   class Dinov2WithRegistersConfig(Backb...

[View in documentation](modular_dinov2_with_registers.py_docs.md)

### `hidden_act`

Occurrences: 4

Context: ...f the MLPs relative to the `hidden_size`.         hidden_act (`str` or `function`, *optional*, defaults to `"g...

[View in documentation](modular_dinov2_with_registers.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 5

Context: ... `"selu"` and `"gelu_new"` are supported.         hidden_dropout_prob (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](modular_dinov2_with_registers.py_docs.md)

### `hidden_size`

Occurrences: 14

Context: ...Config`] for more information.      Args:         hidden_size (`int`, *optional*, defaults to 768):            ...

[View in documentation](modular_dinov2_with_registers.py_docs.md)

### `hidden_state`

Occurrences: 10

Context: ...tes          feature_maps = []         for stage, hidden_state in zip(self.stage_names, hidden_states):         ...

[View in documentation](modular_dinov2_with_registers.py_docs.md)

### `hidden_states`

Occurrences: 7

Context: ...loss=loss,             logits=logits,             hidden_states=outputs.hidden_states,             attentions=out...

[View in documentation](modular_dinov2_with_registers.py_docs.md)

### `image_size`

Occurrences: 4

Context: ...n used by the layer normalization layers.         image_size (`int`, *optional*, defaults to 224):            ...

[View in documentation](modular_dinov2_with_registers.py_docs.md)

### `initialization`

Occurrences: 1

Context: ...ngs,     Dinov2PreTrainedModel, ) from ... import initialization as init from ...configuration_utils import PreTra...

[View in documentation](modular_dinov2_with_registers.py_docs.md)

### `initializer_range`

Occurrences: 7

Context: ...ut ratio for the attention probabilities.         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](modular_dinov2_with_registers.py_docs.md)

### `interpolate_pos_encoding`

Occurrences: 2

Context: ....patch_size         self.config = config      def interpolate_pos_encoding(self, embeddings: torch.Tensor, height: int, widt...

[View in documentation](modular_dinov2_with_registers.py_docs.md)

### `is_tracing`

Occurrences: 2

Context: ...ensions (unless tracing)         if not torch.jit.is_tracing() and num_patches == num_positions and height == ...

[View in documentation](modular_dinov2_with_registers.py_docs.md)

### `last_hidden_state`

Occurrences: 1

Context: ...lues, **kwargs)         sequence_output = outputs.last_hidden_state  # batch_size, sequence_length, hidden_size      ...

[View in documentation](modular_dinov2_with_registers.py_docs.md)

### `layer_norm_eps`

Occurrences: 5

Context: ...zer for initializing all weight matrices.         layer_norm_eps (`float`, *optional*, defaults to 1e-06):        ...

[View in documentation](modular_dinov2_with_registers.py_docs.md)

### `layerscale_value`

Occurrences: 5

Context: ...d a bias to the queries, keys and values.         layerscale_value (`float`, *optional*, defaults to 1.0):          ...

[View in documentation](modular_dinov2_with_registers.py_docs.md)

### `linear_input`

Occurrences: 2

Context: ..., 1 + self.config.num_register_tokens :]          linear_input = torch.cat([cls_token, patch_tokens.mean(dim=1)]...

[View in documentation](modular_dinov2_with_registers.py_docs.md)

### `loss_function`

Occurrences: 1

Context: ...   if labels is not None:             loss = self.loss_function(labels, logits, self.config, **kwargs)          r...

[View in documentation](modular_dinov2_with_registers.py_docs.md)

### `mask_token`

Occurrences: 3

Context: ...rch.randn(1, 1, config.hidden_size))         self.mask_token = nn.Parameter(torch.zeros(1, config.hidden_size)...

[View in documentation](modular_dinov2_with_registers.py_docs.md)

### `mlp_ratio`

Occurrences: 4

Context: ...tention layer in the Transformer encoder.         mlp_ratio (`int`, *optional*, defaults to 4):             R...

[View in documentation](modular_dinov2_with_registers.py_docs.md)

### `model_type`

Occurrences: 1

Context: ... >>> configuration = model.config     ```"""      model_type = "dinov2_with_registers"      def __init__(     ...

[View in documentation](modular_dinov2_with_registers.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ...nfiguration_utils import PreTrainedConfig from ...modeling_outputs import BackboneOutput, BaseModelOutput, BaseModel...

[View in documentation](modular_dinov2_with_registers.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...reTrainedModel(Dinov2PreTrainedModel):     @torch.no_grad()     def _init_weights(self, module: Union[nn.Li...

[View in documentation](modular_dinov2_with_registers.py_docs.md)

### `num_attention_heads`

Occurrences: 4

Context: ...hidden layers in the Transformer encoder.         num_attention_heads (`int`, *optional*, defaults to 12):             ...

[View in documentation](modular_dinov2_with_registers.py_docs.md)

### `num_channels`

Occurrences: 4

Context: ...     The size (resolution) of each patch.         num_channels (`int`, *optional*, defaults to 3):             T...

[View in documentation](modular_dinov2_with_registers.py_docs.md)

### `num_features`

Occurrences: 1

Context: ..._tokens = config.num_register_tokens         self.num_features = [config.hidden_size for _ in range(config.num_h...

[View in documentation](modular_dinov2_with_registers.py_docs.md)

### `num_hidden_layers`

Occurrences: 6

Context: ... the encoder layers and the pooler layer.         num_hidden_layers (`int`, *optional*, defaults to 12):             ...

[View in documentation](modular_dinov2_with_registers.py_docs.md)

### `num_labels`

Occurrences: 3

Context: ...Indices should be in `[0, ...,             config.num_labels - 1]`. If `config.num_labels == 1` a regression l...

[View in documentation](modular_dinov2_with_registers.py_docs.md)

### `num_patches`

Occurrences: 5

Context: ...inov2WithRegistersPatchEmbeddings(config)         num_patches = self.patch_embeddings.num_patches         self....

[View in documentation](modular_dinov2_with_registers.py_docs.md)

### `num_positions`

Occurrences: 3

Context: ...    num_patches = embeddings.shape[1] - 1         num_positions = self.position_embeddings.shape[1] - 1          ...

[View in documentation](modular_dinov2_with_registers.py_docs.md)

### `num_register_tokens`

Occurrences: 9

Context: ...se the SwiGLU feedforward neural network.         num_register_tokens (`int`, *optional*, defaults to 4):             N...

[View in documentation](modular_dinov2_with_registers.py_docs.md)

### `out_features`

Occurrences: 8

Context: ...        Number of register tokens to use.         out_features (`list[str]`, *optional*):             If used as...

[View in documentation](modular_dinov2_with_registers.py_docs.md)

### `out_indices`

Occurrences: 6

Context: ... on how many stages the model has). If unset and `out_indices` is set, will default to the             correspo...

[View in documentation](modular_dinov2_with_registers.py_docs.md)

### `output_hidden_states`

Occurrences: 6

Context: ...self,         pixel_values: torch.Tensor,         output_hidden_states: Optional[bool] = None,         **kwargs,     ) -...

[View in documentation](modular_dinov2_with_registers.py_docs.md)

### `patch_embeddings`

Occurrences: 5

Context: ...egister_tokens, config.hidden_size))         self.patch_embeddings = Dinov2WithRegistersPatchEmbeddings(config)     ...

[View in documentation](modular_dinov2_with_registers.py_docs.md)

### `patch_pos_embed`

Occurrences: 13

Context: ...os_embed = self.position_embeddings[:, 0]         patch_pos_embed = self.position_embeddings[:, 1:]         dim = e...

[View in documentation](modular_dinov2_with_registers.py_docs.md)

### `patch_size`

Occurrences: 12

Context: ...     The size (resolution) of each image.         patch_size (`int`, *optional*, defaults to 16):             ...

[View in documentation](modular_dinov2_with_registers.py_docs.md)

### `patch_tokens`

Occurrences: 2

Context: ... not be included in patch tokens variable         patch_tokens = sequence_output[:, 1 + self.config.num_register...

[View in documentation](modular_dinov2_with_registers.py_docs.md)

### `pixel_values`

Occurrences: 8

Context: ..., patch_pos_embed), dim=1)      def forward(self, pixel_values: torch.Tensor, bool_masked_pos: Optional[torch.Te...

[View in documentation](modular_dinov2_with_registers.py_docs.md)

### `position_embeddings`

Occurrences: 6

Context: ... = self.patch_embeddings.num_patches         self.position_embeddings = nn.Parameter(torch.randn(1, num_patches + 1, co...

[View in documentation](modular_dinov2_with_registers.py_docs.md)

### `post_init`

Occurrences: 1

Context: ...e weights and apply final processing         self.post_init()      def get_input_embeddings(self) -> Dinov2Wi...

[View in documentation](modular_dinov2_with_registers.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...lOutputWithPooling, ImageClassifierOutput from ...processing_utils import Unpack from ...utils import TransformersKw...

[View in documentation](modular_dinov2_with_registers.py_docs.md)

### `qkv_bias`

Occurrences: 4

Context: ...            The number of input channels.         qkv_bias (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](modular_dinov2_with_registers.py_docs.md)

### `register_tokens`

Occurrences: 3

Context: ...(torch.zeros(1, config.hidden_size))         self.register_tokens = nn.Parameter(torch.zeros(1, config.num_register...

[View in documentation](modular_dinov2_with_registers.py_docs.md)

### `requests`

Occurrences: 2

Context: ...     >>> from PIL import Image         >>> import requests          >>> url = "http://images.cocodataset.org...

[View in documentation](modular_dinov2_with_registers.py_docs.md)

### `reshape_hidden_states`

Occurrences: 5

Context: ...ps in case the model is used as backbone.         reshape_hidden_states (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](modular_dinov2_with_registers.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...     ... )          >>> inputs = processor(image, return_tensors="pt")          >>> outputs = model(**inputs)     ...

[View in documentation](modular_dinov2_with_registers.py_docs.md)

### `scale_factor`

Occurrences: 1

Context: ...), torch_int(width)),  # Explicit size instead of scale_factor             mode="bicubic",             align_cor...

[View in documentation](modular_dinov2_with_registers.py_docs.md)

### `seq_len`

Occurrences: 1

Context: ... be 3D tensors of shape `(batch_size,             seq_len, hidden_size)`.      Example:      ```python     ...

[View in documentation](modular_dinov2_with_registers.py_docs.md)

### `sequence_length`

Occurrences: 1

Context: ...output = outputs.last_hidden_state  # batch_size, sequence_length, hidden_size          cls_token = sequence_output...

[View in documentation](modular_dinov2_with_registers.py_docs.md)

### `sequence_output`

Occurrences: 3

Context: ...v2_with_registers(pixel_values, **kwargs)         sequence_output = outputs.last_hidden_state  # batch_size, sequen...

[View in documentation](modular_dinov2_with_registers.py_docs.md)

### `sqrt_num_positions`

Occurrences: 3

Context: ...size          # Reshape for interpolation         sqrt_num_positions = torch_int(num_positions**0.5)         patch_pos...

[View in documentation](modular_dinov2_with_registers.py_docs.md)

### `stage_names`

Occurrences: 6

Context: ... in the             same order as defined in the `stage_names` attribute.         out_indices (`list[int]`, *op...

[View in documentation](modular_dinov2_with_registers.py_docs.md)

### `target_dtype`

Occurrences: 4

Context: ...dtype for restoration after interpolation         target_dtype = patch_pos_embed.dtype          # Interpolate at...

[View in documentation](modular_dinov2_with_registers.py_docs.md)

### `token`

Occurrences: 5

Context: ...eddings(nn.Module):     """     Construct the CLS token, mask token, register tokens, position and patch ...

[View in documentation](modular_dinov2_with_registers.py_docs.md)

### `torch`

Occurrences: 26

Context: ...ense.  from typing import Optional, Union  import torch from torch import nn  from ....transformers.model...

[View in documentation](modular_dinov2_with_registers.py_docs.md)

### `torch_int`

Occurrences: 4

Context: ...from ...utils import TransformersKwargs, logging, torch_int from ...utils.backbone_utils import BackboneConfi...

[View in documentation](modular_dinov2_with_registers.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...nion  import torch from torch import nn  from ....transformers.models.dinov2.modeling_dinov2 import (     Dinov2...

[View in documentation](modular_dinov2_with_registers.py_docs.md)

### `trunc_normal_`

Occurrences: 3

Context: ...module, (nn.Linear, nn.Conv2d)):             init.trunc_normal_(module.weight, mean=0.0, std=self.config.initiali...

[View in documentation](modular_dinov2_with_registers.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         lay...

[View in documentation](modular_dinov2_with_registers.py_docs.md)

### `typing`

Occurrences: 1

Context: ...ssions and # limitations under the License.  from typing import Optional, Union  import torch from torch i...

[View in documentation](modular_dinov2_with_registers.py_docs.md)

### `use_swiglu_ffn`

Occurrences: 4

Context: ...ied in the main path of residual layers).         use_swiglu_ffn (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](modular_dinov2_with_registers.py_docs.md)

### `vision_transformer`

Occurrences: 2

Context: ...ttps://github.com/facebookresearch/dino/blob/main/vision_transformer.py         - https://github.com/facebookresearch/...

[View in documentation](modular_dinov2_with_registers.py_docs.md)

