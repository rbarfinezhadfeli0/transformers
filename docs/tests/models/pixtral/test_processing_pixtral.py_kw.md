# Keywords: test_processing_pixtral.py

**File**: `tests/models/pixtral/test_processing_pixtral.py`
**Keywords extracted**: 45

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_processing_pixtral.py_docs.md)

### `PixtralProcessor`

Occurrences: 3

Context: ..._vision_available():     from transformers import PixtralProcessor   @require_vision class PixtralProcessorTest(Proc...

[View in documentation](test_processing_pixtral.py_docs.md)

### `PixtralProcessorTest`

Occurrences: 1

Context: ...s import PixtralProcessor   @require_vision class PixtralProcessorTest(ProcessorTesterMixin, unittest.TestCase):     pro...

[View in documentation](test_processing_pixtral.py_docs.md)

### `ProcessorTesterMixin`

Occurrences: 2

Context: ..._available  from ...test_processing_common import ProcessorTesterMixin, url_to_local_path   if is_vision_available():   ...

[View in documentation](test_processing_pixtral.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...xtralProcessorTest(ProcessorTesterMixin, unittest.TestCase):     processor_class = PixtralProcessor      @cl...

[View in documentation](test_processing_pixtral.py_docs.md)

### `apply_chat_template`

Occurrences: 1

Context: ...  inputs = processor(             text=[processor.apply_chat_template(messages)],             images=[image],          ...

[View in documentation](test_processing_pixtral.py_docs.md)

### `expected_image_tokens`

Occurrences: 2

Context: ...mage = torch.randint(0, 2, (3, 500, 316))         expected_image_tokens = 640         image_token_index = 10          mes...

[View in documentation](test_processing_pixtral.py_docs.md)

### `from_pretrained`

Occurrences: 6

Context: ...le.mkdtemp()         processor = PixtralProcessor.from_pretrained("mistral-community/pixtral-12b")         processo...

[View in documentation](test_processing_pixtral.py_docs.md)

### `image_inputs`

Occurrences: 5

Context: ...   processor.tokenizer.pad_token = "</s>"         image_inputs = [[self.image_0, self.image_1], [self.image_2]] ...

[View in documentation](test_processing_pixtral.py_docs.md)

### `image_processor`

Occurrences: 8

Context: ... checking image token expansion         processor.image_processor.size = {"longest_edge": 30}         processor.ima...

[View in documentation](test_processing_pixtral.py_docs.md)

### `image_token_index`

Occurrences: 2

Context: ...316))         expected_image_tokens = 640         image_token_index = 10          messages = [             {         ...

[View in documentation](test_processing_pixtral.py_docs.md)

### `image_tokens`

Occurrences: 2

Context: ...           return_tensors="pt",         )         image_tokens = (inputs["input_ids"] == image_token_index).sum(...

[View in documentation](test_processing_pixtral.py_docs.md)

### `input_ids`

Occurrences: 43

Context: ...s="pt",         )         image_tokens = (inputs["input_ids"] == image_token_index).sum().item()         self...

[View in documentation](test_processing_pixtral.py_docs.md)

### `inputs_image`

Occurrences: 41

Context: ...": 2}          # Test passing in an image         inputs_image = processor(text=prompt_string, images=self.image...

[View in documentation](test_processing_pixtral.py_docs.md)

### `inputs_url`

Occurrences: 17

Context: ... fmt: on          # Test passing in a url         inputs_url = processor(text=prompt_string, images=self.url_0...

[View in documentation](test_processing_pixtral.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...ort require_vision from transformers.utils import is_vision_available  from ...test_processing_common import ProcessorT...

[View in documentation](test_processing_pixtral.py_docs.md)

### `longest_edge`

Occurrences: 4

Context: ...ansion         processor.image_processor.size = {"longest_edge": 30}         processor.image_processor.patch_siz...

[View in documentation](test_processing_pixtral.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...rt shutil import tempfile import unittest  import numpy as np import torch  from transformers.testing_uti...

[View in documentation](test_processing_pixtral.py_docs.md)

### `pad_token`

Occurrences: 2

Context: ...SSISTANT:",         ]         processor.tokenizer.pad_token = "</s>"         image_inputs = [[self.image_0, s...

[View in documentation](test_processing_pixtral.py_docs.md)

### `patch_size`

Occurrences: 4

Context: ...gest_edge": 30}         processor.image_processor.patch_size = {"height": 2, "width": 2}          # Test passi...

[View in documentation](test_processing_pixtral.py_docs.md)

### `pixel_values`

Occurrences: 17

Context: ...nsor)         self.assertIsInstance(inputs_image["pixel_values"], torch.Tensor)         self.assertTrue(inputs_i...

[View in documentation](test_processing_pixtral.py_docs.md)

### `processor_class`

Occurrences: 6

Context: ...est(ProcessorTesterMixin, unittest.TestCase):     processor_class = PixtralProcessor      @classmethod     def setU...

[View in documentation](test_processing_pixtral.py_docs.md)

### `prompt_string`

Occurrences: 15

Context: ...or_class.from_pretrained(self.tmpdirname)         prompt_string = "USER: [IMG]\nWhat's the content of the image? ...

[View in documentation](test_processing_pixtral.py_docs.md)

### `require_vision`

Occurrences: 2

Context: ...ort torch  from transformers.testing_utils import require_vision from transformers.utils import is_vision_availabl...

[View in documentation](test_processing_pixtral.py_docs.md)

### `return_tensors`

Occurrences: 12

Context: ...ssages)],             images=[image],             return_tensors="pt",         )         image_tokens = (inputs["i...

[View in documentation](test_processing_pixtral.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ...mistral-community/pixtral-12b")         processor.save_pretrained(self.tmpdirname)      def tearDown(self):        ...

[View in documentation](test_processing_pixtral.py_docs.md)

### `setUp`

Occurrences: 1

Context: ...5, size=(3, 1024, 1024), dtype=np.uint8)      def setUp(self):         self.tmpdirname = tempfile.mkdtemp...

[View in documentation](test_processing_pixtral.py_docs.md)

### `setUpClass`

Occurrences: 1

Context: ...lass = PixtralProcessor      @classmethod     def setUpClass(cls):         cls.url_0 = url_to_local_path(     ...

[View in documentation](test_processing_pixtral.py_docs.md)

### `shutil`

Occurrences: 2

Context: ...sions and # limitations under the License. import shutil import tempfile import unittest  import numpy as ...

[View in documentation](test_processing_pixtral.py_docs.md)

### `tearDown`

Occurrences: 1

Context: ...ocessor.save_pretrained(self.tmpdirname)      def tearDown(self):         shutil.rmtree(self.tmpdirname)    ...

[View in documentation](test_processing_pixtral.py_docs.md)

### `tempfile`

Occurrences: 2

Context: ...mitations under the License. import shutil import tempfile import unittest  import numpy as np import torch ...

[View in documentation](test_processing_pixtral.py_docs.md)

### `test_image_token_filling`

Occurrences: 1

Context: ...:         shutil.rmtree(self.tmpdirname)      def test_image_token_filling(self):         processor = self.processor_class.f...

[View in documentation](test_processing_pixtral.py_docs.md)

### `test_processing_common`

Occurrences: 1

Context: ...formers.utils import is_vision_available  from ...test_processing_common import ProcessorTesterMixin, url_to_local_path   ...

[View in documentation](test_processing_pixtral.py_docs.md)

### `test_processor_returns_full_length_batches`

Occurrences: 1

Context: ...41150, 1058]         )         # fmt: on      def test_processor_returns_full_length_batches(self):         # to avoid https://github.com/hugg...

[View in documentation](test_processing_pixtral.py_docs.md)

### `test_processor_with_multiple_images_multiple_lists`

Occurrences: 1

Context: ...41150, 1058]         )         # fmt: on      def test_processor_with_multiple_images_multiple_lists(self):         processor = self.processor_class.f...

