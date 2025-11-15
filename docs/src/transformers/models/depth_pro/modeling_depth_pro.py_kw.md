# Keywords: modeling_depth_pro.py

**File**: `src/transformers/models/depth_pro/modeling_depth_pro.py`
**Keywords extracted**: 199

---

## Keyword Index

### `AutoImageProcessor`

Occurrences: 2

Context: ...   ```python         >>> from transformers import AutoImageProcessor, DepthProForDepthEstimation         >>> import to...

[View in documentation](modeling_depth_pro.py_docs.md)

### `AutoModel`

Occurrences: 4

Context: ..._docstring, logging, torch_int from ..auto import AutoModel from .configuration_depth_pro import DepthProConf...

[View in documentation](modeling_depth_pro.py_docs.md)

### `AutoProcessor`

Occurrences: 2

Context: ...ort requests         >>> from transformers import AutoProcessor, DepthProModel          >>> url = "https://www.il...

[View in documentation](modeling_depth_pro.py_docs.md)

### `DepthPro`

Occurrences: 7

Context: ...s and # limitations under the License. """PyTorch DepthPro model."""  import math from dataclasses import da...

[View in documentation](modeling_depth_pro.py_docs.md)

### `DepthProConfig`

Occurrences: 15

Context: ...rt AutoModel from .configuration_depth_pro import DepthProConfig   logger = logging.get_logger(__name__)   @datacl...

[View in documentation](modeling_depth_pro.py_docs.md)

### `DepthProDepthEstimationHead`

Occurrences: 3

Context: ...tput.flatten()          return fov_output   class DepthProDepthEstimationHead(nn.Module):     """     The DepthProDepthEstimati...

[View in documentation](modeling_depth_pro.py_docs.md)

### `DepthProDepthEstimatorOutput`

Occurrences: 3

Context: ...thProForDepthEstimation's output.     """ ) class DepthProDepthEstimatorOutput(ModelOutput):     r"""     loss (`torch.FloatTens...

[View in documentation](modeling_depth_pro.py_docs.md)

### `DepthProEncoder`

Occurrences: 2

