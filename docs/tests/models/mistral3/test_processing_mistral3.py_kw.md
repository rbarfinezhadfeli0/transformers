# Keywords: test_processing_mistral3.py

**File**: `tests/models/mistral3/test_processing_mistral3.py`
**Keywords extracted**: 65

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2025 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_processing_mistral3.py_docs.md)

### `Mistral3ProcessorTest`

Occurrences: 1

Context: ...lable():     import torch   @require_vision class Mistral3ProcessorTest(ProcessorTesterMixin, unittest.TestCase):     """...

[View in documentation](test_processing_mistral3.py_docs.md)

### `PixtralProcessor`

Occurrences: 3

Context: ...est  import numpy as np  from transformers import PixtralProcessor from transformers.testing_utils import require_vi...

[View in documentation](test_processing_mistral3.py_docs.md)

### `ProcessorTesterMixin`

Occurrences: 2

Context: ..._available  from ...test_processing_common import ProcessorTesterMixin, url_to_local_path   if is_torch_available():    ...

[View in documentation](test_processing_mistral3.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...tral3ProcessorTest(ProcessorTesterMixin, unittest.TestCase):     """This tests Pixtral processor with the ne...

[View in documentation](test_processing_mistral3.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...g=True,         )          with self.assertRaises(ValueError):             _ = processor(                 text...

[View in documentation](test_processing_mistral3.py_docs.md)

### `apply_chat_template`

Occurrences: 1

Context: ...  inputs = processor(             text=[processor.apply_chat_template(messages)],             images=[image],          ...

[View in documentation](test_processing_mistral3.py_docs.md)

### `batch_size`

Occurrences: 2

Context: ...r()          input_str = self.prepare_text_inputs(batch_size=2, modalities="image")         image_input = self...

[View in documentation](test_processing_mistral3.py_docs.md)

### `bos_token`

Occurrences: 1

Context: ...=> \\\"Where do you travel from?\\\")\" %}\n\n{{- bos_token }}\n\n{%- if messages[0]['role'] == 'system' %}\n...

[View in documentation](test_processing_mistral3.py_docs.md)

### `chat_template`

Occurrences: 1

Context: ...e_processor_dict():         return {             "chat_template": "{%- set today = strftime_now(\"%Y-%m-%d\") %}\...

[View in documentation](test_processing_mistral3.py_docs.md)

### `default_system_message`

Occurrences: 2

Context: ...et today = strftime_now(\"%Y-%m-%d\") %}\n{%- set default_system_message = \"You are Mistral Small 3, a Large Language Mod...

[View in documentation](test_processing_mistral3.py_docs.md)

### `eos_token`

Occurrences: 2

Context: ...s string %}\n            {{- message['content'] + eos_token }}\n        {%- else %}\n            {{- message[...

[View in documentation](test_processing_mistral3.py_docs.md)

### `expected_image_tokens`

Occurrences: 2

Context: ...mage = torch.randint(0, 2, (3, 500, 316))         expected_image_tokens = 4         image_token_index = 10          messa...

[View in documentation](test_processing_mistral3.py_docs.md)

### `from_pretrained`

Occurrences: 7

Context: ...essor_dict()         processor = PixtralProcessor.from_pretrained(             "hf-internal-testing/Mistral-Small-3...

[View in documentation](test_processing_mistral3.py_docs.md)

### `get_processor`

Occurrences: 2

Context: ... cls.image_token = processor.image_token      def get_processor(self):         return self.processor_class.from_p...

[View in documentation](test_processing_mistral3.py_docs.md)

### `image_input`

Occurrences: 3

Context: ..._inputs(batch_size=2, modalities="image")         image_input = self.prepare_image_inputs(batch_size=2)        ...

[View in documentation](test_processing_mistral3.py_docs.md)

### `image_inputs`

Occurrences: 5

Context: ...   processor.tokenizer.pad_token = "</s>"         image_inputs = [[self.image_0, self.image_1], [self.image_2]] ...

[View in documentation](test_processing_mistral3.py_docs.md)

### `image_processor`

Occurrences: 4

Context: ... checking image token expansion         processor.image_processor.size = {"longest_edge": 30}         processor.pat...

[View in documentation](test_processing_mistral3.py_docs.md)

### `image_token`

Occurrences: 2

Context: ...essor.save_pretrained(cls.tmpdirname)         cls.image_token = processor.image_token      def get_processor(se...

[View in documentation](test_processing_mistral3.py_docs.md)

### `image_token_index`

Occurrences: 2

Context: ..., 316))         expected_image_tokens = 4         image_token_index = 10          messages = [             {         ...

[View in documentation](test_processing_mistral3.py_docs.md)

### `image_tokens`

Occurrences: 2

Context: ...           return_tensors="pt",         )         image_tokens = (inputs["input_ids"] == image_token_index).sum(...

[View in documentation](test_processing_mistral3.py_docs.md)

### `image_url`

Occurrences: 1

Context: ...lif block['type'] == 'image' or block['type'] == 'image_url' %}\n                                    {{- '[IM...

[View in documentation](test_processing_mistral3.py_docs.md)

### `input_ids`

Occurrences: 43

Context: ...s="pt",         )         image_tokens = (inputs["input_ids"] == image_token_index).sum().item()         self...

[View in documentation](test_processing_mistral3.py_docs.md)

### `input_str`

Occurrences: 3

Context: ...        processor = self.get_processor()          input_str = self.prepare_text_inputs(batch_size=2, modaliti...

[View in documentation](test_processing_mistral3.py_docs.md)

### `inputs_image`

Occurrences: 40

Context: ...e = 6          # Test passing in an image         inputs_image = processor(text=prompt_string, images=self.image...

[View in documentation](test_processing_mistral3.py_docs.md)

### `inputs_url`

Occurrences: 17

Context: ... fmt: on          # Test passing in a url         inputs_url = processor(text=prompt_string, images=self.url_0...

[View in documentation](test_processing_mistral3.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...ort require_vision from transformers.utils import is_torch_available  from ...test_processing_common import ProcessorT...

[View in documentation](test_processing_mistral3.py_docs.md)

### `longest_edge`

Occurrences: 4

Context: ...ansion         processor.image_processor.size = {"longest_edge": 30}         processor.patch_size = 6          #...

[View in documentation](test_processing_mistral3.py_docs.md)

### `loop_messages`

Occurrences: 4

Context: ...sage = messages[0]['content'] %}\n        {%- set loop_messages = messages[1:] %}\n    {%- else %} \n        {%- ...

[View in documentation](test_processing_mistral3.py_docs.md)

### `max_length`

Occurrences: 1

Context: ...ue,                 padding=True,                 max_length=3,             ) ...

[View in documentation](test_processing_mistral3.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...rt shutil import tempfile import unittest  import numpy as np  from transformers import PixtralProcessor ...

[View in documentation](test_processing_mistral3.py_docs.md)

### `pad_token`

Occurrences: 2

Context: ...SSISTANT:",         ]         processor.tokenizer.pad_token = "</s>"         image_inputs = [[self.image_0, s...

[View in documentation](test_processing_mistral3.py_docs.md)

### `patch_size`

Occurrences: 5

Context: ...}\n    {%- endif %}\n{%- endfor %}",             "patch_size": 128,         }  # fmt: skip      def test_image...

[View in documentation](test_processing_mistral3.py_docs.md)

### `pixel_values`

Occurrences: 16

Context: ...nsor)         self.assertIsInstance(inputs_image["pixel_values"], torch.Tensor)         self.assertTrue(inputs_i...

[View in documentation](test_processing_mistral3.py_docs.md)

### `prepare_image_inputs`

Occurrences: 1

Context: ...2, modalities="image")         image_input = self.prepare_image_inputs(batch_size=2)          _ = processor(            ...

[View in documentation](test_processing_mistral3.py_docs.md)

### `prepare_processor_dict`

Occurrences: 2

Context: ....rmtree(tempdir))          processor_kwargs = cls.prepare_processor_dict()         processor = PixtralProcessor.from_pretr...

[View in documentation](test_processing_mistral3.py_docs.md)

### `prepare_text_inputs`

Occurrences: 1

Context: ... = self.get_processor()          input_str = self.prepare_text_inputs(batch_size=2, modalities="image")         image_i...

[View in documentation](test_processing_mistral3.py_docs.md)

### `processor_class`

Occurrences: 7

Context: ...spatial_merge_size` argument in Mistral3."""      processor_class = PixtralProcessor      @classmethod     def setU...

[View in documentation](test_processing_mistral3.py_docs.md)

### `processor_kwargs`

Occurrences: 2

Context: ...=cls.tmpdirname: shutil.rmtree(tempdir))          processor_kwargs = cls.prepare_processor_dict()         processor ...

[View in documentation](test_processing_mistral3.py_docs.md)

### `prompt_string`

Occurrences: 15

Context: ...or_class.from_pretrained(self.tmpdirname)         prompt_string = "USER: [IMG]\nWhat's the content of the image? ...

[View in documentation](test_processing_mistral3.py_docs.md)

### `raise_exception`

Occurrences: 2

Context: ... else %}\n                                    {{- raise_exception('Only text and image blocks are supported in mess...

[View in documentation](test_processing_mistral3.py_docs.md)

### `require_vision`

Occurrences: 2

Context: ...lProcessor from transformers.testing_utils import require_vision from transformers.utils import is_torch_available...

[View in documentation](test_processing_mistral3.py_docs.md)

### `return_tensors`

Occurrences: 14

Context: ...ssages)],             images=[image],             return_tensors="pt",         )         image_tokens = (inputs["i...

[View in documentation](test_processing_mistral3.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ...", **processor_kwargs         )         processor.save_pretrained(cls.tmpdirname)         cls.image_token = process...

[View in documentation](test_processing_mistral3.py_docs.md)

### `setUpClass`

Occurrences: 1

Context: ...lass = PixtralProcessor      @classmethod     def setUpClass(cls):         cls.url_0 = url_to_local_path(     ...

[View in documentation](test_processing_mistral3.py_docs.md)

### `shutil`

Occurrences: 2

Context: ...ions and # limitations under the License.  import shutil import tempfile import unittest  import numpy as ...

[View in documentation](test_processing_mistral3.py_docs.md)

### `spatial_merge_size`

Occurrences: 1

Context: ...    """This tests Pixtral processor with the new `spatial_merge_size` argument in Mistral3."""      processor_class = ...

[View in documentation](test_processing_mistral3.py_docs.md)

### `strftime_now`

Occurrences: 1

Context: ...n {             "chat_template": "{%- set today = strftime_now(\"%Y-%m-%d\") %}\n{%- set default_system_message ...

[View in documentation](test_processing_mistral3.py_docs.md)

### `system_message`

Occurrences: 4

Context: ... {%- if messages[0] is string %}\n        {%- set system_message = messages[0]['content'] %}\n        {%- set loop...

[View in documentation](test_processing_mistral3.py_docs.md)

### `tempfile`

Occurrences: 2

Context: ...itations under the License.  import shutil import tempfile import unittest  import numpy as np  from transfo...

[View in documentation](test_processing_mistral3.py_docs.md)

### `test_image_token_filling`

Occurrences: 1

Context: ...patch_size": 128,         }  # fmt: skip      def test_image_token_filling(self):         processor = self.processor_class.f...

[View in documentation](test_processing_mistral3.py_docs.md)

### `test_processing_common`

Occurrences: 1

Context: ...sformers.utils import is_torch_available  from ...test_processing_common import ProcessorTesterMixin, url_to_local_path   ...

[View in documentation](test_processing_mistral3.py_docs.md)

### `test_processor_returns_full_length_batches`

Occurrences: 1

Context: ...41150, 1058]         )         # fmt: on      def test_processor_returns_full_length_batches(self):         # to avoid https://github.com/hugg...

[View in documentation](test_processing_mistral3.py_docs.md)

### `test_processor_with_multiple_images_multiple_lists`

Occurrences: 1

Context: ...41150, 1058]         )         # fmt: on      def test_processor_with_multiple_images_multiple_lists(self):         processor = self.processor_class.f...

[View in documentation](test_processing_mistral3.py_docs.md)

### `test_processor_with_multiple_images_single_list`

Occurrences: 1

Context: ...41150, 1058]         )         # fmt: on      def test_processor_with_multiple_images_single_list(self):         processor = self.processor_class.f...

[View in documentation](test_processing_mistral3.py_docs.md)

### `test_processor_with_single_image`

Occurrences: 1

Context: ...ual(expected_image_tokens, image_tokens)      def test_processor_with_single_image(self):         processor = self.processor_class.f...

[View in documentation](test_processing_mistral3.py_docs.md)

### `test_special_mm_token_truncation`

Occurrences: 1

Context: ...rue(len(inputs_image["input_ids"]) == 5)      def test_special_mm_token_truncation(self):         """Tests that special vision token...

[View in documentation](test_processing_mistral3.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...formers import PixtralProcessor from transformers.testing_utils import require_vision from transformers.utils imp...

[View in documentation](test_processing_mistral3.py_docs.md)

### `torch`

Occurrences: 24

Context: ..._local_path   if is_torch_available():     import torch   @require_vision class Mistral3ProcessorTest(Pro...

[View in documentation](test_processing_mistral3.py_docs.md)

### `transformers`

Occurrences: 5

Context: ...empfile import unittest  import numpy as np  from transformers import PixtralProcessor from transformers.testing...

[View in documentation](test_processing_mistral3.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...p  from transformers import PixtralProcessor from transformers.testing_utils import require_vision from transformers.utils imp...

[View in documentation](test_processing_mistral3.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...sformers.testing_utils import require_vision from transformers.utils import is_torch_available  from ...test_processin...

[View in documentation](test_processing_mistral3.py_docs.md)

### `unittest`

Occurrences: 2

Context: ...he License.  import shutil import tempfile import unittest  import numpy as np  from transformers import Pix...

[View in documentation](test_processing_mistral3.py_docs.md)

### `url_to_local_path`

Occurrences: 2

Context: ...st_processing_common import ProcessorTesterMixin, url_to_local_path   if is_torch_available():     import torch   @re...

[View in documentation](test_processing_mistral3.py_docs.md)

