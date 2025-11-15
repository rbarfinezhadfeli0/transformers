# Keywords: test_image_processing_deformable_detr.py

**File**: `tests/models/deformable_detr/test_image_processing_deformable_detr.py`
**Keywords extracted**: 122

---

## Keyword Index

### `AnnotationFormatTestMixin`

Occurrences: 2

Context: ...able  from ...test_image_processing_common import AnnotationFormatTestMixin, ImageProcessingTestMixin, prepare_image_inputs  ...

[View in documentation](test_image_processing_deformable_detr.py_docs.md)

### `DeformableDetr`

Occurrences: 3

Context: ...est_batched_coco_detection_annotations with Detr->DeformableDetr     def test_batched_coco_detection_annotations(s...

[View in documentation](test_image_processing_deformable_detr.py_docs.md)

### `DeformableDetrImageProcessingTest`

Occurrences: 1

Context: ...         )   @require_torch @require_vision class DeformableDetrImageProcessingTest(AnnotationFormatTestMixin, ImageProcessingTestMix...

[View in documentation](test_image_processing_deformable_detr.py_docs.md)

### `DeformableDetrImageProcessingTester`

Occurrences: 2

Context: ...ocessor, DeformableDetrImageProcessorFast   class DeformableDetrImageProcessingTester:     def __init__(         self,         parent, ...

[View in documentation](test_image_processing_deformable_detr.py_docs.md)

### `DeformableDetrImageProcessor`

Occurrences: 3

Context: ...om PIL import Image      from transformers import DeformableDetrImageProcessor, DeformableDetrImageProcessorFast   class Deforma...

[View in documentation](test_image_processing_deformable_detr.py_docs.md)

### `DeformableDetrImageProcessorFast`

Occurrences: 2

Context: ...transformers import DeformableDetrImageProcessor, DeformableDetrImageProcessorFast   class DeformableDetrImageProcessingTester:     ...

[View in documentation](test_image_processing_deformable_detr.py_docs.md)

### `DetrImageProcessingTest`

Occurrences: 5

Context: ...from tests.models.detr.test_image_processing_detr.DetrImageProcessingTest.test_batched_coco_detection_annotations with Detr...

[View in documentation](test_image_processing_deformable_detr.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2022 HuggingFace Inc. # # Licensed under the Apache License, Versi...

[View in documentation](test_image_processing_deformable_detr.py_docs.md)

### `Image`

Occurrences: 11

Context: ...ch  if is_vision_available():     from PIL import Image      from transformers import DeformableDetrImage...

[View in documentation](test_image_processing_deformable_detr.py_docs.md)

### `ImageProcessingTestMixin`

Occurrences: 2

Context: ...ocessing_common import AnnotationFormatTestMixin, ImageProcessingTestMixin, prepare_image_inputs   if is_torch_available(): ...

[View in documentation](test_image_processing_deformable_detr.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...rmatTestMixin, ImageProcessingTestMixin, unittest.TestCase):     image_processing_class = DeformableDetrImag...

[View in documentation](test_image_processing_deformable_detr.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...lass DeformableDetrImageProcessingTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_image_processing_deformable_detr.py_docs.md)

### `assert_close`

Occurrences: 34

Context: ....2796, 0.3138, 0.3481])             torch.testing.assert_close(encoding["pixel_values"][0, 0, 0, :3], expected_s...

[View in documentation](test_image_processing_deformable_detr.py_docs.md)

### `batch_size`

Occurrences: 5

Context: ...f __init__(         self,         parent,         batch_size=7,         num_channels=3,         min_resolution...

[View in documentation](test_image_processing_deformable_detr.py_docs.md)

### `centre_x`

Occurrences: 4

Context: ...=False, then the annotations are not converted to centre_x, centre_y, width, height             # format and...

[View in documentation](test_image_processing_deformable_detr.py_docs.md)

### `centre_y`

Occurrences: 4

Context: ...en the annotations are not converted to centre_x, centre_y, width, height             # format and not in th...

[View in documentation](test_image_processing_deformable_detr.py_docs.md)

### `class_labels`

Occurrences: 10

Context: ...scrowd"], expected_is_crowd)             # verify class_labels             expected_class_labels = torch.tensor(...

[View in documentation](test_image_processing_deformable_detr.py_docs.md)

### `coco_annotations`

Occurrences: 3

Context: ...   with open("./tests/fixtures/tests_samples/COCO/coco_annotations.txt") as f:             target = json.loads(f.rea...

[View in documentation](test_image_processing_deformable_detr.py_docs.md)

### `coco_panoptic`

Occurrences: 6

Context: ...pathlib.Path("./tests/fixtures/tests_samples/COCO/coco_panoptic")          for image_processing_class in self.ima...

[View in documentation](test_image_processing_deformable_detr.py_docs.md)

### `coco_panoptic_annotations`

Occurrences: 3

Context: ...   with open("./tests/fixtures/tests_samples/COCO/coco_panoptic_annotations.txt") as f:             target = json.loads(f.rea...

[View in documentation](test_image_processing_deformable_detr.py_docs.md)

### `do_convert_annotations`

Occurrences: 5

Context: ...sks=True,                 return_tensors="pt",  # do_convert_annotations=True             )              # Check the pixel...

[View in documentation](test_image_processing_deformable_detr.py_docs.md)

### `do_normalize`

Occurrences: 6

Context: ...       do_resize=True,         size=None,         do_normalize=True,         image_mean=[0.5, 0.5, 0.5],        ...

[View in documentation](test_image_processing_deformable_detr.py_docs.md)

### `do_pad`

Occurrences: 27

Context: ...ale=True,         rescale_factor=1 / 255,         do_pad=True,     ):         # by setting size["longest_e...

[View in documentation](test_image_processing_deformable_detr.py_docs.md)

### `do_rescale`

Occurrences: 6

Context: ... 0.5],         image_std=[0.5, 0.5, 0.5],         do_rescale=True,         rescale_factor=1 / 255,         do_...

[View in documentation](test_image_processing_deformable_detr.py_docs.md)

### `do_resize`

Occurrences: 7

Context: ...esolution=30,         max_resolution=400,         do_resize=True,         size=None,         do_normalize=Tru...

[View in documentation](test_image_processing_deformable_detr.py_docs.md)

### `encoding_cpu`

Occurrences: 23

Context: ...t[1]()          # 1. run processor on CPU         encoding_cpu = processor(images=image, annotations=target, ret...

[View in documentation](test_image_processing_deformable_detr.py_docs.md)

### `encoding_gpu`

Occurrences: 23

Context: ...        # 2. run processor on accelerator         encoding_gpu = processor(images=image, annotations=target, ret...

[View in documentation](test_image_processing_deformable_detr.py_docs.md)

### `equal_resolution`

Occurrences: 3

Context: ...height, width      def prepare_image_inputs(self, equal_resolution=False, numpify=False, torchify=False):         re...

[View in documentation](test_image_processing_deformable_detr.py_docs.md)

### `expected_area`

Occurrences: 4

Context: ...atol=1e-4)              # verify area             expected_area = torch.tensor([5887.9600, 11250.2061, 489353.843...

[View in documentation](test_image_processing_deformable_detr.py_docs.md)

### `expected_boxes_shape`

Occurrences: 4

Context: ...cted_area)             # verify boxes             expected_boxes_shape = torch.Size([6, 4])             self.assertEqual...

[View in documentation](test_image_processing_deformable_detr.py_docs.md)

### `expected_boxes_slice`

Occurrences: 4

Context: ..."boxes"].shape, expected_boxes_shape)             expected_boxes_slice = torch.tensor([0.5503, 0.2765, 0.0604, 0.2215]) ...

