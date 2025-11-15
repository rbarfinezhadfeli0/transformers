# Keywords: modeling_prompt_depth_anything.py

**File**: `src/transformers/models/prompt_depth_anything/modeling_prompt_depth_anything.py`
**Keywords extracted**: 110

---

## Keyword Index

### `AutoImageProcessor`

Occurrences: 2

Context: ...   ```python         >>> from transformers import AutoImageProcessor, AutoModelForDepthEstimation         >>> import t...

[View in documentation](modeling_prompt_depth_anything.py_docs.md)

### `AutoModelForDepthEstimation`

Occurrences: 2

Context: ... >>> from transformers import AutoImageProcessor, AutoModelForDepthEstimation         >>> import torch         >>> import numpy...

[View in documentation](modeling_prompt_depth_anything.py_docs.md)

### `DepthAnything`

Occurrences: 2

Context: ...t requests          >>> url = "https://github.com/DepthAnything/PromptDA/blob/main/assets/example_images/image.jp...

[View in documentation](modeling_prompt_depth_anything.py_docs.md)

### `DepthEstimatorOutput`

Occurrences: 3

Context: ...import torch_int  from ...modeling_outputs import DepthEstimatorOutput from ...modeling_utils import PreTrainedModel fro...

[View in documentation](modeling_prompt_depth_anything.py_docs.md)

### `FloatTensor`

Occurrences: 5

Context: ...     Args:             hidden_states (`list[torch.FloatTensor]`, each of shape `(batch_size, sequence_length + ...

[View in documentation](modeling_prompt_depth_anything.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨 # Copyright 2025 The HuggingFace Team. All rights reserved. # Licensed under the A...

[View in documentation](modeling_prompt_depth_anything.py_docs.md)

### `Image`

Occurrences: 4

Context: ...>> import numpy as np         >>> from PIL import Image         >>> import requests          >>> url = "h...

[View in documentation](modeling_prompt_depth_anything.py_docs.md)

### `LongTensor`

Occurrences: 1

Context: ...oatTensor] = None,         labels: Optional[torch.LongTensor] = None,         output_attentions: Optional[bool...

[View in documentation](modeling_prompt_depth_anything.py_docs.md)

### `ModuleList`

Occurrences: 3

Context: ...      super().__init__()         self.layers = nn.ModuleList()         for _ in range(len(config.neck_hidden_s...

[View in documentation](modeling_prompt_depth_anything.py_docs.md)

### `NotImplementedError`

Occurrences: 1

Context: ...         if labels is not None:             raise NotImplementedError("Training is not implemented yet")          retur...

[View in documentation](modeling_prompt_depth_anything.py_docs.md)

### `Optional`

Occurrences: 9

Context: ...limitations under the License. from typing import Optional, Union  import torch import torch.nn as nn  from ...

[View in documentation](modeling_prompt_depth_anything.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ...epthEstimatorOutput from ...modeling_utils import PreTrainedModel from ...utils import auto_docstring from ...utils...

[View in documentation](modeling_prompt_depth_anything.py_docs.md)

### `PromptDepthAnything`

Occurrences: 1

Context: ...d produces another list of tensors as output. For PromptDepthAnything, it includes 2 stages:      * PromptDepthAnything...

[View in documentation](modeling_prompt_depth_anything.py_docs.md)

### `PromptDepthAnythingConfig`

Occurrences: 9

Context: ... from .configuration_prompt_depth_anything import PromptDepthAnythingConfig   class PromptDepthAnythingLayer(nn.Module):     ...

[View in documentation](modeling_prompt_depth_anything.py_docs.md)

### `PromptDepthAnythingDepthEstimationHead`

Occurrences: 2

Context: ...tate)          return fused_hidden_states   class PromptDepthAnythingDepthEstimationHead(nn.Module):     """     Output head consisting of...

[View in documentation](modeling_prompt_depth_anything.py_docs.md)

### `PromptDepthAnythingFeatureFusionLayer`

Occurrences: 2

Context: ...)          return hidden_state + residual   class PromptDepthAnythingFeatureFusionLayer(nn.Module):     """Feature fusion layer, merges f...

[View in documentation](modeling_prompt_depth_anything.py_docs.md)

### `PromptDepthAnythingFeatureFusionStage`

Occurrences: 3

Context: ...idden_state)          return hidden_state   class PromptDepthAnythingFeatureFusionStage(nn.Module):     def __init__(self, config: Prompt...

[View in documentation](modeling_prompt_depth_anything.py_docs.md)

### `PromptDepthAnythingForDepthEstimation`

Occurrences: 2

Context: ...al layers) e.g. for KITTI, NYUv2.     """ ) class PromptDepthAnythingForDepthEstimation(PromptDepthAnythingPreTrainedModel):     _no_spli...

[View in documentation](modeling_prompt_depth_anything.py_docs.md)

### `PromptDepthAnythingLayer`

Occurrences: 2

Context: ...anything import PromptDepthAnythingConfig   class PromptDepthAnythingLayer(nn.Module):     def __init__(self, config: Prompt...

[View in documentation](modeling_prompt_depth_anything.py_docs.md)

### `PromptDepthAnythingNeck`

Occurrences: 3

Context: ....append(hidden_state)          return out   class PromptDepthAnythingNeck(nn.Module):     """     PromptDepthAnythingNeck. ...

[View in documentation](modeling_prompt_depth_anything.py_docs.md)

### `PromptDepthAnythingPreActResidualLayer`

Occurrences: 3

Context: ...hidden_state)         return hidden_state   class PromptDepthAnythingPreActResidualLayer(nn.Module):     """     ResidualConvUnit, pre-act...

[View in documentation](modeling_prompt_depth_anything.py_docs.md)

### `PromptDepthAnythingPreTrainedModel`

Occurrences: 3

Context: ...   return predicted_depth   @auto_docstring class PromptDepthAnythingPreTrainedModel(PreTrainedModel):     config: PromptDepthAnything...

[View in documentation](modeling_prompt_depth_anything.py_docs.md)

### `PromptDepthAnythingReassembleLayer`

Occurrences: 2

Context: ...   supports_gradient_checkpointing = True   class PromptDepthAnythingReassembleLayer(nn.Module):     def __init__(self, config: Prompt...

[View in documentation](modeling_prompt_depth_anything.py_docs.md)

### `PromptDepthAnythingReassembleStage`

Occurrences: 3

Context: ...idden_state)          return hidden_state   class PromptDepthAnythingReassembleStage(nn.Module):     """     This class reassembles th...

[View in documentation](modeling_prompt_depth_anything.py_docs.md)

### `ResidualConvUnit`

Occurrences: 1

Context: ...ythingPreActResidualLayer(nn.Module):     """     ResidualConvUnit, pre-activate residual unit.      Args:         c...

[View in documentation](modeling_prompt_depth_anything.py_docs.md)

### `TypeError`

Occurrences: 1

Context: ...(hidden_states, (tuple, list)):             raise TypeError("hidden_states should be a tuple or list of tenso...

[View in documentation](modeling_prompt_depth_anything.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...n2 = nn.Sigmoid()         else:             raise ValueError(f"Unknown depth estimation type: {config.depth_es...

[View in documentation](modeling_prompt_depth_anything.py_docs.md)

### `__init__`

Occurrences: 18

Context: ...lass PromptDepthAnythingLayer(nn.Module):     def __init__(self, config: PromptDepthAnythingConfig):        ...

[View in documentation](modeling_prompt_depth_anything.py_docs.md)

### `align_corners`

Occurrences: 4

Context: ...al, size=hidden_state.shape[2:], mode="bilinear", align_corners=False                 )             hidden_state ...

[View in documentation](modeling_prompt_depth_anything.py_docs.md)

### `arkit_depth`

Occurrences: 1

Context: ...Anything/PromptDA/blob/main/assets/example_images/arkit_depth.png?raw=true"         >>> prompt_depth = Image.op...

[View in documentation](modeling_prompt_depth_anything.py_docs.md)

### `auto_docstring`

Occurrences: 4

Context: ...utils import PreTrainedModel from ...utils import auto_docstring from ...utils.backbone_utils import load_backbone...

[View in documentation](modeling_prompt_depth_anything.py_docs.md)

### `backbone_utils`

Occurrences: 1

Context: ...from ...utils import auto_docstring from ...utils.backbone_utils import load_backbone from .configuration_prompt_d...

[View in documentation](modeling_prompt_depth_anything.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...Model):     config: PromptDepthAnythingConfig     base_model_prefix = "prompt_depth_anything"     main_input_name = "...

[View in documentation](modeling_prompt_depth_anything.py_docs.md)

### `batch_size`

Occurrences: 14

Context: ...th = self.activation2(predicted_depth)         # (batch_size, 1, height, width) -> (batch_size, height, width)...

[View in documentation](modeling_prompt_depth_anything.py_docs.md)

### `configuration_prompt_depth_anything`

Occurrences: 1

Context: .....utils.backbone_utils import load_backbone from .configuration_prompt_depth_anything import PromptDepthAnythingConfig   class PromptDe...

[View in documentation](modeling_prompt_depth_anything.py_docs.md)

### `custom_intro`

Occurrences: 1

Context: ...th)          return output   @auto_docstring(     custom_intro="""     Prompt Depth Anything Model with a depth ...

[View in documentation](modeling_prompt_depth_anything.py_docs.md)

### `defining`

Occurrences: 3

Context: ...gConfig]`):             Model configuration class defining the model architecture.     """      def __init__...

[View in documentation](modeling_prompt_depth_anything.py_docs.md)

### `depth_estimation_type`

Occurrences: 3

Context: ...el_size=1, stride=1, padding=0)         if config.depth_estimation_type == "relative":             self.activation2 = nn....

[View in documentation](modeling_prompt_depth_anything.py_docs.md)

### `depth_max`

Occurrences: 7

Context: ...eshape(batch_size, -1), dim=1).values             depth_max = torch.max(prompt_depth.reshape(batch_size, -1),...

[View in documentation](modeling_prompt_depth_anything.py_docs.md)

### `depth_min`

Occurrences: 9

Context: ...   batch_size = prompt_depth.shape[0]             depth_min = torch.min(prompt_depth.reshape(batch_size, -1),...

[View in documentation](modeling_prompt_depth_anything.py_docs.md)

### `different`

Occurrences: 1

Context: ..."""Feature fusion layer, merges feature maps from different stages.      Args:         config (`[PromptDepthA...

[View in documentation](modeling_prompt_depth_anything.py_docs.md)

### `example_images`

Occurrences: 2

Context: ...ithub.com/DepthAnything/PromptDA/blob/main/assets/example_images/image.jpg?raw=true"         >>> image = Image.ope...

[View in documentation](modeling_prompt_depth_anything.py_docs.md)

### `feature_maps`

Occurrences: 1

Context: ...entions         )         hidden_states = outputs.feature_maps          _, _, height, width = pixel_values.shape...

[View in documentation](modeling_prompt_depth_anything.py_docs.md)

### `forward`

Occurrences: 9

Context: ...ding=1,             bias=True,         )      def forward(self, prompt_depth: torch.Tensor) -> torch.Tensor...

