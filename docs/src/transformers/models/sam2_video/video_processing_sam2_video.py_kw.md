# Keywords: video_processing_sam2_video.py

**File**: `src/transformers/models/sam2_video/video_processing_sam2_video.py`
**Keywords extracted**: 45

---

## Keyword Index

### `BaseVideoProcessor`

Occurrences: 2

Context: ... TensorType from ...video_processing_utils import BaseVideoProcessor   class Sam2VideoVideoProcessor(BaseVideoProcesso...

[View in documentation](video_processing_sam2_video.py_docs.md)

### `BatchFeature`

Occurrences: 3

Context: ...nal as F_t  from ...image_processing_utils import BatchFeature from ...image_utils import IMAGENET_DEFAULT_MEAN,...

[View in documentation](video_processing_sam2_video.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](video_processing_sam2_video.py_docs.md)

### `IMAGENET_DEFAULT_MEAN`

Occurrences: 2

Context: ...ls import BatchFeature from ...image_utils import IMAGENET_DEFAULT_MEAN, IMAGENET_DEFAULT_STD, PILImageResampling, SizeDi...

[View in documentation](video_processing_sam2_video.py_docs.md)

### `Optional`

Occurrences: 2

Context: ... processor class for SAM2."""  from typing import Optional, Union  import numpy as np import torch from torc...

[View in documentation](video_processing_sam2_video.py_docs.md)

### `Sam2VideoVideoProcessor`

Occurrences: 2

Context: ...rocessing_utils import BaseVideoProcessor   class Sam2VideoVideoProcessor(BaseVideoProcessor):     resample = PILImageResam...

[View in documentation](video_processing_sam2_video.py_docs.md)

### `SizeDict`

Occurrences: 2

Context: ...T_MEAN, IMAGENET_DEFAULT_STD, PILImageResampling, SizeDict from ...utils import TensorType from ...video_pro...

[View in documentation](video_processing_sam2_video.py_docs.md)

### `TensorType`

Occurrences: 2

Context: ...PILImageResampling, SizeDict from ...utils import TensorType from ...video_processing_utils import BaseVideoPr...

[View in documentation](video_processing_sam2_video.py_docs.md)

### `TypeError`

Occurrences: 1

Context: ...ce(masks[i], torch.Tensor):                 raise TypeError("Input masks should be a list of `torch.tensors` ...

[View in documentation](video_processing_sam2_video.py_docs.md)

### `_preprocess`

Occurrences: 2

Context: ...rmalize = True     do_convert_rgb = True      def _preprocess(         self,         videos: list["torch.Tensor...

[View in documentation](video_processing_sam2_video.py_docs.md)

### `align_corners`

Occurrences: 2

Context: ...ate(masks[i], target_image_size, mode="bilinear", align_corners=False)             interpolated_mask = interpolat...

[View in documentation](video_processing_sam2_video.py_docs.md)

### `batch_feature`

Occurrences: 4

Context: ... size.width) for _ in range(len(videos))]         batch_feature = super()._preprocess(videos, size=size, return_t...

[View in documentation](video_processing_sam2_video.py_docs.md)

### `batch_size`

Occurrences: 2

Context: ...          Batched masks from the mask_decoder in (batch_size, num_channels, height, width) format.            ...

[View in documentation](video_processing_sam2_video.py_docs.md)

### `do_convert_rgb`

Occurrences: 1

Context: ...    do_rescale = True     do_normalize = True     do_convert_rgb = True      def _preprocess(         self,       ...

[View in documentation](video_processing_sam2_video.py_docs.md)

### `do_normalize`

Occurrences: 1

Context: ...4}     do_resize = True     do_rescale = True     do_normalize = True     do_convert_rgb = True      def _prepro...

[View in documentation](video_processing_sam2_video.py_docs.md)

### `do_rescale`

Occurrences: 1

Context: ...t": 1024, "width": 1024}     do_resize = True     do_rescale = True     do_normalize = True     do_convert_rgb...

[View in documentation](video_processing_sam2_video.py_docs.md)

### `do_resize`

Occurrences: 1

Context: ...TD     size = {"height": 1024, "width": 1024}     do_resize = True     do_rescale = True     do_normalize = T...

[View in documentation](video_processing_sam2_video.py_docs.md)

### `from_numpy`

Occurrences: 1

Context: ...i], np.ndarray):                 masks[i] = torch.from_numpy(masks[i])             elif not isinstance(masks[i...

[View in documentation](video_processing_sam2_video.py_docs.md)

### `functional`

Occurrences: 1

Context: ...ort numpy as np import torch from torch.nn import functional as F_t  from ...image_processing_utils import Bat...

[View in documentation](video_processing_sam2_video.py_docs.md)

### `image_mean`

Occurrences: 1

Context: ...):     resample = PILImageResampling.BILINEAR     image_mean = IMAGENET_DEFAULT_MEAN     image_std = IMAGENET_...

[View in documentation](video_processing_sam2_video.py_docs.md)

### `image_processing_utils`

Occurrences: 1

Context: ...h from torch.nn import functional as F_t  from ...image_processing_utils import BatchFeature from ...image_utils import IM...

[View in documentation](video_processing_sam2_video.py_docs.md)

### `image_std`

Occurrences: 1

Context: ...LINEAR     image_mean = IMAGENET_DEFAULT_MEAN     image_std = IMAGENET_DEFAULT_STD     size = {"height": 1024...

[View in documentation](video_processing_sam2_video.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...mage_processing_utils import BatchFeature from ...image_utils import IMAGENET_DEFAULT_MEAN, IMAGENET_DEFAULT_ST...

[View in documentation](video_processing_sam2_video.py_docs.md)

### `interpolated_mask`

Occurrences: 8

Context: ....tensors` or a list of `np.ndarray`")             interpolated_mask = F_t.interpolate(masks[i], target_image_size, mo...

[View in documentation](video_processing_sam2_video.py_docs.md)

### `mask_decoder`

Occurrences: 1

Context: ...array]]`):                 Batched masks from the mask_decoder in (batch_size, num_channels, height, width) form...

[View in documentation](video_processing_sam2_video.py_docs.md)

### `mask_threshold`

Occurrences: 3

Context: ...elf, masks, original_sizes, reshaped_input_sizes, mask_threshold=0.0, binarize=True, pad_size=None     ):         ...

[View in documentation](video_processing_sam2_video.py_docs.md)

### `num_channels`

Occurrences: 2

Context: ...tched masks from the mask_decoder in (batch_size, num_channels, height, width) format.             original_size...

[View in documentation](video_processing_sam2_video.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...2."""  from typing import Optional, Union  import numpy as np import torch from torch.nn import functiona...

[View in documentation](video_processing_sam2_video.py_docs.md)

### `original_size`

Occurrences: 3

Context: ...at, where (height, width)             is given by original_size.         """         pad_size = self.size if pad_...

[View in documentation](video_processing_sam2_video.py_docs.md)

### `original_sizes`

Occurrences: 9

Context: ...         **kwargs,     ) -> BatchFeature:         original_sizes = [video.shape[-2:] for video in videos]         ...

[View in documentation](video_processing_sam2_video.py_docs.md)

### `output_masks`

Occurrences: 3

Context: ...put_sizes = reshaped_input_sizes.tolist()         output_masks = []         for i, original_size in enumerate(or...

[View in documentation](video_processing_sam2_video.py_docs.md)

### `pad_size`

Occurrences: 9

Context: ...d_input_sizes, mask_threshold=0.0, binarize=True, pad_size=None     ):         """         Remove padding an...

[View in documentation](video_processing_sam2_video.py_docs.md)

### `post_process_masks`

Occurrences: 1

Context: ...,         )         return batch_feature      def post_process_masks(         self, masks, original_sizes, reshaped_in...

[View in documentation](video_processing_sam2_video.py_docs.md)

### `reshaped_input_sizes`

Occurrences: 10

Context: ... = [video.shape[-2:] for video in videos]         reshaped_input_sizes = [(size.height, size.width) for _ in range(len(v...

[View in documentation](video_processing_sam2_video.py_docs.md)

### `return_tensors`

Occurrences: 4

Context: ...["torch.Tensor"],         size: SizeDict,         return_tensors: Optional[Union[str, TensorType]],         **kwar...

[View in documentation](video_processing_sam2_video.py_docs.md)

### `target_image_size`

Occurrences: 2

Context: ...lf.size if pad_size is None else pad_size         target_image_size = (pad_size["height"], pad_size["width"])        ...

[View in documentation](video_processing_sam2_video.py_docs.md)

### `tensor_type`

Occurrences: 1

Context: ... **batch_feature.data,             },             tensor_type=return_tensors,         )         return batch_fe...

[View in documentation](video_processing_sam2_video.py_docs.md)

### `torch`

Occurrences: 12

Context: ...import Optional, Union  import numpy as np import torch from torch.nn import functional as F_t  from ...i...

[View in documentation](video_processing_sam2_video.py_docs.md)

### `torch.nn`

Occurrences: 1

Context: ...onal, Union  import numpy as np import torch from torch.nn import functional as F_t  from ...image_processin...

[View in documentation](video_processing_sam2_video.py_docs.md)

### `typing`

Occurrences: 1

Context: ... """Fast Image processor class for SAM2."""  from typing import Optional, Union  import numpy as np import...

[View in documentation](video_processing_sam2_video.py_docs.md)

### `video_processing_utils`

Occurrences: 1

Context: ... SizeDict from ...utils import TensorType from ...video_processing_utils import BaseVideoProcessor   class Sam2VideoVideoP...

[View in documentation](video_processing_sam2_video.py_docs.md)