[View in documentation](test_image_processing_deformable_detr.py_docs.md)

### `expected_class_labels`

Occurrences: 4

Context: ...wd)             # verify class_labels             expected_class_labels = torch.tensor([75, 75, 63, 65, 17, 17])         ...

[View in documentation](test_image_processing_deformable_detr.py_docs.md)

### `expected_height`

Occurrences: 7

Context: ...ge.shape[2]             if w < h:                 expected_height = int(self.size["shortest_edge"] * h / w)        ...

[View in documentation](test_image_processing_deformable_detr.py_docs.md)

### `expected_image_id`

Occurrences: 4

Context: ...l=1e-3)             # verify image_id             expected_image_id = torch.tensor([39769])             torch.testing...

[View in documentation](test_image_processing_deformable_detr.py_docs.md)

### `expected_is_crowd`

Occurrences: 4

Context: ...age_id)             # verify is_crowd             expected_is_crowd = torch.tensor([0, 0, 0, 0, 0, 0])             to...

[View in documentation](test_image_processing_deformable_detr.py_docs.md)

### `expected_masks_sum`

Occurrences: 3

Context: ...ss_labels)             # verify masks             expected_masks_sum = 822873             relative_error = torch.abs(e...

[View in documentation](test_image_processing_deformable_detr.py_docs.md)

