# Keywords: test_image_processing_mobilenet_v2.py

**File**: `tests/models/mobilenet_v2/test_image_processing_mobilenet_v2.py`
**Keywords extracted**: 73

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2022 HuggingFace Inc. # # Licensed under the Apache License, Versi...

[View in documentation](test_image_processing_mobilenet_v2.py_docs.md)

### `ImageProcessingTestMixin`

Occurrences: 2

Context: ...able  from ...test_image_processing_common import ImageProcessingTestMixin, prepare_image_inputs from ...test_processing_com...

[View in documentation](test_image_processing_mobilenet_v2.py_docs.md)

### `MobileNetV2ImageProcessingTest`

Occurrences: 1

Context: ...map"][:2])   @require_torch @require_vision class MobileNetV2ImageProcessingTest(ImageProcessingTestMixin, unittest.TestCase):    ...

[View in documentation](test_image_processing_mobilenet_v2.py_docs.md)

### `MobileNetV2ImageProcessingTester`

Occurrences: 2

Context: ...mers import MobileNetV2ImageProcessorFast   class MobileNetV2ImageProcessingTester:     def __init__(         self,         parent, ...

[View in documentation](test_image_processing_mobilenet_v2.py_docs.md)

### `MobileNetV2ImageProcessor`

Occurrences: 2

Context: ..._vision_available():     from transformers import MobileNetV2ImageProcessor      if is_torchvision_available():         from ...

[View in documentation](test_image_processing_mobilenet_v2.py_docs.md)

### `MobileNetV2ImageProcessorFast`

Occurrences: 2

Context: ...ion_available():         from transformers import MobileNetV2ImageProcessorFast   class MobileNetV2ImageProcessingTester:     def...

[View in documentation](test_image_processing_mobilenet_v2.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...image_processor_dict)             # create random PyTorch tensors             image_inputs = self.image_pro...

[View in documentation](test_image_processing_mobilenet_v2.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...ProcessingTest(ImageProcessingTestMixin, unittest.TestCase):     image_processing_class = MobileNetV2ImagePr...

[View in documentation](test_image_processing_mobilenet_v2.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...  class MobileNetV2ImageProcessingTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_image_processing_mobilenet_v2.py_docs.md)

### `assert_close`

Occurrences: 1

Context: ...encoding_fast.pixel_values)         torch.testing.assert_close(encoding_slow.labels, encoding_fast.labels, atol=...

[View in documentation](test_image_processing_mobilenet_v2.py_docs.md)

### `batch_size`

Occurrences: 7

Context: ...f __init__(         self,         parent,         batch_size=7,         num_channels=3,         image_size=18,...

[View in documentation](test_image_processing_mobilenet_v2.py_docs.md)

### `crop_size`

Occurrences: 30

Context: ...  size=None,         do_center_crop=True,         crop_size=None,         do_reduce_labels=False,     ):     ...

[View in documentation](test_image_processing_mobilenet_v2.py_docs.md)

### `datasets`

Occurrences: 1

Context: ...ations under the License.   import unittest  from datasets import load_dataset  from transformers.image_util...

[View in documentation](test_image_processing_mobilenet_v2.py_docs.md)

### `do_center_crop`

Occurrences: 6

Context: ...       do_resize=True,         size=None,         do_center_crop=True,         crop_size=None,         do_reduce_l...

[View in documentation](test_image_processing_mobilenet_v2.py_docs.md)

### `do_reduce_labels`

Occurrences: 10

Context: ...center_crop=True,         crop_size=None,         do_reduce_labels=False,     ):         size = size if size is not ...

[View in documentation](test_image_processing_mobilenet_v2.py_docs.md)

### `do_resize`

Occurrences: 6

Context: ...esolution=30,         max_resolution=400,         do_resize=True,         size=None,         do_center_crop=T...

[View in documentation](test_image_processing_mobilenet_v2.py_docs.md)

### `dummy_image`

Occurrences: 3

Context: ...fined")          # Test with single image         dummy_image = load_image(url_to_local_path("http://images.coc...

[View in documentation](test_image_processing_mobilenet_v2.py_docs.md)

### `encoding_fast`

Occurrences: 5

Context: ...or_slow(dummy_image, return_tensors="pt")         encoding_fast = image_processor_fast(dummy_image, return_tensor...

[View in documentation](test_image_processing_mobilenet_v2.py_docs.md)

### `encoding_slow`

Occurrences: 5

Context: ...ssing_class(**self.image_processor_dict)          encoding_slow = image_processor_slow(dummy_image, return_tensor...

[View in documentation](test_image_processing_mobilenet_v2.py_docs.md)

### `equal_resolution`

Occurrences: 4

Context: ...size["width"]      def prepare_image_inputs(self, equal_resolution=False, numpify=False, torchify=False):         re...

[View in documentation](test_image_processing_mobilenet_v2.py_docs.md)

### `expected_output_image_shape`

Occurrences: 1

Context: ...abels": self.do_reduce_labels,         }      def expected_output_image_shape(self, images):         return self.num_channels, ...

[View in documentation](test_image_processing_mobilenet_v2.py_docs.md)

### `fast_image_processing_class`

Occurrences: 3

Context: ...eProcessor if is_vision_available() else None     fast_image_processing_class = MobileNetV2ImageProcessorFast if is_torchvision...

[View in documentation](test_image_processing_mobilenet_v2.py_docs.md)

### `from_dict`

Occurrences: 2

Context: ...         image_processor = image_processing_class.from_dict(self.image_processor_dict)             self.asser...

[View in documentation](test_image_processing_mobilenet_v2.py_docs.md)

### `image_inputs`

Occurrences: 4

Context: ...      # create random PyTorch tensors             image_inputs = self.image_processor_tester.prepare_image_input...

[View in documentation](test_image_processing_mobilenet_v2.py_docs.md)

### `image_processing`

Occurrences: 11

Context: ...all_segmentation_maps(self):         # Initialize image_processing         for image_processing_class in self.image_...

[View in documentation](test_image_processing_mobilenet_v2.py_docs.md)

### `image_processing_class`

Occurrences: 12

Context: ...ImageProcessingTestMixin, unittest.TestCase):     image_processing_class = MobileNetV2ImageProcessor if is_vision_availabl...

[View in documentation](test_image_processing_mobilenet_v2.py_docs.md)

### `image_processor`

Occurrences: 14

Context: ...g_class in self.image_processor_list:             image_processor = image_processing_class(**self.image_processor_d...

[View in documentation](test_image_processing_mobilenet_v2.py_docs.md)

### `image_processor_dict`

Occurrences: 8

Context: ...mageProcessingTester(self)      @property     def image_processor_dict(self):         return self.image_processor_tester...

[View in documentation](test_image_processing_mobilenet_v2.py_docs.md)

### `image_processor_fast`

Occurrences: 3

Context: ...essing_class(**self.image_processor_dict)         image_processor_fast = self.fast_image_processing_class(**self.image_p...

[View in documentation](test_image_processing_mobilenet_v2.py_docs.md)

### `image_processor_list`

Occurrences: 4

Context: ...self):         for image_processing_class in self.image_processor_list:             image_processor = image_processing_c...

[View in documentation](test_image_processing_mobilenet_v2.py_docs.md)

### `image_processor_slow`

Occurrences: 3

Context: ...codataset.org/val2017/000000039769.jpg"))         image_processor_slow = self.image_processing_class(**self.image_proces...

[View in documentation](test_image_processing_mobilenet_v2.py_docs.md)

### `image_processor_tester`

Occurrences: 25

Context: ...setUp(self):         super().setUp()         self.image_processor_tester = MobileNetV2ImageProcessingTester(self)      @pr...

[View in documentation](test_image_processing_mobilenet_v2.py_docs.md)

### `image_size`

Occurrences: 3

Context: ...    batch_size=7,         num_channels=3,         image_size=18,         min_resolution=30,         max_resolu...

[View in documentation](test_image_processing_mobilenet_v2.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...m datasets import load_dataset  from transformers.image_utils import load_image from transformers.testing_utils...

[View in documentation](test_image_processing_mobilenet_v2.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...ch, require_vision from transformers.utils import is_torch_available, is_torchvision_available, is_vision_available  f...

[View in documentation](test_image_processing_mobilenet_v2.py_docs.md)

### `is_torchvision_available`

Occurrences: 3

Context: ...rom transformers.utils import is_torch_available, is_torchvision_available, is_vision_available  from ...test_image_processi...

[View in documentation](test_image_processing_mobilenet_v2.py_docs.md)

### `is_vision_available`

Occurrences: 3

Context: ...ort is_torch_available, is_torchvision_available, is_vision_available  from ...test_image_processing_common import Imag...

[View in documentation](test_image_processing_mobilenet_v2.py_docs.md)

### `load_dataset`

Occurrences: 3

Context: ... License.   import unittest  from datasets import load_dataset  from transformers.image_utils import load_image ...

[View in documentation](test_image_processing_mobilenet_v2.py_docs.md)

### `load_image`

Occurrences: 2

Context: ...oad_dataset  from transformers.image_utils import load_image from transformers.testing_utils import require_to...

[View in documentation](test_image_processing_mobilenet_v2.py_docs.md)

### `max_resolution`

Occurrences: 5

Context: ...image_size=18,         min_resolution=30,         max_resolution=400,         do_resize=True,         size=None,  ...

[View in documentation](test_image_processing_mobilenet_v2.py_docs.md)

### `min_resolution`

Occurrences: 5

Context: ...   num_channels=3,         image_size=18,         min_resolution=30,         max_resolution=400,         do_resize...

[View in documentation](test_image_processing_mobilenet_v2.py_docs.md)

### `num_channels`

Occurrences: 10

Context: ...lf,         parent,         batch_size=7,         num_channels=3,         image_size=18,         min_resolution=...

[View in documentation](test_image_processing_mobilenet_v2.py_docs.md)

### `pixel_values`

Occurrences: 8

Context: ...      self.assertEqual(                 encoding["pixel_values"].shape,                 (                     1,...

[View in documentation](test_image_processing_mobilenet_v2.py_docs.md)

### `prepare_image_inputs`

Occurrences: 4

Context: ...rocessing_common import ImageProcessingTestMixin, prepare_image_inputs from ...test_processing_common import url_to_loca...

[View in documentation](test_image_processing_mobilenet_v2.py_docs.md)

### `prepare_image_processor_dict`

Occurrences: 2

Context: ...self.do_reduce_labels = do_reduce_labels      def prepare_image_processor_dict(self):         return {             "do_resize": ...

[View in documentation](test_image_processing_mobilenet_v2.py_docs.md)

### `prepare_semantic_batch_inputs`

Occurrences: 2

Context: ...    return example["image"], example["map"]   def prepare_semantic_batch_inputs():     ds = load_dataset("hf-internal-testing/fix...

[View in documentation](test_image_processing_mobilenet_v2.py_docs.md)

### `prepare_semantic_single_inputs`

Occurrences: 4

Context: ...y,             torchify=torchify,         )   def prepare_semantic_single_inputs():     ds = load_dataset("hf-internal-testing/fix...

[View in documentation](test_image_processing_mobilenet_v2.py_docs.md)

### `require_torch`

Occurrences: 2

Context: ...load_image from transformers.testing_utils import require_torch, require_vision from transformers.utils import is...

[View in documentation](test_image_processing_mobilenet_v2.py_docs.md)

### `require_vision`

Occurrences: 2

Context: ... transformers.testing_utils import require_torch, require_vision from transformers.utils import is_torch_available...

[View in documentation](test_image_processing_mobilenet_v2.py_docs.md)

### `return_tensors`

Occurrences: 10

Context: ...ding = image_processing(image_inputs[0], maps[0], return_tensors="pt")             self.assertEqual(              ...

[View in documentation](test_image_processing_mobilenet_v2.py_docs.md)

### `segmentation_map`

Occurrences: 5

Context: ...not batched input (PIL images)             image, segmentation_map = prepare_semantic_single_inputs()              e...

[View in documentation](test_image_processing_mobilenet_v2.py_docs.md)

### `segmentation_maps`

Occurrences: 2

Context: ...st batched input (PIL images)             images, segmentation_maps = prepare_semantic_batch_inputs()              en...

[View in documentation](test_image_processing_mobilenet_v2.py_docs.md)

### `setUp`

Occurrences: 2

Context: ... if is_torchvision_available() else None      def setUp(self):         super().setUp()         self.image...

[View in documentation](test_image_processing_mobilenet_v2.py_docs.md)

### `shortest_edge`

Occurrences: 3

Context: ...):         size = size if size is not None else {"shortest_edge": 20}         crop_size = crop_size if crop_size ...

[View in documentation](test_image_processing_mobilenet_v2.py_docs.md)

### `test_call_segmentation_maps`

Occurrences: 1

Context: ...(image_processor.do_reduce_labels, True)      def test_call_segmentation_maps(self):         # Initialize image_processing     ...

[View in documentation](test_image_processing_mobilenet_v2.py_docs.md)

### `test_fast_image_processor`

Occurrences: 1

Context: ...if not self.test_slow_image_processor or not self.test_fast_image_processor:             self.skipTest(reason="Skipping slow/...

[View in documentation](test_image_processing_mobilenet_v2.py_docs.md)

### `test_image_processing_common`

Occurrences: 1

Context: ...rchvision_available, is_vision_available  from ...test_image_processing_common import ImageProcessingTestMixin, prepare_image_in...

[View in documentation](test_image_processing_mobilenet_v2.py_docs.md)

### `test_image_processor_from_dict_with_kwargs`

Occurrences: 1

Context: ...tr(image_processor, "do_reduce_labels"))      def test_image_processor_from_dict_with_kwargs(self):         for image_processing_class in self...

[View in documentation](test_image_processing_mobilenet_v2.py_docs.md)

### `test_image_processor_properties`

Occurrences: 1

Context: ...or_tester.prepare_image_processor_dict()      def test_image_processor_properties(self):         for image_processing_class in self...

[View in documentation](test_image_processing_mobilenet_v2.py_docs.md)

### `test_processing_common`

Occurrences: 1

Context: ...ProcessingTestMixin, prepare_image_inputs from ...test_processing_common import url_to_local_path   if is_torch_available(...

[View in documentation](test_image_processing_mobilenet_v2.py_docs.md)

### `test_reduce_labels`

Occurrences: 1

Context: ...(encoding["labels"].max().item() <= 255)      def test_reduce_labels(self):         # Initialize image_processing     ...

[View in documentation](test_image_processing_mobilenet_v2.py_docs.md)

### `test_slow_fast_equivalence`

Occurrences: 1

Context: ...(encoding["labels"].max().item() <= 255)      def test_slow_fast_equivalence(self):         if not self.test_slow_image_proces...

[View in documentation](test_image_processing_mobilenet_v2.py_docs.md)

### `test_slow_image_processor`

Occurrences: 1

Context: ..._slow_fast_equivalence(self):         if not self.test_slow_image_processor or not self.test_fast_image_processor:           ...

[View in documentation](test_image_processing_mobilenet_v2.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...s.image_utils import load_image from transformers.testing_utils import require_torch, require_vision from transfo...

[View in documentation](test_image_processing_mobilenet_v2.py_docs.md)

### `torch`

Occurrences: 8

Context: ..._local_path   if is_torch_available():     import torch  if is_vision_available():     from transformers ...

[View in documentation](test_image_processing_mobilenet_v2.py_docs.md)

### `transformers`

Occurrences: 5

Context: ...unittest  from datasets import load_dataset  from transformers.image_utils import load_image from transformers.t...

[View in documentation](test_image_processing_mobilenet_v2.py_docs.md)

### `transformers.image_utils`

Occurrences: 1

Context: ...unittest  from datasets import load_dataset  from transformers.image_utils import load_image from transformers.testing_utils...

[View in documentation](test_image_processing_mobilenet_v2.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...m transformers.image_utils import load_image from transformers.testing_utils import require_torch, require_vision from transfo...

[View in documentation](test_image_processing_mobilenet_v2.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...g_utils import require_torch, require_vision from transformers.utils import is_torch_available, is_torchvision_availab...

[View in documentation](test_image_processing_mobilenet_v2.py_docs.md)

### `unittest`

Occurrences: 2

Context: ...ons and # limitations under the License.   import unittest  from datasets import load_dataset  from transfor...

[View in documentation](test_image_processing_mobilenet_v2.py_docs.md)

### `url_to_local_path`

Occurrences: 2

Context: ...mage_inputs from ...test_processing_common import url_to_local_path   if is_torch_available():     import torch  if i...

[View in documentation](test_image_processing_mobilenet_v2.py_docs.md)

