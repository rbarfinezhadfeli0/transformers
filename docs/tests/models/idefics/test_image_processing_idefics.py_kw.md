# Keywords: test_image_processing_idefics.py

**File**: `tests/models/idefics/test_image_processing_idefics.py`
**Keywords extracted**: 68

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2021 HuggingFace Inc. # # Licensed under the Apache License, Versi...

[View in documentation](test_image_processing_idefics.py_docs.md)

### `IdeficsImageProcessingTest`

Occurrences: 1

Context: ...         )   @require_torch @require_vision class IdeficsImageProcessingTest(ImageProcessingTestMixin, unittest.TestCase):    ...

[View in documentation](test_image_processing_idefics.py_docs.md)

### `IdeficsImageProcessingTester`

Occurrences: 2

Context: ...transformers import IdeficsImageProcessor   class IdeficsImageProcessingTester:     def __init__(         self,         parent, ...

[View in documentation](test_image_processing_idefics.py_docs.md)

### `IdeficsImageProcessor`

Occurrences: 3

Context: ...om PIL import Image      from transformers import IdeficsImageProcessor   class IdeficsImageProcessingTester:     def __i...

[View in documentation](test_image_processing_idefics.py_docs.md)

### `Image`

Occurrences: 5

Context: ...ms  if is_vision_available():     from PIL import Image      from transformers import IdeficsImageProcess...

[View in documentation](test_image_processing_idefics.py_docs.md)

### `ImageProcessingTestMixin`

Occurrences: 2

Context: ...able  from ...test_image_processing_common import ImageProcessingTestMixin, prepare_image_inputs   if is_torch_available(): ...

[View in documentation](test_image_processing_idefics.py_docs.md)

### `InterpolationMode`

Occurrences: 1

Context: ...image_size, image_size), interpolation=transforms.InterpolationMode.BICUBIC),                 transforms.ToTensor(), ...

[View in documentation](test_image_processing_idefics.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...ProcessingTest(ImageProcessingTestMixin, unittest.TestCase):     image_processing_class = IdeficsImageProces...

[View in documentation](test_image_processing_idefics.py_docs.md)

### `ToTensor`

Occurrences: 1

Context: ...polationMode.BICUBIC),                 transforms.ToTensor(),                 transforms.Normalize(mean=imag...

[View in documentation](test_image_processing_idefics.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...sor   class IdeficsImageProcessingTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_image_processing_idefics.py_docs.md)

### `alpha_composite`

Occurrences: 6

Context: ...           # for transparent images. The call to `alpha_composite` handles this case             if image.mode == "...

[View in documentation](test_image_processing_idefics.py_docs.md)

### `assert_close`

Occurrences: 1

Context: ...form, return_tensors="pt")          torch.testing.assert_close(pixel_values_transform_implied, pixel_values_tran...

[View in documentation](test_image_processing_idefics.py_docs.md)

### `batch_size`

Occurrences: 5

Context: ...f __init__(         self,         parent,         batch_size=7,         num_channels=3,         image_size=18,...

[View in documentation](test_image_processing_idefics.py_docs.md)

### `convert_to_rgb`

Occurrences: 2

Context: ...s="pt")          print(image_inputs)          def convert_to_rgb(image):             # `image.convert("RGB")` woul...

[View in documentation](test_image_processing_idefics.py_docs.md)

### `do_resize`

Occurrences: 1

Context: ...images to IdeficsImageProcessor,         assuming do_resize is set to True with a scalar size and size_diviso...

[View in documentation](test_image_processing_idefics.py_docs.md)

### `equal_resolution`

Occurrences: 4

Context: ...eight, width)      def prepare_image_inputs(self, equal_resolution=False, numpify=False, torchify=False):         re...

[View in documentation](test_image_processing_idefics.py_docs.md)

### `expected_height`

Occurrences: 5

Context: ...ww = int(newh + 0.5), int(neww + 0.5)             expected_height, expected_width = (                 newh // self....

[View in documentation](test_image_processing_idefics.py_docs.md)

### `expected_output_image_shape`

Occurrences: 1

Context: ...  return expected_height, expected_width      def expected_output_image_shape(self, images):         height, width = self.get_e...

[View in documentation](test_image_processing_idefics.py_docs.md)

### `expected_values`

Occurrences: 4

Context: ...divisor,             )          else:             expected_values = []             for image in image_inputs:      ...

[View in documentation](test_image_processing_idefics.py_docs.md)

### `expected_width`

Occurrences: 5

Context: ....5), int(neww + 0.5)             expected_height, expected_width = (                 newh // self.size_divisor * s...

[View in documentation](test_image_processing_idefics.py_docs.md)

### `from_dict`

Occurrences: 2

Context: ...    image_processor = self.image_processing_class.from_dict(self.image_processor_dict)         self.assertNot...

[View in documentation](test_image_processing_idefics.py_docs.md)

### `get_expected_values`

Occurrences: 3

Context: ..."image_size": self.image_size,         }      def get_expected_values(self, image_inputs, batched=False):         """  ...

[View in documentation](test_image_processing_idefics.py_docs.md)

### `image_inputs`

Occurrences: 7

Context: ...ize,         }      def get_expected_values(self, image_inputs, batched=False):         """         This functio...