### `expected_orig_size`

Occurrences: 4

Context: ...abels)             # verify orig_size             expected_orig_size = torch.tensor([480, 640])             torch.test...

[View in documentation](test_image_processing_deformable_detr.py_docs.md)

### `expected_output_image_shape`

Occurrences: 1

Context: ...  return expected_height, expected_width      def expected_output_image_shape(self, images):         height, width = self.get_e...

[View in documentation](test_image_processing_deformable_detr.py_docs.md)

### `expected_shape`

Occurrences: 8

Context: ...")              # verify pixel values             expected_shape = torch.Size([1, 3, 800, 1066])             self....

[View in documentation](test_image_processing_deformable_detr.py_docs.md)

### `expected_size`

Occurrences: 4

Context: ..._orig_size)             # verify size             expected_size = torch.tensor([800, 1066])             torch.tes...

[View in documentation](test_image_processing_deformable_detr.py_docs.md)

### `expected_slice`

Occurrences: 4

Context: ...ixel_values"].shape, expected_shape)              expected_slice = torch.tensor([0.2796, 0.3138, 0.3481])         ...

[View in documentation](test_image_processing_deformable_detr.py_docs.md)

### `expected_values`

Occurrences: 4

Context: ....size["shortest_edge"]          else:             expected_values = []             for image in image_inputs:      ...

[View in documentation](test_image_processing_deformable_detr.py_docs.md)

### `expected_width`

Occurrences: 7

Context: ...lf.size["shortest_edge"] * h / w)                 expected_width = self.size["shortest_edge"]             elif w >...

[View in documentation](test_image_processing_deformable_detr.py_docs.md)

### `fast_image_processing_class`

Occurrences: 1

Context: ...eProcessor if is_vision_available() else None     fast_image_processing_class = DeformableDetrImageProcessorFast if is_torchvis...

[View in documentation](test_image_processing_deformable_detr.py_docs.md)

### `file_name`

Occurrences: 4

Context: ...target = json.loads(f.read())          target = {"file_name": "000000039769.png", "image_id": 39769, "segment...

[View in documentation](test_image_processing_deformable_detr.py_docs.md)

### `from_dict`

Occurrences: 2

Context: ...         image_processor = image_processing_class.from_dict(self.image_processor_dict)             self.asser...

[View in documentation](test_image_processing_deformable_detr.py_docs.md)

### `get_expected_values`

Occurrences: 3

Context: ...        "do_pad": self.do_pad,         }      def get_expected_values(self, image_inputs, batched=False):         """  ...

[View in documentation](test_image_processing_deformable_detr.py_docs.md)

### `image_id`

Occurrences: 18

Context: ...target = json.loads(f.read())          target = {"image_id": 39769, "annotations": target}          for imag...

[View in documentation](test_image_processing_deformable_detr.py_docs.md)

### `image_inputs`

Occurrences: 3

Context: ...pad,         }      def get_expected_values(self, image_inputs, batched=False):         """         This functio...

