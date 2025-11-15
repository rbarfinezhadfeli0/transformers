# Keywords: test_processor_sam2_video.py

**File**: `tests/models/sam2_video/test_processor_sam2_video.py`
**Keywords extracted**: 54

---

## Keyword Index

### `AutoProcessor`

Occurrences: 3

Context: ..._vision_available():     from transformers import AutoProcessor, Sam2ImageProcessorFast, Sam2VideoProcessor, Sam2...

[View in documentation](test_processor_sam2_video.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2025 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_processor_sam2_video.py_docs.md)

### `PyTorch`

Occurrences: 2

Context: ... one specifies numpify=True,         or a list of PyTorch tensors if one specifies torchify=True.         "...

[View in documentation](test_processor_sam2_video.py_docs.md)

### `Sam2ProcessorTest`

Occurrences: 1

Context: ...orch   @require_vision @require_torchvision class Sam2ProcessorTest(unittest.TestCase):     def setUp(self):         ...

[View in documentation](test_processor_sam2_video.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...uire_torchvision class Sam2ProcessorTest(unittest.TestCase):     def setUp(self):         self.tmpdirname = ...

[View in documentation](test_processor_sam2_video.py_docs.md)

### `TypeError`

Occurrences: 1

Context: ...= [[1, 0], [0, 1]]         with self.assertRaises(TypeError):             masks = processor.post_process_mask...

[View in documentation](test_processor_sam2_video.py_docs.md)

### `assert_array_equal`

Occurrences: 2

Context: ...                ):                     np.testing.assert_array_equal(input_feat_extract_item, input_processor_item)   ...

[View in documentation](test_processor_sam2_video.py_docs.md)

### `do_normalize`

Occurrences: 2

Context: ...e_processor_add_kwargs = self.get_image_processor(do_normalize=False, padding_value=1.0)          processor = Sa...

[View in documentation](test_processor_sam2_video.py_docs.md)

### `dummy_masks`

Occurrences: 7

Context: ...ocessor, video_processor=video_processor)         dummy_masks = [torch.ones((1, 3, 5, 5))]          original_si...

[View in documentation](test_processor_sam2_video.py_docs.md)

### `from_pretrained`

Occurrences: 3

Context: ...sor(self, **kwargs):         return AutoProcessor.from_pretrained(self.tmpdirname, **kwargs).image_processor      d...

[View in documentation](test_processor_sam2_video.py_docs.md)

### `get_image_processor`

Occurrences: 6

Context: ...ocessor.save_pretrained(self.tmpdirname)      def get_image_processor(self, **kwargs):         return AutoProcessor.fro...

[View in documentation](test_processor_sam2_video.py_docs.md)

### `get_video_processor`

Occurrences: 5

Context: ...lf.tmpdirname, **kwargs).image_processor      def get_video_processor(self, **kwargs):         return AutoProcessor.fro...

[View in documentation](test_processor_sam2_video.py_docs.md)

### `image_input`

Occurrences: 6

Context: ...cessor, video_processor=video_processor)          image_input = self.prepare_image_inputs()          input_feat...

[View in documentation](test_processor_sam2_video.py_docs.md)

### `image_inputs`

Occurrences: 4

