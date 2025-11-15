# Keywords: modular_mm_grounding_dino.py

**File**: `src/transformers/models/mm_grounding_dino/modular_mm_grounding_dino.py`
**Keywords extracted**: 140

---

## Keyword Index

### `AutoBackbone`

Occurrences: 1

Context: ...*):             Keyword arguments to be passed to AutoBackbone when loading from a checkpoint             e.g. `...

[View in documentation](modular_mm_grounding_dino.py_docs.md)

### `AutoConfig`

Occurrences: 4

Context: ...nfig_arguments from ..auto import CONFIG_MAPPING, AutoConfig from ..auto.modeling_auto import AutoModel from ....

[View in documentation](modular_mm_grounding_dino.py_docs.md)

### `AutoModel`

Occurrences: 2

Context: ...PING, AutoConfig from ..auto.modeling_auto import AutoModel from ..grounding_dino.modeling_grounding_dino imp...

[View in documentation](modular_mm_grounding_dino.py_docs.md)

### `BertConfig`

Occurrences: 2

Context: ...nion[AutoConfig, dict]`, *optional*, defaults to `BertConfig`):             The config object or dictionary of...

[View in documentation](modular_mm_grounding_dino.py_docs.md)

### `BoolTensor`

Occurrences: 1

Context: ...torch.FloatTensor,         text_token_mask: torch.BoolTensor,     ) -> torch.FloatTensor:         res = vision...

[View in documentation](modular_mm_grounding_dino.py_docs.md)

### `CONFIG_MAPPING`

Occurrences: 5

Context: ...rify_backbone_config_arguments from ..auto import CONFIG_MAPPING, AutoConfig from ..auto.modeling_auto import Auto...

[View in documentation](modular_mm_grounding_dino.py_docs.md)

### `FloatTensor`

Occurrences: 3

Context: ...         self,         vision_hidden_state: torch.FloatTensor,         text_hidden_state: torch.FloatTensor,   ...

[View in documentation](modular_mm_grounding_dino.py_docs.md)

### `GroundingDinoContrastiveEmbedding`

Occurrences: 2

Context: ...ounding_dino.modeling_grounding_dino import (     GroundingDinoContrastiveEmbedding,     GroundingDinoConvEncoder,     GroundingDinoC...

[View in documentation](modular_mm_grounding_dino.py_docs.md)

### `GroundingDinoConvEncoder`

Occurrences: 2

Context: ...port (     GroundingDinoContrastiveEmbedding,     GroundingDinoConvEncoder,     GroundingDinoConvModel,     GroundingDinoDec...

[View in documentation](modular_mm_grounding_dino.py_docs.md)

### `GroundingDinoConvModel`

Occurrences: 2

Context: ...stiveEmbedding,     GroundingDinoConvEncoder,     GroundingDinoConvModel,     GroundingDinoDecoder,     GroundingDinoEncod...

[View in documentation](modular_mm_grounding_dino.py_docs.md)

### `GroundingDinoDecoder`

Occurrences: 2

Context: ...gDinoConvEncoder,     GroundingDinoConvModel,     GroundingDinoDecoder,     GroundingDinoEncoder,     GroundingDinoForOb...

[View in documentation](modular_mm_grounding_dino.py_docs.md)

### `GroundingDinoEncoder`

Occurrences: 2

Context: ...ndingDinoConvModel,     GroundingDinoDecoder,     GroundingDinoEncoder,     GroundingDinoForObjectDetection,     Groundi...

[View in documentation](modular_mm_grounding_dino.py_docs.md)

### `GroundingDinoForObjectDetection`

Occurrences: 2

Context: ...oundingDinoDecoder,     GroundingDinoEncoder,     GroundingDinoForObjectDetection,     GroundingDinoMLPPredictionHead,     Groundin...

[View in documentation](modular_mm_grounding_dino.py_docs.md)

### `GroundingDinoModel`

Occurrences: 2

Context: ...etection,     GroundingDinoMLPPredictionHead,     GroundingDinoModel,     GroundingDinoPreTrainedModel,     build_posi...

[View in documentation](modular_mm_grounding_dino.py_docs.md)

### `GroundingDinoPreTrainedModel`

Occurrences: 2

Context: ...inoMLPPredictionHead,     GroundingDinoModel,     GroundingDinoPreTrainedModel,     build_position_encoding, )   logger = loggin...

[View in documentation](modular_mm_grounding_dino.py_docs.md)

### `GroupNorm`

Occurrences: 2

Context: ...g.d_model, kernel_size=1),                     nn.GroupNorm(32, config.d_model),                 )           ...

