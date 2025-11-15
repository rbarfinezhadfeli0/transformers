# Keywords: test_image_processing_rt_detr.py

**File**: `tests/models/rt_detr/test_image_processing_rt_detr.py`
**Keywords extracted**: 101

---

## Keyword Index

### `DetrImageProcessingTest`

Occurrences: 1

Context: ...from tests.models.detr.test_image_processing_detr.DetrImageProcessingTest.test_fast_processor_equivalence_cpu_accelerator_c...

[View in documentation](test_image_processing_rt_detr.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_image_processing_rt_detr.py_docs.md)

### `Image`

Occurrences: 7

Context: ...h   if is_vision_available():     from PIL import Image      from transformers import RTDetrImageProcesso...

[View in documentation](test_image_processing_rt_detr.py_docs.md)

### `ImageProcessingTestMixin`

Occurrences: 2

Context: ...able  from ...test_image_processing_common import ImageProcessingTestMixin, prepare_image_inputs from ...test_processing_com...

[View in documentation](test_image_processing_rt_detr.py_docs.md)

### `RTDetrImageProcessingTester`

Occurrences: 2

Context: ...if is_torch_available():     import torch   class RTDetrImageProcessingTester:     def __init__(         self,         parent, ...

[View in documentation](test_image_processing_rt_detr.py_docs.md)

### `RTDetrImageProcessor`

Occurrences: 2

Context: ...om PIL import Image      from transformers import RTDetrImageProcessor, RTDetrImageProcessorFast  if is_torch_available(...

[View in documentation](test_image_processing_rt_detr.py_docs.md)

### `RtDetrImageProcessingTest`

Occurrences: 1

Context: ...         )   @require_torch @require_vision class RtDetrImageProcessingTest(ImageProcessingTestMixin, unittest.TestCase):    ...

[View in documentation](test_image_processing_rt_detr.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...ProcessingTest(ImageProcessingTestMixin, unittest.TestCase):     image_processing_class = RTDetrImageProcess...

[View in documentation](test_image_processing_rt_detr.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...image_id' key)             with self.assertRaises(ValueError) as e:                 image_processing(images=im...

[View in documentation](test_image_processing_rt_detr.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...orch   class RTDetrImageProcessingTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_image_processing_rt_detr.py_docs.md)

### `assert_close`

Occurrences: 19

Context: ....5490, 0.5647, 0.5725])             torch.testing.assert_close(encoding["pixel_values"][0, 0, 0, :3], expected_s...

[View in documentation](test_image_processing_rt_detr.py_docs.md)

### `batch_size`

Occurrences: 5

Context: ...f __init__(         self,         parent,         batch_size=4,         num_channels=3,         do_resize=True...

[View in documentation](test_image_processing_rt_detr.py_docs.md)

### `centre_x`

Occurrences: 2

Context: ...=False, then the annotations are not converted to centre_x, centre_y, width, height             # format and...

[View in documentation](test_image_processing_rt_detr.py_docs.md)

### `centre_y`

Occurrences: 2

Context: ...en the annotations are not converted to centre_x, centre_y, width, height             # format and not in th...

[View in documentation](test_image_processing_rt_detr.py_docs.md)

### `class_labels`

Occurrences: 5

Context: ...scrowd"], expected_is_crowd)             # verify class_labels             expected_class_labels = torch.tensor(...

[View in documentation](test_image_processing_rt_detr.py_docs.md)

### `coco_annotations`

Occurrences: 4

Context: ...   with open("./tests/fixtures/tests_samples/COCO/coco_annotations.txt") as f:             target = json.loads(f.rea...

[View in documentation](test_image_processing_rt_detr.py_docs.md)

### `do_convert_annotations`

Occurrences: 3

Context: ...sks=True,                 return_tensors="pt",  # do_convert_annotations=True             )              # Check the pixel...

[View in documentation](test_image_processing_rt_detr.py_docs.md)

### `do_normalize`

Occurrences: 5

Context: ...ale=True,         rescale_factor=1 / 255,         do_normalize=False,         do_pad=False,         return_tenso...

[View in documentation](test_image_processing_rt_detr.py_docs.md)

### `do_pad`

Occurrences: 5

Context: ...ctor=1 / 255,         do_normalize=False,         do_pad=False,         return_tensors="pt",     ):       ...

[View in documentation](test_image_processing_rt_detr.py_docs.md)

### `do_rescale`

Occurrences: 6

Context: ...       do_resize=True,         size=None,         do_rescale=True,         rescale_factor=1 / 255,         do_...

[View in documentation](test_image_processing_rt_detr.py_docs.md)

### `do_resize`

Occurrences: 6

Context: ...    batch_size=4,         num_channels=3,         do_resize=True,         size=None,         do_rescale=True,...

[View in documentation](test_image_processing_rt_detr.py_docs.md)

### `encoding_cpu`

Occurrences: 11

Context: ...st[1]()         # 1. run processor on CPU         encoding_cpu = processor(images=image, annotations=target, ret...

[View in documentation](test_image_processing_rt_detr.py_docs.md)

### `encoding_gpu`

Occurrences: 11

Context: ...        # 2. run processor on accelerator         encoding_gpu = processor(images=image, annotations=target, ret...

[View in documentation](test_image_processing_rt_detr.py_docs.md)

### `equal_resolution`

Occurrences: 3

Context: ...height, width      def prepare_image_inputs(self, equal_resolution=False, numpify=False, torchify=False):         re...

[View in documentation](test_image_processing_rt_detr.py_docs.md)

### `expected_area`

Occurrences: 2

Context: ...atol=1e-4)              # verify area             expected_area = torch.tensor([2827.9883, 5403.4761, 235036.7344...

[View in documentation](test_image_processing_rt_detr.py_docs.md)

### `expected_boxes_shape`

Occurrences: 2

Context: ...cted_area)             # verify boxes             expected_boxes_shape = torch.Size([6, 4])             self.assertEqual...

[View in documentation](test_image_processing_rt_detr.py_docs.md)

### `expected_boxes_slice`

Occurrences: 2

Context: ..."boxes"].shape, expected_boxes_shape)             expected_boxes_slice = torch.tensor([0.5503, 0.2765, 0.0604, 0.2215]) ...

