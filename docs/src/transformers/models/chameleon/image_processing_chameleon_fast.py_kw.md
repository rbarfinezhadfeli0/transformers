# Keywords: image_processing_chameleon_fast.py

**File**: `src/transformers/models/chameleon/image_processing_chameleon_fast.py`
**Keywords extracted**: 35

---

## Keyword Index

### `BaseImageProcessorFast`

Occurrences: 2

Context: ... as F  from ...image_processing_utils_fast import BaseImageProcessorFast from ...image_utils import ImageInput, PILImageRe...

[View in documentation](image_processing_chameleon_fast.py_docs.md)

### `ChameleonImageProcessorFast`

Occurrences: 2

Context: ...ging.get_logger(__name__)   @auto_docstring class ChameleonImageProcessorFast(BaseImageProcessorFast):     resample = PILImageR...

[View in documentation](image_processing_chameleon_fast.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 Meta Inc. and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](image_processing_chameleon_fast.py_docs.md)

### `ImageInput`

Occurrences: 4

Context: ...BaseImageProcessorFast from ...image_utils import ImageInput, PILImageResampling, SizeDict from ...utils impor...

[View in documentation](image_processing_chameleon_fast.py_docs.md)

### `InterpolationMode`

Occurrences: 8

Context: ...ize: SizeDict,         interpolation: Optional["F.InterpolationMode"] = None,         **kwargs,     ) -> "torch.Tenso...

[View in documentation](image_processing_chameleon_fast.py_docs.md)

### `Optional`

Occurrences: 2

Context: ...essor class for Chameleon."""  from typing import Optional  import numpy as np import PIL import torch from ...

[View in documentation](image_processing_chameleon_fast.py_docs.md)

### `SizeDict`

Occurrences: 3

Context: ...mage_utils import ImageInput, PILImageResampling, SizeDict from ...utils import auto_docstring, logging   lo...

[View in documentation](image_processing_chameleon_fast.py_docs.md)

### `auto_docstring`

Occurrences: 2

Context: ...PILImageResampling, SizeDict from ...utils import auto_docstring, logging   logger = logging.get_logger(__name__) ...

[View in documentation](image_processing_chameleon_fast.py_docs.md)

### `convert_to_rgb`

Occurrences: 1

Context: ...rmalize = True     do_convert_rgb = True      def convert_to_rgb(self, image: ImageInput) -> ImageInput:         "...

[View in documentation](image_processing_chameleon_fast.py_docs.md)

### `crop_size`

Occurrences: 1

Context: ...est_edge": 512}     default_to_square = False     crop_size = {"height": 512, "width": 512}     do_resize = T...

[View in documentation](image_processing_chameleon_fast.py_docs.md)

### `default_to_square`

Occurrences: 1

Context: ..., 1.0, 1.0]     size = {"shortest_edge": 512}     default_to_square = False     crop_size = {"height": 512, "width": ...

[View in documentation](image_processing_chameleon_fast.py_docs.md)

### `do_center_crop`

Occurrences: 1

Context: ...ght": 512, "width": 512}     do_resize = True     do_center_crop = True     do_rescale = True     rescale_factor =...

[View in documentation](image_processing_chameleon_fast.py_docs.md)

### `do_convert_rgb`

Occurrences: 1

Context: ...scale_factor = 0.0078     do_normalize = True     do_convert_rgb = True      def convert_to_rgb(self, image: Image...

[View in documentation](image_processing_chameleon_fast.py_docs.md)

### `do_normalize`

Occurrences: 1

Context: ...do_rescale = True     rescale_factor = 0.0078     do_normalize = True     do_convert_rgb = True      def convert...

[View in documentation](image_processing_chameleon_fast.py_docs.md)

### `do_rescale`

Occurrences: 1

Context: ...   do_resize = True     do_center_crop = True     do_rescale = True     rescale_factor = 0.0078     do_normali...

[View in documentation](image_processing_chameleon_fast.py_docs.md)

### `do_resize`

Occurrences: 1

Context: ...    crop_size = {"height": 512, "width": 512}     do_resize = True     do_center_crop = True     do_rescale =...

[View in documentation](image_processing_chameleon_fast.py_docs.md)

### `functional`

Occurrences: 1

Context: ...mport torch from torchvision.transforms.v2 import functional as F  from ...image_processing_utils_fast import ...

[View in documentation](image_processing_chameleon_fast.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...import auto_docstring, logging   logger = logging.get_logger(__name__)   @auto_docstring class ChameleonImageP...

[View in documentation](image_processing_chameleon_fast.py_docs.md)

### `image_mean`

Occurrences: 1

Context: ...t):     resample = PILImageResampling.LANCZOS     image_mean = [1.0, 1.0, 1.0]     image_std = [1.0, 1.0, 1.0]...

[View in documentation](image_processing_chameleon_fast.py_docs.md)

### `image_processing_utils_fast`

Occurrences: 1

Context: ...ion.transforms.v2 import functional as F  from ...image_processing_utils_fast import BaseImageProcessorFast from ...image_utils...

[View in documentation](image_processing_chameleon_fast.py_docs.md)

### `image_std`

Occurrences: 1

Context: ...ling.LANCZOS     image_mean = [1.0, 1.0, 1.0]     image_std = [1.0, 1.0, 1.0]     size = {"shortest_edge": 51...

[View in documentation](image_processing_chameleon_fast.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ..._utils_fast import BaseImageProcessorFast from ...image_utils import ImageInput, PILImageResampling, SizeDict f...

[View in documentation](image_processing_chameleon_fast.py_docs.md)

### `img_rgb`

Occurrences: 2

Context: ...        alpha = img_rgba[:, :, 3] / 255.0         img_rgb = (1 - alpha[:, :, np.newaxis]) * 255 + alpha[:, ...

[View in documentation](image_processing_chameleon_fast.py_docs.md)

### `img_rgba`

Occurrences: 4

Context: ....mode == "RGB":             return image          img_rgba = np.array(image.convert("RGBA"))          # If t...

[View in documentation](image_processing_chameleon_fast.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...hameleon."""  from typing import Optional  import numpy as np import PIL import torch from torchvision.tr...

