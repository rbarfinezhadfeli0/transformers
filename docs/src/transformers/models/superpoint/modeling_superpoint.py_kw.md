# Keywords: modeling_superpoint.py

**File**: `src/transformers/models/superpoint/modeling_superpoint.py`
**Keywords extracted**: 110

---

## Keyword Index

### `AutoImageProcessor`

Occurrences: 2

Context: ...   ```python         >>> from transformers import AutoImageProcessor, SuperPointForKeypointDetection         >>> impor...

[View in documentation](modeling_superpoint.py_docs.md)

### `BaseModelOutputWithNoAttention`

Occurrences: 3

Context: ...l from transformers.modeling_outputs import (     BaseModelOutputWithNoAttention, ) from transformers.models.superpoint.configurat...

[View in documentation](modeling_superpoint.py_docs.md)

### `BoolTensor`

Occurrences: 2

Context: ...criptors of predicted keypoints.     mask (`torch.BoolTensor` of shape `(batch_size, num_keypoints)`):        ...

[View in documentation](modeling_superpoint.py_docs.md)

### `DeTone`

Occurrences: 1

Context: ...://huggingface.co/papers/1712.07629>`__ by Daniel DeTone, Tomasz Malisiewicz, and Andrew Rabinovich. It   ...

[View in documentation](modeling_superpoint.py_docs.md)

### `FloatTensor`

Occurrences: 15

Context: ...ionOutput(ModelOutput):     r"""     loss (`torch.FloatTensor` of shape `(1,)`, *optional*):         Loss compu...

[View in documentation](modeling_superpoint.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](modeling_superpoint.py_docs.md)

### `Image`

Occurrences: 2

Context: ...     >>> import torch         >>> from PIL import Image         >>> import requests          >>> url = "h...

[View in documentation](modeling_superpoint.py_docs.md)

### `IntTensor`

Occurrences: 1

Context: ...FloatTensor] = None     keypoints: Optional[torch.IntTensor] = None     scores: Optional[torch.FloatTensor] =...

[View in documentation](modeling_superpoint.py_docs.md)

### `LongTensor`

Occurrences: 1

Context: ...torch.FloatTensor,         labels: Optional[torch.LongTensor] = None,         output_hidden_states: Optional[b...

[View in documentation](modeling_superpoint.py_docs.md)

### `ModelOutput`

Occurrences: 2

Context: ...port SuperPointConfig  from ...utils import (     ModelOutput,     auto_docstring,     logging, )   logger = lo...

[View in documentation](modeling_superpoint.py_docs.md)

### `ModuleList`

Occurrences: 1

Context: ...        )         )         self.conv_blocks = nn.ModuleList(conv_blocks)      def forward(         self,     ...

[View in documentation](modeling_superpoint.py_docs.md)

### `Optional`

Occurrences: 12

Context: ...m dataclasses import dataclass from typing import Optional, Union  import torch from torch import nn  from t...

[View in documentation](modeling_superpoint.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ...ch from torch import nn  from transformers import PreTrainedModel from transformers.modeling_outputs import (     B...

[View in documentation](modeling_superpoint.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch SuperPoint model."""  from dataclasses import dat...

[View in documentation](modeling_superpoint.py_docs.md)

### `SuperPoint`

Occurrences: 9

Context: ...s and # limitations under the License. """PyTorch SuperPoint model."""  from dataclasses import dataclass from...

[View in documentation](modeling_superpoint.py_docs.md)

### `SuperPointConfig`

Occurrences: 7

