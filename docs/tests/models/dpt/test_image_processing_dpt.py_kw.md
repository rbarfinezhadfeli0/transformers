# Keywords: test_image_processing_dpt.py

**File**: `tests/models/dpt/test_image_processing_dpt.py`
**Keywords extracted**: 96

---

## Keyword Index

### `BeitImageProcessingTest`

Occurrences: 1

Context: ...mers.tests.models.beit.test_image_processing_beit.BeitImageProcessingTest.test_call_segmentation_maps     def test_call_seg...

[View in documentation](test_image_processing_dpt.py_docs.md)

### `DPTImageProcessingTest`

Occurrences: 1

Context: ...map"][:2])   @require_torch @require_vision class DPTImageProcessingTest(ImageProcessingTestMixin, unittest.TestCase):    ...

[View in documentation](test_image_processing_dpt.py_docs.md)

### `DPTImageProcessingTester`

Occurrences: 2

Context: ...transformers import DPTImageProcessorFast   class DPTImageProcessingTester:     def __init__(         self,         parent, ...

[View in documentation](test_image_processing_dpt.py_docs.md)

### `DPTImageProcessor`

Occurrences: 2

Context: ..._vision_available():     from transformers import DPTImageProcessor      if is_torchvision_available():         from ...

[View in documentation](test_image_processing_dpt.py_docs.md)

### `DPTImageProcessorFast`

Occurrences: 3

Context: ...ion_available():         from transformers import DPTImageProcessorFast   class DPTImageProcessingTester:     def __init_...

[View in documentation](test_image_processing_dpt.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2022 HuggingFace Inc. # # Licensed under the Apache License, Versi...

[View in documentation](test_image_processing_dpt.py_docs.md)

### `ImageProcessingTestMixin`

Occurrences: 2

Context: ...able  from ...test_image_processing_common import ImageProcessingTestMixin, prepare_image_inputs   if is_torch_available(): ...

[View in documentation](test_image_processing_dpt.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...image_processor_dict)             # create random PyTorch tensors             image_inputs = self.image_pro...

[View in documentation](test_image_processing_dpt.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...ProcessingTest(ImageProcessingTestMixin, unittest.TestCase):     image_processing_class = DPTImageProcessor ...

[View in documentation](test_image_processing_dpt.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...sorFast   class DPTImageProcessingTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_image_processing_dpt.py_docs.md)

### `batch_size`

Occurrences: 7

Context: ...f __init__(         self,         parent,         batch_size=7,         num_channels=3,         image_size=18,...

[View in documentation](test_image_processing_dpt.py_docs.md)

### `center_crop`

Occurrences: 1

Context: ...   reason="Skipping as do_center_crop is True and center_crop functions are not equivalent for fast and slow pr...

[View in documentation](test_image_processing_dpt.py_docs.md)

### `datasets`

Occurrences: 1

Context: ...cense.   import unittest  import numpy as np from datasets import load_dataset  from transformers.file_utils...

[View in documentation](test_image_processing_dpt.py_docs.md)

### `do_center_crop`

Occurrences: 3

Context: ...         if hasattr(self.image_processor_tester, "do_center_crop") and self.image_processor_tester.do_center_crop:...

[View in documentation](test_image_processing_dpt.py_docs.md)

### `do_normalize`

Occurrences: 6

Context: ...       do_resize=True,         size=None,         do_normalize=True,         image_mean=[0.5, 0.5, 0.5],        ...

[View in documentation](test_image_processing_dpt.py_docs.md)

### `do_pad`

Occurrences: 3

Context: ...       self.assertTrue(hasattr(image_processing, "do_pad"))             self.assertTrue(hasattr(image_proc...

[View in documentation](test_image_processing_dpt.py_docs.md)

### `do_reduce_labels`

Occurrences: 8

Context: ... 0.5],         image_std=[0.5, 0.5, 0.5],         do_reduce_labels=False,     ):         size = size if size is not ...

[View in documentation](test_image_processing_dpt.py_docs.md)

### `do_rescale`

Occurrences: 3

Context: ...       self.assertTrue(hasattr(image_processing, "do_rescale"))             self.assertTrue(hasattr(image_proc...

[View in documentation](test_image_processing_dpt.py_docs.md)

### `do_resize`

Occurrences: 8

Context: ...esolution=30,         max_resolution=400,         do_resize=True,         size=None,         do_normalize=Tru...

[View in documentation](test_image_processing_dpt.py_docs.md)

### `dummy_image`

Occurrences: 3

Context: ...of the image processors is not defined")          dummy_image, dummy_map = prepare_semantic_single_inputs()    ...

[View in documentation](test_image_processing_dpt.py_docs.md)

### `dummy_images`

Occurrences: 3

Context: ... fast and slow processors"             )          dummy_images, dummy_maps = prepare_semantic_batch_inputs()    ...

[View in documentation](test_image_processing_dpt.py_docs.md)

### `dummy_map`

Occurrences: 3

Context: ...processors is not defined")          dummy_image, dummy_map = prepare_semantic_single_inputs()          image...

[View in documentation](test_image_processing_dpt.py_docs.md)

### `dummy_maps`

Occurrences: 3

Context: ... processors"             )          dummy_images, dummy_maps = prepare_semantic_batch_inputs()          image_...

[View in documentation](test_image_processing_dpt.py_docs.md)

### `encoding_fast`

Occurrences: 3

Context: ...ion_maps=dummy_maps, return_tensors="pt")         encoding_fast = image_processor_fast(dummy_images, segmentation...

[View in documentation](test_image_processing_dpt.py_docs.md)

### `encoding_slow`

Occurrences: 3

Context: ...ssing_class(**self.image_processor_dict)          encoding_slow = image_processor_slow(dummy_images, segmentation...

[View in documentation](test_image_processing_dpt.py_docs.md)

### `ensure_multiple_of`

Occurrences: 1

Context: ...ocessing_class(size=size, keep_aspect_ratio=True, ensure_multiple_of=32)              image = np.zeros((489, 640, 3)) ...

[View in documentation](test_image_processing_dpt.py_docs.md)

### `equal_resolution`

Occurrences: 4

Context: ...size["width"]      def prepare_image_inputs(self, equal_resolution=False, numpify=False, torchify=False):         re...

[View in documentation](test_image_processing_dpt.py_docs.md)

### `expected_output_image_shape`

Occurrences: 1

Context: ...abels": self.do_reduce_labels,         }      def expected_output_image_shape(self, images):         return self.num_channels, ...

[View in documentation](test_image_processing_dpt.py_docs.md)

### `fast_image_processing_class`

Occurrences: 5

Context: ...eProcessor if is_vision_available() else None     fast_image_processing_class = DPTImageProcessorFast if is_torchvision_availab...

[View in documentation](test_image_processing_dpt.py_docs.md)

### `file_utils`

Occurrences: 1

Context: ...m datasets import load_dataset  from transformers.file_utils import is_torch_available, is_vision_available fr...

[View in documentation](test_image_processing_dpt.py_docs.md)

### `first_non_zero_coords`

Occurrences: 3

Context: ...ns = (labels_no_reduce > 0).nonzero()             first_non_zero_coords = tuple(non_zero_positions[0].tolist())          ...

[View in documentation](test_image_processing_dpt.py_docs.md)

### `first_non_zero_value`

Occurrences: 2

Context: ...tuple(non_zero_positions[0].tolist())             first_non_zero_value = labels_no_reduce[first_non_zero_coords].item() ...

[View in documentation](test_image_processing_dpt.py_docs.md)

### `from_dict`

Occurrences: 2

Context: ...         image_processor = image_processing_class.from_dict(self.image_processor_dict)             self.asser...

[View in documentation](test_image_processing_dpt.py_docs.md)

### `image_encoding_fast`

Occurrences: 4

Context: ...tion_maps=dummy_map, return_tensors="pt")         image_encoding_fast = image_processor_fast(dummy_image, segmentation_...

[View in documentation](test_image_processing_dpt.py_docs.md)

### `image_encoding_slow`

Occurrences: 4

Context: ...ssing_class(**self.image_processor_dict)          image_encoding_slow = image_processor_slow(dummy_image, segmentation_...

[View in documentation](test_image_processing_dpt.py_docs.md)

### `image_inputs`

Occurrences: 4

Context: ...      # create random PyTorch tensors             image_inputs = self.image_processor_tester.prepare_image_input...

[View in documentation](test_image_processing_dpt.py_docs.md)

### `image_mean`

Occurrences: 6

Context: ...    size=None,         do_normalize=True,         image_mean=[0.5, 0.5, 0.5],         image_std=[0.5, 0.5, 0.5...

[View in documentation](test_image_processing_dpt.py_docs.md)

### `image_processing`

Occurrences: 11

Context: ...g_class in self.image_processor_list:             image_processing = image_processing_class(**self.image_processor_d...

[View in documentation](test_image_processing_dpt.py_docs.md)

### `image_processing_class`

Occurrences: 22

Context: ...ImageProcessingTestMixin, unittest.TestCase):     image_processing_class = DPTImageProcessor if is_vision_available() else...

[View in documentation](test_image_processing_dpt.py_docs.md)

### `image_processor`

Occurrences: 22

Context: ...ng_class(**self.image_processor_dict)             image_processor = image_processing_class.from_dict(self.image_pro...

[View in documentation](test_image_processing_dpt.py_docs.md)

### `image_processor_dict`

Occurrences: 13

Context: ...mageProcessingTester(self)      @property     def image_processor_dict(self):         return self.image_processor_tester...

[View in documentation](test_image_processing_dpt.py_docs.md)

### `image_processor_fast`

Occurrences: 4

Context: ...essing_class(**self.image_processor_dict)         image_processor_fast = self.fast_image_processing_class(**self.image_p...

[View in documentation](test_image_processing_dpt.py_docs.md)

### `image_processor_list`

Occurrences: 6

Context: ...self):         for image_processing_class in self.image_processor_list:             image_processing = image_processing_...

[View in documentation](test_image_processing_dpt.py_docs.md)

### `image_processor_slow`

Occurrences: 4

Context: ...y_map = prepare_semantic_single_inputs()          image_processor_slow = self.image_processing_class(**self.image_proces...

[View in documentation](test_image_processing_dpt.py_docs.md)

### `image_processor_tester`

Occurrences: 27

Context: ...setUp(self):         super().setUp()         self.image_processor_tester = DPTImageProcessingTester(self)      @property  ...

[View in documentation](test_image_processing_dpt.py_docs.md)

### `image_size`

Occurrences: 3

Context: ...    batch_size=7,         num_channels=3,         image_size=18,         min_resolution=30,         max_resolu...

[View in documentation](test_image_processing_dpt.py_docs.md)

### `image_std`

Occurrences: 6

Context: ...True,         image_mean=[0.5, 0.5, 0.5],         image_std=[0.5, 0.5, 0.5],         do_reduce_labels=False, ...

[View in documentation](test_image_processing_dpt.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...load_dataset  from transformers.file_utils import is_torch_available, is_vision_available from transformers.testing_ut...

[View in documentation](test_image_processing_dpt.py_docs.md)

### `is_torchvision_available`

Occurrences: 3

Context: ...ch, require_vision from transformers.utils import is_torchvision_available  from ...test_image_processing_common import Imag...

[View in documentation](test_image_processing_dpt.py_docs.md)

### `is_vision_available`

Occurrences: 3

Context: ...ransformers.file_utils import is_torch_available, is_vision_available from transformers.testing_utils import require_to...

[View in documentation](test_image_processing_dpt.py_docs.md)

### `keep_aspect_ratio`

Occurrences: 1

Context: ...age_processor = image_processing_class(size=size, keep_aspect_ratio=True, ensure_multiple_of=32)              image =...

[View in documentation](test_image_processing_dpt.py_docs.md)

### `labels_no_reduce`

Occurrences: 5

Context: ...ssor(image, map, return_tensors="pt")             labels_no_reduce = encoding["labels"].clone()             self.ass...

[View in documentation](test_image_processing_dpt.py_docs.md)

### `load_dataset`

Occurrences: 3

Context: ...unittest  import numpy as np from datasets import load_dataset  from transformers.file_utils import is_torch_ava...

[View in documentation](test_image_processing_dpt.py_docs.md)

### `max_resolution`

Occurrences: 5

Context: ...image_size=18,         min_resolution=30,         max_resolution=400,         do_resize=True,         size=None,  ...

[View in documentation](test_image_processing_dpt.py_docs.md)

### `min_resolution`

Occurrences: 5

Context: ...   num_channels=3,         image_size=18,         min_resolution=30,         max_resolution=400,         do_resize...

[View in documentation](test_image_processing_dpt.py_docs.md)

### `non_zero_positions`

Occurrences: 2

Context: ...parison when do_reduce_labels is True             non_zero_positions = (labels_no_reduce > 0).nonzero()             fi...

[View in documentation](test_image_processing_dpt.py_docs.md)

### `num_channels`

Occurrences: 10

Context: ...lf,         parent,         batch_size=7,         num_channels=3,         image_size=18,         min_resolution=...

[View in documentation](test_image_processing_dpt.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...ions under the License.   import unittest  import numpy as np from datasets import load_dataset  from tra...

[View in documentation](test_image_processing_dpt.py_docs.md)

### `pad_image`

Occurrences: 2

Context: ...t)                 padded_image = image_processor.pad_image(image, size_divisor=4)                 self.asser...

[View in documentation](test_image_processing_dpt.py_docs.md)

### `padded_image`

Occurrences: 3

Context: ...lass(**self.image_processor_dict)                 padded_image = image_processor.pad_image(image, size_divisor=4...

[View in documentation](test_image_processing_dpt.py_docs.md)

### `pixel_values`

Occurrences: 23

Context: ...e(padded_image.shape[2] % 4 == 0)                 pixel_values = image_processor.preprocess(                    ...

[View in documentation](test_image_processing_dpt.py_docs.md)

### `prepare_image_inputs`

Occurrences: 4

Context: ...rocessing_common import ImageProcessingTestMixin, prepare_image_inputs   if is_torch_available():     import torch  if i...

[View in documentation](test_image_processing_dpt.py_docs.md)

### `prepare_image_processor_dict`

Occurrences: 2

Context: ...self.do_reduce_labels = do_reduce_labels      def prepare_image_processor_dict(self):         return {             "image_mean":...

[View in documentation](test_image_processing_dpt.py_docs.md)

### `prepare_semantic_batch_inputs`

Occurrences: 4

Context: ...mers.tests.models.beit.test_image_processing_beit.prepare_semantic_batch_inputs def prepare_semantic_batch_inputs():     ds = loa...

[View in documentation](test_image_processing_dpt.py_docs.md)

### `prepare_semantic_single_inputs`

Occurrences: 5

Context: ...mers.tests.models.beit.test_image_processing_beit.prepare_semantic_single_inputs def prepare_semantic_single_inputs():     ds = lo...

[View in documentation](test_image_processing_dpt.py_docs.md)

### `require_torch`

Occurrences: 2

Context: ..._available from transformers.testing_utils import require_torch, require_vision from transformers.utils import is...

[View in documentation](test_image_processing_dpt.py_docs.md)

### `require_vision`

Occurrences: 2

Context: ... transformers.testing_utils import require_torch, require_vision from transformers.utils import is_torchvision_ava...

[View in documentation](test_image_processing_dpt.py_docs.md)

### `rescale_factor`

Occurrences: 1

Context: ...       self.assertTrue(hasattr(image_processing, "rescale_factor"))             self.assertTrue(hasattr(image_proc...

[View in documentation](test_image_processing_dpt.py_docs.md)

### `return_tensors`

Occurrences: 13

Context: ...se, do_resize=False, do_pad=True, size_divisor=4, return_tensors="pt"                 ).pixel_values              ...

[View in documentation](test_image_processing_dpt.py_docs.md)

### `segmentation_map`

Occurrences: 2

Context: ...not batched input (PIL images)             image, segmentation_map = prepare_semantic_single_inputs()              e...

[View in documentation](test_image_processing_dpt.py_docs.md)

### `segmentation_maps`

Occurrences: 6

Context: ...st batched input (PIL images)             images, segmentation_maps = prepare_semantic_batch_inputs()              en...

[View in documentation](test_image_processing_dpt.py_docs.md)

### `setUp`

Occurrences: 2

Context: ... if is_torchvision_available() else None      def setUp(self):         super().setUp()         self.image...

[View in documentation](test_image_processing_dpt.py_docs.md)

### `size_divisor`

Occurrences: 5

Context: ...       self.assertTrue(hasattr(image_processing, "size_divisor"))             self.assertTrue(hasattr(image_proc...

[View in documentation](test_image_processing_dpt.py_docs.md)

### `test_call_segmentation_maps`

Occurrences: 2

Context: ...est_image_processing_beit.BeitImageProcessingTest.test_call_segmentation_maps     def test_call_segmentation_maps(self):       ...

[View in documentation](test_image_processing_dpt.py_docs.md)

### `test_fast_image_processor`

Occurrences: 2

Context: ...if not self.test_slow_image_processor or not self.test_fast_image_processor:             self.skipTest(reason="Skipping slow/...

[View in documentation](test_image_processing_dpt.py_docs.md)

### `test_image_processing_beit`

Occurrences: 3

Context: ... )   # Copied from transformers.tests.models.beit.test_image_processing_beit.prepare_semantic_single_inputs def prepare_semant...

[View in documentation](test_image_processing_dpt.py_docs.md)

### `test_image_processing_common`

Occurrences: 1

Context: ...rs.utils import is_torchvision_available  from ...test_image_processing_common import ImageProcessingTestMixin, prepare_image_in...

[View in documentation](test_image_processing_dpt.py_docs.md)

### `test_image_processor_from_dict_with_kwargs`

Occurrences: 1

Context: ...r(image_processing, "do_reduce_labels"))      def test_image_processor_from_dict_with_kwargs(self):         for image_processing_class in self...

[View in documentation](test_image_processing_dpt.py_docs.md)

### `test_image_processor_properties`

Occurrences: 1

Context: ...or_tester.prepare_image_processor_dict()      def test_image_processor_properties(self):         for image_processing_class in self...

[View in documentation](test_image_processing_dpt.py_docs.md)

### `test_keep_aspect_ratio`

Occurrences: 1

Context: ...sertTrue(pixel_values.shape[3] % 4 == 0)      def test_keep_aspect_ratio(self):         size = {"height": 512, "width": 51...

[View in documentation](test_image_processing_dpt.py_docs.md)

### `test_padding`

Occurrences: 1

Context: ...essor.size, {"height": 42, "width": 42})      def test_padding(self):         for image_processing_class in self...

[View in documentation](test_image_processing_dpt.py_docs.md)

### `test_reduce_labels`

Occurrences: 1

Context: ...(encoding["labels"].max().item() <= 255)      def test_reduce_labels(self):         for image_processing_class in self...

[View in documentation](test_image_processing_dpt.py_docs.md)

### `test_slow_fast_equivalence`

Occurrences: 1

Context: ...oords].item(), first_non_zero_value - 1)      def test_slow_fast_equivalence(self):         if not self.test_slow_image_proces...

[View in documentation](test_image_processing_dpt.py_docs.md)

### `test_slow_fast_equivalence_batched`

Occurrences: 1

Context: ... image_encoding_fast.labels, atol=1e-1))      def test_slow_fast_equivalence_batched(self):         if not self.test_slow_image_proces...

[View in documentation](test_image_processing_dpt.py_docs.md)

### `test_slow_image_processor`

Occurrences: 2

Context: ..._slow_fast_equivalence(self):         if not self.test_slow_image_processor or not self.test_fast_image_processor:           ...

[View in documentation](test_image_processing_dpt.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ..._available, is_vision_available from transformers.testing_utils import require_torch, require_vision from transfo...

[View in documentation](test_image_processing_dpt.py_docs.md)

### `torch`

Occurrences: 16

Context: ...mage_inputs   if is_torch_available():     import torch  if is_vision_available():     from transformers ...

[View in documentation](test_image_processing_dpt.py_docs.md)

### `transformers`

Occurrences: 8

Context: ...mpy as np from datasets import load_dataset  from transformers.file_utils import is_torch_available, is_vision_a...

[View in documentation](test_image_processing_dpt.py_docs.md)

### `transformers.file_utils`

Occurrences: 1

Context: ...mpy as np from datasets import load_dataset  from transformers.file_utils import is_torch_available, is_vision_available fr...

[View in documentation](test_image_processing_dpt.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...port is_torch_available, is_vision_available from transformers.testing_utils import require_torch, require_vision from transfo...

[View in documentation](test_image_processing_dpt.py_docs.md)

### `transformers.tests.models.beit.test_image_processing_beit.BeitImageProcessingTest.test_call_segmentation_maps`

Occurrences: 1

Context: ...lues.shape), [1, 3, 512, 672])      # Copied from transformers.tests.models.beit.test_image_processing_beit.BeitImageProcessingTest.test_call_segmentation_maps     def test_call_segmentation_maps(self):       ...

[View in documentation](test_image_processing_dpt.py_docs.md)

### `transformers.tests.models.beit.test_image_processing_beit.prepare_semantic_batch_inputs`

Occurrences: 1

Context: ... example["image"], example["map"]   # Copied from transformers.tests.models.beit.test_image_processing_beit.prepare_semantic_batch_inputs def prepare_semantic_batch_inputs():     ds = loa...

[View in documentation](test_image_processing_dpt.py_docs.md)

### `transformers.tests.models.beit.test_image_processing_beit.prepare_semantic_single_inputs`

Occurrences: 1

Context: ...     torchify=torchify,         )   # Copied from transformers.tests.models.beit.test_image_processing_beit.prepare_semantic_single_inputs def prepare_semantic_single_inputs():     ds = lo...

[View in documentation](test_image_processing_dpt.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...g_utils import require_torch, require_vision from transformers.utils import is_torchvision_available  from ...test_ima...

[View in documentation](test_image_processing_dpt.py_docs.md)

### `unittest`

Occurrences: 2

Context: ...ons and # limitations under the License.   import unittest  import numpy as np from datasets import load_dat...

[View in documentation](test_image_processing_dpt.py_docs.md)

