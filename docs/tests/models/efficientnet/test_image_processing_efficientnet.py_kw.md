# Keywords: test_image_processing_efficientnet.py

**File**: `tests/models/efficientnet/test_image_processing_efficientnet.py`
**Keywords extracted**: 61

---

## Keyword Index

### `EfficientNet`

Occurrences: 1

Context: ...dth": 42})      def test_rescale(self):         # EfficientNet optionally rescales between -1 and 1 instead of t...

[View in documentation](test_image_processing_efficientnet.py_docs.md)

### `EfficientNetImageProcessor`

Occurrences: 2

Context: ..._vision_available():     from transformers import EfficientNetImageProcessor      if is_torchvision_available():         from ...

[View in documentation](test_image_processing_efficientnet.py_docs.md)

### `EfficientNetImageProcessorFast`

Occurrences: 3

Context: ...ion_available():         from transformers import EfficientNetImageProcessorFast   class EfficientNetImageProcessorTester:     def...

[View in documentation](test_image_processing_efficientnet.py_docs.md)

### `EfficientNetImageProcessorTest`

Occurrences: 1

Context: ...         )   @require_torch @require_vision class EfficientNetImageProcessorTest(ImageProcessingTestMixin, unittest.TestCase):    ...

[View in documentation](test_image_processing_efficientnet.py_docs.md)

### `EfficientNetImageProcessorTester`

Occurrences: 2

Context: ...ers import EfficientNetImageProcessorFast   class EfficientNetImageProcessorTester:     def __init__(         self,         parent, ...

[View in documentation](test_image_processing_efficientnet.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2023 HuggingFace Inc. # # Licensed under the Apache License, Versi...

[View in documentation](test_image_processing_efficientnet.py_docs.md)

### `ImageProcessingTestMixin`

Occurrences: 2

Context: ...e, )  from ...test_image_processing_common import ImageProcessingTestMixin, prepare_image_inputs   if is_torch_available(): ...

[View in documentation](test_image_processing_efficientnet.py_docs.md)

### `PILImageResampling`

Occurrences: 2

Context: ...numpy as np  from transformers.image_utils import PILImageResampling from transformers.testing_utils import require_to...

[View in documentation](test_image_processing_efficientnet.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...eProcessorTest(ImageProcessingTestMixin, unittest.TestCase):     image_processing_class = EfficientNetImageP...

[View in documentation](test_image_processing_efficientnet.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...  class EfficientNetImageProcessorTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_image_processing_efficientnet.py_docs.md)

### `batch_size`

Occurrences: 5

Context: ...f __init__(         self,         parent,         batch_size=13,         num_channels=3,         image_size=18...

[View in documentation](test_image_processing_efficientnet.py_docs.md)

### `do_normalize`

Occurrences: 6

Context: ...       do_resize=True,         size=None,         do_normalize=True,         image_mean=[0.5, 0.5, 0.5],        ...

[View in documentation](test_image_processing_efficientnet.py_docs.md)

### `do_rescale`

Occurrences: 1

Context: ... 0.5],         image_std=[0.5, 0.5, 0.5],         do_rescale=True,         rescale_offset=True,         rescal...

[View in documentation](test_image_processing_efficientnet.py_docs.md)

### `do_resize`

Occurrences: 6

Context: ...esolution=30,         max_resolution=400,         do_resize=True,         size=None,         do_normalize=Tru...

[View in documentation](test_image_processing_efficientnet.py_docs.md)

### `equal_resolution`

Occurrences: 3

Context: ...size["width"]      def prepare_image_inputs(self, equal_resolution=False, numpify=False, torchify=False):         re...

[View in documentation](test_image_processing_efficientnet.py_docs.md)

### `expected_image`

Occurrences: 16

Context: ...ge, scale=1 / 127.5, offset=True)                 expected_image = (image * (1 / 127.5)) - 1                 self....

[View in documentation](test_image_processing_efficientnet.py_docs.md)

### `expected_output_image_shape`

Occurrences: 1

Context: ...    "resample": self.resample,         }      def expected_output_image_shape(self, images):         return self.num_channels, ...

[View in documentation](test_image_processing_efficientnet.py_docs.md)

### `fast_image_processing_class`

Occurrences: 3

Context: ...eProcessor if is_vision_available() else None     fast_image_processing_class = EfficientNetImageProcessorFast if is_torchvisio...

[View in documentation](test_image_processing_efficientnet.py_docs.md)

### `from_dict`

Occurrences: 2

Context: ...         image_processor = image_processing_class.from_dict(self.image_processor_dict)             self.asser...

[View in documentation](test_image_processing_efficientnet.py_docs.md)

