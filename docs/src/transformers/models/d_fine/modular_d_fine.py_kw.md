# Keywords: modular_d_fine.py

**File**: `src/transformers/models/d_fine/modular_d_fine.py`
**Keywords extracted**: 286

---

## Keyword Index

### `ACT2CLS`

Occurrences: 2

Context: ...initialization as init from ...activations import ACT2CLS from ...configuration_utils import PreTrainedConf...

[View in documentation](modular_d_fine.py_docs.md)

### `AutoBackbone`

Occurrences: 1

Context: ...*):             Keyword arguments to be passed to AutoBackbone when loading from a checkpoint             e.g. `...

[View in documentation](modular_d_fine.py_docs.md)

### `AutoConfig`

Occurrences: 2

Context: ...nfig_arguments from ..auto import CONFIG_MAPPING, AutoConfig from ..rt_detr.modeling_rt_detr import (     RTDe...

[View in documentation](modular_d_fine.py_docs.md)

### `AutoImageProcessor`

Occurrences: 2

Context: ...t load_image         >>> from transformers import AutoImageProcessor, DFineForObjectDetection          >>> url = "http...

[View in documentation](modular_d_fine.py_docs.md)

### `CONFIG_MAPPING`

Occurrences: 3

Context: ...rify_backbone_config_arguments from ..auto import CONFIG_MAPPING, AutoConfig from ..rt_detr.modeling_rt_detr impor...

[View in documentation](modular_d_fine.py_docs.md)

### `DFineCSPRepLayer`

Occurrences: 3

Context: ..._channels, out_channels, 1, 1, padding=0)   class DFineCSPRepLayer(nn.Module):     """     Cross Stage Partial (CSP)...

[View in documentation](modular_d_fine.py_docs.md)

### `DFineConfig`

Occurrences: 15

Context: ...e cannot re-write args after initialization class DFineConfig(PreTrainedConfig):     """     This is the config...

[View in documentation](modular_d_fine.py_docs.md)

### `DFineConvNormLayer`

Occurrences: 13

Context: ...res + quality_score         return scores   class DFineConvNormLayer(RTDetrConvNormLayer):     def __init__(         s...

[View in documentation](modular_d_fine.py_docs.md)

### `DFineDecoder`

Occurrences: 3

Context: ...  if isinstance(module, (DFineForObjectDetection, DFineDecoder)):             if module.class_embed is not None:...

[View in documentation](modular_d_fine.py_docs.md)

### `DFineDecoderLayer`

Occurrences: 3

Context: ...dden_states)         return hidden_states   class DFineDecoderLayer(RTDetrDecoderLayer):     def __init__(self, confi...

[View in documentation](modular_d_fine.py_docs.md)

### `DFineDecoderOutput`

Occurrences: 3

Context: ..._queries, -1)         return pred_corners   class DFineDecoderOutput(RTDetrDecoderOutput):     pass   class DFineDecod...

[View in documentation](modular_d_fine.py_docs.md)

### `DFineEncoder`

Occurrences: 2

Context: ...t_features)         return input_features   class DFineEncoder(RTDetrEncoder):     pass   class DFineHybridEncod...

[View in documentation](modular_d_fine.py_docs.md)

### `DFineForObjectDetection`

Occurrences: 5

Context: ...probability value.         if isinstance(module, (DFineForObjectDetection, DFineDecoder)):             if module.class_embe...

[View in documentation](modular_d_fine.py_docs.md)

### `DFineGate`

Occurrences: 3

Context: ...         return output, attention_weights   class DFineGate(nn.Module):     def __init__(self, d_model: int):...

[View in documentation](modular_d_fine.py_docs.md)

### `DFineHybridEncoder`

Occurrences: 2

Context: ...el self.decoder_input_proj         self.encoder = DFineHybridEncoder(config=config)         num_backbone_outs = len(co...

[View in documentation](modular_d_fine.py_docs.md)

### `DFineIntegral`

Occurrences: 2

Context: ...orm_(module.denoising_class_embed.weight)   class DFineIntegral(nn.Module):     """     A static layer that calcu...

[View in documentation](modular_d_fine.py_docs.md)

### `DFineLQE`

Occurrences: 3

Context: ...le.gate.weight, 0)          if isinstance(module, DFineLQE):             init.constant_(module.reg_conf.laye...

[View in documentation](modular_d_fine.py_docs.md)

### `DFineMLP`

Occurrences: 5

Context: ...= config.layer_scale         self.pre_bbox_head = DFineMLP(config.hidden_size, config.hidden_size, 4, 3)    ...

[View in documentation](modular_d_fine.py_docs.md)

### `DFineMLPPredictionHead`

Occurrences: 1

Context: ... = torch.cat(values, 0)     return values   class DFineMLPPredictionHead(RTDetrMLPPredictionHead):     pass   def distance...

[View in documentation](modular_d_fine.py_docs.md)

### `DFineModel`

Occurrences: 5

Context: ...iguration class to store the configuration of a [`DFineModel`]. It is used to instantiate a D-FINE     model a...

[View in documentation](modular_d_fine.py_docs.md)

### `DFineMultiscaleDeformableAttention`

Occurrences: 3

Context: ...)         self.tie_encoder_decoder = True   class DFineMultiscaleDeformableAttention(nn.Module):     def __init__(self, config: DFineC...

[View in documentation](modular_d_fine.py_docs.md)

### `DFinePreTrainedModel`

Occurrences: 3

Context: ...oss_attn_weights)          return outputs   class DFinePreTrainedModel(RTDetrPreTrainedModel):     @torch.no_grad()     ...

[View in documentation](modular_d_fine.py_docs.md)

### `DFineRepNCSPELAN4`

Occurrences: 3

Context: ...en_state_2)         return hidden_state_3   class DFineRepNCSPELAN4(nn.Module):     def __init__(self, config: DFineC...

[View in documentation](modular_d_fine.py_docs.md)

### `DFineRepVggBlock`

Occurrences: 2

Context: ...adding,             bias=False,         )   class DFineRepVggBlock(RTDetrRepVggBlock):     def __init__(self, config...

[View in documentation](modular_d_fine.py_docs.md)

### `DFineSCDown`

Occurrences: 2

Context: ..._features)         return merged_features   class DFineSCDown(nn.Module):     def __init__(self, config: DFineC...

[View in documentation](modular_d_fine.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 Baidu Inc and The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](modular_d_fine.py_docs.md)

### `HybridEncoder`

Occurrences: 1

Context: ...,         backbone_kwargs=None,         # encoder HybridEncoder         encoder_hidden_dim=256,         encoder_i...

[View in documentation](modular_d_fine.py_docs.md)

### `LayerNorm`

Occurrences: 2

Context: ...(2 * d_model, 2 * d_model)         self.norm = nn.LayerNorm(d_model)      def forward(self, second_residual: ...

[View in documentation](modular_d_fine.py_docs.md)

### `ModuleList`

Occurrences: 12

Context: ...requires_grad=False)         self.lqe_layers = nn.ModuleList([DFineLQE(config) for _ in range(config.decoder_l...

[View in documentation](modular_d_fine.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ...import ACT2CLS from ...configuration_utils import PreTrainedConfig from ...image_transforms import corners_to_center...

[View in documentation](modular_d_fine.py_docs.md)

### `ValueError`

Occurrences: 4

Context: ...!= self.num_feature_levels:                 raise ValueError(                     f"Length of decoder_n_points...

[View in documentation](modular_d_fine.py_docs.md)

### `__init__`

Occurrences: 32

Context: ...heads": "encoder_attention_heads",     }      def __init__(         self,         initializer_range=0.01,   ...

[View in documentation](modular_d_fine.py_docs.md)

### `_init_weights`

Occurrences: 1

Context: ...etrPreTrainedModel):     @torch.no_grad()     def _init_weights(self, module):         """Initialize the weights"...

[View in documentation](modular_d_fine.py_docs.md)

### `activation_dropout`

Occurrences: 5

Context: ...        The ratio for all dropout layers.         activation_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](modular_d_fine.py_docs.md)

### `activation_fn`

Occurrences: 1

Context: ... # Fully Connected         hidden_states_2 = self.activation_fn(self.fc1(hidden_states))         hidden_states_2 ...

[View in documentation](modular_d_fine.py_docs.md)

### `activation_function`

Occurrences: 5

Context: ... `"silu"` and `"gelu_new"` are supported.         activation_function (`str`, *optional*, defaults to `"silu"`):       ...

[View in documentation](modular_d_fine.py_docs.md)

### `all_cross_attentions`

Occurrences: 4

Context: ...attns = () if output_attentions else None         all_cross_attentions = () if (output_attentions and encoder_hidden_sta...

[View in documentation](modular_d_fine.py_docs.md)

### `all_hidden_states`

Occurrences: 5

Context: ...= inputs_embeds          # decoder layers         all_hidden_states = () if output_hidden_states else None         al...

[View in documentation](modular_d_fine.py_docs.md)

### `all_self_attns`

Occurrences: 4

Context: ...es = () if output_hidden_states else None         all_self_attns = () if output_attentions else None         all_c...

[View in documentation](modular_d_fine.py_docs.md)

### `anchor_image_size`

Occurrences: 4

Context: ...decoder should be learned during training         anchor_image_size (`tuple[int, int]`, *optional*):             Heig...

[View in documentation](modular_d_fine.py_docs.md)

### `attention_dropout`

Occurrences: 4

Context: ... `"silu"` and `"gelu_new"` are supported.         attention_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](modular_d_fine.py_docs.md)

### `attention_mask`

Occurrences: 4

Context: ...elf,         hidden_states: torch.Tensor,         attention_mask: Optional[torch.Tensor] = None,         reference...

[View in documentation](modular_d_fine.py_docs.md)

### `attention_weights`

Occurrences: 9

Context: ...self.d_model, self.total_points * 2)         self.attention_weights = nn.Linear(self.d_model, self.total_points)     ...

[View in documentation](modular_d_fine.py_docs.md)

### `attribute_map`

Occurrences: 1

Context: ...ig}     layer_types = ["basic", "bottleneck"]     attribute_map = {         "hidden_size": "d_model",         "nu...

[View in documentation](modular_d_fine.py_docs.md)

### `auxiliary_loss`

Occurrences: 4

Context: ... informing if focal focal should be used.         auxiliary_loss (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](modular_d_fine.py_docs.md)

### `backbone_config`

Occurrences: 16

Context: ...n used by the batch normalization layers.         backbone_config (`Dict`, *optional*, defaults to `RTDetrResNetCon...

