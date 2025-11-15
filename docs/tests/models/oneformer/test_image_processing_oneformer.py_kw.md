# Keywords: test_image_processing_oneformer.py

**File**: `tests/models/oneformer/test_image_processing_oneformer.py`
**Keywords extracted**: 138

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2022 HuggingFace Inc. # # Licensed under the Apache License, Versi...

[View in documentation](test_image_processing_oneformer.py_docs.md)

### `Image`

Occurrences: 4

Context: ...ut  if is_vision_available():     from PIL import Image   class OneFormerImageProcessorTester:     def __...

[View in documentation](test_image_processing_oneformer.py_docs.md)

### `ImageProcessingTestMixin`

Occurrences: 2

Context: ...able  from ...test_image_processing_common import ImageProcessingTestMixin, prepare_image_inputs   if is_torch_available(): ...

[View in documentation](test_image_processing_oneformer.py_docs.md)

### `OneFormerForUniversalSegmentationOutput`

Occurrences: 2

Context: ...ormers.models.oneformer.modeling_oneformer import OneFormerForUniversalSegmentationOutput  if is_vision_available():     from PIL import Im...

[View in documentation](test_image_processing_oneformer.py_docs.md)

### `OneFormerImageProcessingTest`

Occurrences: 1

Context: ...map"][:2])   @require_torch @require_vision class OneFormerImageProcessingTest(ImageProcessingTestMixin, unittest.TestCase):    ...

[View in documentation](test_image_processing_oneformer.py_docs.md)

### `OneFormerImageProcessor`

Occurrences: 3

Context: ...ion_available():         from transformers import OneFormerImageProcessor      if is_torchvision_available():         from ...

[View in documentation](test_image_processing_oneformer.py_docs.md)

### `OneFormerImageProcessorFast`

Occurrences: 2

Context: ...ion_available():         from transformers import OneFormerImageProcessorFast         from transformers.models.oneformer.image_...

[View in documentation](test_image_processing_oneformer.py_docs.md)

### `OneFormerImageProcessorTester`

Occurrences: 2