[View in documentation](test_image_processing_idefics.py_docs.md)

### `image_mean`

Occurrences: 9

Context: ...   max_resolution=400,         size=None,         image_mean=[0.48145466, 0.4578275, 0.40821073],         imag...

[View in documentation](test_image_processing_idefics.py_docs.md)

### `image_processing`

Occurrences: 4

Context: ...ef test_image_processor_properties(self):         image_processing = self.image_processing_class(**self.image_proces...

[View in documentation](test_image_processing_idefics.py_docs.md)

### `image_processing_class`

Occurrences: 5

Context: ...ImageProcessingTestMixin, unittest.TestCase):     image_processing_class = IdeficsImageProcessor if is_vision_available() ...

[View in documentation](test_image_processing_idefics.py_docs.md)

### `image_processor`

Occurrences: 10

Context: ...ge_processor_from_dict_with_kwargs(self):         image_processor = self.image_processing_class.from_dict(self.imag...

[View in documentation](test_image_processing_idefics.py_docs.md)

### `image_processor_dict`

Occurrences: 5

Context: ...mageProcessingTester(self)      @property     def image_processor_dict(self):         return self.image_processor_tester...

[View in documentation](test_image_processing_idefics.py_docs.md)

### `image_processor_tester`

Occurrences: 3

Context: ...setUp(self):         super().setUp()         self.image_processor_tester = IdeficsImageProcessingTester(self)      @proper...

[View in documentation](test_image_processing_idefics.py_docs.md)

### `image_rgba`

Occurrences: 3

Context: ... "RGB":                 return image              image_rgba = image.convert("RGBA")             background = ...

[View in documentation](test_image_processing_idefics.py_docs.md)

### `image_size`

Occurrences: 14

Context: ...    batch_size=7,         num_channels=3,         image_size=18,         min_resolution=30,         max_resolu...

[View in documentation](test_image_processing_idefics.py_docs.md)

### `image_std`

Occurrences: 9

Context: ...mean=[0.48145466, 0.4578275, 0.40821073],         image_std=[0.26862954, 0.26130258, 0.27577711],     ):     ...