[View in documentation](test_image_processing_deformable_detr.py_docs.md)

### `image_mean`

Occurrences: 6

Context: ...    size=None,         do_normalize=True,         image_mean=[0.5, 0.5, 0.5],         image_std=[0.5, 0.5, 0.5...

[View in documentation](test_image_processing_deformable_detr.py_docs.md)

### `image_processing`

Occurrences: 18

Context: ...g_class in self.image_processor_list:             image_processing = image_processing_class(**self.image_processor_d...

[View in documentation](test_image_processing_deformable_detr.py_docs.md)

### `image_processing_class`

Occurrences: 26

Context: ...ImageProcessingTestMixin, unittest.TestCase):     image_processing_class = DeformableDetrImageProcessor if is_vision_avail...

[View in documentation](test_image_processing_deformable_detr.py_docs.md)

### `image_processor`

Occurrences: 25

Context: ...g_class in self.image_processor_list:             image_processor = image_processing_class.from_dict(self.image_pro...

[View in documentation](test_image_processing_deformable_detr.py_docs.md)

### `image_processor_dict`

Occurrences: 4

Context: ...mageProcessingTester(self)      @property     def image_processor_dict(self):         return self.image_processor_tester...

[View in documentation](test_image_processing_deformable_detr.py_docs.md)

### `image_processor_list`

Occurrences: 10

Context: ...self):         for image_processing_class in self.image_processor_list:             image_processing = image_processing_...

[View in documentation](test_image_processing_deformable_detr.py_docs.md)

### `image_processor_tester`

Occurrences: 2

Context: ...setUp(self):         super().setUp()         self.image_processor_tester = DeformableDetrImageProcessingTester(self)      ...

[View in documentation](test_image_processing_deformable_detr.py_docs.md)

### `image_std`

Occurrences: 6

Context: ...True,         image_mean=[0.5, 0.5, 0.5],         image_std=[0.5, 0.5, 0.5],         do_rescale=True,        ...

[View in documentation](test_image_processing_deformable_detr.py_docs.md)

### `is_crowd`

Occurrences: 4

Context: ...age_id"], expected_image_id)             # verify is_crowd             expected_is_crowd = torch.tensor([0, ...

[View in documentation](test_image_processing_deformable_detr.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...   torch_device, ) from transformers.utils import is_torch_available, is_torchvision_available, is_vision_available  f...

[View in documentation](test_image_processing_deformable_detr.py_docs.md)

### `is_torchvision_available`

Occurrences: 2

Context: ...rom transformers.utils import is_torch_available, is_torchvision_available, is_vision_available  from ...test_image_processi...

[View in documentation](test_image_processing_deformable_detr.py_docs.md)

### `is_vision_available`

Occurrences: 3

Context: ...ort is_torch_available, is_torchvision_available, is_vision_available  from ...test_image_processing_common import Anno...

[View in documentation](test_image_processing_deformable_detr.py_docs.md)

### `json`

Occurrences: 7

Context: ...ons and # limitations under the License.   import json import pathlib import unittest  import numpy as n...

[View in documentation](test_image_processing_deformable_detr.py_docs.md)

### `longest_edge`

Occurrences: 14

Context: ...   do_pad=True,     ):         # by setting size["longest_edge"] > max_resolution we're effectively not testing ...

[View in documentation](test_image_processing_deformable_detr.py_docs.md)

### `masks_path`

Occurrences: 16

Context: ...ations(self):         # prepare image, target and masks_path         image = Image.open("./tests/fixtures/test...

