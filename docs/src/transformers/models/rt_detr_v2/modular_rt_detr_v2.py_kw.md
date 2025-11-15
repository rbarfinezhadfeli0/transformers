# Keywords: modular_rt_detr_v2.py

**File**: `src/transformers/models/rt_detr_v2/modular_rt_detr_v2.py`
**Keywords extracted**: 176

---

## Keyword Index

### `AutoBackbone`

Occurrences: 1

Context: ...*):             Keyword arguments to be passed to AutoBackbone when loading from a checkpoint             e.g. `...

[View in documentation](modular_rt_detr_v2.py_docs.md)

### `AutoConfig`

Occurrences: 2

Context: ...g_arguments, ) from ..auto import CONFIG_MAPPING, AutoConfig from ..rt_detr.modeling_rt_detr import (     RTDe...

[View in documentation](modular_rt_detr_v2.py_docs.md)

### `CONFIG_MAPPING`

Occurrences: 3

Context: ...y_backbone_config_arguments, ) from ..auto import CONFIG_MAPPING, AutoConfig from ..rt_detr.modeling_rt_detr impor...

[View in documentation](modular_rt_detr_v2.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 Baidu Inc and The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](modular_rt_detr_v2.py_docs.md)

### `HybridEncoder`

Occurrences: 1

Context: ...,         backbone_kwargs=None,         # encoder HybridEncoder         encoder_hidden_dim=256,         encoder_i...

[View in documentation](modular_rt_detr_v2.py_docs.md)

### `ModuleList`

Occurrences: 3

Context: ...super().__init__(config)         self.layers = nn.ModuleList([RTDetrV2DecoderLayer(config) for _ in range(conf...

[View in documentation](modular_rt_detr_v2.py_docs.md)

### `Optional`

Occurrences: 3

Context: ...r the License. import warnings from typing import Optional  import torch import torch.nn.functional as F fro...

[View in documentation](modular_rt_detr_v2.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ...rt Tensor, nn  from ...configuration_utils import PreTrainedConfig from ...utils import is_torchdynamo_compiling, lo...

[View in documentation](modular_rt_detr_v2.py_docs.md)

### `RTDetrV2Config`

Occurrences: 9

Context: ...)   logger = logging.get_logger(__name__)   class RTDetrV2Config(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](modular_rt_detr_v2.py_docs.md)

### `RTDetrV2Decoder`

Occurrences: 2

Context: ...nedModel(RTDetrPreTrainedModel):     pass   class RTDetrV2Decoder(RTDetrDecoder):     def __init__(self, config: RT...

[View in documentation](modular_rt_detr_v2.py_docs.md)

### `RTDetrV2DecoderLayer`

Occurrences: 2

Context: ...         return output, attention_weights   class RTDetrV2DecoderLayer(RTDetrDecoderLayer):     def __init__(self, confi...

[View in documentation](modular_rt_detr_v2.py_docs.md)

### `RTDetrV2ForObjectDetection`

Occurrences: 2

Context: ...onHead(RTDetrMLPPredictionHead):     pass   class RTDetrV2ForObjectDetection(RTDetrForObjectDetection, RTDetrV2PreTrainedModel...

[View in documentation](modular_rt_detr_v2.py_docs.md)

### `RTDetrV2MLPPredictionHead`

Occurrences: 2

Context: ...   self.decoder = RTDetrV2Decoder(config)   class RTDetrV2MLPPredictionHead(RTDetrMLPPredictionHead):     pass   class RTDetr...

[View in documentation](modular_rt_detr_v2.py_docs.md)

### `RTDetrV2Model`

Occurrences: 6

Context: ...iguration class to store the configuration of a [`RTDetrV2Model`]. It is used to instantiate a     RT-DETR model ...

[View in documentation](modular_rt_detr_v2.py_docs.md)

### `RTDetrV2MultiscaleDeformableAttention`

Occurrences: 3

Context: ...pose(1, 2).contiguous()   # the main change class RTDetrV2MultiscaleDeformableAttention(nn.Module):     """     RTDetrV2 version of multi...

[View in documentation](modular_rt_detr_v2.py_docs.md)

### `RTDetrV2PreTrainedModel`

Occurrences: 4

Context: ...trV2MultiscaleDeformableAttention(config)   class RTDetrV2PreTrainedModel(RTDetrPreTrainedModel):     pass   class RTDetrV2...

[View in documentation](modular_rt_detr_v2.py_docs.md)

### `ResNet`

Occurrences: 1

Context: ...nitializing the config with the default `RTDetrV2-ResNet` backbone."             )             backbone_mo...

[View in documentation](modular_rt_detr_v2.py_docs.md)

### `Tensor`

Occurrences: 9

Context: ...import torch.nn.functional as F from torch import Tensor, nn  from ...configuration_utils import PreTraine...

[View in documentation](modular_rt_detr_v2.py_docs.md)

### `ValueError`

Occurrences: 3

Context: ...onfig.d_model % num_heads != 0:             raise ValueError(                 f"embed_dim (d_model) must be di...

[View in documentation](modular_rt_detr_v2.py_docs.md)

### `__init__`

Occurrences: 12

Context: ...heads": "encoder_attention_heads",     }      def __init__(         self,         initializer_range=0.01,   ...

[View in documentation](modular_rt_detr_v2.py_docs.md)

### `activation_dropout`

Occurrences: 4

Context: ...        The ratio for all dropout layers.         activation_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](modular_rt_detr_v2.py_docs.md)

### `activation_function`

Occurrences: 4

Context: ... `"silu"` and `"gelu_new"` are supported.         activation_function (`str`, *optional*, defaults to `"silu"`):       ...

[View in documentation](modular_rt_detr_v2.py_docs.md)

### `align_corners`

Occurrences: 1

Context: ...g_grid_l_, mode="bilinear", padding_mode="zeros", align_corners=False             )         elif method == "discr...

[View in documentation](modular_rt_detr_v2.py_docs.md)

### `anchor_image_size`

Occurrences: 4

Context: ...decoder should be learned during training         anchor_image_size (`tuple[int, int]`, *optional*):             Heig...

[View in documentation](modular_rt_detr_v2.py_docs.md)

### `attention_dropout`

Occurrences: 4

Context: ... `"silu"` and `"gelu_new"` are supported.         attention_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](modular_rt_detr_v2.py_docs.md)

### `attention_mask`

Occurrences: 3

Context: ...elf,         hidden_states: torch.Tensor,         attention_mask: Optional[torch.Tensor] = None,         encoder_h...

[View in documentation](modular_rt_detr_v2.py_docs.md)

### `attention_weights`

Occurrences: 11

Context: ...apes: Tensor,     sampling_locations: Tensor,     attention_weights: Tensor,     num_points_list: list[int],     meth...

[View in documentation](modular_rt_detr_v2.py_docs.md)

### `attribute_map`

Occurrences: 1

Context: ...ig}     layer_types = ["basic", "bottleneck"]     attribute_map = {         "hidden_size": "d_model",         "nu...

[View in documentation](modular_rt_detr_v2.py_docs.md)

### `auxiliary_loss`

Occurrences: 4

Context: ...r informing if focal loss should be used.         auxiliary_loss (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](modular_rt_detr_v2.py_docs.md)

### `backbone_config`

Occurrences: 16

Context: ...n used by the batch normalization layers.         backbone_config (`Dict`, *optional*, defaults to `RTDetrV2ResNetC...

