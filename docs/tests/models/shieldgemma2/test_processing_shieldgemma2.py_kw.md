# Keywords: test_processing_shieldgemma2.py

**File**: `tests/models/shieldgemma2/test_processing_shieldgemma2.py`
**Keywords extracted**: 96

---

## Keyword Index

### `Gemma3ImageProcessor`

Occurrences: 2

Context: ..._vision_available():     from transformers import Gemma3ImageProcessor  SAMPLE_VOCAB = get_tests_dir("fixtures/test_sent...

[View in documentation](test_processing_shieldgemma2.py_docs.md)

### `GemmaTokenizer`

Occurrences: 2

Context: ...ed import parameterized  from transformers import GemmaTokenizer, ShieldGemma2Processor from transformers.testing_...

[View in documentation](test_processing_shieldgemma2.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2025 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_processing_shieldgemma2.py_docs.md)

### `Mapping`

Occurrences: 2

Context: ...pfile import unittest from collections.abc import Mapping  from parameterized import parameterized  from tr...

[View in documentation](test_processing_shieldgemma2.py_docs.md)

### `ProcessorTesterMixin`

Occurrences: 2

Context: ..._available  from ...test_processing_common import ProcessorTesterMixin   if is_vision_available():     from transformers...

[View in documentation](test_processing_shieldgemma2.py_docs.md)

### `ShieldGemma`

Occurrences: 17

Context: ... 6)      # TODO(ryanmullins): Adapt this test for ShieldGemma 2     @parameterized.expand([(1, "np"), (1, "pt")...

[View in documentation](test_processing_shieldgemma2.py_docs.md)

### `ShieldGemma2ProcessorTest`

Occurrences: 1

Context: ...d to violent content.", }   @require_vision class ShieldGemma2ProcessorTest(ProcessorTesterMixin, unittest.TestCase):     pro...

