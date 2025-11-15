# Keywords: test_processing_perception_lm.py

**File**: `tests/models/perception_lm/test_processing_perception_lm.py`
**Keywords extracted**: 65

---

## Keyword Index

### `AutoProcessor`

Occurrences: 3

Context: ...e import unittest  from transformers import (     AutoProcessor,     AutoTokenizer,     PerceptionLMProcessor, ) ...

[View in documentation](test_processing_perception_lm.py_docs.md)

### `AutoTokenizer`

Occurrences: 2

Context: ...from transformers import (     AutoProcessor,     AutoTokenizer,     PerceptionLMProcessor, ) from transformers.t...

[View in documentation](test_processing_perception_lm.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2025 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_processing_perception_lm.py_docs.md)

### `PerceptionLMImageProcessorFast`

Occurrences: 2

Context: ..._vision_available():     from transformers import PerceptionLMImageProcessorFast, PerceptionLMVideoProcessor  if is_torch_availabl...

[View in documentation](test_processing_perception_lm.py_docs.md)

### `PerceptionLMProcessorTest`

Occurrences: 1

Context: ... yet. FIXME @ydshieh when you are back :)") class PerceptionLMProcessorTest(ProcessorTesterMixin, unittest.TestCase):     pro...

[View in documentation](test_processing_perception_lm.py_docs.md)

### `ProcessorTesterMixin`

Occurrences: 2

Context: ..._available  from ...test_processing_common import ProcessorTesterMixin   if is_vision_available():     from transformers...