[View in documentation](modular_mm_grounding_dino.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](modular_mm_grounding_dino.py_docs.md)

### `LayerNorm`

Occurrences: 1

Context: ...config.d_model)         self.enc_output_norm = nn.LayerNorm(config.d_model, config.layer_norm_eps)         se...

[View in documentation](modular_mm_grounding_dino.py_docs.md)

### `MMGroundingDinoConfig`

Occurrences: 6

Context: ...)   logger = logging.get_logger(__name__)   class MMGroundingDinoConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](modular_mm_grounding_dino.py_docs.md)

### `MMGroundingDinoContrastiveEmbedding`

Occurrences: 4

Context: ...)         self.tie_encoder_decoder = True   class MMGroundingDinoContrastiveEmbedding(GroundingDinoContrastiveEmbedding):     def __ini...

[View in documentation](modular_mm_grounding_dino.py_docs.md)

### `MMGroundingDinoConvEncoder`

Occurrences: 2

Context: ...odule.bias, -math.log((1 - 0.01) / 0.01))   class MMGroundingDinoConvEncoder(GroundingDinoConvEncoder):     pass   class MMGro...

[View in documentation](modular_mm_grounding_dino.py_docs.md)

### `MMGroundingDinoConvModel`

Occurrences: 2

Context: ...coder(GroundingDinoConvEncoder):     pass   class MMGroundingDinoConvModel(GroundingDinoConvModel):     pass   class MMGroun...

[View in documentation](modular_mm_grounding_dino.py_docs.md)

### `MMGroundingDinoDecoder`

Occurrences: 2

Context: ...noEncoder(GroundingDinoEncoder):     pass   class MMGroundingDinoDecoder(GroundingDinoDecoder):     pass   class MMGroundi...

[View in documentation](modular_mm_grounding_dino.py_docs.md)

### `MMGroundingDinoEncoder`

Occurrences: 2

Context: ...nvModel(GroundingDinoConvModel):     pass   class MMGroundingDinoEncoder(GroundingDinoEncoder):     pass   class MMGroundi...

[View in documentation](modular_mm_grounding_dino.py_docs.md)

### `MMGroundingDinoForObjectDetection`

Occurrences: 2

Context: ...GroundingDinoMLPPredictionHead):     pass   class MMGroundingDinoForObjectDetection(GroundingDinoForObjectDetection, MMGroundingDinoP...

[View in documentation](modular_mm_grounding_dino.py_docs.md)

### `MMGroundingDinoMLPPredictionHead`

Occurrences: 3

Context: ...orm_eps)         self.encoder_output_bbox_embed = MMGroundingDinoMLPPredictionHead(             input_dim=config.d_model, hidden_dim...

[View in documentation](modular_mm_grounding_dino.py_docs.md)

### `MMGroundingDinoModel`

Occurrences: 7

Context: ...iguration class to store the configuration of a [`MMGroundingDinoModel`]. It is used to instantiate a     MM Grounding D...

[View in documentation](modular_mm_grounding_dino.py_docs.md)

### `MMGroundingDinoPreTrainedModel`

Occurrences: 6

Context: ....shape[-1]] = res          return new_res   class MMGroundingDinoPreTrainedModel(GroundingDinoPreTrainedModel):     @torch.no_grad...

[View in documentation](modular_mm_grounding_dino.py_docs.md)

### `ModuleList`

Occurrences: 3

Context: ...onfig.d_model         self.input_proj_vision = nn.ModuleList(input_proj_list)          # Create text backbone ...

[View in documentation](modular_mm_grounding_dino.py_docs.md)

