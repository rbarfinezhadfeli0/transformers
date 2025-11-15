# Keywords: test_image_processing_sam.py

**File**: `tests/models/sam/test_image_processing_sam.py`
**Keywords extracted**: 82

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2025 HuggingFace Inc. # # Licensed under the Apache License, Versi...

[View in documentation](test_image_processing_sam.py_docs.md)

### `ImageProcessingTestMixin`

Occurrences: 2

Context: ...able  from ...test_image_processing_common import ImageProcessingTestMixin, prepare_image_inputs   if is_torch_available(): ...

[View in documentation](test_image_processing_sam.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...image_processor_dict)             # create random PyTorch tensors             image_inputs = self.image_pro...

[View in documentation](test_image_processing_sam.py_docs.md)

### `SamImageProcessingTest`

Occurrences: 1

Context: ...map"][:2])   @require_torch @require_vision class SamImageProcessingTest(ImageProcessingTestMixin, unittest.TestCase):    ...

[View in documentation](test_image_processing_sam.py_docs.md)

### `SamImageProcessingTester`

Occurrences: 2

Context: ...transformers import SamImageProcessorFast   class SamImageProcessingTester:     def __init__(         self,         parent, ...

[View in documentation](test_image_processing_sam.py_docs.md)

### `SamImageProcessor`

Occurrences: 2

Context: ..._vision_available():     from transformers import SamImageProcessor      if is_torchvision_available():         from ...

[View in documentation](test_image_processing_sam.py_docs.md)

### `SamImageProcessorFast`

Occurrences: 2

Context: ...ion_available():         from transformers import SamImageProcessorFast   class SamImageProcessingTester:     def __init_...

[View in documentation](test_image_processing_sam.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...ProcessingTest(ImageProcessingTestMixin, unittest.TestCase):     image_processing_class = SamImageProcessor ...

[View in documentation](test_image_processing_sam.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...sorFast   class SamImageProcessingTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_image_processing_sam.py_docs.md)

### `batch_size`

Occurrences: 7

Context: ...f __init__(         self,         parent,         batch_size=7,         num_channels=3,         image_size=18,...

[View in documentation](test_image_processing_sam.py_docs.md)

### `datasets`

Occurrences: 1

Context: ...ations under the License.   import unittest  from datasets import load_dataset  from transformers.file_utils...

[View in documentation](test_image_processing_sam.py_docs.md)

### `do_normalize`

Occurrences: 6

Context: ...       do_resize=True,         size=None,         do_normalize=True,         image_mean=[0.5, 0.5, 0.5],        ...

[View in documentation](test_image_processing_sam.py_docs.md)

### `do_pad`

Occurrences: 6

Context: ...esolution=30,         max_resolution=400,         do_pad=True,         pad_size=None,         mask_size=No...

[View in documentation](test_image_processing_sam.py_docs.md)

### `do_rescale`

Occurrences: 1

Context: ...       self.assertTrue(hasattr(image_processing, "do_rescale"))             self.assertTrue(hasattr(image_proc...

[View in documentation](test_image_processing_sam.py_docs.md)

### `do_resize`

Occurrences: 6

Context: ...sk_size=None,         mask_pad_size=None,         do_resize=True,         size=None,         do_normalize=Tru...

[View in documentation](test_image_processing_sam.py_docs.md)

### `dummy_image`

Occurrences: 3

Context: ...of the image processors is not defined")          dummy_image, dummy_map = prepare_semantic_single_inputs()    ...

[View in documentation](test_image_processing_sam.py_docs.md)

### `dummy_images`

Occurrences: 3

Context: ...of the image processors is not defined")          dummy_images, dummy_maps = prepare_semantic_batch_inputs()    ...

[View in documentation](test_image_processing_sam.py_docs.md)

### `dummy_map`

Occurrences: 3

Context: ...processors is not defined")          dummy_image, dummy_map = prepare_semantic_single_inputs()          image...

[View in documentation](test_image_processing_sam.py_docs.md)

### `dummy_maps`

Occurrences: 3

Context: ...rocessors is not defined")          dummy_images, dummy_maps = prepare_semantic_batch_inputs()          image_...

[View in documentation](test_image_processing_sam.py_docs.md)

### `encoding_fast`

Occurrences: 3

Context: ...ion_maps=dummy_maps, return_tensors="pt")         encoding_fast = image_processor_fast(dummy_images, segmentation...

[View in documentation](test_image_processing_sam.py_docs.md)

### `encoding_slow`

Occurrences: 3

Context: ...ssing_class(**self.image_processor_dict)          encoding_slow = image_processor_slow(dummy_images, segmentation...

[View in documentation](test_image_processing_sam.py_docs.md)

### `equal_resolution`

Occurrences: 4

Context: ...size["width"]      def prepare_image_inputs(self, equal_resolution=False, numpify=False, torchify=False):         re...

[View in documentation](test_image_processing_sam.py_docs.md)

### `expected_output_image_shape`

Occurrences: 1

Context: ...pad_size": self.mask_pad_size,         }      def expected_output_image_shape(self, images):         return self.num_channels, ...

[View in documentation](test_image_processing_sam.py_docs.md)

### `fast_image_processing_class`

Occurrences: 5

Context: ...eProcessor if is_vision_available() else None     fast_image_processing_class = SamImageProcessorFast if is_torchvision_availab...

[View in documentation](test_image_processing_sam.py_docs.md)

### `file_utils`

Occurrences: 1

Context: ...m datasets import load_dataset  from transformers.file_utils import is_torch_available, is_vision_available fr...

[View in documentation](test_image_processing_sam.py_docs.md)

### `from_dict`

Occurrences: 2

Context: ...         image_processor = image_processing_class.from_dict(self.image_processor_dict)             self.asser...

[View in documentation](test_image_processing_sam.py_docs.md)

### `image_encoding_fast`

Occurrences: 4

Context: ...tion_maps=dummy_map, return_tensors="pt")         image_encoding_fast = image_processor_fast(dummy_image, segmentation_...

[View in documentation](test_image_processing_sam.py_docs.md)

### `image_encoding_slow`

Occurrences: 4

Context: ...ssing_class(**self.image_processor_dict)          image_encoding_slow = image_processor_slow(dummy_image, segmentation_...

[View in documentation](test_image_processing_sam.py_docs.md)

### `image_inputs`

Occurrences: 4

Context: ...      # create random PyTorch tensors             image_inputs = self.image_processor_tester.prepare_image_input...

[View in documentation](test_image_processing_sam.py_docs.md)

### `image_mean`

Occurrences: 6

Context: ...    size=None,         do_normalize=True,         image_mean=[0.5, 0.5, 0.5],         image_std=[0.5, 0.5, 0.5...

[View in documentation](test_image_processing_sam.py_docs.md)

### `image_processing`

Occurrences: 12

Context: ...g_class in self.image_processor_list:             image_processing = image_processing_class(**self.image_processor_d...

[View in documentation](test_image_processing_sam.py_docs.md)

### `image_processing_class`

Occurrences: 14

Context: ...ImageProcessingTestMixin, unittest.TestCase):     image_processing_class = SamImageProcessor if is_vision_available() else...

[View in documentation](test_image_processing_sam.py_docs.md)

### `image_processor`

Occurrences: 10

Context: ...ng_class(**self.image_processor_dict)             image_processor = image_processing_class.from_dict(self.image_pro...

[View in documentation](test_image_processing_sam.py_docs.md)

### `image_processor_dict`

Occurrences: 10

Context: ...mageProcessingTester(self)      @property     def image_processor_dict(self):         return self.image_processor_tester...

[View in documentation](test_image_processing_sam.py_docs.md)

### `image_processor_fast`

Occurrences: 4

Context: ...essing_class(**self.image_processor_dict)         image_processor_fast = self.fast_image_processing_class(**self.image_p...

[View in documentation](test_image_processing_sam.py_docs.md)

### `image_processor_list`

Occurrences: 3

Context: ...self):         for image_processing_class in self.image_processor_list:             image_processing = image_processing_...

[View in documentation](test_image_processing_sam.py_docs.md)

### `image_processor_slow`

Occurrences: 4

Context: ...y_map = prepare_semantic_single_inputs()          image_processor_slow = self.image_processing_class(**self.image_proces...

[View in documentation](test_image_processing_sam.py_docs.md)

### `image_processor_tester`

Occurrences: 25

Context: ...setUp(self):         super().setUp()         self.image_processor_tester = SamImageProcessingTester(self)      @property  ...

[View in documentation](test_image_processing_sam.py_docs.md)

### `image_size`

Occurrences: 3

Context: ...    batch_size=7,         num_channels=3,         image_size=18,         min_resolution=30,         max_resolu...

[View in documentation](test_image_processing_sam.py_docs.md)

### `image_std`

Occurrences: 6

Context: ...True,         image_mean=[0.5, 0.5, 0.5],         image_std=[0.5, 0.5, 0.5],     ):         size = size if si...

[View in documentation](test_image_processing_sam.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...load_dataset  from transformers.file_utils import is_torch_available, is_vision_available from transformers.testing_ut...

[View in documentation](test_image_processing_sam.py_docs.md)

### `is_torchvision_available`

Occurrences: 3

Context: ...ch, require_vision from transformers.utils import is_torchvision_available  from ...test_image_processing_common import Imag...

[View in documentation](test_image_processing_sam.py_docs.md)

### `is_vision_available`

Occurrences: 3

Context: ...ransformers.file_utils import is_torch_available, is_vision_available from transformers.testing_utils import require_to...

[View in documentation](test_image_processing_sam.py_docs.md)

### `load_dataset`

Occurrences: 3

Context: ... License.   import unittest  from datasets import load_dataset  from transformers.file_utils import is_torch_ava...

[View in documentation](test_image_processing_sam.py_docs.md)

### `longest_edge`

Occurrences: 5

Context: ...):         size = size if size is not None else {"longest_edge": 20}         pad_size = pad_size if pad_size is ...

[View in documentation](test_image_processing_sam.py_docs.md)

### `mask_pad_size`

Occurrences: 17

Context: ...   pad_size=None,         mask_size=None,         mask_pad_size=None,         do_resize=True,         size=None, ...

[View in documentation](test_image_processing_sam.py_docs.md)

### `mask_size`

Occurrences: 9

Context: ...      do_pad=True,         pad_size=None,         mask_size=None,         mask_pad_size=None,         do_resi...

[View in documentation](test_image_processing_sam.py_docs.md)

### `max_resolution`

Occurrences: 5

Context: ...image_size=18,         min_resolution=30,         max_resolution=400,         do_pad=True,         pad_size=None, ...

[View in documentation](test_image_processing_sam.py_docs.md)

### `min_resolution`

Occurrences: 5

Context: ...   num_channels=3,         image_size=18,         min_resolution=30,         max_resolution=400,         do_pad=Tr...

[View in documentation](test_image_processing_sam.py_docs.md)

### `num_channels`

Occurrences: 10

Context: ...lf,         parent,         batch_size=7,         num_channels=3,         image_size=18,         min_resolution=...

[View in documentation](test_image_processing_sam.py_docs.md)

### `pad_size`

Occurrences: 19

Context: ... max_resolution=400,         do_pad=True,         pad_size=None,         mask_size=None,         mask_pad_si...

[View in documentation](test_image_processing_sam.py_docs.md)

### `pixel_values`

Occurrences: 12

Context: ...      self.assertEqual(                 encoding["pixel_values"].shape,                 (                     1,...

[View in documentation](test_image_processing_sam.py_docs.md)

### `prepare_image_inputs`

Occurrences: 4

Context: ...rocessing_common import ImageProcessingTestMixin, prepare_image_inputs   if is_torch_available():     import torch  if i...

[View in documentation](test_image_processing_sam.py_docs.md)

### `prepare_image_processor_dict`

Occurrences: 2

Context: ..._mean         self.image_std = image_std      def prepare_image_processor_dict(self):         return {             "image_mean":...

[View in documentation](test_image_processing_sam.py_docs.md)

### `prepare_semantic_batch_inputs`

Occurrences: 4

Context: ...mers.tests.models.beit.test_image_processing_beit.prepare_semantic_batch_inputs def prepare_semantic_batch_inputs():     ds = loa...

[View in documentation](test_image_processing_sam.py_docs.md)

### `prepare_semantic_single_inputs`

Occurrences: 4

Context: ...mers.tests.models.beit.test_image_processing_beit.prepare_semantic_single_inputs def prepare_semantic_single_inputs():     ds = lo...

[View in documentation](test_image_processing_sam.py_docs.md)

### `require_torch`

Occurrences: 2

Context: ..._available from transformers.testing_utils import require_torch, require_vision from transformers.utils import is...

[View in documentation](test_image_processing_sam.py_docs.md)

### `require_vision`

Occurrences: 2

Context: ... transformers.testing_utils import require_torch, require_vision from transformers.utils import is_torchvision_ava...

[View in documentation](test_image_processing_sam.py_docs.md)

### `rescale_factor`

Occurrences: 1

Context: ...       self.assertTrue(hasattr(image_processing, "rescale_factor"))             self.assertTrue(hasattr(image_proc...

[View in documentation](test_image_processing_sam.py_docs.md)

### `return_tensors`

Occurrences: 8

Context: ...oding = image_processor(image_inputs[0], maps[0], return_tensors="pt")             self.assertEqual(              ...

[View in documentation](test_image_processing_sam.py_docs.md)

### `segmentation_map`

Occurrences: 2

Context: ...not batched input (PIL images)             image, segmentation_map = prepare_semantic_single_inputs()              e...

[View in documentation](test_image_processing_sam.py_docs.md)

### `segmentation_maps`

Occurrences: 6

Context: ...st batched input (PIL images)             images, segmentation_maps = prepare_semantic_batch_inputs()              en...

[View in documentation](test_image_processing_sam.py_docs.md)

### `setUp`

Occurrences: 2

Context: ... if is_torchvision_available() else None      def setUp(self):         super().setUp()         self.image...

[View in documentation](test_image_processing_sam.py_docs.md)

### `test_call_segmentation_maps`

Occurrences: 1

Context: ...ge_processor.size, {"longest_edge": 42})      def test_call_segmentation_maps(self):         for image_processing_class in self...

[View in documentation](test_image_processing_sam.py_docs.md)

### `test_fast_image_processor`

Occurrences: 2

Context: ...if not self.test_slow_image_processor or not self.test_fast_image_processor:             self.skipTest(reason="Skipping slow/...

[View in documentation](test_image_processing_sam.py_docs.md)

### `test_image_processing_beit`

Occurrences: 2

Context: ... )   # Copied from transformers.tests.models.beit.test_image_processing_beit.prepare_semantic_single_inputs def prepare_semant...

[View in documentation](test_image_processing_sam.py_docs.md)

### `test_image_processing_common`

Occurrences: 1

Context: ...rs.utils import is_torchvision_available  from ...test_image_processing_common import ImageProcessingTestMixin, prepare_image_in...

[View in documentation](test_image_processing_sam.py_docs.md)

### `test_image_processor_from_dict_with_kwargs`

Occurrences: 1

Context: ...attr(image_processing, "mask_pad_size"))      def test_image_processor_from_dict_with_kwargs(self):         for image_processing_class in self...

[View in documentation](test_image_processing_sam.py_docs.md)

### `test_image_processor_properties`

Occurrences: 1

Context: ...or_tester.prepare_image_processor_dict()      def test_image_processor_properties(self):         for image_processing_class in self...

[View in documentation](test_image_processing_sam.py_docs.md)

### `test_slow_fast_equivalence`

Occurrences: 1

Context: ...(encoding["labels"].max().item() <= 255)      def test_slow_fast_equivalence(self):         if not self.test_slow_image_proces...

[View in documentation](test_image_processing_sam.py_docs.md)

### `test_slow_fast_equivalence_batched`

Occurrences: 1

Context: ... image_encoding_fast.labels, atol=1e-1))      def test_slow_fast_equivalence_batched(self):         if not self.test_slow_image_proces...

[View in documentation](test_image_processing_sam.py_docs.md)

### `test_slow_image_processor`

Occurrences: 2

Context: ..._slow_fast_equivalence(self):         if not self.test_slow_image_processor or not self.test_fast_image_processor:           ...

[View in documentation](test_image_processing_sam.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ..._available, is_vision_available from transformers.testing_utils import require_torch, require_vision from transfo...

[View in documentation](test_image_processing_sam.py_docs.md)

### `torch`

Occurrences: 14

Context: ...mage_inputs   if is_torch_available():     import torch  if is_vision_available():     from transformers ...

[View in documentation](test_image_processing_sam.py_docs.md)

### `transformers`

Occurrences: 7

Context: ...unittest  from datasets import load_dataset  from transformers.file_utils import is_torch_available, is_vision_a...

[View in documentation](test_image_processing_sam.py_docs.md)

### `transformers.file_utils`

Occurrences: 1

Context: ...unittest  from datasets import load_dataset  from transformers.file_utils import is_torch_available, is_vision_available fr...

[View in documentation](test_image_processing_sam.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...port is_torch_available, is_vision_available from transformers.testing_utils import require_torch, require_vision from transfo...

[View in documentation](test_image_processing_sam.py_docs.md)

### `transformers.tests.models.beit.test_image_processing_beit.prepare_semantic_batch_inputs`

Occurrences: 1

Context: ... example["image"], example["map"]   # Copied from transformers.tests.models.beit.test_image_processing_beit.prepare_semantic_batch_inputs def prepare_semantic_batch_inputs():     ds = loa...

[View in documentation](test_image_processing_sam.py_docs.md)

### `transformers.tests.models.beit.test_image_processing_beit.prepare_semantic_single_inputs`

Occurrences: 1

Context: ...     torchify=torchify,         )   # Copied from transformers.tests.models.beit.test_image_processing_beit.prepare_semantic_single_inputs def prepare_semantic_single_inputs():     ds = lo...

[View in documentation](test_image_processing_sam.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...g_utils import require_torch, require_vision from transformers.utils import is_torchvision_available  from ...test_ima...

[View in documentation](test_image_processing_sam.py_docs.md)

### `unittest`

Occurrences: 2

Context: ...ons and # limitations under the License.   import unittest  from datasets import load_dataset  from transfor...

[View in documentation](test_image_processing_sam.py_docs.md)

