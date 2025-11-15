# Keywords: modular_edgetam.py

**File**: `src/transformers/models/edgetam/modular_edgetam.py`
**Keywords extracted**: 98

---

## Keyword Index

### `AutoConfig`

Occurrences: 3

Context: ...o_docstring, ) from ..auto import CONFIG_MAPPING, AutoConfig   # fix this in modular if True:     from transfo...

[View in documentation](modular_edgetam.py_docs.md)

### `AutoModel`

Occurrences: 1

Context: ...ed to instantiate the backbone using             `AutoModel.from_config`.         backbone_channel_list (`Lis...

[View in documentation](modular_edgetam.py_docs.md)

### `CONFIG_MAPPING`

Occurrences: 2

Context: ...import (     auto_docstring, ) from ..auto import CONFIG_MAPPING, AutoConfig   # fix this in modular if True:     ...

[View in documentation](modular_edgetam.py_docs.md)

### `EdgeTAM`

Occurrences: 3

Context: ...ation to that of SAM 2.1 Hiera-tiny     [facebook/EdgeTAM](https://huggingface.co/facebook/EdgeTAM) archite...

[View in documentation](modular_edgetam.py_docs.md)

### `EdgeTamAttention`

Occurrences: 1

Context: ...Output(Sam2VisionEncoderOutput):     pass   class EdgeTamAttention(Sam2Attention):     pass   class EdgeTamTwoWayAtt...

[View in documentation](modular_edgetam.py_docs.md)

### `EdgeTamConfig`

Occurrences: 2

Context: ...erConfig(Sam2MaskDecoderConfig):     pass   class EdgeTamConfig(Sam2Config):     pass   class EdgeTamLayerNorm(Sa...

[View in documentation](modular_edgetam.py_docs.md)

### `EdgeTamFeedForward`

Occurrences: 1

Context: ...Block(Sam2TwoWayAttentionBlock):     pass   class EdgeTamFeedForward(Sam2FeedForward):     pass   @auto_docstring clas...

[View in documentation](modular_edgetam.py_docs.md)

### `EdgeTamLayerNorm`

Occurrences: 1

Context: ...class EdgeTamConfig(Sam2Config):     pass   class EdgeTamLayerNorm(Sam2LayerNorm):     pass   class EdgeTamVisionEnc...

[View in documentation](modular_edgetam.py_docs.md)

### `EdgeTamMaskDecoderConfig`

Occurrences: 2

Context: ...Config(Sam2PromptEncoderConfig):     pass   class EdgeTamMaskDecoderConfig(Sam2MaskDecoderConfig):     pass   class EdgeTamC...

[View in documentation](modular_edgetam.py_docs.md)

### `EdgeTamModel`

Occurrences: 3

Context: ...ights(self, module)         if isinstance(module, EdgeTamModel):             if module.no_memory_embedding is no...

[View in documentation](modular_edgetam.py_docs.md)

### `EdgeTamPreTrainedModel`

Occurrences: 2

Context: ...am2FeedForward):     pass   @auto_docstring class EdgeTamPreTrainedModel(Sam2PreTrainedModel):     @torch.no_grad()     de...

[View in documentation](modular_edgetam.py_docs.md)

### `EdgeTamPromptEncoderConfig`

Occurrences: 2

Context: ..._range         super().__init__(**kwargs)   class EdgeTamPromptEncoderConfig(Sam2PromptEncoderConfig):     pass   class EdgeTa...

[View in documentation](modular_edgetam.py_docs.md)

### `EdgeTamTwoWayAttentionBlock`

Occurrences: 1

Context: ...EdgeTamAttention(Sam2Attention):     pass   class EdgeTamTwoWayAttentionBlock(Sam2TwoWayAttentionBlock):     pass   class EdgeT...

[View in documentation](modular_edgetam.py_docs.md)

### `EdgeTamVisionConfig`

Occurrences: 3

Context: ...ling_timm_wrapper import TimmWrapperModel   class EdgeTamVisionConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](modular_edgetam.py_docs.md)

### `EdgeTamVisionEncoderOutput`

Occurrences: 3

Context: ...EdgeTamLayerNorm(Sam2LayerNorm):     pass   class EdgeTamVisionEncoderOutput(Sam2VisionEncoderOutput):     pass   class EdgeTa...

[View in documentation](modular_edgetam.py_docs.md)

### `EdgeTamVisionModel`

Occurrences: 3

Context: ...iguration class to store the configuration of a [`EdgeTamVisionModel`]. It is used to instantiate a SAM     vision enc...

[View in documentation](modular_edgetam.py_docs.md)

### `FloatTensor`

Occurrences: 1

Context: ...       self,         pixel_values: Optional[torch.FloatTensor] = None,         **kwargs: Unpack[TransformersKwa...

[View in documentation](modular_edgetam.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...tf-8 # Copyright 2025 The Meta AI Authors and The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](modular_edgetam.py_docs.md)

### `NotImplementedError`

Occurrences: 2

Context: ...    def get_input_embeddings(self):         raise NotImplementedError("Can't get input embeddings from timm wrapper mod...

[View in documentation](modular_edgetam.py_docs.md)

### `Optional`

Occurrences: 2

Context: ...e. """PyTorch SAM 2 model."""  from typing import Optional, Union  import torch import torch.utils.checkpoin...

[View in documentation](modular_edgetam.py_docs.md)

### `PreTrainedConfig`

Occurrences: 5

Context: ...zation as init from ...configuration_utils import PreTrainedConfig from ...modeling_utils import PreTrainedModel fro...

[View in documentation](modular_edgetam.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ...rt PreTrainedConfig from ...modeling_utils import PreTrainedModel from ...processing_utils import Unpack from ...ut...

[View in documentation](modular_edgetam.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch SAM 2 model."""  from typing import Optional, Uni...

[View in documentation](modular_edgetam.py_docs.md)

### `Sam2Config`

Occurrences: 2

Context: ...ransformers.models.sam2.configuration_sam2 import Sam2Config, Sam2MaskDecoderConfig, Sam2PromptEncoderConfig f...

[View in documentation](modular_edgetam.py_docs.md)

### `TimmWrapperModel`

Occurrences: 3

Context: ....models.timm_wrapper.modeling_timm_wrapper import TimmWrapperModel   class EdgeTamVisionConfig(PreTrainedConfig):   ...

[View in documentation](modular_edgetam.py_docs.md)

### `TransformersKwargs`

Occurrences: 2

Context: ...onModel, ) from transformers.utils.generic import TransformersKwargs, check_model_inputs  from ... import initializati...

[View in documentation](modular_edgetam.py_docs.md)

### `Unpack`

Occurrences: 2

Context: ...t PreTrainedModel from ...processing_utils import Unpack from ...utils import (     auto_docstring, ) from...

[View in documentation](modular_edgetam.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...       if pixel_values is None:             raise ValueError("You have to specify pixel_values")          # Fo...

[View in documentation](modular_edgetam.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...    "backbone_config": AutoConfig,     }      def __init__(         self,         backbone_config=None,     ...

[View in documentation](modular_edgetam.py_docs.md)

### `_init_weights`

Occurrences: 2

Context: ...am2PreTrainedModel):     @torch.no_grad()     def _init_weights(self, module):         PreTrainedModel._init_weig...

[View in documentation](modular_edgetam.py_docs.md)

### `auto_docstring`

Occurrences: 3

Context: ...ng_utils import Unpack from ...utils import (     auto_docstring, ) from ..auto import CONFIG_MAPPING, AutoConfig ...

[View in documentation](modular_edgetam.py_docs.md)

### `backbone_channel_list`

Occurrences: 7

Context: ...sing             `AutoModel.from_config`.         backbone_channel_list (`List[int]`, *optional*, defaults to `[384, 192,...

[View in documentation](modular_edgetam.py_docs.md)

### `backbone_config`

Occurrences: 13

Context: ...Config`] for more information.      Args:         backbone_config (`Union[dict, "PreTrainedConfig"]`, *optional*): ...

[View in documentation](modular_edgetam.py_docs.md)

### `backbone_feature_sizes`

Occurrences: 7

Context: ...t of channel dimensions for the backbone.         backbone_feature_sizes (`List[List[int]]`, *optional*, defaults to `[[25...

[View in documentation](modular_edgetam.py_docs.md)

### `backbone_output`

Occurrences: 2

Context: ...ues")          # Forward through backbone         backbone_output = self.backbone(pixel_values)         intermediat...

[View in documentation](modular_edgetam.py_docs.md)

### `base_config_key`

Occurrences: 1

Context: ...r initializing all weight matrices.      """      base_config_key = "vision_config"     model_type = "edgetam_visio...

[View in documentation](modular_edgetam.py_docs.md)

### `check_model_inputs`

Occurrences: 2

Context: ...sformers.utils.generic import TransformersKwargs, check_model_inputs  from ... import initialization as init from ...c...

[View in documentation](modular_edgetam.py_docs.md)

### `config_class`

Occurrences: 1

Context: ... ) class EdgeTamVisionModel(Sam2VisionModel):     config_class = EdgeTamVisionConfig     main_input_name = "pixe...

[View in documentation](modular_edgetam.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...s  from ... import initialization as init from ...configuration_utils import PreTrainedConfig from ...modeling_utils im...

[View in documentation](modular_edgetam.py_docs.md)

### `custom_intro`

Occurrences: 1

Context: ...odule.no_memory_embedding)   @auto_docstring(     custom_intro="""     The vision model from EdgeTAM without any...

[View in documentation](modular_edgetam.py_docs.md)

### `edgetam_vision_model`

Occurrences: 1

Context: ...se_config_key = "vision_config"     model_type = "edgetam_vision_model"     sub_configs = {         "backbone_config": A...

[View in documentation](modular_edgetam.py_docs.md)

### `features_only`

Occurrences: 1

Context: ...n1k",                 model_args={"in_chans": 3, "features_only": True, "out_indices": [0, 1, 2, 3]},            ...

[View in documentation](modular_edgetam.py_docs.md)

### `forward`

Occurrences: 1

Context: ...rapper model")      @check_model_inputs()     def forward(         self,         pixel_values: Optional[tor...

[View in documentation](modular_edgetam.py_docs.md)

### `fpn_hidden_size`

Occurrences: 4

Context: ...es of the feature maps from the backbone.         fpn_hidden_size (`int`, *optional*, defaults to 256):            ...

[View in documentation](modular_edgetam.py_docs.md)

### `fpn_hidden_states`

Occurrences: 5

Context: ...den_state in intermediate_hidden_states]          fpn_hidden_states, fpn_position_encoding = self.neck(intermediate_h...

[View in documentation](modular_edgetam.py_docs.md)

### `fpn_kernel_size`

Occurrences: 4

Context: ...         The hidden dimension of the FPN.         fpn_kernel_size (`int`, *optional*, defaults to 1):             T...

[View in documentation](modular_edgetam.py_docs.md)

### `fpn_padding`

Occurrences: 4

Context: ... stride for the convolutions in the neck.         fpn_padding (`int`, *optional*, defaults to 0):             T...

[View in documentation](modular_edgetam.py_docs.md)

### `fpn_position_encoding`

Occurrences: 5

Context: ...ediate_hidden_states]          fpn_hidden_states, fpn_position_encoding = self.neck(intermediate_hidden_states)         #...

[View in documentation](modular_edgetam.py_docs.md)

### `fpn_stride`

Occurrences: 4

Context: ...el size for the convolutions in the neck.         fpn_stride (`int`, *optional*, defaults to 1):             T...

[View in documentation](modular_edgetam.py_docs.md)

### `fpn_top_down_levels`

Occurrences: 7

Context: ...padding for the convolutions in the neck.         fpn_top_down_levels (`List[int]`, *optional*, defaults to `[2, 3]`): ...

[View in documentation](modular_edgetam.py_docs.md)

### `from_config`

Occurrences: 1

Context: ...antiate the backbone using             `AutoModel.from_config`.         backbone_channel_list (`List[int]`, *op...

[View in documentation](modular_edgetam.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ...is None:             backbone_config = AutoConfig.from_pretrained(                 "timm/repvit_m1.dist_in1k",     ...

[View in documentation](modular_edgetam.py_docs.md)

### `get_input_embeddings`

Occurrences: 2

Context: ...erModel, "attentions": TimmWrapperModel}      def get_input_embeddings(self):         raise NotImplementedError("Can't g...

[View in documentation](modular_edgetam.py_docs.md)

### `hidden_act`

Occurrences: 4

Context: ...er of feature levels from the FPN to use.         hidden_act (`str`, *optional*, defaults to `"gelu"`):       ...

[View in documentation](modular_edgetam.py_docs.md)

### `hidden_state`

Occurrences: 2

Context: ...idden_state         intermediate_hidden_states = [hidden_state.permute(0, 2, 3, 1) for hidden_state in intermedi...

[View in documentation](modular_edgetam.py_docs.md)

### `hidden_states`

Occurrences: 1

Context: ...name = "pixel_values"     _can_record_outputs = {"hidden_states": TimmWrapperModel, "attentions": TimmWrapperMode...

[View in documentation](modular_edgetam.py_docs.md)

### `high`

Occurrences: 1

Context: ...s from FPN and reverse order to get features from high to low resolution         fpn_hidden_states = fpn...

[View in documentation](modular_edgetam.py_docs.md)

### `in_chans`

Occurrences: 1

Context: ...epvit_m1.dist_in1k",                 model_args={"in_chans": 3, "features_only": True, "out_indices": [0, 1,...

[View in documentation](modular_edgetam.py_docs.md)

### `initialization`

Occurrences: 1

Context: ...ormersKwargs, check_model_inputs  from ... import initialization as init from ...configuration_utils import PreTra...

[View in documentation](modular_edgetam.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ... The epsilon for the layer normalization.         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](modular_edgetam.py_docs.md)

### `intermediate_hidden_states`

Occurrences: 5

Context: ...bone_output = self.backbone(pixel_values)         intermediate_hidden_states = backbone_output.last_hidden_state         inter...

[View in documentation](modular_edgetam.py_docs.md)

### `last_hidden_state`

Occurrences: 2

Context: ...     intermediate_hidden_states = backbone_output.last_hidden_state         intermediate_hidden_states = [hidden_stat...

[View in documentation](modular_edgetam.py_docs.md)

### `layer_norm_eps`

Occurrences: 4

Context: ...n-linear activation function in the neck.         layer_norm_eps (`float`, *optional*, defaults to 1e-06):        ...

[View in documentation](modular_edgetam.py_docs.md)

### `main_input_name`

Occurrences: 1

Context: ...odel):     config_class = EdgeTamVisionConfig     main_input_name = "pixel_values"     _can_record_outputs = {"hidd...

[View in documentation](modular_edgetam.py_docs.md)

### `mask_downsample`

Occurrences: 1

Context: ..._unexpected = [         r"^memory_.*",         r"^mask_downsample.*",         r"spatial_perceiver.*",         r"^ob...

[View in documentation](modular_edgetam.py_docs.md)

### `model_args`

Occurrences: 1

Context: ...      "timm/repvit_m1.dist_in1k",                 model_args={"in_chans": 3, "features_only": True, "out_indic...

[View in documentation](modular_edgetam.py_docs.md)

### `model_type`

Occurrences: 4

Context: ...   """      base_config_key = "vision_config"     model_type = "edgetam_vision_model"     sub_configs = {     ...

[View in documentation](modular_edgetam.py_docs.md)

### `modeling_timm_wrapper`

Occurrences: 1

Context: ...f True:     from transformers.models.timm_wrapper.modeling_timm_wrapper import TimmWrapperModel   class EdgeTamVisionConf...

[View in documentation](modular_edgetam.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...nfiguration_utils import PreTrainedConfig from ...modeling_utils import PreTrainedModel from ...processing_utils i...

[View in documentation](modular_edgetam.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...mPreTrainedModel(Sam2PreTrainedModel):     @torch.no_grad()     def _init_weights(self, module):         Pr...

[View in documentation](modular_edgetam.py_docs.md)

### `no_memory_embedding`

Occurrences: 2

Context: ...ance(module, EdgeTamModel):             if module.no_memory_embedding is not None:                 init.zeros_(module.n...

[View in documentation](modular_edgetam.py_docs.md)

### `no_memory_positional_encoding`

Occurrences: 1

Context: ...positional_encoding_projection_layer.*",         "no_memory_positional_encoding",         "no_object_pointer",         "occlusion...

[View in documentation](modular_edgetam.py_docs.md)

### `no_object_pointer`

Occurrences: 1

Context: ...        "no_memory_positional_encoding",         "no_object_pointer",         "occlusion_spatial_embedding_parameter"...

[View in documentation](modular_edgetam.py_docs.md)

### `num_feature_levels`

Occurrences: 7

Context: ... levels for the top-down FPN connections.         num_feature_levels (`int`, *optional*, defaults to 3):             T...

[View in documentation](modular_edgetam.py_docs.md)

### `object_pointer_proj`

Occurrences: 1

Context: ...le.*",         r"spatial_perceiver.*",         r"^object_pointer_proj.*",         r"^temporal_positional_encoding_proje...

[View in documentation](modular_edgetam.py_docs.md)

### `occlusion_spatial_embedding_parameter`

Occurrences: 1

Context: ..._encoding",         "no_object_pointer",         "occlusion_spatial_embedding_parameter",     ]      def get_input_embeddings(self):     ...

[View in documentation](modular_edgetam.py_docs.md)

### `out_indices`

Occurrences: 1

Context: ...odel_args={"in_chans": 3, "features_only": True, "out_indices": [0, 1, 2, 3]},             )          self.back...

[View in documentation](modular_edgetam.py_docs.md)

### `pixel_values`

Occurrences: 5

Context: ...lass = EdgeTamVisionConfig     main_input_name = "pixel_values"     _can_record_outputs = {"hidden_states": Timm...

[View in documentation](modular_edgetam.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ... ...modeling_utils import PreTrainedModel from ...processing_utils import Unpack from ...utils import (     auto_doc...

[View in documentation](modular_edgetam.py_docs.md)

### `spatial_perceiver`

Occurrences: 1

Context: ...ory_.*",         r"^mask_downsample.*",         r"spatial_perceiver.*",         r"^object_pointer_proj.*",         r"...

[View in documentation](modular_edgetam.py_docs.md)

### `sub_configs`

Occurrences: 1

Context: ...nfig"     model_type = "edgetam_vision_model"     sub_configs = {         "backbone_config": AutoConfig,     } ...

[View in documentation](modular_edgetam.py_docs.md)

### `temporal_positional_encoding_projection_layer`

Occurrences: 1

Context: ...*",         r"^object_pointer_proj.*",         r"^temporal_positional_encoding_projection_layer.*",         "no_memory_positional_encoding",     ...

[View in documentation](modular_edgetam.py_docs.md)

### `timm`

Occurrences: 3

Context: ...ig = AutoConfig.from_pretrained(                 "timm/repvit_m1.dist_in1k",                 model_args=...

[View in documentation](modular_edgetam.py_docs.md)

### `timm_wrapper`

Occurrences: 2

Context: ... in modular if True:     from transformers.models.timm_wrapper.modeling_timm_wrapper import TimmWrapperModel   c...

[View in documentation](modular_edgetam.py_docs.md)

### `torch`

Occurrences: 4

Context: ...l."""  from typing import Optional, Union  import torch import torch.utils.checkpoint  from transformers....

[View in documentation](modular_edgetam.py_docs.md)

### `torch.utils.checkpoint`

Occurrences: 1

Context: ...yping import Optional, Union  import torch import torch.utils.checkpoint  from transformers.models.sam2.configuration_sam2...

[View in documentation](modular_edgetam.py_docs.md)

### `transformers.models.sam2.configuration_sam2`

Occurrences: 1

Context: ... import torch import torch.utils.checkpoint  from transformers.models.sam2.configuration_sam2 import Sam2Config, Sam2MaskDecoderConfig, Sam2Pro...

[View in documentation](modular_edgetam.py_docs.md)

### `transformers.models.sam2.modeling_sam2`

Occurrences: 1

Context: ...m2MaskDecoderConfig, Sam2PromptEncoderConfig from transformers.models.sam2.modeling_sam2 import (     Sam2Attention,     Sam2FeedForward, ...

[View in documentation](modular_edgetam.py_docs.md)

### `transformers.models.timm_wrapper.modeling_timm_wrapper`

Occurrences: 1

Context: ...oConfig   # fix this in modular if True:     from transformers.models.timm_wrapper.modeling_timm_wrapper import TimmWrapperModel   class EdgeTamVisionConf...

[View in documentation](modular_edgetam.py_docs.md)

### `transformers.utils.generic`

Occurrences: 1

Context: ...2VisionEncoderOutput,     Sam2VisionModel, ) from transformers.utils.generic import TransformersKwargs, check_model_inputs  fr...

[View in documentation](modular_edgetam.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.      """   ...

[View in documentation](modular_edgetam.py_docs.md)

### `typing`

Occurrences: 1

Context: ...der the License. """PyTorch SAM 2 model."""  from typing import Optional, Union  import torch import torch...

[View in documentation](modular_edgetam.py_docs.md)

### `vision_config`

Occurrences: 1

Context: ...weight matrices.      """      base_config_key = "vision_config"     model_type = "edgetam_vision_model"     sub_...

[View in documentation](modular_edgetam.py_docs.md)