Context: ... one specifies torchify=True.         """         image_inputs = torch.randint(0, 256, size=(1, 3, 30, 400), dty...

[View in documentation](test_processor_sam2_video.py_docs.md)

### `image_processor`

Occurrences: 19

Context: ...     self.tmpdirname = tempfile.mkdtemp()         image_processor = Sam2ImageProcessorFast()         video_processo...

[View in documentation](test_processor_sam2_video.py_docs.md)

### `image_processor_add_kwargs`

Occurrences: 2

Context: ...ocessor.save_pretrained(self.tmpdirname)          image_processor_add_kwargs = self.get_image_processor(do_normalize=False, pa...

[View in documentation](test_processor_sam2_video.py_docs.md)

### `input_feat_extract`

Occurrences: 10

Context: ...mage_input = self.prepare_image_inputs()          input_feat_extract = image_processor(image_input)         input_proc...

[View in documentation](test_processor_sam2_video.py_docs.md)

### `input_feat_extract_item`

Occurrences: 2

Context: ...    if key == "pixel_values":                 for input_feat_extract_item, input_processor_item in zip(                    ...

[View in documentation](test_processor_sam2_video.py_docs.md)

### `input_processor`

Occurrences: 5

Context: ...at_extract = image_processor(image_input)         input_processor = processor(images=image_input)          for key ...

[View in documentation](test_processor_sam2_video.py_docs.md)

### `input_processor_item`

Occurrences: 2

Context: ...es":                 for input_feat_extract_item, input_processor_item in zip(                     input_feat_extract[ke...

[View in documentation](test_processor_sam2_video.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ... require_vision, ) from transformers.utils import is_torch_available, is_vision_available   if is_vision_available(): ...

[View in documentation](test_processor_sam2_video.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...rom transformers.utils import is_torch_available, is_vision_available   if is_vision_available():     from transformers...

[View in documentation](test_processor_sam2_video.py_docs.md)

### `mask_input`

Occurrences: 3

Context: ...image_input = self.prepare_image_inputs()         mask_input = self.prepare_mask_inputs()          input_feat_...

[View in documentation](test_processor_sam2_video.py_docs.md)

### `mask_inputs`

Occurrences: 4

Context: ... one specifies torchify=True.         """         mask_inputs = torch.randint(0, 256, size=(1, 30, 400), dtype=...

[View in documentation](test_processor_sam2_video.py_docs.md)

### `numpy`

Occurrences: 3

Context: ...rt shutil import tempfile import unittest  import numpy as np  from transformers.testing_utils import (  ...

[View in documentation](test_processor_sam2_video.py_docs.md)

### `original_size`

Occurrences: 2

Context: ...tEqual(image.shape, (3, 1024, 1024))          for original_size in input_feat_extract.original_sizes:            ...

[View in documentation](test_processor_sam2_video.py_docs.md)

### `original_sizes`

Occurrences: 6

Context: ...          for original_size in input_feat_extract.original_sizes:             np.testing.assert_array_equal(origin...

[View in documentation](test_processor_sam2_video.py_docs.md)

### `padding_value`

Occurrences: 2

Context: ...gs = self.get_image_processor(do_normalize=False, padding_value=1.0)          processor = Sam2VideoProcessor.from...

[View in documentation](test_processor_sam2_video.py_docs.md)

### `pixel_values`

Occurrences: 2

Context: ...input_feat_extract.keys():             if key == "pixel_values":                 for input_feat_extract_item, in...

[View in documentation](test_processor_sam2_video.py_docs.md)

### `post_process_masks`

Occurrences: 4

Context: ...sizes = [[1764, 2646]]          masks = processor.post_process_masks(dummy_masks, original_sizes)         self.assertE...

[View in documentation](test_processor_sam2_video.py_docs.md)

### `prepare_image_inputs`

Occurrences: 3

Context: ...:         shutil.rmtree(self.tmpdirname)      def prepare_image_inputs(self):         """This function prepares a list o...

[View in documentation](test_processor_sam2_video.py_docs.md)

### `prepare_mask_inputs`

Occurrences: 2

Context: ...mage_inputs]         return image_inputs      def prepare_mask_inputs(self):         """This function prepares a list o...

[View in documentation](test_processor_sam2_video.py_docs.md)

### `require_torch`

Occurrences: 2

Context: ... np  from transformers.testing_utils import (     require_torch,     require_torchvision,     require_vision, ) f...

[View in documentation](test_processor_sam2_video.py_docs.md)

### `require_torchvision`

Occurrences: 2

Context: ...ers.testing_utils import (     require_torch,     require_torchvision,     require_vision, ) from transformers.utils im...

[View in documentation](test_processor_sam2_video.py_docs.md)

### `require_vision`

Occurrences: 2

Context: ...(     require_torch,     require_torchvision,     require_vision, ) from transformers.utils import is_torch_availa...

[View in documentation](test_processor_sam2_video.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ...images=image_input, segmentation_maps=mask_input, return_tensors="pt")         input_processor = processor(images=...

[View in documentation](test_processor_sam2_video.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...age_processor, video_processor)         processor.save_pretrained(self.tmpdirname)      def get_image_processor(sel...

[View in documentation](test_processor_sam2_video.py_docs.md)

### `segmentation_maps`

Occurrences: 2

Context: ...eat_extract = image_processor(images=image_input, segmentation_maps=mask_input, return_tensors="pt")         input_pr...

[View in documentation](test_processor_sam2_video.py_docs.md)

### `setUp`

Occurrences: 1

Context: ...ass Sam2ProcessorTest(unittest.TestCase):     def setUp(self):         self.tmpdirname = tempfile.mkdtemp...

[View in documentation](test_processor_sam2_video.py_docs.md)

### `shutil`

Occurrences: 2

Context: ...sions and # limitations under the License. import shutil import tempfile import unittest  import numpy as ...

[View in documentation](test_processor_sam2_video.py_docs.md)

### `tearDown`

Occurrences: 1

Context: ...lf.tmpdirname, **kwargs).video_processor      def tearDown(self):         shutil.rmtree(self.tmpdirname)    ...

[View in documentation](test_processor_sam2_video.py_docs.md)

### `tempfile`

Occurrences: 2

Context: ...mitations under the License. import shutil import tempfile import unittest  import numpy as np  from transfo...

[View in documentation](test_processor_sam2_video.py_docs.md)

### `test_image_processor_no_masks`

Occurrences: 1

Context: ...ideo_processor, Sam2VideoVideoProcessor)      def test_image_processor_no_masks(self):         image_processor = self.get_image_p...

[View in documentation](test_processor_sam2_video.py_docs.md)

### `test_image_processor_with_masks`

Occurrences: 1

Context: ...qual(original_size, np.array([30, 400]))      def test_image_processor_with_masks(self):         image_processor = self.get_image_p...

[View in documentation](test_processor_sam2_video.py_docs.md)

### `test_post_process_masks`

Occurrences: 1

Context: ...el.shape, (256, 256))      @require_torch     def test_post_process_masks(self):         image_processor = self.get_image_p...

[View in documentation](test_processor_sam2_video.py_docs.md)

### `test_save_load_pretrained_additional_features`

Occurrences: 1

Context: ... mask_inputs]         return mask_inputs      def test_save_load_pretrained_additional_features(self):         image_processor = self.get_image_p...

[View in documentation](test_processor_sam2_video.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...t unittest  import numpy as np  from transformers.testing_utils import (     require_torch,     require_torchvisi...

[View in documentation](test_processor_sam2_video.py_docs.md)

### `to_json_string`

Occurrences: 2

Context: ...       self.assertEqual(processor.image_processor.to_json_string(), image_processor_add_kwargs.to_json_string())  ...

[View in documentation](test_processor_sam2_video.py_docs.md)

### `torch`

Occurrences: 7

Context: ...deoProcessor  if is_torch_available():     import torch   @require_vision @require_torchvision class Sam2...

[View in documentation](test_processor_sam2_video.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...empfile import unittest  import numpy as np  from transformers.testing_utils import (     require_torch,     req...

[View in documentation](test_processor_sam2_video.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...empfile import unittest  import numpy as np  from transformers.testing_utils import (     require_torch,     require_torchvisi...

[View in documentation](test_processor_sam2_video.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...  require_torchvision,     require_vision, ) from transformers.utils import is_torch_available, is_vision_available   ...

[View in documentation](test_processor_sam2_video.py_docs.md)

### `unittest`

Occurrences: 2

Context: ...the License. import shutil import tempfile import unittest  import numpy as np  from transformers.testing_ut...

[View in documentation](test_processor_sam2_video.py_docs.md)

### `video_processor`

Occurrences: 16

Context: ...mage_processor = Sam2ImageProcessorFast()         video_processor = Sam2VideoVideoProcessor()         processor = S...

[View in documentation](test_processor_sam2_video.py_docs.md)