[View in documentation](modular_d_fine.py_docs.md)

### `backbone_kwargs`

Occurrences: 6

Context: ...tch normalization layers in the backbone.         backbone_kwargs (`dict`, *optional*):             Keyword argumen...

[View in documentation](modular_d_fine.py_docs.md)

### `backbone_model_type`

Occurrences: 4

Context: ...t `HGNet-V2` backbone."             )             backbone_model_type = "hgnet_v2"             config_class = CONFIG_MA...

[View in documentation](modular_d_fine.py_docs.md)

### `backbone_utils`

Occurrences: 1

Context: ...t is_torchdynamo_compiling, logging from ...utils.backbone_utils import verify_backbone_config_arguments from ..au...

[View in documentation](modular_d_fine.py_docs.md)

### `batch_norm_eps`

Occurrences: 6

Context: ...n used by the layer normalization layers.         batch_norm_eps (`float`, *optional*, defaults to 1e-05):        ...

[View in documentation](modular_d_fine.py_docs.md)

### `batch_size`

Occurrences: 15

Context: ...  ) -> tuple[torch.Tensor, torch.Tensor]:         batch_size, num_queries, _ = hidden_states.shape         bat...

[View in documentation](modular_d_fine.py_docs.md)

### `bbox_embed`

Occurrences: 12

Context: ...onstant_(layer.bias, bias)              if module.bbox_embed is not None:                 for layer in module....

[View in documentation](modular_d_fine.py_docs.md)

### `bottom_right_x`

Occurrences: 2

