# Keywords: test_processing_sam.py

**File**: `tests/models/sam/test_processing_sam.py`
**Keywords extracted**: 70

---

## Keyword Index

### `AutoProcessor`

Occurrences: 2

Context: ...om PIL import Image      from transformers import AutoProcessor, SamImageProcessor, SamProcessor  if is_torch_ava...

[View in documentation](test_processing_sam.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2023 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_processing_sam.py_docs.md)

### `Image`

Occurrences: 2

Context: ...n   if is_vision_available():     from PIL import Image      from transformers import AutoProcessor, SamI...

[View in documentation](test_processing_sam.py_docs.md)

### `ProcessorTesterMixin`

Occurrences: 2

Context: ..._available  from ...test_processing_common import ProcessorTesterMixin   if is_vision_available():     from PIL import I...

[View in documentation](test_processing_sam.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ... one specifies numpify=True,         or a list of PyTorch tensors if one specifies torchify=True.         "...

[View in documentation](test_processing_sam.py_docs.md)

### `SamImageProcessor`

Occurrences: 3

Context: ...mage      from transformers import AutoProcessor, SamImageProcessor, SamProcessor  if is_torch_available():     impor...

[View in documentation](test_processing_sam.py_docs.md)

### `SamProcessor`

Occurrences: 13

Context: ...sformers import AutoProcessor, SamImageProcessor, SamProcessor  if is_torch_available():     import torch      f...

[View in documentation](test_processing_sam.py_docs.md)

### `SamProcessorTest`

Occurrences: 1

Context: ...orch   @require_vision @require_torchvision class SamProcessorTest(ProcessorTesterMixin, unittest.TestCase):     pro...

[View in documentation](test_processing_sam.py_docs.md)

### `TemporaryDirectory`

Occurrences: 1

Context: ..._additional_features(self):         with tempfile.TemporaryDirectory() as tmpdir:             processor = SamProcessor...

[View in documentation](test_processing_sam.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...s SamProcessorTest(ProcessorTesterMixin, unittest.TestCase):     processor_class = SamProcessor      @classm...

[View in documentation](test_processing_sam.py_docs.md)

### `TypeError`

Occurrences: 1

Context: ...= [[1, 0], [0, 1]]         with self.assertRaises(TypeError):             masks = processor.post_process_mask...

[View in documentation](test_processing_sam.py_docs.md)

### `_mask_to_rle_pytorch`

Occurrences: 4

Context: ...ansformers.models.sam.image_processing_sam import _mask_to_rle_pytorch   @require_vision @require_torchvision class SamP...

[View in documentation](test_processing_sam.py_docs.md)

### `assert_array_equal`

Occurrences: 2

Context: ...at_extract.original_sizes:             np.testing.assert_array_equal(original_size, np.array([30, 400]))          for ...

[View in documentation](test_processing_sam.py_docs.md)

### `do_normalize`

Occurrences: 2

Context: ...e_processor_add_kwargs = self.get_image_processor(do_normalize=False, padding_value=1.0)              processor ...

[View in documentation](test_processing_sam.py_docs.md)

### `dummy_masks`

Occurrences: 7

Context: ...rocessor(image_processor=image_processor)         dummy_masks = [torch.ones((1, 3, 5, 5))]          original_si...

[View in documentation](test_processing_sam.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...sor(self, **kwargs):         return AutoProcessor.from_pretrained(self.tmpdirname, **kwargs).image_processor      @...

[View in documentation](test_processing_sam.py_docs.md)

### `get_image_processor`

Occurrences: 6

Context: ...rocessor.save_pretrained(cls.tmpdirname)      def get_image_processor(self, **kwargs):         return AutoProcessor.fro...

[View in documentation](test_processing_sam.py_docs.md)

### `ignore_errors`

Occurrences: 1

Context: ...Class(cls):         shutil.rmtree(cls.tmpdirname, ignore_errors=True)      def prepare_mask_inputs(self):        ...

[View in documentation](test_processing_sam.py_docs.md)

### `image_input`

Occurrences: 6

Context: ...ocessor(image_processor=image_processor)          image_input = self.prepare_image_inputs()          input_feat...

[View in documentation](test_processing_sam.py_docs.md)

### `image_processing_sam`

Occurrences: 1

Context: ...   import torch      from transformers.models.sam.image_processing_sam import _mask_to_rle_pytorch   @require_vision @re...

[View in documentation](test_processing_sam.py_docs.md)

### `image_processor`

Occurrences: 17

Context: ...      cls.tmpdirname = tempfile.mkdtemp()         image_processor = SamImageProcessor()         processor = SamProc...

[View in documentation](test_processing_sam.py_docs.md)

### `image_processor_add_kwargs`

Occurrences: 2

Context: ...   processor.save_pretrained(tmpdir)              image_processor_add_kwargs = self.get_image_processor(do_normalize=False, pa...

[View in documentation](test_processing_sam.py_docs.md)

### `input_feat_extract`

Occurrences: 10

Context: ...mage_input = self.prepare_image_inputs()          input_feat_extract = image_processor(image_input, return_tensors="np...

[View in documentation](test_processing_sam.py_docs.md)

### `input_mask`

Occurrences: 6

Context: ...os returns a single run [height * width].         input_mask = torch.zeros((1, 2, 2), dtype=torch.long)  # sha...

[View in documentation](test_processing_sam.py_docs.md)

### `input_processor`

Occurrences: 4

Context: ...ocessor(image_input, return_tensors="np")         input_processor = processor(images=image_input, return_tensors="n...

[View in documentation](test_processing_sam.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...on, require_vision from transformers.utils import is_torch_available, is_vision_available  from ...test_processing_com...

[View in documentation](test_processing_sam.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...rom transformers.utils import is_torch_available, is_vision_available  from ...test_processing_common import ProcessorT...

[View in documentation](test_processing_sam.py_docs.md)

### `mask_input`

Occurrences: 3

Context: ...image_input = self.prepare_image_inputs()         mask_input = self.prepare_mask_inputs()          input_feat_...

[View in documentation](test_processing_sam.py_docs.md)

### `mask_inputs`

Occurrences: 4

Context: ... one specifies torchify=True.         """         mask_inputs = [np.random.randint(255, size=(30, 400), dtype=n...

[View in documentation](test_processing_sam.py_docs.md)

### `numpy`

Occurrences: 2

Context: ...rt shutil import tempfile import unittest  import numpy as np  from transformers.testing_utils import req...

[View in documentation](test_processing_sam.py_docs.md)

### `original_size`

Occurrences: 2

Context: ...tEqual(image.shape, (3, 1024, 1024))          for original_size in input_feat_extract.original_sizes:            ...

[View in documentation](test_processing_sam.py_docs.md)

### `original_sizes`

Occurrences: 6

Context: ...          for original_size in input_feat_extract.original_sizes:             np.testing.assert_array_equal(origin...

[View in documentation](test_processing_sam.py_docs.md)

### `padding_value`

Occurrences: 2

Context: ...gs = self.get_image_processor(do_normalize=False, padding_value=1.0)              processor = SamProcessor.from_p...

[View in documentation](test_processing_sam.py_docs.md)

### `pixel_values`

Occurrences: 1

Context: ...ta=1e-2)          for image in input_feat_extract.pixel_values:             self.assertEqual(image.shape, (3, 10...

[View in documentation](test_processing_sam.py_docs.md)

### `post_process_masks`

Occurrences: 4

Context: ...ut_size = [[683, 1024]]         masks = processor.post_process_masks(dummy_masks, original_sizes, reshaped_input_size)...

[View in documentation](test_processing_sam.py_docs.md)

### `prepare_image_inputs`

Occurrences: 2

Context: ...ssor=image_processor)          image_input = self.prepare_image_inputs()          input_feat_extract = image_processor(i...

[View in documentation](test_processing_sam.py_docs.md)

### `prepare_mask_inputs`

Occurrences: 2

Context: ...tree(cls.tmpdirname, ignore_errors=True)      def prepare_mask_inputs(self):         """This function prepares a list o...

[View in documentation](test_processing_sam.py_docs.md)

### `processor_class`

Occurrences: 1

Context: ...est(ProcessorTesterMixin, unittest.TestCase):     processor_class = SamProcessor      @classmethod     def setUpCla...

[View in documentation](test_processing_sam.py_docs.md)

### `require_torch`

Occurrences: 2

Context: ...mpy as np  from transformers.testing_utils import require_torch, require_torchvision, require_vision from transfo...

[View in documentation](test_processing_sam.py_docs.md)

### `require_torchvision`

Occurrences: 2

Context: ... transformers.testing_utils import require_torch, require_torchvision, require_vision from transformers.utils import is...

[View in documentation](test_processing_sam.py_docs.md)

### `require_vision`

Occurrences: 2

Context: ..._utils import require_torch, require_torchvision, require_vision from transformers.utils import is_torch_available...

[View in documentation](test_processing_sam.py_docs.md)

### `reshaped_input_size`

Occurrences: 8

Context: ...(original_size, np.array([30, 400]))          for reshaped_input_size in input_feat_extract.reshaped_input_sizes:      ...

[View in documentation](test_processing_sam.py_docs.md)

### `reshaped_input_sizes`

Occurrences: 1

Context: ...    for reshaped_input_size in input_feat_extract.reshaped_input_sizes:             np.testing.assert_array_equal(      ...

[View in documentation](test_processing_sam.py_docs.md)

### `return_tensors`

Occurrences: 4

Context: ...input_feat_extract = image_processor(image_input, return_tensors="np")         input_processor = processor(images=...

[View in documentation](test_processing_sam.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...= SamProcessor(image_processor)         processor.save_pretrained(cls.tmpdirname)      def get_image_processor(self...

[View in documentation](test_processing_sam.py_docs.md)

### `segmentation_maps`

Occurrences: 2

Context: ...eat_extract = image_processor(images=image_input, segmentation_maps=mask_input, return_tensors="np")         input_pr...

[View in documentation](test_processing_sam.py_docs.md)

### `setUpClass`

Occurrences: 1

Context: ...or_class = SamProcessor      @classmethod     def setUpClass(cls):         cls.tmpdirname = tempfile.mkdtemp()...

[View in documentation](test_processing_sam.py_docs.md)

### `shutil`

Occurrences: 2

Context: ...sions and # limitations under the License. import shutil import tempfile import unittest  import numpy as ...

[View in documentation](test_processing_sam.py_docs.md)

### `tearDownClass`

Occurrences: 1

Context: ...kwargs).image_processor      @classmethod     def tearDownClass(cls):         shutil.rmtree(cls.tmpdirname, ignor...

[View in documentation](test_processing_sam.py_docs.md)

### `tempfile`

Occurrences: 3

Context: ...mitations under the License. import shutil import tempfile import unittest  import numpy as np  from transfo...

[View in documentation](test_processing_sam.py_docs.md)

### `test_chat_template_save_loading`

Occurrences: 1

Context: ... mask_inputs]         return mask_inputs      def test_chat_template_save_loading(self):         self.skipTest("SamProcessor does n...

[View in documentation](test_processing_sam.py_docs.md)

### `test_image_processor_defaults_preserved_by_image_kwargs`

Occurrences: 1

Context: ...SamProcessor does not have a tokenizer")      def test_image_processor_defaults_preserved_by_image_kwargs(self):         self.skipTest("SamProcessor does n...

[View in documentation](test_processing_sam.py_docs.md)

### `test_image_processor_no_masks`

Occurrences: 1

Context: ...ssor.image_processor, SamImageProcessor)      def test_image_processor_no_masks(self):         image_processor = self.get_image_p...

[View in documentation](test_processing_sam.py_docs.md)

### `test_image_processor_with_masks`

Occurrences: 1

Context: ...haped_input_size value is before padding      def test_image_processor_with_masks(self):         image_processor = self.get_image_p...

[View in documentation](test_processing_sam.py_docs.md)

### `test_kwargs_overrides_default_image_processor_kwargs`

Occurrences: 1

Context: ...SamProcessor does not have a tokenizer")      def test_kwargs_overrides_default_image_processor_kwargs(self):         self.skipTest("SamProcessor does n...

[View in documentation](test_processing_sam.py_docs.md)

### `test_kwargs_overrides_default_tokenizer_kwargs`

Occurrences: 1

Context: ...SamProcessor does not have a tokenizer")      def test_kwargs_overrides_default_tokenizer_kwargs(self):         self.skipTest("SamProcessor does n...

[View in documentation](test_processing_sam.py_docs.md)

### `test_post_process_masks`

Occurrences: 1

Context: ...el.shape, (256, 256))      @require_torch     def test_post_process_masks(self):         image_processor = self.get_image_p...

[View in documentation](test_processing_sam.py_docs.md)

### `test_processing_common`

Occurrences: 1

Context: ... is_torch_available, is_vision_available  from ...test_processing_common import ProcessorTesterMixin   if is_vision_availa...

[View in documentation](test_processing_sam.py_docs.md)

### `test_rle_encoding`

Occurrences: 1

Context: ...l_sizes), np.array(reshaped_input_size))      def test_rle_encoding(self):         """         Test the run-length en...

[View in documentation](test_processing_sam.py_docs.md)

### `test_save_load_pretrained_additional_features`

Occurrences: 1

Context: ...SamProcessor does not have a tokenizer")      def test_save_load_pretrained_additional_features(self):         with tempfile.TemporaryDirectory()...

[View in documentation](test_processing_sam.py_docs.md)

### `test_tokenizer_defaults_preserved_by_kwargs`

Occurrences: 1

Context: ...SamProcessor does not have a tokenizer")      def test_tokenizer_defaults_preserved_by_kwargs(self):         self.skipTest("SamProcessor does n...

[View in documentation](test_processing_sam.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...t unittest  import numpy as np  from transformers.testing_utils import require_torch, require_torchvision, requir...

[View in documentation](test_processing_sam.py_docs.md)

### `to_json_string`

Occurrences: 2

Context: ...       self.assertEqual(processor.image_processor.to_json_string(), image_processor_add_kwargs.to_json_string())  ...

[View in documentation](test_processing_sam.py_docs.md)

### `torch`

Occurrences: 10

Context: ...SamProcessor  if is_torch_available():     import torch      from transformers.models.sam.image_processin...

[View in documentation](test_processing_sam.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...empfile import unittest  import numpy as np  from transformers.testing_utils import require_torch, require_torch...

[View in documentation](test_processing_sam.py_docs.md)

### `transformers.models.sam.image_processing_sam`

Occurrences: 1

Context: ... is_torch_available():     import torch      from transformers.models.sam.image_processing_sam import _mask_to_rle_pytorch   @require_vision @re...

[View in documentation](test_processing_sam.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...empfile import unittest  import numpy as np  from transformers.testing_utils import require_torch, require_torchvision, requir...

[View in documentation](test_processing_sam.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...e_torch, require_torchvision, require_vision from transformers.utils import is_torch_available, is_vision_available  f...

[View in documentation](test_processing_sam.py_docs.md)

### `unittest`

Occurrences: 2

Context: ...the License. import shutil import tempfile import unittest  import numpy as np  from transformers.testing_ut...

[View in documentation](test_processing_sam.py_docs.md)