[View in documentation](test_processing_pixtral.py_docs.md)

### `test_processor_with_multiple_images_single_list`

Occurrences: 1

Context: ...1150,  1058]         )         # fmt: on      def test_processor_with_multiple_images_single_list(self):         processor = self.processor_class.f...

[View in documentation](test_processing_pixtral.py_docs.md)

### `test_processor_with_single_image`

Occurrences: 1

Context: ...ual(expected_image_tokens, image_tokens)      def test_processor_with_single_image(self):         processor = self.processor_class.f...

[View in documentation](test_processing_pixtral.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...mport numpy as np import torch  from transformers.testing_utils import require_vision from transformers.utils imp...

[View in documentation](test_processing_pixtral.py_docs.md)

### `torch`

Occurrences: 24

Context: ...mpfile import unittest  import numpy as np import torch  from transformers.testing_utils import require_v...

[View in documentation](test_processing_pixtral.py_docs.md)

### `transformers`

Occurrences: 5

Context: ...t unittest  import numpy as np import torch  from transformers.testing_utils import require_vision from transfor...

[View in documentation](test_processing_pixtral.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...t unittest  import numpy as np import torch  from transformers.testing_utils import require_vision from transformers.utils imp...

[View in documentation](test_processing_pixtral.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...sformers.testing_utils import require_vision from transformers.utils import is_vision_available  from ...test_processi...

[View in documentation](test_processing_pixtral.py_docs.md)

### `unittest`

Occurrences: 2

Context: ...the License. import shutil import tempfile import unittest  import numpy as np import torch  from transforme...

[View in documentation](test_processing_pixtral.py_docs.md)

### `url_to_local_path`

Occurrences: 2

Context: ...st_processing_common import ProcessorTesterMixin, url_to_local_path   if is_vision_available():     from transformers...

[View in documentation](test_processing_pixtral.py_docs.md)

