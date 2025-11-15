# Keywords: test_image_processing_sam2.py

**File**: `tests/models/sam2/test_image_processing_sam2.py`
**Keywords extracted**: 64

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2025 HuggingFace Inc. # # Licensed under the Apache License, Versi...

[View in documentation](test_image_processing_sam2.py_docs.md)

### `ImageProcessingTestMixin`

Occurrences: 2

Context: ...able  from ...test_image_processing_common import ImageProcessingTestMixin, prepare_image_inputs   if is_torch_available(): ...

[View in documentation](test_image_processing_sam2.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...image_processor_dict)             # create random PyTorch tensors             image_inputs = self.image_pro...

[View in documentation](test_image_processing_sam2.py_docs.md)

### `Sam2ImageProcessingTester`

Occurrences: 2

Context: ...ransformers import Sam2ImageProcessorFast   class Sam2ImageProcessingTester:     def __init__(         self,         parent, ...

[View in documentation](test_image_processing_sam2.py_docs.md)

### `Sam2ImageProcessorFast`

Occurrences: 2

Context: ...hvision_available():     from transformers import Sam2ImageProcessorFast   class Sam2ImageProcessingTester:     def __init...

[View in documentation](test_image_processing_sam2.py_docs.md)

### `SamImageProcessingTest`

Occurrences: 1

Context: ...map"][:2])   @require_torch @require_vision class SamImageProcessingTest(ImageProcessingTestMixin, unittest.TestCase):    ...

[View in documentation](test_image_processing_sam2.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...ProcessingTest(ImageProcessingTestMixin, unittest.TestCase):     fast_image_processing_class = Sam2ImageProc...

[View in documentation](test_image_processing_sam2.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...orFast   class Sam2ImageProcessingTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_image_processing_sam2.py_docs.md)

### `batch_size`

Occurrences: 7

Context: ...f __init__(         self,         parent,         batch_size=7,         num_channels=3,         image_size=18,...

[View in documentation](test_image_processing_sam2.py_docs.md)

### `datasets`

Occurrences: 1

Context: ...ations under the License.   import unittest  from datasets import load_dataset  from transformers.file_utils...

[View in documentation](test_image_processing_sam2.py_docs.md)

### `do_normalize`

Occurrences: 6

Context: ...       do_resize=True,         size=None,         do_normalize=True,         image_mean=[0.5, 0.5, 0.5],        ...

[View in documentation](test_image_processing_sam2.py_docs.md)

### `do_rescale`

Occurrences: 1

Context: ...       self.assertTrue(hasattr(image_processing, "do_rescale"))             self.assertTrue(hasattr(image_proc...

[View in documentation](test_image_processing_sam2.py_docs.md)

### `do_resize`

Occurrences: 6

Context: ...x_resolution=400,         mask_size=None,         do_resize=True,         size=None,         do_normalize=Tru...

[View in documentation](test_image_processing_sam2.py_docs.md)

### `equal_resolution`

Occurrences: 4

Context: ...size["width"]      def prepare_image_inputs(self, equal_resolution=False, numpify=False, torchify=False):         re...

[View in documentation](test_image_processing_sam2.py_docs.md)

### `expected_output_image_shape`

Occurrences: 1

Context: ...  "mask_size": self.mask_size,         }      def expected_output_image_shape(self, images):         return self.num_channels, ...

[View in documentation](test_image_processing_sam2.py_docs.md)

### `fast_image_processing_class`

Occurrences: 1

Context: ...ImageProcessingTestMixin, unittest.TestCase):     fast_image_processing_class = Sam2ImageProcessorFast if is_torchvision_availa...

[View in documentation](test_image_processing_sam2.py_docs.md)

### `file_utils`

Occurrences: 1

Context: ...m datasets import load_dataset  from transformers.file_utils import is_torch_available, is_vision_available fr...

[View in documentation](test_image_processing_sam2.py_docs.md)

### `from_dict`

Occurrences: 2

Context: ...         image_processor = image_processing_class.from_dict(self.image_processor_dict)             self.asser...

[View in documentation](test_image_processing_sam2.py_docs.md)

### `image_inputs`

Occurrences: 4

Context: ...      # create random PyTorch tensors             image_inputs = self.image_processor_tester.prepare_image_input...

[View in documentation](test_image_processing_sam2.py_docs.md)

### `image_mean`

Occurrences: 6

Context: ...    size=None,         do_normalize=True,         image_mean=[0.5, 0.5, 0.5],         image_std=[0.5, 0.5, 0.5...

[View in documentation](test_image_processing_sam2.py_docs.md)

### `image_processing`

Occurrences: 9

Context: ...g_class in self.image_processor_list:             image_processing = image_processing_class(**self.image_processor_d...

[View in documentation](test_image_processing_sam2.py_docs.md)

### `image_processing_class`

Occurrences: 9

Context: ...est_image_processor_properties(self):         for image_processing_class in self.image_processor_list:             image_p...

[View in documentation](test_image_processing_sam2.py_docs.md)

### `image_processor`

Occurrences: 10

Context: ...ng_class(**self.image_processor_dict)             image_processor = image_processing_class.from_dict(self.image_pro...

[View in documentation](test_image_processing_sam2.py_docs.md)

### `image_processor_dict`

Occurrences: 6

Context: ...mageProcessingTester(self)      @property     def image_processor_dict(self):         return self.image_processor_tester...

[View in documentation](test_image_processing_sam2.py_docs.md)

### `image_processor_list`

Occurrences: 3

Context: ...self):         for image_processing_class in self.image_processor_list:             image_processing = image_processing_...

[View in documentation](test_image_processing_sam2.py_docs.md)

### `image_processor_tester`

Occurrences: 25

Context: ...setUp(self):         super().setUp()         self.image_processor_tester = Sam2ImageProcessingTester(self)      @property ...

[View in documentation](test_image_processing_sam2.py_docs.md)

### `image_size`

Occurrences: 3

Context: ...    batch_size=7,         num_channels=3,         image_size=18,         min_resolution=30,         max_resolu...

[View in documentation](test_image_processing_sam2.py_docs.md)

### `image_std`

Occurrences: 6

Context: ...True,         image_mean=[0.5, 0.5, 0.5],         image_std=[0.5, 0.5, 0.5],     ):         size = size if si...

[View in documentation](test_image_processing_sam2.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...load_dataset  from transformers.file_utils import is_torch_available, is_vision_available from transformers.testing_ut...

[View in documentation](test_image_processing_sam2.py_docs.md)

### `is_torchvision_available`

Occurrences: 3

Context: ...ch, require_vision from transformers.utils import is_torchvision_available  from ...test_image_processing_common import Imag...

[View in documentation](test_image_processing_sam2.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...ransformers.file_utils import is_torch_available, is_vision_available from transformers.testing_utils import require_to...

[View in documentation](test_image_processing_sam2.py_docs.md)

### `load_dataset`

Occurrences: 3

Context: ... License.   import unittest  from datasets import load_dataset  from transformers.file_utils import is_torch_ava...

[View in documentation](test_image_processing_sam2.py_docs.md)

### `mask_size`

Occurrences: 17

Context: ...esolution=30,         max_resolution=400,         mask_size=None,         do_resize=True,         size=None, ...

[View in documentation](test_image_processing_sam2.py_docs.md)

### `max_resolution`

Occurrences: 5

Context: ...image_size=18,         min_resolution=30,         max_resolution=400,         mask_size=None,         do_resize=Tr...

[View in documentation](test_image_processing_sam2.py_docs.md)

### `min_resolution`

Occurrences: 5

Context: ...   num_channels=3,         image_size=18,         min_resolution=30,         max_resolution=400,         mask_size...

[View in documentation](test_image_processing_sam2.py_docs.md)

### `num_channels`

Occurrences: 10

Context: ...lf,         parent,         batch_size=7,         num_channels=3,         image_size=18,         min_resolution=...

[View in documentation](test_image_processing_sam2.py_docs.md)

### `pixel_values`

Occurrences: 4

Context: ...      self.assertEqual(                 encoding["pixel_values"].shape,                 (                     1,...

[View in documentation](test_image_processing_sam2.py_docs.md)

### `prepare_image_inputs`

Occurrences: 4

Context: ...rocessing_common import ImageProcessingTestMixin, prepare_image_inputs   if is_torch_available():     import torch  if i...

[View in documentation](test_image_processing_sam2.py_docs.md)

### `prepare_image_processor_dict`

Occurrences: 2

Context: ..._mean         self.image_std = image_std      def prepare_image_processor_dict(self):         return {             "image_mean":...

[View in documentation](test_image_processing_sam2.py_docs.md)

### `prepare_semantic_batch_inputs`

Occurrences: 3

Context: ...mers.tests.models.beit.test_image_processing_beit.prepare_semantic_batch_inputs def prepare_semantic_batch_inputs():     ds = loa...

[View in documentation](test_image_processing_sam2.py_docs.md)

### `prepare_semantic_single_inputs`

Occurrences: 3

Context: ...mers.tests.models.beit.test_image_processing_beit.prepare_semantic_single_inputs def prepare_semantic_single_inputs():     ds = lo...

[View in documentation](test_image_processing_sam2.py_docs.md)

### `require_torch`

Occurrences: 2

Context: ..._available from transformers.testing_utils import require_torch, require_vision from transformers.utils import is...

[View in documentation](test_image_processing_sam2.py_docs.md)

### `require_vision`

Occurrences: 2

Context: ... transformers.testing_utils import require_torch, require_vision from transformers.utils import is_torchvision_ava...

[View in documentation](test_image_processing_sam2.py_docs.md)

### `rescale_factor`

Occurrences: 1

Context: ...       self.assertTrue(hasattr(image_processing, "rescale_factor"))             self.assertTrue(hasattr(image_proc...

[View in documentation](test_image_processing_sam2.py_docs.md)

### `return_tensors`

Occurrences: 4

Context: ...oding = image_processor(image_inputs[0], maps[0], return_tensors="pt")             self.assertEqual(              ...

[View in documentation](test_image_processing_sam2.py_docs.md)

### `segmentation_map`

Occurrences: 2

Context: ...not batched input (PIL images)             image, segmentation_map = prepare_semantic_single_inputs()              e...

[View in documentation](test_image_processing_sam2.py_docs.md)

### `segmentation_maps`

Occurrences: 2

Context: ...st batched input (PIL images)             images, segmentation_maps = prepare_semantic_batch_inputs()              en...

[View in documentation](test_image_processing_sam2.py_docs.md)

### `setUp`

Occurrences: 2

Context: ...ne     test_slow_image_processor = False      def setUp(self):         super().setUp()         self.image...

[View in documentation](test_image_processing_sam2.py_docs.md)

### `test_call_segmentation_maps`

Occurrences: 1

Context: ...essor.size, {"height": 42, "width": 42})      def test_call_segmentation_maps(self):         for image_processing_class in self...

[View in documentation](test_image_processing_sam2.py_docs.md)

### `test_image_processing_beit`

Occurrences: 2

Context: ... )   # Copied from transformers.tests.models.beit.test_image_processing_beit.prepare_semantic_single_inputs def prepare_semant...

[View in documentation](test_image_processing_sam2.py_docs.md)

### `test_image_processing_common`

Occurrences: 1

Context: ...rs.utils import is_torchvision_available  from ...test_image_processing_common import ImageProcessingTestMixin, prepare_image_in...

[View in documentation](test_image_processing_sam2.py_docs.md)

### `test_image_processor_from_dict_with_kwargs`

Occurrences: 1

Context: ...(hasattr(image_processing, "mask_size"))      def test_image_processor_from_dict_with_kwargs(self):         for image_processing_class in self...

[View in documentation](test_image_processing_sam2.py_docs.md)

### `test_image_processor_properties`

Occurrences: 1

Context: ...or_tester.prepare_image_processor_dict()      def test_image_processor_properties(self):         for image_processing_class in self...

[View in documentation](test_image_processing_sam2.py_docs.md)

### `test_slow_image_processor`

Occurrences: 1

Context: ...rFast if is_torchvision_available() else None     test_slow_image_processor = False      def setUp(self):         super().set...

[View in documentation](test_image_processing_sam2.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ..._available, is_vision_available from transformers.testing_utils import require_torch, require_vision from transfo...

[View in documentation](test_image_processing_sam2.py_docs.md)

### `torch`

Occurrences: 7

Context: ...mage_inputs   if is_torch_available():     import torch  if is_vision_available() and is_torchvision_avai...

[View in documentation](test_image_processing_sam2.py_docs.md)

### `transformers`

Occurrences: 6

Context: ...unittest  from datasets import load_dataset  from transformers.file_utils import is_torch_available, is_vision_a...

[View in documentation](test_image_processing_sam2.py_docs.md)

### `transformers.file_utils`

Occurrences: 1

Context: ...unittest  from datasets import load_dataset  from transformers.file_utils import is_torch_available, is_vision_available fr...

[View in documentation](test_image_processing_sam2.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...port is_torch_available, is_vision_available from transformers.testing_utils import require_torch, require_vision from transfo...

[View in documentation](test_image_processing_sam2.py_docs.md)

### `transformers.tests.models.beit.test_image_processing_beit.prepare_semantic_batch_inputs`

Occurrences: 1

Context: ... example["image"], example["map"]   # Copied from transformers.tests.models.beit.test_image_processing_beit.prepare_semantic_batch_inputs def prepare_semantic_batch_inputs():     ds = loa...

[View in documentation](test_image_processing_sam2.py_docs.md)

### `transformers.tests.models.beit.test_image_processing_beit.prepare_semantic_single_inputs`

Occurrences: 1

Context: ...     torchify=torchify,         )   # Copied from transformers.tests.models.beit.test_image_processing_beit.prepare_semantic_single_inputs def prepare_semantic_single_inputs():     ds = lo...

[View in documentation](test_image_processing_sam2.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...g_utils import require_torch, require_vision from transformers.utils import is_torchvision_available  from ...test_ima...

[View in documentation](test_image_processing_sam2.py_docs.md)

### `unittest`

Occurrences: 2

Context: ...ons and # limitations under the License.   import unittest  from datasets import load_dataset  from transfor...

[View in documentation](test_image_processing_sam2.py_docs.md)

