# Keywords: image_processing_vitpose.py

**File**: `src/transformers/models/vitpose/image_processing_vitpose.py`
**Keywords extracted**: 120

---

## Keyword Index

### `BaseImageProcessor`

Occurrences: 2

Context: ...umpy as np  from ...image_processing_utils import BaseImageProcessor, BatchFeature from ...image_transforms import to_...

[View in documentation](image_processing_vitpose.py_docs.md)

### `BatchFeature`

Occurrences: 4

Context: ...image_processing_utils import BaseImageProcessor, BatchFeature from ...image_transforms import to_channel_dimens...

[View in documentation](image_processing_vitpose.py_docs.md)

### `ChannelDimension`

Occurrences: 12

Context: ...GENET_DEFAULT_MEAN,     IMAGENET_DEFAULT_STD,     ChannelDimension,     ImageInput,     infer_channel_dimension_form...

[View in documentation](image_processing_vitpose.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2024 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](image_processing_vitpose.py_docs.md)

### `ImageInput`

Occurrences: 3

Context: ...  IMAGENET_DEFAULT_STD,     ChannelDimension,     ImageInput,     infer_channel_dimension_format,     is_scale...

[View in documentation](image_processing_vitpose.py_docs.md)

### `NumPy`

Occurrences: 1

Context: ...Tensor` objects.                 - `'np'`: Return NumPy `np.ndarray` objects.          Returns:          ...

[View in documentation](image_processing_vitpose.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...ble values are:                  - `'pt'`: Return PyTorch `torch.Tensor` objects.                 - `'np'`:...

[View in documentation](image_processing_vitpose.py_docs.md)

### `SciPy`

Occurrences: 1

Context: ...hape[-1])]      # Convert to a 3x3 matrix used by SciPy     M_scipy = np.vstack([M, [0, 0, 1]])     # If ...

[View in documentation](image_processing_vitpose.py_docs.md)

### `TYPE_CHECKING`

Occurrences: 2

Context: ...  import itertools import math from typing import TYPE_CHECKING, Optional, Union  import numpy as np  from ...ima...

[View in documentation](image_processing_vitpose.py_docs.md)

### `TensorType`

Occurrences: 4

Context: ...y_array,     valid_images, ) from ...utils import TensorType, is_scipy_available, is_torch_available, is_visio...

[View in documentation](image_processing_vitpose.py_docs.md)

### `TypeError`

Occurrences: 1

Context: ...t isinstance(heatmaps, np.ndarray):         raise TypeError("Heatmaps should be np.ndarray")     if heatmaps....

[View in documentation](image_processing_vitpose.py_docs.md)

### `ValueError`

Occurrences: 10

Context: ...darray")     if heatmaps.ndim != 4:         raise ValueError("Heatmaps should be 4-dimensional")      batch_si...

[View in documentation](image_processing_vitpose.py_docs.md)

### `VitPose`

Occurrences: 2

Context: ...s under the License. """Image processor class for VitPose."""  import itertools import math from typing imp...

[View in documentation](image_processing_vitpose.py_docs.md)

### `VitPoseEstimatorOutput`

Occurrences: 3

Context: ... TYPE_CHECKING:     from .modeling_vitpose import VitPoseEstimatorOutput  logger = logging.get_logger(__name__)   # inspir...

[View in documentation](image_processing_vitpose.py_docs.md)

### `VitPoseForPoseEstimation`

Occurrences: 1

Context: ...tputs (`VitPoseEstimatorOutput`):                 VitPoseForPoseEstimation model outputs.             boxes (`list[list[list...

[View in documentation](image_processing_vitpose.py_docs.md)

### `VitPoseImageProcessor`

Occurrences: 2

Context: ...tack(new_src, axis=-1)     return new_src   class VitPoseImageProcessor(BaseImageProcessor):     r"""     Constructs a Vi...

[View in documentation](image_processing_vitpose.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...    model_input_names = ["pixel_values"]      def __init__(         self,         do_affine_transform: bool ...

[View in documentation](image_processing_vitpose.py_docs.md)

### `affine_transform`

Occurrences: 7

Context: ...y.linalg import inv     from scipy.ndimage import affine_transform, gaussian_filter  if TYPE_CHECKING:     from .mod...

[View in documentation](image_processing_vitpose.py_docs.md)

### `all_boxes`

Occurrences: 4

Context: ...rs, scales, kernel=kernel_size         )          all_boxes = np.zeros((batch_size, 4), dtype=np.float32)    ...

[View in documentation](image_processing_vitpose.py_docs.md)

### `all_images`

Occurrences: 3

Context: ...um_persons, num_channels, height, width)          all_images = []         for image in images:             if ...

[View in documentation](image_processing_vitpose.py_docs.md)

### `aspect_ratio`

Occurrences: 5

Context: ...p_left_x, top_left_y, width, height = box[:4]     aspect_ratio = image_width / image_height     center = np.arra...

[View in documentation](image_processing_vitpose.py_docs.md)

### `batch_heatmaps`

Occurrences: 10

Context: ...dark_unbiased_data_processing(coords: np.ndarray, batch_heatmaps: np.ndarray, kernel: int = 3) -> np.ndarray:     ...

[View in documentation](image_processing_vitpose.py_docs.md)

### `batch_heatmaps_pad`

Occurrences: 8

Context: ...     batch_heatmaps = np.log(batch_heatmaps)      batch_heatmaps_pad = np.pad(batch_heatmaps, ((0, 0), (0, 0), (1, 1),...

[View in documentation](image_processing_vitpose.py_docs.md)

### `batch_size`

Occurrences: 32

Context: ...    Args:         bboxes (`np.ndarray` of shape `(batch_size, 4)):             Bounding boxes in COCO format. ...

[View in documentation](image_processing_vitpose.py_docs.md)

### `bbox_xyxy`

Occurrences: 3

Context: ...boxes:                 # Unpack the next pose and bbox_xyxy from the iterator                 pose, score, bb...

[View in documentation](image_processing_vitpose.py_docs.md)

### `bboxes_xyxy`

Occurrences: 2

Context: ...  labels = torch.arange(0, num_keypoints)         bboxes_xyxy = torch.tensor(coco_to_pascal_voc(all_boxes))    ...

[View in documentation](image_processing_vitpose.py_docs.md)

### `bottom_right_x`

Occurrences: 1

Context: ...h, height) format     to (top_left_x, top_left_y, bottom_right_x, bottom_right_y).      Args:         bboxes (`np....

[View in documentation](image_processing_vitpose.py_docs.md)

### `bottom_right_y`

Occurrences: 1

Context: ...t     to (top_left_x, top_left_y, bottom_right_x, bottom_right_y).      Args:         bboxes (`np.ndarray` of shap...

[View in documentation](image_processing_vitpose.py_docs.md)

### `box_to_center_and_scale`

Occurrences: 3

Context: ...kpt_2d_sview_rgb_img_top_down_dataset.py#L132 def box_to_center_and_scale(     box: Union[tuple, list, np.ndarray],     ima...

[View in documentation](image_processing_vitpose.py_docs.md)

### `coco_to_pascal_voc`

Occurrences: 2

Context: ... * padding_factor      return center, scale   def coco_to_pascal_voc(bboxes: np.ndarray) -> np.ndarray:     """     Co...

[View in documentation](image_processing_vitpose.py_docs.md)

### `data_format`

Occurrences: 8

Context: ...ion: float,         size: dict[str, int],         data_format: Optional[ChannelDimension] = None,         input...

[View in documentation](image_processing_vitpose.py_docs.md)

### `do_affine_transform`

Occurrences: 13

Context: ...cts a VitPose image processor.      Args:         do_affine_transform (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_vitpose.py_docs.md)

### `do_normalize`

Occurrences: 14

Context: ...` in the `preprocess`             method.         do_normalize (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_vitpose.py_docs.md)

### `do_rescale`

Occurrences: 16

Context: ...den by `size` in the `preprocess` method.         do_rescale (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_vitpose.py_docs.md)

### `encoded_inputs`

Occurrences: 2

Context: ...          data = {"pixel_values": images}         encoded_inputs = BatchFeature(data=data, tensor_type=return_tens...

[View in documentation](image_processing_vitpose.py_docs.md)

### `flattened_boxes`

Occurrences: 4

Context: ....zeros((batch_size, 2), dtype=np.float32)         flattened_boxes = list(itertools.chain(*boxes))         for i in ...

[View in documentation](image_processing_vitpose.py_docs.md)

### `flipped_tags`

Occurrences: 1

Context: ...re composed of (x, y, scores, tags,               flipped_tags)          center (`np.ndarray` of shape `(2,)`): ...

[View in documentation](image_processing_vitpose.py_docs.md)

### `gaussian_filter`

Occurrences: 2

Context: ...v     from scipy.ndimage import affine_transform, gaussian_filter  if TYPE_CHECKING:     from .modeling_vitpose imp...

[View in documentation](image_processing_vitpose.py_docs.md)

### `get_keypoint_predictions`

Occurrences: 2

Context: ...:, 3] + bboxes[:, 1] - 1      return bboxes   def get_keypoint_predictions(heatmaps: np.ndarray) -> tuple[np.ndarray, np.nda...

[View in documentation](image_processing_vitpose.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...e import VitPoseEstimatorOutput  logger = logging.get_logger(__name__)   # inspired by https://github.com/ViTA...

[View in documentation](image_processing_vitpose.py_docs.md)

### `get_warp_matrix`

Occurrences: 2

Context: ... - scale[1] * 0.5      return target_coords   def get_warp_matrix(theta: float, size_input: np.ndarray, size_dst: n...

[View in documentation](image_processing_vitpose.py_docs.md)

### `heatmaps`

Occurrences: 24

Context: ...     return bboxes   def get_keypoint_predictions(heatmaps: np.ndarray) -> tuple[np.ndarray, np.ndarray]:   ...

[View in documentation](image_processing_vitpose.py_docs.md)

### `heatmaps_reshaped`

Occurrences: 3

Context: ...ize, num_keypoints, _, width = heatmaps.shape     heatmaps_reshaped = heatmaps.reshape((batch_size, num_keypoints, -1...

[View in documentation](image_processing_vitpose.py_docs.md)

### `image_bboxes`

Occurrences: 2

Context: ...rs = zip(poses, scores, bboxes_xyxy)          for image_bboxes in boxes:             image_results: list[dict[st...

[View in documentation](image_processing_vitpose.py_docs.md)

### `image_boxes`

Occurrences: 2

Context: ...           new_images = []             for image, image_boxes in zip(images, boxes):                 for box in...

[View in documentation](image_processing_vitpose.py_docs.md)

### `image_height`

Occurrences: 8

Context: ...ple, list, np.ndarray],     image_width: int,     image_height: int,     normalize_factor: float = 200.0,     pa...

[View in documentation](image_processing_vitpose.py_docs.md)

### `image_mean`

Occurrences: 13

Context: ...e input with mean and standard deviation.         image_mean (`list[int]`, defaults to `[0.485, 0.456, 0.406]`...

[View in documentation](image_processing_vitpose.py_docs.md)

### `image_processing_utils`

Occurrences: 1

Context: ...ING, Optional, Union  import numpy as np  from ...image_processing_utils import BaseImageProcessor, BatchFeature from ...i...

[View in documentation](image_processing_vitpose.py_docs.md)

### `image_results`

Occurrences: 3

Context: ...)          for image_bboxes in boxes:             image_results: list[dict[str, torch.Tensor]] = []             f...

[View in documentation](image_processing_vitpose.py_docs.md)

### `image_std`

Occurrences: 13

Context: ...nnel, to be used when normalizing images.         image_std (`list[int]`, defaults to `[0.229, 0.224, 0.225]`...

[View in documentation](image_processing_vitpose.py_docs.md)

### `image_transforms`

Occurrences: 1

Context: ...s import BaseImageProcessor, BatchFeature from ...image_transforms import to_channel_dimension_format from ...image_...

[View in documentation](image_processing_vitpose.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...sforms import to_channel_dimension_format from ...image_utils import (     IMAGENET_DEFAULT_MEAN,     IMAGENET_...

[View in documentation](image_processing_vitpose.py_docs.md)

### `image_width`

Occurrences: 8

Context: ...ale(     box: Union[tuple, list, np.ndarray],     image_width: int,     image_height: int,     normalize_factor...

[View in documentation](image_processing_vitpose.py_docs.md)

### `infer_channel_dimension_format`

Occurrences: 2

Context: ...LT_STD,     ChannelDimension,     ImageInput,     infer_channel_dimension_format,     is_scaled_image,     make_flat_list_of_image...

[View in documentation](image_processing_vitpose.py_docs.md)

### `input_channel_dim`

Occurrences: 1

Context: ...  to_channel_dimension_format(image, data_format, input_channel_dim=input_data_format)             for image in all_i...

[View in documentation](image_processing_vitpose.py_docs.md)

### `input_data_format`

Occurrences: 15

Context: ...ormat: Optional[ChannelDimension] = None,         input_data_format: Optional[Union[str, ChannelDimension]] = None,  ...

[View in documentation](image_processing_vitpose.py_docs.md)

### `is_scaled_image`

Occurrences: 2

Context: ...ageInput,     infer_channel_dimension_format,     is_scaled_image,     make_flat_list_of_images,     to_numpy_array...

[View in documentation](image_processing_vitpose.py_docs.md)

### `is_scipy_available`

Occurrences: 2

Context: ... valid_images, ) from ...utils import TensorType, is_scipy_available, is_torch_available, is_vision_available, logging...

[View in documentation](image_processing_vitpose.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...m ...utils import TensorType, is_scipy_available, is_torch_available, is_vision_available, logging   if is_torch_avail...

[View in documentation](image_processing_vitpose.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...nsorType, is_scipy_available, is_torch_available, is_vision_available, logging   if is_torch_available():     import to...

[View in documentation](image_processing_vitpose.py_docs.md)

### `itertools`

Occurrences: 2

Context: ... """Image processor class for VitPose."""  import itertools import math from typing import TYPE_CHECKING, Opt...

[View in documentation](image_processing_vitpose.py_docs.md)

### `kernel_size`

Occurrences: 3

Context: ...ion[list[list[list[float]]], np.ndarray],         kernel_size: int = 11,         threshold: Optional[float] = N...

[View in documentation](image_processing_vitpose.py_docs.md)

### `keypoints_from_heatmaps`

Occurrences: 2

Context: ..._tensors)          return encoded_inputs      def keypoints_from_heatmaps(         self,         heatmaps: np.ndarray,     ...

[View in documentation](image_processing_vitpose.py_docs.md)

### `keypoints_labels`

Occurrences: 4

Context: ...          score = score.squeeze()                 keypoints_labels = labels                 if threshold is not None...

[View in documentation](image_processing_vitpose.py_docs.md)

### `make_flat_list_of_images`

Occurrences: 2

Context: ...hannel_dimension_format,     is_scaled_image,     make_flat_list_of_images,     to_numpy_array,     valid_images, ) from ......

[View in documentation](image_processing_vitpose.py_docs.md)

### `math`

Occurrences: 9

Context: ...or class for VitPose."""  import itertools import math from typing import TYPE_CHECKING, Optional, Union...

[View in documentation](image_processing_vitpose.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ... to be used when normalizing images.     """      model_input_names = ["pixel_values"]      def __init__(         sel...

[View in documentation](image_processing_vitpose.py_docs.md)

### `modeling_vitpose`

Occurrences: 1

Context: ...orm, gaussian_filter  if TYPE_CHECKING:     from .modeling_vitpose import VitPoseEstimatorOutput  logger = logging.g...

[View in documentation](image_processing_vitpose.py_docs.md)

### `new_images`

Occurrences: 3

Context: ...         if self.do_affine_transform:             new_images = []             for image, image_boxes in zip(im...

[View in documentation](image_processing_vitpose.py_docs.md)

### `new_src`

Occurrences: 4

Context: ...     M_inv[1, 2],         M_inv[0, 2],     )      new_src = [affine_transform(channel, M_inv, output_shape=...

[View in documentation](image_processing_vitpose.py_docs.md)

### `normalize_factor`

Occurrences: 7

Context: ...     image_width: int,     image_height: int,     normalize_factor: float = 200.0,     padding_factor: float = 1.25,...

[View in documentation](image_processing_vitpose.py_docs.md)

### `num_channels`

Occurrences: 2

Context: ...alues to be fed to a model, of shape (batch_size, num_channels, height,               width).         """       ...

[View in documentation](image_processing_vitpose.py_docs.md)

### `num_coords`

Occurrences: 4

Context: ...ypoints, height, width = batch_heatmaps.shape     num_coords = coords.shape[0]     if not (batch_size == 1 or ...

[View in documentation](image_processing_vitpose.py_docs.md)

### `num_keypoints`

Occurrences: 22

Context: ...    heatmaps (`np.ndarray` of shape `(batch_size, num_keypoints, height, width)`):             Model predicted he...

[View in documentation](image_processing_vitpose.py_docs.md)

### `num_persons`

Occurrences: 4

Context: ...    Args:         coords (`np.ndarray` of shape `(num_persons, num_keypoints, 2)`):             Initial coordin...

[View in documentation](image_processing_vitpose.py_docs.md)

### `numpy`

Occurrences: 5

Context: ...ing import TYPE_CHECKING, Optional, Union  import numpy as np  from ...image_processing_utils import Base...

[View in documentation](image_processing_vitpose.py_docs.md)

### `ones_like`

Occurrences: 1

Context: ... / (output_size[1] - 1.0)      target_coords = np.ones_like(coords)     target_coords[:, 0] = coords[:, 0] * ...

[View in documentation](image_processing_vitpose.py_docs.md)

### `output_shape`

Occurrences: 1

Context: ...      new_src = [affine_transform(channel, M_inv, output_shape=size, order=1) for channel in channels]     new_s...

[View in documentation](image_processing_vitpose.py_docs.md)

### `output_size`

Occurrences: 6

Context: ...p.ndarray, center: np.ndarray, scale: np.ndarray, output_size: np.ndarray) -> np.ndarray:     """Get final keyp...

[View in documentation](image_processing_vitpose.py_docs.md)

### `padding_factor`

Occurrences: 3

Context: ...ht: int,     normalize_factor: float = 200.0,     padding_factor: float = 1.25, ):     """     Encodes a bounding ...

[View in documentation](image_processing_vitpose.py_docs.md)

### `pixel_values`

Occurrences: 4

Context: ...lizing images.     """      model_input_names = ["pixel_values"]      def __init__(         self,         do_aff...

[View in documentation](image_processing_vitpose.py_docs.md)

### `pose_bbox_pairs`

Occurrences: 2

Context: ...list[list[dict[str, torch.Tensor]]] = []          pose_bbox_pairs = zip(poses, scores, bboxes_xyxy)          for im...

[View in documentation](image_processing_vitpose.py_docs.md)

### `pose_result`

Occurrences: 2

Context: ...s_labels = keypoints_labels[keep]                 pose_result = {"keypoints": pose, "scores": score, "labels": ...

[View in documentation](image_processing_vitpose.py_docs.md)

### `post_dark_unbiased_data_processing`

Occurrences: 2

Context: ... > 0.0, preds, -1)     return preds, scores   def post_dark_unbiased_data_processing(coords: np.ndarray, batch_heatmaps: np.ndarray, k...

[View in documentation](image_processing_vitpose.py_docs.md)

### `post_process_pose_estimation`

Occurrences: 1

Context: ...t, width])          return preds, scores      def post_process_pose_estimation(         self,         outputs: "VitPoseEstimator...

[View in documentation](image_processing_vitpose.py_docs.md)

### `post_processing`

Occurrences: 1

Context: ...hub.com/open-mmlab/mmpose/blob/master/mmpose/core/post_processing/post_transforms.py      Args:         theta (`flo...

[View in documentation](image_processing_vitpose.py_docs.md)

### `post_transforms`

Occurrences: 1

Context: ...ab/mmpose/blob/master/mmpose/core/post_processing/post_transforms.py      Args:         theta (`float`):           ...

[View in documentation](image_processing_vitpose.py_docs.md)

### `preprocess`

Occurrences: 4

Context: .... Can             be overridden by `size` in the `preprocess` method.         do_rescale (`bool`, *optional*, ...

[View in documentation](image_processing_vitpose.py_docs.md)

### `rescale_factor`

Occurrences: 13

Context: ...e pixel values floats between 0. and 1.).         rescale_factor (`int` or `float`, *optional*, defaults to `1/255...

[View in documentation](image_processing_vitpose.py_docs.md)

### `return_tensors`

Occurrences: 3

Context: ...tional[Union[float, list[float]]] = None,         return_tensors: Optional[Union[str, TensorType]] = None,        ...

[View in documentation](image_processing_vitpose.py_docs.md)

### `scale_factor`

Occurrences: 2

Context: ...t_sizes[i][0], target_sizes[i][1]                 scale_factor = np.array([image_width, image_height, image_widt...

[View in documentation](image_processing_vitpose.py_docs.md)

### `scale_x`

Occurrences: 6

Context: ...  scale_y = scale[1] / (output_size[0] - 1.0)     scale_x = scale[0] / (output_size[1] - 1.0)      target_c...

[View in documentation](image_processing_vitpose.py_docs.md)

### `scale_y`

Occurrences: 6

Context: ... 200.0      # We use unbiased data processing     scale_y = scale[1] / (output_size[0] - 1.0)     scale_x =...

[View in documentation](image_processing_vitpose.py_docs.md)

### `scipy.linalg`

Occurrences: 1

Context: ...    import PIL  if is_scipy_available():     from scipy.linalg import inv     from scipy.ndimage import affine_t...

[View in documentation](image_processing_vitpose.py_docs.md)

### `scipy.ndimage`

Occurrences: 2

Context: ...able():     from scipy.linalg import inv     from scipy.ndimage import affine_transform, gaussian_filter  if TYPE...

[View in documentation](image_processing_vitpose.py_docs.md)

### `scipy_warp_affine`

Occurrences: 2

Context: ....5 * size_target[1]     )     return matrix   def scipy_warp_affine(src, M, size):     """     This function implemen...

[View in documentation](image_processing_vitpose.py_docs.md)

### `score`

Occurrences: 8

Context: ...np.ndarray]:     """Get keypoint predictions from score maps.      Args:         heatmaps (`np.ndarray` o...

[View in documentation](image_processing_vitpose.py_docs.md)

### `size_dst`

Occurrences: 4

Context: ...warp_matrix(theta: float, size_input: np.ndarray, size_dst: np.ndarray, size_target: np.ndarray):     """   ...

[View in documentation](image_processing_vitpose.py_docs.md)

### `size_input`

Occurrences: 6

Context: ...target_coords   def get_warp_matrix(theta: float, size_input: np.ndarray, size_dst: np.ndarray, size_target: n...

[View in documentation](image_processing_vitpose.py_docs.md)

### `size_target`

Occurrences: 6

Context: ...at, size_input: np.ndarray, size_dst: np.ndarray, size_target: np.ndarray):     """     Calculate the transform...

[View in documentation](image_processing_vitpose.py_docs.md)

### `target_coords`

Occurrences: 4

Context: ... scale_x = scale[0] / (output_size[1] - 1.0)      target_coords = np.ones_like(coords)     target_coords[:, 0] = ...

[View in documentation](image_processing_vitpose.py_docs.md)

### `target_sizes`

Occurrences: 7

Context: ...       threshold: Optional[float] = None,         target_sizes: Optional[Union[TensorType, list[tuple]]] = None,...

[View in documentation](image_processing_vitpose.py_docs.md)

### `tensor_type`

Occurrences: 1

Context: ...         encoded_inputs = BatchFeature(data=data, tensor_type=return_tensors)          return encoded_inputs   ...

[View in documentation](image_processing_vitpose.py_docs.md)

### `to_channel_dimension_format`

Occurrences: 4

Context: ...sor, BatchFeature from ...image_transforms import to_channel_dimension_format from ...image_utils import (     IMAGENET_DEFAULT...

[View in documentation](image_processing_vitpose.py_docs.md)

### `to_numpy_array`

Occurrences: 2

Context: ...s_scaled_image,     make_flat_list_of_images,     to_numpy_array,     valid_images, ) from ...utils import TensorT...

[View in documentation](image_processing_vitpose.py_docs.md)

### `top_left_x`

Occurrences: 7

Context: ...array`):             Bounding box in COCO format (top_left_x, top_left_y, width, height).         image_width ...

[View in documentation](image_processing_vitpose.py_docs.md)

### `top_left_y`

Occurrences: 7

Context: ...         Bounding box in COCO format (top_left_x, top_left_y, width, height).         image_width (`int`):    ...

[View in documentation](image_processing_vitpose.py_docs.md)

### `torch`

Occurrences: 10

Context: ...le, logging   if is_torch_available():     import torch  if is_vision_available():     import PIL  if is_...

[View in documentation](image_processing_vitpose.py_docs.md)

### `transform_preds`

Occurrences: 2

Context: ...an, derivative).squeeze()     return coords   def transform_preds(coords: np.ndarray, center: np.ndarray, scale: np...

[View in documentation](image_processing_vitpose.py_docs.md)

### `transformed_image`

Occurrences: 2

Context: ...factor,                     )                     transformed_image = self.affine_transform(                         ...

[View in documentation](image_processing_vitpose.py_docs.md)

### `tutorial_warp_affine`

Occurrences: 1

Context: ...sform.html and https://docs.opencv.org/4.x/d4/d61/tutorial_warp_affine.html for more details.      Note: the original im...

[View in documentation](image_processing_vitpose.py_docs.md)

### `typing`

Occurrences: 1

Context: ...or VitPose."""  import itertools import math from typing import TYPE_CHECKING, Optional, Union  import num...

[View in documentation](image_processing_vitpose.py_docs.md)

### `unbiased_data_processing`

Occurrences: 1

Context: ...array:     """DARK post-pocessing. Implemented by unbiased_data_processing.      Paper references:     - Huang et al. The De...

[View in documentation](image_processing_vitpose.py_docs.md)

### `valid_images`

Occurrences: 2

Context: ...make_flat_list_of_images,     to_numpy_array,     valid_images, ) from ...utils import TensorType, is_scipy_avai...

[View in documentation](image_processing_vitpose.py_docs.md)

### `warning_once`

Occurrences: 1

Context: ...age(images[0]) and do_rescale:             logger.warning_once(                 "It looks like you are trying to...

[View in documentation](image_processing_vitpose.py_docs.md)