### `PreTrainedConfig`

Occurrences: 5

Context: ...zation as init from ...configuration_utils import PreTrainedConfig from ...utils import logging from ...utils.backbo...

[View in documentation](modular_mm_grounding_dino.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...s custom             kernels are not supported by PyTorch ONNX export.         max_text_len (`int`, *option...

[View in documentation](modular_mm_grounding_dino.py_docs.md)

### `ResNetConfig`

Occurrences: 1

Context: ...rainedConfig` or `dict`, *optional*, defaults to `ResNetConfig()`):             The configuration of the backbon...

[View in documentation](modular_mm_grounding_dino.py_docs.md)

### `__init__`

Occurrences: 8

Context: ...heads": "encoder_attention_heads",     }      def __init__(         self,         backbone_config=None,     ...

[View in documentation](modular_mm_grounding_dino.py_docs.md)

### `_init_weights`

Occurrences: 2

Context: ...inoPreTrainedModel):     @torch.no_grad()     def _init_weights(self, module):         super()._init_weights(modu...

[View in documentation](modular_mm_grounding_dino.py_docs.md)

### `activation_dropout`

Occurrences: 4

Context: ...ut ratio for the attention probabilities.         activation_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](modular_mm_grounding_dino.py_docs.md)

### `activation_function`

Occurrences: 4

Context: ...del is used as an encoder/decoder or not.         activation_function (`str` or `function`, *optional*, defaults to `"r...

[View in documentation](modular_mm_grounding_dino.py_docs.md)

### `add_pooling_layer`

Occurrences: 1

Context: ...kbone = AutoModel.from_config(config.text_config, add_pooling_layer=False)         self.text_projection = nn.Linear(c...

[View in documentation](modular_mm_grounding_dino.py_docs.md)

### `attention_dropout`

Occurrences: 4

Context: ...s in the embeddings, encoder, and pooler.         attention_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](modular_mm_grounding_dino.py_docs.md)

### `attribute_map`

Occurrences: 1

Context: ...nfig": AutoConfig, "text_config": AutoConfig}     attribute_map = {         "hidden_size": "d_model",         "nu...

[View in documentation](modular_mm_grounding_dino.py_docs.md)

### `auxiliary_loss`

Occurrences: 4

Context: ...vations inside the fully connected layer.         auxiliary_loss (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](modular_mm_grounding_dino.py_docs.md)

### `backbone_config`

Occurrences: 16

Context: ...Config`] for more information.      Args:         backbone_config (`PreTrainedConfig` or `dict`, *optional*, defaul...

[View in documentation](modular_mm_grounding_dino.py_docs.md)

### `backbone_kwargs`

Occurrences: 6

Context: ...rom the transformers             library.         backbone_kwargs (`dict`, *optional*):             Keyword argumen...

[View in documentation](modular_mm_grounding_dino.py_docs.md)

### `backbone_model_type`

Occurrences: 2

Context: ...if isinstance(backbone_config, dict):             backbone_model_type = backbone_config.pop("model_type")             c...

[View in documentation](modular_mm_grounding_dino.py_docs.md)

### `backbone_utils`

Occurrences: 1

Context: ...Config from ...utils import logging from ...utils.backbone_utils import verify_backbone_config_arguments from ..au...

[View in documentation](modular_mm_grounding_dino.py_docs.md)

### `bbox_cost`

Occurrences: 4

Context: ...ion error in the Hungarian matching cost.         bbox_cost (`float`, *optional*, defaults to 5.0):          ...

[View in documentation](modular_mm_grounding_dino.py_docs.md)

### `bbox_embed`

Occurrences: 7

Context: ...ainedModel):     _tied_weights_keys = {         r"bbox_embed.(?![0])\d+": r"bbox_embed.0",         r"class_emb...

[View in documentation](modular_mm_grounding_dino.py_docs.md)

### `bbox_loss_coefficient`

Occurrences: 4

Context: ...nding box in the Hungarian matching cost.         bbox_loss_coefficient (`float`, *optional*, defaults to 5.0):          ...

[View in documentation](modular_mm_grounding_dino.py_docs.md)

### `build_position_encoding`

Occurrences: 2

Context: ...gDinoModel,     GroundingDinoPreTrainedModel,     build_position_encoding, )   logger = logging.get_logger(__name__)   clas...

[View in documentation](modular_mm_grounding_dino.py_docs.md)

### `class_cost`

Occurrences: 4

Context: ...er for iterative bounding box refinement.         class_cost (`float`, *optional*, defaults to 1.0):          ...

[View in documentation](modular_mm_grounding_dino.py_docs.md)

### `class_embed`

Occurrences: 7

Context: ...box_embed.(?![0])\d+": r"bbox_embed.0",         r"class_embed.(?![0])\d+": r"^class_embed.0",         "model.de...

[View in documentation](modular_mm_grounding_dino.py_docs.md)

### `config_class`

Occurrences: 2

Context: ...e = backbone_config.pop("model_type")             config_class = CONFIG_MAPPING[backbone_model_type]            ...

[View in documentation](modular_mm_grounding_dino.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...n  from ... import initialization as init from ...configuration_utils import PreTrainedConfig from ...utils import logg...

[View in documentation](modular_mm_grounding_dino.py_docs.md)

### `d_model`

Occurrences: 20

Context: ... `"silu"` and `"gelu_new"` are supported.         d_model (`int`, *optional*, defaults to 256):            ...

[View in documentation](modular_mm_grounding_dino.py_docs.md)

### `decoder_attention_heads`

Occurrences: 4

Context: ...ten named feed-forward) layer in decoder.         decoder_attention_heads (`int`, *optional*, defaults to 8):             N...

[View in documentation](modular_mm_grounding_dino.py_docs.md)

### `decoder_ffn_dim`

Occurrences: 4

Context: ...6):             Number of decoder layers.         decoder_ffn_dim (`int`, *optional*, defaults to 2048):           ...

[View in documentation](modular_mm_grounding_dino.py_docs.md)

### `decoder_layers`

Occurrences: 6

Context: ...tention layer in the Transformer encoder.         decoder_layers (`int`, *optional*, defaults to 6):             N...

[View in documentation](modular_mm_grounding_dino.py_docs.md)

### `decoder_n_points`

Occurrences: 4

Context: ...l for each attention head in the encoder.         decoder_n_points (`int`, *optional*, defaults to 4):             T...

[View in documentation](modular_mm_grounding_dino.py_docs.md)

### `disable_custom_kernels`

Occurrences: 4

Context: ...       Alpha parameter in the focal loss.         disable_custom_kernels (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](modular_mm_grounding_dino.py_docs.md)

### `embed`

Occurrences: 1

Context: ...l.decoder.class_embed = self.class_embed  # class embed has no weights so nothing to tie         self.mod...

[View in documentation](modular_mm_grounding_dino.py_docs.md)

### `embed_dim`

Occurrences: 1

Context: ...,                 image_size=224,                 embed_dim=96,                 depths=[2, 2, 6, 2],         ...

[View in documentation](modular_mm_grounding_dino.py_docs.md)

### `embedding_init_target`

Occurrences: 5

Context: ... The dropout ratio for the fusion module.         embedding_init_target (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](modular_mm_grounding_dino.py_docs.md)

### `enc_output`

Occurrences: 1

Context: ...um_feature_levels, config.d_model))          self.enc_output = nn.Linear(config.d_model, config.d_model)      ...

[View in documentation](modular_mm_grounding_dino.py_docs.md)

### `enc_output_norm`

Occurrences: 1

Context: ...near(config.d_model, config.d_model)         self.enc_output_norm = nn.LayerNorm(config.d_model, config.layer_norm_...

[View in documentation](modular_mm_grounding_dino.py_docs.md)

### `encoder_attention_heads`

Occurrences: 5

Context: ...ten named feed-forward) layer in decoder.         encoder_attention_heads (`int`, *optional*, defaults to 8):             N...

[View in documentation](modular_mm_grounding_dino.py_docs.md)

### `encoder_ffn_dim`

Occurrences: 4

Context: ...6):             Number of encoder layers.         encoder_ffn_dim (`int`, *optional*, defaults to 2048):           ...

[View in documentation](modular_mm_grounding_dino.py_docs.md)

### `encoder_layers`

Occurrences: 4

Context: ...DinoModel`] can detect in a single image.         encoder_layers (`int`, *optional*, defaults to 6):             N...

[View in documentation](modular_mm_grounding_dino.py_docs.md)

### `encoder_n_points`

Occurrences: 4

Context: ...      The number of input feature levels.         encoder_n_points (`int`, *optional*, defaults to 4):             T...

[View in documentation](modular_mm_grounding_dino.py_docs.md)

### `encoder_output_bbox_embed`

Occurrences: 1

Context: ...nfig.d_model, config.layer_norm_eps)         self.encoder_output_bbox_embed = MMGroundingDinoMLPPredictionHead(             i...

[View in documentation](modular_mm_grounding_dino.py_docs.md)

### `encoder_output_class_embed`

Occurrences: 1

Context: ...output_dim=4, num_layers=3         )         self.encoder_output_class_embed = MMGroundingDinoContrastiveEmbedding(config)    ...

