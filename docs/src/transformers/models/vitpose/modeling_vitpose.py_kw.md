# Keywords: modeling_vitpose.py

**File**: `src/transformers/models/vitpose/modeling_vitpose.py`
**Keywords extracted**: 88

---

## Keyword Index

### `AutoImageProcessor`

Occurrences: 2

Context: ...   ```python         >>> from transformers import AutoImageProcessor, VitPoseForPoseEstimation         >>> import torc...

[View in documentation](modeling_vitpose.py_docs.md)

### `BackboneOutput`

Occurrences: 2

Context: ...alization as init from ...modeling_outputs import BackboneOutput from ...modeling_utils import PreTrainedModel fro...

[View in documentation](modeling_vitpose.py_docs.md)

### `CrowdPose`

Occurrences: 1

Context: ...(e.g. MPII) and index 1 refers to dataset B (e.g. CrowdPose).         flip_pairs (`torch.tensor`, *optional*)...

[View in documentation](modeling_vitpose.py_docs.md)

### `FloatTensor`

Occurrences: 8

Context: ...torOutput(ModelOutput):     r"""     loss (`torch.FloatTensor` of shape `(1,)`, *optional*, returned when `labe...

[View in documentation](modeling_vitpose.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...f-8 # Copyright 2024 University of Sydney and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modeling_vitpose.py_docs.md)

### `Image`

Occurrences: 2

Context: ...     >>> import torch         >>> from PIL import Image         >>> import requests          >>> processo...

[View in documentation](modeling_vitpose.py_docs.md)

### `LayerNorm`

Occurrences: 2

Context: ...ghts(self, module: Union[nn.Linear, nn.Conv2d, nn.LayerNorm]):         """Initialize the weights"""         i...

[View in documentation](modeling_vitpose.py_docs.md)

### `ModelOutput`

Occurrences: 2

Context: ...ocessing_utils import Unpack from ...utils import ModelOutput, TransformersKwargs, auto_docstring, logging from...

[View in documentation](modeling_vitpose.py_docs.md)

### `NotImplementedError`

Occurrences: 1

Context: ...         if labels is not None:             raise NotImplementedError("Training is not yet supported")          outputs...

[View in documentation](modeling_vitpose.py_docs.md)

### `Optional`

Occurrences: 10

Context: ...m dataclasses import dataclass from typing import Optional, Union  import torch from torch import nn  from ....

[View in documentation](modeling_vitpose.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ...port BackboneOutput from ...modeling_utils import PreTrainedModel from ...processing_utils import Unpack from ...ut...

[View in documentation](modeling_vitpose.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch VitPose model."""  from dataclasses import datacl...

[View in documentation](modeling_vitpose.py_docs.md)

### `TransformersKwargs`

Occurrences: 2

Context: ...s import Unpack from ...utils import ModelOutput, TransformersKwargs, auto_docstring, logging from ...utils.backbone_u...

[View in documentation](modeling_vitpose.py_docs.md)

### `Unpack`

Occurrences: 2

Context: ...t PreTrainedModel from ...processing_utils import Unpack from ...utils import ModelOutput, TransformersKwa...

[View in documentation](modeling_vitpose.py_docs.md)

### `ValueError`

Occurrences: 5

Context: ...ssian-heatmap", "combined-target"]:         raise ValueError("target_type should be gaussian-heatmap or combin...

[View in documentation](modeling_vitpose.py_docs.md)

### `VitPose`

Occurrences: 2

Context: ...s and # limitations under the License. """PyTorch VitPose model."""  from dataclasses import dataclass from...

[View in documentation](modeling_vitpose.py_docs.md)

### `VitPoseClassicDecoder`

Occurrences: 2

Context: ...aps, flip_pairs)          return heatmaps   class VitPoseClassicDecoder(nn.Module):     """     Classic decoding head con...

[View in documentation](modeling_vitpose.py_docs.md)

### `VitPoseConfig`

Occurrences: 5

Context: ...n_return_tuple from .configuration_vitpose import VitPoseConfig   logger = logging.get_logger(__name__)  # Genera...

[View in documentation](modeling_vitpose.py_docs.md)

### `VitPoseEstimatorOutput`

Occurrences: 3

Context: ...utputs of pose estimation models.     """ ) class VitPoseEstimatorOutput(ModelOutput):     r"""     loss (`torch.FloatTens...

[View in documentation](modeling_vitpose.py_docs.md)

### `VitPoseForPoseEstimation`

Occurrences: 4

Context: ...th a pose estimation head on top.     """ ) class VitPoseForPoseEstimation(VitPosePreTrainedModel):     def __init__(self, c...

[View in documentation](modeling_vitpose.py_docs.md)

### `VitPosePreTrainedModel`

Occurrences: 3

Context: ...FloatTensor, ...]] = None   @auto_docstring class VitPosePreTrainedModel(PreTrainedModel):     config: VitPoseConfig     b...

[View in documentation](modeling_vitpose.py_docs.md)

### `VitPoseSimpleDecoder`

Occurrences: 2

Context: ...k.flip(-1)     return output_flipped_back   class VitPoseSimpleDecoder(nn.Module):     """     Simple decoding head cons...

[View in documentation](modeling_vitpose.py_docs.md)

### `__init__`

Occurrences: 6

Context: ...     feature maps into heatmaps.     """      def __init__(self, config: VitPoseConfig):         super().__i...

[View in documentation](modeling_vitpose.py_docs.md)

### `_init_weights`

Occurrences: 1

Context: ...heckpointing = True      @torch.no_grad()     def _init_weights(self, module: Union[nn.Linear, nn.Conv2d, nn.Laye...

[View in documentation](modeling_vitpose.py_docs.md)

### `align_corners`

Occurrences: 1

Context: ...cale_factor=config.scale_factor, mode="bilinear", align_corners=False)         self.conv = nn.Conv2d(            ...

[View in documentation](modeling_vitpose.py_docs.md)

### `auto_docstring`

Occurrences: 5

Context: ... ...utils import ModelOutput, TransformersKwargs, auto_docstring, logging from ...utils.backbone_utils import load...

[View in documentation](modeling_vitpose.py_docs.md)

### `backbone_config`

Occurrences: 6

Context: ...        self.conv = nn.Conv2d(             config.backbone_config.hidden_size, config.num_labels, kernel_size=3, st...

[View in documentation](modeling_vitpose.py_docs.md)

### `backbone_utils`

Occurrences: 1

Context: ...mersKwargs, auto_docstring, logging from ...utils.backbone_utils import load_backbone from ...utils.generic import...

[View in documentation](modeling_vitpose.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...l(PreTrainedModel):     config: VitPoseConfig     base_model_prefix = "vit"     main_input_name = "pixel_values"     ...

[View in documentation](modeling_vitpose.py_docs.md)

### `batch_size`

Occurrences: 11

Context: ...ail.     heatmaps (`torch.FloatTensor` of shape `(batch_size, num_keypoints, height, width)`):         Heatmap...

[View in documentation](modeling_vitpose.py_docs.md)

### `can_return_tuple`

Occurrences: 2

Context: ...import load_backbone from ...utils.generic import can_return_tuple from .configuration_vitpose import VitPoseConfig ...

[View in documentation](modeling_vitpose.py_docs.md)

### `configuration_vitpose`

Occurrences: 1

Context: ...om ...utils.generic import can_return_tuple from .configuration_vitpose import VitPoseConfig   logger = logging.get_logge...

[View in documentation](modeling_vitpose.py_docs.md)

### `custom_intro`

Occurrences: 2

Context: ...neral docstring   @dataclass @auto_docstring(     custom_intro="""     Class for outputs of pose estimation mode...

[View in documentation](modeling_vitpose.py_docs.md)

### `dataclass`

Occurrences: 2

Context: ...yTorch VitPose model."""  from dataclasses import dataclass from typing import Optional, Union  import torch ...

[View in documentation](modeling_vitpose.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...r the License. """PyTorch VitPose model."""  from dataclasses import dataclass from typing import Optional, Uni...

[View in documentation](modeling_vitpose.py_docs.md)

### `dataset_index`

Occurrences: 4

Context: ...self,         pixel_values: torch.Tensor,         dataset_index: Optional[torch.Tensor] = None,         flip_pair...

[View in documentation](modeling_vitpose.py_docs.md)

### `feature_maps`

Occurrences: 1

Context: ... height, width)         sequence_output = outputs.feature_maps[-1]         batch_size = sequence_output.shape[0]...

[View in documentation](modeling_vitpose.py_docs.md)

### `flip_back`

Occurrences: 3

Context: ...bias)             init.ones_(module.weight)   def flip_back(output_flipped, flip_pairs, target_type="gaussian...

[View in documentation](modeling_vitpose.py_docs.md)

### `flip_pairs`

Occurrences: 13

Context: ...s_(module.weight)   def flip_back(output_flipped, flip_pairs, target_type="gaussian-heatmap"):     """Flip the...

[View in documentation](modeling_vitpose.py_docs.md)

### `forward`

Occurrences: 3

Context: ...el_size=3, stride=1, padding=1         )      def forward(self, hidden_state: torch.Tensor, flip_pairs: Opt...

[View in documentation](modeling_vitpose.py_docs.md)

### `forward_with_filtered_kwargs`

Occurrences: 1

Context: ...          outputs: BackboneOutput = self.backbone.forward_with_filtered_kwargs(             pixel_values,             dataset_in...

[View in documentation](modeling_vitpose.py_docs.md)

### `from`

Occurrences: 14

Context: ... under the License. """PyTorch VitPose model."""  from dataclasses import dataclass from typing import O...

[View in documentation](modeling_vitpose.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...uests          >>> processor = AutoImageProcessor.from_pretrained("usyd-community/vitpose-base-simple")         >>>...

[View in documentation](modeling_vitpose.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...n_vitpose import VitPoseConfig   logger = logging.get_logger(__name__)  # General docstring   @dataclass @auto...

[View in documentation](modeling_vitpose.py_docs.md)

### `hidden_size`

Occurrences: 5

Context: ...ch stage) of shape `(batch_size, sequence_length, hidden_size)`. Hidden-states         (also called feature map...

[View in documentation](modeling_vitpose.py_docs.md)

### `hidden_state`

Occurrences: 20

Context: ...ide=1, padding=1         )      def forward(self, hidden_state: torch.Tensor, flip_pairs: Optional[torch.Tensor]...

[View in documentation](modeling_vitpose.py_docs.md)

### `hidden_states`

Occurrences: 4

Context: ...:         Heatmaps as predicted by the model.     hidden_states (`tuple(torch.FloatTensor)`, *optional*, returned...

[View in documentation](modeling_vitpose.py_docs.md)

### `image_size`

Occurrences: 4

Context: ...e")         if not hasattr(self.backbone.config, "image_size"):             raise ValueError("The backbone sho...

[View in documentation](modeling_vitpose.py_docs.md)

### `initialization`

Occurrences: 1

Context: ...mport torch from torch import nn  from ... import initialization as init from ...modeling_outputs import BackboneO...

[View in documentation](modeling_vitpose.py_docs.md)

### `initializer_range`

Occurrences: 1

Context: ..._normal_(module.weight, mean=0.0, std=self.config.initializer_range)             if module.bias is not None:         ...

[View in documentation](modeling_vitpose.py_docs.md)

### `input_modalities`

Occurrences: 1

Context: ... = "vit"     main_input_name = "pixel_values"     input_modalities = "image"     supports_gradient_checkpointing = T...

[View in documentation](modeling_vitpose.py_docs.md)

### `kernel_size`

Occurrences: 4

Context: ...g.backbone_config.hidden_size, config.num_labels, kernel_size=3, stride=1, padding=1         )      def forward...

[View in documentation](modeling_vitpose.py_docs.md)

### `load_backbone`

Occurrences: 2

Context: ...ring, logging from ...utils.backbone_utils import load_backbone from ...utils.generic import can_return_tuple fro...

[View in documentation](modeling_vitpose.py_docs.md)

### `main_input_name`

Occurrences: 1

Context: ...: VitPoseConfig     base_model_prefix = "vit"     main_input_name = "pixel_values"     input_modalities = "image"  ...

[View in documentation](modeling_vitpose.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ...n  from ... import initialization as init from ...modeling_outputs import BackboneOutput from ...modeling_utils impo...

[View in documentation](modeling_vitpose.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ......modeling_outputs import BackboneOutput from ...modeling_utils import PreTrainedModel from ...processing_utils i...

[View in documentation](modeling_vitpose.py_docs.md)

### `no_grad`

Occurrences: 2

Context: ...upports_gradient_checkpointing = True      @torch.no_grad()     def _init_weights(self, module: Union[nn.Li...

[View in documentation](modeling_vitpose.py_docs.md)

### `num_channels`

Occurrences: 1

Context: ...put hidden states in tensor of shape (batch_size, num_channels, height, width)         sequence_output = outputs...

[View in documentation](modeling_vitpose.py_docs.md)

### `num_keypoints`

Occurrences: 6

Context: ...tmaps (`torch.FloatTensor` of shape `(batch_size, num_keypoints, height, width)`):         Heatmaps as predicted ...

[View in documentation](modeling_vitpose.py_docs.md)

### `num_labels`

Occurrences: 2

Context: ...       config.backbone_config.hidden_size, config.num_labels, kernel_size=3, stride=1, padding=1         )    ...

[View in documentation](modeling_vitpose.py_docs.md)

### `output_flipped`

Occurrences: 12

Context: ...        init.ones_(module.weight)   def flip_back(output_flipped, flip_pairs, target_type="gaussian-heatmap"):    ...

[View in documentation](modeling_vitpose.py_docs.md)

### `output_flipped_back`

Occurrences: 8

Context: ...hape(batch_size, -1, channels, height, width)     output_flipped_back = output_flipped.clone()      # Swap left-right p...

[View in documentation](modeling_vitpose.py_docs.md)

### `output_hidden_states`

Occurrences: 2

Context: ...e(torch.FloatTensor)`, *optional*, returned when `output_hidden_states=True` is passed or when `config.output_hidden_sta...

[View in documentation](modeling_vitpose.py_docs.md)

### `patch_height`

Occurrences: 2

Context: ...    batch_size = sequence_output.shape[0]         patch_height = self.config.backbone_config.image_size[0] // se...

[View in documentation](modeling_vitpose.py_docs.md)

### `patch_size`

Occurrences: 4

Context: ...e")         if not hasattr(self.backbone.config, "patch_size"):             raise ValueError("The backbone sho...

[View in documentation](modeling_vitpose.py_docs.md)

### `patch_width`

Occurrences: 2

Context: ...self.config.backbone_config.patch_size[0]         patch_width = self.config.backbone_config.image_size[1] // se...

[View in documentation](modeling_vitpose.py_docs.md)

### `pixel_values`

Occurrences: 3

Context: ... base_model_prefix = "vit"     main_input_name = "pixel_values"     input_modalities = "image"     supports_grad...

[View in documentation](modeling_vitpose.py_docs.md)

### `post_init`

Occurrences: 1

Context: ...e weights and apply final processing         self.post_init()      @can_return_tuple     @auto_docstring     ...

[View in documentation](modeling_vitpose.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ... ...modeling_utils import PreTrainedModel from ...processing_utils import Unpack from ...utils import ModelOutput, T...

[View in documentation](modeling_vitpose.py_docs.md)

### `requests`

Occurrences: 2

Context: ...     >>> from PIL import Image         >>> import requests          >>> processor = AutoImageProcessor.from_...

[View in documentation](modeling_vitpose.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...       >>> inputs = processor(image, boxes=boxes, return_tensors="pt")          >>> with torch.no_grad():         ...

[View in documentation](modeling_vitpose.py_docs.md)

### `scale_factor`

Occurrences: 2

Context: ...= nn.ReLU()         self.upsampling = nn.Upsample(scale_factor=config.scale_factor, mode="bilinear", align_corne...

[View in documentation](modeling_vitpose.py_docs.md)

### `sequence_length`

Occurrences: 1

Context: ... the output of each stage) of shape `(batch_size, sequence_length, hidden_size)`. Hidden-states         (also calle...

[View in documentation](modeling_vitpose.py_docs.md)

### `sequence_output`

Occurrences: 7

Context: ...(batch_size, num_channels, height, width)         sequence_output = outputs.feature_maps[-1]         batch_size = s...

[View in documentation](modeling_vitpose.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ..."pixel_values"     input_modalities = "image"     supports_gradient_checkpointing = True      @torch.no_grad()     def _init_weight...

[View in documentation](modeling_vitpose.py_docs.md)

### `target_type`

Occurrences: 5

Context: ...ight)   def flip_back(output_flipped, flip_pairs, target_type="gaussian-heatmap"):     """Flip the flipped heat...

[View in documentation](modeling_vitpose.py_docs.md)

### `torch`

Occurrences: 27

Context: ...aclass from typing import Optional, Union  import torch from torch import nn  from ... import initializat...

[View in documentation](modeling_vitpose.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...    Examples:          ```python         >>> from transformers import AutoImageProcessor, VitPoseForPoseEstimati...

[View in documentation](modeling_vitpose.py_docs.md)

### `trunc_normal_`

Occurrences: 1

Context: ...module, (nn.Linear, nn.Conv2d)):             init.trunc_normal_(module.weight, mean=0.0, std=self.config.initiali...

[View in documentation](modeling_vitpose.py_docs.md)

### `typing`

Occurrences: 1

Context: ...model."""  from dataclasses import dataclass from typing import Optional, Union  import torch from torch i...

[View in documentation](modeling_vitpose.py_docs.md)

### `use_simple_decoder`

Occurrences: 1

Context: ...elf.head = VitPoseSimpleDecoder(config) if config.use_simple_decoder else VitPoseClassicDecoder(config)          # Ini...

[View in documentation](modeling_vitpose.py_docs.md)

