# Keywords: test_image_processing_llava.py

**File**: `tests/models/llava/test_image_processing_llava.py`
**Keywords extracted**: 72

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 HuggingFace Inc. # # Licensed under the Apache License, Versi...

[View in documentation](test_image_processing_llava.py_docs.md)

### `Image`

Occurrences: 10

Context: ...s   if is_vision_available():     from PIL import Image      from transformers import LlavaImageProcessor...

[View in documentation](test_image_processing_llava.py_docs.md)

### `ImageProcessingTestMixin`

Occurrences: 2

Context: ...able  from ...test_image_processing_common import ImageProcessingTestMixin, prepare_image_inputs   if is_vision_available():...

[View in documentation](test_image_processing_llava.py_docs.md)

### `LlavaImageProcessingTest`

Occurrences: 1

Context: ...ip.CLIPImageProcessingTest with CLIP->Llava class LlavaImageProcessingTest(ImageProcessingTestMixin, unittest.TestCase):    ...

[View in documentation](test_image_processing_llava.py_docs.md)

### `LlavaImageProcessingTester`

Occurrences: 2

Context: ...ansformers import LlavaImageProcessorFast   class LlavaImageProcessingTester:     def __init__(         self,         parent, ...

[View in documentation](test_image_processing_llava.py_docs.md)

### `LlavaImageProcessor`

Occurrences: 2

Context: ...om PIL import Image      from transformers import LlavaImageProcessor      if is_torchvision_available():         from ...

[View in documentation](test_image_processing_llava.py_docs.md)

### `LlavaImageProcessorFast`

Occurrences: 2

Context: ...functional as F          from transformers import LlavaImageProcessorFast   class LlavaImageProcessingTester:     def __ini...

[View in documentation](test_image_processing_llava.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...ProcessingTest(ImageProcessingTestMixin, unittest.TestCase):     image_processing_class = LlavaImageProcesso...

[View in documentation](test_image_processing_llava.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...channel length             with self.assertRaises(ValueError):                 padded_image = image_processor....

[View in documentation](test_image_processing_llava.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...rFast   class LlavaImageProcessingTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_image_processing_llava.py_docs.md)

### `assert_allclose`

Occurrences: 5

Context: ...d_image_original)                      np.testing.assert_allclose(padded_image, padded_image_original)             ...

[View in documentation](test_image_processing_llava.py_docs.md)

### `background_color`

Occurrences: 19

Context: ..._square_original(             image: Image.Image, background_color: int | tuple[int, int, int] = 0         ) -> Imag...

[View in documentation](test_image_processing_llava.py_docs.md)

### `batch_size`

Occurrences: 5

Context: ...f __init__(         self,         parent,         batch_size=7,         num_channels=3,         image_size=18,...

[View in documentation](test_image_processing_llava.py_docs.md)

### `center_crop`

Occurrences: 1

Context: ...       self.assertTrue(hasattr(image_processing, "center_crop"))             self.assertTrue(hasattr(image_proc...

[View in documentation](test_image_processing_llava.py_docs.md)

### `channels_first`

Occurrences: 1

Context: ...     image.transpose(2, 0, 1), input_data_format="channels_first"                     )                     padded...

[View in documentation](test_image_processing_llava.py_docs.md)

### `crop_size`

Occurrences: 13

Context: ...  size=None,         do_center_crop=True,         crop_size=None,         do_normalize=True,         image_me...

[View in documentation](test_image_processing_llava.py_docs.md)

### `do_center_crop`

Occurrences: 6

Context: ...       do_resize=True,         size=None,         do_center_crop=True,         crop_size=None,         do_normaliz...

[View in documentation](test_image_processing_llava.py_docs.md)

### `do_convert_rgb`

Occurrences: 6

Context: ...std=[0.26862954, 0.26130258, 0.27577711],         do_convert_rgb=True,     ):         super().__init__()         s...

[View in documentation](test_image_processing_llava.py_docs.md)

### `do_normalize`

Occurrences: 6

Context: ...center_crop=True,         crop_size=None,         do_normalize=True,         image_mean=[0.48145466, 0.4578275, ...

[View in documentation](test_image_processing_llava.py_docs.md)

### `do_pad`

Occurrences: 6

Context: ...esolution=30,         max_resolution=400,         do_pad=True,         do_resize=True,         size=None, ...

[View in documentation](test_image_processing_llava.py_docs.md)

### `do_resize`

Occurrences: 6

Context: ... max_resolution=400,         do_pad=True,         do_resize=True,         size=None,         do_center_crop=T...

[View in documentation](test_image_processing_llava.py_docs.md)

### `equal_resolution`

Occurrences: 4

Context: ...e_image_inputs     def prepare_image_inputs(self, equal_resolution=False, numpify=False, torchify=False):         re...

[View in documentation](test_image_processing_llava.py_docs.md)

### `expected_output_image_shape`

Occurrences: 2

Context: ...t_image_processing_clip.CLIPImageProcessingTester.expected_output_image_shape     def expected_output_image_shape(self, images)...

[View in documentation](test_image_processing_llava.py_docs.md)

### `fast_image_processing_class`

Occurrences: 1

Context: ...eProcessor if is_vision_available() else None     fast_image_processing_class = LlavaImageProcessorFast if is_torchvision_avail...

[View in documentation](test_image_processing_llava.py_docs.md)

### `from_dict`

Occurrences: 3

Context: ...         image_processor = image_processing_class.from_dict(self.image_processor_dict)             self.asser...

[View in documentation](test_image_processing_llava.py_docs.md)

### `functional`

Occurrences: 1

Context: ...ble():         from torchvision.transforms import functional as F          from transformers import LlavaImage...

[View in documentation](test_image_processing_llava.py_docs.md)

### `image_inputs`

Occurrences: 6

Context: ... i == 0             torchify = i == 1             image_inputs = self.image_processor_tester.prepare_image_input...

[View in documentation](test_image_processing_llava.py_docs.md)

### `image_mean`

Occurrences: 6

Context: ...rop_size=None,         do_normalize=True,         image_mean=[0.48145466, 0.4578275, 0.40821073],         imag...

[View in documentation](test_image_processing_llava.py_docs.md)

### `image_processing`

Occurrences: 10

Context: ...g_class in self.image_processor_list:             image_processing = image_processing_class(**self.image_processor_d...

[View in documentation](test_image_processing_llava.py_docs.md)

### `image_processing_class`

Occurrences: 8

Context: ...ImageProcessingTestMixin, unittest.TestCase):     image_processing_class = LlavaImageProcessor if is_vision_available() el...

[View in documentation](test_image_processing_llava.py_docs.md)

### `image_processor`

Occurrences: 13

Context: ...g_class in self.image_processor_list:             image_processor = image_processing_class.from_dict(self.image_pro...

[View in documentation](test_image_processing_llava.py_docs.md)

### `image_processor_dict`

Occurrences: 5

Context: ...mageProcessingTester(self)      @property     def image_processor_dict(self):         return self.image_processor_tester...

[View in documentation](test_image_processing_llava.py_docs.md)

### `image_processor_list`

Occurrences: 3

Context: ...self):         for image_processing_class in self.image_processor_list:             image_processing = image_processing_...

[View in documentation](test_image_processing_llava.py_docs.md)

### `image_processor_tester`

Occurrences: 3

Context: ...setUp(self):         super().setUp()         self.image_processor_tester = LlavaImageProcessingTester(self)      @property...

[View in documentation](test_image_processing_llava.py_docs.md)

### `image_size`

Occurrences: 3

Context: ...    batch_size=7,         num_channels=3,         image_size=18,         min_resolution=30,         max_resolu...

[View in documentation](test_image_processing_llava.py_docs.md)

### `image_std`

Occurrences: 6

Context: ...mean=[0.48145466, 0.4578275, 0.40821073],         image_std=[0.26862954, 0.26130258, 0.27577711],         do_...

[View in documentation](test_image_processing_llava.py_docs.md)

### `input_data_format`

Occurrences: 1

Context: ...                        image.transpose(2, 0, 1), input_data_format="channels_first"                     )           ...

[View in documentation](test_image_processing_llava.py_docs.md)

### `is_torchvision_available`

Occurrences: 3

Context: ...ch, require_vision from transformers.utils import is_torchvision_available, is_vision_available  from ...test_image_processi...

[View in documentation](test_image_processing_llava.py_docs.md)

### `is_vision_available`

Occurrences: 3

Context: ...ansformers.utils import is_torchvision_available, is_vision_available  from ...test_image_processing_common import Imag...

[View in documentation](test_image_processing_llava.py_docs.md)

### `max_resolution`

Occurrences: 5

Context: ...image_size=18,         min_resolution=30,         max_resolution=400,         do_pad=True,         do_resize=True,...

[View in documentation](test_image_processing_llava.py_docs.md)

### `min_resolution`

Occurrences: 5

Context: ...   num_channels=3,         image_size=18,         min_resolution=30,         max_resolution=400,         do_pad=Tr...

[View in documentation](test_image_processing_llava.py_docs.md)

### `mm_utils`

Occurrences: 1

Context: ...ob/c121f0432da27facab705978f83c4ada465e46fd/llava/mm_utils.py#L152         def pad_to_square_original(      ...

[View in documentation](test_image_processing_llava.py_docs.md)

### `num_channels`

Occurrences: 6

Context: ...lf,         parent,         batch_size=7,         num_channels=3,         image_size=18,         min_resolution=...

[View in documentation](test_image_processing_llava.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...ions under the License.   import unittest  import numpy as np  from transformers.testing_utils import req...

[View in documentation](test_image_processing_llava.py_docs.md)

### `original`

Occurrences: 1

Context: ...kground colors.         """          # taken from original implementation: https://github.com/haotian-liu/LL...

[View in documentation](test_image_processing_llava.py_docs.md)

### `pad_to_square`

Occurrences: 6

Context: ...s:                 padded_image = image_processor.pad_to_square(image)                 if i == 0:                ...

[View in documentation](test_image_processing_llava.py_docs.md)

### `pad_to_square_original`

Occurrences: 7

Context: ...3c4ada465e46fd/llava/mm_utils.py#L152         def pad_to_square_original(             image: Image.Image, background_color...

[View in documentation](test_image_processing_llava.py_docs.md)

### `padded_image`

Occurrences: 19

Context: ...       for image in image_inputs:                 padded_image = image_processor.pad_to_square(image)           ...

[View in documentation](test_image_processing_llava.py_docs.md)

### `padded_image_original`

Occurrences: 17

Context: ...e)                 if i == 0:                     padded_image_original = pad_to_square_original(Image.fromarray(image)) ...

[View in documentation](test_image_processing_llava.py_docs.md)

### `prepare_image_inputs`

Occurrences: 5

Context: ...rocessing_common import ImageProcessingTestMixin, prepare_image_inputs   if is_vision_available():     from PIL import I...

[View in documentation](test_image_processing_llava.py_docs.md)

### `prepare_image_processor_dict`

Occurrences: 2

Context: ...    self.do_convert_rgb = do_convert_rgb      def prepare_image_processor_dict(self):         return {             "do_pad": sel...

[View in documentation](test_image_processing_llava.py_docs.md)

### `require_torch`

Occurrences: 2

Context: ...mpy as np  from transformers.testing_utils import require_torch, require_vision from transformers.utils import is...

[View in documentation](test_image_processing_llava.py_docs.md)

### `require_vision`

Occurrences: 2

Context: ... transformers.testing_utils import require_torch, require_vision from transformers.utils import is_torchvision_ava...

[View in documentation](test_image_processing_llava.py_docs.md)

### `setUp`

Occurrences: 2

Context: ... if is_torchvision_available() else None      def setUp(self):         super().setUp()         self.image...

[View in documentation](test_image_processing_llava.py_docs.md)

### `shortest_edge`

Occurrences: 3

Context: ...()         size = size if size is not None else {"shortest_edge": 20}         crop_size = crop_size if crop_size ...

[View in documentation](test_image_processing_llava.py_docs.md)

### `test_call_numpy_4_channels`

Occurrences: 1

Context: ... 4 channel images yet")     # Ignore copy     def test_call_numpy_4_channels(self):         pass ...

[View in documentation](test_image_processing_llava.py_docs.md)

### `test_image_processing_clip`

Occurrences: 3

Context: ...b,         }      # Copied from tests.models.clip.test_image_processing_clip.CLIPImageProcessingTester.expected_output_image_s...

[View in documentation](test_image_processing_llava.py_docs.md)

### `test_image_processing_common`

Occurrences: 1

Context: ...rchvision_available, is_vision_available  from ...test_image_processing_common import ImageProcessingTestMixin, prepare_image_in...

[View in documentation](test_image_processing_llava.py_docs.md)

### `test_image_processor_from_dict_with_kwargs`

Occurrences: 1

Context: ...ttr(image_processing, "do_convert_rgb"))      def test_image_processor_from_dict_with_kwargs(self):         for image_processing_class in self...

[View in documentation](test_image_processing_llava.py_docs.md)

### `test_image_processor_properties`

Occurrences: 1

Context: ...image_processor_dict()      # Ignore copy     def test_image_processor_properties(self):         for image_processing_class in self...

[View in documentation](test_image_processing_llava.py_docs.md)

### `test_padding`

Occurrences: 1

Context: ...ht": 84, "width": 84})      # Ignore copy     def test_padding(self):         """         LLaVA needs to pad ima...

[View in documentation](test_image_processing_llava.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...t unittest  import numpy as np  from transformers.testing_utils import require_torch, require_vision from transfo...

[View in documentation](test_image_processing_llava.py_docs.md)

### `tests.models.clip.test_image_processing_clip.CLIPImageProcessingTest`

Occurrences: 1

Context: ... )   @require_torch @require_vision # Copied from tests.models.clip.test_image_processing_clip.CLIPImageProcessingTest with CLIP->Llava class LlavaImageProcessingTest(I...

[View in documentation](test_image_processing_llava.py_docs.md)

### `tests.models.clip.test_image_processing_clip.CLIPImageProcessingTester.expected_output_image_shape`

Occurrences: 1

Context: ...self.do_convert_rgb,         }      # Copied from tests.models.clip.test_image_processing_clip.CLIPImageProcessingTester.expected_output_image_shape     def expected_output_image_shape(self, images)...

[View in documentation](test_image_processing_llava.py_docs.md)

### `tests.models.clip.test_image_processing_clip.CLIPImageProcessingTester.prepare_image_inputs`

Occurrences: 1

Context: ...ght"], self.crop_size["width"]      # Copied from tests.models.clip.test_image_processing_clip.CLIPImageProcessingTester.prepare_image_inputs     def prepare_image_inputs(self, equal_resoluti...

[View in documentation](test_image_processing_llava.py_docs.md)

### `to_pil_image`

Occurrences: 3

Context: ... padded_image_original = pad_to_square_original(F.to_pil_image(image))                     padded_image = padded...

[View in documentation](test_image_processing_llava.py_docs.md)

### `torchvision.transforms`

Occurrences: 1

Context: ...      if is_torchvision_available():         from torchvision.transforms import functional as F          from transformers...

[View in documentation](test_image_processing_llava.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...ense.   import unittest  import numpy as np  from transformers.testing_utils import require_torch, require_visio...

[View in documentation](test_image_processing_llava.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...ense.   import unittest  import numpy as np  from transformers.testing_utils import require_torch, require_vision from transfo...

[View in documentation](test_image_processing_llava.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...g_utils import require_torch, require_vision from transformers.utils import is_torchvision_available, is_vision_availa...

[View in documentation](test_image_processing_llava.py_docs.md)

### `unittest`

Occurrences: 3

Context: ...ons and # limitations under the License.   import unittest  import numpy as np  from transformers.testing_ut...

[View in documentation](test_image_processing_llava.py_docs.md)