[View in documentation](test_processing_perception_lm.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...ionLMProcessorTest(ProcessorTesterMixin, unittest.TestCase):     processor_class = PerceptionLMProcessor    ...

[View in documentation](test_processing_perception_lm.py_docs.md)

### `add_generation_prompt`

Occurrences: 1

Context: ...{'<|eot_id|>' }}"     "{%- endfor %}"     "{%- if add_generation_prompt %}"     "{{- '<|start_header_id|>assistant<|end_h...

[View in documentation](test_processing_perception_lm.py_docs.md)

### `add_special_tokens`

Occurrences: 1

Context: ...rom_pretrained(TEST_MODEL_PATH)         tokenizer.add_special_tokens({"additional_special_tokens": ["<|image|>", "<|vi...

[View in documentation](test_processing_perception_lm.py_docs.md)

### `additional_special_tokens`

Occurrences: 1

Context: ...ODEL_PATH)         tokenizer.add_special_tokens({"additional_special_tokens": ["<|image|>", "<|video|>"]})         processor_...

[View in documentation](test_processing_perception_lm.py_docs.md)

### `apply_chat_template`

Occurrences: 2

Context: ...  inputs = processor(             text=[processor.apply_chat_template(messages)],             images=[image],          ...

[View in documentation](test_processing_perception_lm.py_docs.md)

### `bos_token`

Occurrences: 1

Context: ...ape[1], 1)  # 1 tile   CHAT_TEMPLATE = (     "{{- bos_token }}"     "{%- if messages[0]['role'] == 'system' -...

[View in documentation](test_processing_perception_lm.py_docs.md)

### `chat_template`

Occurrences: 4

Context: ...e_processor_dict():         return {             "chat_template": CHAT_TEMPLATE,             "patch_size": 14,   ...

[View in documentation](test_processing_perception_lm.py_docs.md)

### `end_header_id`

Occurrences: 3

Context: ...%- endif %}"     "{{- '<|start_header_id|>system<|end_header_id|>\\n\\n' }}"     "{{- system_message }}"     "{{-...

[View in documentation](test_processing_perception_lm.py_docs.md)

### `eot_id`

Occurrences: 2

Context: ...n\\n' }}"     "{{- system_message }}"     "{{- '<|eot_id|>' }}"     "{%- for message in messages %}"     "...

[View in documentation](test_processing_perception_lm.py_docs.md)

### `expected_image_tokens`

Occurrences: 4

Context: ...oling_ratio = 16 => 16*16 tokens per tile         expected_image_tokens = 16 * 16 * 5         image_token_index = process...

[View in documentation](test_processing_perception_lm.py_docs.md)

### `from_pretrained`

Occurrences: 6

Context: ...ideoProcessor()         tokenizer = AutoTokenizer.from_pretrained(TEST_MODEL_PATH)         tokenizer.add_special_to...

[View in documentation](test_processing_perception_lm.py_docs.md)

### `get_image_processor`

Occurrences: 1

Context: ...ned(self.tmpdirname, **kwargs).tokenizer      def get_image_processor(self, **kwargs):         return AutoProcessor.fro...

[View in documentation](test_processing_perception_lm.py_docs.md)

### `get_tokenizer`

Occurrences: 1

Context: ...ideo_token_id = processor.video_token_id      def get_tokenizer(self, **kwargs):         return AutoProcessor.fro...

[View in documentation](test_processing_perception_lm.py_docs.md)

### `ignore_errors`

Occurrences: 1

Context: ...Class(cls):         shutil.rmtree(cls.tmpdirname, ignore_errors=True)      @staticmethod     def prepare_processo...

[View in documentation](test_processing_perception_lm.py_docs.md)

### `image_processor`

Occurrences: 5

Context: ...     cls.tmpdirname = tempfile.mkdtemp()          image_processor = PerceptionLMImageProcessorFast(             til...

[View in documentation](test_processing_perception_lm.py_docs.md)

### `image_token_id`

Occurrences: 4

Context: ...essor.save_pretrained(cls.tmpdirname)         cls.image_token_id = processor.image_token_id         cls.video_toke...

[View in documentation](test_processing_perception_lm.py_docs.md)

### `image_token_index`

Occurrences: 4

Context: ...      expected_image_tokens = 16 * 16 * 5         image_token_index = processor.image_token_id          messages = [ ...

[View in documentation](test_processing_perception_lm.py_docs.md)

### `image_tokens`

Occurrences: 4

Context: ...           return_tensors="pt",         )         image_tokens = (inputs["input_ids"] == image_token_index).sum(...

[View in documentation](test_processing_perception_lm.py_docs.md)

### `input_ids`

Occurrences: 2

Context: ...s="pt",         )         image_tokens = (inputs["input_ids"] == image_token_index).sum().item()         self...

[View in documentation](test_processing_perception_lm.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...en, require_vision from transformers.utils import is_torch_available, is_vision_available  from ...test_processing_com...

[View in documentation](test_processing_perception_lm.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...rom transformers.utils import is_torch_available, is_vision_available  from ...test_processing_common import ProcessorT...

[View in documentation](test_processing_perception_lm.py_docs.md)

### `json`

Occurrences: 3

Context: ...sions and # limitations under the License. import json import shutil import tempfile import unittest  fr...

[View in documentation](test_processing_perception_lm.py_docs.md)

### `max_num_tiles`

Occurrences: 1

Context: ...nLMImageProcessorFast(             tile_size=448, max_num_tiles=4, vision_input_type="thumb+tile"         )      ...

[View in documentation](test_processing_perception_lm.py_docs.md)

### `patch_size`

Occurrences: 3

Context: ...     "chat_template": CHAT_TEMPLATE,             "patch_size": 14,             "pooling_ratio": 2,         }  ...

[View in documentation](test_processing_perception_lm.py_docs.md)

### `pixel_values`

Occurrences: 3

Context: ...s, image_tokens)         self.assertEqual(inputs["pixel_values"].ndim, 5)      def test_vanilla_image_with_no_ti...

[View in documentation](test_processing_perception_lm.py_docs.md)

### `pooling_ratio`

Occurrences: 3

Context: ...PLATE,             "patch_size": 14,             "pooling_ratio": 2,         }  # fmt: skip      def test_chat_te...

[View in documentation](test_processing_perception_lm.py_docs.md)

### `prepare_processor_dict`

Occurrences: 3

Context: ...>", "<|video|>"]})         processor_kwargs = cls.prepare_processor_dict()         processor = PerceptionLMProcessor(     ...

[View in documentation](test_processing_perception_lm.py_docs.md)

### `processor_class`

Occurrences: 4

Context: ...est(ProcessorTesterMixin, unittest.TestCase):     processor_class = PerceptionLMProcessor      @classmethod     def...

[View in documentation](test_processing_perception_lm.py_docs.md)

### `processor_dict`

Occurrences: 2

Context: ...o we check if the same template is loaded         processor_dict = self.prepare_processor_dict()         self.asse...

[View in documentation](test_processing_perception_lm.py_docs.md)

### `processor_dict_loaded`

Occurrences: 2

Context: ...or_class.from_pretrained(self.tmpdirname)         processor_dict_loaded = json.loads(processor_loaded.to_json_string())  ...

[View in documentation](test_processing_perception_lm.py_docs.md)

### `processor_kwargs`

Occurrences: 2

Context: ...ial_tokens": ["<|image|>", "<|video|>"]})         processor_kwargs = cls.prepare_processor_dict()         processor ...

[View in documentation](test_processing_perception_lm.py_docs.md)

### `processor_loaded`

Occurrences: 3

Context: ...   def test_chat_template_is_saved(self):         processor_loaded = self.processor_class.from_pretrained(self.tmpdi...

[View in documentation](test_processing_perception_lm.py_docs.md)

### `require_read_token`

Occurrences: 2

Context: ...ocessor, ) from transformers.testing_utils import require_read_token, require_vision from transformers.utils import is...

[View in documentation](test_processing_perception_lm.py_docs.md)

### `require_vision`

Occurrences: 2

Context: ...sformers.testing_utils import require_read_token, require_vision from transformers.utils import is_torch_available...

[View in documentation](test_processing_perception_lm.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ...ssages)],             images=[image],             return_tensors="pt",         )         image_tokens = (inputs["i...

[View in documentation](test_processing_perception_lm.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ...r, **processor_kwargs         )         processor.save_pretrained(cls.tmpdirname)         cls.image_token_id = proc...

[View in documentation](test_processing_perception_lm.py_docs.md)

### `setUpClass`

Occurrences: 1

Context: ...= PerceptionLMProcessor      @classmethod     def setUpClass(cls):         cls.tmpdirname = tempfile.mkdtemp()...

[View in documentation](test_processing_perception_lm.py_docs.md)

### `shutil`

Occurrences: 2

Context: ...limitations under the License. import json import shutil import tempfile import unittest  from transformer...

[View in documentation](test_processing_perception_lm.py_docs.md)

### `start_header_id`

Occurrences: 3

Context: ...ral language.' %}"     "{%- endif %}"     "{{- '<|start_header_id|>system<|end_header_id|>\\n\\n' }}"     "{{- syst...

[View in documentation](test_processing_perception_lm.py_docs.md)

### `system_message`

Occurrences: 3

Context: ...ages[0]['role'] == 'system' -%}"     "    {%- set system_message = messages[0]['content']|trim %}\n"     "    {%- ...

[View in documentation](test_processing_perception_lm.py_docs.md)

### `tearDownClass`

Occurrences: 1

Context: ...kwargs).image_processor      @classmethod     def tearDownClass(cls):         shutil.rmtree(cls.tmpdirname, ignor...

[View in documentation](test_processing_perception_lm.py_docs.md)

### `tempfile`

Occurrences: 2

Context: ...der the License. import json import shutil import tempfile import unittest  from transformers import (     A...

[View in documentation](test_processing_perception_lm.py_docs.md)

### `test_chat_template_is_saved`

Occurrences: 1

Context: ...ooling_ratio": 2,         }  # fmt: skip      def test_chat_template_is_saved(self):         processor_loaded = self.processor_...

[View in documentation](test_processing_perception_lm.py_docs.md)

### `test_image_token_filling`

Occurrences: 1

Context: ...ocessor_dict.get("chat_template", None))      def test_image_token_filling(self):         processor = self.processor_class.f...

[View in documentation](test_processing_perception_lm.py_docs.md)

### `test_processing_common`

Occurrences: 1

Context: ... is_torch_available, is_vision_available  from ...test_processing_common import ProcessorTesterMixin   if is_vision_availa...

[View in documentation](test_processing_perception_lm.py_docs.md)

### `test_vanilla_image_with_no_tiles_token_filling`

Occurrences: 1

Context: ...ertEqual(inputs["pixel_values"].ndim, 5)      def test_vanilla_image_with_no_tiles_token_filling(self):         processor = self.processor_class.f...

[View in documentation](test_processing_perception_lm.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...r,     PerceptionLMProcessor, ) from transformers.testing_utils import require_read_token, require_vision from tr...

[View in documentation](test_processing_perception_lm.py_docs.md)

### `that`

Occurrences: 2

Context: ...to be saved as separate file and loaded back from that file         # so we check if the same template i...

[View in documentation](test_processing_perception_lm.py_docs.md)

### `tile_size`

Occurrences: 1

Context: ...sor = PerceptionLMImageProcessorFast(             tile_size=448, max_num_tiles=4, vision_input_type="thumb+ti...

[View in documentation](test_processing_perception_lm.py_docs.md)

### `to_json_string`

Occurrences: 1

Context: ...ocessor_dict_loaded = json.loads(processor_loaded.to_json_string())         # chat templates aren't serialized to ...

[View in documentation](test_processing_perception_lm.py_docs.md)

### `torch`

Occurrences: 3

Context: ...deoProcessor  if is_torch_available():     import torch   TEST_MODEL_PATH = "facebook/Perception-LM-1B"  ...

[View in documentation](test_processing_perception_lm.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...port shutil import tempfile import unittest  from transformers import (     AutoProcessor,     AutoTokenizer,   ...

[View in documentation](test_processing_perception_lm.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ... AutoTokenizer,     PerceptionLMProcessor, ) from transformers.testing_utils import require_read_token, require_vision from tr...

[View in documentation](test_processing_perception_lm.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...ls import require_read_token, require_vision from transformers.utils import is_torch_available, is_vision_available  f...

[View in documentation](test_processing_perception_lm.py_docs.md)

### `unittest`

Occurrences: 3

Context: ... import json import shutil import tempfile import unittest  from transformers import (     AutoProcessor,   ...

[View in documentation](test_processing_perception_lm.py_docs.md)

### `video_processor`

Occurrences: 3

Context: ... vision_input_type="thumb+tile"         )         video_processor = PerceptionLMVideoProcessor()         tokenizer ...

[View in documentation](test_processing_perception_lm.py_docs.md)

### `video_token_id`

Occurrences: 2

Context: ...e_token_id = processor.image_token_id         cls.video_token_id = processor.video_token_id      def get_tokenizer...

[View in documentation](test_processing_perception_lm.py_docs.md)

### `vision_input_type`

Occurrences: 2

Context: ...Fast(             tile_size=448, max_num_tiles=4, vision_input_type="thumb+tile"         )         video_processor = ...

[View in documentation](test_processing_perception_lm.py_docs.md)

