# Keywords: image_processing_utils.py

**File**: `src/transformers/image_processing_utils.py`
**Keywords extracted**: 87

---

## Keyword Index

### `BaseImageProcessor`

Occurrences: 1

Context: ..._type", ]   @requires(backends=("vision",)) class BaseImageProcessor(ImageProcessingMixin):     valid_kwargs = ImagesK...

[View in documentation](image_processing_utils.py_docs.md)

### `BatchFeature`

Occurrences: 3

Context: ...t numpy as np  from .image_processing_base import BatchFeature, ImageProcessingMixin from .image_transforms impo...

[View in documentation](image_processing_utils.py_docs.md)

### `ChannelDimension`

Occurrences: 25

Context: ...crop, normalize, rescale from .image_utils import ChannelDimension, ImageInput, get_image_size from .processing_util...

[View in documentation](image_processing_utils.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2022 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](image_processing_utils.py_docs.md)

### `ImageInput`

Occurrences: 2

Context: ...escale from .image_utils import ChannelDimension, ImageInput, get_image_size from .processing_utils import Ima...

[View in documentation](image_processing_utils.py_docs.md)

### `ImageProcessingMixin`

Occurrences: 2

Context: ... from .image_processing_base import BatchFeature, ImageProcessingMixin from .image_transforms import center_crop, normal...

[View in documentation](image_processing_utils.py_docs.md)

### `ImagesKwargs`

Occurrences: 3

Context: ...put, get_image_size from .processing_utils import ImagesKwargs, Unpack from .utils import logging from .utils.im...

[View in documentation](image_processing_utils.py_docs.md)

### `Iterable`

Occurrences: 7

Context: ...License.  import math from collections.abc import Iterable from typing import Optional, Union  import numpy ...

[View in documentation](image_processing_utils.py_docs.md)

### `NotImplementedError`

Occurrences: 1