[View in documentation](test_image_processing_rt_detr.py_docs.md)

### `expected_class_labels`

Occurrences: 2

Context: ...wd)             # verify class_labels             expected_class_labels = torch.tensor([75, 75, 63, 65, 17, 17])         ...

[View in documentation](test_image_processing_rt_detr.py_docs.md)

### `expected_image_id`

Occurrences: 2

Context: ...l=1e-3)             # verify image_id             expected_image_id = torch.tensor([39769])             torch.testing...

[View in documentation](test_image_processing_rt_detr.py_docs.md)

### `expected_is_crowd`

Occurrences: 2

Context: ...age_id)             # verify is_crowd             expected_is_crowd = torch.tensor([0, 0, 0, 0, 0, 0])             to...

[View in documentation](test_image_processing_rt_detr.py_docs.md)

### `expected_orig_size`

Occurrences: 2

Context: ...abels)             # verify orig_size             expected_orig_size = torch.tensor([480, 640])             torch.test...

[View in documentation](test_image_processing_rt_detr.py_docs.md)

### `expected_output_image_shape`

Occurrences: 1

Context: ... self.size["height"], self.size["width"]      def expected_output_image_shape(self, images):         height, width = self.get_e...

[View in documentation](test_image_processing_rt_detr.py_docs.md)

### `expected_shape`

Occurrences: 8

Context: ...")              # verify pixel values             expected_shape = torch.Size([1, 3, 640, 640])             self.a...

[View in documentation](test_image_processing_rt_detr.py_docs.md)

### `expected_size`

