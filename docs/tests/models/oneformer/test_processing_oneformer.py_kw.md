# Keywords: test_processing_oneformer.py

**File**: `tests/models/oneformer/test_processing_oneformer.py`
**Keywords extracted**: 144

---

## Keyword Index

### `CLIPTokenizer`

Occurrences: 9

Context: ...ion_available():         from transformers import CLIPTokenizer, OneFormerImageProcessor, OneFormerProcessor     ...

[View in documentation](test_processing_oneformer.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2022 HuggingFace Inc. # # Licensed under the Apache License, Versi...

[View in documentation](test_processing_oneformer.py_docs.md)

### `Image`

Occurrences: 6

Context: ...ut  if is_vision_available():     from PIL import Image   def prepare_metadata(class_info_file, repo_path...

[View in documentation](test_processing_oneformer.py_docs.md)

### `OneFormerForUniversalSegmentationOutput`

Occurrences: 2

Context: ...ormers.models.oneformer.modeling_oneformer import OneFormerForUniversalSegmentationOutput  if is_vision_available():     from PIL import Im...

[View in documentation](test_processing_oneformer.py_docs.md)

### `OneFormerImageProcessor`

Occurrences: 9

Context: ...:         from transformers import CLIPTokenizer, OneFormerImageProcessor, OneFormerProcessor         from transformers.mod...

[View in documentation](test_processing_oneformer.py_docs.md)

### `OneFormerProcessingTest`

Occurrences: 1

Context: ...         )   @require_torch @require_vision class OneFormerProcessingTest(unittest.TestCase):     processing_class = OneFor...

[View in documentation](test_processing_oneformer.py_docs.md)

### `OneFormerProcessor`

Occurrences: 9

Context: ...rs import CLIPTokenizer, OneFormerImageProcessor, OneFormerProcessor         from transformers.models.oneformer.image_...

[View in documentation](test_processing_oneformer.py_docs.md)

### `OneFormerProcessorTester`

Occurrences: 2

Context: ...names"] = class_names     return metadata   class OneFormerProcessorTester:     def __init__(         self,         parent, ...

[View in documentation](test_processing_oneformer.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...ss(**self.processor_dict)         # create random PyTorch tensors         image_inputs = self.processing_te...

[View in documentation](test_processing_oneformer.py_docs.md)

### `TemporaryDirectory`

Occurrences: 1

Context: ...ass(**self.processor_dict)          with tempfile.TemporaryDirectory() as tmpdirname:             feat_extract_first.s...

[View in documentation](test_processing_oneformer.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...ire_vision class OneFormerProcessingTest(unittest.TestCase):     processing_class = OneFormerProcessor if (i...

[View in documentation](test_processing_oneformer.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...etadata   class OneFormerProcessorTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_processing_oneformer.py_docs.md)

### `assert_close`

Occurrences: 6

Context: ...  # noqa: E231  # fmt: skip         torch.testing.assert_close(inputs["class_labels"][0], expected_class_labels)...

[View in documentation](test_processing_oneformer.py_docs.md)

### `batch_size`

Occurrences: 19

Context: ...f __init__(         self,         parent,         batch_size=7,         num_channels=3,         min_resolution...

[View in documentation](test_processing_oneformer.py_docs.md)

### `binary_mask_to_rle`

Occurrences: 2

Context: ...odels.oneformer.image_processing_oneformer import binary_mask_to_rle         from transformers.models.oneformer.modeli...

[View in documentation](test_processing_oneformer.py_docs.md)

### `category_id`

Occurrences: 3

Context: ...            inst2class = {segment["id"]: segment["category_id"] for segment in segments_info}              retu...

[View in documentation](test_processing_oneformer.py_docs.md)

### `check_json_file_has_correct_format`

Occurrences: 2

Context: ..._download  from transformers.testing_utils import check_json_file_has_correct_format, require_torch, require_vision from transformers....

[View in documentation](test_processing_oneformer.py_docs.md)

### `class_info`

Occurrences: 2

Context: ...ss_info_file, repo_type="dataset")) as f:         class_info = json.load(f)     metadata = {}     class_names ...

[View in documentation](test_processing_oneformer.py_docs.md)

### `class_info_file`

Occurrences: 14

Context: ...     from PIL import Image   def prepare_metadata(class_info_file, repo_path="shi-labs/oneformer_demo"):     with o...

[View in documentation](test_processing_oneformer.py_docs.md)

### `class_label`

Occurrences: 2

Context: ... check the batch_size             for mask_label, class_label, text_input in zip(mask_labels, class_labels, tex...

[View in documentation](test_processing_oneformer.py_docs.md)

### `class_labels`

Occurrences: 12

Context: ...  mask_labels = inputs["mask_labels"]             class_labels = inputs["class_labels"]             pixel_values...

[View in documentation](test_processing_oneformer.py_docs.md)

### `class_names`

Occurrences: 4

Context: ...  class_info = json.load(f)     metadata = {}     class_names = []     thing_ids = []      for key, info in cla...

[View in documentation](test_processing_oneformer.py_docs.md)

### `class_queries_logits`

Occurrences: 1

Context: ...tput(             # +1 for null class             class_queries_logits=torch.randn((self.batch_size, self.num_queries, s...

[View in documentation](test_processing_oneformer.py_docs.md)

### `comm_get_processor_inputs`

Occurrences: 2

Context: ...ze, expected_sequence_length),         )      def comm_get_processor_inputs(self, with_segmentation_maps=False, is_instance_m...

[View in documentation](test_processing_oneformer.py_docs.md)

### `common`

Occurrences: 5

Context: ...st_call_with_segmentation_maps(self):         def common(is_instance_map=False, segmentation_type=None):  ...

[View in documentation](test_processing_oneformer.py_docs.md)

### `create_panoptic_map`

Occurrences: 9

Context: ...6 * color[1] + 256 * 256 * color[2])          def create_panoptic_map(annotation, segments_info):             annotatio...

[View in documentation](test_processing_oneformer.py_docs.md)

### `datasets`

Occurrences: 1

Context: ...tempfile import unittest  import numpy as np from datasets import load_dataset from huggingface_hub import h...

[View in documentation](test_processing_oneformer.py_docs.md)

### `do_normalize`

Occurrences: 5

Context: ...       size=None,         do_resize=True,         do_normalize=True,         image_mean=[0.5, 0.5, 0.5],        ...

[View in documentation](test_processing_oneformer.py_docs.md)

### `do_reduce_labels`

Occurrences: 11

Context: ...d=[0.5, 0.5, 0.5],         num_labels=10,         do_reduce_labels=False,         ignore_index=255,         max_seq_...

[View in documentation](test_processing_oneformer.py_docs.md)

### `do_resize`

Occurrences: 6

Context: ...   max_resolution=400,         size=None,         do_resize=True,         do_normalize=True,         image_me...

[View in documentation](test_processing_oneformer.py_docs.md)

### `encode_inputs`

Occurrences: 3

Context: ...array(image2), -1, 0)]         inputs = processor.encode_inputs(             pixel_values_list,             ["sem...

[View in documentation](test_processing_oneformer.py_docs.md)

### `encoded_images`

Occurrences: 12

Context: ....Image)          # Test not batched input         encoded_images = processor(image_inputs[0], ["semantic"], return...

[View in documentation](test_processing_oneformer.py_docs.md)

### `equal_resolution`

Occurrences: 7

Context: ...)),         )      def prepare_image_inputs(self, equal_resolution=False, numpify=False, torchify=False):         re...