Context: ... images, **kwargs) -> BatchFeature:         raise NotImplementedError("Each image processor must implement its own prep...

[View in documentation](image_processing_utils.py_docs.md)

### `Optional`

Occurrences: 11

Context: ...ollections.abc import Iterable from typing import Optional, Union  import numpy as np  from .image_processin...

[View in documentation](image_processing_utils.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...is image processor is a fast processor (backed by PyTorch and TorchVision).         """         return Fals...

[View in documentation](image_processing_utils.py_docs.md)

### `TorchVision`

Occurrences: 1

Context: ...cessor is a fast processor (backed by PyTorch and TorchVision).         """         return False      def __cal...

[View in documentation](image_processing_utils.py_docs.md)

### `ValueError`

Occurrences: 5

Context: ...in size or "width" not in size:             raise ValueError(f"The size dictionary must have keys 'height' and...

[View in documentation](image_processing_utils.py_docs.md)

### `__call__`

Occurrences: 1

Context: ...ision).         """         return False      def __call__(self, images: ImageInput, *args, **kwargs: Unpack...

[View in documentation](image_processing_utils.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...gMixin):     valid_kwargs = ImagesKwargs      def __init__(self, **kwargs):         super().__init__(**kwarg...

[View in documentation](image_processing_utils.py_docs.md)

### `allowed_keys`

Occurrences: 2

Context: ...   size_dict_keys = set(size_dict.keys())     for allowed_keys in VALID_SIZE_DICT_KEYS:         if size_dict_key...

[View in documentation](image_processing_utils.py_docs.md)

### `best_fit`

Occurrences: 3

Context: ...iginal_height, original_width = original_size     best_fit = None     max_effective_resolution = 0     min_w...

[View in documentation](image_processing_utils.py_docs.md)

### `center_crop`

Occurrences: 3

Context: ...mageProcessingMixin from .image_transforms import center_crop, normalize, rescale from .image_utils import Chan...

[View in documentation](image_processing_utils.py_docs.md)

### `channel_dim`

Occurrences: 1

Context: ...al_height, original_width = get_image_size(image, channel_dim=input_data_format)     target_height, target_widt...

[View in documentation](image_processing_utils.py_docs.md)

### `channels_first`

Occurrences: 6

Context: ...image is used. Can be one of:                 - `"channels_first"` or `ChannelDimension.FIRST`: image in (num_chan...

[View in documentation](image_processing_utils.py_docs.md)

### `channels_last`

Occurrences: 6

Context: ...nnels, height, width) format.                 - `"channels_last"` or `ChannelDimension.LAST`: image in (height, w...

[View in documentation](image_processing_utils.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ... limitations under the License.  import math from collections.abc import Iterable from typing import Optional, Unio...

[View in documentation](image_processing_utils.py_docs.md)

### `convert_to_size_dict`

Occurrences: 2

Context: ...s:             return True     return False   def convert_to_size_dict(     size, max_size: Optional[int] = None, defaul...

[View in documentation](image_processing_utils.py_docs.md)

### `crop_size`

Occurrences: 1

Context: ...ze["width"])`. If the input size is smaller than `crop_size` along         any edge, the image is padded with...

[View in documentation](image_processing_utils.py_docs.md)

### `data_format`

Occurrences: 12

Context: ... image: np.ndarray,         scale: float,         data_format: Optional[Union[str, ChannelDimension]] = None,  ...

[View in documentation](image_processing_utils.py_docs.md)

### `default_to_square`

Occurrences: 12

Context: ...e_dict(     size, max_size: Optional[int] = None, default_to_square: bool = True, height_width_order: bool = True ): ...

[View in documentation](image_processing_utils.py_docs.md)

### `downscaled_height`

Occurrences: 2

Context: ...ight / original_height)         downscaled_width, downscaled_height = int(original_width * scale), int(original_heigh...

[View in documentation](image_processing_utils.py_docs.md)

### `downscaled_width`

Occurrences: 2

Context: ...original_width, height / original_height)         downscaled_width, downscaled_height = int(original_width * scale),...

[View in documentation](image_processing_utils.py_docs.md)

### `effective_resolution`

Occurrences: 5

Context: ...th * scale), int(original_height * scale)         effective_resolution = min(downscaled_width * downscaled_height, origi...

[View in documentation](image_processing_utils.py_docs.md)

### `encoder_dict`

Occurrences: 3

Context: ...kwargs,         )      def to_dict(self):         encoder_dict = super().to_dict()         encoder_dict.pop("_va...

[View in documentation](image_processing_utils.py_docs.md)

### `get_image_size`

Occurrences: 2

Context: ....image_utils import ChannelDimension, ImageInput, get_image_size from .processing_utils import ImagesKwargs, Unpac...

[View in documentation](image_processing_utils.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...s.import_utils import requires   logger = logging.get_logger(__name__)   INIT_SERVICE_KWARGS = [     "processo...

[View in documentation](image_processing_utils.py_docs.md)

### `get_patch_output_size`

Occurrences: 1

Context: ..._fit = (height, width)      return best_fit   def get_patch_output_size(image, target_resolution, input_data_format):    ...

[View in documentation](image_processing_utils.py_docs.md)

### `get_size_dict`

Occurrences: 2

Context: ... num_channels) format.         """         size = get_size_dict(size)         if "height" not in size or "width" ...

[View in documentation](image_processing_utils.py_docs.md)

### `height_width_order`

Occurrences: 7

Context: ...onal[int] = None, default_to_square: bool = True, height_width_order: bool = True ):     # By default, if size is an i...

[View in documentation](image_processing_utils.py_docs.md)

### `image_mean`

Occurrences: 1

Context: ... """         Normalize an image. image = (image - image_mean) / image_std.          Args:             image (`...

[View in documentation](image_processing_utils.py_docs.md)

### `image_processing_base`

Occurrences: 1

Context: ...import Optional, Union  import numpy as np  from .image_processing_base import BatchFeature, ImageProcessingMixin from .i...

[View in documentation](image_processing_utils.py_docs.md)

### `image_processor_type`

Occurrences: 1

Context: ...IT_SERVICE_KWARGS = [     "processor_class",     "image_processor_type", ]   @requires(backends=("vision",)) class BaseI...

[View in documentation](image_processing_utils.py_docs.md)

### `image_std`

Occurrences: 1

Context: ...ormalize an image. image = (image - image_mean) / image_std.          Args:             image (`np.ndarray`):...

[View in documentation](image_processing_utils.py_docs.md)

### `image_transforms`

Occurrences: 1

Context: ...e import BatchFeature, ImageProcessingMixin from .image_transforms import center_crop, normalize, rescale from .imag...

[View in documentation](image_processing_utils.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...orms import center_crop, normalize, rescale from .image_utils import ChannelDimension, ImageInput, get_image_si...

[View in documentation](image_processing_utils.py_docs.md)

### `import_utils`

Occurrences: 1

Context: ...gs, Unpack from .utils import logging from .utils.import_utils import requires   logger = logging.get_logger(__n...

[View in documentation](image_processing_utils.py_docs.md)

### `input_data_format`

Occurrences: 14

Context: ...nal[Union[str, ChannelDimension]] = None,         input_data_format: Optional[Union[str, ChannelDimension]] = None,  ...

[View in documentation](image_processing_utils.py_docs.md)

### `is_fast`

Occurrences: 1

Context: ...super().__init__(**kwargs)      @property     def is_fast(self) -> bool:         """         `bool`: Whethe...

[View in documentation](image_processing_utils.py_docs.md)

### `is_valid_size_dict`

Occurrences: 2

Context: ..._edge"},     {"max_height", "max_width"}, )   def is_valid_size_dict(size_dict):     if not isinstance(size_dict, dict...

[View in documentation](image_processing_utils.py_docs.md)

### `logging`

Occurrences: 2

Context: ...ls import ImagesKwargs, Unpack from .utils import logging from .utils.import_utils import requires   logger...

[View in documentation](image_processing_utils.py_docs.md)

### `longest_edge`

Occurrences: 5

Context: ..."},     {"shortest_edge"},     {"shortest_edge", "longest_edge"},     {"longest_edge"},     {"max_height", "max_...

[View in documentation](image_processing_utils.py_docs.md)

### `math`

Occurrences: 3

Context: ...ions and # limitations under the License.  import math from collections.abc import Iterable from typing ...

[View in documentation](image_processing_utils.py_docs.md)

### `max_effective_resolution`

Occurrences: 4

Context: ...nal_width = original_size     best_fit = None     max_effective_resolution = 0     min_wasted_resolution = float("inf")     ...

[View in documentation](image_processing_utils.py_docs.md)

### `max_height`

Occurrences: 1

Context: ...ge", "longest_edge"},     {"longest_edge"},     {"max_height", "max_width"}, )   def is_valid_size_dict(size_d...

[View in documentation](image_processing_utils.py_docs.md)

### `max_size`

Occurrences: 14

Context: ...eturn False   def convert_to_size_dict(     size, max_size: Optional[int] = None, default_to_square: bool = ...

[View in documentation](image_processing_utils.py_docs.md)

### `max_width`

Occurrences: 1

Context: ...edge"},     {"longest_edge"},     {"max_height", "max_width"}, )   def is_valid_size_dict(size_dict):     if ...

[View in documentation](image_processing_utils.py_docs.md)

### `min_wasted_resolution`

Occurrences: 3

Context: ...t_fit = None     max_effective_resolution = 0     min_wasted_resolution = float("inf")      for height, width in possible...

[View in documentation](image_processing_utils.py_docs.md)

### `new_height`

Occurrences: 3

Context: ...scale_h:         new_width = target_width         new_height = min(math.ceil(original_height * scale_w), targe...

[View in documentation](image_processing_utils.py_docs.md)

### `new_width`

Occurrences: 3

Context: ...riginal_height      if scale_w < scale_h:         new_width = target_width         new_height = min(math.ceil...

[View in documentation](image_processing_utils.py_docs.md)

### `normalize`

Occurrences: 4

Context: ...gMixin from .image_transforms import center_crop, normalize, rescale from .image_utils import ChannelDimensio...

[View in documentation](image_processing_utils.py_docs.md)

### `num_channels`

Occurrences: 12

Context: ...ls_first"` or `ChannelDimension.FIRST`: image in (num_channels, height, width) format.                 - `"chann...

[View in documentation](image_processing_utils.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...erable from typing import Optional, Union  import numpy as np  from .image_processing_base import BatchFe...

[View in documentation](image_processing_utils.py_docs.md)

### `original_height`

Occurrences: 7

Context: ...lution in the format (height, width).     """     original_height, original_width = original_size     best_fit = No...

[View in documentation](image_processing_utils.py_docs.md)

### `original_size`

Occurrences: 3

Context: ...    return size_dict   def select_best_resolution(original_size: tuple, possible_resolutions: list) -> tuple:    ...

[View in documentation](image_processing_utils.py_docs.md)

### `original_width`

Occurrences: 7

Context: ...mat (height, width).     """     original_height, original_width = original_size     best_fit = None     max_effec...

[View in documentation](image_processing_utils.py_docs.md)

### `param_name`

Occurrences: 3

Context: ...l = True,     default_to_square: bool = True,     param_name="size", ) -> dict:     """     Converts the old s...

[View in documentation](image_processing_utils.py_docs.md)

### `possible_resolutions`

Occurrences: 3

Context: ... def select_best_resolution(original_size: tuple, possible_resolutions: list) -> tuple:     """     Selects the best res...

[View in documentation](image_processing_utils.py_docs.md)

### `preprocess`

Occurrences: 3

Context: ...mage or a batch of images."""         return self.preprocess(images, *args, **kwargs)      def preprocess(self...

[View in documentation](image_processing_utils.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...hannelDimension, ImageInput, get_image_size from .processing_utils import ImagesKwargs, Unpack from .utils import lo...

[View in documentation](image_processing_utils.py_docs.md)

### `processor_class`

Occurrences: 1

Context: ...t_logger(__name__)   INIT_SERVICE_KWARGS = [     "processor_class",     "image_processor_type", ]   @requires(backe...

[View in documentation](image_processing_utils.py_docs.md)

### `requires`

Occurrences: 2

Context: ...ls import logging from .utils.import_utils import requires   logger = logging.get_logger(__name__)   INIT_SE...

[View in documentation](image_processing_utils.py_docs.md)

### `rescale`

Occurrences: 5

Context: ... .image_transforms import center_crop, normalize, rescale from .image_utils import ChannelDimension, ImageI...

[View in documentation](image_processing_utils.py_docs.md)

### `scale_h`

Occurrences: 3

Context: ...      scale_w = target_width / original_width     scale_h = target_height / original_height      if scale_w...

[View in documentation](image_processing_utils.py_docs.md)

### `scale_w`

Occurrences: 3

Context: ...get_height, target_width = target_resolution      scale_w = target_width / original_width     scale_h = tar...

[View in documentation](image_processing_utils.py_docs.md)

### `select_best_resolution`

Occurrences: 1

Context: ...ict.keys()}"         )     return size_dict   def select_best_resolution(original_size: tuple, possible_resolutions: list)...

[View in documentation](image_processing_utils.py_docs.md)

### `shortest_edge`

Occurrences: 4

Context: ...SIZE_DICT_KEYS = (     {"height", "width"},     {"shortest_edge"},     {"shortest_edge", "longest_edge"},     {"l...

[View in documentation](image_processing_utils.py_docs.md)

### `size_dict`

Occurrences: 12

Context: ...height", "max_width"}, )   def is_valid_size_dict(size_dict):     if not isinstance(size_dict, dict):        ...

[View in documentation](image_processing_utils.py_docs.md)

### `size_dict_keys`

Occurrences: 2

Context: ...tance(size_dict, dict):         return False      size_dict_keys = set(size_dict.keys())     for allowed_keys in V...

[View in documentation](image_processing_utils.py_docs.md)

### `target_height`

Occurrences: 4

Context: ...ge_size(image, channel_dim=input_data_format)     target_height, target_width = target_resolution      scale_w = ...

[View in documentation](image_processing_utils.py_docs.md)

### `target_resolution`

Occurrences: 2

Context: ...eturn best_fit   def get_patch_output_size(image, target_resolution, input_data_format):     """     Given an image a...

[View in documentation](image_processing_utils.py_docs.md)

### `target_width`

Occurrences: 4

Context: ...channel_dim=input_data_format)     target_height, target_width = target_resolution      scale_w = target_width /...

[View in documentation](image_processing_utils.py_docs.md)

### `to_dict`

Occurrences: 2

Context: ..._format,             **kwargs,         )      def to_dict(self):         encoder_dict = super().to_dict()  ...

[View in documentation](image_processing_utils.py_docs.md)

### `typing`

Occurrences: 1

Context: ...rt math from collections.abc import Iterable from typing import Optional, Union  import numpy as np  from ...

[View in documentation](image_processing_utils.py_docs.md)

### `valid_kwargs`

Occurrences: 1

Context: ...ass BaseImageProcessor(ImageProcessingMixin):     valid_kwargs = ImagesKwargs      def __init__(self, **kwargs):...

[View in documentation](image_processing_utils.py_docs.md)

### `wasted_resolution`

Occurrences: 3

Context: ...height, original_width * original_height)         wasted_resolution = (width * height) - effective_resolution        ...

[View in documentation](image_processing_utils.py_docs.md)