[View in documentation](modeling_prompt_depth_anything.py_docs.md)

### `forward_with_filtered_kwargs`

Occurrences: 1

Context: ...utput_attentions          outputs = self.backbone.forward_with_filtered_kwargs(             pixel_values, output_hidden_states=o...

[View in documentation](modeling_prompt_depth_anything.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...         >>> image_processor = AutoImageProcessor.from_pretrained("depth-anything/prompt-depth-anything-vits-hf")  ...

[View in documentation](modeling_prompt_depth_anything.py_docs.md)

### `fused_hidden_state`

Occurrences: 6

Context: ...s[::-1]          fused_hidden_states = []         fused_hidden_state = None          for idx, (hidden_state, layer) in...

[View in documentation](modeling_prompt_depth_anything.py_docs.md)

### `fused_hidden_states`

Occurrences: 3

Context: ...     hidden_states = hidden_states[::-1]          fused_hidden_states = []         fused_hidden_state = None          f...

[View in documentation](modeling_prompt_depth_anything.py_docs.md)

### `fusion_hidden_size`

Occurrences: 13

Context: ...n1 = nn.Conv2d(             1,             config.fusion_hidden_size,             kernel_size=3,             stride=1,...

[View in documentation](modeling_prompt_depth_anything.py_docs.md)

### `fusion_stage`

Occurrences: 2

Context: ...ng=1, bias=False))          # fusion         self.fusion_stage = PromptDepthAnythingFeatureFusionStage(config)  ...

[View in documentation](modeling_prompt_depth_anything.py_docs.md)

### `head_hidden_size`

Occurrences: 2

Context: ...     self.conv2 = nn.Conv2d(features // 2, config.head_hidden_size, kernel_size=3, stride=1, padding=1)         self...

[View in documentation](modeling_prompt_depth_anything.py_docs.md)

### `head_in_index`

Occurrences: 2

Context: ...config):         super().__init__()          self.head_in_index = config.head_in_index         self.patch_size = ...

[View in documentation](modeling_prompt_depth_anything.py_docs.md)

### `hidden_size`

Occurrences: 3

Context: ... each of shape `(batch_size, sequence_length + 1, hidden_size)`):                 List of hidden states from th...