[View in documentation](image_processing_chameleon_fast.py_docs.md)

### `rescale_factor`

Occurrences: 1

Context: ...  do_center_crop = True     do_rescale = True     rescale_factor = 0.0078     do_normalize = True     do_convert_r...

[View in documentation](image_processing_chameleon_fast.py_docs.md)

### `resize`

Occurrences: 3

Context: ...romarray(img_rgb.astype("uint8"), "RGB")      def resize(         self,         image: "torch.Tensor",    ...

[View in documentation](image_processing_chameleon_fast.py_docs.md)

### `shortest_edge`

Occurrences: 1

Context: ...1.0]     image_std = [1.0, 1.0, 1.0]     size = {"shortest_edge": 512}     default_to_square = False     crop_siz...

[View in documentation](image_processing_chameleon_fast.py_docs.md)

### `torch`

Occurrences: 6

Context: ...rt Optional  import numpy as np import PIL import torch from torchvision.transforms.v2 import functional ...

[View in documentation](image_processing_chameleon_fast.py_docs.md)

### `torchvision.transforms.v2`

Occurrences: 1

Context: ...  import numpy as np import PIL import torch from torchvision.transforms.v2 import functional as F  from ...image_processing_...

[View in documentation](image_processing_chameleon_fast.py_docs.md)

### `typing`

Occurrences: 1

Context: ...ast Image processor class for Chameleon."""  from typing import Optional  import numpy as np import PIL im...

[View in documentation](image_processing_chameleon_fast.py_docs.md)

### `warning_once`

Occurrences: 1

Context: ...= F.InterpolationMode.LANCZOS:             logger.warning_once(                 "You have used fast image proces...

[View in documentation](image_processing_chameleon_fast.py_docs.md)