Occurrences: 2

Context: ..._orig_size)             # verify size             expected_size = torch.tensor([640, 640])             torch.test...

[View in documentation](test_image_processing_rt_detr.py_docs.md)

### `expected_slice`

Occurrences: 4

Context: ...ixel_values"].shape, expected_shape)              expected_slice = torch.tensor([0.5490, 0.5647, 0.5725])         ...

[View in documentation](test_image_processing_rt_detr.py_docs.md)

### `expected_slices`

Occurrences: 2

Context: ... # verify pixel values: output values             expected_slices = torch.tensor(                 [                ...

[View in documentation](test_image_processing_rt_detr.py_docs.md)

### `fast_image_processing_class`

Occurrences: 1

Context: ...eProcessor if is_vision_available() else None     fast_image_processing_class = RTDetrImageProcessorFast if is_torchvision_avai...

[View in documentation](test_image_processing_rt_detr.py_docs.md)

### `from_dict`

Occurrences: 1

Context: ...         image_processor = image_processing_class.from_dict(self.image_processor_dict)             self.asser...

[View in documentation](test_image_processing_rt_detr.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...        image_processing = image_processing_class.from_pretrained("PekingU/rtdetr_r50vd")              # legal enco...

[View in documentation](test_image_processing_rt_detr.py_docs.md)

### `get_expected_values`

Occurrences: 2

Context: ...tensors": self.return_tensors,         }      def get_expected_values(self):         return self.size["height"], self.s...

[View in documentation](test_image_processing_rt_detr.py_docs.md)

### `image_id`

Occurrences: 11

Context: ...target = json.loads(f.read())          params = {"image_id": 39769, "annotations": target}          for imag...

[View in documentation](test_image_processing_rt_detr.py_docs.md)

### `image_processing`

Occurrences: 24

Context: ...g_class in self.image_processor_list:             image_processing = image_processing_class(**self.image_processor_d...

[View in documentation](test_image_processing_rt_detr.py_docs.md)

### `image_processing_class`

Occurrences: 15

Context: ...ImageProcessingTestMixin, unittest.TestCase):     image_processing_class = RTDetrImageProcessor if is_vision_available() e...

[View in documentation](test_image_processing_rt_detr.py_docs.md)

### `image_processor`

Occurrences: 2

Context: ...g_class in self.image_processor_list:             image_processor = image_processing_class.from_dict(self.image_pro...

[View in documentation](test_image_processing_rt_detr.py_docs.md)

### `image_processor_dict`

Occurrences: 5

Context: ...mageProcessingTester(self)      @property     def image_processor_dict(self):         return self.image_processor_tester...

[View in documentation](test_image_processing_rt_detr.py_docs.md)

### `image_processor_list`

Occurrences: 8

Context: ...self):         for image_processing_class in self.image_processor_list:             image_processing = image_processing_...

[View in documentation](test_image_processing_rt_detr.py_docs.md)

### `image_processor_tester`

Occurrences: 2

Context: ...setUp(self):         super().setUp()         self.image_processor_tester = RTDetrImageProcessingTester(self)      @propert...

[View in documentation](test_image_processing_rt_detr.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...e. import json import unittest  from transformers.image_utils import load_image from transformers.testing_utils...

[View in documentation](test_image_processing_rt_detr.py_docs.md)

### `images_urls`

Occurrences: 2

Context: ..._multiple_images_processor_outputs(self):         images_urls = [             "http://images.cocodataset.org/va...

[View in documentation](test_image_processing_rt_detr.py_docs.md)

### `is_crowd`

Occurrences: 2

Context: ...age_id"], expected_image_id)             # verify is_crowd             expected_is_crowd = torch.tensor([0, ...

[View in documentation](test_image_processing_rt_detr.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...   torch_device, ) from transformers.utils import is_torch_available, is_torchvision_available, is_vision_available  f...

[View in documentation](test_image_processing_rt_detr.py_docs.md)

### `is_torchvision_available`

Occurrences: 2

Context: ...rom transformers.utils import is_torch_available, is_torchvision_available, is_vision_available  from ...test_image_processi...

[View in documentation](test_image_processing_rt_detr.py_docs.md)

### `is_vision_available`

Occurrences: 3

Context: ...ort is_torch_available, is_torchvision_available, is_vision_available  from ...test_image_processing_common import Imag...

[View in documentation](test_image_processing_rt_detr.py_docs.md)

### `json`

Occurrences: 5

Context: ...sions and # limitations under the License. import json import unittest  from transformers.image_utils im...

[View in documentation](test_image_processing_rt_detr.py_docs.md)

### `load_image`

Occurrences: 2

Context: ...rt unittest  from transformers.image_utils import load_image from transformers.testing_utils import (     requ...

[View in documentation](test_image_processing_rt_detr.py_docs.md)

### `max_resolution`

Occurrences: 1

Context: ...nnels,             min_resolution=30,             max_resolution=400,             equal_resolution=equal_resolutio...

[View in documentation](test_image_processing_rt_detr.py_docs.md)

### `min_resolution`

Occurrences: 1

Context: ...      num_channels=self.num_channels,             min_resolution=30,             max_resolution=400,             e...

[View in documentation](test_image_processing_rt_detr.py_docs.md)

### `new_bbox`

Occurrences: 2

Context: ...notations_1["annotations"][i]["bbox"]             new_bbox = [                 coords[0] * w_1 / w_0,       ...

[View in documentation](test_image_processing_rt_detr.py_docs.md)

### `num_channels`

Occurrences: 6

Context: ...lf,         parent,         batch_size=4,         num_channels=3,         do_resize=True,         size=None,    ...

[View in documentation](test_image_processing_rt_detr.py_docs.md)

### `orig_size`

Occurrences: 5

Context: ...ls"], expected_class_labels)             # verify orig_size             expected_orig_size = torch.tensor([48...

[View in documentation](test_image_processing_rt_detr.py_docs.md)

### `pixel_values`

Occurrences: 13

Context: ...640, 640])             self.assertEqual(encoding["pixel_values"].shape, expected_shape)              expected_sl...

[View in documentation](test_image_processing_rt_detr.py_docs.md)

### `postprocessed_height`

Occurrences: 6

Context: ...eck the pixel values have been padded             postprocessed_height, postprocessed_width = 640, 640             expec...

[View in documentation](test_image_processing_rt_detr.py_docs.md)

### `postprocessed_width`

Occurrences: 6

Context: ...ave been padded             postprocessed_height, postprocessed_width = 640, 640             expected_shape = torch.Siz...

[View in documentation](test_image_processing_rt_detr.py_docs.md)

### `prepare_image_inputs`

Occurrences: 3

Context: ...rocessing_common import ImageProcessingTestMixin, prepare_image_inputs from ...test_processing_common import url_to_loca...

[View in documentation](test_image_processing_rt_detr.py_docs.md)

### `prepare_image_processor_dict`

Occurrences: 2

Context: ...    self.return_tensors = return_tensors      def prepare_image_processor_dict(self):         return {             "do_resize": ...

[View in documentation](test_image_processing_rt_detr.py_docs.md)

### `require_torch`

Occurrences: 2

Context: ...mage from transformers.testing_utils import (     require_torch,     require_torch_accelerator,     require_torch...

[View in documentation](test_image_processing_rt_detr.py_docs.md)

### `require_torch_accelerator`

Occurrences: 2

Context: ...ers.testing_utils import (     require_torch,     require_torch_accelerator,     require_torchvision,     require_vision,    ...

[View in documentation](test_image_processing_rt_detr.py_docs.md)

### `require_torchvision`

Occurrences: 2

Context: ...require_torch,     require_torch_accelerator,     require_torchvision,     require_vision,     slow,     torch_device, ...

[View in documentation](test_image_processing_rt_detr.py_docs.md)

### `require_vision`

Occurrences: 2

Context: ...e_torch_accelerator,     require_torchvision,     require_vision,     slow,     torch_device, ) from transformers....

[View in documentation](test_image_processing_rt_detr.py_docs.md)

### `rescale_factor`

Occurrences: 6

Context: ...      size=None,         do_rescale=True,         rescale_factor=1 / 255,         do_normalize=False,         do_p...

[View in documentation](test_image_processing_rt_detr.py_docs.md)

### `return_segmentation_masks`

Occurrences: 2

Context: ...         annotations=annotations,                 return_segmentation_masks=True,                 return_tensors="pt",  # do_...

[View in documentation](test_image_processing_rt_detr.py_docs.md)

### `return_tensors`

Occurrences: 20

Context: ...do_normalize=False,         do_pad=False,         return_tensors="pt",     ):         self.parent = parent        ...

[View in documentation](test_image_processing_rt_detr.py_docs.md)

### `setUp`

Occurrences: 2

Context: ... if is_torchvision_available() else None      def setUp(self):         super().setUp()         self.image...

[View in documentation](test_image_processing_rt_detr.py_docs.md)

### `test_batched_coco_detection_annotations`

Occurrences: 1

Context: ..._slices, rtol=1e-5, atol=1e-5)      @slow     def test_batched_coco_detection_annotations(self):         image_0 = Image.open("./tests/fixt...

[View in documentation](test_image_processing_rt_detr.py_docs.md)

### `test_call_pytorch_with_coco_detection_annotations`

Occurrences: 1

Context: ...nnotations (4) do not match.")      @slow     def test_call_pytorch_with_coco_detection_annotations(self):         # prepare image and target        ...

[View in documentation](test_image_processing_rt_detr.py_docs.md)

### `test_fast_processor_equivalence_cpu_accelerator_coco_detection_annotations`

Occurrences: 2

Context: ...est_image_processing_detr.DetrImageProcessingTest.test_fast_processor_equivalence_cpu_accelerator_coco_detection_annotations     def test_fast_processor_equivalence_cpu_accel...

[View in documentation](test_image_processing_rt_detr.py_docs.md)

### `test_image_processing_common`

Occurrences: 1

Context: ...rchvision_available, is_vision_available  from ...test_image_processing_common import ImageProcessingTestMixin, prepare_image_in...

[View in documentation](test_image_processing_rt_detr.py_docs.md)

### `test_image_processing_detr`

Occurrences: 1

Context: ...e_torchvision     # Copied from tests.models.detr.test_image_processing_detr.DetrImageProcessingTest.test_fast_processor_equiv...

[View in documentation](test_image_processing_rt_detr.py_docs.md)

### `test_image_processor_from_dict_with_kwargs`

Occurrences: 1

Context: ...ttr(image_processing, "return_tensors"))      def test_image_processor_from_dict_with_kwargs(self):         for image_processing_class in self...

[View in documentation](test_image_processing_rt_detr.py_docs.md)

### `test_image_processor_outputs`

Occurrences: 1

Context: ...s"][0]["size"], expected_size)      @slow     def test_image_processor_outputs(self):         image = Image.open("./tests/fixtur...

[View in documentation](test_image_processing_rt_detr.py_docs.md)

### `test_image_processor_properties`

Occurrences: 1

Context: ...or_tester.prepare_image_processor_dict()      def test_image_processor_properties(self):         for image_processing_class in self...

[View in documentation](test_image_processing_rt_detr.py_docs.md)

### `test_multiple_images_processor_outputs`

Occurrences: 1

Context: ...], expected_slice, rtol=1e-5, atol=1e-5)      def test_multiple_images_processor_outputs(self):         images_urls = [             "http:...

[View in documentation](test_image_processing_rt_detr.py_docs.md)

### `test_processing_common`

Occurrences: 1

Context: ...ProcessingTestMixin, prepare_image_inputs from ...test_processing_common import url_to_local_path   if is_vision_available...

[View in documentation](test_image_processing_rt_detr.py_docs.md)

### `test_valid_coco_detection_annotations`

Occurrences: 1

Context: ...sor.size, {"height": 640, "width": 640})      def test_valid_coco_detection_annotations(self):         # prepare image and target        ...

[View in documentation](test_image_processing_rt_detr.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...s.image_utils import load_image from transformers.testing_utils import (     require_torch,     require_torch_acc...

[View in documentation](test_image_processing_rt_detr.py_docs.md)

### `tests.models.detr.test_image_processing_detr.DetrImageProcessingTest.test_fast_processor_equivalence_cpu_accelerator_coco_detection_annotations`

Occurrences: 1

Context: ...erator     @require_torchvision     # Copied from tests.models.detr.test_image_processing_detr.DetrImageProcessingTest.test_fast_processor_equivalence_cpu_accelerator_coco_detection_annotations     def test_fast_processor_equivalence_cpu_accel...

[View in documentation](test_image_processing_rt_detr.py_docs.md)

### `tests_samples`

Occurrences: 10

Context: ...rget         image = Image.open("./tests/fixtures/tests_samples/COCO/000000039769.png")         with open("./test...

[View in documentation](test_image_processing_rt_detr.py_docs.md)

### `torch`

Occurrences: 48

Context: ...rocessorFast  if is_torch_available():     import torch   class RTDetrImageProcessingTester:     def __in...

[View in documentation](test_image_processing_rt_detr.py_docs.md)

### `torch_device`

Occurrences: 2

Context: ...re_torchvision,     require_vision,     slow,     torch_device, ) from transformers.utils import is_torch_availa...

[View in documentation](test_image_processing_rt_detr.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...er the License. import json import unittest  from transformers.image_utils import load_image from transformers.t...

[View in documentation](test_image_processing_rt_detr.py_docs.md)

### `transformers.image_utils`

Occurrences: 1

Context: ...er the License. import json import unittest  from transformers.image_utils import load_image from transformers.testing_utils...

[View in documentation](test_image_processing_rt_detr.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...m transformers.image_utils import load_image from transformers.testing_utils import (     require_torch,     require_torch_acc...

[View in documentation](test_image_processing_rt_detr.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...equire_vision,     slow,     torch_device, ) from transformers.utils import is_torch_available, is_torchvision_availab...

[View in documentation](test_image_processing_rt_detr.py_docs.md)

### `unittest`

Occurrences: 2

Context: ...limitations under the License. import json import unittest  from transformers.image_utils import load_image ...

[View in documentation](test_image_processing_rt_detr.py_docs.md)

### `url_to_local_path`

Occurrences: 2

Context: ...mage_inputs from ...test_processing_common import url_to_local_path   if is_vision_available():     from PIL import I...

[View in documentation](test_image_processing_rt_detr.py_docs.md)

### `x_max`

Occurrences: 1

Context: ...entre_x, centre_y, width, height to x_min, y_min, x_max, y_max             expected_boxes_0 = torch.vstac...

[View in documentation](test_image_processing_rt_detr.py_docs.md)

### `x_min`

Occurrences: 1

Context: ...Convert from centre_x, centre_y, width, height to x_min, y_min, x_max, y_max             expected_boxes_0...

[View in documentation](test_image_processing_rt_detr.py_docs.md)

### `y_max`

Occurrences: 1

Context: ..., centre_y, width, height to x_min, y_min, x_max, y_max             expected_boxes_0 = torch.vstack(     ...

[View in documentation](test_image_processing_rt_detr.py_docs.md)

### `y_min`

Occurrences: 1

Context: ... from centre_x, centre_y, width, height to x_min, y_min, x_max, y_max             expected_boxes_0 = torc...

[View in documentation](test_image_processing_rt_detr.py_docs.md)