Context: ...on_available():     from PIL import Image   class OneFormerImageProcessorTester:     def __init__(         self,         parent, ...

[View in documentation](test_image_processing_oneformer.py_docs.md)

### `TemporaryDirectory`

Occurrences: 1

Context: ...f.image_processor_list:             with tempfile.TemporaryDirectory() as tmpdirname:                 metadata_path = ...

[View in documentation](test_image_processing_oneformer.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...ProcessingTest(ImageProcessingTestMixin, unittest.TestCase):     image_processing_class = OneFormerImageProc...

[View in documentation](test_image_processing_oneformer.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...ge   class OneFormerImageProcessorTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_image_processing_oneformer.py_docs.md)

### `batch_size`

Occurrences: 15

Context: ...f __init__(         self,         parent,         batch_size=7,         num_channels=3,         min_resolution...

[View in documentation](test_image_processing_oneformer.py_docs.md)

### `binary_mask_to_rle`

Occurrences: 2

Context: ...odels.oneformer.image_processing_oneformer import binary_mask_to_rle, prepare_metadata         from transformers.model...

[View in documentation](test_image_processing_oneformer.py_docs.md)

### `center_crop`

Occurrences: 1

Context: ...   reason="Skipping as do_center_crop is True and center_crop functions are not equivalent for fast and slow pr...

[View in documentation](test_image_processing_oneformer.py_docs.md)

### `class_info`

Occurrences: 3

Context: ...):         # Create a temporary json file         class_info = {             "0": {"isthing": 0, "name": "foo"...

[View in documentation](test_image_processing_oneformer.py_docs.md)

### `class_info_file`

Occurrences: 10

Context: ...     repo_path="shi-labs/oneformer_demo",         class_info_file="ade20k_panoptic.json",         num_text=10,     ...

[View in documentation](test_image_processing_oneformer.py_docs.md)

### `class_label`

Occurrences: 2

Context: ...ck the batch_size                 for mask_label, class_label, text_input in zip(mask_labels, class_labels, tex...

[View in documentation](test_image_processing_oneformer.py_docs.md)

### `class_label_fast`

Occurrences: 4

Context: ...w, mask_label_fast)         for class_label_slow, class_label_fast in zip(             image_encoding_slow.class_lab...

[View in documentation](test_image_processing_oneformer.py_docs.md)

### `class_label_slow`

Occurrences: 4

Context: ...nce(mask_label_slow, mask_label_fast)         for class_label_slow, class_label_fast in zip(             image_encod...

[View in documentation](test_image_processing_oneformer.py_docs.md)

### `class_labels`

Occurrences: 7

Context: ...sk_labels = inputs["mask_labels"]                 class_labels = inputs["class_labels"]                 pixel_va...

[View in documentation](test_image_processing_oneformer.py_docs.md)

### `class_queries_logits`

Occurrences: 1

Context: ...tput(             # +1 for null class             class_queries_logits=torch.randn((self.batch_size, self.num_queries, s...

[View in documentation](test_image_processing_oneformer.py_docs.md)

### `comm_get_image_processor_inputs`

Occurrences: 2

Context: ...tr(image_processor, "do_reduce_labels"))      def comm_get_image_processor_inputs(         self, with_segmentation_maps=False, is_i...

[View in documentation](test_image_processing_oneformer.py_docs.md)

### `common`

Occurrences: 5

Context: ...st_call_with_segmentation_maps(self):         def common(is_instance_map=False, segmentation_type=None):  ...

[View in documentation](test_image_processing_oneformer.py_docs.md)

### `config_dict`

Occurrences: 4

Context: ...        json.dump(class_info, f)                  config_dict = self.image_processor_dict                 confi...

[View in documentation](test_image_processing_oneformer.py_docs.md)

### `datasets`

Occurrences: 1

Context: ...tempfile import unittest  import numpy as np from datasets import load_dataset  from transformers.testing_ut...

[View in documentation](test_image_processing_oneformer.py_docs.md)

### `do_center_crop`

Occurrences: 3

Context: ...         if hasattr(self.image_processor_tester, "do_center_crop") and self.image_processor_tester.do_center_crop:...

[View in documentation](test_image_processing_oneformer.py_docs.md)

### `do_normalize`

Occurrences: 6

Context: ...       size=None,         do_resize=True,         do_normalize=True,         image_mean=[0.5, 0.5, 0.5],        ...

[View in documentation](test_image_processing_oneformer.py_docs.md)

### `do_reduce_labels`

Occurrences: 6

Context: ...d=[0.5, 0.5, 0.5],         num_labels=10,         do_reduce_labels=False,         ignore_index=255,         repo_pat...

[View in documentation](test_image_processing_oneformer.py_docs.md)

### `do_resize`

Occurrences: 7

Context: ...   max_resolution=400,         size=None,         do_resize=True,         do_normalize=True,         image_me...

[View in documentation](test_image_processing_oneformer.py_docs.md)

### `dummy_image`

Occurrences: 3

Context: ...of the image processors is not defined")          dummy_image, dummy_map = prepare_semantic_single_inputs()    ...

[View in documentation](test_image_processing_oneformer.py_docs.md)

### `dummy_images`

Occurrences: 5

Context: ... fast and slow processors"             )          dummy_images, dummy_maps = prepare_semantic_batch_inputs()    ...

[View in documentation](test_image_processing_oneformer.py_docs.md)

### `dummy_map`

Occurrences: 3

Context: ...processors is not defined")          dummy_image, dummy_map = prepare_semantic_single_inputs()          image...

[View in documentation](test_image_processing_oneformer.py_docs.md)

### `dummy_maps`

Occurrences: 3

Context: ... processors"             )          dummy_images, dummy_maps = prepare_semantic_batch_inputs()          image_...

[View in documentation](test_image_processing_oneformer.py_docs.md)

### `encoding_fast`

Occurrences: 6

Context: ...           return_tensors="pt",         )         encoding_fast = image_processor_fast(             dummy_images,...

[View in documentation](test_image_processing_oneformer.py_docs.md)

### `encoding_slow`

Occurrences: 6

Context: ...ssing_class(**self.image_processor_dict)          encoding_slow = image_processor_slow(             dummy_images,...

[View in documentation](test_image_processing_oneformer.py_docs.md)

### `equal_resolution`

Occurrences: 4

Context: ...height, width      def prepare_image_inputs(self, equal_resolution=False, numpify=False, torchify=False):         re...

[View in documentation](test_image_processing_oneformer.py_docs.md)

### `expected_height`

Occurrences: 7

Context: ...ge.shape[2]             if w < h:                 expected_height = int(self.size["shortest_edge"] * h / w)        ...

[View in documentation](test_image_processing_oneformer.py_docs.md)

### `expected_output_image_shape`

Occurrences: 1

Context: ...es, self.height, self.width)),         )      def expected_output_image_shape(self, images):         height, width = self.get_e...

[View in documentation](test_image_processing_oneformer.py_docs.md)

### `expected_values`

Occurrences: 4

Context: ....size["shortest_edge"]          else:             expected_values = []             for image in image_inputs:      ...

[View in documentation](test_image_processing_oneformer.py_docs.md)

### `expected_width`

Occurrences: 7

Context: ...lf.size["shortest_edge"] * h / w)                 expected_width = self.size["shortest_edge"]             elif w >...

[View in documentation](test_image_processing_oneformer.py_docs.md)

### `fake_binary_mask`

Occurrences: 5

Context: ...)      def test_binary_mask_to_rle(self):         fake_binary_mask = np.zeros((20, 50))         fake_binary_mask[0, ...

[View in documentation](test_image_processing_oneformer.py_docs.md)

### `fast_image_processing_class`

Occurrences: 5

Context: ...ailable() and is_torch_available()) else None     fast_image_processing_class = OneFormerImageProcessorFast if is_torchvision_a...

[View in documentation](test_image_processing_oneformer.py_docs.md)

### `feature_extractor`

Occurrences: 3

Context: ...g_class in self.image_processor_list:             feature_extractor = image_processing_class(                 num_lab...

[View in documentation](test_image_processing_oneformer.py_docs.md)

### `get_expected_values`

Occurrences: 3

Context: ...    "num_text": self.num_text,         }      def get_expected_values(self, image_inputs, batched=False):         """  ...

[View in documentation](test_image_processing_oneformer.py_docs.md)

### `get_fake_oneformer_outputs`

Occurrences: 4

Context: ...  return expected_height, expected_width      def get_fake_oneformer_outputs(self):         return OneFormerForUniversalSegmen...

[View in documentation](test_image_processing_oneformer.py_docs.md)

### `ignore_index`

Occurrences: 6

Context: ...abels=10,         do_reduce_labels=False,         ignore_index=255,         repo_path="shi-labs/oneformer_demo",...

[View in documentation](test_image_processing_oneformer.py_docs.md)

### `image_encoding_fast`

Occurrences: 6

Context: ...tion_maps=dummy_map, return_tensors="pt")         image_encoding_fast = image_processor_fast(dummy_image, segmentation_...

[View in documentation](test_image_processing_oneformer.py_docs.md)

### `image_encoding_slow`

Occurrences: 6

Context: ...ssing_class(**self.image_processor_dict)          image_encoding_slow = image_processor_slow(dummy_image, segmentation_...

[View in documentation](test_image_processing_oneformer.py_docs.md)

### `image_inputs`

Occurrences: 7

Context: ...ext,         }      def get_expected_values(self, image_inputs, batched=False):         """         This functio...

[View in documentation](test_image_processing_oneformer.py_docs.md)

### `image_mean`

Occurrences: 6

Context: ...o_resize=True,         do_normalize=True,         image_mean=[0.5, 0.5, 0.5],         image_std=[0.5, 0.5, 0.5...

[View in documentation](test_image_processing_oneformer.py_docs.md)

### `image_processing_class`

Occurrences: 20

Context: ...ImageProcessingTestMixin, unittest.TestCase):     image_processing_class = OneFormerImageProcessor if (is_vision_available...

[View in documentation](test_image_processing_oneformer.py_docs.md)

### `image_processing_oneformer`

Occurrences: 1

Context: ...orFast         from transformers.models.oneformer.image_processing_oneformer import binary_mask_to_rle, prepare_metadata      ...

[View in documentation](test_image_processing_oneformer.py_docs.md)

### `image_processor`

Occurrences: 21

Context: ...g_class in self.image_processor_list:             image_processor = image_processing_class(**self.image_processor_d...

[View in documentation](test_image_processing_oneformer.py_docs.md)

### `image_processor_dict`

Occurrences: 8

Context: ...ImageProcessorTester(self)      @property     def image_processor_dict(self):         return self.image_processor_tester...

[View in documentation](test_image_processing_oneformer.py_docs.md)

### `image_processor_fast`

Occurrences: 4

Context: ...essing_class(**self.image_processor_dict)         image_processor_fast = self.fast_image_processing_class(**self.image_p...

[View in documentation](test_image_processing_oneformer.py_docs.md)

### `image_processor_list`

Occurrences: 6

Context: ...self):         for image_processing_class in self.image_processor_list:             image_processor = image_processing_c...

[View in documentation](test_image_processing_oneformer.py_docs.md)

### `image_processor_slow`

Occurrences: 4

Context: ...y_map = prepare_semantic_single_inputs()          image_processor_slow = self.image_processing_class(**self.image_proces...

[View in documentation](test_image_processing_oneformer.py_docs.md)

### `image_processor_tester`

Occurrences: 28

Context: ...setUp(self):         super().setUp()         self.image_processor_tester = OneFormerImageProcessorTester(self)      @prope...

[View in documentation](test_image_processing_oneformer.py_docs.md)

### `image_std`

Occurrences: 6

Context: ...True,         image_mean=[0.5, 0.5, 0.5],         image_std=[0.5, 0.5, 0.5],         num_labels=10,         d...

[View in documentation](test_image_processing_oneformer.py_docs.md)

### `instance_id_to_semantic_id`

Occurrences: 4

Context: ...ter.num_labels         annotations = None         instance_id_to_semantic_id = None         image_inputs = self.image_processo...

[View in documentation](test_image_processing_oneformer.py_docs.md)

### `is_instance_map`

Occurrences: 8

Context: ...puts(         self, with_segmentation_maps=False, is_instance_map=False, segmentation_type="np", image_processing_c...

[View in documentation](test_image_processing_oneformer.py_docs.md)

### `is_torch_available`

Occurrences: 3

Context: ...ch, require_vision from transformers.utils import is_torch_available, is_torchvision_available, is_vision_available  f...

[View in documentation](test_image_processing_oneformer.py_docs.md)

### `is_torchvision_available`

Occurrences: 3

Context: ...rom transformers.utils import is_torch_available, is_torchvision_available, is_vision_available  from ...test_image_processi...

[View in documentation](test_image_processing_oneformer.py_docs.md)

### `is_vision_available`

Occurrences: 4

Context: ...ort is_torch_available, is_torchvision_available, is_vision_available  from ...test_image_processing_common import Imag...

[View in documentation](test_image_processing_oneformer.py_docs.md)

### `json`

Occurrences: 8

Context: ...ons and # limitations under the License.   import json import os import tempfile import unittest  import...

[View in documentation](test_image_processing_oneformer.py_docs.md)

### `labels_expanded`

Occurrences: 2

Context: ...s             if is_instance_map:                 labels_expanded = list(range(num_labels)) * 2                 ins...

[View in documentation](test_image_processing_oneformer.py_docs.md)

### `load_dataset`

Occurrences: 3

Context: ...unittest  import numpy as np from datasets import load_dataset  from transformers.testing_utils import require_t...

[View in documentation](test_image_processing_oneformer.py_docs.md)

### `longest_edge`

Occurrences: 1

Context: ...resize         self.size = {"shortest_edge": 32, "longest_edge": 1333} if size is None else size         self.do...

[View in documentation](test_image_processing_oneformer.py_docs.md)

### `mask_label`

Occurrences: 3

Context: ...       # check the batch_size                 for mask_label, class_label, text_input in zip(mask_labels, clas...

[View in documentation](test_image_processing_oneformer.py_docs.md)

### `mask_label_fast`

Occurrences: 4

Context: ...g_fast.pixel_values)         for mask_label_slow, mask_label_fast in zip(image_encoding_slow.mask_labels, image_enc...

[View in documentation](test_image_processing_oneformer.py_docs.md)

### `mask_label_slow`

Occurrences: 4

Context: ...es, image_encoding_fast.pixel_values)         for mask_label_slow, mask_label_fast in zip(image_encoding_slow.mask_...

[View in documentation](test_image_processing_oneformer.py_docs.md)

### `mask_labels`

Occurrences: 7

Context: ...cessing_class,                 )                  mask_labels = inputs["mask_labels"]                 class_lab...

[View in documentation](test_image_processing_oneformer.py_docs.md)

### `masks_queries_logits`

Occurrences: 1

Context: ....num_queries, self.num_classes + 1)),             masks_queries_logits=torch.randn((self.batch_size, self.num_queries, s...

[View in documentation](test_image_processing_oneformer.py_docs.md)

### `max_resolution`

Occurrences: 5

Context: ...um_channels=3,         min_resolution=30,         max_resolution=400,         size=None,         do_resize=True,  ...

[View in documentation](test_image_processing_oneformer.py_docs.md)

### `max_seq_length`

Occurrences: 3

Context: ...age_processor_tester.num_classes,                 max_seq_length=77,                 task_seq_length=77,          ...

[View in documentation](test_image_processing_oneformer.py_docs.md)

### `metadata_path`

Occurrences: 3

Context: ...mporaryDirectory() as tmpdirname:                 metadata_path = os.path.join(tmpdirname, "metadata.json")      ...

[View in documentation](test_image_processing_oneformer.py_docs.md)

### `min_resolution`

Occurrences: 5

Context: ...    batch_size=7,         num_channels=3,         min_resolution=30,         max_resolution=400,         size=None...

[View in documentation](test_image_processing_oneformer.py_docs.md)

### `modeling_oneformer`

Occurrences: 1

Context: ...tadata         from transformers.models.oneformer.modeling_oneformer import OneFormerForUniversalSegmentationOutput  i...

[View in documentation](test_image_processing_oneformer.py_docs.md)

### `num_channels`

Occurrences: 6

Context: ...lf,         parent,         batch_size=7,         num_channels=3,         min_resolution=30,         max_resolut...

[View in documentation](test_image_processing_oneformer.py_docs.md)

### `num_classes`

Occurrences: 5

Context: ...ze = 2         self.num_queries = 10         self.num_classes = 10         self.height = 3         self.width =...

[View in documentation](test_image_processing_oneformer.py_docs.md)

### `num_labels`

Occurrences: 12

Context: ... 0.5],         image_std=[0.5, 0.5, 0.5],         num_labels=10,         do_reduce_labels=False,         ignor...

[View in documentation](test_image_processing_oneformer.py_docs.md)

### `num_queries`

Occurrences: 3

Context: ...unctions         self.batch_size = 2         self.num_queries = 10         self.num_classes = 10         self.h...

[View in documentation](test_image_processing_oneformer.py_docs.md)

### `num_text`

Occurrences: 13

Context: ...  class_info_file="ade20k_panoptic.json",         num_text=10,     ):         self.parent = parent         s...

[View in documentation](test_image_processing_oneformer.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...import os import tempfile import unittest  import numpy as np from datasets import load_dataset  from tra...

[View in documentation](test_image_processing_oneformer.py_docs.md)

### `oneformer_demo`

Occurrences: 4

Context: ...    ignore_index=255,         repo_path="shi-labs/oneformer_demo",         class_info_file="ade20k_panoptic.json",...

[View in documentation](test_image_processing_oneformer.py_docs.md)

### `pixel_values`

Occurrences: 7

Context: ...s_labels = inputs["class_labels"]                 pixel_values = inputs["pixel_values"]                 text_inp...

[View in documentation](test_image_processing_oneformer.py_docs.md)

### `post_process_functions`

Occurrences: 1

Context: ...    self.repo_path = repo_path          # for the post_process_functions         self.batch_size = 2         self.num_quer...

[View in documentation](test_image_processing_oneformer.py_docs.md)

### `post_process_instance_segmentation`

Occurrences: 2

Context: ...puts()             segmentation = image_processor.post_process_instance_segmentation(outputs, threshold=0)              self.assertTru...

[View in documentation](test_image_processing_oneformer.py_docs.md)

### `post_process_panoptic_segmentation`

Occurrences: 1

Context: ...puts()             segmentation = image_processor.post_process_panoptic_segmentation(outputs, threshold=0)              self.assertTru...

[View in documentation](test_image_processing_oneformer.py_docs.md)

### `post_process_semantic_segmentation`

Occurrences: 2

Context: ...s()              segmentation = feature_extractor.post_process_semantic_segmentation(outputs)              self.assertEqual(len(segmen...

[View in documentation](test_image_processing_oneformer.py_docs.md)

### `prepare_image_inputs`

Occurrences: 4

Context: ...rocessing_common import ImageProcessingTestMixin, prepare_image_inputs   if is_torch_available():     import torch      ...

[View in documentation](test_image_processing_oneformer.py_docs.md)

### `prepare_image_processor_dict`

Occurrences: 2

Context: ...        self.ignore_index = ignore_index      def prepare_image_processor_dict(self):         return {             "do_resize": ...

[View in documentation](test_image_processing_oneformer.py_docs.md)

### `prepare_metadata`

Occurrences: 2

Context: ...e_processing_oneformer import binary_mask_to_rle, prepare_metadata         from transformers.models.oneformer.modeli...

[View in documentation](test_image_processing_oneformer.py_docs.md)

### `prepare_semantic_batch_inputs`

Occurrences: 3

Context: ...mers.tests.models.beit.test_image_processing_beit.prepare_semantic_batch_inputs def prepare_semantic_batch_inputs():     ds = loa...

[View in documentation](test_image_processing_oneformer.py_docs.md)

### `prepare_semantic_single_inputs`

Occurrences: 3

Context: ...mers.tests.models.beit.test_image_processing_beit.prepare_semantic_single_inputs def prepare_semantic_single_inputs():     ds = lo...

[View in documentation](test_image_processing_oneformer.py_docs.md)

### `repo_path`

Occurrences: 8

Context: ...e_labels=False,         ignore_index=255,         repo_path="shi-labs/oneformer_demo",         class_info_fil...

[View in documentation](test_image_processing_oneformer.py_docs.md)

### `require_torch`

Occurrences: 2

Context: ...d_dataset  from transformers.testing_utils import require_torch, require_vision from transformers.utils import is...

[View in documentation](test_image_processing_oneformer.py_docs.md)

### `require_vision`

Occurrences: 2

Context: ... transformers.testing_utils import require_torch, require_vision from transformers.utils import is_torch_available...

[View in documentation](test_image_processing_oneformer.py_docs.md)

### `return_tensors`

Occurrences: 5

Context: ...age_inputs),             annotations,             return_tensors="pt",             instance_id_to_semantic_id=inst...

[View in documentation](test_image_processing_oneformer.py_docs.md)

### `segmentation_maps`

Occurrences: 4

Context: ...encoding_slow = image_processor_slow(dummy_image, segmentation_maps=dummy_map, return_tensors="pt")         image_enc...

[View in documentation](test_image_processing_oneformer.py_docs.md)

### `segmentation_type`

Occurrences: 7

Context: ...h_segmentation_maps=False, is_instance_map=False, segmentation_type="np", image_processing_class=None     ):         ...

[View in documentation](test_image_processing_oneformer.py_docs.md)

### `segmentation_with_opts`

Occurrences: 3

Context: ...ssor_tester.width)                 )              segmentation_with_opts = image_processor.post_process_instance_segmentat...

[View in documentation](test_image_processing_oneformer.py_docs.md)

### `segments_info`

Occurrences: 6

Context: ...entation" in el)                 self.assertTrue("segments_info" in el)                 self.assertEqual(type(el[...

[View in documentation](test_image_processing_oneformer.py_docs.md)

### `setUp`

Occurrences: 2

Context: ... if is_torchvision_available() else None      def setUp(self):         super().setUp()         self.image...

[View in documentation](test_image_processing_oneformer.py_docs.md)

### `shortest_edge`

Occurrences: 7

Context: ... self.do_resize = do_resize         self.size = {"shortest_edge": 32, "longest_edge": 1333} if size is None else ...

[View in documentation](test_image_processing_oneformer.py_docs.md)

### `target_sizes`

Occurrences: 5

Context: ...th,                 ),             )              target_sizes = [(1, 4) for i in range(self.image_processor_tes...

[View in documentation](test_image_processing_oneformer.py_docs.md)

### `task_inputs`

Occurrences: 6

Context: ...uts)         self.assertEqual(image_encoding_slow.task_inputs, image_encoding_fast.task_inputs)      def test_s...

[View in documentation](test_image_processing_oneformer.py_docs.md)

### `task_seq_length`

Occurrences: 3

Context: ...               max_seq_length=77,                 task_seq_length=77,                 class_info_file="ade20k_panop...

[View in documentation](test_image_processing_oneformer.py_docs.md)

### `task_type`

Occurrences: 1

Context: ...ge_processor_tester.batch_size)],                 task_type="panoptic",             )             self.assert...