[View in documentation](test_image_processing_idefics.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...on, require_vision from transformers.utils import is_torch_available, is_torchvision_available, is_vision_available  f...

[View in documentation](test_image_processing_idefics.py_docs.md)

### `is_torchvision_available`

Occurrences: 2

Context: ...rom transformers.utils import is_torch_available, is_torchvision_available, is_vision_available  from ...test_image_processi...

[View in documentation](test_image_processing_idefics.py_docs.md)

### `is_vision_available`

Occurrences: 3

Context: ...ort is_torch_available, is_torchvision_available, is_vision_available  from ...test_image_processing_common import Imag...

[View in documentation](test_image_processing_idefics.py_docs.md)

### `max_resolution`

Occurrences: 5

Context: ...image_size=18,         min_resolution=30,         max_resolution=400,         size=None,         image_mean=[0.481...

[View in documentation](test_image_processing_idefics.py_docs.md)

### `max_size`

Occurrences: 3

Context: ...        newh, neww = scale * h, size              max_size = int((1333 / 800) * size)             if max(new...

[View in documentation](test_image_processing_idefics.py_docs.md)

### `min_resolution`

Occurrences: 5

Context: ...   num_channels=3,         image_size=18,         min_resolution=30,         max_resolution=400,         size=None...

[View in documentation](test_image_processing_idefics.py_docs.md)

### `num_channels`

Occurrences: 6

Context: ...lf,         parent,         batch_size=7,         num_channels=3,         image_size=18,         min_resolution=...

[View in documentation](test_image_processing_idefics.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...ions under the License.   import unittest  import numpy as np  from transformers.testing_utils import req...

[View in documentation](test_image_processing_idefics.py_docs.md)

### `pixel_values_transform_implied`

Occurrences: 2

Context: ... std=image_std),             ]         )          pixel_values_transform_implied = image_processor(image_inputs, transform=None, r...

[View in documentation](test_image_processing_idefics.py_docs.md)

### `pixel_values_transform_supplied`

Occurrences: 2

Context: ...uts, transform=None, return_tensors="pt")         pixel_values_transform_supplied = image_processor(image_inputs, transform=transfo...

[View in documentation](test_image_processing_idefics.py_docs.md)

### `prepare_image_inputs`

Occurrences: 4

Context: ...rocessing_common import ImageProcessingTestMixin, prepare_image_inputs   if is_torch_available():     import torch  if i...

[View in documentation](test_image_processing_idefics.py_docs.md)

### `prepare_image_processor_dict`

Occurrences: 2

Context: ..._mean         self.image_std = image_std      def prepare_image_processor_dict(self):         return {             "image_mean":...

[View in documentation](test_image_processing_idefics.py_docs.md)

### `require_torch`

Occurrences: 2

Context: ...mpy as np  from transformers.testing_utils import require_torch, require_torchvision, require_vision from transfo...

[View in documentation](test_image_processing_idefics.py_docs.md)

### `require_torchvision`

Occurrences: 2

Context: ... transformers.testing_utils import require_torch, require_torchvision, require_vision from transformers.utils import is...

[View in documentation](test_image_processing_idefics.py_docs.md)

### `require_vision`

Occurrences: 2

Context: ..._utils import require_torch, require_torchvision, require_vision from transformers.utils import is_torch_available...

[View in documentation](test_image_processing_idefics.py_docs.md)

### `return_tensors`

Occurrences: 3

Context: ...age_processing_class(**self.image_processor_dict, return_tensors="pt")          print(image_inputs)          def c...

[View in documentation](test_image_processing_idefics.py_docs.md)

### `setUp`

Occurrences: 2

Context: ...essor if is_vision_available() else None      def setUp(self):         super().setUp()         self.image...

[View in documentation](test_image_processing_idefics.py_docs.md)

### `shortest_edge`

Occurrences: 1

Context: ...):         size = size if size is not None else {"shortest_edge": 30}         self.parent = parent         self.b...

[View in documentation](test_image_processing_idefics.py_docs.md)

### `size_divisor`

Occurrences: 5

Context: ...g do_resize is set to True with a scalar size and size_divisor.         """         if not batched:             ...

[View in documentation](test_image_processing_idefics.py_docs.md)

### `test_call_numpy`

Occurrences: 1

Context: ...   @unittest.skip(reason="not supported")     def test_call_numpy(self):         pass      @unittest.skip(reason="n...

[View in documentation](test_image_processing_idefics.py_docs.md)

### `test_call_numpy_4_channels`

Occurrences: 1

Context: ...   @unittest.skip(reason="not supported")     def test_call_numpy_4_channels(self):         pass      @unittest.skip(reason="n...

[View in documentation](test_image_processing_idefics.py_docs.md)

### `test_call_pil`

Occurrences: 1

Context: ...   @unittest.skip(reason="not supported")     def test_call_pil(self):         pass      @unittest.skip(reason="n...

[View in documentation](test_image_processing_idefics.py_docs.md)

### `test_call_pytorch`

Occurrences: 1

Context: ...   @unittest.skip(reason="not supported")     def test_call_pytorch(self):         pass ...

[View in documentation](test_image_processing_idefics.py_docs.md)

### `test_image_processing_common`

Occurrences: 1

Context: ...rchvision_available, is_vision_available  from ...test_image_processing_common import ImageProcessingTestMixin, prepare_image_in...

[View in documentation](test_image_processing_idefics.py_docs.md)

### `test_image_processor_from_dict_with_kwargs`

Occurrences: 1

Context: ...hasattr(image_processing, "image_size"))      def test_image_processor_from_dict_with_kwargs(self):         image_processor = self.image_proce...

[View in documentation](test_image_processing_idefics.py_docs.md)

### `test_image_processor_properties`

Occurrences: 1

Context: ...or_tester.prepare_image_processor_dict()      def test_image_processor_properties(self):         image_processing = self.image_proc...

[View in documentation](test_image_processing_idefics.py_docs.md)

### `test_torchvision_numpy_transforms_equivalency`

Occurrences: 1

Context: ...image_size, 42)      @require_torchvision     def test_torchvision_numpy_transforms_equivalency(self):         # as we had to reimplement the tor...

[View in documentation](test_image_processing_idefics.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...t unittest  import numpy as np  from transformers.testing_utils import require_torch, require_torchvision, requir...

[View in documentation](test_image_processing_idefics.py_docs.md)

### `torch`

Occurrences: 2

Context: ...mage_inputs   if is_torch_available():     import torch  if is_torchvision_available():     from torchvis...

[View in documentation](test_image_processing_idefics.py_docs.md)

### `torchvision`

Occurrences: 2

Context: ...rt torch  if is_torchvision_available():     from torchvision import transforms  if is_vision_available():     ...

[View in documentation](test_image_processing_idefics.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...ense.   import unittest  import numpy as np  from transformers.testing_utils import require_torch, require_torch...

[View in documentation](test_image_processing_idefics.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...ense.   import unittest  import numpy as np  from transformers.testing_utils import require_torch, require_torchvision, requir...

[View in documentation](test_image_processing_idefics.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...e_torch, require_torchvision, require_vision from transformers.utils import is_torch_available, is_torchvision_availab...

[View in documentation](test_image_processing_idefics.py_docs.md)

### `transforms`

Occurrences: 7

Context: ...chvision_available():     from torchvision import transforms  if is_vision_available():     from PIL import Im...

[View in documentation](test_image_processing_idefics.py_docs.md)

### `unittest`

Occurrences: 6

Context: ...ons and # limitations under the License.   import unittest  import numpy as np  from transformers.testing_ut...

[View in documentation](test_image_processing_idefics.py_docs.md)