[View in documentation](modular_mm_grounding_dino.py_docs.md)

### `focal_alpha`

Occurrences: 4

Context: ...ed IoU loss in the object detection loss.         focal_alpha (`float`, *optional*, defaults to 0.25):         ...

[View in documentation](modular_mm_grounding_dino.py_docs.md)

### `forward`

Occurrences: 3

Context: ...Dimension of the "intermediate" (often named feed-forward) layer in decoder.         encoder_attention_head...

[View in documentation](modular_mm_grounding_dino.py_docs.md)

### `from_config`

Occurrences: 1

Context: ...t backbone         self.text_backbone = AutoModel.from_config(config.text_config, add_pooling_layer=False)     ...

[View in documentation](modular_mm_grounding_dino.py_docs.md)

### `from_dict`

Occurrences: 1

Context: ..._type]             backbone_config = config_class.from_dict(backbone_config)          verify_backbone_config_...

[View in documentation](modular_mm_grounding_dino.py_docs.md)

### `fusion_dropout`

Occurrences: 4

Context: ...The droppath ratio for the fusion module.         fusion_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](modular_mm_grounding_dino.py_docs.md)

### `fusion_droppath`

Occurrences: 4

Context: ... The dropout ratio for the text enhancer.         fusion_droppath (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](modular_mm_grounding_dino.py_docs.md)