[View in documentation](test_image_processing_oneformer.py_docs.md)

### `tempfile`

Occurrences: 2

Context: ...under the License.   import json import os import tempfile import unittest  import numpy as np from datasets...

[View in documentation](test_image_processing_oneformer.py_docs.md)

### `test_binary_mask_to_rle`

Occurrences: 1

Context: ...tance_map=True, segmentation_type="pil")      def test_binary_mask_to_rle(self):         fake_binary_mask = np.zeros((20, 5...

[View in documentation](test_image_processing_oneformer.py_docs.md)

### `test_call_with_segmentation_maps`

Occurrences: 1

Context: ..._init_without_params(self):         pass      def test_call_with_segmentation_maps(self):         def common(is_instance_map=False, ...

[View in documentation](test_image_processing_oneformer.py_docs.md)

### `test_can_load_with_local_metadata`

Occurrences: 1

Context: ...rocessor_tester.width)                 )      def test_can_load_with_local_metadata(self):         # Create a temporary json file    ...

[View in documentation](test_image_processing_oneformer.py_docs.md)

### `test_fast_image_processor`

Occurrences: 2

Context: ...if not self.test_slow_image_processor or not self.test_fast_image_processor:             self.skipTest(reason="Skipping slow/...

[View in documentation](test_image_processing_oneformer.py_docs.md)

### `test_image_proc_properties`

Occurrences: 1

Context: ...or_tester.prepare_image_processor_dict()      def test_image_proc_properties(self):         for image_processing_class in self...

[View in documentation](test_image_processing_oneformer.py_docs.md)

### `test_image_processing_beit`

Occurrences: 2

Context: ... )   # Copied from transformers.tests.models.beit.test_image_processing_beit.prepare_semantic_single_inputs def prepare_semant...

[View in documentation](test_image_processing_oneformer.py_docs.md)

### `test_image_processing_common`

Occurrences: 1

Context: ...rchvision_available, is_vision_available  from ...test_image_processing_common import ImageProcessingTestMixin, prepare_image_in...

[View in documentation](test_image_processing_oneformer.py_docs.md)

### `test_init_without_params`

Occurrences: 1

Context: ...        return inputs      @unittest.skip     def test_init_without_params(self):         pass      def test_call_with_segme...

[View in documentation](test_image_processing_oneformer.py_docs.md)

### `test_post_process_instance_segmentation`

Occurrences: 1

Context: ...(segmentation[0].shape, target_sizes[0])      def test_post_process_instance_segmentation(self):         for image_processing_class in self...

[View in documentation](test_image_processing_oneformer.py_docs.md)

### `test_post_process_panoptic_segmentation`

Occurrences: 1

Context: ...tEqual(el["segmentation"].shape, (1, 4))      def test_post_process_panoptic_segmentation(self):         for image_processing_class in self...

[View in documentation](test_image_processing_oneformer.py_docs.md)

### `test_post_process_semantic_segmentation`

Occurrences: 1

Context: ...21)         self.assertEqual(rle[1], 45)      def test_post_process_semantic_segmentation(self):         for image_processing_class in self...