### `from_numpy`

Occurrences: 1

Context: ...ImageProcessorFast:                 image = torch.from_numpy(image)                  # Scale between [-1, 1] w...

[View in documentation](test_image_processing_efficientnet.py_docs.md)

### `image_mean`

Occurrences: 6

Context: ...    size=None,         do_normalize=True,         image_mean=[0.5, 0.5, 0.5],         image_std=[0.5, 0.5, 0.5...

[View in documentation](test_image_processing_efficientnet.py_docs.md)

### `image_processing`

Occurrences: 6

Context: ...g_class in self.image_processor_list:             image_processing = image_processing_class(**self.image_processor_d...

[View in documentation](test_image_processing_efficientnet.py_docs.md)

### `image_processing_class`

Occurrences: 10

Context: ...ImageProcessingTestMixin, unittest.TestCase):     image_processing_class = EfficientNetImageProcessor if is_vision_availab...

[View in documentation](test_image_processing_efficientnet.py_docs.md)

### `image_processor`

Occurrences: 9

Context: ...g_class in self.image_processor_list:             image_processor = image_processing_class.from_dict(self.image_pro...

[View in documentation](test_image_processing_efficientnet.py_docs.md)

### `image_processor_dict`

Occurrences: 6

Context: ...ImageProcessorTester(self)      @property     def image_processor_dict(self):         return self.image_processor_tester...

[View in documentation](test_image_processing_efficientnet.py_docs.md)

### `image_processor_fast`

Occurrences: 3

Context: ...5)         image_std_1 = (0.5, 0.5, 0.5)          image_processor_fast = self.fast_image_processing_class(**self.image_p...

[View in documentation](test_image_processing_efficientnet.py_docs.md)

### `image_processor_list`

Occurrences: 3

Context: ...self):         for image_processing_class in self.image_processor_list:             image_processing = image_processing_...

[View in documentation](test_image_processing_efficientnet.py_docs.md)

### `image_processor_tester`

Occurrences: 2

Context: ...setUp(self):         super().setUp()         self.image_processor_tester = EfficientNetImageProcessorTester(self)      @pr...

[View in documentation](test_image_processing_efficientnet.py_docs.md)

### `image_size`

Occurrences: 3

Context: ...   batch_size=13,         num_channels=3,         image_size=18,         min_resolution=30,         max_resolu...

[View in documentation](test_image_processing_efficientnet.py_docs.md)

### `image_std`

Occurrences: 6

Context: ...True,         image_mean=[0.5, 0.5, 0.5],         image_std=[0.5, 0.5, 0.5],         do_rescale=True,        ...

[View in documentation](test_image_processing_efficientnet.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...t unittest  import numpy as np  from transformers.image_utils import PILImageResampling from transformers.testi...

[View in documentation](test_image_processing_efficientnet.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...quire_vision from transformers.utils import (     is_torch_available,     is_torchvision_available,     is_vision_avai...

[View in documentation](test_image_processing_efficientnet.py_docs.md)

### `is_torchvision_available`

Occurrences: 3

Context: ...ormers.utils import (     is_torch_available,     is_torchvision_available,     is_vision_available, )  from ...test_image_p...

[View in documentation](test_image_processing_efficientnet.py_docs.md)

### `is_vision_available`

Occurrences: 3

Context: ...orch_available,     is_torchvision_available,     is_vision_available, )  from ...test_image_processing_common import I...

[View in documentation](test_image_processing_efficientnet.py_docs.md)

### `max_resolution`

Occurrences: 5

Context: ...image_size=18,         min_resolution=30,         max_resolution=400,         do_resize=True,         size=None,  ...

[View in documentation](test_image_processing_efficientnet.py_docs.md)

### `min_resolution`

Occurrences: 5

Context: ...   num_channels=3,         image_size=18,         min_resolution=30,         max_resolution=400,         do_resize...

[View in documentation](test_image_processing_efficientnet.py_docs.md)

### `num_channels`

Occurrences: 6

Context: ...f,         parent,         batch_size=13,         num_channels=3,         image_size=18,         min_resolution=...

[View in documentation](test_image_processing_efficientnet.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...ions under the License.   import unittest  import numpy as np  from transformers.image_utils import PILIm...

[View in documentation](test_image_processing_efficientnet.py_docs.md)

### `prepare_image_inputs`

Occurrences: 3

Context: ...rocessing_common import ImageProcessingTestMixin, prepare_image_inputs   if is_torch_available():     import torch  if i...

[View in documentation](test_image_processing_efficientnet.py_docs.md)

### `prepare_image_processor_dict`

Occurrences: 2

Context: ...age_std         self.resample = resample      def prepare_image_processor_dict(self):         return {             "image_mean":...

[View in documentation](test_image_processing_efficientnet.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ...Resampling from transformers.testing_utils import require_torch, require_vision from transformers.utils import ( ...

[View in documentation](test_image_processing_efficientnet.py_docs.md)

### `require_vision`

Occurrences: 3

Context: ... transformers.testing_utils import require_torch, require_vision from transformers.utils import (     is_torch_ava...

[View in documentation](test_image_processing_efficientnet.py_docs.md)

### `rescale_and_normalize`

Occurrences: 2

Context: ...       rescaled_normalized = image_processor_fast.rescale_and_normalize(             image, True, 1 / 127.5, True, image_...

[View in documentation](test_image_processing_efficientnet.py_docs.md)

### `rescale_factor`

Occurrences: 5

Context: ...escale=True,         rescale_offset=True,         rescale_factor=1 / 127.5,         resample=PILImageResampling.BI...

[View in documentation](test_image_processing_efficientnet.py_docs.md)

### `rescale_offset`

Occurrences: 5

Context: ...[0.5, 0.5, 0.5],         do_rescale=True,         rescale_offset=True,         rescale_factor=1 / 127.5,         r...

[View in documentation](test_image_processing_efficientnet.py_docs.md)

### `rescaled_image`

Occurrences: 8

Context: ...r 1/127.5 and rescale_offset=True                 rescaled_image = image_processor.rescale(image, scale=1 / 127.5,...

[View in documentation](test_image_processing_efficientnet.py_docs.md)

### `rescaled_normalized`

Occurrences: 4

Context: ...5 and rescale_offset=True. Then normalize         rescaled_normalized = image_processor_fast.rescale_and_normalize(    ...

[View in documentation](test_image_processing_efficientnet.py_docs.md)

### `setUp`

Occurrences: 2

Context: ... if is_torchvision_available() else None      def setUp(self):         super().setUp()         self.image...

[View in documentation](test_image_processing_efficientnet.py_docs.md)

### `test_image_processing_common`

Occurrences: 1

Context: ...on_available,     is_vision_available, )  from ...test_image_processing_common import ImageProcessingTestMixin, prepare_image_in...

[View in documentation](test_image_processing_efficientnet.py_docs.md)

### `test_image_processor_from_dict_with_kwargs`

Occurrences: 1

Context: ...tTrue(hasattr(image_processing, "size"))      def test_image_processor_from_dict_with_kwargs(self):         for image_processing_class in self...

[View in documentation](test_image_processing_efficientnet.py_docs.md)

### `test_image_processor_properties`

Occurrences: 1

Context: ...or_tester.prepare_image_processor_dict()      def test_image_processor_properties(self):         for image_processing_class in self...

[View in documentation](test_image_processing_efficientnet.py_docs.md)

### `test_rescale`

Occurrences: 1

Context: ...essor.size, {"height": 42, "width": 42})      def test_rescale(self):         # EfficientNet optionally rescales...

[View in documentation](test_image_processing_efficientnet.py_docs.md)

### `test_rescale_normalize`

Occurrences: 1

Context: ...)      @require_vision     @require_torch     def test_rescale_normalize(self):         if self.image_processing_class is ...

[View in documentation](test_image_processing_efficientnet.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...utils import PILImageResampling from transformers.testing_utils import require_torch, require_vision from transfo...

[View in documentation](test_image_processing_efficientnet.py_docs.md)

### `torch`

Occurrences: 12

Context: ...mage_inputs   if is_torch_available():     import torch  if is_vision_available():     from transformers ...

[View in documentation](test_image_processing_efficientnet.py_docs.md)

### `transformers`

Occurrences: 5

Context: ...ense.   import unittest  import numpy as np  from transformers.image_utils import PILImageResampling from transf...

[View in documentation](test_image_processing_efficientnet.py_docs.md)

### `transformers.image_utils`

Occurrences: 1

Context: ...ense.   import unittest  import numpy as np  from transformers.image_utils import PILImageResampling from transformers.testi...

[View in documentation](test_image_processing_efficientnet.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...ormers.image_utils import PILImageResampling from transformers.testing_utils import require_torch, require_vision from transfo...

[View in documentation](test_image_processing_efficientnet.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...g_utils import require_torch, require_vision from transformers.utils import (     is_torch_available,     is_torchvisi...

[View in documentation](test_image_processing_efficientnet.py_docs.md)

### `unittest`

Occurrences: 2

Context: ...ons and # limitations under the License.   import unittest  import numpy as np  from transformers.image_util...

[View in documentation](test_image_processing_efficientnet.py_docs.md)

