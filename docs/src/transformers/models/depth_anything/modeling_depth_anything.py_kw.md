# Keywords: modeling_depth_anything.py

**File**: `src/transformers/models/depth_anything/modeling_depth_anything.py`
**Keywords extracted**: 102

---

## Keyword Index

### `AutoImageProcessor`

Occurrences: 2

Context: ...   ```python         >>> from transformers import AutoImageProcessor, AutoModelForDepthEstimation         >>> import t...

[View in documentation](modeling_depth_anything.py_docs.md)

### `AutoModelForDepthEstimation`

Occurrences: 2

Context: ... >>> from transformers import AutoImageProcessor, AutoModelForDepthEstimation         >>> import torch         >>> import numpy...

[View in documentation](modeling_depth_anything.py_docs.md)

### `DepthAnything`

Occurrences: 3

Context: ...ling_dpt.DPTFeatureFusionStage.__init__ with DPT->DepthAnything     def __init__(self, config: DepthAnythingConfi...

[View in documentation](modeling_depth_anything.py_docs.md)

### `DepthAnythingConfig`

Occurrences: 6

Context: ...ackbone from .configuration_depth_anything import DepthAnythingConfig   logger = logging.get_logger(__name__)  # Genera...

[View in documentation](modeling_depth_anything.py_docs.md)

### `DepthAnythingDepthEstimationHead`

Occurrences: 2

Context: ...on_stage(features)          return output   class DepthAnythingDepthEstimationHead(nn.Module):     """     Output head consisting of...

[View in documentation](modeling_depth_anything.py_docs.md)

### `DepthAnythingFeatureFusionLayer`

Occurrences: 2

Context: ...)          return hidden_state + residual   class DepthAnythingFeatureFusionLayer(nn.Module):     """Feature fusion layer, merges f...

[View in documentation](modeling_depth_anything.py_docs.md)

### `DepthAnythingFeatureFusionStage`

Occurrences: 3

Context: ...idden_state)          return hidden_state   class DepthAnythingFeatureFusionStage(nn.Module):     # Copied from transformers.models...

[View in documentation](modeling_depth_anything.py_docs.md)

### `DepthAnythingForDepthEstimation`

Occurrences: 2

Context: ...al layers) e.g. for KITTI, NYUv2.     """ ) class DepthAnythingForDepthEstimation(DepthAnythingPreTrainedModel):     _no_split_modu...

[View in documentation](modeling_depth_anything.py_docs.md)

### `DepthAnythingNeck`

Occurrences: 3

Context: ...   supports_gradient_checkpointing = True   class DepthAnythingNeck(nn.Module):     """     DepthAnythingNeck. A neck...

[View in documentation](modeling_depth_anything.py_docs.md)

### `DepthAnythingPreActResidualLayer`

Occurrences: 3

Context: ....append(hidden_state)          return out   class DepthAnythingPreActResidualLayer(nn.Module):     """     ResidualConvUnit, pre-act...

[View in documentation](modeling_depth_anything.py_docs.md)

### `DepthAnythingPreTrainedModel`

Occurrences: 3

Context: ...t, it's done in the backend @auto_docstring class DepthAnythingPreTrainedModel(PreTrainedModel):     config: DepthAnythingConfig...

[View in documentation](modeling_depth_anything.py_docs.md)

### `DepthAnythingReassembleLayer`

Occurrences: 2

Context: ...get_logger(__name__)  # General docstring   class DepthAnythingReassembleLayer(nn.Module):     def __init__(self, config, channe...

[View in documentation](modeling_depth_anything.py_docs.md)

### `DepthAnythingReassembleStage`

Occurrences: 3

Context: ...idden_state)          return hidden_state   class DepthAnythingReassembleStage(nn.Module):     """     This class reassembles th...

[View in documentation](modeling_depth_anything.py_docs.md)

### `DepthEstimatorOutput`

Occurrences: 3

Context: ... torch import nn  from ...modeling_outputs import DepthEstimatorOutput from ...modeling_utils import PreTrainedModel fro...

[View in documentation](modeling_depth_anything.py_docs.md)

### `FloatTensor`

Occurrences: 3

Context: ...     Args:             hidden_states (`list[torch.FloatTensor]`, each of shape `(batch_size, sequence_length + ...

[View in documentation](modeling_depth_anything.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2024 TikTok and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modeling_depth_anything.py_docs.md)

### `Image`

Occurrences: 3

Context: ...>> import numpy as np         >>> from PIL import Image         >>> import requests          >>> url = "h...

[View in documentation](modeling_depth_anything.py_docs.md)

### `LiheYoung`

Occurrences: 2

Context: ...e_processor = AutoImageProcessor.from_pretrained("LiheYoung/depth-anything-small-hf")         >>> model = Aut...

[View in documentation](modeling_depth_anything.py_docs.md)

### `LongTensor`

Occurrences: 2

Context: ...torch.FloatTensor,         labels: Optional[torch.LongTensor] = None,         output_attentions: Optional[bool...

[View in documentation](modeling_depth_anything.py_docs.md)

### `ModuleList`

Occurrences: 3

Context: ...    self.config = config         self.layers = nn.ModuleList()         for channels, factor in zip(config.neck...

[View in documentation](modeling_depth_anything.py_docs.md)

### `NotImplementedError`

Occurrences: 1

Context: ...         if labels is not None:             raise NotImplementedError("Training is not implemented yet")          retur...

[View in documentation](modeling_depth_anything.py_docs.md)

### `Optional`

Occurrences: 5

Context: ...orch Depth Anything model."""  from typing import Optional, Union  import torch from torch import nn  from ....

[View in documentation](modeling_depth_anything.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ...epthEstimatorOutput from ...modeling_utils import PreTrainedModel from ...utils import auto_docstring, logging from...

[View in documentation](modeling_depth_anything.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch Depth Anything model."""  from typing import Opti...

[View in documentation](modeling_depth_anything.py_docs.md)

### `ResidualConvUnit`

Occurrences: 1

Context: ...ythingPreActResidualLayer(nn.Module):     """     ResidualConvUnit, pre-activate residual unit.      Args:         c...

[View in documentation](modeling_depth_anything.py_docs.md)

### `TikTok`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2024 TikTok and The HuggingFace Inc. team. All rights reserve...

[View in documentation](modeling_depth_anything.py_docs.md)

### `TypeError`

Occurrences: 1

Context: ...(hidden_states, (tuple, list)):             raise TypeError("hidden_states should be a tuple or list of tenso...

[View in documentation](modeling_depth_anything.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...self.config.neck_hidden_sizes):             raise ValueError("The number of hidden states should be equal to t...

[View in documentation](modeling_depth_anything.py_docs.md)

### `__init__`

Occurrences: 17

Context: ... DepthAnythingReassembleLayer(nn.Module):     def __init__(self, config, channels, factor):         super()....

[View in documentation](modeling_depth_anything.py_docs.md)

### `align_corners`

Occurrences: 3

Context: ...hape[2], hidden_state.shape[3]), mode="bilinear", align_corners=False                 )             hidden_state ...

[View in documentation](modeling_depth_anything.py_docs.md)

### `auto_docstring`

Occurrences: 4

Context: ...utils import PreTrainedModel from ...utils import auto_docstring, logging from ...utils.backbone_utils import load...

[View in documentation](modeling_depth_anything.py_docs.md)

### `backbone_utils`

Occurrences: 1

Context: ...tils import auto_docstring, logging from ...utils.backbone_utils import load_backbone from .configuration_depth_an...

[View in documentation](modeling_depth_anything.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...rainedModel):     config: DepthAnythingConfig     base_model_prefix = "depth_anything"     main_input_name = "pixel_v...

[View in documentation](modeling_depth_anything.py_docs.md)

### `batch_size`

Occurrences: 8

Context: ...tates (`list[torch.FloatTensor]`, each of shape `(batch_size, sequence_length + 1, hidden_size)`):            ...

[View in documentation](modeling_depth_anything.py_docs.md)

### `configuration_depth_anything`

Occurrences: 1

Context: .....utils.backbone_utils import load_backbone from .configuration_depth_anything import DepthAnythingConfig   logger = logging.get...

[View in documentation](modeling_depth_anything.py_docs.md)

### `custom_intro`

Occurrences: 1

Context: ...    return predicted_depth   @auto_docstring(     custom_intro="""     Depth Anything Model with a depth estimat...

[View in documentation](modeling_depth_anything.py_docs.md)

### `defining`

Occurrences: 3

Context: ...gConfig]`):             Model configuration class defining the model architecture.     """      def __init__...

[View in documentation](modeling_depth_anything.py_docs.md)

### `depth_anything`

Occurrences: 2

Context: ...t.DPTPreTrainedModel with DPT->DepthAnything,dpt->depth_anything # avoiding sdpa and flash_attn_2 support, it's do...

[View in documentation](modeling_depth_anything.py_docs.md)

### `depth_estimation_type`

Occurrences: 3

Context: ...el_size=1, stride=1, padding=0)         if config.depth_estimation_type == "relative":             self.activation2 = nn....

[View in documentation](modeling_depth_anything.py_docs.md)

### `different`

Occurrences: 1

Context: ..."""Feature fusion layer, merges feature maps from different stages.      Args:         config (`[DepthAnythin...

[View in documentation](modeling_depth_anything.py_docs.md)

### `feature_maps`

Occurrences: 1

Context: ...entions         )         hidden_states = outputs.feature_maps          _, _, height, width = pixel_values.shape...

[View in documentation](modeling_depth_anything.py_docs.md)

### `forward`

Occurrences: 9

Context: ...ormers.models.dpt.modeling_dpt.DPTReassembleLayer.forward     def forward(self, hidden_state):         hidd...

[View in documentation](modeling_depth_anything.py_docs.md)

### `forward_with_filtered_kwargs`

Occurrences: 1

Context: ...utput_attentions          outputs = self.backbone.forward_with_filtered_kwargs(             pixel_values, output_hidden_states=o...

[View in documentation](modeling_depth_anything.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...         >>> image_processor = AutoImageProcessor.from_pretrained("LiheYoung/depth-anything-small-hf")         >>> ...

[View in documentation](modeling_depth_anything.py_docs.md)

### `fused_hidden_state`

Occurrences: 6

Context: ...s[::-1]          fused_hidden_states = []         fused_hidden_state = None          for idx, (hidden_state, layer) in...

[View in documentation](modeling_depth_anything.py_docs.md)

### `fused_hidden_states`

Occurrences: 3

Context: ...     hidden_states = hidden_states[::-1]          fused_hidden_states = []         fused_hidden_state = None          f...

[View in documentation](modeling_depth_anything.py_docs.md)

### `fusion_hidden_size`

Occurrences: 8

Context: ...self.convolution1 = nn.Conv2d(             config.fusion_hidden_size,             config.fusion_hidden_size,          ...

[View in documentation](modeling_depth_anything.py_docs.md)

### `fusion_stage`

Occurrences: 2

Context: ...ng=1, bias=False))          # fusion         self.fusion_stage = DepthAnythingFeatureFusionStage(config)      de...

[View in documentation](modeling_depth_anything.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...ing import DepthAnythingConfig   logger = logging.get_logger(__name__)  # General docstring   class DepthAnyth...

[View in documentation](modeling_depth_anything.py_docs.md)

### `head_hidden_size`

Occurrences: 2

Context: ...     self.conv2 = nn.Conv2d(features // 2, config.head_hidden_size, kernel_size=3, stride=1, padding=1)         self...

[View in documentation](modeling_depth_anything.py_docs.md)

### `head_in_index`

Occurrences: 3

Context: ...config):         super().__init__()          self.head_in_index = config.head_in_index         self.patch_size = ...

[View in documentation](modeling_depth_anything.py_docs.md)

### `hidden_size`

Occurrences: 3

Context: ... each of shape `(batch_size, sequence_length + 1, hidden_size)`):                 List of hidden states from th...

[View in documentation](modeling_depth_anything.py_docs.md)

### `hidden_state`

Occurrences: 45

Context: ....DPTReassembleLayer.forward     def forward(self, hidden_state):         hidden_state = self.projection(hidden_s...

[View in documentation](modeling_depth_anything.py_docs.md)

### `hidden_states`

Occurrences: 28

Context: ...=channels, factor=factor))      def forward(self, hidden_states: list[torch.Tensor], patch_height=None, patch_wid...

[View in documentation](modeling_depth_anything.py_docs.md)

### `image_processor`

Occurrences: 3

Context: ...(requests.get(url, stream=True).raw)          >>> image_processor = AutoImageProcessor.from_pretrained("LiheYoung/d...

[View in documentation](modeling_depth_anything.py_docs.md)

### `in_channels`

Occurrences: 1

Context: ...().__init__()         self.projection = nn.Conv2d(in_channels=config.reassemble_hidden_size, out_channels=chann...

[View in documentation](modeling_depth_anything.py_docs.md)

### `input_modalities`

Occurrences: 1

Context: ...nything"     main_input_name = "pixel_values"     input_modalities = "image"     supports_gradient_checkpointing = T...

[View in documentation](modeling_depth_anything.py_docs.md)

### `kernel_size`

Occurrences: 10

Context: ...ig.reassemble_hidden_size, out_channels=channels, kernel_size=1)          # up/down sampling depending on facto...

[View in documentation](modeling_depth_anything.py_docs.md)

### `load_backbone`

Occurrences: 2

Context: ...ring, logging from ...utils.backbone_utils import load_backbone from .configuration_depth_anything import DepthAn...

[View in documentation](modeling_depth_anything.py_docs.md)

### `main_input_name`

Occurrences: 1

Context: ...nfig     base_model_prefix = "depth_anything"     main_input_name = "pixel_values"     input_modalities = "image"  ...

[View in documentation](modeling_depth_anything.py_docs.md)

### `max_depth`

Occurrences: 3

Context: ...pe: {config.depth_estimation_type}")         self.max_depth = config.max_depth      def forward(self, hidden_...

[View in documentation](modeling_depth_anything.py_docs.md)

### `modeling_dpt`

Occurrences: 3

Context: ...ing=1)      # Copied from transformers.models.dpt.modeling_dpt.DPTReassembleLayer.forward     def forward(self, ...

[View in documentation](modeling_depth_anything.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ...Union  import torch from torch import nn  from ...modeling_outputs import DepthEstimatorOutput from ...modeling_util...

[View in documentation](modeling_depth_anything.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...eling_outputs import DepthEstimatorOutput from ...modeling_utils import PreTrainedModel from ...utils import auto_...

[View in documentation](modeling_depth_anything.py_docs.md)

### `neck_hidden_sizes`

Occurrences: 5

Context: ...mension of the hidden states according to `config.neck_hidden_sizes`.     3. Resizing the spatial dimensions (height,...

[View in documentation](modeling_depth_anything.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...age, return_tensors="pt")          >>> with torch.no_grad():         ...     outputs = model(**inputs)     ...

[View in documentation](modeling_depth_anything.py_docs.md)

### `num_channels`

Occurrences: 3

Context: ...en_states):             # reshape to (batch_size, num_channels, height, width)             hidden_state = hidden...

[View in documentation](modeling_depth_anything.py_docs.md)

### `numpy`

Occurrences: 2

Context: ...ation         >>> import torch         >>> import numpy as np         >>> from PIL import Image         >...

[View in documentation](modeling_depth_anything.py_docs.md)

### `out_channels`

Occurrences: 1

Context: ...Conv2d(in_channels=config.reassemble_hidden_size, out_channels=channels, kernel_size=1)          # up/down sampl...

[View in documentation](modeling_depth_anything.py_docs.md)

### `output_attentions`

Occurrences: 7

Context: ...abels: Optional[torch.LongTensor] = None,         output_attentions: Optional[bool] = None,         output_hidden_sta...

[View in documentation](modeling_depth_anything.py_docs.md)

### `output_hidden_states`

Occurrences: 9

Context: ...output_attentions: Optional[bool] = None,         output_hidden_states: Optional[bool] = None,         return_dict: Opti...

[View in documentation](modeling_depth_anything.py_docs.md)

### `patch_height`

Occurrences: 9

Context: ... forward(self, hidden_states: list[torch.Tensor], patch_height=None, patch_width=None) -> list[torch.Tensor]:   ...

[View in documentation](modeling_depth_anything.py_docs.md)

### `patch_size`

Occurrences: 8

Context: ...head_in_index = config.head_in_index         self.patch_size = config.patch_size          features = config.fu...

[View in documentation](modeling_depth_anything.py_docs.md)

### `patch_width`

Occurrences: 9

Context: ...en_states: list[torch.Tensor], patch_height=None, patch_width=None) -> list[torch.Tensor]:         """         ...

[View in documentation](modeling_depth_anything.py_docs.md)

### `pixel_values`

Occurrences: 4

Context: ..._prefix = "depth_anything"     main_input_name = "pixel_values"     input_modalities = "image"     supports_grad...

[View in documentation](modeling_depth_anything.py_docs.md)

### `post_init`

Occurrences: 1

Context: ...e weights and apply final processing         self.post_init()      @auto_docstring     def forward(         s...

[View in documentation](modeling_depth_anything.py_docs.md)

### `post_process_depth_estimation`

Occurrences: 1

Context: ...      >>> post_processed_output = image_processor.post_process_depth_estimation(         ...     outputs,         ...     target_...

[View in documentation](modeling_depth_anything.py_docs.md)

### `post_processed_output`

Occurrences: 2

Context: ...   >>> # interpolate to original size         >>> post_processed_output = image_processor.post_process_depth_estimation( ...

[View in documentation](modeling_depth_anything.py_docs.md)

### `predicted_depth`

Occurrences: 23

Context: ...ates = hidden_states[self.head_in_index]          predicted_depth = self.conv1(hidden_states)         predicted_dep...

[View in documentation](modeling_depth_anything.py_docs.md)

### `reassemble_factors`

Occurrences: 1

Context: ...s, factor in zip(config.neck_hidden_sizes, config.reassemble_factors):             self.layers.append(DepthAnythingRea...

[View in documentation](modeling_depth_anything.py_docs.md)

### `reassemble_hidden_size`

Occurrences: 1

Context: ...   self.projection = nn.Conv2d(in_channels=config.reassemble_hidden_size, out_channels=channels, kernel_size=1)          #...

[View in documentation](modeling_depth_anything.py_docs.md)

### `reassemble_stage`

Occurrences: 2

Context: ...it__()         self.config = config          self.reassemble_stage = DepthAnythingReassembleStage(config)          s...

[View in documentation](modeling_depth_anything.py_docs.md)

### `reassembles`

Occurrences: 1

Context: ...eassembleStage(nn.Module):     """     This class reassembles the hidden states of the backbone into image-like...

[View in documentation](modeling_depth_anything.py_docs.md)

### `requests`

Occurrences: 2

Context: ...     >>> from PIL import Image         >>> import requests          >>> url = "http://images.cocodataset.org...

[View in documentation](modeling_depth_anything.py_docs.md)

### `return_dict`

Occurrences: 5

Context: ...put_hidden_states: Optional[bool] = None,         return_dict: Optional[bool] = None,     ) -> Union[tuple[torc...

[View in documentation](modeling_depth_anything.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...       >>> inputs = image_processor(images=image, return_tensors="pt")          >>> with torch.no_grad():         ...

[View in documentation](modeling_depth_anything.py_docs.md)

### `scale_factor`

Occurrences: 1

Context: ...sidual_layer2(hidden_state)          modifier = {"scale_factor": 2} if size is None else {"size": size}         ...

[View in documentation](modeling_depth_anything.py_docs.md)

### `sequence_length`

Occurrences: 2

Context: ...[torch.FloatTensor]`, each of shape `(batch_size, sequence_length + 1, hidden_size)`):                 List of hidd...

[View in documentation](modeling_depth_anything.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ..."pixel_values"     input_modalities = "image"     supports_gradient_checkpointing = True   class DepthAnythingNeck(nn.Module):     ...

[View in documentation](modeling_depth_anything.py_docs.md)

### `target_sizes`

Occurrences: 1

Context: ...imation(         ...     outputs,         ...     target_sizes=[(image.height, image.width)],         ... )     ...

[View in documentation](modeling_depth_anything.py_docs.md)

### `torch`

Occurrences: 18

Context: ...l."""  from typing import Optional, Union  import torch from torch import nn  from ...modeling_outputs im...

[View in documentation](modeling_depth_anything.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...de=int(1 / factor), padding=1)      # Copied from transformers.models.dpt.modeling_dpt.DPTReassembleLayer.forwar...

[View in documentation](modeling_depth_anything.py_docs.md)

### `transformers.models.dpt.modeling_dpt.DPTFeatureFusionStage.__init__`

Occurrences: 1

Context: ...gFeatureFusionStage(nn.Module):     # Copied from transformers.models.dpt.modeling_dpt.DPTFeatureFusionStage.__init__ with DPT->DepthAnything     def __init__(self, co...

[View in documentation](modeling_depth_anything.py_docs.md)

### `transformers.models.dpt.modeling_dpt.DPTPreTrainedModel`

Occurrences: 1

Context: ...     return fused_hidden_states   # Modified from transformers.models.dpt.modeling_dpt.DPTPreTrainedModel with DPT->DepthAnything,dpt->depth_anything # avo...

[View in documentation](modeling_depth_anything.py_docs.md)

### `transformers.models.dpt.modeling_dpt.DPTReassembleLayer.forward`

Occurrences: 1

Context: ...de=int(1 / factor), padding=1)      # Copied from transformers.models.dpt.modeling_dpt.DPTReassembleLayer.forward     def forward(self, hidden_state):         hidd...

[View in documentation](modeling_depth_anything.py_docs.md)

### `typing`

Occurrences: 1

Context: ...icense. """PyTorch Depth Anything model."""  from typing import Optional, Union  import torch from torch i...

[View in documentation](modeling_depth_anything.py_docs.md)

### `use_return_dict`

Occurrences: 1

Context: ..._dict if return_dict is not None else self.config.use_return_dict         output_hidden_states = (             outp...

[View in documentation](modeling_depth_anything.py_docs.md)

