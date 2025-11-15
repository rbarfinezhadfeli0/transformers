# Keywords: test_image_processing_mask2former.py

**File**: `tests/models/mask2former/test_image_processing_mask2former.py`
**Keywords extracted**: 167

---

## Keyword Index

### `ChannelDimension`

Occurrences: 7

Context: ...ub_download  from transformers.image_utils import ChannelDimension from transformers.testing_utils import require_to...

[View in documentation](test_image_processing_mask2former.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2022 HuggingFace Inc. # # Licensed under the Apache License, Versi...

[View in documentation](test_image_processing_mask2former.py_docs.md)

### `Image`

Occurrences: 12

Context: ...st  if is_vision_available():     from PIL import Image   class Mask2FormerImageProcessingTester:     def...

[View in documentation](test_image_processing_mask2former.py_docs.md)

### `ImageProcessingTestMixin`

Occurrences: 2

Context: ...able  from ...test_image_processing_common import ImageProcessingTestMixin, prepare_image_inputs   if is_torch_available(): ...

[View in documentation](test_image_processing_mask2former.py_docs.md)

### `Mask2FormerForUniversalSegmentationOutput`

Occurrences: 2

Context: ...rs.models.mask2former.modeling_mask2former import Mask2FormerForUniversalSegmentationOutput          if is_torchvision_available():          ...

[View in documentation](test_image_processing_mask2former.py_docs.md)

### `Mask2FormerImageProcessingTest`

Occurrences: 1

Context: ...map"][:2])   @require_torch @require_vision class Mask2FormerImageProcessingTest(ImageProcessingTestMixin, unittest.TestCase):    ...

[View in documentation](test_image_processing_mask2former.py_docs.md)

### `Mask2FormerImageProcessingTester`

Occurrences: 3

Context: ...on_available():     from PIL import Image   class Mask2FormerImageProcessingTester:     def __init__(         self,         parent, ...

[View in documentation](test_image_processing_mask2former.py_docs.md)

### `Mask2FormerImageProcessor`

Occurrences: 3

Context: ...ion_available():         from transformers import Mask2FormerImageProcessor         from transformers.models.mask2former.imag...

[View in documentation](test_image_processing_mask2former.py_docs.md)

### `Mask2FormerImageProcessorFast`

Occurrences: 2

Context: ...available():             from transformers import Mask2FormerImageProcessorFast  if is_vision_available():     from PIL import Im...

[View in documentation](test_image_processing_mask2former.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...ProcessingTest(ImageProcessingTestMixin, unittest.TestCase):     image_processing_class = Mask2FormerImagePr...

[View in documentation](test_image_processing_mask2former.py_docs.md)

### `TypeError`

Occurrences: 1

Context: ...esize=False)          with self.assertRaisesRegex(TypeError, expected_regex=r"Cannot handle this data type: ....

[View in documentation](test_image_processing_mask2former.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...esize=False)          with self.assertRaisesRegex(ValueError, expected_regex="Unable to infer channel dimensio...

[View in documentation](test_image_processing_mask2former.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...  class Mask2FormerImageProcessingTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_image_processing_mask2former.py_docs.md)

### `assert_close`

Occurrences: 6

Context: ...ts["class_labels"]), 2)             torch.testing.assert_close(inputs["class_labels"][0], torch.tensor([30, 55])...

[View in documentation](test_image_processing_mask2former.py_docs.md)

### `batch_size`

Occurrences: 14

Context: ...f __init__(         self,         parent,         batch_size=7,         num_channels=3,         min_resolution...

[View in documentation](test_image_processing_mask2former.py_docs.md)

### `binary_mask_to_rle`

Occurrences: 2

Context: ...s.mask2former.image_processing_mask2former import binary_mask_to_rle         from transformers.models.mask2former.mode...

[View in documentation](test_image_processing_mask2former.py_docs.md)

### `category_id`

Occurrences: 1

Context: ...            inst2class = {segment["id"]: segment["category_id"] for segment in segments_info}              retu...

[View in documentation](test_image_processing_mask2former.py_docs.md)

### `center_crop`

Occurrences: 1

Context: ...   reason="Skipping as do_center_crop is True and center_crop functions are not equivalent for fast and slow pr...

[View in documentation](test_image_processing_mask2former.py_docs.md)

### `class_id_map`

Occurrences: 3

Context: ...e_seg = np.array(annotation)[:, :, 1]             class_id_map = np.array(annotation)[:, :, 0]             class...

[View in documentation](test_image_processing_mask2former.py_docs.md)

### `class_label`

Occurrences: 2

Context: ...ck the batch_size                 for mask_label, class_label in zip(mask_labels, class_labels):               ...

[View in documentation](test_image_processing_mask2former.py_docs.md)

### `class_label_fast`

Occurrences: 4

Context: ...w, mask_label_fast)         for class_label_slow, class_label_fast in zip(             image_encoding_slow.class_lab...

[View in documentation](test_image_processing_mask2former.py_docs.md)

### `class_label_slow`

Occurrences: 4

Context: ...nce(mask_label_slow, mask_label_fast)         for class_label_slow, class_label_fast in zip(             image_encod...

[View in documentation](test_image_processing_mask2former.py_docs.md)

### `class_labels`

Occurrences: 18

Context: ...sk_labels = inputs["mask_labels"]                 class_labels = inputs["class_labels"]                 pixel_va...

[View in documentation](test_image_processing_mask2former.py_docs.md)

### `class_queries_logits`

Occurrences: 1

Context: ...tput(             # +1 for null class             class_queries_logits=torch.randn((self.batch_size, self.num_queries, s...

[View in documentation](test_image_processing_mask2former.py_docs.md)

### `comm_get_image_processing_inputs`

Occurrences: 2

Context: ...hasattr(image_processing, "num_labels"))      def comm_get_image_processing_inputs(         self,         image_processor_tester,   ...

[View in documentation](test_image_processing_mask2former.py_docs.md)

### `common`

Occurrences: 12

Context: ...st_call_with_segmentation_maps(self):         def common(             is_instance_map=False,             s...

[View in documentation](test_image_processing_mask2former.py_docs.md)

### `create_panoptic_map`

Occurrences: 3

Context: ...6 * color[1] + 256 * 256 * color[2])          def create_panoptic_map(annotation, segments_info):             annotatio...

[View in documentation](test_image_processing_mask2former.py_docs.md)

### `datasets`

Occurrences: 1

Context: ...cense.   import unittest  import numpy as np from datasets import load_dataset from huggingface_hub import h...

[View in documentation](test_image_processing_mask2former.py_docs.md)

### `do_center_crop`

Occurrences: 3

Context: ...         if hasattr(self.image_processor_tester, "do_center_crop") and self.image_processor_tester.do_center_crop:...

[View in documentation](test_image_processing_mask2former.py_docs.md)

### `do_normalize`

Occurrences: 6

Context: ...       size=None,         do_resize=True,         do_normalize=True,         image_mean=[0.5, 0.5, 0.5],        ...

[View in documentation](test_image_processing_mask2former.py_docs.md)

### `do_reduce_labels`

Occurrences: 7

Context: ...d=[0.5, 0.5, 0.5],         num_labels=10,         do_reduce_labels=True,         ignore_index=255,         pad_size=...

[View in documentation](test_image_processing_mask2former.py_docs.md)

### `do_resize`

Occurrences: 14

Context: ...   max_resolution=400,         size=None,         do_resize=True,         do_normalize=True,         image_me...

[View in documentation](test_image_processing_mask2former.py_docs.md)

### `dummy_image`

Occurrences: 3

Context: ...of the image processors is not defined")          dummy_image, dummy_map = prepare_semantic_single_inputs()    ...

[View in documentation](test_image_processing_mask2former.py_docs.md)

### `dummy_images`

Occurrences: 3

Context: ... fast and slow processors"             )          dummy_images, dummy_maps = prepare_semantic_batch_inputs()    ...

[View in documentation](test_image_processing_mask2former.py_docs.md)

### `dummy_map`

Occurrences: 3

Context: ...processors is not defined")          dummy_image, dummy_map = prepare_semantic_single_inputs()          image...

[View in documentation](test_image_processing_mask2former.py_docs.md)

### `dummy_maps`

Occurrences: 3

Context: ... processors"             )          dummy_images, dummy_maps = prepare_semantic_batch_inputs()          image_...

[View in documentation](test_image_processing_mask2former.py_docs.md)

### `el_fused`

Occurrences: 3

Context: ... fused_segmentation]              for el_unfused, el_fused in zip(unfused_segments, fused_segments):        ...

[View in documentation](test_image_processing_mask2former.py_docs.md)

### `el_unfused`

Occurrences: 5

Context: ..."] for el in fused_segmentation]              for el_unfused, el_fused in zip(unfused_segments, fused_segments...

[View in documentation](test_image_processing_mask2former.py_docs.md)

### `encoding_fast`

Occurrences: 4

Context: ...ion_maps=dummy_maps, return_tensors="pt")         encoding_fast = image_processor_fast(dummy_images, segmentation...

[View in documentation](test_image_processing_mask2former.py_docs.md)

### `encoding_slow`

Occurrences: 4

Context: ...ssing_class(**self.image_processor_dict)          encoding_slow = image_processor_slow(dummy_images, segmentation...

[View in documentation](test_image_processing_mask2former.py_docs.md)

### `equal_resolution`

Occurrences: 4

Context: ...height, width      def prepare_image_inputs(self, equal_resolution=False, numpify=False, torchify=False):         re...

[View in documentation](test_image_processing_mask2former.py_docs.md)

### `expected_class_labels`

Occurrences: 4

Context: ...Equal(len(inputs["class_labels"]), 2)             expected_class_labels = torch.tensor([4, 17, 32, 42, 42, 42, 42, 42, 42...

[View in documentation](test_image_processing_mask2former.py_docs.md)

### `expected_height`

Occurrences: 7

Context: ...ge.shape[2]             if w < h:                 expected_height = int(self.size["shortest_edge"] * h / w)        ...

[View in documentation](test_image_processing_mask2former.py_docs.md)

### `expected_num_segments`

Occurrences: 2

Context: ...d number of segments after fusing                 expected_num_segments = max(el["id"] for el in el_unfused) - num_to_fus...

[View in documentation](test_image_processing_mask2former.py_docs.md)

### `expected_output_image_shape`

Occurrences: 1

Context: ...es, self.height, self.width)),         )      def expected_output_image_shape(self, images):         height, width = self.get_e...

[View in documentation](test_image_processing_mask2former.py_docs.md)

### `expected_regex`

Occurrences: 2

Context: ...          with self.assertRaisesRegex(ValueError, expected_regex="Unable to infer channel dimension format"):     ...

[View in documentation](test_image_processing_mask2former.py_docs.md)

### `expected_values`

Occurrences: 4

Context: ....size["shortest_edge"]          else:             expected_values = []             for image in image_inputs:      ...

[View in documentation](test_image_processing_mask2former.py_docs.md)

### `expected_width`

Occurrences: 7

Context: ...lf.size["shortest_edge"] * h / w)                 expected_width = self.size["shortest_edge"]             elif w >...

[View in documentation](test_image_processing_mask2former.py_docs.md)

### `fake_binary_mask`

Occurrences: 5

Context: ...)      def test_binary_mask_to_rle(self):         fake_binary_mask = np.zeros((20, 50))         fake_binary_mask[0, ...

[View in documentation](test_image_processing_mask2former.py_docs.md)

### `fast_image_processing_class`

Occurrences: 5

Context: ...ailable() and is_torch_available()) else None     fast_image_processing_class = (         Mask2FormerImageProcessorFast if (is_...

[View in documentation](test_image_processing_mask2former.py_docs.md)

### `feature_extractor`

Occurrences: 3

Context: ...g_class in self.image_processor_list:             feature_extractor = image_processing_class(num_labels=self.image_pr...

[View in documentation](test_image_processing_mask2former.py_docs.md)

### `fuse_targets`

Occurrences: 3

Context: ...et number of segments to be fused                 fuse_targets = [1 for el in el_unfused if el["label_id"] == 1]...

[View in documentation](test_image_processing_mask2former.py_docs.md)

### `fused_segmentation`

Occurrences: 2

Context: ...ments_info"] for el in segmentation]              fused_segmentation = image_processor.post_process_panoptic_segmentat...

[View in documentation](test_image_processing_mask2former.py_docs.md)

### `fused_segments`

Occurrences: 2

Context: ..., label_ids_to_fuse={1}             )             fused_segments = [el["segments_info"] for el in fused_segmentati...

[View in documentation](test_image_processing_mask2former.py_docs.md)

### `get_expected_values`

Occurrences: 3

Context: ...    "pad_size": self.pad_size,         }      def get_expected_values(self, image_inputs, batched=False):         """  ...

[View in documentation](test_image_processing_mask2former.py_docs.md)

### `get_fake_mask2former_outputs`

Occurrences: 5

Context: ...  return expected_height, expected_width      def get_fake_mask2former_outputs(self):         return Mask2FormerForUniversalSegm...

[View in documentation](test_image_processing_mask2former.py_docs.md)

### `get_instance_segmentation_and_mapping`

Occurrences: 3

Context: ...and instance-to-segmentation mappings         def get_instance_segmentation_and_mapping(annotation):             instance_seg = np.array(...

[View in documentation](test_image_processing_mask2former.py_docs.md)

### `hf_hub_download`

Occurrences: 9

Context: ...s import load_dataset from huggingface_hub import hf_hub_download  from transformers.image_utils import ChannelDime...

[View in documentation](test_image_processing_mask2former.py_docs.md)

### `huggingface_hub`

Occurrences: 1

Context: ...umpy as np from datasets import load_dataset from huggingface_hub import hf_hub_download  from transformers.image_u...

[View in documentation](test_image_processing_mask2former.py_docs.md)

### `ignore_index`

Occurrences: 9

Context: ...labels=10,         do_reduce_labels=True,         ignore_index=255,         pad_size=None,     ):         self.p...

[View in documentation](test_image_processing_mask2former.py_docs.md)

### `image_encoding_fast`

Occurrences: 4

Context: ...tion_maps=dummy_map, return_tensors="pt")         image_encoding_fast = image_processor_fast(dummy_image, segmentation_...

[View in documentation](test_image_processing_mask2former.py_docs.md)

### `image_encoding_slow`

Occurrences: 4

Context: ...ssing_class(**self.image_processor_dict)          image_encoding_slow = image_processor_slow(dummy_image, segmentation_...

[View in documentation](test_image_processing_mask2former.py_docs.md)

### `image_inputs`

Occurrences: 8

Context: ...ize,         }      def get_expected_values(self, image_inputs, batched=False):         """         This functio...

[View in documentation](test_image_processing_mask2former.py_docs.md)

### `image_mean`

Occurrences: 7

Context: ...o_resize=True,         do_normalize=True,         image_mean=[0.5, 0.5, 0.5],         image_std=[0.5, 0.5, 0.5...

[View in documentation](test_image_processing_mask2former.py_docs.md)

### `image_processing`

Occurrences: 20

Context: ...g_class in self.image_processor_list:             image_processing = image_processing_class(**self.image_processor_d...

[View in documentation](test_image_processing_mask2former.py_docs.md)

### `image_processing_class`

Occurrences: 28

Context: ...ImageProcessingTestMixin, unittest.TestCase):     image_processing_class = Mask2FormerImageProcessor if (is_vision_availab...

[View in documentation](test_image_processing_mask2former.py_docs.md)

### `image_processor`

Occurrences: 6

Context: ...g_class in self.image_processor_list:             image_processor = image_processing_class(num_labels=self.image_pr...

[View in documentation](test_image_processing_mask2former.py_docs.md)

### `image_processor_dict`

Occurrences: 9

Context: ...mageProcessingTester(self)      @property     def image_processor_dict(self):         return self.image_processor_tester...

[View in documentation](test_image_processing_mask2former.py_docs.md)

### `image_processor_fast`

Occurrences: 4

Context: ...essing_class(**self.image_processor_dict)         image_processor_fast = self.fast_image_processing_class(**self.image_p...

[View in documentation](test_image_processing_mask2former.py_docs.md)

### `image_processor_list`

Occurrences: 10

Context: ...self):         for image_processing_class in self.image_processor_list:             image_processing = image_processing_...

[View in documentation](test_image_processing_mask2former.py_docs.md)

### `image_processor_slow`

Occurrences: 4

Context: ...y_map = prepare_semantic_single_inputs()          image_processor_slow = self.image_processing_class(**self.image_proces...

[View in documentation](test_image_processing_mask2former.py_docs.md)

### `image_processor_tester`

Occurrences: 24

Context: ...setUp(self):         super().setUp()         self.image_processor_tester = Mask2FormerImageProcessingTester(self)      @pr...

[View in documentation](test_image_processing_mask2former.py_docs.md)

### `image_std`

Occurrences: 7

Context: ...True,         image_mean=[0.5, 0.5, 0.5],         image_std=[0.5, 0.5, 0.5],         num_labels=10,         d...

[View in documentation](test_image_processing_mask2former.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...ace_hub import hf_hub_download  from transformers.image_utils import ChannelDimension from transformers.testing...

[View in documentation](test_image_processing_mask2former.py_docs.md)

### `input_data_format`

Occurrences: 12

Context: ...ntation_type="np",         numpify=False,         input_data_format=None,     ):         image_processing = image_pro...

[View in documentation](test_image_processing_mask2former.py_docs.md)

### `instance_id_to_semantic_id`

Occurrences: 6

Context: ...ter.num_labels         annotations = None         instance_id_to_semantic_id = None         image_inputs = image_processor_tes...

[View in documentation](test_image_processing_mask2former.py_docs.md)

### `instance_ids`

Occurrences: 2

Context: ...       for label in class_labels:                 instance_ids = np.unique(instance_seg[class_id_map == label]) ...

[View in documentation](test_image_processing_mask2former.py_docs.md)

### `instance_seg`

Occurrences: 3

Context: ...segmentation_and_mapping(annotation):             instance_seg = np.array(annotation)[:, :, 1]             class...

[View in documentation](test_image_processing_mask2former.py_docs.md)

### `instance_seg1`

Occurrences: 2

Context: ...         return instance_seg, inst2class          instance_seg1, inst2class1 = get_instance_segmentation_and_mapp...

[View in documentation](test_image_processing_mask2former.py_docs.md)

### `is_instance_map`

Occurrences: 8

Context: ...ss,         with_segmentation_maps=False,         is_instance_map=False,         segmentation_type="np",         nu...

[View in documentation](test_image_processing_mask2former.py_docs.md)

### `is_torch_available`

Occurrences: 3

Context: ...ch, require_vision from transformers.utils import is_torch_available, is_torchvision_available, is_vision_available  f...

[View in documentation](test_image_processing_mask2former.py_docs.md)

### `is_torchvision_available`

Occurrences: 3

Context: ...rom transformers.utils import is_torch_available, is_torchvision_available, is_vision_available  from ...test_image_processi...

[View in documentation](test_image_processing_mask2former.py_docs.md)

### `is_vision_available`

Occurrences: 5

Context: ...ort is_torch_available, is_torchvision_available, is_vision_available  from ...test_image_processing_common import Imag...

[View in documentation](test_image_processing_mask2former.py_docs.md)

### `label_id`

Occurrences: 1

Context: ...    fuse_targets = [1 for el in el_unfused if el["label_id"] == 1]                 num_to_fuse = 0 if len(fu...

[View in documentation](test_image_processing_mask2former.py_docs.md)

### `label_ids_to_fuse`

Occurrences: 1

Context: ... mask_threshold=0, overlap_mask_area_threshold=0, label_ids_to_fuse={1}             )             fused_segments = [e...

[View in documentation](test_image_processing_mask2former.py_docs.md)

### `labels`

Occurrences: 6

Context: ...e, (2, 512, 512))              # verify the class labels             self.assertEqual(len(inputs["class_la...

[View in documentation](test_image_processing_mask2former.py_docs.md)

### `labels_expanded`

Occurrences: 2

Context: ...s             if is_instance_map:                 labels_expanded = list(range(num_labels)) * 2                 ins...

[View in documentation](test_image_processing_mask2former.py_docs.md)

### `load_dataset`

Occurrences: 4

Context: ...unittest  import numpy as np from datasets import load_dataset from huggingface_hub import hf_hub_download  from...

[View in documentation](test_image_processing_mask2former.py_docs.md)

### `longest_edge`

Occurrences: 1

Context: ...resize         self.size = {"shortest_edge": 32, "longest_edge": 1333} if size is None else size         self.do...

[View in documentation](test_image_processing_mask2former.py_docs.md)

### `mask_label`

Occurrences: 3

Context: ...       # check the batch_size                 for mask_label, class_label in zip(mask_labels, class_labels):  ...

[View in documentation](test_image_processing_mask2former.py_docs.md)

### `mask_label_fast`

Occurrences: 4

Context: ...g_fast.pixel_values)         for mask_label_slow, mask_label_fast in zip(image_encoding_slow.mask_labels, image_enc...

[View in documentation](test_image_processing_mask2former.py_docs.md)

### `mask_label_slow`

Occurrences: 4

Context: ...es, image_encoding_fast.pixel_values)         for mask_label_slow, mask_label_fast in zip(image_encoding_slow.mask_...

[View in documentation](test_image_processing_mask2former.py_docs.md)

### `mask_labels`

Occurrences: 22

Context: ...t_data_format,                 )                  mask_labels = inputs["mask_labels"]                 class_lab...

[View in documentation](test_image_processing_mask2former.py_docs.md)

### `mask_threshold`

Occurrences: 2

Context: ...gmentation(                 outputs, threshold=0, mask_threshold=0, overlap_mask_area_threshold=0             )   ...

[View in documentation](test_image_processing_mask2former.py_docs.md)

### `masks_queries_logits`

Occurrences: 1

Context: ....num_queries, self.num_classes + 1)),             masks_queries_logits=torch.randn((self.batch_size, self.num_queries, s...

[View in documentation](test_image_processing_mask2former.py_docs.md)

### `max_resolution`

Occurrences: 5

Context: ...um_channels=3,         min_resolution=30,         max_resolution=400,         size=None,         do_resize=True,  ...

[View in documentation](test_image_processing_mask2former.py_docs.md)

### `min_resolution`

Occurrences: 5

Context: ...    batch_size=7,         num_channels=3,         min_resolution=30,         max_resolution=400,         size=None...

[View in documentation](test_image_processing_mask2former.py_docs.md)

### `num_channels`

Occurrences: 18

Context: ...lf,         parent,         batch_size=7,         num_channels=3,         min_resolution=30,         max_resolut...

[View in documentation](test_image_processing_mask2former.py_docs.md)

### `num_classes`

Occurrences: 6

Context: ...ize = 2         self.num_queries = 3         self.num_classes = 2         self.height = 3         self.width = ...

[View in documentation](test_image_processing_mask2former.py_docs.md)

### `num_labels`

Occurrences: 14

Context: ... 0.5],         image_std=[0.5, 0.5, 0.5],         num_labels=10,         do_reduce_labels=True,         ignore...

[View in documentation](test_image_processing_mask2former.py_docs.md)

### `num_queries`

Occurrences: 3

Context: ...unctions         self.batch_size = 2         self.num_queries = 3         self.num_classes = 2         self.hei...

[View in documentation](test_image_processing_mask2former.py_docs.md)

### `num_segments_fused`

Occurrences: 2

Context: ...r el in el_unfused) - num_to_fuse                 num_segments_fused = max(el["id"] for el in el_fused)               ...

[View in documentation](test_image_processing_mask2former.py_docs.md)

### `num_to_fuse`

Occurrences: 2

Context: ...l_unfused if el["label_id"] == 1]                 num_to_fuse = 0 if len(fuse_targets) == 0 else sum(fuse_targe...

[View in documentation](test_image_processing_mask2former.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...ions under the License.   import unittest  import numpy as np from datasets import load_dataset from hugg...

[View in documentation](test_image_processing_mask2former.py_docs.md)

### `overlap_mask_area_threshold`

Occurrences: 2

Context: ...          outputs, threshold=0, mask_threshold=0, overlap_mask_area_threshold=0             )             unfused_segments = [e...

[View in documentation](test_image_processing_mask2former.py_docs.md)

### `pad_size`

Occurrences: 5

Context: ...ce_labels=True,         ignore_index=255,         pad_size=None,     ):         self.parent = parent        ...

[View in documentation](test_image_processing_mask2former.py_docs.md)

### `panoptic_map`

Occurrences: 2

Context: ...ch we don't need to make binary masks             panoptic_map = rgb_to_id(annotation)              # create map...

[View in documentation](test_image_processing_mask2former.py_docs.md)

### `panoptic_map1`

Occurrences: 2

Context: ...         return panoptic_map, inst2class          panoptic_map1, inst2class1 = create_panoptic_map(annotation1, s...

[View in documentation](test_image_processing_mask2former.py_docs.md)

### `pixel_mask`

Occurrences: 3

Context: ..., 512, 512))             self.assertEqual(inputs["pixel_mask"].shape, (2, 512, 512))              # verify the...

[View in documentation](test_image_processing_mask2former.py_docs.md)

### `pixel_values`

Occurrences: 14

Context: ...size))], return_tensors="pt")                     pixel_values = inputs["pixel_values"]                     # ch...

[View in documentation](test_image_processing_mask2former.py_docs.md)

### `pixel_values_list`

Occurrences: 2

Context: ... # prepare the images and annotations             pixel_values_list = [np.moveaxis(np.array(image1), -1, 0), np.movea...

[View in documentation](test_image_processing_mask2former.py_docs.md)

### `post_process_functions`

Occurrences: 1

Context: ...       self.pad_size = pad_size         # for the post_process_functions         self.batch_size = 2         self.num_quer...

[View in documentation](test_image_processing_mask2former.py_docs.md)

### `post_process_instance_segmentation`

Occurrences: 2

Context: ...puts()             segmentation = image_processor.post_process_instance_segmentation(outputs, threshold=0)              self.assertTru...

[View in documentation](test_image_processing_mask2former.py_docs.md)

### `post_process_panoptic_segmentation`

Occurrences: 3

Context: ...uts()             segmentation = image_processing.post_process_panoptic_segmentation(outputs, threshold=0)              self.assertTru...

[View in documentation](test_image_processing_mask2former.py_docs.md)

### `post_process_semantic_segmentation`

Occurrences: 2

Context: ...s()              segmentation = feature_extractor.post_process_semantic_segmentation(outputs)              self.assertEqual(len(segmen...

[View in documentation](test_image_processing_mask2former.py_docs.md)

### `prepare_image_inputs`

Occurrences: 4

Context: ...rocessing_common import ImageProcessingTestMixin, prepare_image_inputs   if is_torch_available():     import torch      ...

[View in documentation](test_image_processing_mask2former.py_docs.md)

### `prepare_image_processor_dict`

Occurrences: 3

Context: ...        self.ignore_index = ignore_index      def prepare_image_processor_dict(self):         return {             "do_resize": ...

[View in documentation](test_image_processing_mask2former.py_docs.md)

### `prepare_semantic_batch_inputs`

Occurrences: 3

Context: ...mers.tests.models.beit.test_image_processing_beit.prepare_semantic_batch_inputs def prepare_semantic_batch_inputs():     ds = loa...

[View in documentation](test_image_processing_mask2former.py_docs.md)

### `prepare_semantic_single_inputs`

Occurrences: 3

Context: ...mers.tests.models.beit.test_image_processing_beit.prepare_semantic_single_inputs def prepare_semantic_single_inputs():     ds = lo...

[View in documentation](test_image_processing_mask2former.py_docs.md)

### `repo_id`

Occurrences: 18

Context: ...nd corresponding annotations from the hub         repo_id = "nielsr/image-segmentation-toy-data"         im...

[View in documentation](test_image_processing_mask2former.py_docs.md)

### `repo_type`

Occurrences: 8

Context: ...id, filename="instance_segmentation_image_1.png", repo_type="dataset")         )         image2 = Image.open(...

[View in documentation](test_image_processing_mask2former.py_docs.md)

### `require_torch`

Occurrences: 2

Context: ...lDimension from transformers.testing_utils import require_torch, require_vision from transformers.utils import is...

[View in documentation](test_image_processing_mask2former.py_docs.md)

### `require_vision`

Occurrences: 2

Context: ... transformers.testing_utils import require_torch, require_vision from transformers.utils import is_torch_available...

[View in documentation](test_image_processing_mask2former.py_docs.md)

### `return_binary_maps`

Occurrences: 1

Context: ...gmentation(                 outputs, threshold=0, return_binary_maps=True             )              self.assertTrue(l...

[View in documentation](test_image_processing_mask2former.py_docs.md)

### `return_tensors`

Occurrences: 9

Context: ...mage_inputs,             annotations,             return_tensors="pt",             instance_id_to_semantic_id=inst...

[View in documentation](test_image_processing_mask2former.py_docs.md)

### `rgb_to_id`

Occurrences: 2

Context: ...tion2 = dataset["train"][1]["label"]          def rgb_to_id(color):             if isinstance(color, np.ndarr...

[View in documentation](test_image_processing_mask2former.py_docs.md)

### `segmentation_maps`

Occurrences: 4

Context: ...encoding_slow = image_processor_slow(dummy_image, segmentation_maps=dummy_map, return_tensors="pt")         image_enc...

[View in documentation](test_image_processing_mask2former.py_docs.md)

### `segmentation_type`

Occurrences: 7

Context: ...aps=False,         is_instance_map=False,         segmentation_type="np",         numpify=False,         input_data_f...

[View in documentation](test_image_processing_mask2former.py_docs.md)

### `segments_info`

Occurrences: 12

Context: ...e"]         segments_info1 = dataset["train"][0]["segments_info"]         segments_info2 = dataset["train"][1]["s...

[View in documentation](test_image_processing_mask2former.py_docs.md)

### `setUp`

Occurrences: 2

Context: ...torchvision_available()) else None     )      def setUp(self):         super().setUp()         self.image...

[View in documentation](test_image_processing_mask2former.py_docs.md)

### `shortest_edge`

Occurrences: 7

Context: ... self.do_resize = do_resize         self.size = {"shortest_edge": 32, "longest_edge": 1333} if size is None else ...

[View in documentation](test_image_processing_mask2former.py_docs.md)

### `size_divisor`

Occurrences: 8

Context: ...n         self.image_std = image_std         self.size_divisor = 0         self.pad_size = pad_size         # fo...

[View in documentation](test_image_processing_mask2former.py_docs.md)

### `size_divisors`

Occurrences: 2

Context: ...ts      def test_with_size_divisor(self):         size_divisors = [8, 16, 32]         weird_input_sizes = [(407, ...

[View in documentation](test_image_processing_mask2former.py_docs.md)

### `target_sizes`

Occurrences: 4

Context: ...l(segmentation[0].shape, (384, 384))              target_sizes = [(1, 4) for i in range(self.image_processor_tes...

[View in documentation](test_image_processing_mask2former.py_docs.md)

### `test_binary_mask_to_rle`

Occurrences: 1

Context: ...mask_labels"][1].sum().item(), 350747.0)      def test_binary_mask_to_rle(self):         fake_binary_mask = np.zeros((20, 5...

[View in documentation](test_image_processing_mask2former.py_docs.md)

### `test_call_with_segmentation_maps`

Occurrences: 1

Context: ...l_values.shape[-2] % size_divisor) == 0)      def test_call_with_segmentation_maps(self):         def common(             is_instanc...

[View in documentation](test_image_processing_mask2former.py_docs.md)

### `test_fast_image_processor`

Occurrences: 2

Context: ...if not self.test_slow_image_processor or not self.test_fast_image_processor:             self.skipTest(reason="Skipping slow/...

[View in documentation](test_image_processing_mask2former.py_docs.md)

### `test_image_processing_beit`

Occurrences: 2

Context: ... )   # Copied from transformers.tests.models.beit.test_image_processing_beit.prepare_semantic_single_inputs def prepare_semant...

[View in documentation](test_image_processing_mask2former.py_docs.md)

### `test_image_processing_common`

Occurrences: 1

Context: ...rchvision_available, is_vision_available  from ...test_image_processing_common import ImageProcessingTestMixin, prepare_image_in...

[View in documentation](test_image_processing_mask2former.py_docs.md)

### `test_image_processor_properties`

Occurrences: 1

Context: ...or_tester.prepare_image_processor_dict()      def test_image_processor_properties(self):         for image_processing_class in self...

[View in documentation](test_image_processing_mask2former.py_docs.md)

### `test_integration_instance_segmentation`

Occurrences: 1

Context: ...input_data_format=ChannelDimension.LAST)      def test_integration_instance_segmentation(self):         # load 2 images and corresponding ...

[View in documentation](test_image_processing_mask2former.py_docs.md)

### `test_integration_panoptic_segmentation`

Occurrences: 1

Context: ...mask_labels"][1].sum().item(), 257036.0)      def test_integration_panoptic_segmentation(self):         # load 2 images and corresponding ...

[View in documentation](test_image_processing_mask2former.py_docs.md)

### `test_integration_semantic_segmentation`

Occurrences: 1

Context: ..."mask_labels"][1].sum().item(), 26259.0)      def test_integration_semantic_segmentation(self):         # load 2 images and corresponding ...

[View in documentation](test_image_processing_mask2former.py_docs.md)

### `test_post_process_instance_segmentation`

Occurrences: 1

Context: ...(segmentation[0].shape, target_sizes[0])      def test_post_process_instance_segmentation(self):         for image_processing_class in self...

[View in documentation](test_image_processing_mask2former.py_docs.md)

### `test_post_process_label_fusing`

Occurrences: 1

Context: ...al(el["segmentation"].shape, (384, 384))      def test_post_process_label_fusing(self):         for image_processing_class in self...

[View in documentation](test_image_processing_mask2former.py_docs.md)

### `test_post_process_panoptic_segmentation`

Occurrences: 1

Context: ...l["segmentation"].shape[1:], (384, 384))      def test_post_process_panoptic_segmentation(self):         for image_processing_class in self...

[View in documentation](test_image_processing_mask2former.py_docs.md)

### `test_post_process_semantic_segmentation`

Occurrences: 1

Context: ...21)         self.assertEqual(rle[1], 45)      def test_post_process_semantic_segmentation(self):         for image_processing_class in self...

[View in documentation](test_image_processing_mask2former.py_docs.md)

### `test_slow_fast_equivalence`

Occurrences: 1

Context: ...m_segments_fused, expected_num_segments)      def test_slow_fast_equivalence(self):         if not self.test_slow_image_proces...