[View in documentation](modular_rt_detr_v2.py_docs.md)

### `backbone_kwargs`

Occurrences: 6

Context: ...tch normalization layers in the backbone.         backbone_kwargs (`dict`, *optional*):             Keyword argumen...

[View in documentation](modular_rt_detr_v2.py_docs.md)

### `backbone_model_type`

Occurrences: 4

Context: ...trV2-ResNet` backbone."             )             backbone_model_type = "rt_detr_resnet"             config_class = CON...

[View in documentation](modular_rt_detr_v2.py_docs.md)

### `backbone_utils`

Occurrences: 1

Context: ...t is_torchdynamo_compiling, logging from ...utils.backbone_utils import (     verify_backbone_config_arguments, ) ...

[View in documentation](modular_rt_detr_v2.py_docs.md)

### `batch_norm_eps`

Occurrences: 4

Context: ...n used by the layer normalization layers.         batch_norm_eps (`float`, *optional*, defaults to 1e-05):        ...

[View in documentation](modular_rt_detr_v2.py_docs.md)

### `batch_size`

Occurrences: 22

Context: ...list[int],     method="default", ) -> Tensor:     batch_size, _, num_heads, hidden_dim = value.shape     _, nu...

[View in documentation](modular_rt_detr_v2.py_docs.md)

### `bbox_embed`

Occurrences: 7

Context: ...ainedModel):     _tied_weights_keys = {         r"bbox_embed.(?![0])\d+": r"bbox_embed.0",         r"class_emb...

[View in documentation](modular_rt_detr_v2.py_docs.md)

### `box_noise_scale`

Occurrences: 4

Context: ...ls to which random noise should be added.         box_noise_scale (`float`, *optional*, defaults to 1.0):          ...

[View in documentation](modular_rt_detr_v2.py_docs.md)

### `class_embed`

Occurrences: 8

Context: ...er to initialize biases for `enc_score_head` and `class_embed`.             If `None`, `prior_prob` computed as...

[View in documentation](modular_rt_detr_v2.py_docs.md)

### `config_class`

Occurrences: 4

Context: ...ackbone_model_type = "rt_detr_resnet"             config_class = CONFIG_MAPPING[backbone_model_type]            ...

[View in documentation](modular_rt_detr_v2.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...tional as F from torch import Tensor, nn  from ...configuration_utils import PreTrainedConfig from ...utils import is_t...

[View in documentation](modular_rt_detr_v2.py_docs.md)

### `d_model`

Occurrences: 23

Context: ...sion size of RepVGGBlock and CSPRepLayer.         d_model (`int`, *optional*, defaults to 256):            ...

[View in documentation](modular_rt_detr_v2.py_docs.md)

### `decoder_activation_function`

Occurrences: 4

Context: ...tention layer in the Transformer decoder.         decoder_activation_function (`str`, *optional*, defaults to `"relu"`):       ...

[View in documentation](modular_rt_detr_v2.py_docs.md)

### `decoder_attention_heads`

Occurrences: 5

Context: ...6):             Number of decoder layers.         decoder_attention_heads (`int`, *optional*, defaults to 8):             N...

[View in documentation](modular_rt_detr_v2.py_docs.md)

### `decoder_ffn_dim`

Occurrences: 4

Context: ...ulti level features dimension for decoder         decoder_ffn_dim (`int`, *optional*, defaults to 1024):           ...

[View in documentation](modular_rt_detr_v2.py_docs.md)

### `decoder_in_channels`

Occurrences: 4

Context: ...0):             Number of object queries.         decoder_in_channels (`list`, *optional*, defaults to `[256, 256, 256]...