Context: ...models.superpoint.configuration_superpoint import SuperPointConfig  from ...utils import (     ModelOutput,     auto...

[View in documentation](modeling_superpoint.py_docs.md)

### `SuperPointConvBlock`

Occurrences: 4

Context: ...Optional[tuple[torch.FloatTensor]] = None   class SuperPointConvBlock(nn.Module):     def __init__(         self, confi...

[View in documentation](modeling_superpoint.py_docs.md)

### `SuperPointDescriptorDecoder`

Occurrences: 4

Context: ....dtype)          return keypoints, scores   class SuperPointDescriptorDecoder(nn.Module):     """     The SuperPointDescriptorD...

[View in documentation](modeling_superpoint.py_docs.md)

### `SuperPointEncoder`

Occurrences: 5

Context: ...dden_states)         return hidden_states   class SuperPointEncoder(nn.Module):     """     SuperPoint encoder module...

[View in documentation](modeling_superpoint.py_docs.md)

### `SuperPointForKeypointDetection`

Occurrences: 4

Context: ...utting keypoints and descriptors.     """ ) class SuperPointForKeypointDetection(SuperPointPreTrainedModel):     """     SuperPoin...

[View in documentation](modeling_superpoint.py_docs.md)

### `SuperPointInterestPointDecoder`

Occurrences: 5

Context: ...idden_states=all_hidden_states,         )   class SuperPointInterestPointDecoder(nn.Module):     """     The SuperPointInterestPoi...

[View in documentation](modeling_superpoint.py_docs.md)

### `SuperPointKeypointDescriptionOutput`

Occurrences: 3

Context: ...mation     and which are padding.     """ ) class SuperPointKeypointDescriptionOutput(ModelOutput):     r"""     loss (`torch.FloatTens...

[View in documentation](modeling_superpoint.py_docs.md)

### `SuperPointPreTrainedModel`

Occurrences: 3

Context: ...       return descriptors   @auto_docstring class SuperPointPreTrainedModel(PreTrainedModel):     config: SuperPointConfig   ...

[View in documentation](modeling_superpoint.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...on scores"""     if nms_radius < 0:         raise ValueError("Expected positive values for nms_radius")      d...

[View in documentation](modeling_superpoint.py_docs.md)

### `__init__`

Occurrences: 10

Context: ...e   class SuperPointConvBlock(nn.Module):     def __init__(         self, config: SuperPointConfig, in_chann...

[View in documentation](modeling_superpoint.py_docs.md)

### `_extract_keypoints`

Occurrences: 2

Context: ..._scores(encoded)         keypoints, scores = self._extract_keypoints(scores)          return keypoints, scores      de...

[View in documentation](modeling_superpoint.py_docs.md)

### `_get_pixel_scores`

Occurrences: 2

Context: ...orch.Tensor, torch.Tensor]:         scores = self._get_pixel_scores(encoded)         keypoints, scores = self._extrac...

[View in documentation](modeling_superpoint.py_docs.md)

### `_sample_descriptors`

Occurrences: 2

Context: ...criptors, p=2, dim=1)          descriptors = self._sample_descriptors(keypoints[None], descriptors[0][None], 8)[0]     ...

[View in documentation](modeling_superpoint.py_docs.md)

### `add_pooling`

Occurrences: 5

Context: ...PointConfig, in_channels: int, out_channels: int, add_pooling: bool = False     ) -> None:         super().__in...

[View in documentation](modeling_superpoint.py_docs.md)

### `align_corners`

Occurrences: 1

Context: ... 2 - 1  # normalize to (-1, 1)         kwargs = {"align_corners": True}         # [batch_size, num_channels, num_...

[View in documentation](modeling_superpoint.py_docs.md)

### `all_hidden_states`

Occurrences: 5

Context: ...n[tuple, BaseModelOutputWithNoAttention]:         all_hidden_states = () if output_hidden_states else None          f...

[View in documentation](modeling_superpoint.py_docs.md)

### `auto_docstring`

Occurrences: 5