### `gelu_new`

Occurrences: 1

Context: ...g, `"gelu"`,             `"relu"`, `"silu"` and `"gelu_new"` are supported.         d_model (`int`, *optiona...

[View in documentation](modular_mm_grounding_dino.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...    build_position_encoding, )   logger = logging.get_logger(__name__)   class MMGroundingDinoConfig(PreTraine...

[View in documentation](modular_mm_grounding_dino.py_docs.md)

### `giou_cost`

Occurrences: 4

Context: ...ordinates in the Hungarian matching cost.         giou_cost (`float`, *optional*, defaults to 2.0):          ...

[View in documentation](modular_mm_grounding_dino.py_docs.md)

### `giou_loss_coefficient`

Occurrences: 4

Context: ...ng box loss in the object detection loss.         giou_loss_coefficient (`float`, *optional*, defaults to 2.0):          ...

[View in documentation](modular_mm_grounding_dino.py_docs.md)

### `grounding_dino`

Occurrences: 1

Context: ...from ..auto.modeling_auto import AutoModel from ..grounding_dino.modeling_grounding_dino import (     GroundingDin...

[View in documentation](modular_mm_grounding_dino.py_docs.md)

### `hidden_dim`

Occurrences: 2

Context: ...ictionHead(             input_dim=config.d_model, hidden_dim=config.d_model, output_dim=4, num_layers=3       ...

[View in documentation](modular_mm_grounding_dino.py_docs.md)

### `hidden_size`

Occurrences: 2

Context: ...nfig": AutoConfig}     attribute_map = {         "hidden_size": "d_model",         "num_attention_heads": "enco...

[View in documentation](modular_mm_grounding_dino.py_docs.md)

### `image_size`

Occurrences: 1

Context: ...](                 window_size=7,                 image_size=224,                 embed_dim=96,               ...

[View in documentation](modular_mm_grounding_dino.py_docs.md)

### `in_channels`

Occurrences: 4

Context: ...   for i in range(num_backbone_outs):             in_channels = backbone.intermediate_channel_sizes[i]         ...

[View in documentation](modular_mm_grounding_dino.py_docs.md)

### `init_std`

Occurrences: 4

Context: ...at is used together with vision backbone.         init_std (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](modular_mm_grounding_dino.py_docs.md)

### `initialization`

Occurrences: 1

Context: ...mport torch from torch import nn  from ... import initialization as init from ...configuration_utils import PreTra...

[View in documentation](modular_mm_grounding_dino.py_docs.md)

### `input_dim`

Occurrences: 2

Context: ...d = MMGroundingDinoMLPPredictionHead(             input_dim=config.d_model, hidden_dim=config.d_model, output...

[View in documentation](modular_mm_grounding_dino.py_docs.md)

### `input_proj_list`

Occurrences: 4

Context: ... len(backbone.intermediate_channel_sizes)         input_proj_list = []         for i in range(num_backbone_outs):  ...

[View in documentation](modular_mm_grounding_dino.py_docs.md)

### `input_proj_vision`

Occurrences: 1

Context: ...        in_channels = config.d_model         self.input_proj_vision = nn.ModuleList(input_proj_list)          # Creat...

[View in documentation](modular_mm_grounding_dino.py_docs.md)

### `intermediate_channel_sizes`

Occurrences: 2

Context: ...n layers         num_backbone_outs = len(backbone.intermediate_channel_sizes)         input_proj_list = []         for i in ra...

[View in documentation](modular_mm_grounding_dino.py_docs.md)

### `is_encoder_decoder`

Occurrences: 4

Context: ...tention layer in the Transformer decoder.         is_encoder_decoder (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](modular_mm_grounding_dino.py_docs.md)

### `kernel_size`

Occurrences: 2

Context: ...           nn.Conv2d(in_channels, config.d_model, kernel_size=1),                     nn.GroupNorm(32, config.d...

[View in documentation](modular_mm_grounding_dino.py_docs.md)

### `layer_norm_eps`

Occurrences: 5

Context: ...zer for initializing all weight matrices.         layer_norm_eps (`float`, *optional*, defaults to 1e-05):        ...

[View in documentation](modular_mm_grounding_dino.py_docs.md)

### `level_embed`

Occurrences: 1

Context: ...er = MMGroundingDinoDecoder(config)          self.level_embed = nn.Parameter(torch.Tensor(config.num_feature_le...

[View in documentation](modular_mm_grounding_dino.py_docs.md)

### `logging`

Occurrences: 2

Context: ...tils import PreTrainedConfig from ...utils import logging from ...utils.backbone_utils import verify_backbo...

[View in documentation](modular_mm_grounding_dino.py_docs.md)

### `masked_fill_`

Occurrences: 1

Context: ...pe[-1])         res = res + self.bias         res.masked_fill_(~text_token_mask[:, None, :], float("-inf"))     ...

[View in documentation](modular_mm_grounding_dino.py_docs.md)

### `math`

Occurrences: 3

Context: ...sions and # limitations under the License. import math  import torch from torch import nn  from ... impo...

[View in documentation](modular_mm_grounding_dino.py_docs.md)

### `max_text_len`

Occurrences: 6

Context: ...are not supported by PyTorch ONNX export.         max_text_len (`int`, *optional*, defaults to 256):            ...

[View in documentation](modular_mm_grounding_dino.py_docs.md)

### `model_type`

Occurrences: 5

Context: ... >>> configuration = model.config     ```"""      model_type = "mm-grounding-dino"     sub_configs = {"backbon...

[View in documentation](modular_mm_grounding_dino.py_docs.md)

### `modeling_auto`

Occurrences: 1

Context: ...uto import CONFIG_MAPPING, AutoConfig from ..auto.modeling_auto import AutoModel from ..grounding_dino.modeling_g...

[View in documentation](modular_mm_grounding_dino.py_docs.md)

### `modeling_grounding_dino`

Occurrences: 1

Context: ...eling_auto import AutoModel from ..grounding_dino.modeling_grounding_dino import (     GroundingDinoContrastiveEmbedding,  ...

[View in documentation](modular_mm_grounding_dino.py_docs.md)

### `new_res`

Occurrences: 3

Context: ...inf"))          # padding to max_text_len         new_res = torch.full((*res.shape[:-1], self.max_text_len)...

[View in documentation](modular_mm_grounding_dino.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...edModel(GroundingDinoPreTrainedModel):     @torch.no_grad()     def _init_weights(self, module):         su...

[View in documentation](modular_mm_grounding_dino.py_docs.md)

### `num_attention_heads`

Occurrences: 1

Context: ...ap = {         "hidden_size": "d_model",         "num_attention_heads": "encoder_attention_heads",     }      def __ini...

[View in documentation](modular_mm_grounding_dino.py_docs.md)

### `num_backbone_outs`

Occurrences: 3

Context: ...         # Create input projection layers         num_backbone_outs = len(backbone.intermediate_channel_sizes)       ...

[View in documentation](modular_mm_grounding_dino.py_docs.md)

### `num_feature_levels`

Occurrences: 6

Context: ...features. One of `"sine"` or `"learned"`.         num_feature_levels (`int`, *optional*, defaults to 4):             T...

[View in documentation](modular_mm_grounding_dino.py_docs.md)

### `num_heads`

Occurrences: 1

Context: ...             depths=[2, 2, 6, 2],                 num_heads=[3, 6, 12, 24],                 out_indices=[2, 3...

[View in documentation](modular_mm_grounding_dino.py_docs.md)

### `num_layers`

Occurrences: 2

Context: ...d_model, hidden_dim=config.d_model, output_dim=4, num_layers=3         )         self.encoder_output_class_emb...

[View in documentation](modular_mm_grounding_dino.py_docs.md)

### `num_queries`

Occurrences: 5

Context: ...bject or dictionary of the text backbone.         num_queries (`int`, *optional*, defaults to 900):            ...

[View in documentation](modular_mm_grounding_dino.py_docs.md)

### `out_indices`

Occurrences: 2

Context: ...hen loading from a checkpoint             e.g. `{'out_indices': (0, 1, 2, 3)}`. Cannot be specified if `backbon...

[View in documentation](modular_mm_grounding_dino.py_docs.md)

### `output_dim`

Occurrences: 2

Context: ...ut_dim=config.d_model, hidden_dim=config.d_model, output_dim=4, num_layers=3         )         self.encoder_ou...

[View in documentation](modular_mm_grounding_dino.py_docs.md)

### `position_embedding_type`

Occurrences: 4

Context: ...ss at each decoder layer) are to be used.         position_embedding_type (`str`, *optional*, defaults to `"sine"`):       ...

[View in documentation](modular_mm_grounding_dino.py_docs.md)

### `position_embeddings`

Occurrences: 2

Context: ...bone = MMGroundingDinoConvEncoder(config)         position_embeddings = build_position_encoding(config)         self.ba...

[View in documentation](modular_mm_grounding_dino.py_docs.md)

### `positional_embedding_temperature`

Occurrences: 4

Context: ...       The dimension of the query vector.         positional_embedding_temperature (`float`, *optional*, defaults to 20):           ...

[View in documentation](modular_mm_grounding_dino.py_docs.md)

### `post_init`

Occurrences: 2

Context: ...ingDinoContrastiveEmbedding(config)          self.post_init()   class MMGroundingDinoMLPPredictionHead(Ground...

[View in documentation](modular_mm_grounding_dino.py_docs.md)

### `query_dim`

Occurrences: 4

Context: ...ialize the target with Embedding weights.         query_dim (`int`, *optional*, defaults to 4):             T...

[View in documentation](modular_mm_grounding_dino.py_docs.md)

### `query_position_embeddings`

Occurrences: 1

Context: ..._target or not config.two_stage:             self.query_position_embeddings = nn.Embedding(config.num_queries, config.d_model...

[View in documentation](modular_mm_grounding_dino.py_docs.md)

### `sub_configs`

Occurrences: 1

Context: ... ```"""      model_type = "mm-grounding-dino"     sub_configs = {"backbone_config": AutoConfig, "text_config": ...

[View in documentation](modular_mm_grounding_dino.py_docs.md)

### `text_backbone`

Occurrences: 1

Context: ...ist)          # Create text backbone         self.text_backbone = AutoModel.from_config(config.text_config, add_p...

[View in documentation](modular_mm_grounding_dino.py_docs.md)

### `text_config`

Occurrences: 18

Context: ...be specified if `backbone_config` is set.         text_config (`Union[AutoConfig, dict]`, *optional*, defaults ...

[View in documentation](modular_mm_grounding_dino.py_docs.md)

### `text_enhancer_dropout`

Occurrences: 4

Context: ...    The maximum length of the text input.         text_enhancer_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](modular_mm_grounding_dino.py_docs.md)

### `text_hidden_state`

Occurrences: 2

Context: ...  vision_hidden_state: torch.FloatTensor,         text_hidden_state: torch.FloatTensor,         text_token_mask: torc...

[View in documentation](modular_mm_grounding_dino.py_docs.md)

### `text_projection`

Occurrences: 1

Context: ...ext_config, add_pooling_layer=False)         self.text_projection = nn.Linear(config.text_config.hidden_size, confi...

[View in documentation](modular_mm_grounding_dino.py_docs.md)

### `text_token_mask`

Occurrences: 2

Context: ...    text_hidden_state: torch.FloatTensor,         text_token_mask: torch.BoolTensor,     ) -> torch.FloatTensor:   ...

[View in documentation](modular_mm_grounding_dino.py_docs.md)

### `tie_encoder_decoder`

Occurrences: 1

Context: ...ecoder=is_encoder_decoder, **kwargs)         self.tie_encoder_decoder = True   class MMGroundingDinoContrastiveEmbeddin...

[View in documentation](modular_mm_grounding_dino.py_docs.md)

### `torch`

Occurrences: 10

Context: ...imitations under the License. import math  import torch from torch import nn  from ... import initializat...

[View in documentation](modular_mm_grounding_dino.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...corresponding pretrained weights from the timm or transformers library. If `use_pretrained_backbone`            ...

[View in documentation](modular_mm_grounding_dino.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         lay...

[View in documentation](modular_mm_grounding_dino.py_docs.md)

### `two_stage`

Occurrences: 5

Context: ...l for each attention head in the decoder.         two_stage (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](modular_mm_grounding_dino.py_docs.md)

### `use_pretrained_backbone`

Occurrences: 8

Context: ...bone to use when `backbone_config` is `None`. If `use_pretrained_backbone` is `True`, this             will load the corres...

[View in documentation](modular_mm_grounding_dino.py_docs.md)

### `use_timm_backbone`

Occurrences: 6

Context: ... use pretrained weights for the backbone.         use_timm_backbone (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](modular_mm_grounding_dino.py_docs.md)

### `verify_backbone_config_arguments`

Occurrences: 2

Context: ...mport logging from ...utils.backbone_utils import verify_backbone_config_arguments from ..auto import CONFIG_MAPPING, AutoConfig fro...

[View in documentation](modular_mm_grounding_dino.py_docs.md)

### `vision_hidden_state`

Occurrences: 3

Context: ...sor(0.0))      def forward(         self,         vision_hidden_state: torch.FloatTensor,         text_hidden_state: to...

[View in documentation](modular_mm_grounding_dino.py_docs.md)

### `window_size`

Occurrences: 1

Context: ..._config = CONFIG_MAPPING["swin"](                 window_size=7,                 image_size=224,               ...

[View in documentation](modular_mm_grounding_dino.py_docs.md)

