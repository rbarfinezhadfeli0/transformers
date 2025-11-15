# Keywords: test_image_processing_superglue.py

**File**: `tests/models/superglue/test_image_processing_superglue.py`
**Keywords extracted**: 116

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_image_processing_superglue.py_docs.md)

### `ImageProcessingTestMixin`

Occurrences: 2

Context: ...from ...test_image_processing_common import (     ImageProcessingTestMixin,     prepare_image_inputs, )   if is_torch_availa...

[View in documentation](test_image_processing_superglue.py_docs.md)

### `KeypointMatchingOutput`

Occurrences: 2

Context: ...ormers.models.superglue.modeling_superglue import KeypointMatchingOutput  if is_vision_available():     from transformers ...

[View in documentation](test_image_processing_superglue.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...image_processor_dict)             # create random PyTorch tensors             image_pairs = self.image_proc...

[View in documentation](test_image_processing_superglue.py_docs.md)

### `SuperGlue`

Occurrences: 3

Context: ...Processor combines images by pair to feed it into SuperGlue          # Initialize image_processing         fo...

[View in documentation](test_image_processing_superglue.py_docs.md)

### `SuperGlueImageProcessingTest`

Occurrences: 1

Context: ...es=scores)   @require_torch @require_vision class SuperGlueImageProcessingTest(ImageProcessingTestMixin, unittest.TestCase):    ...

[View in documentation](test_image_processing_superglue.py_docs.md)

### `SuperGlueImageProcessingTester`

Occurrences: 2

Context: ...tensor(size):     return torch.rand(size)   class SuperGlueImageProcessingTester:     def __init__(         self,         parent, ...

[View in documentation](test_image_processing_superglue.py_docs.md)

### `SuperGlueImageProcessor`

Occurrences: 5

Context: ..._vision_available():     from transformers import SuperGlueImageProcessor      if is_torchvision_available():         from ...

[View in documentation](test_image_processing_superglue.py_docs.md)

### `SuperGlueImageProcessorFast`

Occurrences: 2

Context: ...ion_available():         from transformers import SuperGlueImageProcessorFast   def random_array(size):     return np.random.ra...

[View in documentation](test_image_processing_superglue.py_docs.md)

### `SuperPointImageProcessor`

Occurrences: 1

Context: ...t": 42, "width": 42})      @unittest.skip(reason="SuperPointImageProcessor is always supposed to return a grayscaled image")...

[View in documentation](test_image_processing_superglue.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...ProcessingTest(ImageProcessingTestMixin, unittest.TestCase):     image_processing_class = SuperGlueImageProc...

[View in documentation](test_image_processing_superglue.py_docs.md)

### `ValueError`

Occurrences: 12

Context: ... batch_size=4)             with self.assertRaises(ValueError) as cm:                 image_processor.preproces...

[View in documentation](test_image_processing_superglue.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...)   class SuperGlueImageProcessingTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_image_processing_superglue.py_docs.md)

### `all_scores_different_from_minus_one`

Occurrences: 2