Context: ...nfig  from ...utils import (     ModelOutput,     auto_docstring,     logging, )   logger = logging.get_logger(__n...

[View in documentation](modeling_superpoint.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...reTrainedModel):     config: SuperPointConfig     base_model_prefix = "superpoint"     main_input_name = "pixel_value...

[View in documentation](modeling_superpoint.py_docs.md)

### `batch_size`

Occurrences: 24

Context: ...ng.     keypoints (`torch.FloatTensor` of shape `(batch_size, num_keypoints, 2)`):         Relative (x, y) coo...

[View in documentation](modeling_superpoint.py_docs.md)

### `border_removal_distance`

Occurrences: 3

Context: ... self.nms_radius = config.nms_radius         self.border_removal_distance = config.border_removal_distance          self.re...

[View in documentation](modeling_superpoint.py_docs.md)

### `configuration_superpoint`

Occurrences: 1

Context: ...oAttention, ) from transformers.models.superpoint.configuration_superpoint import SuperPointConfig  from ...utils import (  ...

[View in documentation](modeling_superpoint.py_docs.md)

### `conv_a`

Occurrences: 2

Context: ... -> None:         super().__init__()         self.conv_a = nn.Conv2d(             in_channels,            ...

[View in documentation](modeling_superpoint.py_docs.md)

### `conv_b`

Occurrences: 2

Context: ...=1,             padding=1,         )         self.conv_b = nn.Conv2d(             out_channels,           ...

[View in documentation](modeling_superpoint.py_docs.md)

### `conv_block`

Occurrences: 2

Context: ...() if output_hidden_states else None          for conv_block in self.conv_blocks:             input = conv_blo...

[View in documentation](modeling_superpoint.py_docs.md)

### `conv_blocks`

Occurrences: 7

Context: ...hannel images         self.input_dim = 1          conv_blocks = []         conv_blocks.append(             Supe...

[View in documentation](modeling_superpoint.py_docs.md)

### `conv_descriptor_a`

Occurrences: 2

Context: ...n.MaxPool2d(kernel_size=2, stride=2)         self.conv_descriptor_a = nn.Conv2d(             config.encoder_hidden_si...

[View in documentation](modeling_superpoint.py_docs.md)

### `conv_descriptor_b`

Occurrences: 2

Context: ...=1,             padding=1,         )         self.conv_descriptor_b = nn.Conv2d(             config.decoder_hidden_si...

[View in documentation](modeling_superpoint.py_docs.md)

### `conv_score_a`

Occurrences: 2

Context: ...n.MaxPool2d(kernel_size=2, stride=2)         self.conv_score_a = nn.Conv2d(             config.encoder_hidden_si...

[View in documentation](modeling_superpoint.py_docs.md)

### `conv_score_b`

Occurrences: 2

Context: ...=1,             padding=1,         )         self.conv_score_b = nn.Conv2d(             config.decoder_hidden_si...

[View in documentation](modeling_superpoint.py_docs.md)

### `custom_intro`

Occurrences: 2

Context: ... scores, zeros)   @dataclass @auto_docstring(     custom_intro="""     Base class for outputs of image point des...

[View in documentation](modeling_superpoint.py_docs.md)

### `dataclass`

Occurrences: 2

Context: ...rch SuperPoint model."""  from dataclasses import dataclass from typing import Optional, Union  import torch ...

[View in documentation](modeling_superpoint.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...he License. """PyTorch SuperPoint model."""  from dataclasses import dataclass from typing import Optional, Uni...

[View in documentation](modeling_superpoint.py_docs.md)

### `decoder_hidden_size`

Occurrences: 4

Context: ...nfig.encoder_hidden_sizes[-1],             config.decoder_hidden_size,             kernel_size=3,             stride=1,...

[View in documentation](modeling_superpoint.py_docs.md)

### `descriptor_decoder`

Occurrences: 2

Context: ...perPointInterestPointDecoder(config)         self.descriptor_decoder = SuperPointDescriptorDecoder(config)          se...

[View in documentation](modeling_superpoint.py_docs.md)

### `descriptor_decoder_dim`

Occurrences: 4

Context: ...   config.decoder_hidden_size,             config.descriptor_decoder_dim,             kernel_size=1,             stride=1,...

[View in documentation](modeling_superpoint.py_docs.md)

### `descriptor_dim`

Occurrences: 2

Context: ...ts[None], descriptors[0][None], 8)[0]          # [descriptor_dim, num_keypoints] -> [num_keypoints, descriptor_dim...

[View in documentation](modeling_superpoint.py_docs.md)

### `descriptor_size`

Occurrences: 1

Context: ...loatTensor` of shape `(batch_size, num_keypoints, descriptor_size)`):         Descriptors of predicted keypoints.  ...

[View in documentation](modeling_superpoint.py_docs.md)

### `encoder_hidden_sizes`

Occurrences: 8

Context: ...uperPointConvBlock(config, self.input_dim, config.encoder_hidden_sizes[0], add_pooling=True)         )         for i in ...

[View in documentation](modeling_superpoint.py_docs.md)

### `encoder_outputs`

Occurrences: 3

Context: ...e, _, height, width = pixel_values.shape          encoder_outputs = self.encoder(             pixel_values,        ...

[View in documentation](modeling_superpoint.py_docs.md)

### `extract_one_channel_pixel_values`

Occurrences: 2

Context: ... supports_gradient_checkpointing = False      def extract_one_channel_pixel_values(self, pixel_values: torch.FloatTensor) -> torch.F...

[View in documentation](modeling_superpoint.py_docs.md)

### `forward`

Occurrences: 5

Context: ...ze=2, stride=2) if add_pooling else None      def forward(self, hidden_states: torch.Tensor) -> torch.Tenso...

[View in documentation](modeling_superpoint.py_docs.md)

### `from`

Occurrences: 12

Context: ...der the License. """PyTorch SuperPoint model."""  from dataclasses import dataclass from typing import O...

[View in documentation](modeling_superpoint.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ....raw)          >>> processor = AutoImageProcessor.from_pretrained("magic-leap-community/superpoint")         >>> mo...

[View in documentation](modeling_superpoint.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...auto_docstring,     logging, )   logger = logging.get_logger(__name__)   def remove_keypoints_from_borders(   ...

[View in documentation](modeling_superpoint.py_docs.md)

### `grid_sample`

Occurrences: 1

Context: ...ze, 1, -1, 2)         descriptors = nn.functional.grid_sample(descriptors, keypoints, mode="bilinear", **kwargs...

[View in documentation](modeling_superpoint.py_docs.md)

### `hidden_size`

Occurrences: 1

Context: ...ch stage) of shape `(batch_size, sequence_length, hidden_size)`. Hidden-states         (also called feature map...

[View in documentation](modeling_superpoint.py_docs.md)

### `hidden_states`

Occurrences: 15

Context: ...res and descriptors are keypoint information.     hidden_states (`tuple(torch.FloatTensor)`, *optional*, returned...

[View in documentation](modeling_superpoint.py_docs.md)

### `image`

Occurrences: 12

Context: ...   custom_intro="""     Base class for outputs of image point description models. Due to the nature of ke...

[View in documentation](modeling_superpoint.py_docs.md)

### `in_channels`

Occurrences: 2

Context: ...__init__(         self, config: SuperPointConfig, in_channels: int, out_channels: int, add_pooling: bool = Fals...

[View in documentation](modeling_superpoint.py_docs.md)

### `input_dim`

Occurrences: 2

Context: ...  # SuperPoint uses 1 channel images         self.input_dim = 1          conv_blocks = []         conv_blocks...

[View in documentation](modeling_superpoint.py_docs.md)

### `input_modalities`

Occurrences: 1

Context: ...erpoint"     main_input_name = "pixel_values"     input_modalities = "image"     supports_gradient_checkpointing = F...

[View in documentation](modeling_superpoint.py_docs.md)

### `kernel_size`

Occurrences: 10

Context: ...ol(x):         return nn.functional.max_pool2d(x, kernel_size=nms_radius * 2 + 1, stride=1, padding=nms_radius)...

[View in documentation](modeling_superpoint.py_docs.md)

### `keypoint_decoder`

Occurrences: 2

Context: ....encoder = SuperPointEncoder(config)         self.keypoint_decoder = SuperPointInterestPointDecoder(config)         ...

[View in documentation](modeling_superpoint.py_docs.md)

### `keypoint_decoder_dim`

Occurrences: 1

Context: ...d(             config.decoder_hidden_size, config.keypoint_decoder_dim, kernel_size=1, stride=1, padding=0         )    ...

[View in documentation](modeling_superpoint.py_docs.md)

### `keypoint_threshold`

Occurrences: 3

Context: ... -> None:         super().__init__()         self.keypoint_threshold = config.keypoint_threshold         self.max_keyp...

[View in documentation](modeling_superpoint.py_docs.md)

### `keypoints_scores`

Occurrences: 4

Context: ...hidden_state         ]          list_keypoints = [keypoints_scores[0] for keypoints_scores in list_keypoints_scores]...

[View in documentation](modeling_superpoint.py_docs.md)

### `last_hidden_state`

Occurrences: 8

Context: ...eturn BaseModelOutputWithNoAttention(             last_hidden_state=output,             hidden_states=all_hidden_stat...

[View in documentation](modeling_superpoint.py_docs.md)

### `list_descriptors`

Occurrences: 2

Context: ...ypoints_scores in list_keypoints_scores]          list_descriptors = [             self.descriptor_decoder(last_hidd...

[View in documentation](modeling_superpoint.py_docs.md)

### `list_keypoints`

Occurrences: 4

Context: ...den_state in last_hidden_state         ]          list_keypoints = [keypoints_scores[0] for keypoints_scores in li...

[View in documentation](modeling_superpoint.py_docs.md)

### `list_keypoints_scores`

Occurrences: 3

Context: ...  last_hidden_state = encoder_outputs[0]          list_keypoints_scores = [             self.keypoint_decoder(last_hidden...

[View in documentation](modeling_superpoint.py_docs.md)

### `list_scores`

Occurrences: 2

Context: ...eypoints_scores in list_keypoints_scores]         list_scores = [keypoints_scores[1] for keypoints_scores in li...

[View in documentation](modeling_superpoint.py_docs.md)

### `main_input_name`

Occurrences: 1

Context: ...ntConfig     base_model_prefix = "superpoint"     main_input_name = "pixel_values"     input_modalities = "image"  ...

[View in documentation](modeling_superpoint.py_docs.md)

### `mask_h`

Occurrences: 2

Context: ...d scores) that are too close to the border"""     mask_h = (keypoints[:, 0] >= border) & (keypoints[:, 0] ...

[View in documentation](modeling_superpoint.py_docs.md)

### `mask_w`

Occurrences: 2

Context: ...rder) & (keypoints[:, 0] < (height - border))     mask_w = (keypoints[:, 1] >= border) & (keypoints[:, 1] ...

[View in documentation](modeling_superpoint.py_docs.md)

### `max_keypoints`

Occurrences: 4

Context: ...hreshold = config.keypoint_threshold         self.max_keypoints = config.max_keypoints         self.nms_radius = ...

[View in documentation](modeling_superpoint.py_docs.md)

### `max_mask`

Occurrences: 5

Context: ...radius)      zeros = torch.zeros_like(scores)     max_mask = scores == max_pool(scores)     for _ in range(2...

[View in documentation](modeling_superpoint.py_docs.md)

### `max_pool`

Occurrences: 4

Context: ...xpected positive values for nms_radius")      def max_pool(x):         return nn.functional.max_pool2d(x, ke...

[View in documentation](modeling_superpoint.py_docs.md)

### `maximum_num_keypoints`

Occurrences: 5

Context: ..._hidden_state, list_keypoints)         ]          maximum_num_keypoints = max(keypoints.shape[0] for keypoints in list_ke...

[View in documentation](modeling_superpoint.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ...sformers import PreTrainedModel from transformers.modeling_outputs import (     BaseModelOutputWithNoAttention, ) fr...

[View in documentation](modeling_superpoint.py_docs.md)

### `new_max_mask`

Occurrences: 2

Context: ...s = torch.where(supp_mask, zeros, scores)         new_max_mask = supp_scores == max_pool(supp_scores)         ma...

[View in documentation](modeling_superpoint.py_docs.md)

### `nms_radius`

Occurrences: 8

Context: ...s], scores   def simple_nms(scores: torch.Tensor, nms_radius: int) -> torch.Tensor:     """Applies non-maximum...

[View in documentation](modeling_superpoint.py_docs.md)

### `num_channels`

Occurrences: 5

Context: ...tors at keypoint locations"""         batch_size, num_channels, height, width = descriptors.shape         keypoi...

[View in documentation](modeling_superpoint.py_docs.md)

### `num_keypoints`

Occurrences: 10

Context: ...oints (`torch.FloatTensor` of shape `(batch_size, num_keypoints, 2)`):         Relative (x, y) coordinates of pre...

[View in documentation](modeling_superpoint.py_docs.md)

### `out_channels`

Occurrences: 4

Context: ...self, config: SuperPointConfig, in_channels: int, out_channels: int, add_pooling: bool = False     ) -> None:   ...

[View in documentation](modeling_superpoint.py_docs.md)

### `output_hidden_states`

Occurrences: 13

Context: ...e(torch.FloatTensor)`, *optional*, returned when `output_hidden_states=True` is passed or     when `config.output_hidden...

[View in documentation](modeling_superpoint.py_docs.md)

### `pixel_values`

Occurrences: 15

Context: ...odel_prefix = "superpoint"     main_input_name = "pixel_values"     input_modalities = "image"     supports_grad...

[View in documentation](modeling_superpoint.py_docs.md)

### `post_init`

Occurrences: 1

Context: ...SuperPointDescriptorDecoder(config)          self.post_init()      @auto_docstring     def forward(         s...

[View in documentation](modeling_superpoint.py_docs.md)

### `remove_keypoints_from_borders`

Occurrences: 2

Context: ..., )   logger = logging.get_logger(__name__)   def remove_keypoints_from_borders(     keypoints: torch.Tensor, scores: torch.Tenso...

[View in documentation](modeling_superpoint.py_docs.md)

### `requests`

Occurrences: 2

Context: ...     >>> from PIL import Image         >>> import requests          >>> url = "http://images.cocodataset.org...

[View in documentation](modeling_superpoint.py_docs.md)

### `return_dict`

Occurrences: 9

Context: ...ut_hidden_states: Optional[bool] = False,         return_dict: Optional[bool] = True,     ) -> Union[tuple, Bas...

[View in documentation](modeling_superpoint.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...perpoint")          >>> inputs = processor(image, return_tensors="pt")         >>> outputs = model(**inputs)      ...

[View in documentation](modeling_superpoint.py_docs.md)

### `sequence_length`

Occurrences: 1

Context: ... the output of each stage) of shape `(batch_size, sequence_length, hidden_size)`. Hidden-states         (also calle...

[View in documentation](modeling_superpoint.py_docs.md)

### `simple_nms`

Occurrences: 2

Context: ...im=0)     return keypoints[indices], scores   def simple_nms(scores: torch.Tensor, nms_radius: int) -> torch.T...

[View in documentation](modeling_superpoint.py_docs.md)

### `supp_mask`

Occurrences: 3

Context: ...= max_pool(scores)     for _ in range(2):         supp_mask = max_pool(max_mask.float()) > 0         supp_sco...

[View in documentation](modeling_superpoint.py_docs.md)

### `supp_scores`

Occurrences: 3

Context: ...upp_mask = max_pool(max_mask.float()) > 0         supp_scores = torch.where(supp_mask, zeros, scores)         n...

[View in documentation](modeling_superpoint.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ..."pixel_values"     input_modalities = "image"     supports_gradient_checkpointing = False      def extract_one_channel_pixel_values...

[View in documentation](modeling_superpoint.py_docs.md)

### `top_k_keypoints`

Occurrences: 2

Context: ..._w     return keypoints[mask], scores[mask]   def top_k_keypoints(keypoints: torch.Tensor, scores: torch.Tensor, k:...

[View in documentation](modeling_superpoint.py_docs.md)

### `torch`

Occurrences: 60

Context: ...aclass from typing import Optional, Union  import torch from torch import nn  from transformers import Pr...

[View in documentation](modeling_superpoint.py_docs.md)

### `transformers`

Occurrences: 5

Context: ...l, Union  import torch from torch import nn  from transformers import PreTrainedModel from transformers.modeling...

[View in documentation](modeling_superpoint.py_docs.md)

### `transformers.modeling_outputs`

Occurrences: 1

Context: ...nn  from transformers import PreTrainedModel from transformers.modeling_outputs import (     BaseModelOutputWithNoAttention, ) fr...

[View in documentation](modeling_superpoint.py_docs.md)

### `transformers.models.superpoint.configuration_superpoint`

Occurrences: 1

Context: ...port (     BaseModelOutputWithNoAttention, ) from transformers.models.superpoint.configuration_superpoint import SuperPointConfig  from ...utils import (  ...

[View in documentation](modeling_superpoint.py_docs.md)

### `typing`

Occurrences: 1

Context: ...model."""  from dataclasses import dataclass from typing import Optional, Union  import torch from torch i...

[View in documentation](modeling_superpoint.py_docs.md)

### `use_return_dict`

Occurrences: 1

Context: ..._dict if return_dict is not None else self.config.use_return_dict          pixel_values = self.extract_one_channel_...

[View in documentation](modeling_superpoint.py_docs.md)

### `zeros_like`

Occurrences: 1

Context: ... stride=1, padding=nms_radius)      zeros = torch.zeros_like(scores)     max_mask = scores == max_pool(scores)...

[View in documentation](modeling_superpoint.py_docs.md)

