# Keywords: test_image_processing_superpoint.py

**File**: `tests/models/superpoint/test_image_processing_superpoint.py`
**Keywords extracted**: 69

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_image_processing_superpoint.py_docs.md)

### `ImageProcessingTestMixin`

Occurrences: 2

Context: ...able  from ...test_image_processing_common import ImageProcessingTestMixin, prepare_image_inputs   if is_torch_available(): ...

[View in documentation](test_image_processing_superpoint.py_docs.md)

### `SuperPointImageProcessingTest`

Occurrences: 1

Context: ...         )   @require_torch @require_vision class SuperPointImageProcessingTest(ImageProcessingTestMixin, unittest.TestCase):    ...

[View in documentation](test_image_processing_superpoint.py_docs.md)

### `SuperPointImageProcessingTester`

Occurrences: 2

Context: ...rmers import SuperPointImageProcessorFast   class SuperPointImageProcessingTester:     def __init__(         self,         parent, ...

[View in documentation](test_image_processing_superpoint.py_docs.md)

### `SuperPointImageProcessor`

Occurrences: 3

Context: ..._vision_available():     from transformers import SuperPointImageProcessor      if is_torchvision_available():         from ...

[View in documentation](test_image_processing_superpoint.py_docs.md)

### `SuperPointImageProcessorFast`

Occurrences: 2

Context: ...ion_available():         from transformers import SuperPointImageProcessorFast   class SuperPointImageProcessingTester:     def ...

[View in documentation](test_image_processing_superpoint.py_docs.md)

### `SuperPointKeypointDescriptionOutput`

Occurrences: 2

Context: ...mers.models.superpoint.modeling_superpoint import SuperPointKeypointDescriptionOutput  if is_vision_available():     from transformers ...

[View in documentation](test_image_processing_superpoint.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...ProcessingTest(ImageProcessingTestMixin, unittest.TestCase):     image_processing_class = SuperPointImagePro...

[View in documentation](test_image_processing_superpoint.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...   class SuperPointImageProcessingTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_image_processing_superpoint.py_docs.md)

### `all_above_zero`

Occurrences: 2

Context: ...= image_size[0]                 )                 all_above_zero = torch.all(keypoints[:, 0] >= 0) and torch.all(k...

[View in documentation](test_image_processing_superpoint.py_docs.md)

### `all_below_image_size`

Occurrences: 2

Context: ...ost_processed_output["keypoints"]                 all_below_image_size = torch.all(keypoints[:, 0] <= image_size[1]) and...

[View in documentation](test_image_processing_superpoint.py_docs.md)

### `batch_size`

Occurrences: 11

Context: ...f __init__(         self,         parent,         batch_size=7,         num_channels=3,         image_size=18,...

[View in documentation](test_image_processing_superpoint.py_docs.md)

### `check_post_processed_output`

Occurrences: 3

Context: ..._processing_keypoint_detection(self):         def check_post_processed_output(post_processed_output, image_size):             f...

[View in documentation](test_image_processing_superpoint.py_docs.md)

### `do_grayscale`

Occurrences: 6

Context: ...       do_resize=True,         size=None,         do_grayscale=True,     ):         size = size if size is not N...

[View in documentation](test_image_processing_superpoint.py_docs.md)

### `do_rescale`

Occurrences: 1

Context: ...       self.assertTrue(hasattr(image_processing, "do_rescale"))             self.assertTrue(hasattr(image_proc...

[View in documentation](test_image_processing_superpoint.py_docs.md)

### `do_resize`

Occurrences: 6

Context: ...esolution=30,         max_resolution=400,         do_resize=True,         size=None,         do_grayscale=Tru...

[View in documentation](test_image_processing_superpoint.py_docs.md)

### `equal_resolution`

Occurrences: 3

Context: ...size["width"]      def prepare_image_inputs(self, equal_resolution=False, numpify=False, torchify=False):         re...

[View in documentation](test_image_processing_superpoint.py_docs.md)

### `expected_output_image_shape`

Occurrences: 1

Context: ...grayscale": self.do_grayscale,         }      def expected_output_image_shape(self, images):         return self.num_channels, ...

[View in documentation](test_image_processing_superpoint.py_docs.md)

### `fast_image_processing_class`

Occurrences: 1

Context: ...eProcessor if is_vision_available() else None     fast_image_processing_class = SuperPointImageProcessorFast if is_torchvision_...

[View in documentation](test_image_processing_superpoint.py_docs.md)

### `from_dict`

Occurrences: 4

Context: ...         image_processor = image_processing_class.from_dict(self.image_processor_dict)             self.asser...

[View in documentation](test_image_processing_superpoint.py_docs.md)

### `hidden_states`

Occurrences: 1

Context: ...cores=scores, descriptors=descriptors, mask=mask, hidden_states=None         )   @require_torch @require_vision c...

[View in documentation](test_image_processing_superpoint.py_docs.md)

### `image_inputs`

Occurrences: 6

Context: ....from_dict(self.image_processor_dict)             image_inputs = self.image_processor_tester.prepare_image_input...

[View in documentation](test_image_processing_superpoint.py_docs.md)

### `image_processing`

Occurrences: 6

Context: ...g_class in self.image_processor_list:             image_processing = image_processing_class(**self.image_processor_d...

[View in documentation](test_image_processing_superpoint.py_docs.md)

### `image_processing_class`

Occurrences: 10

Context: ...ImageProcessingTestMixin, unittest.TestCase):     image_processing_class = SuperPointImageProcessor if is_vision_available...

[View in documentation](test_image_processing_superpoint.py_docs.md)

### `image_processor`

Occurrences: 10

Context: ...g_class in self.image_processor_list:             image_processor = image_processing_class.from_dict(self.image_pro...

[View in documentation](test_image_processing_superpoint.py_docs.md)

### `image_processor_dict`

Occurrences: 6

Context: ...mageProcessingTester(self)      @property     def image_processor_dict(self):         return self.image_processor_tester...

[View in documentation](test_image_processing_superpoint.py_docs.md)

### `image_processor_list`

Occurrences: 4

Context: ...self):         for image_processing_class in self.image_processor_list:             image_processing = image_processing_...

[View in documentation](test_image_processing_superpoint.py_docs.md)

### `image_processor_tester`

Occurrences: 5

Context: ...lf) -> None:         super().setUp()         self.image_processor_tester = SuperPointImageProcessingTester(self)      @pro...

[View in documentation](test_image_processing_superpoint.py_docs.md)

### `image_size`

Occurrences: 8

Context: ...    batch_size=7,         num_channels=3,         image_size=18,         min_resolution=30,         max_resolu...

[View in documentation](test_image_processing_superpoint.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...ch, require_vision from transformers.utils import is_torch_available, is_torchvision_available, is_vision_available  f...

[View in documentation](test_image_processing_superpoint.py_docs.md)

### `is_torchvision_available`

Occurrences: 3

Context: ...rom transformers.utils import is_torch_available, is_torchvision_available, is_vision_available  from ...test_image_processi...

[View in documentation](test_image_processing_superpoint.py_docs.md)

### `is_vision_available`

Occurrences: 3

Context: ...ort is_torch_available, is_torchvision_available, is_vision_available  from ...test_image_processing_common import Imag...

[View in documentation](test_image_processing_superpoint.py_docs.md)

### `max_number_keypoints`

Occurrences: 6

Context: ...int_detection_output(self, pixel_values):         max_number_keypoints = 50         batch_size = len(pixel_values)      ...

[View in documentation](test_image_processing_superpoint.py_docs.md)

### `max_resolution`

Occurrences: 5

Context: ...image_size=18,         min_resolution=30,         max_resolution=400,         do_resize=True,         size=None,  ...

[View in documentation](test_image_processing_superpoint.py_docs.md)

### `min_resolution`

Occurrences: 5

Context: ...   num_channels=3,         image_size=18,         min_resolution=30,         max_resolution=400,         do_resize...

[View in documentation](test_image_processing_superpoint.py_docs.md)

### `modeling_superpoint`

Occurrences: 1

Context: ...rt torch      from transformers.models.superpoint.modeling_superpoint import SuperPointKeypointDescriptionOutput  if is...

[View in documentation](test_image_processing_superpoint.py_docs.md)

### `num_channels`

Occurrences: 6

Context: ...lf,         parent,         batch_size=7,         num_channels=3,         image_size=18,         min_resolution=...

[View in documentation](test_image_processing_superpoint.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...ations under the License. import unittest  import numpy as np  from transformers.testing_utils import req...

[View in documentation](test_image_processing_superpoint.py_docs.md)

### `pixel_values`

Occurrences: 3

Context: ...      def prepare_keypoint_detection_output(self, pixel_values):         max_number_keypoints = 50         batch...

[View in documentation](test_image_processing_superpoint.py_docs.md)

### `post_process_keypoint_detection`

Occurrences: 2

Context: ...   tuple_post_processed_outputs = image_processor.post_process_keypoint_detection(outputs, tuple_image_sizes)              check_po...

[View in documentation](test_image_processing_superpoint.py_docs.md)

### `post_processed_output`

Occurrences: 7

Context: ...on(self):         def check_post_processed_output(post_processed_output, image_size):             for post_processed_outp...

[View in documentation](test_image_processing_superpoint.py_docs.md)

### `pre_processed_images`

Occurrences: 4

Context: ...ocessor_tester.prepare_image_inputs()             pre_processed_images = image_processor.preprocess(image_inputs)       ...

[View in documentation](test_image_processing_superpoint.py_docs.md)

### `prepare_image_inputs`

Occurrences: 5

Context: ...rocessing_common import ImageProcessingTestMixin, prepare_image_inputs   if is_torch_available():     import torch      ...

[View in documentation](test_image_processing_superpoint.py_docs.md)

### `prepare_image_processor_dict`

Occurrences: 2

Context: ...        self.do_grayscale = do_grayscale      def prepare_image_processor_dict(self):         return {             "do_resize": ...

[View in documentation](test_image_processing_superpoint.py_docs.md)

### `prepare_keypoint_detection_output`

Occurrences: 2

Context: ...            torchify=torchify,         )      def prepare_keypoint_detection_output(self, pixel_values):         max_number_keypoints...

[View in documentation](test_image_processing_superpoint.py_docs.md)

### `random_number_keypoints`

Occurrences: 8

Context: ...)         for i in range(batch_size):             random_number_keypoints = np.random.randint(0, max_number_keypoints)     ...

[View in documentation](test_image_processing_superpoint.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ...mpy as np  from transformers.testing_utils import require_torch, require_vision from transformers.utils import is...

[View in documentation](test_image_processing_superpoint.py_docs.md)

### `require_vision`

Occurrences: 2

Context: ... transformers.testing_utils import require_torch, require_vision from transformers.utils import is_torch_available...

[View in documentation](test_image_processing_superpoint.py_docs.md)

### `rescale_factor`

Occurrences: 1

Context: ...       self.assertTrue(hasattr(image_processing, "rescale_factor"))             self.assertTrue(hasattr(image_proc...

[View in documentation](test_image_processing_superpoint.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...images = image_processor.preprocess(image_inputs, return_tensors="pt")             outputs = self.image_processor_...

[View in documentation](test_image_processing_superpoint.py_docs.md)

### `setUp`

Occurrences: 2

Context: ... if is_torchvision_available() else None      def setUp(self) -> None:         super().setUp()         se...

[View in documentation](test_image_processing_superpoint.py_docs.md)

### `tensor_image_sizes`

Occurrences: 3

Context: ...rocessed_outputs, tuple_image_sizes)              tensor_image_sizes = torch.tensor([image.size for image in image_inp...

[View in documentation](test_image_processing_superpoint.py_docs.md)

### `tensor_post_processed_outputs`

Occurrences: 2

Context: ...e for image in image_inputs]).flip(1)             tensor_post_processed_outputs = image_processor.post_process_keypoint_detection...

[View in documentation](test_image_processing_superpoint.py_docs.md)

### `test_call_numpy_4_channels`

Occurrences: 1

Context: ...s supposed to return a grayscaled image")     def test_call_numpy_4_channels(self):         pass      def test_input_image_pro...

[View in documentation](test_image_processing_superpoint.py_docs.md)

### `test_image_processing`

Occurrences: 1

Context: ...or_tester.prepare_image_processor_dict()      def test_image_processing(self):         for image_processing_class in self...

[View in documentation](test_image_processing_superpoint.py_docs.md)

### `test_image_processing_common`

Occurrences: 1

Context: ...rchvision_available, is_vision_available  from ...test_image_processing_common import ImageProcessingTestMixin, prepare_image_in...

[View in documentation](test_image_processing_superpoint.py_docs.md)

### `test_image_processor_from_dict_with_kwargs`

Occurrences: 1

Context: ...sattr(image_processing, "do_grayscale"))      def test_image_processor_from_dict_with_kwargs(self):         for image_processing_class in self...

[View in documentation](test_image_processing_superpoint.py_docs.md)

### `test_input_image_properly_converted_to_grayscale`

Occurrences: 1

Context: ...all_numpy_4_channels(self):         pass      def test_input_image_properly_converted_to_grayscale(self):         for image_processing_class in self...

[View in documentation](test_image_processing_superpoint.py_docs.md)

### `test_post_processing_keypoint_detection`

Occurrences: 1

Context: ....] == image[2, ...]))      @require_torch     def test_post_processing_keypoint_detection(self):         def check_post_processed_output(po...

[View in documentation](test_image_processing_superpoint.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...t unittest  import numpy as np  from transformers.testing_utils import require_torch, require_vision from transfo...

[View in documentation](test_image_processing_superpoint.py_docs.md)

### `torch`

Occurrences: 16

Context: ...mage_inputs   if is_torch_available():     import torch      from transformers.models.superpoint.modeling...

[View in documentation](test_image_processing_superpoint.py_docs.md)

### `transformers`

Occurrences: 5

Context: ...icense. import unittest  import numpy as np  from transformers.testing_utils import require_torch, require_visio...

[View in documentation](test_image_processing_superpoint.py_docs.md)

### `transformers.models.superpoint.modeling_superpoint`

Occurrences: 1

Context: ... is_torch_available():     import torch      from transformers.models.superpoint.modeling_superpoint import SuperPointKeypointDescriptionOutput  if is...

[View in documentation](test_image_processing_superpoint.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...icense. import unittest  import numpy as np  from transformers.testing_utils import require_torch, require_vision from transfo...

[View in documentation](test_image_processing_superpoint.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...g_utils import require_torch, require_vision from transformers.utils import is_torch_available, is_torchvision_availab...

[View in documentation](test_image_processing_superpoint.py_docs.md)

### `tuple_image_sizes`

Occurrences: 3

Context: ...ction_output(**pre_processed_images)              tuple_image_sizes = [(image.size[0], image.size[1]) for image in im...

[View in documentation](test_image_processing_superpoint.py_docs.md)

### `tuple_post_processed_outputs`

Occurrences: 2

Context: ...e.size[1]) for image in image_inputs]             tuple_post_processed_outputs = image_processor.post_process_keypoint_detection...

[View in documentation](test_image_processing_superpoint.py_docs.md)

### `unittest`

Occurrences: 3

Context: ...sions and # limitations under the License. import unittest  import numpy as np  from transformers.testing_ut...

[View in documentation](test_image_processing_superpoint.py_docs.md)