[View in documentation](test_image_processing_deformable_detr.py_docs.md)

### `masks_sum_cpu`

Occurrences: 3

Context: ...       )         )         # verify masks         masks_sum_cpu = encoding_cpu["labels"][0]["masks"].sum()       ...

[View in documentation](test_image_processing_deformable_detr.py_docs.md)

### `masks_sum_gpu`

Occurrences: 2

Context: ... encoding_cpu["labels"][0]["masks"].sum()         masks_sum_gpu = encoding_gpu["labels"][0]["masks"].sum()       ...

[View in documentation](test_image_processing_deformable_detr.py_docs.md)

### `max_height`

Occurrences: 10

Context: ..., dtype=torch.uint8)              # do_pad=False, max_height=100, max_width=100, image=200x100 -> 100x50      ...

[View in documentation](test_image_processing_deformable_detr.py_docs.md)

### `max_resolution`

Occurrences: 6

Context: ...um_channels=3,         min_resolution=30,         max_resolution=400,         do_resize=True,         size=None,  ...

[View in documentation](test_image_processing_deformable_detr.py_docs.md)

### `max_size`

Occurrences: 3

Context: ...       # max size is set; width == size; height > max_size;             # do_pad=False, longest_edge=118, sh...

[View in documentation](test_image_processing_deformable_detr.py_docs.md)

### `max_width`

Occurrences: 10

Context: ...nt8)              # do_pad=False, max_height=100, max_width=100, image=200x100 -> 100x50             image_pr...

[View in documentation](test_image_processing_deformable_detr.py_docs.md)

### `min_resolution`

Occurrences: 5

Context: ...    batch_size=7,         num_channels=3,         min_resolution=30,         max_resolution=400,         do_resize...

[View in documentation](test_image_processing_deformable_detr.py_docs.md)

### `new_bbox`

Occurrences: 4