Context: ... self.assertTrue(all_above_zero1)                 all_scores_different_from_minus_one = torch.all(post_processed_output["matching_score...

[View in documentation](test_image_processing_superglue.py_docs.md)

### `batch_size`

Occurrences: 28

Context: ...f __init__(         self,         parent,         batch_size=6,         num_channels=3,         image_size=18,...

[View in documentation](test_image_processing_superglue.py_docs.md)

### `check_post_processed_output`

Occurrences: 3

Context: ...t_processing_keypoint_matching(self):         def check_post_processed_output(post_processed_output, image_pair_size):         ...

[View in documentation](test_image_processing_superglue.py_docs.md)

### `do_grayscale`

Occurrences: 6

Context: ...       do_resize=True,         size=None,         do_grayscale=True,     ):         size = size if size is not N...

[View in documentation](test_image_processing_superglue.py_docs.md)

### `do_rescale`

Occurrences: 1

Context: ...       self.assertTrue(hasattr(image_processing, "do_rescale"))             self.assertTrue(hasattr(image_proc...

[View in documentation](test_image_processing_superglue.py_docs.md)

### `do_resize`

Occurrences: 6

Context: ...esolution=30,         max_resolution=400,         do_resize=True,         size=None,         do_grayscale=Tru...

[View in documentation](test_image_processing_superglue.py_docs.md)

### `dummy_image`

Occurrences: 3

Context: ...of the image processors is not defined")          dummy_image = self.image_processor_tester.prepare_image_input...

[View in documentation](test_image_processing_superglue.py_docs.md)

### `dummy_images`

Occurrences: 3

Context: ...      # Create image pairs for speed test         dummy_images = self.image_processor_tester.prepare_image_input...

[View in documentation](test_image_processing_superglue.py_docs.md)

### `encoded_images`

Occurrences: 14

Context: ... 2)              # Test with 2 images             encoded_images = image_processing(image_pairs[0], return_tensors...

[View in documentation](test_image_processing_superglue.py_docs.md)

### `encoding_fast`

Occurrences: 2

Context: ...or_slow(dummy_image, return_tensors="pt")         encoding_fast = image_processor_fast(dummy_image, return_tensor...

[View in documentation](test_image_processing_superglue.py_docs.md)

### `encoding_slow`

Occurrences: 2

Context: ...ssing_class(**self.image_processor_dict)          encoding_slow = image_processor_slow(dummy_image, return_tensor...

[View in documentation](test_image_processing_superglue.py_docs.md)

### `equal_resolution`

Occurrences: 13

Context: ...size["width"]      def prepare_image_inputs(self, equal_resolution=False, numpify=False, torchify=False, pairs=True,...

[View in documentation](test_image_processing_superglue.py_docs.md)

### `expected_batch_size`

Occurrences: 8

Context: ...self.assertEqual(len(image_pair), 2)              expected_batch_size = int(self.image_processor_tester.batch_size / 2)...

[View in documentation](test_image_processing_superglue.py_docs.md)

### `expected_output_image_shape`

Occurrences: 22

Context: ...grayscale": self.do_grayscale,         }      def expected_output_image_shape(self, images):         return 2, self.num_channel...

[View in documentation](test_image_processing_superglue.py_docs.md)

### `fast_image_processing_class`

Occurrences: 7

Context: ...eProcessor if is_vision_available() else None     fast_image_processing_class = SuperGlueImageProcessorFast if is_torchvision_a...

[View in documentation](test_image_processing_superglue.py_docs.md)

### `fast_time`

Occurrences: 2

Context: ...r_fast(dummy_images, return_tensors="pt")         fast_time = time.time() - start_time          # Fast should...

[View in documentation](test_image_processing_superglue.py_docs.md)

### `from_dict`

Occurrences: 9

Context: ...         image_processor = image_processing_class.from_dict(self.image_processor_dict)             self.asser...

[View in documentation](test_image_processing_superglue.py_docs.md)

### `image_input`

Occurrences: 18

Context: ...rmat of lists in the input is correct             image_input = self.image_processor_tester.prepare_image_input...

[View in documentation](test_image_processing_superglue.py_docs.md)

### `image_inputs`

Occurrences: 15

Context: ...tch_size is not None else self.batch_size         image_inputs = prepare_image_inputs(             batch_size=ba...

[View in documentation](test_image_processing_superglue.py_docs.md)

### `image_pair`

Occurrences: 16

Context: ...mage_inputs, return_tensors="pt")             for image_pair in pre_processed_images["pixel_values"]:         ...

[View in documentation](test_image_processing_superglue.py_docs.md)

### `image_pair_size`

Occurrences: 2

Context: ...heck_post_processed_output(post_processed_output, image_pair_size):             for post_processed_output, (image_s...

[View in documentation](test_image_processing_superglue.py_docs.md)

### `image_pairs`

Occurrences: 30

Context: ...        # create random numpy tensors             image_pairs = self.image_processor_tester.prepare_image_input...

[View in documentation](test_image_processing_superglue.py_docs.md)

### `image_processed`

Occurrences: 10

Context: ...age_inputs(pairs=False, batch_size=2)             image_processed = image_processor.preprocess(image_input, return_...

[View in documentation](test_image_processing_superglue.py_docs.md)

### `image_processing`

Occurrences: 23

Context: ...g_class in self.image_processor_list:             image_processing = image_processing_class(**self.image_processor_d...

[View in documentation](test_image_processing_superglue.py_docs.md)

### `image_processing_class`

Occurrences: 32

Context: ...ImageProcessingTestMixin, unittest.TestCase):     image_processing_class = SuperGlueImageProcessor if is_vision_available(...

[View in documentation](test_image_processing_superglue.py_docs.md)

### `image_processor`

Occurrences: 31

Context: ...g_class in self.image_processor_list:             image_processor = image_processing_class.from_dict(self.image_pro...

[View in documentation](test_image_processing_superglue.py_docs.md)

### `image_processor_dict`

Occurrences: 20

Context: ...mageProcessingTester(self)      @property     def image_processor_dict(self):         return self.image_processor_tester...

[View in documentation](test_image_processing_superglue.py_docs.md)

### `image_processor_fast`

Occurrences: 4

Context: ...essing_class(**self.image_processor_dict)         image_processor_fast = self.fast_image_processing_class(**self.image_p...

[View in documentation](test_image_processing_superglue.py_docs.md)

### `image_processor_list`

Occurrences: 13

Context: ...self):         for image_processing_class in self.image_processor_list:             image_processing = image_processing_...

[View in documentation](test_image_processing_superglue.py_docs.md)

### `image_processor_slow`

Occurrences: 4

Context: ...s(equal_resolution=False, torchify=False)         image_processor_slow = self.image_processing_class(**self.image_proces...

[View in documentation](test_image_processing_superglue.py_docs.md)

### `image_processor_tester`

Occurrences: 34

Context: ...lf) -> None:         super().setUp()         self.image_processor_tester = SuperGlueImageProcessingTester(self)      @prop...

[View in documentation](test_image_processing_superglue.py_docs.md)

### `image_size`

Occurrences: 3

Context: ...    batch_size=6,         num_channels=3,         image_size=18,         min_resolution=30,         max_resolu...

[View in documentation](test_image_processing_superglue.py_docs.md)

### `input_image`

Occurrences: 3

Context: ...to run.")          torch.compiler.reset()         input_image = self.image_processor_tester.prepare_image_input...

[View in documentation](test_image_processing_superglue.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...   torch_device, ) from transformers.utils import is_torch_available, is_torchvision_available, is_vision_available  f...

[View in documentation](test_image_processing_superglue.py_docs.md)

### `is_torchvision_available`

Occurrences: 3

Context: ...rom transformers.utils import is_torch_available, is_torchvision_available, is_vision_available  from ...test_image_processi...

[View in documentation](test_image_processing_superglue.py_docs.md)

### `is_vision_available`

Occurrences: 3

Context: ...ort is_torch_available, is_torchvision_available, is_vision_available  from ...test_image_processing_common import (   ...

[View in documentation](test_image_processing_superglue.py_docs.md)

### `matching_scores`

Occurrences: 3

Context: ...(mask=mask, keypoints=keypoints, matches=matches, matching_scores=scores)   @require_torch @require_vision class Su...

[View in documentation](test_image_processing_superglue.py_docs.md)

### `max_number_keypoints`

Occurrences: 7

Context: ...oint_matching_output(self, pixel_values):         max_number_keypoints = 50         batch_size = len(pixel_values)      ...

[View in documentation](test_image_processing_superglue.py_docs.md)

### `max_resolution`

Occurrences: 5

Context: ...image_size=18,         min_resolution=30,         max_resolution=400,         do_resize=True,         size=None,  ...

[View in documentation](test_image_processing_superglue.py_docs.md)

### `mean_atol`

Occurrences: 1

Context: ...tput_compiled.pixel_values, atol=1e-4, rtol=1e-4, mean_atol=1e-5         ) ...

[View in documentation](test_image_processing_superglue.py_docs.md)

### `min_resolution`

Occurrences: 5

Context: ...   num_channels=3,         image_size=18,         min_resolution=30,         max_resolution=400,         do_resize...

[View in documentation](test_image_processing_superglue.py_docs.md)

### `modeling_superglue`

Occurrences: 1

Context: ...ort torch      from transformers.models.superglue.modeling_superglue import KeypointMatchingOutput  if is_vision_avail...

[View in documentation](test_image_processing_superglue.py_docs.md)

### `num_channels`

Occurrences: 6

Context: ...lf,         parent,         batch_size=6,         num_channels=3,         image_size=18,         min_resolution=...

[View in documentation](test_image_processing_superglue.py_docs.md)

### `numpy`

Occurrences: 3

Context: ... the License. import time import unittest  import numpy as np import pytest from packaging import version...

[View in documentation](test_image_processing_superglue.py_docs.md)

### `output_compiled`

Occurrences: 2

Context: ...(image_processor, mode="reduce-overhead")         output_compiled = image_processor(input_image, device=torch_devic...

[View in documentation](test_image_processing_superglue.py_docs.md)

### `output_eager`

Occurrences: 2

Context: ...essing_class(**self.image_processor_dict)         output_eager = image_processor(input_image, device=torch_devic...

[View in documentation](test_image_processing_superglue.py_docs.md)

### `packaging`

Occurrences: 1

Context: ...t unittest  import numpy as np import pytest from packaging import version from parameterized import paramete...

[View in documentation](test_image_processing_superglue.py_docs.md)

### `parameterized`

Occurrences: 4

Context: ... import pytest from packaging import version from parameterized import parameterized  from transformers.testing_u...

[View in documentation](test_image_processing_superglue.py_docs.md)

### `pixel_values`

Occurrences: 24

Context: ...s      def prepare_keypoint_matching_output(self, pixel_values):         max_number_keypoints = 50         batch...

[View in documentation](test_image_processing_superglue.py_docs.md)

### `post_process_keypoint_matching`

Occurrences: 2

Context: ...   tuple_post_processed_outputs = image_processor.post_process_keypoint_matching(outputs, tuple_image_sizes)              check_po...

[View in documentation](test_image_processing_superglue.py_docs.md)

### `post_processed_output`

Occurrences: 9

Context: ...ng(self):         def check_post_processed_output(post_processed_output, image_pair_size):             for post_processed...

[View in documentation](test_image_processing_superglue.py_docs.md)

### `pre_processed_images`

Occurrences: 7

Context: ...ocessor_tester.prepare_image_inputs()             pre_processed_images = image_processor(image_inputs, return_tensors="p...

[View in documentation](test_image_processing_superglue.py_docs.md)

### `prepare_image_inputs`

Occurrences: 24

Context: ...common import (     ImageProcessingTestMixin,     prepare_image_inputs, )   if is_torch_available():     import numpy as...

[View in documentation](test_image_processing_superglue.py_docs.md)

### `prepare_image_processor_dict`

Occurrences: 2

Context: ...        self.do_grayscale = do_grayscale      def prepare_image_processor_dict(self):         return {             "do_resize": ...

[View in documentation](test_image_processing_superglue.py_docs.md)

### `prepare_keypoint_matching_output`

Occurrences: 2

Context: ...inputs), 2)]         return image_inputs      def prepare_keypoint_matching_output(self, pixel_values):         max_number_keypoints...

[View in documentation](test_image_processing_superglue.py_docs.md)

### `pytest`

Occurrences: 2

Context: ...t time import unittest  import numpy as np import pytest from packaging import version from parameterized ...

[View in documentation](test_image_processing_superglue.py_docs.md)

### `random_array`

Occurrences: 14

Context: ...sformers import SuperGlueImageProcessorFast   def random_array(size):     return np.random.randint(255, size=siz...

[View in documentation](test_image_processing_superglue.py_docs.md)

### `random_number_matches`

Occurrences: 5

Context: ...dom.randint(10, max_number_keypoints)             random_number_matches = np.random.randint(5, min(random_number_keypoint...

[View in documentation](test_image_processing_superglue.py_docs.md)

### `random_tensor`

Occurrences: 5

Context: ...   return np.random.randint(255, size=size)   def random_tensor(size):     return torch.rand(size)   class SuperG...

[View in documentation](test_image_processing_superglue.py_docs.md)

### `require_torch`

Occurrences: 4

Context: ...zed  from transformers.testing_utils import (     require_torch,     require_torch_accelerator,     require_visio...

[View in documentation](test_image_processing_superglue.py_docs.md)

### `require_torch_accelerator`

Occurrences: 2

Context: ...ers.testing_utils import (     require_torch,     require_torch_accelerator,     require_vision,     slow,     torch_device, ...

[View in documentation](test_image_processing_superglue.py_docs.md)

### `require_vision`

Occurrences: 4

Context: ...require_torch,     require_torch_accelerator,     require_vision,     slow,     torch_device, ) from transformers....

[View in documentation](test_image_processing_superglue.py_docs.md)

### `rescale_factor`

Occurrences: 1

Context: ...       self.assertTrue(hasattr(image_processing, "rescale_factor"))             self.assertTrue(hasattr(image_proc...

[View in documentation](test_image_processing_superglue.py_docs.md)

### `return_tensors`

Occurrences: 28

Context: ...ocessed = image_processor.preprocess(image_input, return_tensors="pt")             self.assertEqual((1, 2, 3, 480,...

[View in documentation](test_image_processing_superglue.py_docs.md)

### `setUp`

Occurrences: 2

Context: ... if is_torchvision_available() else None      def setUp(self) -> None:         super().setUp()         se...

[View in documentation](test_image_processing_superglue.py_docs.md)

### `slow_time`

Occurrences: 2

Context: ...r_slow(dummy_images, return_tensors="pt")         slow_time = time.time() - start_time          # Time fast p...

[View in documentation](test_image_processing_superglue.py_docs.md)

### `start_time`

Occurrences: 4

Context: ...ssor_dict)          # Time slow processor         start_time = time.time()         for _ in range(10):        ...

[View in documentation](test_image_processing_superglue.py_docs.md)

### `tensor_image_sizes`

Occurrences: 3

Context: ...rocessed_outputs, tuple_image_sizes)              tensor_image_sizes = torch.tensor(                 [(image_pair[0].s...

[View in documentation](test_image_processing_superglue.py_docs.md)

### `tensor_post_processed_outputs`

Occurrences: 2

Context: ...n image_inputs]             ).flip(2)             tensor_post_processed_outputs = image_processor.post_process_keypoint_matching(...

[View in documentation](test_image_processing_superglue.py_docs.md)

### `test_call_numpy`

Occurrences: 1

Context: ... == image[2, ...])                     )      def test_call_numpy(self):         # Test overwritten because SuperGl...

[View in documentation](test_image_processing_superglue.py_docs.md)

### `test_call_numpy_4_channels`

Occurrences: 1

Context: ...s supposed to return a grayscaled image")     def test_call_numpy_4_channels(self):         pass      def test_number_and_form...

[View in documentation](test_image_processing_superglue.py_docs.md)

### `test_call_pil`

Occurrences: 1

Context: ...pairs, return_tensors="pt").pixel_values      def test_call_pil(self):         # Test overwritten because SuperGl...

[View in documentation](test_image_processing_superglue.py_docs.md)

### `test_call_pytorch`

Occurrences: 1

Context: ...pairs, return_tensors="pt").pixel_values      def test_call_pytorch(self):         # Test overwritten because SuperGl...

[View in documentation](test_image_processing_superglue.py_docs.md)

### `test_can_compile_fast_image_processor`

Occurrences: 1

Context: ...ision     @pytest.mark.torch_compile_test     def test_can_compile_fast_image_processor(self):         """Override the generic test since...

[View in documentation](test_image_processing_superglue.py_docs.md)

### `test_fast_image_processor`

Occurrences: 2

Context: ...if not self.test_slow_image_processor or not self.test_fast_image_processor:             self.skipTest(reason="Skipping slow/...

[View in documentation](test_image_processing_superglue.py_docs.md)

### `test_fast_is_faster_than_slow`

Occurrences: 1

Context: ...s test needs a more deep investigation.")     def test_fast_is_faster_than_slow(self):         """Override the generic test since...

[View in documentation](test_image_processing_superglue.py_docs.md)

### `test_image_processing`

Occurrences: 1

Context: ...or_tester.prepare_image_processor_dict()      def test_image_processing(self):         for image_processing_class in self...

[View in documentation](test_image_processing_superglue.py_docs.md)

### `test_image_processing_common`

Occurrences: 1

Context: ...rchvision_available, is_vision_available  from ...test_image_processing_common import (     ImageProcessingTestMixin,     prepar...

[View in documentation](test_image_processing_superglue.py_docs.md)

### `test_image_processor_from_dict_with_kwargs`

Occurrences: 1

Context: ...sattr(image_processing, "do_grayscale"))      def test_image_processor_from_dict_with_kwargs(self):         for image_processing_class in self...

[View in documentation](test_image_processing_superglue.py_docs.md)

### `test_image_processor_with_list_of_two_images`

Occurrences: 1

Context: ...pairs, return_tensors="pt").pixel_values      def test_image_processor_with_list_of_two_images(self):         for image_processing_class in self...

[View in documentation](test_image_processing_superglue.py_docs.md)

### `test_input_image_properly_converted_to_grayscale`

Occurrences: 1

Context: ...        image_processor(image_inputs[0])      def test_input_image_properly_converted_to_grayscale(self):         for image_processing_class in self...

[View in documentation](test_image_processing_superglue.py_docs.md)

### `test_input_images_properly_paired`

Occurrences: 1

Context: ...qual(ValueError, cm.exception.__class__)      def test_input_images_properly_paired(self):         for image_processing_class in self...

[View in documentation](test_image_processing_superglue.py_docs.md)

### `test_input_not_paired_images_raises_error`

Occurrences: 1

Context: ...ssed_images["pixel_values"].shape[1], 2)      def test_input_not_paired_images_raises_error(self):         for image_processing_class in self...

[View in documentation](test_image_processing_superglue.py_docs.md)

### `test_invalid_image_shape_in_input`

Occurrences: 1

Context: ...((1, 1, 3, 100, 200)),),         ],     )     def test_invalid_image_shape_in_input(self, image_input):         for image_processing_...

[View in documentation](test_image_processing_superglue.py_docs.md)

### `test_number_and_format_of_images_in_input`

Occurrences: 1

Context: ...all_numpy_4_channels(self):         pass      def test_number_and_format_of_images_in_input(self):         for image_processing_class in self...

[View in documentation](test_image_processing_superglue.py_docs.md)

### `test_post_processing_keypoint_matching`

Occurrences: 1

Context: ..._output_image_shape))      @require_torch     def test_post_processing_keypoint_matching(self):         def check_post_processed_output(po...

[View in documentation](test_image_processing_superglue.py_docs.md)

### `test_slow_fast_equivalence`

Occurrences: 1

Context: ...)      @require_vision     @require_torch     def test_slow_fast_equivalence(self):         if not self.test_slow_image_proces...

[View in documentation](test_image_processing_superglue.py_docs.md)

### `test_slow_image_processor`

Occurrences: 2

Context: ...oFTR requires image pairs."""         if not self.test_slow_image_processor or not self.test_fast_image_processor:           ...

[View in documentation](test_image_processing_superglue.py_docs.md)

### `test_valid_image_shape_in_input`

Occurrences: 1

Context: ...], (1, 2, 3, 480, 640)),         ],     )     def test_valid_image_shape_in_input(self, image_input, output):         for image_pro...

[View in documentation](test_image_processing_superglue.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...meterized import parameterized  from transformers.testing_utils import (     require_torch,     require_torch_acc...

[View in documentation](test_image_processing_superglue.py_docs.md)

### `time`

Occurrences: 9

Context: ...sions and # limitations under the License. import time import unittest  import numpy as np import pytest...

[View in documentation](test_image_processing_superglue.py_docs.md)

### `torch`

Occurrences: 32

Context: ...ch_available():     import numpy as np     import torch      from transformers.models.superglue.modeling_...

[View in documentation](test_image_processing_superglue.py_docs.md)

### `torch_compile_test`

Occurrences: 1

Context: ..._accelerator     @require_vision     @pytest.mark.torch_compile_test     def test_can_compile_fast_image_processor(sel...

[View in documentation](test_image_processing_superglue.py_docs.md)

### `torch_device`

Occurrences: 3

Context: ...ch_accelerator,     require_vision,     slow,     torch_device, ) from transformers.utils import is_torch_availa...

[View in documentation](test_image_processing_superglue.py_docs.md)

### `transformers`

Occurrences: 5

Context: ...ion from parameterized import parameterized  from transformers.testing_utils import (     require_torch,     req...

[View in documentation](test_image_processing_superglue.py_docs.md)

### `transformers.models.superglue.modeling_superglue`

Occurrences: 1

Context: ...    import numpy as np     import torch      from transformers.models.superglue.modeling_superglue import KeypointMatchingOutput  if is_vision_avail...

[View in documentation](test_image_processing_superglue.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...ion from parameterized import parameterized  from transformers.testing_utils import (     require_torch,     require_torch_acc...

[View in documentation](test_image_processing_superglue.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...equire_vision,     slow,     torch_device, ) from transformers.utils import is_torch_available, is_torchvision_availab...

[View in documentation](test_image_processing_superglue.py_docs.md)

### `tuple_image_sizes`

Occurrences: 3

Context: ...ching_output(**pre_processed_images)              tuple_image_sizes = [                 ((image_pair[0].size[0], imag...

[View in documentation](test_image_processing_superglue.py_docs.md)

### `tuple_post_processed_outputs`

Occurrences: 2

Context: ...ge_pair in image_inputs             ]             tuple_post_processed_outputs = image_processor.post_process_keypoint_matching(...

[View in documentation](test_image_processing_superglue.py_docs.md)

### `unittest`

Occurrences: 4

Context: ...limitations under the License. import time import unittest  import numpy as np import pytest from packaging ...

[View in documentation](test_image_processing_superglue.py_docs.md)

### `version`

Occurrences: 3

Context: ...t numpy as np import pytest from packaging import version from parameterized import parameterized  from tra...

[View in documentation](test_image_processing_superglue.py_docs.md)