[View in documentation](modular_rt_detr_v2.py_docs.md)

### `decoder_layers`

Occurrences: 7

Context: ...l for each attention head in the decoder.         decoder_layers (`int`, *optional*, defaults to 6):             N...

[View in documentation](modular_rt_detr_v2.py_docs.md)

### `decoder_method`

Occurrences: 5

Context: ... to the attention offsets in the decoder.         decoder_method (`str`, *optional*, defaults to `"default"`):    ...

[View in documentation](modular_rt_detr_v2.py_docs.md)

### `decoder_n_levels`

Occurrences: 5

Context: ...ject' class in the object detection loss.         decoder_n_levels (`int`, *optional*, defaults to 3):             T...

[View in documentation](modular_rt_detr_v2.py_docs.md)

### `decoder_n_points`

Occurrences: 5

Context: ...      The number of input feature levels.         decoder_n_points (`int`, *optional*, defaults to 4):             T...

[View in documentation](modular_rt_detr_v2.py_docs.md)

### `decoder_offset_scale`

Occurrences: 5

Context: ...er of feature levels used by the decoder.         decoder_offset_scale (`float`, *optional*, defaults to 0.5):          ...

[View in documentation](modular_rt_detr_v2.py_docs.md)

### `dim_per_head`

Occurrences: 5

Context: ...g.d_model} and {num_heads}"             )         dim_per_head = config.d_model // num_heads         # check if ...

[View in documentation](modular_rt_detr_v2.py_docs.md)

### `downsample_in_bottleneck`

Occurrences: 1

Context: ... downsample_in_first_stage=False,                 downsample_in_bottleneck=False,                 out_features=None,        ...

[View in documentation](modular_rt_detr_v2.py_docs.md)

### `downsample_in_first_stage`

Occurrences: 1

Context: ...               hidden_act="relu",                 downsample_in_first_stage=False,                 downsample_in_bottleneck=F...

[View in documentation](modular_rt_detr_v2.py_docs.md)

### `embed_dim`

Occurrences: 2