Context: ...notations_1["annotations"][i]["bbox"]             new_bbox = [                 coords[0] * w_1 / w_0,       ...

[View in documentation](test_image_processing_deformable_detr.py_docs.md)

### `num_channels`

Occurrences: 6

Context: ...lf,         parent,         batch_size=7,         num_channels=3,         min_resolution=30,         max_resolut...

[View in documentation](test_image_processing_deformable_detr.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...mport json import pathlib import unittest  import numpy as np  from transformers.testing_utils import (  ...

[View in documentation](test_image_processing_deformable_detr.py_docs.md)

### `orig_size`

Occurrences: 10

Context: ...ls"], expected_class_labels)             # verify orig_size             expected_orig_size = torch.tensor([48...

[View in documentation](test_image_processing_deformable_detr.py_docs.md)

### `pad_size`

Occurrences: 3

Context: ...max_height": 100, "max_width": 100}, do_pad=True, pad_size={"height": 100, "width": 100}             )      ...

[View in documentation](test_image_processing_deformable_detr.py_docs.md)

### `pathlib`

Occurrences: 4

Context: ...mitations under the License.   import json import pathlib import unittest  import numpy as np  from transfo...

[View in documentation](test_image_processing_deformable_detr.py_docs.md)

### `pixel_values`

Occurrences: 23

Context: ...00, 1066])             self.assertEqual(encoding["pixel_values"].shape, expected_shape)              expected_sl...

[View in documentation](test_image_processing_deformable_detr.py_docs.md)

### `postprocessed_height`

Occurrences: 12

Context: ...eck the pixel values have been padded             postprocessed_height, postprocessed_width = 800, 1066             expe...

[View in documentation](test_image_processing_deformable_detr.py_docs.md)

### `postprocessed_width`

Occurrences: 12

Context: ...ave been padded             postprocessed_height, postprocessed_width = 800, 1066             expected_shape = torch.Si...

[View in documentation](test_image_processing_deformable_detr.py_docs.md)

### `prepare_image_inputs`

Occurrences: 3

Context: ...otationFormatTestMixin, ImageProcessingTestMixin, prepare_image_inputs   if is_torch_available():     import torch  if i...

[View in documentation](test_image_processing_deformable_detr.py_docs.md)

### `prepare_image_processor_dict`

Occurrences: 2

Context: ...cale_factor         self.do_pad = do_pad      def prepare_image_processor_dict(self):         return {             "do_resize": ...

[View in documentation](test_image_processing_deformable_detr.py_docs.md)

### `relative_error`

Occurrences: 4

Context: ...          expected_masks_sum = 822873             relative_error = torch.abs(encoding["labels"][0]["masks"].sum() ...

[View in documentation](test_image_processing_deformable_detr.py_docs.md)

### `require_torch`

Occurrences: 2

Context: ... np  from transformers.testing_utils import (     require_torch,     require_torch_accelerator,     require_visio...

[View in documentation](test_image_processing_deformable_detr.py_docs.md)

### `require_torch_accelerator`

Occurrences: 3

Context: ...ers.testing_utils import (     require_torch,     require_torch_accelerator,     require_vision,     slow,     torch_device, ...

[View in documentation](test_image_processing_deformable_detr.py_docs.md)

### `require_vision`

Occurrences: 2

Context: ...require_torch,     require_torch_accelerator,     require_vision,     slow,     torch_device, ) from transformers....

[View in documentation](test_image_processing_deformable_detr.py_docs.md)

### `rescale_factor`

Occurrences: 5

Context: ...[0.5, 0.5, 0.5],         do_rescale=True,         rescale_factor=1 / 255,         do_pad=True,     ):         # by...

[View in documentation](test_image_processing_deformable_detr.py_docs.md)

### `return_segmentation_masks`

Occurrences: 4

Context: ...         annotations=annotations,                 return_segmentation_masks=True,                 return_tensors="pt",  # do_...

[View in documentation](test_image_processing_deformable_detr.py_docs.md)

### `return_tensors`

Occurrences: 20

Context: ...mage_processing(images=image, annotations=target, return_tensors="pt")              # verify pixel values         ...

[View in documentation](test_image_processing_deformable_detr.py_docs.md)

### `segments_info`

Occurrences: 7

Context: ...le_name": "000000039769.png", "image_id": 39769, "segments_info": target}          masks_path = pathlib.Path("./t...

[View in documentation](test_image_processing_deformable_detr.py_docs.md)

### `setUp`

Occurrences: 2

Context: ... if is_torchvision_available() else None      def setUp(self):         super().setUp()         self.image...

[View in documentation](test_image_processing_deformable_detr.py_docs.md)

### `shortest_edge`

Occurrences: 19

Context: ...:p         size = size if size is not None else {"shortest_edge": 18, "longest_edge": 1333}         self.parent =...

[View in documentation](test_image_processing_deformable_detr.py_docs.md)

### `test_batched_coco_detection_annotations`

Occurrences: 2

Context: ...est_image_processing_detr.DetrImageProcessingTest.test_batched_coco_detection_annotations with Detr->DeformableDetr     def test_batched_co...

[View in documentation](test_image_processing_deformable_detr.py_docs.md)

### `test_batched_coco_panoptic_annotations`

Occurrences: 2

Context: ...est_image_processing_detr.DetrImageProcessingTest.test_batched_coco_panoptic_annotations with Detr->DeformableDetr     def test_batched_co...

[View in documentation](test_image_processing_deformable_detr.py_docs.md)

### `test_call_pytorch_with_coco_detection_annotations`

Occurrences: 1

Context: ...e": 42, "longest_edge": 1333})      @slow     def test_call_pytorch_with_coco_detection_annotations(self):         # prepare image and target        ...

[View in documentation](test_image_processing_deformable_detr.py_docs.md)

### `test_call_pytorch_with_coco_panoptic_annotations`

Occurrences: 1

Context: ...s"][0]["size"], expected_size)      @slow     def test_call_pytorch_with_coco_panoptic_annotations(self):         # prepare image, target and masks_...

[View in documentation](test_image_processing_deformable_detr.py_docs.md)

### `test_fast_processor_equivalence_cpu_accelerator_coco_detection_annotations`

Occurrences: 2

Context: ...est_image_processing_detr.DetrImageProcessingTest.test_fast_processor_equivalence_cpu_accelerator_coco_detection_annotations     def test_fast_processor_equivalence_cpu_accel...

[View in documentation](test_image_processing_deformable_detr.py_docs.md)

### `test_fast_processor_equivalence_cpu_accelerator_coco_panoptic_annotations`

Occurrences: 2

Context: ...est_image_processing_detr.DetrImageProcessingTest.test_fast_processor_equivalence_cpu_accelerator_coco_panoptic_annotations     def test_fast_processor_equivalence_cpu_accel...

[View in documentation](test_image_processing_deformable_detr.py_docs.md)

### `test_image_processing_common`

Occurrences: 1

Context: ...rchvision_available, is_vision_available  from ...test_image_processing_common import AnnotationFormatTestMixin, ImageProcessing...

[View in documentation](test_image_processing_deformable_detr.py_docs.md)

### `test_image_processing_detr`

Occurrences: 5

Context: ...e)      @slow     # Copied from tests.models.detr.test_image_processing_detr.DetrImageProcessingTest.test_batched_coco_detecti...

[View in documentation](test_image_processing_deformable_detr.py_docs.md)

### `test_image_processor_from_dict_with_kwargs`

Occurrences: 1

Context: ...tTrue(hasattr(image_processing, "size"))      def test_image_processor_from_dict_with_kwargs(self):         for image_processing_class in self...

[View in documentation](test_image_processing_deformable_detr.py_docs.md)

### `test_image_processor_properties`

Occurrences: 1

Context: ...or_tester.prepare_image_processor_dict()      def test_image_processor_properties(self):         for image_processing_class in self...

[View in documentation](test_image_processing_deformable_detr.py_docs.md)

### `test_longest_edge_shortest_edge_resizing_strategy`

Occurrences: 1

Context: ...s"].shape, torch.Size([2, 3, 150, 100]))      def test_longest_edge_shortest_edge_resizing_strategy(self):         for image_processing_class in self...

[View in documentation](test_image_processing_deformable_detr.py_docs.md)

### `test_max_width_max_height_resizing_and_pad_strategy`

Occurrences: 2

Context: ...est_image_processing_detr.DetrImageProcessingTest.test_max_width_max_height_resizing_and_pad_strategy with Detr->DeformableDetr     def test_max_width_...

[View in documentation](test_image_processing_deformable_detr.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...t unittest  import numpy as np  from transformers.testing_utils import (     require_torch,     require_torch_acc...

[View in documentation](test_image_processing_deformable_detr.py_docs.md)

### `tests.models.detr.test_image_processing_detr.DetrImageProcessingTest.test_batched_coco_detection_annotations`

Occurrences: 1

Context: ...ze"], expected_size)      @slow     # Copied from tests.models.detr.test_image_processing_detr.DetrImageProcessingTest.test_batched_coco_detection_annotations with Detr->DeformableDetr     def test_batched_co...

[View in documentation](test_image_processing_deformable_detr.py_docs.md)

### `tests.models.detr.test_image_processing_detr.DetrImageProcessingTest.test_batched_coco_panoptic_annotations`

Occurrences: 1

Context: ...ected_boxes_1, atol=1, rtol=1)      # Copied from tests.models.detr.test_image_processing_detr.DetrImageProcessingTest.test_batched_coco_panoptic_annotations with Detr->DeformableDetr     def test_batched_co...

[View in documentation](test_image_processing_deformable_detr.py_docs.md)

### `tests.models.detr.test_image_processing_detr.DetrImageProcessingTest.test_fast_processor_equivalence_cpu_accelerator_coco_detection_annotations`

Occurrences: 1

Context: ...     @require_torch_accelerator     # Copied from tests.models.detr.test_image_processing_detr.DetrImageProcessingTest.test_fast_processor_equivalence_cpu_accelerator_coco_detection_annotations     def test_fast_processor_equivalence_cpu_accel...

[View in documentation](test_image_processing_deformable_detr.py_docs.md)

### `tests.models.detr.test_image_processing_detr.DetrImageProcessingTest.test_fast_processor_equivalence_cpu_accelerator_coco_panoptic_annotations`

Occurrences: 1

Context: ...     @require_torch_accelerator     # Copied from tests.models.detr.test_image_processing_detr.DetrImageProcessingTest.test_fast_processor_equivalence_cpu_accelerator_coco_panoptic_annotations     def test_fast_processor_equivalence_cpu_accel...

[View in documentation](test_image_processing_deformable_detr.py_docs.md)

### `tests.models.detr.test_image_processing_detr.DetrImageProcessingTest.test_max_width_max_height_resizing_and_pad_strategy`

Occurrences: 1

Context: ...ected_boxes_1, atol=1, rtol=1)      # Copied from tests.models.detr.test_image_processing_detr.DetrImageProcessingTest.test_max_width_max_height_resizing_and_pad_strategy with Detr->DeformableDetr     def test_max_width_...

[View in documentation](test_image_processing_deformable_detr.py_docs.md)

### `tests_samples`

Occurrences: 17

Context: ...rget         image = Image.open("./tests/fixtures/tests_samples/COCO/000000039769.png")         with open("./test...

[View in documentation](test_image_processing_deformable_detr.py_docs.md)

### `torch`

Occurrences: 112

Context: ...mage_inputs   if is_torch_available():     import torch  if is_vision_available():     from PIL import Im...

[View in documentation](test_image_processing_deformable_detr.py_docs.md)

### `torch_device`

Occurrences: 3

Context: ...ch_accelerator,     require_vision,     slow,     torch_device, ) from transformers.utils import is_torch_availa...

[View in documentation](test_image_processing_deformable_detr.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...pathlib import unittest  import numpy as np  from transformers.testing_utils import (     require_torch,     req...

[View in documentation](test_image_processing_deformable_detr.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...pathlib import unittest  import numpy as np  from transformers.testing_utils import (     require_torch,     require_torch_acc...

[View in documentation](test_image_processing_deformable_detr.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...equire_vision,     slow,     torch_device, ) from transformers.utils import is_torch_available, is_torchvision_availab...

[View in documentation](test_image_processing_deformable_detr.py_docs.md)

### `unittest`

Occurrences: 2

Context: ... the License.   import json import pathlib import unittest  import numpy as np  from transformers.testing_ut...

[View in documentation](test_image_processing_deformable_detr.py_docs.md)

### `x_max`

Occurrences: 2

Context: ...entre_x, centre_y, width, height to x_min, y_min, x_max, y_max             expected_boxes_0 = torch.vstac...

[View in documentation](test_image_processing_deformable_detr.py_docs.md)

### `x_min`

Occurrences: 2

Context: ...Convert from centre_x, centre_y, width, height to x_min, y_min, x_max, y_max             expected_boxes_0...

[View in documentation](test_image_processing_deformable_detr.py_docs.md)

### `y_max`

Occurrences: 2

Context: ..., centre_y, width, height to x_min, y_min, x_max, y_max             expected_boxes_0 = torch.vstack(     ...

[View in documentation](test_image_processing_deformable_detr.py_docs.md)

### `y_min`

Occurrences: 2

Context: ... from centre_x, centre_y, width, height to x_min, y_min, x_max, y_max             expected_boxes_0 = torc...

[View in documentation](test_image_processing_deformable_detr.py_docs.md)