[View in documentation](test_image_processing_oneformer.py_docs.md)

### `test_slow_fast_equivalence`

Occurrences: 1

Context: ...qual(image_processor.metadata, metadata)      def test_slow_fast_equivalence(self):         if not self.test_slow_image_proces...

[View in documentation](test_image_processing_oneformer.py_docs.md)

### `test_slow_fast_equivalence_batched`

Occurrences: 1

Context: ...inputs, image_encoding_fast.task_inputs)      def test_slow_fast_equivalence_batched(self):         if not self.test_slow_image_proces...

[View in documentation](test_image_processing_oneformer.py_docs.md)

### `test_slow_image_processor`

Occurrences: 2

Context: ..._slow_fast_equivalence(self):         if not self.test_slow_image_processor or not self.test_fast_image_processor:           ...

[View in documentation](test_image_processing_oneformer.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...m datasets import load_dataset  from transformers.testing_utils import require_torch, require_vision from transfo...

[View in documentation](test_image_processing_oneformer.py_docs.md)

### `text_input`

Occurrences: 2

Context: ...size                 for mask_label, class_label, text_input in zip(mask_labels, class_labels, text_inputs):  ...

[View in documentation](test_image_processing_oneformer.py_docs.md)

### `text_inputs`

Occurrences: 7

Context: ...l_values = inputs["pixel_values"]                 text_inputs = inputs["text_inputs"]                  # check ...

[View in documentation](test_image_processing_oneformer.py_docs.md)

### `torch`

Occurrences: 3

Context: ...mage_inputs   if is_torch_available():     import torch      if is_vision_available():         from trans...

[View in documentation](test_image_processing_oneformer.py_docs.md)

### `transformers`

Occurrences: 8

Context: ...mpy as np from datasets import load_dataset  from transformers.testing_utils import require_torch, require_visio...

[View in documentation](test_image_processing_oneformer.py_docs.md)

### `transformers.models.oneformer.image_processing_oneformer`

Occurrences: 1

Context: ...s import OneFormerImageProcessorFast         from transformers.models.oneformer.image_processing_oneformer import binary_mask_to_rle, prepare_metadata      ...

[View in documentation](test_image_processing_oneformer.py_docs.md)

### `transformers.models.oneformer.modeling_oneformer`

Occurrences: 1

Context: ...binary_mask_to_rle, prepare_metadata         from transformers.models.oneformer.modeling_oneformer import OneFormerForUniversalSegmentationOutput  i...

[View in documentation](test_image_processing_oneformer.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...mpy as np from datasets import load_dataset  from transformers.testing_utils import require_torch, require_vision from transfo...

[View in documentation](test_image_processing_oneformer.py_docs.md)

### `transformers.tests.models.beit.test_image_processing_beit.prepare_semantic_batch_inputs`

Occurrences: 1

Context: ... example["image"], example["map"]   # Copied from transformers.tests.models.beit.test_image_processing_beit.prepare_semantic_batch_inputs def prepare_semantic_batch_inputs():     ds = loa...

[View in documentation](test_image_processing_oneformer.py_docs.md)

### `transformers.tests.models.beit.test_image_processing_beit.prepare_semantic_single_inputs`

Occurrences: 1

Context: ...     torchify=torchify,         )   # Copied from transformers.tests.models.beit.test_image_processing_beit.prepare_semantic_single_inputs def prepare_semantic_single_inputs():     ds = lo...

[View in documentation](test_image_processing_oneformer.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...g_utils import require_torch, require_vision from transformers.utils import is_torch_available, is_torchvision_availab...

[View in documentation](test_image_processing_oneformer.py_docs.md)

### `unittest`

Occurrences: 3

Context: ...e.   import json import os import tempfile import unittest  import numpy as np from datasets import load_dat...

[View in documentation](test_image_processing_oneformer.py_docs.md)

### `with_segmentation_maps`

Occurrences: 3

Context: ...ef comm_get_image_processor_inputs(         self, with_segmentation_maps=False, is_instance_map=False, segmentation_type="...

[View in documentation](test_image_processing_oneformer.py_docs.md)