[View in documentation](test_processing_oneformer.py_docs.md)

### `expected_class_labels`

Occurrences: 12

Context: ...sertEqual(len(inputs["class_labels"]), 2)         expected_class_labels = torch.tensor([4, 17, 32, 42, 12, 3, 5, 0, 43, 9...

[View in documentation](test_processing_oneformer.py_docs.md)

### `expected_height`

Occurrences: 19

Context: ...ge.shape[2]             if w < h:                 expected_height = int(self.size["shortest_edge"] * h / w)        ...

[View in documentation](test_processing_oneformer.py_docs.md)

### `expected_sequence_length`

Occurrences: 16

Context: ...                 expected_height, expected_width, expected_sequence_length = self.get_expected_values([image])              ...

[View in documentation](test_processing_oneformer.py_docs.md)

### `expected_values`

Occurrences: 4

Context: ....size["shortest_edge"]          else:             expected_values = []             for image in image_inputs:      ...

[View in documentation](test_processing_oneformer.py_docs.md)

### `expected_width`

Occurrences: 19

Context: ...lf.size["shortest_edge"] * h / w)                 expected_width = self.size["shortest_edge"]             elif w >...

[View in documentation](test_processing_oneformer.py_docs.md)

### `fake_binary_mask`

Occurrences: 5

Context: ...)      def test_binary_mask_to_rle(self):         fake_binary_mask = np.zeros((20, 50))         fake_binary_mask[0, ...

[View in documentation](test_processing_oneformer.py_docs.md)

### `feat_extract_first`

Occurrences: 5

Context: ...t_extract_from_and_save_pretrained(self):         feat_extract_first = self.feature_extraction_class(**self.processor_...

[View in documentation](test_processing_oneformer.py_docs.md)

### `feat_extract_second`

Occurrences: 2

Context: ...tmpdirname, "processor_config.json"))             feat_extract_second = self.feature_extraction_class.from_pretrained(t...

[View in documentation](test_processing_oneformer.py_docs.md)

### `feature_extraction_class`

Occurrences: 3

Context: ...ttion_common.test_feat_extract_to_json_string     feature_extraction_class = processing_class      def setUp(self):         ...

[View in documentation](test_processing_oneformer.py_docs.md)

### `from_pretrained`

Occurrences: 8

Context: ...processor_dict)         tokenizer = CLIPTokenizer.from_pretrained(self.model_repo)          return {             "i...

[View in documentation](test_processing_oneformer.py_docs.md)

### `get_expected_values`

Occurrences: 8

Context: ...length": self.task_seq_length,         }      def get_expected_values(self, image_inputs, batched=False):         """  ...

[View in documentation](test_processing_oneformer.py_docs.md)

### `get_fake_oneformer_outputs`

Occurrences: 4

Context: ...expected_width, expected_sequence_length      def get_fake_oneformer_outputs(self):         return OneFormerForUniversalSegmen...

[View in documentation](test_processing_oneformer.py_docs.md)

### `hf_hub_download`

Occurrences: 2

Context: ...s import load_dataset from huggingface_hub import hf_hub_download  from transformers.testing_utils import check_jso...

[View in documentation](test_processing_oneformer.py_docs.md)

### `huggingface_hub`

Occurrences: 1

Context: ...umpy as np from datasets import load_dataset from huggingface_hub import hf_hub_download  from transformers.testing...

[View in documentation](test_processing_oneformer.py_docs.md)

### `ignore_index`

Occurrences: 11

Context: ...abels=10,         do_reduce_labels=False,         ignore_index=255,         max_seq_length=77,         task_seq_...

[View in documentation](test_processing_oneformer.py_docs.md)

### `image_inputs`

Occurrences: 37

Context: ...gth,         }      def get_expected_values(self, image_inputs, batched=False):         """         This functio...

[View in documentation](test_processing_oneformer.py_docs.md)

### `image_mean`

Occurrences: 5

Context: ...o_resize=True,         do_normalize=True,         image_mean=[0.5, 0.5, 0.5],         image_std=[0.5, 0.5, 0.5...

[View in documentation](test_processing_oneformer.py_docs.md)

### `image_processing_oneformer`

Occurrences: 1

Context: ...cessor         from transformers.models.oneformer.image_processing_oneformer import binary_mask_to_rle         from transforme...

[View in documentation](test_processing_oneformer.py_docs.md)

### `image_processor`

Occurrences: 25

Context: ...    "num_text": self.num_text,         }          image_processor = OneFormerImageProcessor(**image_processor_dict)...

[View in documentation](test_processing_oneformer.py_docs.md)

### `image_processor_dict`

Occurrences: 2

Context: ...ex      def prepare_processor_dict(self):         image_processor_dict = {             "do_resize": self.do_resize,     ...

[View in documentation](test_processing_oneformer.py_docs.md)

### `image_std`

Occurrences: 5

Context: ...True,         image_mean=[0.5, 0.5, 0.5],         image_std=[0.5, 0.5, 0.5],         num_labels=10,         d...

[View in documentation](test_processing_oneformer.py_docs.md)

### `instance_id_to_semantic_id`

Occurrences: 7

Context: ...ter.num_labels         annotations = None         instance_id_to_semantic_id = None         image_inputs = self.processing_tes...

[View in documentation](test_processing_oneformer.py_docs.md)

### `is_instance_map`

Occurrences: 8

Context: ...cessor_inputs(self, with_segmentation_maps=False, is_instance_map=False, segmentation_type="np"):         processor...

[View in documentation](test_processing_oneformer.py_docs.md)

### `is_torch_available`

Occurrences: 3

Context: ...ch, require_vision from transformers.utils import is_torch_available, is_vision_available  from ...test_image_processi...

[View in documentation](test_processing_oneformer.py_docs.md)

### `is_vision_available`

Occurrences: 4

Context: ...rom transformers.utils import is_torch_available, is_vision_available  from ...test_image_processing_common import prep...

[View in documentation](test_processing_oneformer.py_docs.md)

### `json`

Occurrences: 10

Context: ...ons and # limitations under the License.   import json import os import tempfile import unittest  import...

[View in documentation](test_processing_oneformer.py_docs.md)

### `labels`

Occurrences: 6

Context: ...tester.num_text, 77))          # verify the class labels         self.assertEqual(len(inputs["class_labels...

[View in documentation](test_processing_oneformer.py_docs.md)

### `labels_expanded`

Occurrences: 2

Context: ...s             if is_instance_map:                 labels_expanded = list(range(num_labels)) * 2                 ins...

[View in documentation](test_processing_oneformer.py_docs.md)

### `load_dataset`

Occurrences: 4

Context: ...unittest  import numpy as np from datasets import load_dataset from huggingface_hub import hf_hub_download  from...

[View in documentation](test_processing_oneformer.py_docs.md)

### `longest_edge`

Occurrences: 1

Context: ...resize         self.size = {"shortest_edge": 32, "longest_edge": 1333} if size is None else size         self.do...

[View in documentation](test_processing_oneformer.py_docs.md)

### `mask_label`

Occurrences: 3

Context: ...           # check the batch_size             for mask_label, class_label, text_input in zip(mask_labels, clas...

[View in documentation](test_processing_oneformer.py_docs.md)

### `mask_labels`

Occurrences: 18

Context: ...type=segmentation_type             )              mask_labels = inputs["mask_labels"]             class_labels ...

[View in documentation](test_processing_oneformer.py_docs.md)

### `masks_queries_logits`

Occurrences: 1

Context: ....num_queries, self.num_classes + 1)),             masks_queries_logits=torch.randn((self.batch_size, self.num_queries, s...

[View in documentation](test_processing_oneformer.py_docs.md)

### `max_resolution`

Occurrences: 5

Context: ...um_channels=3,         min_resolution=30,         max_resolution=400,         size=None,         do_resize=True,  ...

[View in documentation](test_processing_oneformer.py_docs.md)

### `max_seq_length`

Occurrences: 13

Context: ...e_labels=False,         ignore_index=255,         max_seq_length=77,         task_seq_length=77,         model_rep...

[View in documentation](test_processing_oneformer.py_docs.md)

### `min_resolution`

Occurrences: 5

Context: ...    batch_size=7,         num_channels=3,         min_resolution=30,         max_resolution=400,         size=None...

[View in documentation](test_processing_oneformer.py_docs.md)

### `model_repo`

Occurrences: 4

Context: ...eq_length=77,         task_seq_length=77,         model_repo="shi-labs/oneformer_ade20k_swin_tiny",         cl...

[View in documentation](test_processing_oneformer.py_docs.md)

### `modeling_oneformer`

Occurrences: 1

Context: ...to_rle         from transformers.models.oneformer.modeling_oneformer import OneFormerForUniversalSegmentationOutput  i...

[View in documentation](test_processing_oneformer.py_docs.md)

### `num_channels`

Occurrences: 11

Context: ...lf,         parent,         batch_size=7,         num_channels=3,         min_resolution=30,         max_resolut...

[View in documentation](test_processing_oneformer.py_docs.md)

### `num_classes`

Occurrences: 2

Context: ...ze = 2         self.num_queries = 10         self.num_classes = 10         self.height = 3         self.width =...

[View in documentation](test_processing_oneformer.py_docs.md)

### `num_labels`

Occurrences: 9

Context: ... 0.5],         image_std=[0.5, 0.5, 0.5],         num_labels=10,         do_reduce_labels=False,         ignor...

[View in documentation](test_processing_oneformer.py_docs.md)

### `num_queries`

Occurrences: 3

Context: ...unctions         self.batch_size = 2         self.num_queries = 10         self.num_classes = 10         self.h...

[View in documentation](test_processing_oneformer.py_docs.md)

### `num_text`

Occurrences: 21

Context: ...  class_info_file="ade20k_panoptic.json",         num_text=10,     ):         self.parent = parent         s...

[View in documentation](test_processing_oneformer.py_docs.md)

### `numpy`

Occurrences: 2

Context: ...import os import tempfile import unittest  import numpy as np from datasets import load_dataset from hugg...

[View in documentation](test_processing_oneformer.py_docs.md)

### `oneformer_demo`

Occurrences: 1

Context: ...are_metadata(class_info_file, repo_path="shi-labs/oneformer_demo"):     with open(hf_hub_download(repo_path, class...

[View in documentation](test_processing_oneformer.py_docs.md)

### `pad_and_return_pixel_mask`

Occurrences: 1

Context: ...mantic_id=instance_id_to_semantic_id,             pad_and_return_pixel_mask=True,         )          return inputs      @unit...

[View in documentation](test_processing_oneformer.py_docs.md)

### `panoptic_map`

Occurrences: 6

Context: ...ch we don't need to make binary masks             panoptic_map = rgb_to_id(annotation)              # create map...

[View in documentation](test_processing_oneformer.py_docs.md)

### `panoptic_map1`

Occurrences: 6

Context: ...         return panoptic_map, inst2class          panoptic_map1, inst2class1 = create_panoptic_map(annotation1, s...

[View in documentation](test_processing_oneformer.py_docs.md)

### `pixel_mask`

Occurrences: 3

Context: ...2, 3, 512, 711))         self.assertEqual(inputs["pixel_mask"].shape, (2, 512, 711))         self.assertEqual(...

[View in documentation](test_processing_oneformer.py_docs.md)

### `pixel_values`

Occurrences: 12

Context: ...age_inputs[0], ["semantic"], return_tensors="pt").pixel_values          expected_height, expected_width, expecte...

[View in documentation](test_processing_oneformer.py_docs.md)

### `pixel_values_list`

Occurrences: 6

Context: ...     # prepare the images and annotations         pixel_values_list = [np.moveaxis(np.array(image1), -1, 0), np.movea...

[View in documentation](test_processing_oneformer.py_docs.md)

### `post_process_functions`

Occurrences: 1

Context: ...  self.model_repo = model_repo          # for the post_process_functions         self.batch_size = 2         self.num_quer...

[View in documentation](test_processing_oneformer.py_docs.md)

### `post_process_instance_segmentation`

Occurrences: 1

Context: ...former_outputs()         segmentation = processor.post_process_instance_segmentation(outputs, threshold=0)          self.assertTrue(le...

[View in documentation](test_processing_oneformer.py_docs.md)

### `post_process_panoptic_segmentation`

Occurrences: 1

Context: ...former_outputs()         segmentation = processor.post_process_panoptic_segmentation(outputs, threshold=0)          self.assertTrue(le...

[View in documentation](test_processing_oneformer.py_docs.md)

### `post_process_semantic_segmentation`

Occurrences: 2

Context: ...ormer_outputs()          segmentation = processor.post_process_semantic_segmentation(outputs)          self.assertEqual(len(segmentati...

[View in documentation](test_processing_oneformer.py_docs.md)

### `prepare_image_inputs`

Occurrences: 7

Context: ...able  from ...test_image_processing_common import prepare_image_inputs   if is_torch_available():     import torch      ...

[View in documentation](test_processing_oneformer.py_docs.md)

### `prepare_metadata`

Occurrences: 2

Context: ...sion_available():     from PIL import Image   def prepare_metadata(class_info_file, repo_path="shi-labs/oneformer_de...

[View in documentation](test_processing_oneformer.py_docs.md)

### `prepare_processor_dict`

Occurrences: 2

Context: ...        self.ignore_index = ignore_index      def prepare_processor_dict(self):         image_processor_dict = {          ...

[View in documentation](test_processing_oneformer.py_docs.md)

### `processing_class`

Occurrences: 7

Context: ...s OneFormerProcessingTest(unittest.TestCase):     processing_class = OneFormerProcessor if (is_vision_available() an...

[View in documentation](test_processing_oneformer.py_docs.md)

### `processing_tester`

Occurrences: 48

Context: ...ocessing_class      def setUp(self):         self.processing_tester = OneFormerProcessorTester(self)      @property  ...

[View in documentation](test_processing_oneformer.py_docs.md)

### `processor_config`

Occurrences: 1

Context: ...file_has_correct_format(os.path.join(tmpdirname, "processor_config.json"))             feat_extract_second = self.fe...

[View in documentation](test_processing_oneformer.py_docs.md)

### `processor_dict`

Occurrences: 7

Context: ...ormerProcessorTester(self)      @property     def processor_dict(self):         return self.processing_tester.prep...

[View in documentation](test_processing_oneformer.py_docs.md)

### `repo_path`

Occurrences: 2

Context: ...ort Image   def prepare_metadata(class_info_file, repo_path="shi-labs/oneformer_demo"):     with open(hf_hub_...

[View in documentation](test_processing_oneformer.py_docs.md)

### `repo_type`

Occurrences: 1

Context: ... open(hf_hub_download(repo_path, class_info_file, repo_type="dataset")) as f:         class_info = json.load(...

[View in documentation](test_processing_oneformer.py_docs.md)

### `require_torch`

Occurrences: 2

Context: ..._utils import check_json_file_has_correct_format, require_torch, require_vision from transformers.utils import is...

[View in documentation](test_processing_oneformer.py_docs.md)

### `require_vision`

Occurrences: 2

Context: ...heck_json_file_has_correct_format, require_torch, require_vision from transformers.utils import is_torch_available...

[View in documentation](test_processing_oneformer.py_docs.md)

### `return_tensors`

Occurrences: 16

Context: ...images = processor(image_inputs[0], ["semantic"], return_tensors="pt").pixel_values          expected_height, expe...

[View in documentation](test_processing_oneformer.py_docs.md)

### `rgb_to_id`

Occurrences: 6

Context: ...tion2 = dataset["train"][1]["label"]          def rgb_to_id(color):             if isinstance(color, np.ndarr...

[View in documentation](test_processing_oneformer.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ...y() as tmpdirname:             feat_extract_first.save_pretrained(tmpdirname)             check_json_file_has_corre...

[View in documentation](test_processing_oneformer.py_docs.md)

### `segmentation_type`

Occurrences: 7

Context: ...h_segmentation_maps=False, is_instance_map=False, segmentation_type="np"):         processor = self.processing_class(...

[View in documentation](test_processing_oneformer.py_docs.md)

### `segments_info`

Occurrences: 16

Context: ...e"]         segments_info1 = dataset["train"][0]["segments_info"]         segments_info2 = dataset["train"][1]["s...

[View in documentation](test_processing_oneformer.py_docs.md)

### `setUp`

Occurrences: 1

Context: ...ture_extraction_class = processing_class      def setUp(self):         self.processing_tester = OneFormer...

[View in documentation](test_processing_oneformer.py_docs.md)

### `shortest_edge`

Occurrences: 7

Context: ... self.do_resize = do_resize         self.size = {"shortest_edge": 32, "longest_edge": 1333} if size is None else ...

[View in documentation](test_processing_oneformer.py_docs.md)

### `target_sizes`

Occurrences: 4

Context: ...g_tester.width,             ),         )          target_sizes = [(1, 4) for i in range(self.processing_tester.b...

[View in documentation](test_processing_oneformer.py_docs.md)

### `task_inputs`

Occurrences: 22

Context: ...ides the expected sequence length         for the task_inputs and text_list_input.         """         if not b...