Context: ...ttentions=encodings.attentions,         )   class DepthProEncoder(nn.Module):     def __init__(self, config: DepthP...

[View in documentation](modeling_depth_pro.py_docs.md)

### `DepthProFeatureFusionLayer`

Occurrences: 3

Context: ...onv and skip_add and needs no interpolation class DepthProFeatureFusionLayer(nn.Module):     def __init__(self, config: DepthP...

[View in documentation](modeling_depth_pro.py_docs.md)

### `DepthProFeatureFusionStage`

Occurrences: 3

Context: ...>DepthPro # with deconv and reversed layers class DepthProFeatureFusionStage(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_depth_pro.py_docs.md)

### `DepthProFeatureProjection`

Occurrences: 2

Context: ...images + i + 1])          return features   class DepthProFeatureProjection(nn.Module):     def __init__(self, config: DepthP...

[View in documentation](modeling_depth_pro.py_docs.md)

### `DepthProFeatureUpsample`

Occurrences: 2

Context: ...= layer(features)         return features   class DepthProFeatureUpsample(nn.Module):     def __init__(self, config: DepthP...

[View in documentation](modeling_depth_pro.py_docs.md)

### `DepthProFeatureUpsampleBlock`

Occurrences: 4

Context: ...ons=image_encodings.attentions,         )   class DepthProFeatureUpsampleBlock(nn.Module):     def __init__(         self,      ...

[View in documentation](modeling_depth_pro.py_docs.md)

### `DepthProForDepthEstimation`

Occurrences: 5

Context: ...ocstring(     custom_intro="""     Base class for DepthProForDepthEstimation's output.     """ ) class DepthProDepthEstimatorO...

[View in documentation](modeling_depth_pro.py_docs.md)

### `DepthProFovEncoder`

Occurrences: 2

Context: ...tate)          return fused_hidden_states   class DepthProFovEncoder(nn.Module):     def __init__(self, config: DepthP...

[View in documentation](modeling_depth_pro.py_docs.md)

### `DepthProFovHead`

Occurrences: 2

Context: ...idth),         )          return features   class DepthProFovHead(nn.Module):     def __init__(self, config: DepthP...

[View in documentation](modeling_depth_pro.py_docs.md)

### `DepthProFovModel`

Occurrences: 2

Context: ...= layer(features)         return features   class DepthProFovModel(nn.Module):     def __init__(self, config: DepthP...

[View in documentation](modeling_depth_pro.py_docs.md)

### `DepthProImageEncoder`

Occurrences: 2

Context: ...ediate_features]          return features   class DepthProImageEncoder(nn.Module):     def __init__(self, config: DepthP...

[View in documentation](modeling_depth_pro.py_docs.md)

### `DepthProModel`

Occurrences: 5

Context: ... init.zeros_(module.bias)   @auto_docstring class DepthProModel(DepthProPreTrainedModel):     def __init__(self, ...

[View in documentation](modeling_depth_pro.py_docs.md)

### `DepthProNeck`

Occurrences: 2

Context: ...eature)         return projected_features   class DepthProNeck(nn.Module):     def __init__(self, config: DepthP...

[View in documentation](modeling_depth_pro.py_docs.md)

### `DepthProOutput`

Occurrences: 7

Context: ...ase class for DepthPro's outputs.     """ ) class DepthProOutput(ModelOutput):     r"""     last_hidden_state (`to...

[View in documentation](modeling_depth_pro.py_docs.md)

### `DepthProPatchEncoder`

Occurrences: 2

Context: ...corners=False,     )      return features   class DepthProPatchEncoder(nn.Module):     def __init__(self, config: DepthP...

[View in documentation](modeling_depth_pro.py_docs.md)

### `DepthProPreActResidualLayer`

Occurrences: 4

Context: ...  _supports_sdpa = True     _no_split_modules = ["DepthProPreActResidualLayer"]     _keys_to_ignore_on_load_unexpected = ["fov_...

[View in documentation](modeling_depth_pro.py_docs.md)

### `DepthProPreTrainedModel`

Occurrences: 4

Context: ...res   # General docstring   @auto_docstring class DepthProPreTrainedModel(PreTrainedModel):     config: DepthProConfig     ...

[View in documentation](modeling_depth_pro.py_docs.md)

### `FloatTensor`

Occurrences: 17

Context: ...elOutput):     r"""     last_hidden_state (`torch.FloatTensor` of shape `(batch_size, n_patches_per_batch, sequ...

[View in documentation](modeling_depth_pro.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...ight 2024 The Apple Research Team Authors and The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](modeling_depth_pro.py_docs.md)

### `Image`

Occurrences: 6

Context: ...:             raise ValueError(                 f"Image size {height}x{width} is too small to be scaled "...

[View in documentation](modeling_depth_pro.py_docs.md)

### `LayerNorm`

Occurrences: 1

Context: ..._(module.bias)         elif isinstance(module, nn.LayerNorm):             init.zeros_(module.bias)           ...

[View in documentation](modeling_depth_pro.py_docs.md)

### `LongTensor`

Occurrences: 2

Context: ...torch.FloatTensor,         labels: Optional[torch.LongTensor] = None,         output_attentions: Optional[bool...

[View in documentation](modeling_depth_pro.py_docs.md)

### `ModelOutput`

Occurrences: 3

Context: ...utils import PreTrainedModel from ...utils import ModelOutput, auto_docstring, logging, torch_int from ..auto i...

[View in documentation](modeling_depth_pro.py_docs.md)

### `ModuleList`

Occurrences: 7

Context: ...    self.config = config         self.layers = nn.ModuleList()          # create first projection layer       ...

[View in documentation](modeling_depth_pro.py_docs.md)

### `NotImplementedError`

Occurrences: 1

Context: ...         if labels is not None:             raise NotImplementedError("Training is not implemented yet")          retur...

[View in documentation](modeling_depth_pro.py_docs.md)

### `Optional`

Occurrences: 17

Context: ...m dataclasses import dataclass from typing import Optional, Union  import torch import torch.nn.functional a...

[View in documentation](modeling_depth_pro.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ...tialization as init from ...modeling_utils import PreTrainedModel from ...utils import ModelOutput, auto_docstring,...

[View in documentation](modeling_depth_pro.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch DepthPro model."""  import math from dataclasses ...

[View in documentation](modeling_depth_pro.py_docs.md)

### `ResidualConvUnit`

Occurrences: 1

Context: ...pthProPreActResidualLayer(nn.Module):     """     ResidualConvUnit, pre-activate residual unit.      Args:         c...

[View in documentation](modeling_depth_pro.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...idth) < self.config.patch_size:             raise ValueError(                 f"Image size {height}x{width} is...

[View in documentation](modeling_depth_pro.py_docs.md)

### `__init__`

Occurrences: 32

Context: ...   class DepthProPatchEncoder(nn.Module):     def __init__(self, config: DepthProConfig):         super().__...

[View in documentation](modeling_depth_pro.py_docs.md)

### `_init_weights`

Occurrences: 1

Context: ...d = ["fov_model.*"]      @torch.no_grad()     def _init_weights(self, module):         """Initialize the weights"...

[View in documentation](modeling_depth_pro.py_docs.md)

### `align_corners`

Occurrences: 5

Context: ...ize=output_size,         mode="bilinear",         align_corners=False,     )      return features   class DepthPr...

[View in documentation](modeling_depth_pro.py_docs.md)

### `auto_docstring`

Occurrences: 8

Context: ...PreTrainedModel from ...utils import ModelOutput, auto_docstring, logging, torch_int from ..auto import AutoModel ...

[View in documentation](modeling_depth_pro.py_docs.md)

### `base_height`

Occurrences: 7

Context: ...rch_int(math.log2(width / self.out_size))         base_height = height // 2**exponent_value         base_width ...

[View in documentation](modeling_depth_pro.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...(PreTrainedModel):     config: DepthProConfig     base_model_prefix = "depth_pro"     main_input_name = "pixel_values...

[View in documentation](modeling_depth_pro.py_docs.md)

### `base_width`

Occurrences: 7

Context: ...base_height = height // 2**exponent_value         base_width = width // 2**exponent_value          # STEP 4: g...

[View in documentation](modeling_depth_pro.py_docs.md)

### `batch_size`

Occurrences: 32

Context: ...last_hidden_state (`torch.FloatTensor` of shape `(batch_size, n_patches_per_batch, sequence_length, hidden_siz...

[View in documentation](modeling_depth_pro.py_docs.md)

### `box_h`

Occurrences: 2

Context: ...          # remove paddings                 _, _, box_h, box_w = box.shape                 pad_top, pad_b...

[View in documentation](modeling_depth_pro.py_docs.md)

### `box_w`

Occurrences: 2

Context: ...   # remove paddings                 _, _, box_h, box_w = box.shape                 pad_top, pad_bottom, ...

[View in documentation](modeling_depth_pro.py_docs.md)

### `boxes_in_row`

Occurrences: 5

Context: ...h in range(sqrt_n_patches_per_batch):             boxes_in_row = []             for w in range(sqrt_n_patches_pe...

[View in documentation](modeling_depth_pro.py_docs.md)

### `combined_feature_dims`

Occurrences: 3

Context: ....__init__()         self.config = config          combined_feature_dims = config.scaled_images_feature_dims + config.inte...

[View in documentation](modeling_depth_pro.py_docs.md)

### `configuration_depth_pro`

Occurrences: 1

Context: ...ing, torch_int from ..auto import AutoModel from .configuration_depth_pro import DepthProConfig   logger = logging.get_logg...

[View in documentation](modeling_depth_pro.py_docs.md)

### `custom_intro`

Occurrences: 3

Context: ...ogger(__name__)   @dataclass @auto_docstring(     custom_intro="""     Base class for DepthPro's outputs.     ""...

[View in documentation](modeling_depth_pro.py_docs.md)

### `dataclass`

Occurrences: 3

Context: ...ro model."""  import math from dataclasses import dataclass from typing import Optional, Union  import torch ...

[View in documentation](modeling_depth_pro.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: .... """PyTorch DepthPro model."""  import math from dataclasses import dataclass from typing import Optional, Uni...

[View in documentation](modeling_depth_pro.py_docs.md)

### `defining`

Occurrences: 1

Context: ...oConfig]`):             Model configuration class defining the model architecture.     """      def __init__...

[View in documentation](modeling_depth_pro.py_docs.md)

### `depth_pro`

Occurrences: 3

Context: ...  config: DepthProConfig     base_model_prefix = "depth_pro"     main_input_name = "pixel_values"     input_m...

[View in documentation](modeling_depth_pro.py_docs.md)

### `depth_pro_outputs`

Occurrences: 6

Context: ... None else self.config.output_attentions          depth_pro_outputs = self.depth_pro(             pixel_values=pixel_...

[View in documentation](modeling_depth_pro.py_docs.md)

### `encoder`

Occurrences: 9

Context: ...maps from the hidden state produced by any of the encoder. Converts the hidden state of shape     `(n_patch...

[View in documentation](modeling_depth_pro.py_docs.md)

### `exponent_value`

Occurrences: 9

Context: ...ensions of the lowest resolution features         exponent_value = torch_int(math.log2(width / self.out_size))    ...

[View in documentation](modeling_depth_pro.py_docs.md)

### `fan_out`

Occurrences: 1

Context: ...        init.kaiming_normal_(module.weight, mode="fan_out", nonlinearity="relu")             if module.bias...

[View in documentation](modeling_depth_pro.py_docs.md)

### `feature_dims`

Occurrences: 6

Context: ...lf.scaled_images = nn.ModuleList()         for i, feature_dims in enumerate(config.scaled_images_feature_dims): ...

[View in documentation](modeling_depth_pro.py_docs.md)

### `feature_projection`

Occurrences: 2

Context: ...=0,             bias=True,         )         self.feature_projection = DepthProFeatureProjection(config)      def forw...

[View in documentation](modeling_depth_pro.py_docs.md)

### `feature_upsample`

Occurrences: 2

Context: ...it__()         self.config = config          self.feature_upsample = DepthProFeatureUpsample(config)         self.fu...

[View in documentation](modeling_depth_pro.py_docs.md)

### `features_for_fov`

Occurrences: 2

Context: ...frozen features from encoder are used             features_for_fov = features[0].detach()             fov = self.fov...

[View in documentation](modeling_depth_pro.py_docs.md)

### `field_of_view`

Occurrences: 5

Context: ...(or regression if config.num_labels==1) loss.     field_of_view (`torch.FloatTensor` of shape `(batch_size,)`, *o...

[View in documentation](modeling_depth_pro.py_docs.md)

### `final`

Occurrences: 6

Context: ...ck(config)         # Initialize weights and apply final processing         self.post_init()      def get_...

[View in documentation](modeling_depth_pro.py_docs.md)

### `final_in_channels`

Occurrences: 2

Context: ...ate a scalar output from final head layer         final_in_channels = math.ceil(self.fusion_hidden_size / 2 ** (confi...

[View in documentation](modeling_depth_pro.py_docs.md)

### `final_kernel_size`

Occurrences: 2

Context: ... / 2 ** (config.num_fov_head_layers + 1))         final_kernel_size = torch_int((self.out_size - 1) / 2**config.num_f...

[View in documentation](modeling_depth_pro.py_docs.md)

### `focal_length`

Occurrences: 2

Context: ..._processed_output[0]["field_of_view"]         >>> focal_length = post_processed_output[0]["focal_length"]       ...

[View in documentation](modeling_depth_pro.py_docs.md)

### `forward`

Occurrences: 16

Context: ...l.from_config(config.patch_model_config)      def forward(         self,         pixel_values: torch.Tensor...

[View in documentation](modeling_depth_pro.py_docs.md)

### `fov_encoder`

Occurrences: 3

Context: ...pixel_values.shape          # scale the image for fov_encoder         size = self.config.fov_model_config.image...

[View in documentation](modeling_depth_pro.py_docs.md)

### `fov_features`

Occurrences: 4

Context: ...res: torch.Tensor,     ) -> torch.Tensor:         fov_features = self.fov_encoder(pixel_values)          global_...

[View in documentation](modeling_depth_pro.py_docs.md)

### `fov_model`

Occurrences: 3

Context: ...ayer"]     _keys_to_ignore_on_load_unexpected = ["fov_model.*"]      @torch.no_grad()     def _init_weights(s...

[View in documentation](modeling_depth_pro.py_docs.md)

### `fov_model_config`

Occurrences: 3

Context: ...        self.model = AutoModel.from_config(config.fov_model_config)         self.neck = nn.Linear(config.fov_model_c...

[View in documentation](modeling_depth_pro.py_docs.md)

### `fov_output`

Occurrences: 4

Context: ...features = fov_features + global_features         fov_output = self.head(fov_features)         fov_output = fo...

[View in documentation](modeling_depth_pro.py_docs.md)

### `from`

Occurrences: 27

Context: ...cense. """PyTorch DepthPro model."""  import math from dataclasses import dataclass from typing import O...

[View in documentation](modeling_depth_pro.py_docs.md)

### `from_config`

Occurrences: 3

Context: ...config.patch_size          self.model = AutoModel.from_config(config.patch_model_config)      def forward(     ...

[View in documentation](modeling_depth_pro.py_docs.md)

### `from_pretrained`

Occurrences: 4

Context: ...epthPro-hf"         >>> processor = AutoProcessor.from_pretrained(checkpoint)         >>> model = DepthProModel.fro...

[View in documentation](modeling_depth_pro.py_docs.md)

### `fuse_image_with_low_res`

Occurrences: 2

Context: ...le = DepthProFeatureUpsample(config)         self.fuse_image_with_low_res = nn.Conv2d(             in_channels=config.scale...

[View in documentation](modeling_depth_pro.py_docs.md)

### `fused_hidden_state`

Occurrences: 9

Context: ...      )          fused_hidden_states = []         fused_hidden_state = None         for hidden_state, layer in zip(hid...

[View in documentation](modeling_depth_pro.py_docs.md)

### `fused_hidden_states`

Occurrences: 6

Context: ...tes)={len(hidden_states)}"             )          fused_hidden_states = []         fused_hidden_state = None         fo...

[View in documentation](modeling_depth_pro.py_docs.md)

### `fusion_hidden_size`

Occurrences: 24

Context: ...ure_dims):             intermediate_dims = config.fusion_hidden_size if i == 0 else feature_dims             block = D...

[View in documentation](modeling_depth_pro.py_docs.md)

### `fusion_stage`

Occurrences: 2

Context: ...       # dpt (vit) like fusion stage         self.fusion_stage = DepthProFeatureFusionStage(config)          # d...

[View in documentation](modeling_depth_pro.py_docs.md)

### `get_input_embeddings`

Occurrences: 2

Context: ...inal processing         self.post_init()      def get_input_embeddings(self):         return self.encoder.image_encoder....

[View in documentation](modeling_depth_pro.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...epth_pro import DepthProConfig   logger = logging.get_logger(__name__)   @dataclass @auto_docstring(     custo...

[View in documentation](modeling_depth_pro.py_docs.md)

### `global_features`

Occurrences: 11

Context: ...tures = low res features + image features         global_features = torch.cat((features[1], features[0]), dim=1)   ...

[View in documentation](modeling_depth_pro.py_docs.md)

### `height`

Occurrences: 22

Context: ...ches from Batch."""     batch_size, num_channels, height, width = pixel_values.shape      if height == wid...

[View in documentation](modeling_depth_pro.py_docs.md)

### `hidden_size`

Occurrences: 16

Context: ...batch_size, n_patches_per_batch, sequence_length, hidden_size)`):         Sequence of hidden-states at the outp...

[View in documentation](modeling_depth_pro.py_docs.md)

### `hidden_state`

Occurrences: 42

Context: ...return merged   def reconstruct_feature_maps(     hidden_state: torch.Tensor, batch_size: int, padding: int, out...

[View in documentation](modeling_depth_pro.py_docs.md)

### `hidden_states`

Occurrences: 31

Context: ....FloatTensor, list[torch.FloatTensor]] = None     hidden_states: Optional[tuple[torch.FloatTensor, ...]] = None  ...

[View in documentation](modeling_depth_pro.py_docs.md)

### `high_res`

Occurrences: 1

Context: ...nent_value          # STEP 4: get patch features (high_res, med_res, low_res) - (3-5) in diagram          sc...

[View in documentation](modeling_depth_pro.py_docs.md)

### `image_block`

Occurrences: 2

Context: ...k_ids)          # for image_features         self.image_block = DepthProFeatureUpsampleBlock(             confi...

[View in documentation](modeling_depth_pro.py_docs.md)

### `image_encoder`

Occurrences: 4

Context: ...pixel_values.shape          # scale the image for image_encoder         size = self.config.image_model_config.ima...

[View in documentation](modeling_depth_pro.py_docs.md)

### `image_encodings`

Occurrences: 7

Context: ...oder(             pixel_values,         )         image_encodings = self.image_encoder(             pixel_values,  ...

[View in documentation](modeling_depth_pro.py_docs.md)

### `image_features`

Occurrences: 3

Context: ...       return_dict=return_dict,         )         image_features = image_encodings[1]  # index 1 contains features...

[View in documentation](modeling_depth_pro.py_docs.md)

### `image_model_config`

Occurrences: 12

Context: ...rmediate_hook_ids)         self.out_size = config.image_model_config.image_size // config.image_model_config.patch_siz...

[View in documentation](modeling_depth_pro.py_docs.md)

### `image_size`

Occurrences: 6

Context: ...        self.out_size = config.image_model_config.image_size // config.image_model_config.patch_size          ...

[View in documentation](modeling_depth_pro.py_docs.md)

### `in_channels`

Occurrences: 12

Context: ...oj:             proj = nn.Conv2d(                 in_channels=input_dims,                 out_channels=intermed...

[View in documentation](modeling_depth_pro.py_docs.md)

### `initialization`

Occurrences: 1

Context: ...tional as F from torch import nn  from ... import initialization as init from ...modeling_utils import PreTrainedM...

[View in documentation](modeling_depth_pro.py_docs.md)

### `initializer_range`

Occurrences: 1

Context: ....normal_(module.weight, mean=0.0, std=self.config.initializer_range)             if module.bias is not None:         ...

[View in documentation](modeling_depth_pro.py_docs.md)

### `input_dims`

Occurrences: 5

Context: ...    self,         config: DepthProConfig,         input_dims: int,         intermediate_dims: int,         out...

[View in documentation](modeling_depth_pro.py_docs.md)

### `input_modalities`

Occurrences: 1

Context: ...pth_pro"     main_input_name = "pixel_values"     input_modalities = "image"     supports_gradient_checkpointing = T...

[View in documentation](modeling_depth_pro.py_docs.md)

### `intermediate_dims`

Occurrences: 8

Context: ... DepthProConfig,         input_dims: int,         intermediate_dims: int,         output_dims: int,         n_upsampl...

[View in documentation](modeling_depth_pro.py_docs.md)

### `intermediate_feature_dims`

Occurrences: 6

Context: ...k_ids = config.intermediate_hook_ids         self.intermediate_feature_dims = config.intermediate_feature_dims         self.s...

[View in documentation](modeling_depth_pro.py_docs.md)

### `intermediate_features`

Occurrences: 4

Context: ...intermediate features - (1-2) in diagram          intermediate_features = []         for i in range(self.n_intermediate_h...

[View in documentation](modeling_depth_pro.py_docs.md)

### `intermediate_hook_ids`

Occurrences: 9

Context: ...it__()         self.config = config          self.intermediate_hook_ids = config.intermediate_hook_ids         self.inter...

[View in documentation](modeling_depth_pro.py_docs.md)

### `is_available`

Occurrences: 1

Context: ...   >>> device = torch.device("cuda" if torch.cuda.is_available() else "cpu")         >>> model.to(device)       ...

[View in documentation](modeling_depth_pro.py_docs.md)

### `kaiming_normal_`

Occurrences: 1

Context: ...nn.Conv2d, nn.ConvTranspose2d)):             init.kaiming_normal_(module.weight, mode="fan_out", nonlinearity="relu...

[View in documentation](modeling_depth_pro.py_docs.md)

### `kernel_size`

Occurrences: 16

Context: ...lap_ratio))      patches = F.unfold(pixel_values, kernel_size=(patch_size, patch_size), stride=(stride, stride)...

[View in documentation](modeling_depth_pro.py_docs.md)

### `last_hidden_state`

Occurrences: 10

Context: ...) class DepthProOutput(ModelOutput):     r"""     last_hidden_state (`torch.FloatTensor` of shape `(batch_size, n_pat...

[View in documentation](modeling_depth_pro.py_docs.md)

### `low_res`

Occurrences: 1

Context: ... # STEP 4: get patch features (high_res, med_res, low_res) - (3-5) in diagram          scaled_images_featur...

[View in documentation](modeling_depth_pro.py_docs.md)

### `main_input_name`

Occurrences: 1

Context: ...ProConfig     base_model_prefix = "depth_pro"     main_input_name = "pixel_values"     input_modalities = "image"  ...

[View in documentation](modeling_depth_pro.py_docs.md)

### `math`

Occurrences: 7

Context: ...he License. """PyTorch DepthPro model."""  import math from dataclasses import dataclass from typing imp...

[View in documentation](modeling_depth_pro.py_docs.md)

### `med_res`

Occurrences: 1

Context: ...          # STEP 4: get patch features (high_res, med_res, low_res) - (3-5) in diagram          scaled_imag...

[View in documentation](modeling_depth_pro.py_docs.md)

### `merge_padding_value`

Occurrences: 6

Context: ... = config.scaled_images_feature_dims         self.merge_padding_value = config.merge_padding_value          self.n_scal...

[View in documentation](modeling_depth_pro.py_docs.md)

### `merge_patches`

Occurrences: 2

Context: ...rmute(0, 3, 1, 2)      return hidden_states   def merge_patches(patches: torch.Tensor, batch_size: int, padding: ...

[View in documentation](modeling_depth_pro.py_docs.md)

### `merging`

Occurrences: 3

Context: ...d to         # recreate a large square patch from merging them and later padding is applied         # 3 x (...

[View in documentation](modeling_depth_pro.py_docs.md)

### `modeling_dpt`

Occurrences: 3

Context: ...        )   # Copied from transformers.models.dpt.modeling_dpt.DPTPreActResidualLayer DPT->DepthPro class DepthP...

[View in documentation](modeling_depth_pro.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...n  from ... import initialization as init from ...modeling_utils import PreTrainedModel from ...utils import Model...

[View in documentation](modeling_depth_pro.py_docs.md)

### `n_intermediate_hooks`

Occurrences: 6

Context: ...s = len(config.scaled_images_ratios)         self.n_intermediate_hooks = len(config.intermediate_hook_ids)         self....

[View in documentation](modeling_depth_pro.py_docs.md)

### `n_patches`

Occurrences: 3

Context: ...aller patches into image-like feature map."""     n_patches, hidden_size, out_size, out_size = patches.shape ...

[View in documentation](modeling_depth_pro.py_docs.md)

### `n_patches_per_batch`

Occurrences: 7

Context: ...state (`torch.FloatTensor` of shape `(batch_size, n_patches_per_batch, sequence_length, hidden_size)`):         Sequenc...

[View in documentation](modeling_depth_pro.py_docs.md)

### `n_patches_per_scaled_image`

Occurrences: 2

Context: ...d_images_overlap_ratios[i],             )         n_patches_per_scaled_image = [len(i) for i in scaled_images]         patches...

[View in documentation](modeling_depth_pro.py_docs.md)

### `n_samples`

Occurrences: 2

Context: ...n and reshape 1D feature map to a 2D grid."""     n_samples, seq_len, hidden_size = hidden_states.shape     s...

[View in documentation](modeling_depth_pro.py_docs.md)

### `n_scaled_images`

Occurrences: 10

Context: ..._value = config.merge_padding_value          self.n_scaled_images = len(config.scaled_images_ratios)         self.n...

[View in documentation](modeling_depth_pro.py_docs.md)

### `n_upsample_layers`

Occurrences: 5

Context: ...iate_dims: int,         output_dims: int,         n_upsample_layers: int,         use_proj: bool = True,         bias...

[View in documentation](modeling_depth_pro.py_docs.md)

### `new_out_size`

Occurrences: 4

Context: ...r_batch = torch_int(n_patches_per_batch**0.5)     new_out_size = sqrt_n_patches_per_batch * out_size      if n_p...

[View in documentation](modeling_depth_pro.py_docs.md)

### `no_grad`

Occurrences: 3

Context: ..._on_load_unexpected = ["fov_model.*"]      @torch.no_grad()     def _init_weights(self, module):         ""...

[View in documentation](modeling_depth_pro.py_docs.md)

### `num_channels`

Occurrences: 6

Context: ..."""Creates Patches from Batch."""     batch_size, num_channels, height, width = pixel_values.shape      if heigh...

[View in documentation](modeling_depth_pro.py_docs.md)

### `num_fov_head_layers`

Occurrences: 3

Context: ...s = nn.ModuleList()         for i in range(config.num_fov_head_layers):             self.layers.append(                ...

[View in documentation](modeling_depth_pro.py_docs.md)

### `num_labels`

Occurrences: 1

Context: ...:         Classification (or regression if config.num_labels==1) loss.     field_of_view (`torch.FloatTensor` ...

[View in documentation](modeling_depth_pro.py_docs.md)

### `num_layers`

Occurrences: 5

Context: ...it__()         self.config = config          self.num_layers = len(config.intermediate_hook_ids) + len(config....

[View in documentation](modeling_depth_pro.py_docs.md)

### `out_channels`

Occurrences: 7

Context: ...          in_channels=input_dims,                 out_channels=intermediate_dims,                 kernel_size=1,...

[View in documentation](modeling_depth_pro.py_docs.md)

### `out_size`

Occurrences: 19

Context: ...-like feature map."""     n_patches, hidden_size, out_size, out_size = patches.shape     n_patches_per_batch...

[View in documentation](modeling_depth_pro.py_docs.md)

### `output_attentions`

Occurrences: 20

Context: ...self,         pixel_values: torch.Tensor,         output_attentions: bool = False,         output_hidden_states: bool...

[View in documentation](modeling_depth_pro.py_docs.md)

### `output_dims`

Occurrences: 6

Context: ...ims: int,         intermediate_dims: int,         output_dims: int,         n_upsample_layers: int,         use...

[View in documentation](modeling_depth_pro.py_docs.md)

### `output_height`

Occurrences: 4

Context: ...* (1 / self.scaled_images_ratios[i]))             output_height = base_height * 2**i             output_width = b...

[View in documentation](modeling_depth_pro.py_docs.md)

### `output_hidden_states`

Occurrences: 21

Context: ... # required for intermediate features             output_hidden_states=self.n_intermediate_hooks > 0,         )         ...

[View in documentation](modeling_depth_pro.py_docs.md)

### `output_size`

Occurrences: 11

Context: ...ate: torch.Tensor, batch_size: int, padding: int, output_size: tuple[float, float] ) -> torch.Tensor:     """  ...

[View in documentation](modeling_depth_pro.py_docs.md)

### `output_width`

Occurrences: 4

Context: ...   output_height = base_height * 2**i             output_width = base_width * 2**i             features = recons...

[View in documentation](modeling_depth_pro.py_docs.md)

### `overlap_ratio`

Occurrences: 3

Context: ...ches(pixel_values: torch.Tensor, patch_size: int, overlap_ratio: float) -> torch.Tensor:     """Creates Patches f...

[View in documentation](modeling_depth_pro.py_docs.md)

### `pad_bottom`

Occurrences: 2

Context: ...box_h, box_w = box.shape                 pad_top, pad_bottom, pad_left, pad_right = paddings                 b...

[View in documentation](modeling_depth_pro.py_docs.md)

### `pad_left`

Occurrences: 2

Context: ... = box.shape                 pad_top, pad_bottom, pad_left, pad_right = paddings                 box = box[:...

[View in documentation](modeling_depth_pro.py_docs.md)

### `pad_right`

Occurrences: 2

Context: ...pe                 pad_top, pad_bottom, pad_left, pad_right = paddings                 box = box[:, :, pad_to...

[View in documentation](modeling_depth_pro.py_docs.md)

### `pad_top`

Occurrences: 2

Context: ...   _, _, box_h, box_w = box.shape                 pad_top, pad_bottom, pad_left, pad_right = paddings      ...

[View in documentation](modeling_depth_pro.py_docs.md)

### `patch_encoder`

Occurrences: 2

Context: ...s = len(self.intermediate_hook_ids)          self.patch_encoder = DepthProPatchEncoder(config)         self.image...

[View in documentation](modeling_depth_pro.py_docs.md)

### `patch_features`

Occurrences: 2

Context: ...nels, height, width = pixel_values.shape          patch_features = self.patch_encoder(             pixel_values,  ...

[View in documentation](modeling_depth_pro.py_docs.md)

### `patch_model_config`

Occurrences: 3

Context: ...        self.model = AutoModel.from_config(config.patch_model_config)      def forward(         self,         pixel_va...

[View in documentation](modeling_depth_pro.py_docs.md)

### `patch_size`

Occurrences: 16

Context: ... def split_to_patches(pixel_values: torch.Tensor, patch_size: int, overlap_ratio: float) -> torch.Tensor:     ...

[View in documentation](modeling_depth_pro.py_docs.md)

### `pixel_values`

Occurrences: 33

Context: ....FloatTensor, ...]] = None   def split_to_patches(pixel_values: torch.Tensor, patch_size: int, overlap_ratio: fl...

[View in documentation](modeling_depth_pro.py_docs.md)

### `post_init`

Occurrences: 2

Context: ...e weights and apply final processing         self.post_init()      def get_input_embeddings(self):         re...

[View in documentation](modeling_depth_pro.py_docs.md)

### `post_process_depth_estimation`

Occurrences: 1

Context: ...ize         >>> post_processed_output = processor.post_process_depth_estimation(         ...     outputs, target_sizes=[(image.he...

[View in documentation](modeling_depth_pro.py_docs.md)

### `post_processed_output`

Occurrences: 4

Context: ...   >>> # interpolate to original size         >>> post_processed_output = processor.post_process_depth_estimation(       ...

[View in documentation](modeling_depth_pro.py_docs.md)

### `predicted_depth`

Occurrences: 11

Context: ...     loss: Optional[torch.FloatTensor] = None     predicted_depth: Optional[torch.FloatTensor] = None     field_of_...

[View in documentation](modeling_depth_pro.py_docs.md)

### `projected_features`

Occurrences: 3

Context: ...ist[torch.Tensor]) -> list[torch.Tensor]:         projected_features = []         for i, projection in enumerate(self....

[View in documentation](modeling_depth_pro.py_docs.md)

### `reconstruct_feature_maps`

Occurrences: 5

Context: ...torch.cat(boxes, dim=-2)      return merged   def reconstruct_feature_maps(     hidden_state: torch.Tensor, batch_size: int,...

[View in documentation](modeling_depth_pro.py_docs.md)

### `requests`

Occurrences: 4

Context: ...     >>> from PIL import Image         >>> import requests         >>> from transformers import AutoProcesso...

[View in documentation](modeling_depth_pro.py_docs.md)

### `reshape_features`

Occurrences: 2

Context: ...patch_size, patch_size)      return patches   def reshape_features(hidden_states: torch.Tensor) -> torch.Tensor:    ...

[View in documentation](modeling_depth_pro.py_docs.md)

### `return_dict`

Occurrences: 19

Context: ...      output_hidden_states: bool = False,         return_dict: bool = True,     ) -> Union[tuple, DepthProOutpu...

[View in documentation](modeling_depth_pro.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ...odel         >>> inputs = processor(images=image, return_tensors="pt")          >>> with torch.no_grad():         ...

[View in documentation](modeling_depth_pro.py_docs.md)

### `scale_factor`

Occurrences: 1

Context: ...                pixel_values,                     scale_factor=ratio,                     mode="bilinear",      ...

[View in documentation](modeling_depth_pro.py_docs.md)

### `scaled`

Occurrences: 4

Context: ...h == patch_size:         # create patches only if scaled image is not already equal to patch size         ...

[View in documentation](modeling_depth_pro.py_docs.md)

### `scaled_images`

Occurrences: 9

Context: ...          # STEP 1: create 3-level image          scaled_images = []         for ratio in self.scaled_images_rati...

[View in documentation](modeling_depth_pro.py_docs.md)

### `scaled_images_feature_dims`

Occurrences: 9

Context: ... config.scaled_images_overlap_ratios         self.scaled_images_feature_dims = config.scaled_images_feature_dims         self....

[View in documentation](modeling_depth_pro.py_docs.md)

### `scaled_images_features`

Occurrences: 4

Context: ...es, med_res, low_res) - (3-5) in diagram          scaled_images_features = []         for i in range(self.n_scaled_images)...

[View in documentation](modeling_depth_pro.py_docs.md)

### `scaled_images_last_hidden_state`

Occurrences: 4

Context: ...self.n_intermediate_hooks > 0,         )          scaled_images_last_hidden_state = torch.split_with_sizes(encodings[0], n_patches_...

[View in documentation](modeling_depth_pro.py_docs.md)

### `scaled_images_overlap_ratios`

Occurrences: 5

Context: ...ratios = config.scaled_images_ratios         self.scaled_images_overlap_ratios = config.scaled_images_overlap_ratios         sel...

[View in documentation](modeling_depth_pro.py_docs.md)

### `scaled_images_ratios`

Occurrences: 14

Context: ...s = config.intermediate_feature_dims         self.scaled_images_ratios = config.scaled_images_ratios         self.scaled...

[View in documentation](modeling_depth_pro.py_docs.md)

### `seq_len`

Occurrences: 4

Context: ...pe 1D feature map to a 2D grid."""     n_samples, seq_len, hidden_size = hidden_states.shape     size = tor...

[View in documentation](modeling_depth_pro.py_docs.md)

### `sequence_length`

Occurrences: 1

Context: ...nsor` of shape `(batch_size, n_patches_per_batch, sequence_length, hidden_size)`):         Sequence of hidden-state...

[View in documentation](modeling_depth_pro.py_docs.md)

### `skip_add`

Occurrences: 1

Context: ...DPTFeatureFusionLayer # except it uses deconv and skip_add and needs no interpolation class DepthProFeatureF...

[View in documentation](modeling_depth_pro.py_docs.md)

### `split_to_patches`

Occurrences: 2

Context: ...ional[tuple[torch.FloatTensor, ...]] = None   def split_to_patches(pixel_values: torch.Tensor, patch_size: int, over...

[View in documentation](modeling_depth_pro.py_docs.md)

### `split_with_sizes`

Occurrences: 1

Context: ...          scaled_images_last_hidden_state = torch.split_with_sizes(encodings[0], n_patches_per_scaled_image[::-1])  ...

[View in documentation](modeling_depth_pro.py_docs.md)

### `sqrt_n_patches_per_batch`

Occurrences: 9

Context: ...n_patches_per_batch = n_patches // batch_size     sqrt_n_patches_per_batch = torch_int(n_patches_per_batch**0.5)     new_out...

[View in documentation](modeling_depth_pro.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ..."pixel_values"     input_modalities = "image"     supports_gradient_checkpointing = True     _supports_sdpa = True     _no_split_mo...

[View in documentation](modeling_depth_pro.py_docs.md)

### `target_sizes`

Occurrences: 1

Context: ...rocess_depth_estimation(         ...     outputs, target_sizes=[(image.height, image.width)],         ... )     ...

[View in documentation](modeling_depth_pro.py_docs.md)

### `token`

Occurrences: 1

Context: ...rch.Tensor) -> torch.Tensor:     """Discard class token and reshape 1D feature map to a 2D grid."""     n...

[View in documentation](modeling_depth_pro.py_docs.md)

### `torch`

Occurrences: 74

Context: ...aclass from typing import Optional, Union  import torch import torch.nn.functional as F from torch import...

[View in documentation](modeling_depth_pro.py_docs.md)

### `torch.nn.functional`

Occurrences: 1

Context: ...yping import Optional, Union  import torch import torch.nn.functional as F from torch import nn  from ... import initia...

[View in documentation](modeling_depth_pro.py_docs.md)

### `torch_int`

Occurrences: 10

Context: ...tils import ModelOutput, auto_docstring, logging, torch_int from ..auto import AutoModel from .configuration_...

[View in documentation](modeling_depth_pro.py_docs.md)

### `transformers`

Occurrences: 5

Context: ...mage         >>> import requests         >>> from transformers import AutoProcessor, DepthProModel          >>> ...

[View in documentation](modeling_depth_pro.py_docs.md)

### `transformers.models.dpt.modeling_dpt.DPTFeatureFusionLayer`

Occurrences: 1

Context: ... return hidden_state + residual   # Modified from transformers.models.dpt.modeling_dpt.DPTFeatureFusionLayer # except it uses deconv and skip_add and needs no...

[View in documentation](modeling_depth_pro.py_docs.md)

### `transformers.models.dpt.modeling_dpt.DPTFeatureFusionStage`

Occurrences: 1

Context: ...e)          return hidden_state   # Modified from transformers.models.dpt.modeling_dpt.DPTFeatureFusionStage with DPT->DepthPro # with deconv and reversed lay...

[View in documentation](modeling_depth_pro.py_docs.md)

### `transformers.models.dpt.modeling_dpt.DPTPreActResidualLayer`

Occurrences: 1

Context: ...s=encodings.attentions,         )   # Copied from transformers.models.dpt.modeling_dpt.DPTPreActResidualLayer DPT->DepthPro class DepthProPreActResidualLayer(n...

[View in documentation](modeling_depth_pro.py_docs.md)

### `typing`

Occurrences: 1

Context: ...mport math from dataclasses import dataclass from typing import Optional, Union  import torch import torch...

[View in documentation](modeling_depth_pro.py_docs.md)

### `upsampled_feature`

Occurrences: 2

Context: ...ction in enumerate(self.projections):             upsampled_feature = projection(features[i])             projected_f...

[View in documentation](modeling_depth_pro.py_docs.md)

### `use_batch_norm`

Occurrences: 5

Context: ...Config):         super().__init__()          self.use_batch_norm = config.use_batch_norm_in_fusion_residual       ...

[View in documentation](modeling_depth_pro.py_docs.md)

### `use_batch_norm_in_fusion_residual`

Occurrences: 1

Context: ....__init__()          self.use_batch_norm = config.use_batch_norm_in_fusion_residual         use_bias_in_fusion_residual = (          ...

[View in documentation](modeling_depth_pro.py_docs.md)

### `use_bias_in_fusion_residual`

Occurrences: 5

Context: ... config.use_batch_norm_in_fusion_residual         use_bias_in_fusion_residual = (             config.use_bias_in_fusion_residua...

[View in documentation](modeling_depth_pro.py_docs.md)

### `use_deconv`

Occurrences: 6

Context: ...):     def __init__(self, config: DepthProConfig, use_deconv: bool = True):         super().__init__()        ...

[View in documentation](modeling_depth_pro.py_docs.md)

### `use_fov_model`

Occurrences: 9

Context: ...shape `(batch_size,)`, *optional*, returned when `use_fov_model` is provided):         Field of View Scaler.     ...

[View in documentation](modeling_depth_pro.py_docs.md)

### `use_proj`

Occurrences: 3

Context: ...ims: int,         n_upsample_layers: int,         use_proj: bool = True,         bias: bool = False,     ): ...

[View in documentation](modeling_depth_pro.py_docs.md)

### `use_return_dict`

Occurrences: 2

Context: ..._dict if return_dict is not None else self.config.use_return_dict          encodings = self.encoder(             pi...

[View in documentation](modeling_depth_pro.py_docs.md)

### `width`

Occurrences: 25

Context: ...m Batch."""     batch_size, num_channels, height, width = pixel_values.shape      if height == width == p...

[View in documentation](modeling_depth_pro.py_docs.md)