Context: ...tance[..., 1]) * (points[..., 3] / reg_scale)     bottom_right_x = points[..., 0] + (0.5 * reg_scale + distance[.....

[View in documentation](modular_d_fine.py_docs.md)

### `bottom_right_y`

Occurrences: 2

Context: ...tance[..., 2]) * (points[..., 2] / reg_scale)     bottom_right_y = points[..., 1] + (0.5 * reg_scale + distance[.....

[View in documentation](modular_d_fine.py_docs.md)

### `box_noise_scale`

Occurrences: 4

Context: ...ls to which random noise should be added.         box_noise_scale (`float`, *optional*, defaults to 1.0):          ...

[View in documentation](modular_d_fine.py_docs.md)

### `class_embed`

Occurrences: 13

Context: ...er to initialize biases for `enc_score_head` and `class_embed`.             If `None`, `prior_prob` computed as...

[View in documentation](modular_d_fine.py_docs.md)

### `config_class`

Occurrences: 4

Context: ...     backbone_model_type = "hgnet_v2"             config_class = CONFIG_MAPPING[backbone_model_type]            ...

[View in documentation](modular_d_fine.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...s init from ...activations import ACT2CLS from ...configuration_utils import PreTrainedConfig from ...image_transforms ...

[View in documentation](modular_d_fine.py_docs.md)

### `conv_dim`

Occurrences: 3

Context: ...on * config.encoder_hidden_dim // 2)         self.conv_dim = conv3_dim // 2         self.conv1 = DFineConvNo...

[View in documentation](modular_d_fine.py_docs.md)

### `corners_to_center_format`

Occurrences: 2

Context: ... PreTrainedConfig from ...image_transforms import corners_to_center_format from ...utils import is_torchdynamo_compiling, lo...

[View in documentation](modular_d_fine.py_docs.md)

### `cross_attentions`

Occurrences: 1

Context: ...           attentions=all_self_attns,             cross_attentions=all_cross_attentions,         )   class DFineMode...

[View in documentation](modular_d_fine.py_docs.md)

### `cross_attn_weights`

Occurrences: 3

Context: ... hidden_states          # Cross-Attention         cross_attn_weights = None         hidden_states = hidden_states if p...

[View in documentation](modular_d_fine.py_docs.md)

### `d_fine`

Occurrences: 1

Context: ...he Weighting Function.     """      model_type = "d_fine"     sub_configs = {"backbone_config": AutoConfig...

[View in documentation](modular_d_fine.py_docs.md)

### `d_model`

Occurrences: 25

Context: ...sion size of RepVGGBlock and CSPRepLayer.         d_model (`int`, *optional*, defaults to 256):            ...

[View in documentation](modular_d_fine.py_docs.md)

### `decoder_activation_function`

Occurrences: 4

Context: ...tention layer in the Transformer decoder.         decoder_activation_function (`str`, *optional*, defaults to `"relu"`):       ...

[View in documentation](modular_d_fine.py_docs.md)

### `decoder_attention_heads`

Occurrences: 10

Context: ...6):             Number of decoder layers.         decoder_attention_heads (`int`, *optional*, defaults to 8):             N...

[View in documentation](modular_d_fine.py_docs.md)

### `decoder_ffn_dim`

Occurrences: 4

Context: ...ulti level features dimension for decoder         decoder_ffn_dim (`int`, *optional*, defaults to 1024):           ...

[View in documentation](modular_d_fine.py_docs.md)

### `decoder_in_channels`

Occurrences: 8

Context: ...0):             Number of object queries.         decoder_in_channels (`list`, *optional*, defaults to `[256, 256, 256]...

[View in documentation](modular_d_fine.py_docs.md)

### `decoder_input_proj`

Occurrences: 8

Context: ...        super().__init__(config)         del self.decoder_input_proj         self.encoder = DFineHybridEncoder(config=...

[View in documentation](modular_d_fine.py_docs.md)

### `decoder_layer`

Occurrences: 2

Context: ...ach = F.sigmoid(reference_points)          for i, decoder_layer in enumerate(self.layers):             ref_points...

[View in documentation](modular_d_fine.py_docs.md)

### `decoder_layers`

Occurrences: 11

Context: ...l for each attention head in the decoder.         decoder_layers (`int`, *optional*, defaults to 6):             N...

[View in documentation](modular_d_fine.py_docs.md)

### `decoder_method`

Occurrences: 7

Context: ...ffset scale used in deformable attention.         decoder_method (`str`, *optional*, defaults to `"default"`):    ...

[View in documentation](modular_d_fine.py_docs.md)

### `decoder_n_points`

Occurrences: 9

Context: ...      The number of input feature levels.         decoder_n_points (`int`, *optional*, defaults to 4):             T...

[View in documentation](modular_d_fine.py_docs.md)

### `decoder_offset_scale`

Occurrences: 5

Context: ...rs in the Location Quality Estimator MLP.         decoder_offset_scale (`float`, *optional*, defaults to 0.5):          ...

[View in documentation](modular_d_fine.py_docs.md)

### `default_dtype`

Occurrences: 2

Context: ...(module.sampling_offsets.weight, 0.0)             default_dtype = torch.get_default_dtype()             thetas = ...

[View in documentation](modular_d_fine.py_docs.md)

### `denoising_class_embed`

Occurrences: 2

Context: ...ght_embedding.weight)         if hasattr(module, "denoising_class_embed") and self.config.num_denoising > 0:             ...

[View in documentation](modular_d_fine.py_docs.md)

### `depth_mult`

Occurrences: 6

Context: ...  of the bounding box refinement process.         depth_mult (`float`, *optional*, defaults to 1.0):          ...

[View in documentation](modular_d_fine.py_docs.md)

### `distance2bbox`

Occurrences: 2

Context: ...corners_undetach                 inter_ref_bbox = distance2bbox(                     ref_points_initial, self.int...

[View in documentation](modular_d_fine.py_docs.md)

### `downsample_convs`

Occurrences: 2

Context: ...(fpn_layer)          # bottom-up pan         self.downsample_convs = nn.ModuleList()         self.pan_blocks = nn.Mo...

[View in documentation](modular_d_fine.py_docs.md)

### `downsample_in_bottleneck`

Occurrences: 1

Context: ... downsample_in_first_stage=False,                 downsample_in_bottleneck=False,                 out_features=None,        ...

[View in documentation](modular_d_fine.py_docs.md)

### `downsample_in_first_stage`

Occurrences: 1

Context: ...               hidden_act="relu",                 downsample_in_first_stage=False,                 downsample_in_bottleneck=F...

[View in documentation](modular_d_fine.py_docs.md)

### `each`

Occurrences: 8

Context: ...ts to `[8, 16, 32]`):             Strides used in each feature map.         encoder_layers (`int`, *opti...

[View in documentation](modular_d_fine.py_docs.md)

### `embedding_size`

Occurrences: 1

Context: ...(                 num_channels=3,                 embedding_size=64,                 hidden_sizes=[256, 512, 1024,...

[View in documentation](modular_d_fine.py_docs.md)

### `enc_score_head`

Occurrences: 3

Context: ...by the bias initializer to initialize biases for `enc_score_head` and `class_embed`.             If `None`, `prior...

[View in documentation](modular_d_fine.py_docs.md)

### `encode_proj_layers`

Occurrences: 7

Context: ...vations inside the fully connected layer.         encode_proj_layers (`list[int]`, *optional*, defaults to `[2]`):    ...

[View in documentation](modular_d_fine.py_docs.md)

### `encoder_activation_function`

Occurrences: 4

Context: ... used to create the positional encodings.         encoder_activation_function (`str`, *optional*, defaults to `"gelu"`):       ...

[View in documentation](modular_d_fine.py_docs.md)

### `encoder_attention_heads`

Occurrences: 5

Context: ...ten named feed-forward) layer in decoder.         encoder_attention_heads (`int`, *optional*, defaults to 8):             N...

[View in documentation](modular_d_fine.py_docs.md)

### `encoder_attention_mask`

Occurrences: 5

Context: ...en_states: Optional[torch.Tensor] = None,         encoder_attention_mask: Optional[torch.Tensor] = None,         output_at...

[View in documentation](modular_d_fine.py_docs.md)

### `encoder_attn`

Occurrences: 2

Context: ...attention module with d-fine version         self.encoder_attn = DFineMultiscaleDeformableAttention(config=confi...

[View in documentation](modular_d_fine.py_docs.md)

### `encoder_attn_layer_norm`

Occurrences: 1

Context: ...way = DFineGate(config.d_model)          del self.encoder_attn_layer_norm      def forward(         self,         hidden_st...

[View in documentation](modular_d_fine.py_docs.md)

### `encoder_ffn_dim`

Occurrences: 4

Context: ...otal of layers to be used by the encoder.         encoder_ffn_dim (`int`, *optional*, defaults to 1024):           ...

[View in documentation](modular_d_fine.py_docs.md)

### `encoder_hidden_dim`

Occurrences: 18

Context: ...be specified if `backbone_config` is set.         encoder_hidden_dim (`int`, *optional*, defaults to 256):            ...

[View in documentation](modular_d_fine.py_docs.md)

### `encoder_hidden_states`

Occurrences: 11

Context: ...r] = None,         reference_points=None,         encoder_hidden_states=None,         spatial_shapes=None,         spatia...

[View in documentation](modular_d_fine.py_docs.md)

### `encoder_in_channels`

Occurrences: 5

Context: ...imension of the layers in hybrid encoder.         encoder_in_channels (`list`, *optional*, defaults to `[512, 1024, 204...

[View in documentation](modular_d_fine.py_docs.md)

### `encoder_layers`

Occurrences: 4

Context: ...        Strides used in each feature map.         encoder_layers (`int`, *optional*, defaults to 1):             T...

[View in documentation](modular_d_fine.py_docs.md)

### `eos_coefficient`

Occurrences: 4

Context: ... focal loss in the object detection loss.         eos_coefficient (`float`, *optional*, defaults to 0.0001):       ...

[View in documentation](modular_d_fine.py_docs.md)

### `eval_idx`

Occurrences: 16

Context: ...ject' class in the object detection loss.         eval_idx (`int`, *optional*, defaults to -1):             ...

[View in documentation](modular_d_fine.py_docs.md)

### `eval_size`

Occurrences: 6

Context: ... `"silu"` and `"gelu_new"` are supported.         eval_size (`tuple[int, int]`, *optional*):             Heig...

[View in documentation](modular_d_fine.py_docs.md)

### `feat_strides`

Occurrences: 7

Context: ...  Multi level features input for encoder.         feat_strides (`list[int]`, *optional*, defaults to `[8, 16, 32...

[View in documentation](modular_d_fine.py_docs.md)

### `final_layer_norm`

Occurrences: 1

Context: ...es + hidden_states_2         hidden_states = self.final_layer_norm(hidden_states.clamp(min=-65504, max=65504))      ...

[View in documentation](modular_d_fine.py_docs.md)

### `focal_loss_alpha`

Occurrences: 4

Context: ...ss at each decoder layer) are to be used.         focal_loss_alpha (`float`, *optional*, defaults to 0.75):         ...

[View in documentation](modular_d_fine.py_docs.md)

### `focal_loss_gamma`

Occurrences: 4

Context: ...ter alpha used to compute the focal loss.         focal_loss_gamma (`float`, *optional*, defaults to 2.0):          ...

[View in documentation](modular_d_fine.py_docs.md)

### `forward`

Occurrences: 16

Context: ...Dimension of the "intermediate" (often named feed-forward) layer in decoder.         encoder_attention_head...

[View in documentation](modular_d_fine.py_docs.md)

### `fpn_blocks`

Occurrences: 2

Context: ...self.lateral_convs = nn.ModuleList()         self.fpn_blocks = nn.ModuleList()         for _ in range(len(self...

[View in documentation](modular_d_fine.py_docs.md)

### `fpn_layer`

Occurrences: 2

Context: ...blocks = round(3 * config.depth_mult)             fpn_layer = DFineRepNCSPELAN4(config, numb_blocks=num_block...

[View in documentation](modular_d_fine.py_docs.md)

### `freeze_backbone_batch_norms`

Occurrences: 4

Context: ...rom the transformers             library.         freeze_backbone_batch_norms (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](modular_d_fine.py_docs.md)

### `from_dict`

Occurrences: 1

Context: ..._type]             backbone_config = config_class.from_dict(backbone_config)          verify_backbone_config_...

[View in documentation](modular_d_fine.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...         >>> image_processor = AutoImageProcessor.from_pretrained("ustc-community/dfine-xlarge-coco")         >>> m...

[View in documentation](modular_d_fine.py_docs.md)

### `gate_input`

Occurrences: 2

Context: ...en_states: torch.Tensor) -> torch.Tensor:         gate_input = torch.cat([second_residual, hidden_states], dim...

[View in documentation](modular_d_fine.py_docs.md)

### `gelu_new`

Occurrences: 3

Context: ...g, `"gelu"`,             `"relu"`, `"silu"` and `"gelu_new"` are supported.         activation_function (`st...

[View in documentation](modular_d_fine.py_docs.md)

### `get_default_dtype`

Occurrences: 1

Context: ...ts.weight, 0.0)             default_dtype = torch.get_default_dtype()             thetas = torch.arange(module.n_head...

[View in documentation](modular_d_fine.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ..._scale_deformable_attention_v2   logger = logging.get_logger(__name__)   # TODO: Attribute map assignment logi...

[View in documentation](modular_d_fine.py_docs.md)

### `grid_init`

Occurrences: 8

Context: ...ath.pi / module.n_heads             )             grid_init = torch.stack([thetas.cos(), thetas.sin()], -1)  ...

[View in documentation](modular_d_fine.py_docs.md)

### `head_dim`

Occurrences: 2

Context: ...num_feature_levels})."                 )          head_dim = self.d_model // self.decoder_attention_heads   ...

[View in documentation](modular_d_fine.py_docs.md)

### `hidden_act`

Occurrences: 1

Context: ...         layer_type="bottleneck",                 hidden_act="relu",                 downsample_in_first_stage...

[View in documentation](modular_d_fine.py_docs.md)

### `hidden_channels`

Occurrences: 10

Context: ...s: int):         super().__init__(config)         hidden_channels = in_channels         self.conv1 = DFineConvNormL...

[View in documentation](modular_d_fine.py_docs.md)

### `hidden_dim`

Occurrences: 2

Context: ...n.Module):     def __init__(self, input_dim: int, hidden_dim: int, output_dim: int, num_layers: int, act: str ...

[View in documentation](modular_d_fine.py_docs.md)

### `hidden_dims`

Occurrences: 3

Context: ...__()         self.num_layers = num_layers         hidden_dims = [hidden_dim] * (num_layers - 1)         input_d...

[View in documentation](modular_d_fine.py_docs.md)

### `hidden_expansion`

Occurrences: 5

Context: ...ion and             feed-forward modules.         hidden_expansion (`float`, *optional*, defaults to 1.0):          ...

[View in documentation](modular_d_fine.py_docs.md)

### `hidden_size`

Occurrences: 8

Context: ...ic", "bottleneck"]     attribute_map = {         "hidden_size": "d_model",         "num_attention_heads": "enco...

[View in documentation](modular_d_fine.py_docs.md)

### `hidden_sizes`

Occurrences: 1

Context: ...               embedding_size=64,                 hidden_sizes=[256, 512, 1024, 2048],                 depths=[3...

[View in documentation](modular_d_fine.py_docs.md)

### `hidden_state`

Occurrences: 3

Context: ...self.conv3 = nn.Identity()      def forward(self, hidden_state: torch.Tensor) -> torch.Tensor:         hidden_st...

[View in documentation](modular_d_fine.py_docs.md)

### `hidden_states`

Occurrences: 43

Context: ...ention_v2      def forward(         self,         hidden_states: torch.Tensor,         attention_mask: Optional[t...

[View in documentation](modular_d_fine.py_docs.md)

### `image_processor`

Occurrences: 3

Context: ...         >>> image = load_image(url)          >>> image_processor = AutoImageProcessor.from_pretrained("ustc-commun...

[View in documentation](modular_d_fine.py_docs.md)

### `image_transforms`

Occurrences: 1

Context: ...nfiguration_utils import PreTrainedConfig from ...image_transforms import corners_to_center_format from ...utils imp...

[View in documentation](modular_d_fine.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...   >>> import torch         >>> from transformers.image_utils import load_image         >>> from transformers i...

[View in documentation](modular_d_fine.py_docs.md)

### `in_channels`

Occurrences: 16

Context: ...channels)         decoder_input_proj = []         in_channels = config.decoder_in_channels[-1]         for _ in...

[View in documentation](modular_d_fine.py_docs.md)

### `in_dim`

Occurrences: 2

Context: ...im]         self.layers = nn.ModuleList(nn.Linear(in_dim, out_dim) for in_dim, out_dim in zip(input_dims, ...

[View in documentation](modular_d_fine.py_docs.md)

### `initial_reference_points`

Occurrences: 7

Context: ...      intermediate_predicted_corners = ()         initial_reference_points = ()          output_detach = pred_corners_undeta...

[View in documentation](modular_d_fine.py_docs.md)

### `initialization`

Occurrences: 3

Context: ...tional as F from torch import nn  from ... import initialization as init from ...activations import ACT2CLS from ....

[View in documentation](modular_d_fine.py_docs.md)

### `initializer_bias_prior_prob`

Occurrences: 6

Context: ...zer for initializing all weight matrices.         initializer_bias_prior_prob (`float`, *optional*):             The prior prob...

[View in documentation](modular_d_fine.py_docs.md)

### `initializer_range`

Occurrences: 5

Context: ...Config`] for more information.      Args:         initializer_range (`float`, *optional*, defaults to 0.01):         ...

[View in documentation](modular_d_fine.py_docs.md)

### `input_dim`

Occurrences: 2

Context: ...class DFineMLP(nn.Module):     def __init__(self, input_dim: int, hidden_dim: int, output_dim: int, num_layer...

[View in documentation](modular_d_fine.py_docs.md)

### `input_dims`

Occurrences: 2

Context: ...en_dims = [hidden_dim] * (num_layers - 1)         input_dims = [input_dim] + hidden_dims         output_dims =...

[View in documentation](modular_d_fine.py_docs.md)

### `input_features`

Occurrences: 8

Context: ...dim, 1, 1, activation=act)      def forward(self, input_features: torch.Tensor) -> torch.Tensor:         # Split i...

[View in documentation](modular_d_fine.py_docs.md)

### `inputs_embeds`

Occurrences: 3

Context: ...,         reference_points: torch.Tensor,         inputs_embeds: torch.Tensor,         spatial_shapes,         le...

[View in documentation](modular_d_fine.py_docs.md)

### `inter_ref_bbox`

Occurrences: 3

Context: ...t_detach) + pred_corners_undetach                 inter_ref_bbox = distance2bbox(                     ref_points_i...

[View in documentation](modular_d_fine.py_docs.md)

### `intermediate_hidden_states`

Occurrences: 1

Context: ...     last_hidden_state=hidden_states,             intermediate_hidden_states=intermediate,             intermediate_logits=int...

[View in documentation](modular_d_fine.py_docs.md)

### `intermediate_logits`

Occurrences: 8

Context: ...       intermediate_reference_points = ()         intermediate_logits = ()         intermediate_predicted_corners = () ...

[View in documentation](modular_d_fine.py_docs.md)

### `intermediate_predicted_corners`

Occurrences: 7

Context: ...nts = ()         intermediate_logits = ()         intermediate_predicted_corners = ()         initial_reference_points = ()       ...

[View in documentation](modular_d_fine.py_docs.md)

### `intermediate_reference_points`

Occurrences: 8

Context: ...None) else None         intermediate = ()         intermediate_reference_points = ()         intermediate_logits = ()         int...

[View in documentation](modular_d_fine.py_docs.md)

### `inverse_sigmoid`

Occurrences: 2

Context: ...RTDetrPreTrainedModel,     RTDetrRepVggBlock,     inverse_sigmoid, ) from ..rt_detr_v2.modeling_rt_detr_v2 import m...

[View in documentation](modular_d_fine.py_docs.md)

### `is_encoder_decoder`

Occurrences: 4

Context: ... the predictions from the previous layer.         is_encoder_decoder (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](modular_d_fine.py_docs.md)

### `is_torchdynamo_compiling`

Occurrences: 2

Context: ...ort corners_to_center_format from ...utils import is_torchdynamo_compiling, logging from ...utils.backbone_utils import veri...

[View in documentation](modular_d_fine.py_docs.md)

### `kernel_size`

Occurrences: 8

Context: ...    conv = nn.Conv2d(in_channels, config.d_model, kernel_size=1, bias=False)                 batchnorm = nn.Bat...

[View in documentation](modular_d_fine.py_docs.md)

### `label_noise_ratio`

Occurrences: 4

Context: ...ies to be used for contrastive denoising.         label_noise_ratio (`float`, *optional*, defaults to 0.5):          ...

[View in documentation](modular_d_fine.py_docs.md)

### `last_hidden_state`

Occurrences: 1

Context: ...)          return DFineDecoderOutput(             last_hidden_state=hidden_states,             intermediate_hidden_st...

[View in documentation](modular_d_fine.py_docs.md)

### `lateral_convs`

Occurrences: 2

Context: ...oj_layers))])         # top-down fpn         self.lateral_convs = nn.ModuleList()         self.fpn_blocks = nn.Mo...

[View in documentation](modular_d_fine.py_docs.md)

### `lateral_layer`

Occurrences: 2

Context: ...ge(len(self.in_channels) - 1, 0, -1):             lateral_layer = DFineConvNormLayer(config, self.encoder_hidden_...

[View in documentation](modular_d_fine.py_docs.md)

### `layer_norm_eps`

Occurrences: 4

Context: ...s + 1)` while initializing model weights.         layer_norm_eps (`float`, *optional*, defaults to 1e-05):        ...

[View in documentation](modular_d_fine.py_docs.md)

### `layer_scale`

Occurrences: 7

Context: ... stack while still training later layers.         layer_scale (`float`, *optional*, defaults to `1.0`):        ...

[View in documentation](modular_d_fine.py_docs.md)

### `layer_type`

Occurrences: 1

Context: ...             depths=[3, 4, 6, 3],                 layer_type="bottleneck",                 hidden_act="relu", ...

[View in documentation](modular_d_fine.py_docs.md)

### `layer_types`

Occurrences: 1

Context: ...sub_configs = {"backbone_config": AutoConfig}     layer_types = ["basic", "bottleneck"]     attribute_map = {  ...

[View in documentation](modular_d_fine.py_docs.md)

### `learn_initial_query`

Occurrences: 5

Context: ... noise to be added to the bounding boxes.         learn_initial_query (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](modular_d_fine.py_docs.md)

### `left_values`

Occurrences: 2

Context: ...upper_bound1 + 1) ** (2 / (max_num_bins - 2))     left_values = [-((step) ** i) + 1 for i in range(max_num_bins...

[View in documentation](modular_d_fine.py_docs.md)

### `level_start_index`

Occurrences: 1

Context: ...ds: torch.Tensor,         spatial_shapes,         level_start_index=None,         spatial_shapes_list=None,         o...

[View in documentation](modular_d_fine.py_docs.md)

### `load_image`

Occurrences: 2

Context: ...         >>> from transformers.image_utils import load_image         >>> from transformers import AutoImagePro...

[View in documentation](modular_d_fine.py_docs.md)

### `logits`

Occurrences: 5

Context: ...d[i](hidden_states)                 # Add initial logits and reference points with pre-bbox head          ...

[View in documentation](modular_d_fine.py_docs.md)

### `loss`

Occurrences: 17

Context: ....0):             The relative weight of the class loss used by the Hungarian Matcher.         matcher_bb...

[View in documentation](modular_d_fine.py_docs.md)

### `lqe_hidden_dim`

Occurrences: 5

Context: ...consider from each corner's distribution.         lqe_hidden_dim (`int`, *optional*, defaults to 64):             ...

[View in documentation](modular_d_fine.py_docs.md)

### `lqe_layers`

Occurrences: 7

Context: ...Location Quality Estimator (LQE) network.         lqe_layers (`int`, *optional*, defaults to 2):             N...

[View in documentation](modular_d_fine.py_docs.md)

### `masked_fill`

Occurrences: 1

Context: ...ntion_mask is not None:             value = value.masked_fill(~attention_mask[..., None], float(0))          sa...

[View in documentation](modular_d_fine.py_docs.md)

### `matcher_alpha`

Occurrences: 4

Context: ...tecture has an encoder decoder structure.         matcher_alpha (`float`, *optional*, defaults to 0.25):         ...

[View in documentation](modular_d_fine.py_docs.md)

### `matcher_bbox_cost`

Occurrences: 4

Context: ...class loss used by the Hungarian Matcher.         matcher_bbox_cost (`float`, *optional*, defaults to 5.0):          ...

[View in documentation](modular_d_fine.py_docs.md)

### `matcher_class_cost`

Occurrences: 4

Context: ...eter gamma used by the Hungarian Matcher.         matcher_class_cost (`float`, *optional*, defaults to 2.0):          ...

[View in documentation](modular_d_fine.py_docs.md)

### `matcher_gamma`

Occurrences: 4

Context: ...eter alpha used by the Hungarian Matcher.         matcher_gamma (`float`, *optional*, defaults to 2.0):          ...

[View in documentation](modular_d_fine.py_docs.md)

### `matcher_giou_cost`

Occurrences: 4

Context: ...g box loss used by the Hungarian Matcher.         matcher_giou_cost (`float`, *optional*, defaults to 2.0):          ...

[View in documentation](modular_d_fine.py_docs.md)

### `math`

Occurrences: 5

Context: ...sions and # limitations under the License. import math from typing import Any, Optional  import torch im...

[View in documentation](modular_d_fine.py_docs.md)

### `max_num_bins`

Occurrences: 22

Context: ...odel capacity after the evaluation layer.         max_num_bins (`int`, *optional*, defaults to 32):             ...

[View in documentation](modular_d_fine.py_docs.md)

### `memory_mask`

Occurrences: 1

Context: ...one,         encoder_attention_mask=None,         memory_mask=None,         output_attentions=None,         ret...

[View in documentation](modular_d_fine.py_docs.md)

### `merged_features`

Occurrences: 4

Context: ...split_features.extend([branch1, branch2])         merged_features = torch.cat(split_features, 1)         merged_fea...

[View in documentation](modular_d_fine.py_docs.md)

### `model_type`

Occurrences: 2

Context: ...er bounds of the Weighting Function.     """      model_type = "d_fine"     sub_configs = {"backbone_config": ...

[View in documentation](modular_d_fine.py_docs.md)

### `modeling_rt_detr`

Occurrences: 1

Context: ... import CONFIG_MAPPING, AutoConfig from ..rt_detr.modeling_rt_detr import (     RTDetrConvNormLayer,     RTDetrDecod...

[View in documentation](modular_d_fine.py_docs.md)

### `ms_deformable_attn_core`

Occurrences: 2

Context: ...ar(self.d_model, self.total_points)          self.ms_deformable_attn_core = multi_scale_deformable_attention_v2      def fo...

[View in documentation](modular_d_fine.py_docs.md)

### `multi_scale_deformable_attention_v2`

Occurrences: 2

Context: ...d, ) from ..rt_detr_v2.modeling_rt_detr_v2 import multi_scale_deformable_attention_v2   logger = logging.get_logger(__name__)   # TODO:...

[View in documentation](modular_d_fine.py_docs.md)

### `n_heads`

Occurrences: 9

Context: ...       self.d_model = config.d_model         self.n_heads = config.decoder_attention_heads         self.n_l...

[View in documentation](modular_d_fine.py_docs.md)

### `n_levels`

Occurrences: 4

Context: ...ads = config.decoder_attention_heads         self.n_levels = config.num_feature_levels         self.offset_s...

[View in documentation](modular_d_fine.py_docs.md)

### `n_points`

Occurrences: 4

Context: ...coder_method = config.decoder_method         self.n_points = config.decoder_n_points          if isinstance(...

[View in documentation](modular_d_fine.py_docs.md)

### `new_reference_points`

Occurrences: 3

Context: ...s with inverse sigmoid refinement                 new_reference_points = F.sigmoid(self.pre_bbox_head(output[0]) + inver...

[View in documentation](modular_d_fine.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...reTrainedModel(RTDetrPreTrainedModel):     @torch.no_grad()     def _init_weights(self, module):         ""...

[View in documentation](modular_d_fine.py_docs.md)

### `normalize_before`

Occurrences: 4

Context: ...king             into account the stride.         normalize_before (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](modular_d_fine.py_docs.md)

### `num_attention_heads`

Occurrences: 1

Context: ...ap = {         "hidden_size": "d_model",         "num_attention_heads": "encoder_attention_heads",     }      def __ini...

[View in documentation](modular_d_fine.py_docs.md)

### `num_backbone_outs`

Occurrences: 3

Context: ...coder = DFineHybridEncoder(config=config)         num_backbone_outs = len(config.decoder_in_channels)         decoder...

[View in documentation](modular_d_fine.py_docs.md)

### `num_blocks`

Occurrences: 8

Context: ...DFineConfig, in_channels: int, out_channels: int, num_blocks: int, expansion: float = 1.0     ):         super...

[View in documentation](modular_d_fine.py_docs.md)

### `num_boxes`

Occurrences: 6

Context: ...points (`torch.Tensor`):             (batch_size, num_boxes, 4) or (num_boxes, 4) format, representing [x_cen...

[View in documentation](modular_d_fine.py_docs.md)

### `num_channels`

Occurrences: 1

Context: ...  backbone_config = config_class(                 num_channels=3,                 embedding_size=64,            ...

[View in documentation](modular_d_fine.py_docs.md)

### `num_denoising`

Occurrences: 5

Context: ...ut ratio for the attention probabilities.         num_denoising (`int`, *optional*, defaults to 100):            ...

[View in documentation](modular_d_fine.py_docs.md)

### `num_feature_levels`

Occurrences: 9

Context: ...ten named feed-forward) layer in decoder.         num_feature_levels (`int`, *optional*, defaults to 3):             T...

[View in documentation](modular_d_fine.py_docs.md)

### `num_fpn_stages`

Occurrences: 1

Context: ...hannels = config.encoder_in_channels         self.num_fpn_stages = len(self.in_channels) - 1         self.feat_str...

[View in documentation](modular_d_fine.py_docs.md)

### `num_head`

Occurrences: 1

Context: ...elf.integral = DFineIntegral(config)         self.num_head = config.decoder_attention_heads         self.up ...

[View in documentation](modular_d_fine.py_docs.md)

### `num_labels`

Occurrences: 4

Context: ...one`, `prior_prob` computed as `prior_prob = 1 / (num_labels + 1)` while initializing model weights.         l...

[View in documentation](modular_d_fine.py_docs.md)

### `num_layers`

Occurrences: 5

Context: ...input_dim: int, hidden_dim: int, output_dim: int, num_layers: int, act: str = "relu"):         super().__init_...

[View in documentation](modular_d_fine.py_docs.md)

### `num_points_list`

Occurrences: 11

Context: ...  if isinstance(self.n_points, list):             num_points_list = self.n_points         else:             num_poi...

[View in documentation](modular_d_fine.py_docs.md)

### `num_points_scale`

Occurrences: 6

Context: ...   self.num_points_list = num_points_list         num_points_scale = [1 / n for n in self.num_points_list for _ in r...

[View in documentation](modular_d_fine.py_docs.md)

### `num_pred`

Occurrences: 2

Context: ...(config.layer_scale * config.hidden_size)         num_pred = config.decoder_layers         self.class_embed ...

[View in documentation](modular_d_fine.py_docs.md)

### `num_queries`

Occurrences: 9

Context: ...ion of the layers exclude hybrid encoder.         num_queries (`int`, *optional*, defaults to 300):            ...

[View in documentation](modular_d_fine.py_docs.md)

### `numb_blocks`

Occurrences: 5

Context: ...t__(self, config: DFineConfig, act: str = "silu", numb_blocks: int = 3):         super().__init__()         con...

[View in documentation](modular_d_fine.py_docs.md)

### `offset_normalizer`

Occurrences: 4

Context: ...  if reference_points.shape[-1] == 2:             offset_normalizer = torch.tensor(spatial_shapes)             offset...

[View in documentation](modular_d_fine.py_docs.md)

### `offset_scale`

Occurrences: 2

Context: ...n_levels = config.num_feature_levels         self.offset_scale = config.decoder_offset_scale         self.decode...

[View in documentation](modular_d_fine.py_docs.md)

### `out_channels`

Occurrences: 11

Context: ...g: DFineConfig,         in_channels: int,         out_channels: int,         kernel_size: int,         stride: i...

[View in documentation](modular_d_fine.py_docs.md)

### `out_dim`

Occurrences: 2

Context: ...    self.layers = nn.ModuleList(nn.Linear(in_dim, out_dim) for in_dim, out_dim in zip(input_dims, output_di...

[View in documentation](modular_d_fine.py_docs.md)

### `out_features`

Occurrences: 1

Context: ...  downsample_in_bottleneck=False,                 out_features=None,                 out_indices=[2, 3, 4],     ...

[View in documentation](modular_d_fine.py_docs.md)

### `out_indices`

Occurrences: 2

Context: ...hen loading from a checkpoint             e.g. `{'out_indices': (0, 1, 2, 3)}`. Cannot be specified if `backbon...

[View in documentation](modular_d_fine.py_docs.md)

### `out_strides`

Occurrences: 1

Context: ...idden_dim for _ in self.in_channels]         self.out_strides = self.feat_strides          # encoder transforme...

[View in documentation](modular_d_fine.py_docs.md)

### `output_attentions`

Occurrences: 14

Context: ...tion_mask: Optional[torch.Tensor] = None,         output_attentions: Optional[bool] = False,     ) -> tuple[torch.Ten...

[View in documentation](modular_d_fine.py_docs.md)

### `output_detach`

Occurrences: 3

Context: ...()         initial_reference_points = ()          output_detach = pred_corners_undetach = 0          project = we...

[View in documentation](modular_d_fine.py_docs.md)

### `output_dim`

Occurrences: 2

Context: ...f __init__(self, input_dim: int, hidden_dim: int, output_dim: int, num_layers: int, act: str = "relu"):       ...

[View in documentation](modular_d_fine.py_docs.md)

### `output_dims`

Occurrences: 2

Context: ...   input_dims = [input_dim] + hidden_dims         output_dims = hidden_dims + [output_dim]         self.layers ...

[View in documentation](modular_d_fine.py_docs.md)

### `output_hidden_states`

Occurrences: 8

Context: ...x=None,         spatial_shapes_list=None,         output_hidden_states=None,         encoder_attention_mask=None,       ...

[View in documentation](modular_d_fine.py_docs.md)

### `pan_blocks`

Occurrences: 2

Context: ...f.downsample_convs = nn.ModuleList()         self.pan_blocks = nn.ModuleList()         for _ in range(len(self...

[View in documentation](modular_d_fine.py_docs.md)

### `position_embeddings`

Occurrences: 6

Context: ...elf,         hidden_states: torch.Tensor,         position_embeddings: Optional[torch.Tensor] = None,         reference...

[View in documentation](modular_d_fine.py_docs.md)

### `positional_encoding_temperature`

Occurrences: 6

Context: ...ojected layers to be used in the encoder.         positional_encoding_temperature (`int`, *optional*, defaults to 10000):          ...

[View in documentation](modular_d_fine.py_docs.md)

### `post_init`

Occurrences: 1

Context: ...e weights and apply final processing         self.post_init()      def forward(**super_kwargs):         r""" ...

[View in documentation](modular_d_fine.py_docs.md)

### `post_process_object_detection`

Occurrences: 1

Context: ...ize[::-1]])         >>> results = image_processor.post_process_object_detection(outputs, threshold=0.9, target_sizes=target_sizes...

[View in documentation](modular_d_fine.py_docs.md)

### `pre_bbox_head`

Occurrences: 2

Context: ...elf.layer_scale = config.layer_scale         self.pre_bbox_head = DFineMLP(config.hidden_size, config.hidden_size...

[View in documentation](modular_d_fine.py_docs.md)

### `pred_boxes`

Occurrences: 1

Context: ...        [1, 300, 80]          >>> boxes = outputs.pred_boxes         >>> list(boxes.shape)         [1, 300, 4]...

[View in documentation](modular_d_fine.py_docs.md)

### `pred_corners`

Occurrences: 18

Context: ...bins = config.max_num_bins      def forward(self, pred_corners: torch.Tensor, project: torch.Tensor) -> torch.Te...

[View in documentation](modular_d_fine.py_docs.md)

### `pred_corners_undetach`

Occurrences: 3

Context: ...al_reference_points = ()          output_detach = pred_corners_undetach = 0          project = weighting_function(self.ma...

[View in documentation](modular_d_fine.py_docs.md)

### `prior_prob`

Occurrences: 8

Context: ..._head` and `class_embed`.             If `None`, `prior_prob` computed as `prior_prob = 1 / (num_labels + 1)` ...

[View in documentation](modular_d_fine.py_docs.md)

### `prob_topk`

Occurrences: 3

Context: ...ength, 4, self.max_num_bins + 1), dim=-1)         prob_topk, _ = prob.topk(self.top_prob_values, dim=-1)     ...

[View in documentation](modular_d_fine.py_docs.md)

### `quality_score`

Occurrences: 2

Context: ...topk.mean(dim=-1, keepdim=True)], dim=-1)         quality_score = self.reg_conf(stat.reshape(batch_size, length, ...

[View in documentation](modular_d_fine.py_docs.md)

### `query_pos_embed`

Occurrences: 2

Context: ...nput = ref_points_detach.unsqueeze(2)             query_pos_embed = self.query_pos_head(ref_points_detach).clamp(mi...

[View in documentation](modular_d_fine.py_docs.md)

### `query_pos_head`

Occurrences: 1

Context: ...h.unsqueeze(2)             query_pos_embed = self.query_pos_head(ref_points_detach).clamp(min=-10, max=10)        ...

[View in documentation](modular_d_fine.py_docs.md)

### `ref_points_detach`

Occurrences: 5

Context: ...lf.max_num_bins, self.up, self.reg_scale)         ref_points_detach = F.sigmoid(reference_points)          for i, dec...

[View in documentation](modular_d_fine.py_docs.md)

### `ref_points_initial`

Occurrences: 3

Context: ...verse_sigmoid(ref_points_detach))                 ref_points_initial = new_reference_points.detach()              # Re...

[View in documentation](modular_d_fine.py_docs.md)

### `ref_points_input`

Occurrences: 2

Context: ...oder_layer in enumerate(self.layers):             ref_points_input = ref_points_detach.unsqueeze(2)             quer...

[View in documentation](modular_d_fine.py_docs.md)

### `reference_points`

Occurrences: 15

Context: ...tion_mask: Optional[torch.Tensor] = None,         reference_points=None,         encoder_hidden_states=None,        ...

[View in documentation](modular_d_fine.py_docs.md)

### `reg_conf`

Occurrences: 4

Context: ...ule, DFineLQE):             init.constant_(module.reg_conf.layers[-1].bias, 0)             init.constant_(mo...

[View in documentation](modular_d_fine.py_docs.md)

### `reg_scale`

Occurrences: 27

Context: ...ed localization but increase computation.         reg_scale (`float`, *optional*, defaults to 4.0):          ...

[View in documentation](modular_d_fine.py_docs.md)

### `register_buffer`

Occurrences: 1

Context: ...f.num_points_list for _ in range(n)]         self.register_buffer("num_points_scale", torch.tensor(num_points_scale...

[View in documentation](modular_d_fine.py_docs.md)

### `requires_grad`

Occurrences: 2

Context: ... = nn.Parameter(torch.tensor([config.reg_scale]), requires_grad=False)         self.max_num_bins = config.max_num...

[View in documentation](modular_d_fine.py_docs.md)

### `return_dict`

Occurrences: 5

Context: ...ask=None,         output_attentions=None,         return_dict=None,     ) -> DFineDecoderOutput:         output...

[View in documentation](modular_d_fine.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...       >>> inputs = image_processor(images=image, return_tensors="pt")          >>> # forward pass         >>> out...

[View in documentation](modular_d_fine.py_docs.md)

### `right_values`

Occurrences: 2

Context: ...for i in range(max_num_bins // 2 - 1, 0, -1)]     right_values = [(step) ** i - 1 for i in range(1, max_num_bins...

[View in documentation](modular_d_fine.py_docs.md)

### `rt_detr`

Occurrences: 1

Context: ...m ..auto import CONFIG_MAPPING, AutoConfig from ..rt_detr.modeling_rt_detr import (     RTDetrConvNormLayer...

[View in documentation](modular_d_fine.py_docs.md)

### `sampling_locations`

Occurrences: 3

Context: ...reshape(1, 1, 1, self.n_levels, 1, 2)             sampling_locations = (                 reference_points.reshape(batc...

[View in documentation](modular_d_fine.py_docs.md)

### `sampling_offsets`

Occurrences: 10

Context: ...n_heads * sum(self.num_points_list)          self.sampling_offsets = nn.Linear(self.d_model, self.total_points * 2) ...

[View in documentation](modular_d_fine.py_docs.md)

### `scaled_dim`

Occurrences: 3

Context: ...x         self.model = DFineModel(config)         scaled_dim = round(config.layer_scale * config.hidden_size) ...

[View in documentation](modular_d_fine.py_docs.md)

### `second_residual`

Occurrences: 3

Context: ...rm = nn.LayerNorm(d_model)      def forward(self, second_residual: torch.Tensor, hidden_states: torch.Tensor) -> to...

[View in documentation](modular_d_fine.py_docs.md)

### `self_attn`

Occurrences: 1

Context: ...        hidden_states_2, self_attn_weights = self.self_attn(             hidden_states=hidden_states,        ...

[View in documentation](modular_d_fine.py_docs.md)

### `self_attn_layer_norm`

Occurrences: 1

Context: ...es + hidden_states_2         hidden_states = self.self_attn_layer_norm(hidden_states)         residual = hidden_states  ...

[View in documentation](modular_d_fine.py_docs.md)

### `self_attn_weights`

Occurrences: 2

Context: ...        # Self Attention         hidden_states_2, self_attn_weights = self.self_attn(             hidden_states=hidde...

[View in documentation](modular_d_fine.py_docs.md)

### `sequence_length`

Occurrences: 4

Context: ...ries, _ = hidden_states.shape         batch_size, sequence_length, _ = encoder_hidden_states.shape          if not ...

[View in documentation](modular_d_fine.py_docs.md)

### `spatial_shapes`

Occurrences: 10

Context: ...None,         encoder_hidden_states=None,         spatial_shapes=None,         spatial_shapes_list=None,     ) -> ...

[View in documentation](modular_d_fine.py_docs.md)

### `spatial_shapes_list`

Occurrences: 8

Context: ...states=None,         spatial_shapes=None,         spatial_shapes_list=None,     ) -> tuple[torch.Tensor, torch.Tensor]:...

[View in documentation](modular_d_fine.py_docs.md)

### `split_features`

Occurrences: 4

Context: ...into two branches after first convolution         split_features = list(self.conv1(input_features).split((self.con...

[View in documentation](modular_d_fine.py_docs.md)

### `stat_features`

Occurrences: 5

Context: ... self.act = ACT2CLS[act]()      def forward(self, stat_features: torch.Tensor) -> torch.Tensor:         for i, la...

[View in documentation](modular_d_fine.py_docs.md)

### `sub_configs`

Occurrences: 1

Context: ... Function.     """      model_type = "d_fine"     sub_configs = {"backbone_config": AutoConfig}     layer_types...

[View in documentation](modular_d_fine.py_docs.md)

### `super_kwargs`

Occurrences: 2

Context: ...ssing         self.post_init()      def forward(**super_kwargs):         r"""         Example:          ```pytho...

[View in documentation](modular_d_fine.py_docs.md)

### `target_sizes`

Occurrences: 3

Context: ...l VOC format (xmin, ymin, xmax, ymax)         >>> target_sizes = torch.tensor([image.size[::-1]])         >>> re...

[View in documentation](modular_d_fine.py_docs.md)

### `tie_encoder_decoder`

Occurrences: 1

Context: ...ecoder=is_encoder_decoder, **kwargs)         self.tie_encoder_decoder = True   class DFineMultiscaleDeformableAttention...

[View in documentation](modular_d_fine.py_docs.md)

### `top_left_x`

Occurrences: 2

Context: ...eight]     """     reg_scale = abs(reg_scale)     top_left_x = points[..., 0] - (0.5 * reg_scale + distance[.....

[View in documentation](modular_d_fine.py_docs.md)

### `top_left_y`

Occurrences: 2

Context: ...tance[..., 0]) * (points[..., 2] / reg_scale)     top_left_y = points[..., 1] - (0.5 * reg_scale + distance[.....

[View in documentation](modular_d_fine.py_docs.md)

### `top_prob_values`

Occurrences: 8

Context: ...depth while maintaining its architecture.         top_prob_values (`int`, *optional*, defaults to 4):             N...

[View in documentation](modular_d_fine.py_docs.md)

### `torch`

Occurrences: 66

Context: ...ort math from typing import Any, Optional  import torch import torch.nn.functional as F from torch import...

[View in documentation](modular_d_fine.py_docs.md)

### `torch.nn.functional`

Occurrences: 1

Context: ... typing import Any, Optional  import torch import torch.nn.functional as F from torch import nn  from ... import initia...

[View in documentation](modular_d_fine.py_docs.md)

### `total_points`

Occurrences: 3

Context: ...points_scale, dtype=torch.float32))          self.total_points = self.n_heads * sum(self.num_points_list)       ...

[View in documentation](modular_d_fine.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...corresponding pretrained weights from the timm or transformers library. If `use_pretrained_backbone`            ...

[View in documentation](modular_d_fine.py_docs.md)

### `transformers.image_utils`

Occurrences: 1

Context: ...`python         >>> import torch         >>> from transformers.image_utils import load_image         >>> from transformers i...

[View in documentation](modular_d_fine.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.01):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         ini...

[View in documentation](modular_d_fine.py_docs.md)

### `typing`

Occurrences: 1

Context: ...# limitations under the License. import math from typing import Any, Optional  import torch import torch.n...

[View in documentation](modular_d_fine.py_docs.md)

### `use_focal_loss`

Occurrences: 4

Context: ...ou loss of used by the Hungarian Matcher.         use_focal_loss (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](modular_d_fine.py_docs.md)

### `use_pretrained_backbone`

Occurrences: 8

Context: ...bone to use when `backbone_config` is `None`. If `use_pretrained_backbone` is `True`, this             will load the corres...

[View in documentation](modular_d_fine.py_docs.md)

### `use_return_dict`

Occurrences: 1

Context: ..._dict if return_dict is not None else self.config.use_return_dict          if inputs_embeds is not None:           ...

[View in documentation](modular_d_fine.py_docs.md)

### `use_timm_backbone`

Occurrences: 6

Context: ... use pretrained weights for the backbone.         use_timm_backbone (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](modular_d_fine.py_docs.md)

### `verify_backbone_config_arguments`

Occurrences: 2

Context: ...ling, logging from ...utils.backbone_utils import verify_backbone_config_arguments from ..auto import CONFIG_MAPPING, AutoConfig fro...

[View in documentation](modular_d_fine.py_docs.md)

### `weight_embedding`

Occurrences: 2

Context: ....zeros_(module.bias)          if hasattr(module, "weight_embedding") and self.config.learn_initial_query:           ...

[View in documentation](modular_d_fine.py_docs.md)

### `weight_loss_bbox`

Occurrences: 4

Context: ...ifocal loss in the object detection loss.         weight_loss_bbox (`float`, *optional*, defaults to 5.0):          ...

[View in documentation](modular_d_fine.py_docs.md)

### `weight_loss_ddf`

Occurrences: 4

Context: ...zation loss in the object detection loss.         weight_loss_ddf (`float`, *optional*, defaults to 1.5):          ...

[View in documentation](modular_d_fine.py_docs.md)

### `weight_loss_fgl`

Occurrences: 4

Context: ...ed IoU loss in the object detection loss.         weight_loss_fgl (`float`, *optional*, defaults to 0.15):         ...

[View in documentation](modular_d_fine.py_docs.md)

### `weight_loss_giou`

Occurrences: 4

Context: ...ng box loss in the object detection loss.         weight_loss_giou (`float`, *optional*, defaults to 2.0):          ...

[View in documentation](modular_d_fine.py_docs.md)

### `weight_loss_vfl`

Occurrences: 4

Context: ...ter gamma used to compute the focal loss.         weight_loss_vfl (`float`, *optional*, defaults to 1.0):          ...

[View in documentation](modular_d_fine.py_docs.md)

### `weighting_function`

Occurrences: 2

Context: ...ch = pred_corners_undetach = 0          project = weighting_function(self.max_num_bins, self.up, self.reg_scale)      ...

[View in documentation](modular_d_fine.py_docs.md)

### `with_box_refine`

Occurrences: 4

Context: ...ne, automatic generate anchor is applied.         with_box_refine (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](modular_d_fine.py_docs.md)

### `x_center`

Occurrences: 2

Context: ...boxes, 4) or (num_boxes, 4) format, representing [x_center, y_center, width, height]         distance (`torc...

[View in documentation](modular_d_fine.py_docs.md)

### `xavier_uniform_`

Occurrences: 4

Context: ...ior_prob) / prior_prob))                     init.xavier_uniform_(layer.weight)                     init.constant_(...

[View in documentation](modular_d_fine.py_docs.md)

### `y_center`

Occurrences: 2

Context: ...or (num_boxes, 4) format, representing [x_center, y_center, width, height]         distance (`torch.Tensor`)...

[View in documentation](modular_d_fine.py_docs.md)

### `zeros_like`

Occurrences: 1

Context: ...  values = [-upper_bound2] + left_values + [torch.zeros_like(up[0][None])] + right_values + [upper_bound2]    ...

[View in documentation](modular_d_fine.py_docs.md)