[View in documentation](test_processing_oneformer.py_docs.md)

### `task_seq_length`

Occurrences: 12

Context: ...ore_index=255,         max_seq_length=77,         task_seq_length=77,         model_repo="shi-labs/oneformer_ade20k...

[View in documentation](test_processing_oneformer.py_docs.md)

### `tempfile`

Occurrences: 2

Context: ...under the License.   import json import os import tempfile import unittest  import numpy as np from datasets...

[View in documentation](test_processing_oneformer.py_docs.md)

### `test_batch_feature`

Occurrences: 1

Context: ..., "task_seq_length"))      @unittest.skip     def test_batch_feature(self):         pass      def test_call_pil(self):...

[View in documentation](test_processing_oneformer.py_docs.md)

### `test_binary_mask_to_rle`

Occurrences: 1

Context: ...mask_labels"][1].sum().item(), 350747.0)      def test_binary_mask_to_rle(self):         fake_binary_mask = np.zeros((20, 5...

[View in documentation](test_processing_oneformer.py_docs.md)

### `test_call_numpy`

Occurrences: 1

Context: ...ze, expected_sequence_length),         )      def test_call_numpy(self):         # Initialize processor         pro...

[View in documentation](test_processing_oneformer.py_docs.md)

### `test_call_pil`