[View in documentation](modeling_prompt_depth_anything.py_docs.md)

### `hidden_state`

Occurrences: 57

Context: ...mpt_depth: torch.Tensor) -> torch.Tensor:         hidden_state = self.convolution1(prompt_depth)         hidden_...

[View in documentation](modeling_prompt_depth_anything.py_docs.md)

### `hidden_states`

Occurrences: 28

Context: ...eatureFusionLayer(config))      def forward(self, hidden_states, size=None, prompt_depth=None):         # reversi...

[View in documentation](modeling_prompt_depth_anything.py_docs.md)

### `image_processor`

Occurrences: 3

Context: ...(requests.get(url, stream=True).raw)          >>> image_processor = AutoImageProcessor.from_pretrained("depth-anyth...

[View in documentation](modeling_prompt_depth_anything.py_docs.md)

### `in_channels`

Occurrences: 1

Context: ...().__init__()         self.projection = nn.Conv2d(in_channels=config.reassemble_hidden_size, out_channels=chann...

[View in documentation](modeling_prompt_depth_anything.py_docs.md)

### `input_modalities`

Occurrences: 1

Context: ...nything"     main_input_name = "pixel_values"     input_modalities = "image"     supports_gradient_checkpointing = T...

[View in documentation](modeling_prompt_depth_anything.py_docs.md)

### `kernel_size`

Occurrences: 13

Context: ...           config.fusion_hidden_size,             kernel_size=3,             stride=1,             padding=1,  ...

[View in documentation](modeling_prompt_depth_anything.py_docs.md)

### `load_backbone`

Occurrences: 2

Context: ...uto_docstring from ...utils.backbone_utils import load_backbone from .configuration_prompt_depth_anything import ...

[View in documentation](modeling_prompt_depth_anything.py_docs.md)

### `main_input_name`

Occurrences: 1

Context: ...  base_model_prefix = "prompt_depth_anything"     main_input_name = "pixel_values"     input_modalities = "image"  ...

[View in documentation](modeling_prompt_depth_anything.py_docs.md)

### `max_depth`

Occurrences: 2

Context: ...pe: {config.depth_estimation_type}")         self.max_depth = config.max_depth      def forward(self, hidden_...

[View in documentation](modeling_prompt_depth_anything.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ...nsformers.utils.generic import torch_int  from ...modeling_outputs import DepthEstimatorOutput from ...modeling_util...

[View in documentation](modeling_prompt_depth_anything.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...eling_outputs import DepthEstimatorOutput from ...modeling_utils import PreTrainedModel from ...utils import auto_...

[View in documentation](modeling_prompt_depth_anything.py_docs.md)

### `modular_prompt_depth_anything`

Occurrences: 2

Context: ...rom src/transformers/models/prompt_depth_anything/modular_prompt_depth_anything.py. #               Do NOT edit this file manuall...

[View in documentation](modeling_prompt_depth_anything.py_docs.md)

### `multi`

Occurrences: 1

Context: ... the sparse or low-resolution depth obtained from multi-view geometry or a             low-resolution dep...

[View in documentation](modeling_prompt_depth_anything.py_docs.md)

### `neck_hidden_sizes`

Occurrences: 5

Context: ...nn.ModuleList()         for _ in range(len(config.neck_hidden_sizes)):             self.layers.append(PromptDepthAnyt...

[View in documentation](modeling_prompt_depth_anything.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...rompt_depth=prompt_depth)          >>> with torch.no_grad():         ...     outputs = model(**inputs)     ...

[View in documentation](modeling_prompt_depth_anything.py_docs.md)

### `num_channels`

Occurrences: 3

Context: ...en_states):             # reshape to (batch_size, num_channels, height, width)             hidden_state = hidden...

[View in documentation](modeling_prompt_depth_anything.py_docs.md)

### `numpy`

Occurrences: 2

Context: ...ation         >>> import torch         >>> import numpy as np         >>> from PIL import Image         >...

[View in documentation](modeling_prompt_depth_anything.py_docs.md)

### `out_channels`

Occurrences: 1

Context: ...Conv2d(in_channels=config.reassemble_hidden_size, out_channels=channels, kernel_size=1)          # up/down sampl...

[View in documentation](modeling_prompt_depth_anything.py_docs.md)

### `output_attentions`

Occurrences: 7

Context: ...abels: Optional[torch.LongTensor] = None,         output_attentions: Optional[bool] = None,         output_hidden_sta...

[View in documentation](modeling_prompt_depth_anything.py_docs.md)

### `output_hidden_states`

Occurrences: 9

Context: ...output_attentions: Optional[bool] = None,         output_hidden_states: Optional[bool] = None,         return_dict: Opti...

[View in documentation](modeling_prompt_depth_anything.py_docs.md)

### `patch_height`

Occurrences: 9

Context: ... forward(self, hidden_states: list[torch.Tensor], patch_height: int, patch_width: int) -> torch.Tensor:         ...

[View in documentation](modeling_prompt_depth_anything.py_docs.md)

### `patch_size`

Occurrences: 8

Context: ...head_in_index = config.head_in_index         self.patch_size = config.patch_size          features = config.fu...

[View in documentation](modeling_prompt_depth_anything.py_docs.md)

### `patch_width`

Occurrences: 9

Context: ...en_states: list[torch.Tensor], patch_height: int, patch_width: int) -> torch.Tensor:         hidden_states = hi...

[View in documentation](modeling_prompt_depth_anything.py_docs.md)

### `pixel_values`

Occurrences: 4

Context: ... = "prompt_depth_anything"     main_input_name = "pixel_values"     input_modalities = "image"     supports_grad...

[View in documentation](modeling_prompt_depth_anything.py_docs.md)

### `post_init`

Occurrences: 1

Context: ...e weights and apply final processing         self.post_init()      @auto_docstring     def forward(         s...

[View in documentation](modeling_prompt_depth_anything.py_docs.md)

### `post_process_depth_estimation`

Occurrences: 1

Context: ...      >>> post_processed_output = image_processor.post_process_depth_estimation(         ...     outputs,         ...     target_...

[View in documentation](modeling_prompt_depth_anything.py_docs.md)

### `post_processed_output`

Occurrences: 2

Context: ...   >>> # interpolate to original size         >>> post_processed_output = image_processor.post_process_depth_estimation( ...

[View in documentation](modeling_prompt_depth_anything.py_docs.md)

### `predicted_depth`

Occurrences: 26

Context: ...       hidden_states = hidden_states[-1]          predicted_depth = self.conv1(hidden_states)         target_height...

[View in documentation](modeling_prompt_depth_anything.py_docs.md)

### `prompt_depth`

Occurrences: 29

Context: ...      bias=True,         )      def forward(self, prompt_depth: torch.Tensor) -> torch.Tensor:         hidden_st...

[View in documentation](modeling_prompt_depth_anything.py_docs.md)

### `prompt_depth_anything`

Occurrences: 2

Context: ...omatically generated from src/transformers/models/prompt_depth_anything/modular_prompt_depth_anything.py. #              ...

[View in documentation](modeling_prompt_depth_anything.py_docs.md)

### `prompt_depth_layer`

Occurrences: 2

Context: ...hAnythingPreActResidualLayer(config)         self.prompt_depth_layer = PromptDepthAnythingLayer(config)      def forwa...

[View in documentation](modeling_prompt_depth_anything.py_docs.md)

### `prompt_depth_url`

Occurrences: 2

Context: ...hing/prompt-depth-anything-vits-hf")          >>> prompt_depth_url = "https://github.com/DepthAnything/PromptDA/blob...

[View in documentation](modeling_prompt_depth_anything.py_docs.md)

### `reassemble_factors`

Occurrences: 1

Context: ...s, factor in zip(config.neck_hidden_sizes, config.reassemble_factors):             self.layers.append(PromptDepthAnyth...

[View in documentation](modeling_prompt_depth_anything.py_docs.md)

### `reassemble_hidden_size`

Occurrences: 1

Context: ...   self.projection = nn.Conv2d(in_channels=config.reassemble_hidden_size, out_channels=channels, kernel_size=1)          #...

[View in documentation](modeling_prompt_depth_anything.py_docs.md)

### `reassemble_stage`

Occurrences: 2

Context: ...it__()         self.config = config          self.reassemble_stage = PromptDepthAnythingReassembleStage(config)     ...

[View in documentation](modeling_prompt_depth_anything.py_docs.md)

### `reassembles`

Occurrences: 1

Context: ...eassembleStage(nn.Module):     """     This class reassembles the hidden states of the backbone into image-like...

[View in documentation](modeling_prompt_depth_anything.py_docs.md)

### `requests`

Occurrences: 3

Context: ...     >>> from PIL import Image         >>> import requests          >>> url = "https://github.com/DepthAnyth...

[View in documentation](modeling_prompt_depth_anything.py_docs.md)

### `return_dict`

Occurrences: 5

Context: ...put_hidden_states: Optional[bool] = None,         return_dict: Optional[bool] = None,     ) -> Union[tuple[torc...

[View in documentation](modeling_prompt_depth_anything.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...       >>> inputs = image_processor(images=image, return_tensors="pt", prompt_depth=prompt_depth)          >>> wit...

[View in documentation](modeling_prompt_depth_anything.py_docs.md)

### `scale_factor`

Occurrences: 1

Context: ..._state = hidden_state + res          modifier = {"scale_factor": 2} if size is None else {"size": size}         ...

[View in documentation](modeling_prompt_depth_anything.py_docs.md)

### `sequence_length`

Occurrences: 2

Context: ...[torch.FloatTensor]`, each of shape `(batch_size, sequence_length + 1, hidden_size)`):                 List of hidd...

[View in documentation](modeling_prompt_depth_anything.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ..."pixel_values"     input_modalities = "image"     supports_gradient_checkpointing = True   class PromptDepthAnythingReassembleLayer...

[View in documentation](modeling_prompt_depth_anything.py_docs.md)

### `target_height`

Occurrences: 2

Context: ...edicted_depth = self.conv1(hidden_states)         target_height = torch_int(patch_height * self.patch_size)      ...

[View in documentation](modeling_prompt_depth_anything.py_docs.md)

### `target_sizes`

Occurrences: 1

Context: ...imation(         ...     outputs,         ...     target_sizes=[(image.height, image.width)],         ... )     ...

[View in documentation](modeling_prompt_depth_anything.py_docs.md)

### `target_width`

Occurrences: 2

Context: ...torch_int(patch_height * self.patch_size)         target_width = torch_int(patch_width * self.patch_size)       ...

[View in documentation](modeling_prompt_depth_anything.py_docs.md)

### `torch`

Occurrences: 24

Context: ...cense. from typing import Optional, Union  import torch import torch.nn as nn  from transformers.utils.ge...

[View in documentation](modeling_prompt_depth_anything.py_docs.md)

### `torch.nn`

Occurrences: 1

Context: ...yping import Optional, Union  import torch import torch.nn as nn  from transformers.utils.generic import tor...

[View in documentation](modeling_prompt_depth_anything.py_docs.md)

### `torch_int`

Occurrences: 4

Context: ....nn as nn  from transformers.utils.generic import torch_int  from ...modeling_outputs import DepthEstimatorOu...

[View in documentation](modeling_prompt_depth_anything.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...   This file was automatically generated from src/transformers/models/prompt_depth_anything/modular_prompt_depth...

[View in documentation](modeling_prompt_depth_anything.py_docs.md)

### `transformers.utils.generic`

Occurrences: 1

Context: ..., Union  import torch import torch.nn as nn  from transformers.utils.generic import torch_int  from ...modeling_outputs import...

[View in documentation](modeling_prompt_depth_anything.py_docs.md)

### `typing`

Occurrences: 1

Context: ...issions and # limitations under the License. from typing import Optional, Union  import torch import torch...

[View in documentation](modeling_prompt_depth_anything.py_docs.md)

### `use_return_dict`

Occurrences: 1

Context: ..._dict if return_dict is not None else self.config.use_return_dict         output_hidden_states = (             outp...

[View in documentation](modeling_prompt_depth_anything.py_docs.md)

