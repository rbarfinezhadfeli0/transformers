# Keywords: test_image_processing_eomt.py

**File**: `tests/models/eomt/test_image_processing_eomt.py`
**Keywords extracted**: 111

---

## Keyword Index

### `EomtForUniversalSegmentationOutput`

Occurrences: 2

Context: ...rom transformers.models.eomt.modeling_eomt import EomtForUniversalSegmentationOutput   class EomtImageProcessingTester:     def __init...

[View in documentation](test_image_processing_eomt.py_docs.md)

### `EomtImageProcessingTest`

Occurrences: 1

Context: ...map"][:2])   @require_torch @require_vision class EomtImageProcessingTest(ImageProcessingTestMixin, unittest.TestCase):    ...

[View in documentation](test_image_processing_eomt.py_docs.md)

### `EomtImageProcessingTester`

Occurrences: 2

Context: ...import EomtForUniversalSegmentationOutput   class EomtImageProcessingTester:     def __init__(         self,         parent, ...

[View in documentation](test_image_processing_eomt.py_docs.md)

### `EomtImageProcessor`

Occurrences: 2

Context: ...om PIL import Image      from transformers import EomtImageProcessor      if is_torchvision_available():         from ...

[View in documentation](test_image_processing_eomt.py_docs.md)

### `EomtImageProcessorFast`

Occurrences: 2

Context: ...ion_available():         from transformers import EomtImageProcessorFast     from transformers.models.eomt.modeling_eomt i...

[View in documentation](test_image_processing_eomt.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2025 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_image_processing_eomt.py_docs.md)

### `Image`

Occurrences: 4

Context: ...he License. """Testing suite for the PyTorch EoMT Image Processor."""  import unittest  import numpy as n...

[View in documentation](test_image_processing_eomt.py_docs.md)

### `ImageProcessingTestMixin`

Occurrences: 2

Context: ...able  from ...test_image_processing_common import ImageProcessingTestMixin, prepare_image_inputs from ...test_processing_com...

[View in documentation](test_image_processing_eomt.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch EoMT Image Processor."""  import unittest  import...

[View in documentation](test_image_processing_eomt.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...ProcessingTest(ImageProcessingTestMixin, unittest.TestCase):     image_processing_class = EomtImageProcessor...

[View in documentation](test_image_processing_eomt.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...Output   class EomtImageProcessingTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_image_processing_eomt.py_docs.md)

### `batch_size`

Occurrences: 9

Context: ...f __init__(         self,         parent,         batch_size=7,         num_channels=3,         min_resolution...

[View in documentation](test_image_processing_eomt.py_docs.md)

### `center_crop`

Occurrences: 1

Context: ...   reason="Skipping as do_center_crop is True and center_crop functions are not equivalent for fast and slow pr...

[View in documentation](test_image_processing_eomt.py_docs.md)

### `class_queries_logits`

Occurrences: 1

Context: ...m_queries, self.height, self.width)),             class_queries_logits=torch.randn((batch_size, self.num_queries, self.n...

[View in documentation](test_image_processing_eomt.py_docs.md)

### `datasets`

Occurrences: 1

Context: ...sor."""  import unittest  import numpy as np from datasets import load_dataset  from transformers.image_util...

[View in documentation](test_image_processing_eomt.py_docs.md)

### `do_center_crop`

Occurrences: 3

Context: ...         if hasattr(self.image_processor_tester, "do_center_crop") and self.image_processor_tester.do_center_crop:...

[View in documentation](test_image_processing_eomt.py_docs.md)

### `do_normalize`

Occurrences: 6

Context: ...     do_resize=True,         do_pad=True,         do_normalize=True,         image_mean=[0.5, 0.5, 0.5],        ...

[View in documentation](test_image_processing_eomt.py_docs.md)

### `do_pad`

Occurrences: 5

Context: ...       size=None,         do_resize=True,         do_pad=True,         do_normalize=True,         image_me...

[View in documentation](test_image_processing_eomt.py_docs.md)

### `do_rescale`

Occurrences: 1

Context: ...       self.assertTrue(hasattr(image_processing, "do_rescale"))             self.assertTrue(hasattr(image_proc...

[View in documentation](test_image_processing_eomt.py_docs.md)

### `do_resize`

Occurrences: 6

Context: ...   max_resolution=400,         size=None,         do_resize=True,         do_pad=True,         do_normalize=T...

[View in documentation](test_image_processing_eomt.py_docs.md)

### `do_split_image`

Occurrences: 1

Context: ....jpg"))          inputs = processor(images=image, do_split_image=True, return_tensors="pt")         patch_offsets ...

[View in documentation](test_image_processing_eomt.py_docs.md)

### `dummy_image`

Occurrences: 3

Context: ...of the image processors is not defined")          dummy_image, dummy_map = prepare_semantic_single_inputs()    ...

[View in documentation](test_image_processing_eomt.py_docs.md)

### `dummy_images`

Occurrences: 3

Context: ... fast and slow processors"             )          dummy_images, dummy_maps = prepare_semantic_batch_inputs()    ...

[View in documentation](test_image_processing_eomt.py_docs.md)

### `dummy_map`

Occurrences: 3

Context: ...processors is not defined")          dummy_image, dummy_map = prepare_semantic_single_inputs()          image...

[View in documentation](test_image_processing_eomt.py_docs.md)

### `dummy_maps`

Occurrences: 4

Context: ... processors"             )          dummy_images, dummy_maps = prepare_semantic_batch_inputs()          image_...

[View in documentation](test_image_processing_eomt.py_docs.md)

### `encoded_images`

Occurrences: 12

Context: ...             # Test not batched input             encoded_images = image_processing(image_inputs[0], return_tensor...

[View in documentation](test_image_processing_eomt.py_docs.md)

### `encoding_fast`

Occurrences: 4

Context: ...ion_maps=dummy_maps, return_tensors="pt")         encoding_fast = image_processor_fast(dummy_images, segmentation...

[View in documentation](test_image_processing_eomt.py_docs.md)

### `encoding_slow`

Occurrences: 4

Context: ...ssing_class(**self.image_processor_dict)          encoding_slow = image_processor_slow(dummy_images, segmentation...

[View in documentation](test_image_processing_eomt.py_docs.md)

### `equal_resolution`

Occurrences: 6

Context: ...ts,         )      def prepare_image_inputs(self, equal_resolution=False, numpify=False, torchify=False):         re...

[View in documentation](test_image_processing_eomt.py_docs.md)

### `expected_output_image_shape`

Occurrences: 12

Context: ...0], return_tensors="pt").pixel_values             expected_output_image_shape = (1, 3, 18, 18)             self.assertEqual(tup...

[View in documentation](test_image_processing_eomt.py_docs.md)

### `fast_image_processing_class`

Occurrences: 5

Context: ...eProcessor if is_vision_available() else None     fast_image_processing_class = EomtImageProcessorFast if is_torchvision_availa...

[View in documentation](test_image_processing_eomt.py_docs.md)

### `from_dict`

Occurrences: 2

Context: ...    image_processor = self.image_processing_class.from_dict(self.image_processor_dict)         self.assertEqu...

[View in documentation](test_image_processing_eomt.py_docs.md)

### `image_encoding_fast`

Occurrences: 4

Context: ...tion_maps=dummy_map, return_tensors="pt")         image_encoding_fast = image_processor_fast(dummy_image, segmentation_...

[View in documentation](test_image_processing_eomt.py_docs.md)

### `image_encoding_slow`

Occurrences: 4

Context: ...ssing_class(**self.image_processor_dict)          image_encoding_slow = image_processor_slow(dummy_image, segmentation_...

[View in documentation](test_image_processing_eomt.py_docs.md)

### `image_inputs`

Occurrences: 12

Context: ...        # create random numpy tensors             image_inputs = self.image_processor_tester.prepare_image_input...

[View in documentation](test_image_processing_eomt.py_docs.md)

### `image_mean`

Occurrences: 6

Context: ...  do_pad=True,         do_normalize=True,         image_mean=[0.5, 0.5, 0.5],         image_std=[0.5, 0.5, 0.5...

[View in documentation](test_image_processing_eomt.py_docs.md)

### `image_processing`

Occurrences: 19

Context: ...g_class in self.image_processor_list:             image_processing = image_processing_class(**self.image_processor_d...

[View in documentation](test_image_processing_eomt.py_docs.md)

### `image_processing_class`

Occurrences: 16

Context: ...ImageProcessingTestMixin, unittest.TestCase):     image_processing_class = EomtImageProcessor if is_vision_available() els...

[View in documentation](test_image_processing_eomt.py_docs.md)

### `image_processor`

Occurrences: 4

Context: ...ge_processor_from_dict_with_kwargs(self):         image_processor = self.image_processing_class.from_dict(self.imag...

[View in documentation](test_image_processing_eomt.py_docs.md)

### `image_processor_dict`

Occurrences: 14

Context: ...o_panoptic_eomt_large_640"      @property     def image_processor_dict(self):         return self.image_processor_tester...

[View in documentation](test_image_processing_eomt.py_docs.md)

### `image_processor_fast`

Occurrences: 4

Context: ...essing_class(**self.image_processor_dict)         image_processor_fast = self.fast_image_processing_class(**self.image_p...

[View in documentation](test_image_processing_eomt.py_docs.md)

### `image_processor_list`

Occurrences: 2

Context: ...self):         for image_processing_class in self.image_processor_list:             image_processing = image_processing_...

[View in documentation](test_image_processing_eomt.py_docs.md)

### `image_processor_slow`

Occurrences: 4

Context: ...y_map = prepare_semantic_single_inputs()          image_processor_slow = self.image_processing_class(**self.image_proces...

[View in documentation](test_image_processing_eomt.py_docs.md)

### `image_processor_tester`

Occurrences: 10

Context: ...setUp(self):         super().setUp()         self.image_processor_tester = EomtImageProcessingTester(self)         self.mo...

[View in documentation](test_image_processing_eomt.py_docs.md)

### `image_std`

Occurrences: 6

Context: ...True,         image_mean=[0.5, 0.5, 0.5],         image_std=[0.5, 0.5, 0.5],         num_labels=10,     ):   ...

[View in documentation](test_image_processing_eomt.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...m datasets import load_dataset  from transformers.image_utils import load_image from transformers.testing_utils...

[View in documentation](test_image_processing_eomt.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...ch, require_vision from transformers.utils import is_torch_available, is_torchvision_available, is_vision_available  f...

[View in documentation](test_image_processing_eomt.py_docs.md)

### `is_torchvision_available`

Occurrences: 3

Context: ...rom transformers.utils import is_torch_available, is_torchvision_available, is_vision_available  from ...test_image_processi...

[View in documentation](test_image_processing_eomt.py_docs.md)

### `is_vision_available`

Occurrences: 3

Context: ...ort is_torch_available, is_torchvision_available, is_vision_available  from ...test_image_processing_common import Imag...

[View in documentation](test_image_processing_eomt.py_docs.md)

### `load_dataset`

Occurrences: 3

Context: ...unittest  import numpy as np from datasets import load_dataset  from transformers.image_utils import load_image ...

[View in documentation](test_image_processing_eomt.py_docs.md)

### `load_image`

Occurrences: 4

Context: ...oad_dataset  from transformers.image_utils import load_image from transformers.testing_utils import require_to...

[View in documentation](test_image_processing_eomt.py_docs.md)

### `longest_edge`

Occurrences: 4

Context: ...e if size is not None else {"shortest_edge": 18, "longest_edge": 18}         self.do_normalize = do_normalize   ...

[View in documentation](test_image_processing_eomt.py_docs.md)

### `mask_labels`

Occurrences: 5

Context: ...         )          # Lets check whether 99.9% of mask_labels values match or not.         match_ratio = (image...

[View in documentation](test_image_processing_eomt.py_docs.md)

### `masks_queries_logits`

Occurrences: 1

Context: ...n EomtForUniversalSegmentationOutput(             masks_queries_logits=torch.randn((batch_size, self.num_queries, self.h...

[View in documentation](test_image_processing_eomt.py_docs.md)

### `match_ratio`

Occurrences: 4

Context: ...99.9% of mask_labels values match or not.         match_ratio = (image_encoding_slow.mask_labels[0] == image_en...

[View in documentation](test_image_processing_eomt.py_docs.md)

### `max_resolution`

Occurrences: 5

Context: ...um_channels=3,         min_resolution=30,         max_resolution=400,         size=None,         do_resize=True,  ...

[View in documentation](test_image_processing_eomt.py_docs.md)

### `min_resolution`

Occurrences: 5

Context: ...    batch_size=7,         num_channels=3,         min_resolution=30,         max_resolution=400,         size=None...

[View in documentation](test_image_processing_eomt.py_docs.md)

### `model_id`

Occurrences: 1

Context: ...er = EomtImageProcessingTester(self)         self.model_id = "tue-mps/coco_panoptic_eomt_large_640"      @pr...

[View in documentation](test_image_processing_eomt.py_docs.md)

### `modeling_eomt`

Occurrences: 1

Context: ...geProcessorFast     from transformers.models.eomt.modeling_eomt import EomtForUniversalSegmentationOutput   class...

[View in documentation](test_image_processing_eomt.py_docs.md)

### `num_channels`

Occurrences: 5

Context: ...lf,         parent,         batch_size=7,         num_channels=3,         min_resolution=30,         max_resolut...

[View in documentation](test_image_processing_eomt.py_docs.md)

### `num_classes`

Occurrences: 2

Context: ...ize = 2         self.num_queries = 3         self.num_classes = 2         self.height = 18         self.width =...

[View in documentation](test_image_processing_eomt.py_docs.md)

### `num_labels`

Occurrences: 5

Context: ... 0.5],         image_std=[0.5, 0.5, 0.5],         num_labels=10,     ):         self.parent = parent         s...

[View in documentation](test_image_processing_eomt.py_docs.md)

### `num_queries`

Occurrences: 3

Context: ...unctions         self.batch_size = 2         self.num_queries = 3         self.num_classes = 2         self.hei...

[View in documentation](test_image_processing_eomt.py_docs.md)

### `numpy`

Occurrences: 2

Context: ...EoMT Image Processor."""  import unittest  import numpy as np from datasets import load_dataset  from tra...

[View in documentation](test_image_processing_eomt.py_docs.md)

### `original_sizes`

Occurrences: 4

Context: ...odataset.org/val2017/000000039769.jpg"))          original_sizes = [image.size[::-1], image.size[::-1]]          #...

[View in documentation](test_image_processing_eomt.py_docs.md)

### `patch_offsets`

Occurrences: 6

Context: ...  def prepare_fake_eomt_outputs(self, batch_size, patch_offsets=None):         return EomtForUniversalSegmentatio...

[View in documentation](test_image_processing_eomt.py_docs.md)

### `pixel_values`

Occurrences: 15

Context: ..._processing(image_inputs[0], return_tensors="pt").pixel_values             expected_output_image_shape = (1, 3, ...

[View in documentation](test_image_processing_eomt.py_docs.md)

### `post_process_functions`

Occurrences: 1

Context: ...     self.image_std = image_std         # for the post_process_functions         self.batch_size = 2         self.num_quer...

[View in documentation](test_image_processing_eomt.py_docs.md)

### `post_process_instance_segmentation`

Occurrences: 1

Context: ..._eomt_outputs(2)         segmentation = processor.post_process_instance_segmentation(outputs, original_sizes)          self.assertTrue...

[View in documentation](test_image_processing_eomt.py_docs.md)

### `post_process_panoptic_segmentation`

Occurrences: 1

Context: ..._eomt_outputs(2)         segmentation = processor.post_process_panoptic_segmentation(outputs, original_sizes)          self.assertTrue...

[View in documentation](test_image_processing_eomt.py_docs.md)

### `post_process_semantic_segmentation`

Occurrences: 1

Context: ..., patch_offsets)         segmentation = processor.post_process_semantic_segmentation(outputs, target_sizes)          self.assertEqual(...

[View in documentation](test_image_processing_eomt.py_docs.md)

### `prepare_fake_eomt_outputs`

Occurrences: 4

Context: ..."num_labels": self.num_labels,         }      def prepare_fake_eomt_outputs(self, batch_size, patch_offsets=None):         re...

[View in documentation](test_image_processing_eomt.py_docs.md)

### `prepare_image_inputs`

Occurrences: 6

Context: ...rocessing_common import ImageProcessingTestMixin, prepare_image_inputs from ...test_processing_common import url_to_loca...

[View in documentation](test_image_processing_eomt.py_docs.md)

### `prepare_image_processor_dict`

Occurrences: 2

Context: ... 18         self.num_labels = num_labels      def prepare_image_processor_dict(self):         return {             "do_resize": ...

[View in documentation](test_image_processing_eomt.py_docs.md)

### `prepare_semantic_batch_inputs`

Occurrences: 2

Context: ...    return example["image"], example["map"]   def prepare_semantic_batch_inputs():     ds = load_dataset("hf-internal-testing/fix...

[View in documentation](test_image_processing_eomt.py_docs.md)

### `prepare_semantic_single_inputs`

Occurrences: 2

Context: ...y,             torchify=torchify,         )   def prepare_semantic_single_inputs():     ds = load_dataset("hf-internal-testing/fix...

[View in documentation](test_image_processing_eomt.py_docs.md)

### `require_torch`

Occurrences: 2

Context: ...load_image from transformers.testing_utils import require_torch, require_vision from transformers.utils import is...

[View in documentation](test_image_processing_eomt.py_docs.md)

### `require_vision`

Occurrences: 2

Context: ... transformers.testing_utils import require_torch, require_vision from transformers.utils import is_torch_available...

[View in documentation](test_image_processing_eomt.py_docs.md)

### `rescale_factor`

Occurrences: 1

Context: ...       self.assertTrue(hasattr(image_processing, "rescale_factor"))             self.assertTrue(hasattr(image_proc...

[View in documentation](test_image_processing_eomt.py_docs.md)

### `return_tensors`

Occurrences: 11

Context: ...ncoded_images = image_processing(image_inputs[0], return_tensors="pt").pixel_values             expected_output_im...

[View in documentation](test_image_processing_eomt.py_docs.md)

### `segmentation_maps`

Occurrences: 4

Context: ...encoding_slow = image_processor_slow(dummy_image, segmentation_maps=dummy_map, return_tensors="pt")         image_enc...

[View in documentation](test_image_processing_eomt.py_docs.md)

### `segments_info`

Occurrences: 4

Context: ...segmentation" in el)             self.assertTrue("segments_info" in el)             self.assertEqual(type(el["seg...

[View in documentation](test_image_processing_eomt.py_docs.md)

### `setUp`

Occurrences: 2

Context: ... if is_torchvision_available() else None      def setUp(self):         super().setUp()         self.image...

[View in documentation](test_image_processing_eomt.py_docs.md)

### `shortest_edge`

Occurrences: 4

Context: ...      self.size = size if size is not None else {"shortest_edge": 18, "longest_edge": 18}         self.do_normali...

[View in documentation](test_image_processing_eomt.py_docs.md)

### `target_sizes`

Occurrences: 2

Context: ... patch_offsets = inputs["patch_offsets"]          target_sizes = [image.size[::-1]]          # For semantic segm...

[View in documentation](test_image_processing_eomt.py_docs.md)

### `test_call_numpy`

Occurrences: 1

Context: ...e_processor.size, {"shortest_edge": 42})      def test_call_numpy(self):         for image_processing_class in self...

[View in documentation](test_image_processing_eomt.py_docs.md)

### `test_call_numpy_4_channels`

Occurrences: 1

Context: ...   @unittest.skip(reason="Not supported")     def test_call_numpy_4_channels(self):         pass      def test_call_pil(self):...

[View in documentation](test_image_processing_eomt.py_docs.md)

### `test_call_pil`

Occurrences: 1

Context: ...all_numpy_4_channels(self):         pass      def test_call_pil(self):         image_processing = self.image_proc...

[View in documentation](test_image_processing_eomt.py_docs.md)

### `test_call_pytorch`

Occurrences: 1

Context: ...ges.shape), expected_output_image_shape)      def test_call_pytorch(self):         image_processing = self.image_proc...

[View in documentation](test_image_processing_eomt.py_docs.md)

### `test_fast_image_processor`

Occurrences: 2

Context: ...if not self.test_slow_image_processor or not self.test_fast_image_processor:             self.skipTest(reason="Skipping slow/...

[View in documentation](test_image_processing_eomt.py_docs.md)

### `test_image_processing_common`

Occurrences: 1

Context: ...rchvision_available, is_vision_available  from ...test_image_processing_common import ImageProcessingTestMixin, prepare_image_in...

[View in documentation](test_image_processing_eomt.py_docs.md)

### `test_image_processor_from_dict_with_kwargs`

Occurrences: 1

Context: ...e(hasattr(image_processing, "resample"))      def test_image_processor_from_dict_with_kwargs(self):         image_processor = self.image_proce...

[View in documentation](test_image_processing_eomt.py_docs.md)

### `test_image_processor_properties`

Occurrences: 1

Context: ...or_tester.prepare_image_processor_dict()      def test_image_processor_properties(self):         for image_processing_class in self...

[View in documentation](test_image_processing_eomt.py_docs.md)

### `test_post_process_instance_segmentation`

Occurrences: 1

Context: ...on"].shape, (image.height, image.width))      def test_post_process_instance_segmentation(self):         processor = self.image_processing_...

[View in documentation](test_image_processing_eomt.py_docs.md)

### `test_post_process_panoptic_segmentation`

Occurrences: 1

Context: ...n[0].shape, (image.height, image.width))      def test_post_process_panoptic_segmentation(self):         processor = self.image_processing_...

[View in documentation](test_image_processing_eomt.py_docs.md)

### `test_post_process_semantic_segmentation`

Occurrences: 1

Context: ...nd fast image processors."             )      def test_post_process_semantic_segmentation(self):         processor = self.image_processing_...

[View in documentation](test_image_processing_eomt.py_docs.md)

### `test_processing_common`

Occurrences: 1

Context: ...ProcessingTestMixin, prepare_image_inputs from ...test_processing_common import url_to_local_path   if is_torch_available(...

[View in documentation](test_image_processing_eomt.py_docs.md)

### `test_slow_fast_equivalence`

Occurrences: 1

Context: ...ges.shape), expected_output_image_shape)      def test_slow_fast_equivalence(self):         if not self.test_slow_image_proces...

[View in documentation](test_image_processing_eomt.py_docs.md)

### `test_slow_fast_equivalence_batched`

Occurrences: 1

Context: ...between slow and fast image processor.")      def test_slow_fast_equivalence_batched(self):         if not self.test_slow_image_proces...

[View in documentation](test_image_processing_eomt.py_docs.md)

### `test_slow_image_processor`

Occurrences: 2

Context: ..._slow_fast_equivalence(self):         if not self.test_slow_image_processor or not self.test_fast_image_processor:           ...

[View in documentation](test_image_processing_eomt.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...s.image_utils import load_image from transformers.testing_utils import require_torch, require_vision from transfo...

[View in documentation](test_image_processing_eomt.py_docs.md)

### `torch`

Occurrences: 10

Context: ..._local_path   if is_torch_available():     import torch  if is_vision_available():     from PIL import Im...

[View in documentation](test_image_processing_eomt.py_docs.md)

### `transformers`

Occurrences: 6

Context: ...mpy as np from datasets import load_dataset  from transformers.image_utils import load_image from transformers.t...

[View in documentation](test_image_processing_eomt.py_docs.md)

### `transformers.image_utils`

Occurrences: 1

Context: ...mpy as np from datasets import load_dataset  from transformers.image_utils import load_image from transformers.testing_utils...

[View in documentation](test_image_processing_eomt.py_docs.md)

### `transformers.models.eomt.modeling_eomt`

Occurrences: 1

Context: ...ansformers import EomtImageProcessorFast     from transformers.models.eomt.modeling_eomt import EomtForUniversalSegmentationOutput   class...

[View in documentation](test_image_processing_eomt.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...m transformers.image_utils import load_image from transformers.testing_utils import require_torch, require_vision from transfo...

[View in documentation](test_image_processing_eomt.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...g_utils import require_torch, require_vision from transformers.utils import is_torch_available, is_torchvision_availab...

[View in documentation](test_image_processing_eomt.py_docs.md)

### `unittest`

Occurrences: 3

Context: ... for the PyTorch EoMT Image Processor."""  import unittest  import numpy as np from datasets import load_dat...

[View in documentation](test_image_processing_eomt.py_docs.md)

### `url_to_local_path`

Occurrences: 4

Context: ...mage_inputs from ...test_processing_common import url_to_local_path   if is_torch_available():     import torch  if i...

[View in documentation](test_image_processing_eomt.py_docs.md)