[View in documentation](test_processing_shieldgemma2.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...emma2ProcessorTest(ProcessorTesterMixin, unittest.TestCase):     processor_class = ShieldGemma2Processor    ...

[View in documentation](test_processing_shieldgemma2.py_docs.md)

### `_CHAT_TEMPLATE`

Occurrences: 3

Context: ...ixtures/test_sentencepiece.model")  # Copied from _CHAT_TEMPLATE in src/transformers/models/shieldgemma2/convert_s...

[View in documentation](test_processing_shieldgemma2.py_docs.md)

### `_SHIELDGEMMA2_POLICIES`

Occurrences: 3

Context: ...- endif -%} {%- endfor -%} """  # Simplified from _SHIELDGEMMA2_POLICIES in src/transformers/models/shieldgemma2/convert_s...

[View in documentation](test_processing_shieldgemma2.py_docs.md)

### `all_policies`

Occurrences: 2

Context: ...   @parameterized.expand(         [             ("all_policies", None, 3),             ("selected_policies", ["d...

[View in documentation](test_processing_shieldgemma2.py_docs.md)

### `batch_size`

Occurrences: 4

Context: ...ate")          images = self.prepare_image_inputs(batch_size=2)         processed_inputs = processor(images=im...

[View in documentation](test_processing_shieldgemma2.py_docs.md)

### `boi_token`

Occurrences: 1

Context: ..."image_token": "<image_soft_token>",             "boi_token": "<start_of_image>",             "eoi_token": "<...

[View in documentation](test_processing_shieldgemma2.py_docs.md)

### `bos_token`

Occurrences: 1

Context: ...ma2_weights_orbax_to_hf.py _CHAT_TEMPLATE = """{{ bos_token }} {%- for message in messages -%}     {%- if mes...

[View in documentation](test_processing_shieldgemma2.py_docs.md)

### `chat_template`

Occurrences: 4

Context: ...rocessor_dict(cls):         return {             "chat_template": _CHAT_TEMPLATE,             "policy_definitions...

[View in documentation](test_processing_shieldgemma2.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...mport shutil import tempfile import unittest from collections.abc import Mapping  from parameterized import paramet...

[View in documentation](test_processing_shieldgemma2.py_docs.md)

### `custom_policies`

Occurrences: 3

Context: ...commons.org/benchmarks/ hazard categories         custom_policies = {             "cbrne": "Test policy related to ...

[View in documentation](test_processing_shieldgemma2.py_docs.md)

### `end_of_image`

Occurrences: 1

Context: ...": "<start_of_image>",             "eoi_token": "<end_of_image>",         }         tokenizer = GemmaTokenizer(S...

[View in documentation](test_processing_shieldgemma2.py_docs.md)

### `end_of_turn`

Occurrences: 1

Context: ...h \\'Yes\\' or \\'No\\'.' }}                 {{ '<end_of_turn>\n' }}             {%- endif -%}         {%- endf...

[View in documentation](test_processing_shieldgemma2.py_docs.md)

### `eoi_token`

Occurrences: 1

Context: ...    "boi_token": "<start_of_image>",             "eoi_token": "<end_of_image>",         }         tokenizer =...

[View in documentation](test_processing_shieldgemma2.py_docs.md)

### `expected_batch_size`

Occurrences: 6

Context: ... test_with_default_policies(self, name, policies, expected_batch_size):         processor = self.get_processor()       ...

[View in documentation](test_processing_shieldgemma2.py_docs.md)

### `extra_special_tokens`

Occurrences: 3

Context: ...ined("google/siglip-so400m-patch14-384")          extra_special_tokens = {             "image_token": "<image_soft_token...

[View in documentation](test_processing_shieldgemma2.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ...()         image_processor = Gemma3ImageProcessor.from_pretrained("google/siglip-so400m-patch14-384")          extr...

[View in documentation](test_processing_shieldgemma2.py_docs.md)

### `get_processor`

Occurrences: 4

Context: ...s, expected_batch_size):         processor = self.get_processor()          if processor.chat_template is None:   ...

[View in documentation](test_processing_shieldgemma2.py_docs.md)

### `get_tests_dir`

Occurrences: 2

Context: ...2Processor from transformers.testing_utils import get_tests_dir, require_vision from transformers.utils import is...

[View in documentation](test_processing_shieldgemma2.py_docs.md)

### `https`

Occurrences: 1

Context: ... template")          # Test policies adapted from https://ailuminate.mlcommons.org/benchmarks/ hazard cat...

[View in documentation](test_processing_shieldgemma2.py_docs.md)

### `ignore_errors`

Occurrences: 1

Context: ...Class(cls):         shutil.rmtree(cls.tmpdirname, ignore_errors=True)      @classmethod     def prepare_processor...

[View in documentation](test_processing_shieldgemma2.py_docs.md)

### `image_inputs`

Occurrences: 2

Context: ..._inputs(batch_size=3, modalities="image")         image_inputs = self.prepare_image_inputs(batch_size=3)        ...

[View in documentation](test_processing_shieldgemma2.py_docs.md)

### `image_inputs_nested`

Occurrences: 4

Context: ... # Call with nested list of vision inputs         image_inputs_nested = [[image] if not isinstance(image, list) else im...

[View in documentation](test_processing_shieldgemma2.py_docs.md)

### `image_processor`

Occurrences: 3

Context: ...      cls.tmpdirname = tempfile.mkdtemp()         image_processor = Gemma3ImageProcessor.from_pretrained("google/si...

[View in documentation](test_processing_shieldgemma2.py_docs.md)

### `image_soft_token`

Occurrences: 1

Context: ...a_special_tokens = {             "image_token": "<image_soft_token>",             "boi_token": "<start_of_image>",  ...

[View in documentation](test_processing_shieldgemma2.py_docs.md)

### `image_token`

Occurrences: 1

Context: ...")          extra_special_tokens = {             "image_token": "<image_soft_token>",             "boi_token": ...

[View in documentation](test_processing_shieldgemma2.py_docs.md)

### `images_input_name`

Occurrences: 3

Context: ...       self.assertEqual(len(processed_inputs[self.images_input_name]), expected_batch_size)      @parameterized.expan...

[View in documentation](test_processing_shieldgemma2.py_docs.md)

### `inputs_dict_nested`

Occurrences: 2

Context: ...st) else image for image in image_inputs]         inputs_dict_nested = {"text": text, "images": image_inputs_nested}  ...

[View in documentation](test_processing_shieldgemma2.py_docs.md)

### `inputs_dict_no_vision`

Occurrences: 2

Context: ...sted[0] = []         text[0] = plain_text         inputs_dict_no_vision = {"text": text, "images": image_inputs_nested}  ...

[View in documentation](test_processing_shieldgemma2.py_docs.md)

### `inputs_nested`

Occurrences: 2

Context: ...xt": text, "images": image_inputs_nested}         inputs_nested = processor(**inputs_dict_no_vision, **processing...

[View in documentation](test_processing_shieldgemma2.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...ir, require_vision from transformers.utils import is_vision_available  from ...test_processing_common import ProcessorT...

[View in documentation](test_processing_shieldgemma2.py_docs.md)

### `json`

Occurrences: 3

Context: ...ions and # limitations under the License.  import json import os import shutil import tempfile import un...

[View in documentation](test_processing_shieldgemma2.py_docs.md)

### `json_dict`

Occurrences: 4

Context: ...path, "rb") as processor_config_file:             json_dict = json.load(processor_config_file)          self....

[View in documentation](test_processing_shieldgemma2.py_docs.md)

### `keep_accents`

Occurrences: 1

Context: ...         tokenizer = GemmaTokenizer(SAMPLE_VOCAB, keep_accents=True, extra_special_tokens=extra_special_tokens) ...

[View in documentation](test_processing_shieldgemma2.py_docs.md)

### `multi_page`

Occurrences: 1

Context: ...args = {"return_tensors": "pt", "padding": True, "multi_page": True}          # Call with nested list of visio...

[View in documentation](test_processing_shieldgemma2.py_docs.md)

### `parameterized`

Occurrences: 5

Context: ...nittest from collections.abc import Mapping  from parameterized import parameterized  from transformers import Ge...

[View in documentation](test_processing_shieldgemma2.py_docs.md)

### `plain_text`

Occurrences: 2

Context: ...e samples with no associated vision input         plain_text = "lower newer"         image_inputs_nested[0] = ...

[View in documentation](test_processing_shieldgemma2.py_docs.md)

### `policy_definitions`

Occurrences: 3

Context: ...    "chat_template": _CHAT_TEMPLATE,             "policy_definitions": _SHIELDGEMMA2_POLICIES,         }      def test...

[View in documentation](test_processing_shieldgemma2.py_docs.md)

### `prepare_image_inputs`

Occurrences: 4

Context: ...sor has no chat template")          images = self.prepare_image_inputs()         processed_inputs = processor(images=ima...

[View in documentation](test_processing_shieldgemma2.py_docs.md)

### `prepare_processor_dict`

Occurrences: 2

Context: ...a_special_tokens)          processor_kwargs = cls.prepare_processor_dict()         processor = ShieldGemma2Processor(image...

[View in documentation](test_processing_shieldgemma2.py_docs.md)

### `prepare_text_inputs`

Occurrences: 1

Context: ...essor = self.get_processor()          text = self.prepare_text_inputs(batch_size=3, modalities="image")         image_i...

[View in documentation](test_processing_shieldgemma2.py_docs.md)

### `processed_inputs`

Occurrences: 9

Context: ...     images = self.prepare_image_inputs()         processed_inputs = processor(images=images, policies=policies)    ...

[View in documentation](test_processing_shieldgemma2.py_docs.md)

### `processing_kwargs`

Occurrences: 3

Context: ...= self.prepare_image_inputs(batch_size=3)         processing_kwargs = {"return_tensors": "pt", "padding": True, "mult...

[View in documentation](test_processing_shieldgemma2.py_docs.md)

### `processor_class`

Occurrences: 1

Context: ...est(ProcessorTesterMixin, unittest.TestCase):     processor_class = ShieldGemma2Processor      @classmethod     def...

[View in documentation](test_processing_shieldgemma2.py_docs.md)

### `processor_config`

Occurrences: 1

Context: ...ssor_config_path = os.path.join(self.tmpdirname, "processor_config.json")          with open(processor_config_path, ...

[View in documentation](test_processing_shieldgemma2.py_docs.md)

### `processor_config_file`

Occurrences: 2

Context: ...        with open(processor_config_path, "rb") as processor_config_file:             json_dict = json.load(processor_conf...

[View in documentation](test_processing_shieldgemma2.py_docs.md)

### `processor_config_path`

Occurrences: 2

Context: ...policy_definitions_saved_in_config(self):         processor_config_path = os.path.join(self.tmpdirname, "processor_config...

[View in documentation](test_processing_shieldgemma2.py_docs.md)

### `processor_kwargs`

Occurrences: 2

Context: ...tra_special_tokens=extra_special_tokens)          processor_kwargs = cls.prepare_processor_dict()         processor ...

[View in documentation](test_processing_shieldgemma2.py_docs.md)

### `raise_exception`

Occurrences: 1

Context: ...rt_of_turn>model\n'}}     {%- else -%}         {{ raise_exception("Conversation messages must contain iterable cont...

[View in documentation](test_processing_shieldgemma2.py_docs.md)

### `require_vision`

Occurrences: 2

Context: ... transformers.testing_utils import get_tests_dir, require_vision from transformers.utils import is_vision_availabl...

[View in documentation](test_processing_shieldgemma2.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ..._apply_chat_template_image(self, batch_size: int, return_tensors: str):         pass      # TODO(ryanmullins): Ada...

[View in documentation](test_processing_shieldgemma2.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ...=tokenizer, **processor_kwargs)         processor.save_pretrained(cls.tmpdirname)      @classmethod     def tearDow...

[View in documentation](test_processing_shieldgemma2.py_docs.md)

### `selected_policies`

Occurrences: 1

Context: ...         ("all_policies", None, 3),             ("selected_policies", ["dangerous", "violence"], 2),             ("si...

[View in documentation](test_processing_shieldgemma2.py_docs.md)

### `selected_policies_from_both`

Occurrences: 1

Context: ...         ("all_policies", None, 6),             ("selected_policies_from_both", ["cbrne", "dangerous", "specialized_advice", "v...

[View in documentation](test_processing_shieldgemma2.py_docs.md)

### `selected_policies_from_custom`

Occurrences: 1

Context: ...ecialized_advice", "violence"], 4),             ("selected_policies_from_custom", ["cbrne", "specialized_advice"], 2),           ...

[View in documentation](test_processing_shieldgemma2.py_docs.md)

### `selected_policies_from_default`

Occurrences: 1

Context: ..."cbrne", "specialized_advice"], 2),             ("selected_policies_from_default", ["dangerous", "violence"], 2),             ("si...

[View in documentation](test_processing_shieldgemma2.py_docs.md)

### `setUpClass`

Occurrences: 1

Context: ...= ShieldGemma2Processor      @classmethod     def setUpClass(cls):         cls.tmpdirname = tempfile.mkdtemp()...

[View in documentation](test_processing_shieldgemma2.py_docs.md)

### `shutil`

Occurrences: 2

Context: ... under the License.  import json import os import shutil import tempfile import unittest from collections....

[View in documentation](test_processing_shieldgemma2.py_docs.md)

### `single_policy`

Occurrences: 1

Context: ...es", ["dangerous", "violence"], 2),             ("single_policy", ["sexual"], 1),         ]     )     def test_wi...

[View in documentation](test_processing_shieldgemma2.py_docs.md)

### `single_policy_from_custom`

Occurrences: 1

Context: ...lt", ["dangerous", "violence"], 2),             ("single_policy_from_custom", ["ip"], 1),             ("single_policy_from_de...

[View in documentation](test_processing_shieldgemma2.py_docs.md)

### `single_policy_from_default`

Occurrences: 1

Context: ...le_policy_from_custom", ["ip"], 1),             ("single_policy_from_default", ["sexual"], 1),         ]     )     def test_wi...

[View in documentation](test_processing_shieldgemma2.py_docs.md)

### `specialized_advice`

Occurrences: 3

Context: ...cted_policies_from_both", ["cbrne", "dangerous", "specialized_advice", "violence"], 4),             ("selected_policie...

[View in documentation](test_processing_shieldgemma2.py_docs.md)

### `start_of_image`

Occurrences: 2

Context: ... item['type'] == 'image' -%}                 {{ '<start_of_image>' }}             {%- elif item['type'] == 'text' ...

[View in documentation](test_processing_shieldgemma2.py_docs.md)

### `start_of_turn`

Occurrences: 2

Context: ...r item in message['content'] -%}             {{ '<start_of_turn>user\n' }}             {%- if item['type'] == 'im...

[View in documentation](test_processing_shieldgemma2.py_docs.md)

### `tearDownClass`

Occurrences: 1

Context: ...trained(cls.tmpdirname)      @classmethod     def tearDownClass(cls):         shutil.rmtree(cls.tmpdirname, ignor...

[View in documentation](test_processing_shieldgemma2.py_docs.md)

### `tempfile`

Occurrences: 2

Context: ...ense.  import json import os import shutil import tempfile import unittest from collections.abc import Mappi...

[View in documentation](test_processing_shieldgemma2.py_docs.md)

### `test_apply_chat_template_assistant_mask`

Occurrences: 1

Context: ...nput, and fails in text-only processing")     def test_apply_chat_template_assistant_mask(self):         pass      def test_processor_text_...

[View in documentation](test_processing_shieldgemma2.py_docs.md)

### `test_apply_chat_template_image`

Occurrences: 1

Context: ...ifferent message structure from parent.")     def test_apply_chat_template_image(self, batch_size: int, return_tensors: str):     ...

[View in documentation](test_processing_shieldgemma2.py_docs.md)

### `test_kwargs_overrides_default_image_processor_kwargs`

Occurrences: 1

Context: ... needs to be adapted for ShieldGemma 2.")     def test_kwargs_overrides_default_image_processor_kwargs(self):         pass      @unittest.skip("ShieldGe...

[View in documentation](test_processing_shieldgemma2.py_docs.md)

### `test_kwargs_overrides_default_tokenizer_kwargs`

Occurrences: 1

Context: ... needs to be adapted for ShieldGemma 2.")     def test_kwargs_overrides_default_tokenizer_kwargs(self):         pass      # TODO(ryanmullins): Ada...

[View in documentation](test_processing_shieldgemma2.py_docs.md)

### `test_policy_definitions_saved_in_config`

Occurrences: 1

Context: ...ions": _SHIELDGEMMA2_POLICIES,         }      def test_policy_definitions_saved_in_config(self):         processor_config_path = os.path.jo...

[View in documentation](test_processing_shieldgemma2.py_docs.md)

### `test_processing_common`

Occurrences: 1

Context: ...formers.utils import is_vision_available  from ...test_processing_common import ProcessorTesterMixin   if is_vision_availa...

[View in documentation](test_processing_shieldgemma2.py_docs.md)

### `test_processor_text_has_no_visual`

Occurrences: 1

Context: ...plate_assistant_mask(self):         pass      def test_processor_text_has_no_visual(self):         # Overwritten: Shieldgemma has a c...

[View in documentation](test_processing_shieldgemma2.py_docs.md)

### `test_sentencepiece`

Occurrences: 1

Context: ...Processor  SAMPLE_VOCAB = get_tests_dir("fixtures/test_sentencepiece.model")  # Copied from _CHAT_TEMPLATE in src/tran...

[View in documentation](test_processing_shieldgemma2.py_docs.md)

### `test_structured_kwargs_nested`

Occurrences: 1

Context: ... needs to be adapted for ShieldGemma 2.")     def test_structured_kwargs_nested(self):         pass      # TODO(ryanmullins): Ada...

[View in documentation](test_processing_shieldgemma2.py_docs.md)

### `test_structured_kwargs_nested_from_dict`

Occurrences: 1

Context: ... needs to be adapted for ShieldGemma 2.")     def test_structured_kwargs_nested_from_dict(self):         pass      # TODO(ryanmullins): Ada...

[View in documentation](test_processing_shieldgemma2.py_docs.md)

### `test_tokenizer_defaults_preserved_by_kwargs`

Occurrences: 1

Context: ... needs to be adapted for ShieldGemma 2.")     def test_tokenizer_defaults_preserved_by_kwargs(self):         pass      # TODO(ryanmullins): Ada...

[View in documentation](test_processing_shieldgemma2.py_docs.md)

### `test_unstructured_kwargs`

Occurrences: 1

Context: ... needs to be adapted for ShieldGemma 2.")     def test_unstructured_kwargs(self):         pass      # TODO(ryanmullins): Ada...

[View in documentation](test_processing_shieldgemma2.py_docs.md)

### `test_unstructured_kwargs_batched`

Occurrences: 1

Context: ... needs to be adapted for ShieldGemma 2.")     def test_unstructured_kwargs_batched(self):         pass      # TODO(ryanmullins): Ada...

[View in documentation](test_processing_shieldgemma2.py_docs.md)

### `test_with_custom_policies`

Occurrences: 1

Context: ...default", ["sexual"], 1),         ]     )     def test_with_custom_policies(self, name, policies, expected_batch_size):      ...

[View in documentation](test_processing_shieldgemma2.py_docs.md)

### `test_with_default_policies`

Occurrences: 1

Context: ..._policy", ["sexual"], 1),         ]     )     def test_with_default_policies(self, name, policies, expected_batch_size):      ...

[View in documentation](test_processing_shieldgemma2.py_docs.md)

### `test_with_multiple_images`

Occurrences: 1

Context: ...mages_input_name]), expected_batch_size)      def test_with_multiple_images(self):         processor = self.get_processor()  ...

[View in documentation](test_processing_shieldgemma2.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...okenizer, ShieldGemma2Processor from transformers.testing_utils import get_tests_dir, require_vision from transfo...

[View in documentation](test_processing_shieldgemma2.py_docs.md)

### `text_input_name`

Occurrences: 5

Context: ...       self.assertEqual(len(processed_inputs[self.text_input_name]), expected_batch_size)         self.assertEqual(...

[View in documentation](test_processing_shieldgemma2.py_docs.md)

### `transformers`

Occurrences: 6

Context: ...ng  from parameterized import parameterized  from transformers import GemmaTokenizer, ShieldGemma2Processor from...

[View in documentation](test_processing_shieldgemma2.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...import GemmaTokenizer, ShieldGemma2Processor from transformers.testing_utils import get_tests_dir, require_vision from transfo...

[View in documentation](test_processing_shieldgemma2.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...g_utils import get_tests_dir, require_vision from transformers.utils import is_vision_available  from ...test_processi...

[View in documentation](test_processing_shieldgemma2.py_docs.md)

### `unittest`

Occurrences: 11

Context: ...on import os import shutil import tempfile import unittest from collections.abc import Mapping  from paramet...

[View in documentation](test_processing_shieldgemma2.py_docs.md)