Context: ...:             raise ValueError(                 f"embed_dim (d_model) must be divisible by num_heads, but got...

[View in documentation](modular_rt_detr_v2.py_docs.md)

### `embedding_size`

Occurrences: 1

Context: ...(                 num_channels=3,                 embedding_size=64,                 hidden_sizes=[256, 512, 1024,...

[View in documentation](modular_rt_detr_v2.py_docs.md)

### `enc_score_head`

Occurrences: 1

Context: ...by the bias initializer to initialize biases for `enc_score_head` and `class_embed`.             If `None`, `prior...

[View in documentation](modular_rt_detr_v2.py_docs.md)

### `encode_proj_layers`

Occurrences: 4

Context: ...vations inside the fully connected layer.         encode_proj_layers (`list[int]`, *optional*, defaults to `[2]`):    ...

[View in documentation](modular_rt_detr_v2.py_docs.md)

### `encoder_activation_function`

Occurrences: 4

Context: ... used to create the positional encodings.         encoder_activation_function (`str`, *optional*, defaults to `"gelu"`):       ...

[View in documentation](modular_rt_detr_v2.py_docs.md)

### `encoder_attention_heads`

Occurrences: 6

Context: ...ten named feed-forward) layer in decoder.         encoder_attention_heads (`int`, *optional*, defaults to 8):             N...

[View in documentation](modular_rt_detr_v2.py_docs.md)

### `encoder_attention_mask`

Occurrences: 1

Context: ...None,         encoder_hidden_states=None,         encoder_attention_mask=None,         position_embeddings: Optional[torch...

[View in documentation](modular_rt_detr_v2.py_docs.md)

### `encoder_attn`

Occurrences: 1

Context: ...der attention module with v2 version         self.encoder_attn = RTDetrV2MultiscaleDeformableAttention(config)  ...

[View in documentation](modular_rt_detr_v2.py_docs.md)

### `encoder_ffn_dim`

Occurrences: 4

Context: ...otal of layers to be used by the encoder.         encoder_ffn_dim (`int`, *optional*, defaults to 1024):           ...

[View in documentation](modular_rt_detr_v2.py_docs.md)

### `encoder_hidden_dim`

Occurrences: 4

Context: ...be specified if `backbone_config` is set.         encoder_hidden_dim (`int`, *optional*, defaults to 256):            ...

[View in documentation](modular_rt_detr_v2.py_docs.md)

### `encoder_hidden_states`

Occurrences: 3

Context: ...tion_mask: Optional[torch.Tensor] = None,         encoder_hidden_states=None,         encoder_attention_mask=None,       ...

[View in documentation](modular_rt_detr_v2.py_docs.md)

### `encoder_in_channels`

Occurrences: 4

Context: ...imension of the layers in hybrid encoder.         encoder_in_channels (`list`, *optional*, defaults to `[512, 1024, 204...

[View in documentation](modular_rt_detr_v2.py_docs.md)

### `encoder_layers`

Occurrences: 4

Context: ...        Strides used in each feature map.         encoder_layers (`int`, *optional*, defaults to 1):             T...

[View in documentation](modular_rt_detr_v2.py_docs.md)

### `eos_coefficient`

Occurrences: 4

Context: ...ed IoU loss in the object detection loss.         eos_coefficient (`float`, *optional*, defaults to 0.0001):       ...

[View in documentation](modular_rt_detr_v2.py_docs.md)

### `eval_size`

Occurrences: 4

Context: ... `"silu"` and `"gelu_new"` are supported.         eval_size (`tuple[int, int]`, *optional*):             Heig...

[View in documentation](modular_rt_detr_v2.py_docs.md)

### `feat_strides`

Occurrences: 4

Context: ...  Multi level features input for encoder.         feat_strides (`list[int]`, *optional*, defaults to `[8, 16, 32...

[View in documentation](modular_rt_detr_v2.py_docs.md)

### `focal_loss_alpha`

Occurrences: 4

Context: ...ss at each decoder layer) are to be used.         focal_loss_alpha (`float`, *optional*, defaults to 0.75):         ...

[View in documentation](modular_rt_detr_v2.py_docs.md)

### `focal_loss_gamma`

Occurrences: 4

Context: ...ter alpha used to compute the focal loss.         focal_loss_gamma (`float`, *optional*, defaults to 2.0):          ...

[View in documentation](modular_rt_detr_v2.py_docs.md)

### `forward`

Occurrences: 4

Context: ...Dimension of the "intermediate" (often named feed-forward) layer in decoder.         encoder_attention_head...

[View in documentation](modular_rt_detr_v2.py_docs.md)

### `freeze_backbone_batch_norms`

Occurrences: 4

Context: ...rom the transformers             library.         freeze_backbone_batch_norms (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](modular_rt_detr_v2.py_docs.md)

### `from_dict`

Occurrences: 1

Context: ..._type]             backbone_config = config_class.from_dict(backbone_config)          verify_backbone_config_...

[View in documentation](modular_rt_detr_v2.py_docs.md)

### `gelu_new`

Occurrences: 3

Context: ...g, `"gelu"`,             `"relu"`, `"silu"` and `"gelu_new"` are supported.         activation_function (`st...

[View in documentation](modular_rt_detr_v2.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...,     RTDetrPreTrainedModel, )   logger = logging.get_logger(__name__)   class RTDetrV2Config(PreTrainedConfig...

[View in documentation](modular_rt_detr_v2.py_docs.md)

### `grid_sample`

Occurrences: 1

Context: ...t":             sampling_value_l_ = nn.functional.grid_sample(                 value_l_, sampling_grid_l_, mode...

[View in documentation](modular_rt_detr_v2.py_docs.md)

### `hidden_act`

Occurrences: 1

Context: ...         layer_type="bottleneck",                 hidden_act="relu",                 downsample_in_first_stage...

[View in documentation](modular_rt_detr_v2.py_docs.md)

### `hidden_dim`

Occurrences: 9

Context: ...ault", ) -> Tensor:     batch_size, _, num_heads, hidden_dim = value.shape     _, num_queries, num_heads, num_...

[View in documentation](modular_rt_detr_v2.py_docs.md)

### `hidden_expansion`

Occurrences: 4

Context: ...ion and             feed-forward modules.         hidden_expansion (`float`, *optional*, defaults to 1.0):          ...

[View in documentation](modular_rt_detr_v2.py_docs.md)

### `hidden_size`

Occurrences: 1

Context: ...ic", "bottleneck"]     attribute_map = {         "hidden_size": "d_model",         "num_attention_heads": "enco...

[View in documentation](modular_rt_detr_v2.py_docs.md)

### `hidden_sizes`

Occurrences: 1

Context: ...               embedding_size=64,                 hidden_sizes=[256, 512, 1024, 2048],                 depths=[3...

[View in documentation](modular_rt_detr_v2.py_docs.md)

### `hidden_states`

Occurrences: 7

Context: ...float32))      def forward(         self,         hidden_states: torch.Tensor,         attention_mask: Optional[t...

[View in documentation](modular_rt_detr_v2.py_docs.md)

### `initializer_bias_prior_prob`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         initializer_bias_prior_prob (`float`, *optional*):             The prior prob...

[View in documentation](modular_rt_detr_v2.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ...Config`] for more information.      Args:         initializer_range (`float`, *optional*, defaults to 0.01):         ...

[View in documentation](modular_rt_detr_v2.py_docs.md)

### `is_encoder_decoder`

Occurrences: 4

Context: ... the predictions from the previous layer.         is_encoder_decoder (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](modular_rt_detr_v2.py_docs.md)

### `is_torchdynamo_compiling`

Occurrences: 2

Context: ...tils import PreTrainedConfig from ...utils import is_torchdynamo_compiling, logging from ...utils.backbone_utils import (   ...

[View in documentation](modular_rt_detr_v2.py_docs.md)

### `label_noise_ratio`

Occurrences: 4

Context: ...ies to be used for contrastive denoising.         label_noise_ratio (`float`, *optional*, defaults to 0.5):          ...

[View in documentation](modular_rt_detr_v2.py_docs.md)

### `layer_norm_eps`

Occurrences: 4

Context: ...s + 1)` while initializing model weights.         layer_norm_eps (`float`, *optional*, defaults to 1e-05):        ...

[View in documentation](modular_rt_detr_v2.py_docs.md)

### `layer_type`

Occurrences: 1

Context: ...             depths=[3, 4, 6, 3],                 layer_type="bottleneck",                 hidden_act="relu", ...

[View in documentation](modular_rt_detr_v2.py_docs.md)

### `layer_types`

Occurrences: 1

Context: ...sub_configs = {"backbone_config": AutoConfig}     layer_types = ["basic", "bottleneck"]     attribute_map = {  ...

[View in documentation](modular_rt_detr_v2.py_docs.md)

### `learn_initial_query`

Occurrences: 4

Context: ... noise to be added to the bounding boxes.         learn_initial_query (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](modular_rt_detr_v2.py_docs.md)

### `level_id`

Occurrences: 5

Context: ...ist, dim=-2)     sampling_value_list = []     for level_id, (height, width) in enumerate(value_spatial_shape...

[View in documentation](modular_rt_detr_v2.py_docs.md)

### `level_start_index`

Occurrences: 1

Context: ...s=None,         spatial_shapes_list=None,         level_start_index=None,         output_attentions: bool = False,   ...

[View in documentation](modular_rt_detr_v2.py_docs.md)

### `logic`

Occurrences: 1

Context: ...sampling locations calculation using parent class logic         if position_embeddings is not None:      ...

[View in documentation](modular_rt_detr_v2.py_docs.md)

### `loss`

Occurrences: 14

Context: ....0):             The relative weight of the class loss used by the Hungarian Matcher.         matcher_bb...

[View in documentation](modular_rt_detr_v2.py_docs.md)

### `masked_fill`

Occurrences: 1

Context: ...ntion_mask is not None:             value = value.masked_fill(~attention_mask[..., None], float(0))         val...

[View in documentation](modular_rt_detr_v2.py_docs.md)

### `matcher_alpha`

Occurrences: 4

Context: ...tecture has an encoder decoder structure.         matcher_alpha (`float`, *optional*, defaults to 0.25):         ...

[View in documentation](modular_rt_detr_v2.py_docs.md)

### `matcher_bbox_cost`

Occurrences: 4

Context: ...class loss used by the Hungarian Matcher.         matcher_bbox_cost (`float`, *optional*, defaults to 5.0):          ...

[View in documentation](modular_rt_detr_v2.py_docs.md)

### `matcher_class_cost`

Occurrences: 4

Context: ...eter gamma used by the Hungarian Matcher.         matcher_class_cost (`float`, *optional*, defaults to 2.0):          ...

[View in documentation](modular_rt_detr_v2.py_docs.md)

### `matcher_gamma`

Occurrences: 4

Context: ...eter alpha used by the Hungarian Matcher.         matcher_gamma (`float`, *optional*, defaults to 2.0):          ...

[View in documentation](modular_rt_detr_v2.py_docs.md)

### `matcher_giou_cost`

Occurrences: 4

Context: ...g box loss used by the Hungarian Matcher.         matcher_giou_cost (`float`, *optional*, defaults to 2.0):          ...

[View in documentation](modular_rt_detr_v2.py_docs.md)

### `model_type`

Occurrences: 2

Context: ...configuration = model.config     ```     """      model_type = "rt_detr_v2"     sub_configs = {"backbone_confi...

[View in documentation](modular_rt_detr_v2.py_docs.md)

### `modeling_rt_detr`

Occurrences: 1

Context: ... import CONFIG_MAPPING, AutoConfig from ..rt_detr.modeling_rt_detr import (     RTDetrDecoder,     RTDetrDecoderLaye...

[View in documentation](modular_rt_detr_v2.py_docs.md)

### `multi_scale_deformable_attention_v2`

Occurrences: 2

Context: ...gs)         self.tie_encoder_decoder = True   def multi_scale_deformable_attention_v2(     value: Tensor,     value_spatial_shapes: Ten...

[View in documentation](modular_rt_detr_v2.py_docs.md)

### `n_heads`

Occurrences: 5

Context: ...f.n_levels = config.decoder_n_levels         self.n_heads = num_heads         self.n_points = n_points     ...

[View in documentation](modular_rt_detr_v2.py_docs.md)

### `n_levels`

Occurrences: 6

Context: ...el          # V2-specific attributes         self.n_levels = config.decoder_n_levels         self.n_heads = ...

[View in documentation](modular_rt_detr_v2.py_docs.md)

### `n_points`

Occurrences: 9

Context: ...um_heads = config.decoder_attention_heads         n_points = config.decoder_n_points          if config.d_mo...

[View in documentation](modular_rt_detr_v2.py_docs.md)

### `n_points_list`

Occurrences: 5

Context: ...     # Initialize n_points list and scale         n_points_list = [self.n_points for _ in range(self.n_levels)]  ...

[View in documentation](modular_rt_detr_v2.py_docs.md)

### `n_points_scale`

Occurrences: 6

Context: ...       self.n_points_list = n_points_list         n_points_scale = [1 / n for n in n_points_list for _ in range(n)...

[View in documentation](modular_rt_detr_v2.py_docs.md)

### `normalize_before`

Occurrences: 4

Context: ...king             into account the stride.         normalize_before (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](modular_rt_detr_v2.py_docs.md)

### `num_attention_heads`

Occurrences: 1

Context: ...ap = {         "hidden_size": "d_model",         "num_attention_heads": "encoder_attention_heads",     }      def __ini...

[View in documentation](modular_rt_detr_v2.py_docs.md)

### `num_channels`

Occurrences: 1

Context: ...  backbone_config = config_class(                 num_channels=3,                 embedding_size=64,            ...

[View in documentation](modular_rt_detr_v2.py_docs.md)

### `num_denoising`

Occurrences: 4

Context: ...ut ratio for the attention probabilities.         num_denoising (`int`, *optional*, defaults to 100):            ...

[View in documentation](modular_rt_detr_v2.py_docs.md)

### `num_feature_levels`

Occurrences: 4

Context: ...ten named feed-forward) layer in decoder.         num_feature_levels (`int`, *optional*, defaults to 3):             T...

[View in documentation](modular_rt_detr_v2.py_docs.md)

### `num_heads`

Occurrences: 26

Context: ...method="default", ) -> Tensor:     batch_size, _, num_heads, hidden_dim = value.shape     _, num_queries, num...

[View in documentation](modular_rt_detr_v2.py_docs.md)

### `num_labels`

Occurrences: 2

Context: ...one`, `prior_prob` computed as `prior_prob = 1 / (num_labels + 1)` while initializing model weights.         l...

[View in documentation](modular_rt_detr_v2.py_docs.md)

### `num_layers`

Occurrences: 1

Context: ...onHead(config, config.d_model, config.d_model, 4, num_layers=3)                 for _ in range(config.decoder_...

[View in documentation](modular_rt_detr_v2.py_docs.md)

### `num_levels`

Occurrences: 4

Context: ..._dim = value.shape     _, num_queries, num_heads, num_levels, num_points = sampling_locations.shape     value_...

[View in documentation](modular_rt_detr_v2.py_docs.md)

### `num_points`

Occurrences: 8

Context: ....shape     _, num_queries, num_heads, num_levels, num_points = sampling_locations.shape     value_list = (    ...

[View in documentation](modular_rt_detr_v2.py_docs.md)

### `num_points_list`

Occurrences: 5

Context: ...tions: Tensor,     attention_weights: Tensor,     num_points_list: list[int],     method="default", ) -> Tensor:   ...

[View in documentation](modular_rt_detr_v2.py_docs.md)

### `num_queries`

Occurrences: 19

Context: ...ion of the layers exclude hybrid encoder.         num_queries (`int`, *optional*, defaults to 300):            ...

[View in documentation](modular_rt_detr_v2.py_docs.md)

### `offset_normalizer`

Occurrences: 2

Context: ...  if reference_points.shape[-1] == 2:             offset_normalizer = torch.stack([spatial_shapes[..., 1], spatial_sh...

[View in documentation](modular_rt_detr_v2.py_docs.md)

### `offset_scale`

Occurrences: 2

Context: ...ear(config.d_model, config.d_model)          self.offset_scale = config.decoder_offset_scale         self.method...

[View in documentation](modular_rt_detr_v2.py_docs.md)

### `out_features`

Occurrences: 1

Context: ...  downsample_in_bottleneck=False,                 out_features=None,                 out_indices=[2, 3, 4],     ...

[View in documentation](modular_rt_detr_v2.py_docs.md)

### `out_indices`

Occurrences: 2

Context: ...hen loading from a checkpoint             e.g. `{'out_indices': (0, 1, 2, 3)}`. Cannot be specified if `backbon...

[View in documentation](modular_rt_detr_v2.py_docs.md)

### `output_attentions`

Occurrences: 1

Context: ...ist=None,         level_start_index=None,         output_attentions: bool = False,     ):         # Process inputs up...

[View in documentation](modular_rt_detr_v2.py_docs.md)

### `output_proj`

Occurrences: 2

Context: ...near(config.d_model, config.d_model)         self.output_proj = nn.Linear(config.d_model, config.d_model)      ...

[View in documentation](modular_rt_detr_v2.py_docs.md)

### `padding_mode`

Occurrences: 1

Context: ...     value_l_, sampling_grid_l_, mode="bilinear", padding_mode="zeros", align_corners=False             )       ...

[View in documentation](modular_rt_detr_v2.py_docs.md)

### `position_embeddings`

Occurrences: 3

Context: ...one,         encoder_attention_mask=None,         position_embeddings: Optional[torch.Tensor] = None,         reference...

[View in documentation](modular_rt_detr_v2.py_docs.md)

### `positional_encoding_temperature`

Occurrences: 4

Context: ...ojected layers to be used in the encoder.         positional_encoding_temperature (`int`, *optional*, defaults to 10000):          ...

[View in documentation](modular_rt_detr_v2.py_docs.md)

### `post_init`

Occurrences: 1

Context: ...e weights and apply final processing         self.post_init()   __all__ = [     "RTDetrV2Config",     "RTDetr...

[View in documentation](modular_rt_detr_v2.py_docs.md)

### `prior_prob`

Occurrences: 2

Context: ..._head` and `class_embed`.             If `None`, `prior_prob` computed as `prior_prob = 1 / (num_labels + 1)` ...

[View in documentation](modular_rt_detr_v2.py_docs.md)

### `reference_points`

Occurrences: 8

Context: ...mbeddings: Optional[torch.Tensor] = None,         reference_points=None,         spatial_shapes=None,         spatia...

[View in documentation](modular_rt_detr_v2.py_docs.md)

### `register_buffer`

Occurrences: 1

Context: ... in n_points_list for _ in range(n)]         self.register_buffer("n_points_scale", torch.tensor(n_points_scale, dt...

[View in documentation](modular_rt_detr_v2.py_docs.md)

### `rt_detr`

Occurrences: 1

Context: ...m ..auto import CONFIG_MAPPING, AutoConfig from ..rt_detr.modeling_rt_detr import (     RTDetrDecoder,     ...

[View in documentation](modular_rt_detr_v2.py_docs.md)

### `rt_detr_resnet`

Occurrences: 1

Context: ...             )             backbone_model_type = "rt_detr_resnet"             config_class = CONFIG_MAPPING[backbo...

[View in documentation](modular_rt_detr_v2.py_docs.md)

### `sampling_coord`

Occurrences: 10

Context: ... )         elif method == "discrete":             sampling_coord = (sampling_grid_l_ * torch.tensor([[width, heigh...

[View in documentation](modular_rt_detr_v2.py_docs.md)

### `sampling_coord_x`

Occurrences: 2

Context: ...rate clamping for x and y coordinates             sampling_coord_x = sampling_coord[..., 0].clamp(0, width - 1)     ...

[View in documentation](modular_rt_detr_v2.py_docs.md)

### `sampling_coord_y`

Occurrences: 2

Context: ...ing_coord[..., 0].clamp(0, width - 1)             sampling_coord_y = sampling_coord[..., 1].clamp(0, height - 1)    ...

[View in documentation](modular_rt_detr_v2.py_docs.md)

### `sampling_grid_l_`

Occurrences: 3

Context: ...ize*num_heads, num_queries, num_points, 2         sampling_grid_l_ = sampling_grids[level_id]         # batch_size*n...

[View in documentation](modular_rt_detr_v2.py_docs.md)

### `sampling_grids`

Occurrences: 7

Context: ...80, 8, 12, 2]     if method == "default":         sampling_grids = 2 * sampling_locations - 1     elif method == "...

[View in documentation](modular_rt_detr_v2.py_docs.md)

### `sampling_idx`

Occurrences: 2

Context: ...eries * num_points_list[level_id], 2)             sampling_idx = (                 torch.arange(sampling_coord.s...

[View in documentation](modular_rt_detr_v2.py_docs.md)

### `sampling_locations`

Occurrences: 7

Context: ...ue: Tensor,     value_spatial_shapes: Tensor,     sampling_locations: Tensor,     attention_weights: Tensor,     num_p...

[View in documentation](modular_rt_detr_v2.py_docs.md)

### `sampling_offsets`

Occurrences: 6

Context: ...dth in value_spatial_shapes], dim=-1)     )     # sampling_offsets [8, 480, 8, 12, 2]     if method == "default":   ...

[View in documentation](modular_rt_detr_v2.py_docs.md)

### `sampling_value_l_`

Occurrences: 5

Context: ...oints         if method == "default":             sampling_value_l_ = nn.functional.grid_sample(                 valu...

[View in documentation](modular_rt_detr_v2.py_docs.md)

### `sampling_value_list`

Occurrences: 3

Context: ...sampling_grids.split(num_points_list, dim=-2)     sampling_value_list = []     for level_id, (height, width) in enumera...

[View in documentation](modular_rt_detr_v2.py_docs.md)

### `sequence_length`

Occurrences: 3

Context: ...ries, _ = hidden_states.shape         batch_size, sequence_length, _ = encoder_hidden_states.shape         if not i...

[View in documentation](modular_rt_detr_v2.py_docs.md)

### `spatial_shapes`

Occurrences: 5

Context: ...r] = None,         reference_points=None,         spatial_shapes=None,         spatial_shapes_list=None,         l...

[View in documentation](modular_rt_detr_v2.py_docs.md)

### `spatial_shapes_list`

Occurrences: 2

Context: ...points=None,         spatial_shapes=None,         spatial_shapes_list=None,         level_start_index=None,         out...

[View in documentation](modular_rt_detr_v2.py_docs.md)

### `sub_configs`

Occurrences: 1

Context: ...   ```     """      model_type = "rt_detr_v2"     sub_configs = {"backbone_config": AutoConfig}     layer_types...

[View in documentation](modular_rt_detr_v2.py_docs.md)

### `super`

Occurrences: 5

Context: ...     self.decoder_method = decoder_method         super().__init__(is_encoder_decoder=is_encoder_decoder,...

[View in documentation](modular_rt_detr_v2.py_docs.md)

### `tie_encoder_decoder`

Occurrences: 1

Context: ...ecoder=is_encoder_decoder, **kwargs)         self.tie_encoder_decoder = True   def multi_scale_deformable_attention_v2(...

[View in documentation](modular_rt_detr_v2.py_docs.md)

### `torch`

Occurrences: 15

Context: ...port warnings from typing import Optional  import torch import torch.nn.functional as F from torch import...

[View in documentation](modular_rt_detr_v2.py_docs.md)

### `torch.nn.functional`

Occurrences: 1

Context: ... from typing import Optional  import torch import torch.nn.functional as F from torch import Tensor, nn  from ...config...

[View in documentation](modular_rt_detr_v2.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...corresponding pretrained weights from the timm or transformers library. If `use_pretrained_backbone`            ...

[View in documentation](modular_rt_detr_v2.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.01):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         ini...

[View in documentation](modular_rt_detr_v2.py_docs.md)

### `typing`

Occurrences: 1

Context: ...mitations under the License. import warnings from typing import Optional  import torch import torch.nn.fun...

[View in documentation](modular_rt_detr_v2.py_docs.md)

### `use_focal_loss`

Occurrences: 4

Context: ...ou loss of used by the Hungarian Matcher.         use_focal_loss (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](modular_rt_detr_v2.py_docs.md)

### `use_pretrained_backbone`

Occurrences: 8

Context: ...bone to use when `backbone_config` is `None`. If `use_pretrained_backbone` is `True`, this             will load the corres...

[View in documentation](modular_rt_detr_v2.py_docs.md)

### `use_timm_backbone`

Occurrences: 6

Context: ... use pretrained weights for the backbone.         use_timm_backbone (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](modular_rt_detr_v2.py_docs.md)

### `value_l_`

Occurrences: 3

Context: ...size*num_heads, hidden_dim, height, width         value_l_ = value_list[level_id].reshape(batch_size * num_h...

[View in documentation](modular_rt_detr_v2.py_docs.md)

### `value_list`

Occurrences: 2

Context: ...levels, num_points = sampling_locations.shape     value_list = (         value.permute(0, 2, 3, 1)         .fl...

[View in documentation](modular_rt_detr_v2.py_docs.md)

### `value_proj`

Occurrences: 2

Context: ...um_heads * self.n_levels * n_points)         self.value_proj = nn.Linear(config.d_model, config.d_model)      ...

[View in documentation](modular_rt_detr_v2.py_docs.md)

### `value_spatial_shapes`

Occurrences: 3

Context: ...e_deformable_attention_v2(     value: Tensor,     value_spatial_shapes: Tensor,     sampling_locations: Tensor,     atte...

[View in documentation](modular_rt_detr_v2.py_docs.md)

### `verify_backbone_config_arguments`

Occurrences: 2

Context: ...logging from ...utils.backbone_utils import (     verify_backbone_config_arguments, ) from ..auto import CONFIG_MAPPING, AutoConfig ...

[View in documentation](modular_rt_detr_v2.py_docs.md)

### `warnings`

Occurrences: 2

Context: ...sions and # limitations under the License. import warnings from typing import Optional  import torch import ...

[View in documentation](modular_rt_detr_v2.py_docs.md)

### `weight_loss_bbox`

Occurrences: 4

Context: ...ifocal loss in the object detection loss.         weight_loss_bbox (`float`, *optional*, defaults to 5.0):          ...

[View in documentation](modular_rt_detr_v2.py_docs.md)

### `weight_loss_giou`

Occurrences: 4

Context: ...ng box loss in the object detection loss.         weight_loss_giou (`float`, *optional*, defaults to 2.0):          ...

[View in documentation](modular_rt_detr_v2.py_docs.md)

### `weight_loss_vfl`

Occurrences: 4

Context: ...ter gamma used to compute the focal loss.         weight_loss_vfl (`float`, *optional*, defaults to 1.0):          ...

[View in documentation](modular_rt_detr_v2.py_docs.md)

### `with_box_refine`

Occurrences: 4

Context: ...ne, automatic generate anchor is applied.         with_box_refine (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](modular_rt_detr_v2.py_docs.md)

