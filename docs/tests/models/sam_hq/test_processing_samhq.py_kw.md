# Keywords: test_processing_samhq.py

**File**: `tests/models/sam_hq/test_processing_samhq.py`
**Keywords extracted**: 63

---

## Keyword Index

### `AutoProcessor`

Occurrences: 2

Context: ...om PIL import Image      from transformers import AutoProcessor, SamHQProcessor, SamImageProcessor  if is_torch_a...

[View in documentation](test_processing_samhq.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2023 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_processing_samhq.py_docs.md)

### `Image`

Occurrences: 2

Context: ...s   if is_vision_available():     from PIL import Image      from transformers import AutoProcessor, SamH...

[View in documentation](test_processing_samhq.py_docs.md)

### `ProcessorTesterMixin`

Occurrences: 3

Context: ..._available  from ...test_processing_common import ProcessorTesterMixin, prepare_image_inputs   if is_vision_available():...

[View in documentation](test_processing_samhq.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ... one specifies numpify=True,         or a list of PyTorch tensors if one specifies torchify=True.         "...

[View in documentation](test_processing_samhq.py_docs.md)

### `SamHQProcessorTest`

Occurrences: 1

Context: ...orch   @require_vision @require_torchvision class SamHQProcessorTest(ProcessorTesterMixin, unittest.TestCase):     pro...

[View in documentation](test_processing_samhq.py_docs.md)

### `SamImageProcessor`

Occurrences: 2

Context: ...ransformers import AutoProcessor, SamHQProcessor, SamImageProcessor  if is_torch_available():     import torch   @req...

[View in documentation](test_processing_samhq.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...SamHQProcessorTest(ProcessorTesterMixin, unittest.TestCase):     processor_class = SamHQProcessor      @clas...

[View in documentation](test_processing_samhq.py_docs.md)

### `TypeError`

Occurrences: 1

Context: ...= [[1, 0], [0, 1]]         with self.assertRaises(TypeError):             masks = processor.post_process_mask...

[View in documentation](test_processing_samhq.py_docs.md)

### `assert_array_equal`

Occurrences: 2

Context: ...at_extract.original_sizes:             np.testing.assert_array_equal(original_size, np.array([30, 400]))          for ...

[View in documentation](test_processing_samhq.py_docs.md)

### `dummy_masks`

Occurrences: 7

Context: ...rocessor(image_processor=image_processor)         dummy_masks = [torch.ones((1, 3, 5, 5))]          original_si...

[View in documentation](test_processing_samhq.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ...sor(self, **kwargs):         return AutoProcessor.from_pretrained(self.tmpdirname, **kwargs).image_processor      @...

[View in documentation](test_processing_samhq.py_docs.md)

### `get_image_processor`

Occurrences: 4

Context: ...ocessor.save_pretrained(self.tmpdirname)      def get_image_processor(self, **kwargs):         return AutoProcessor.fro...

[View in documentation](test_processing_samhq.py_docs.md)

### `image_input`

Occurrences: 6

Context: ...ocessor(image_processor=image_processor)          image_input = self.prepare_image_inputs()          input_feat...

[View in documentation](test_processing_samhq.py_docs.md)

### `image_processor`

Occurrences: 14

Context: ...     self.tmpdirname = tempfile.mkdtemp()         image_processor = SamImageProcessor()         processor = SamHQPr...

[View in documentation](test_processing_samhq.py_docs.md)

### `input_feat_extract`

Occurrences: 10

Context: ...mage_input = self.prepare_image_inputs()          input_feat_extract = image_processor(image_input, return_tensors="pt...

[View in documentation](test_processing_samhq.py_docs.md)

### `input_processor`

Occurrences: 4

Context: ...ocessor(image_input, return_tensors="pt")         input_processor = processor(images=image_input, return_tensors="p...

[View in documentation](test_processing_samhq.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...on, require_vision from transformers.utils import is_torch_available, is_vision_available  from ...test_processing_com...

[View in documentation](test_processing_samhq.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...rom transformers.utils import is_torch_available, is_vision_available  from ...test_processing_common import ProcessorT...

[View in documentation](test_processing_samhq.py_docs.md)

### `mask_input`

Occurrences: 3

Context: ...image_input = self.prepare_image_inputs()         mask_input = self.prepare_mask_inputs()          input_feat_...

[View in documentation](test_processing_samhq.py_docs.md)

### `mask_inputs`

Occurrences: 4

Context: ... one specifies torchify=True.         """         mask_inputs = [np.random.randint(255, size=(30, 400), dtype=n...

[View in documentation](test_processing_samhq.py_docs.md)

### `numpy`

Occurrences: 2

Context: ...rt shutil import tempfile import unittest  import numpy as np  from transformers.testing_utils import req...

[View in documentation](test_processing_samhq.py_docs.md)

### `original_size`

Occurrences: 2

Context: ...tEqual(image.shape, (3, 1024, 1024))          for original_size in input_feat_extract.original_sizes:            ...

[View in documentation](test_processing_samhq.py_docs.md)

### `original_sizes`

Occurrences: 6

Context: ...          for original_size in input_feat_extract.original_sizes:             np.testing.assert_array_equal(origin...

[View in documentation](test_processing_samhq.py_docs.md)

### `pixel_values`

Occurrences: 1

Context: ...ta=1e-2)          for image in input_feat_extract.pixel_values:             self.assertEqual(image.shape, (3, 10...

[View in documentation](test_processing_samhq.py_docs.md)

### `post_process_masks`

Occurrences: 4

Context: ...ut_size = [[683, 1024]]         masks = processor.post_process_masks(dummy_masks, original_sizes, reshaped_input_size)...

[View in documentation](test_processing_samhq.py_docs.md)

### `prepare_image_inputs`

Occurrences: 5

Context: ...st_processing_common import ProcessorTesterMixin, prepare_image_inputs   if is_vision_available():     from PIL import I...

[View in documentation](test_processing_samhq.py_docs.md)

### `prepare_mask_inputs`

Occurrences: 2

Context: ...""         return prepare_image_inputs()      def prepare_mask_inputs(self):         """This function prepares a list o...

[View in documentation](test_processing_samhq.py_docs.md)

### `processor_class`

Occurrences: 1

Context: ...est(ProcessorTesterMixin, unittest.TestCase):     processor_class = SamHQProcessor      @classmethod     def setUp(...

[View in documentation](test_processing_samhq.py_docs.md)

### `require_torch`

Occurrences: 2

Context: ...mpy as np  from transformers.testing_utils import require_torch, require_torchvision, require_vision from transfo...

[View in documentation](test_processing_samhq.py_docs.md)

### `require_torchvision`

Occurrences: 2

Context: ... transformers.testing_utils import require_torch, require_torchvision, require_vision from transformers.utils import is...

[View in documentation](test_processing_samhq.py_docs.md)

### `require_vision`

Occurrences: 2

Context: ..._utils import require_torch, require_torchvision, require_vision from transformers.utils import is_torch_available...

[View in documentation](test_processing_samhq.py_docs.md)

### `reshaped_input_size`

Occurrences: 8

Context: ...(original_size, np.array([30, 400]))          for reshaped_input_size in input_feat_extract.reshaped_input_sizes:      ...

[View in documentation](test_processing_samhq.py_docs.md)

### `reshaped_input_sizes`

Occurrences: 1

Context: ...    for reshaped_input_size in input_feat_extract.reshaped_input_sizes:             np.testing.assert_array_equal(      ...

[View in documentation](test_processing_samhq.py_docs.md)

### `return_tensors`

Occurrences: 4

Context: ...input_feat_extract = image_processor(image_input, return_tensors="pt")         input_processor = processor(images=...

[View in documentation](test_processing_samhq.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ...SamHQProcessor(image_processor)         processor.save_pretrained(self.tmpdirname)      def get_image_processor(sel...

[View in documentation](test_processing_samhq.py_docs.md)

### `segmentation_maps`

Occurrences: 2

Context: ...eat_extract = image_processor(images=image_input, segmentation_maps=mask_input, return_tensors="pt")         input_pr...

[View in documentation](test_processing_samhq.py_docs.md)

### `setUp`

Occurrences: 1

Context: ..._class = SamHQProcessor      @classmethod     def setUp(self):         self.tmpdirname = tempfile.mkdtemp...

[View in documentation](test_processing_samhq.py_docs.md)

### `shutil`

Occurrences: 2

Context: ...sions and # limitations under the License. import shutil import tempfile import unittest  import numpy as ...

[View in documentation](test_processing_samhq.py_docs.md)

### `tearDown`

Occurrences: 1

Context: ...kwargs).image_processor      @classmethod     def tearDown(self):         shutil.rmtree(self.tmpdirname)    ...

[View in documentation](test_processing_samhq.py_docs.md)

### `tempfile`

Occurrences: 2

Context: ...mitations under the License. import shutil import tempfile import unittest  import numpy as np  from transfo...

[View in documentation](test_processing_samhq.py_docs.md)

### `test_chat_template_save_loading`

Occurrences: 1

Context: ...mHQProcessor does not have a tokenizer")      def test_chat_template_save_loading(self):         self.skipTest("SamHQProcessor does...

[View in documentation](test_processing_samhq.py_docs.md)

### `test_doubly_passed_kwargs`

Occurrences: 1

Context: ...mHQProcessor does not have a tokenizer")      def test_doubly_passed_kwargs(self):         self.skipTest("SamHQProcessor does...

[View in documentation](test_processing_samhq.py_docs.md)

### `test_image_processor_defaults_preserved_by_image_kwargs`

Occurrences: 1

Context: ...mHQProcessor does not have a tokenizer")      def test_image_processor_defaults_preserved_by_image_kwargs(self):         self.skipTest("SamHQProcessor does...

[View in documentation](test_processing_samhq.py_docs.md)

### `test_image_processor_no_masks`

Occurrences: 1

Context: ...mHQProcessor does not have a tokenizer")      def test_image_processor_no_masks(self):         image_processor = self.get_image_p...

[View in documentation](test_processing_samhq.py_docs.md)

### `test_image_processor_with_masks`

Occurrences: 1

Context: ...haped_input_size value is before padding      def test_image_processor_with_masks(self):         image_processor = self.get_image_p...

[View in documentation](test_processing_samhq.py_docs.md)

### `test_kwargs_overrides_default_image_processor_kwargs`

Occurrences: 1

Context: ...mHQProcessor does not have a tokenizer")      def test_kwargs_overrides_default_image_processor_kwargs(self):         self.skipTest("SamHQProcessor does...

[View in documentation](test_processing_samhq.py_docs.md)

### `test_kwargs_overrides_default_tokenizer_kwargs`

Occurrences: 1

Context: ...mHQProcessor does not have a tokenizer")      def test_kwargs_overrides_default_tokenizer_kwargs(self):         self.skipTest("SamHQProcessor does...

[View in documentation](test_processing_samhq.py_docs.md)

### `test_post_process_masks`

Occurrences: 1

Context: ...el.shape, (256, 256))      @require_torch     def test_post_process_masks(self):         image_processor = self.get_image_p...

[View in documentation](test_processing_samhq.py_docs.md)

### `test_processing_common`

Occurrences: 1

Context: ... is_torch_available, is_vision_available  from ...test_processing_common import ProcessorTesterMixin, prepare_image_inputs...

[View in documentation](test_processing_samhq.py_docs.md)

### `test_save_load_pretrained_additional_features`

Occurrences: 1

Context: ...mHQProcessor does not have a tokenizer")      def test_save_load_pretrained_additional_features(self):         self.skipTest("SamHQProcessor does...

[View in documentation](test_processing_samhq.py_docs.md)

### `test_structured_kwargs_nested`

Occurrences: 1

Context: ...mHQProcessor does not have a tokenizer")      def test_structured_kwargs_nested(self):         self.skipTest("SamHQProcessor does...

[View in documentation](test_processing_samhq.py_docs.md)

### `test_structured_kwargs_nested_from_dict`

Occurrences: 1

Context: ...mHQProcessor does not have a tokenizer")      def test_structured_kwargs_nested_from_dict(self):         self.skipTest("SamHQProcessor does...

[View in documentation](test_processing_samhq.py_docs.md)

### `test_tokenizer_defaults_preserved_by_kwargs`

Occurrences: 1

Context: ... mask_inputs]         return mask_inputs      def test_tokenizer_defaults_preserved_by_kwargs(self):         self.skipTest("SamHQProcessor does...

[View in documentation](test_processing_samhq.py_docs.md)

### `test_unstructured_kwargs`

Occurrences: 1

Context: ...mHQProcessor does not have a tokenizer")      def test_unstructured_kwargs(self):         self.skipTest("SamHQProcessor does...

[View in documentation](test_processing_samhq.py_docs.md)

### `test_unstructured_kwargs_batched`

Occurrences: 1

Context: ...mHQProcessor does not have a tokenizer")      def test_unstructured_kwargs_batched(self):         self.skipTest("SamHQProcessor does...

[View in documentation](test_processing_samhq.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...t unittest  import numpy as np  from transformers.testing_utils import require_torch, require_torchvision, requir...

[View in documentation](test_processing_samhq.py_docs.md)

### `torch`

Occurrences: 4

Context: ...ageProcessor  if is_torch_available():     import torch   @require_vision @require_torchvision class SamH...

[View in documentation](test_processing_samhq.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...empfile import unittest  import numpy as np  from transformers.testing_utils import require_torch, require_torch...

[View in documentation](test_processing_samhq.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...empfile import unittest  import numpy as np  from transformers.testing_utils import require_torch, require_torchvision, requir...

[View in documentation](test_processing_samhq.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...e_torch, require_torchvision, require_vision from transformers.utils import is_torch_available, is_vision_available  f...

[View in documentation](test_processing_samhq.py_docs.md)

### `unittest`

Occurrences: 2

Context: ...the License. import shutil import tempfile import unittest  import numpy as np  from transformers.testing_ut...

[View in documentation](test_processing_samhq.py_docs.md)