Occurrences: 1

Context: ...f test_batch_feature(self):         pass      def test_call_pil(self):         # Initialize processor         pro...

[View in documentation](test_processing_oneformer.py_docs.md)

### `test_call_pytorch`

Occurrences: 1

Context: ...ze, expected_sequence_length),         )      def test_call_pytorch(self):         # Initialize processor         pro...

[View in documentation](test_processing_oneformer.py_docs.md)

### `test_call_with_segmentation_maps`

Occurrences: 1

Context: ..._extract_first.tokenizer, CLIPTokenizer)      def test_call_with_segmentation_maps(self):         def common(is_instance_map=False, ...

[View in documentation](test_processing_oneformer.py_docs.md)

### `test_feat_extract_from_and_save_pretrained`

Occurrences: 1

Context: ..._init_without_params(self):         pass      def test_feat_extract_from_and_save_pretrained(self):         feat_extract_first = self.feature_...

[View in documentation](test_processing_oneformer.py_docs.md)

### `test_feat_extract_properties`

Occurrences: 1

Context: ...ocessing_tester.prepare_processor_dict()      def test_feat_extract_properties(self):         processor = self.processing_class(...

[View in documentation](test_processing_oneformer.py_docs.md)

### `test_feat_extract_to_json_string`

Occurrences: 1

Context: ... None     # only for test_feat_extracttion_common.test_feat_extract_to_json_string     feature_extraction_class = processing_class  ...

[View in documentation](test_processing_oneformer.py_docs.md)

### `test_feat_extracttion_common`

Occurrences: 1

Context: ...nd is_torch_available()) else None     # only for test_feat_extracttion_common.test_feat_extract_to_json_string     feature_extr...

[View in documentation](test_processing_oneformer.py_docs.md)

### `test_image_processing_common`

Occurrences: 1

Context: ... is_torch_available, is_vision_available  from ...test_image_processing_common import prepare_image_inputs   if is_torch_availab...

[View in documentation](test_processing_oneformer.py_docs.md)

### `test_init_without_params`

Occurrences: 1

Context: ...        return inputs      @unittest.skip     def test_init_without_params(self):         pass      def test_feat_extract_fr...

[View in documentation](test_processing_oneformer.py_docs.md)

### `test_integration_instance_segmentation`

Occurrences: 1

Context: ...mask_labels"][1].sum().item(), 350747.0)      def test_integration_instance_segmentation(self):         # load 2 images and corresponding ...

[View in documentation](test_processing_oneformer.py_docs.md)

### `test_integration_panoptic_segmentation`

Occurrences: 1

Context: ..."mask_labels"][1].sum().item(), 98228.0)      def test_integration_panoptic_segmentation(self):         # load 2 images and corresponding ...