[View in documentation](test_image_processing_mask2former.py_docs.md)

### `test_slow_fast_equivalence_batched`

Occurrences: 1

Context: ..._slow.float(), class_label_fast.float())      def test_slow_fast_equivalence_batched(self):         if not self.test_slow_image_proces...

[View in documentation](test_image_processing_mask2former.py_docs.md)

### `test_slow_image_processor`

Occurrences: 2

Context: ..._slow_fast_equivalence(self):         if not self.test_slow_image_processor or not self.test_fast_image_processor:           ...

[View in documentation](test_image_processing_mask2former.py_docs.md)

### `test_with_size_divisor`

Occurrences: 1

Context: ...format,         )          return inputs      def test_with_size_divisor(self):         size_divisors = [8, 16, 32]       ...

[View in documentation](test_image_processing_mask2former.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...e_utils import ChannelDimension from transformers.testing_utils import require_torch, require_vision from transfo...

[View in documentation](test_image_processing_mask2former.py_docs.md)

### `torch`

Occurrences: 16

Context: ...mage_inputs   if is_torch_available():     import torch      if is_vision_available():         from trans...

[View in documentation](test_image_processing_mask2former.py_docs.md)

### `transformers`

Occurrences: 9

Context: ...from huggingface_hub import hf_hub_download  from transformers.image_utils import ChannelDimension from transfor...

[View in documentation](test_image_processing_mask2former.py_docs.md)

### `transformers.image_utils`

Occurrences: 1

Context: ...from huggingface_hub import hf_hub_download  from transformers.image_utils import ChannelDimension from transformers.testing...

[View in documentation](test_image_processing_mask2former.py_docs.md)

### `transformers.models.mask2former.image_processing_mask2former`

Occurrences: 1

Context: ...ers import Mask2FormerImageProcessor         from transformers.models.mask2former.image_processing_mask2former import binary_mask_to_rle         from transforme...

[View in documentation](test_image_processing_mask2former.py_docs.md)

### `transformers.models.mask2former.modeling_mask2former`

Occurrences: 1

Context: ...ask2former import binary_mask_to_rle         from transformers.models.mask2former.modeling_mask2former import Mask2FormerForUniversalSegmentationOutput ...

[View in documentation](test_image_processing_mask2former.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...sformers.image_utils import ChannelDimension from transformers.testing_utils import require_torch, require_vision from transfo...

[View in documentation](test_image_processing_mask2former.py_docs.md)

### `transformers.tests.models.beit.test_image_processing_beit.prepare_semantic_batch_inputs`

Occurrences: 1

Context: ... example["image"], example["map"]   # Copied from transformers.tests.models.beit.test_image_processing_beit.prepare_semantic_batch_inputs def prepare_semantic_batch_inputs():     ds = loa...

[View in documentation](test_image_processing_mask2former.py_docs.md)

### `transformers.tests.models.beit.test_image_processing_beit.prepare_semantic_single_inputs`

Occurrences: 1

Context: ...     torchify=torchify,         )   # Copied from transformers.tests.models.beit.test_image_processing_beit.prepare_semantic_single_inputs def prepare_semantic_single_inputs():     ds = lo...

[View in documentation](test_image_processing_mask2former.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...g_utils import require_torch, require_vision from transformers.utils import is_torch_available, is_torchvision_availab...

[View in documentation](test_image_processing_mask2former.py_docs.md)

### `unfused_segments`

Occurrences: 2

Context: ...p_mask_area_threshold=0             )             unfused_segments = [el["segments_info"] for el in segmentation]   ...

[View in documentation](test_image_processing_mask2former.py_docs.md)

### `unittest`

Occurrences: 2

Context: ...ons and # limitations under the License.   import unittest  import numpy as np from datasets import load_dat...

[View in documentation](test_image_processing_mask2former.py_docs.md)

### `weird_input_size`

Occurrences: 2

Context: ...class(**image_processor_dict)                 for weird_input_size in weird_input_sizes:                     inputs ...

[View in documentation](test_image_processing_mask2former.py_docs.md)

### `weird_input_sizes`

Occurrences: 2

Context: ...elf):         size_divisors = [8, 16, 32]         weird_input_sizes = [(407, 802), (582, 1094)]         for image_pro...

[View in documentation](test_image_processing_mask2former.py_docs.md)

### `with_segmentation_maps`

Occurrences: 3

Context: ...r_tester,         image_processing_class,         with_segmentation_maps=False,         is_instance_map=False,         seg...

[View in documentation](test_image_processing_mask2former.py_docs.md)