[View in documentation](test_processing_oneformer.py_docs.md)

### `test_integration_semantic_segmentation`

Occurrences: 1

Context: ...tance_map=True, segmentation_type="pil")      def test_integration_semantic_segmentation(self):         # load 2 images and corresponding ...

[View in documentation](test_processing_oneformer.py_docs.md)

### `test_post_process_instance_segmentation`

Occurrences: 1

Context: ...(segmentation[0].shape, target_sizes[0])      def test_post_process_instance_segmentation(self):         image_processor = OneFormerImagePr...

[View in documentation](test_processing_oneformer.py_docs.md)

### `test_post_process_panoptic_segmentation`

Occurrences: 1

Context: ...r.height, self.processing_tester.width))      def test_post_process_panoptic_segmentation(self):         image_processor = OneFormerImagePr...

[View in documentation](test_processing_oneformer.py_docs.md)

### `test_post_process_semantic_segmentation`

Occurrences: 1

Context: ...21)         self.assertEqual(rle[1], 45)      def test_post_process_semantic_segmentation(self):         image_processor = OneFormerImagePr...

[View in documentation](test_processing_oneformer.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...ace_hub import hf_hub_download  from transformers.testing_utils import check_json_file_has_correct_format, requir...

[View in documentation](test_processing_oneformer.py_docs.md)

### `text_input`

Occurrences: 2

Context: ...tch_size             for mask_label, class_label, text_input in zip(mask_labels, class_labels, text_inputs):  ...

[View in documentation](test_processing_oneformer.py_docs.md)

### `text_inputs`

Occurrences: 15

Context: ...pixel_values = inputs["pixel_values"]             text_inputs = inputs["text_inputs"]              # check the ...

[View in documentation](test_processing_oneformer.py_docs.md)

### `text_list_input`

Occurrences: 1

Context: ...d sequence length         for the task_inputs and text_list_input.         """         if not batched:             ...

[View in documentation](test_processing_oneformer.py_docs.md)

### `thing_ids`

Occurrences: 4

Context: ...oad(f)     metadata = {}     class_names = []     thing_ids = []      for key, info in class_info.items():   ...

[View in documentation](test_processing_oneformer.py_docs.md)

### `to_dict`

Occurrences: 2

Context: ...f.assertEqual(feat_extract_second.image_processor.to_dict(), feat_extract_first.image_processor.to_dict()) ...

[View in documentation](test_processing_oneformer.py_docs.md)

### `tokenized_task_inputs`

Occurrences: 12

Context: ...ected_height, expected_width),         )          tokenized_task_inputs = processor(image_inputs[0], ["semantic"], return...

[View in documentation](test_processing_oneformer.py_docs.md)

### `torch`

Occurrences: 16

Context: ...mage_inputs   if is_torch_available():     import torch      if is_vision_available():         from trans...

[View in documentation](test_processing_oneformer.py_docs.md)

### `transformers`

Occurrences: 5

Context: ...from huggingface_hub import hf_hub_download  from transformers.testing_utils import check_json_file_has_correct_...

[View in documentation](test_processing_oneformer.py_docs.md)

### `transformers.models.oneformer.image_processing_oneformer`

Occurrences: 1

Context: ...erImageProcessor, OneFormerProcessor         from transformers.models.oneformer.image_processing_oneformer import binary_mask_to_rle         from transforme...

[View in documentation](test_processing_oneformer.py_docs.md)

### `transformers.models.oneformer.modeling_oneformer`

Occurrences: 1

Context: ..._oneformer import binary_mask_to_rle         from transformers.models.oneformer.modeling_oneformer import OneFormerForUniversalSegmentationOutput  i...

[View in documentation](test_processing_oneformer.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...from huggingface_hub import hf_hub_download  from transformers.testing_utils import check_json_file_has_correct_format, requir...

[View in documentation](test_processing_oneformer.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...orrect_format, require_torch, require_vision from transformers.utils import is_torch_available, is_vision_available  f...

[View in documentation](test_processing_oneformer.py_docs.md)

### `unittest`

Occurrences: 4

Context: ...e.   import json import os import tempfile import unittest  import numpy as np from datasets import load_dat...

[View in documentation](test_processing_oneformer.py_docs.md)

### `with_segmentation_maps`

Occurrences: 3

Context: ...       )      def comm_get_processor_inputs(self, with_segmentation_maps=False, is_instance_map=False, segmentation_type="...

[View in documentation](test_processing_oneformer.py_docs.md)

