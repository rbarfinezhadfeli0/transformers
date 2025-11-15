# Keywords: test_processing_mllama.py

**File**: `tests/models/mllama/test_processing_mllama.py`
**Keywords extracted**: 93

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 HuggingFace Inc. # # Licensed under the Apache License, Versi...

[View in documentation](test_processing_mllama.py_docs.md)

### `Image`

Occurrences: 3

Context: ...h   if is_vision_available():     from PIL import Image   @require_torch @require_vision class MllamaProc...

[View in documentation](test_processing_mllama.py_docs.md)

### `MllamaProcessor`

Occurrences: 6

Context: ...est  import numpy as np  from transformers import MllamaProcessor from transformers.testing_utils import require_to...

[View in documentation](test_processing_mllama.py_docs.md)

### `MllamaProcessorTest`

Occurrences: 1

Context: ...port Image   @require_torch @require_vision class MllamaProcessorTest(ProcessorTesterMixin, unittest.TestCase):     pro...

[View in documentation](test_processing_mllama.py_docs.md)

### `ProcessorTesterMixin`

Occurrences: 2

Context: ..._available  from ...test_processing_common import ProcessorTesterMixin, url_to_local_path   if is_vision_available():   ...

[View in documentation](test_processing_mllama.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...llamaProcessorTest(ProcessorTesterMixin, unittest.TestCase):     processor_class = MllamaProcessor      @cla...

[View in documentation](test_processing_mllama.py_docs.md)

### `ValueError`

Occurrences: 6

Context: ...things",         ]         with self.assertRaises(ValueError):             processor(text=text, images=None, p...

[View in documentation](test_processing_mllama.py_docs.md)

### `add_generation_prompt`

Occurrences: 7

Context: ... %}{% endif %}{{ '<|eot_id|>' }}{% endfor %}{% if add_generation_prompt %}{{ '<|start_header_id|>assistant<|end_header_id...

[View in documentation](test_processing_mllama.py_docs.md)

### `apply_chat_template`

Occurrences: 6

Context: ...ned(self.tmpdirname)         rendered = processor.apply_chat_template(messages, add_generation_prompt=True, tokenize=Fa...

[View in documentation](test_processing_mllama.py_docs.md)

### `attention_mask`

Occurrences: 3

Context: ...], expected_ids)         self.assertEqual(inputs["attention_mask"][0], [1] * len(expected_ids))         self.asser...

[View in documentation](test_processing_mllama.py_docs.md)

### `attention_mask_i`

Occurrences: 3

Context: ... (2, 2, 4, 3, 256, 256))         for input_ids_i, attention_mask_i, expected_ids_i in zip(             inputs["input...

[View in documentation](test_processing_mllama.py_docs.md)

### `batch_size`

Occurrences: 6

Context: ...y nested batch     def prepare_image_inputs(self, batch_size: int | None = None):         """This function pre...

[View in documentation](test_processing_mllama.py_docs.md)

### `begin_of_text`

Occurrences: 4

Context: ...se)          expected_rendered = (             "<|begin_of_text|>"             "<|start_header_id|>user<|end_head...

[View in documentation](test_processing_mllama.py_docs.md)

### `bos_token`

Occurrences: 3

Context: ...id = processor.tokenizer.pad_token_id         cls.bos_token = processor.bos_token         cls.bos_token_id = ...

[View in documentation](test_processing_mllama.py_docs.md)

### `bos_token_id`

Occurrences: 5

Context: ...  cls.bos_token = processor.bos_token         cls.bos_token_id = processor.tokenizer.bos_token_id         cls.tm...

[View in documentation](test_processing_mllama.py_docs.md)

### `chat_template`

Occurrences: 4

Context: ...ef prepare_processor_dict(self):         return {"chat_template": "{% for message in messages %}{% if loop.index0...

[View in documentation](test_processing_mllama.py_docs.md)

### `cross_attention_mask`

Occurrences: 11

Context: ...pected_ids))         self.assertEqual(inputs.get("cross_attention_mask"), None)          # Test a single sample with ima...

[View in documentation](test_processing_mllama.py_docs.md)

### `do_rescale`

Occurrences: 1

Context: ...put,             return_tensors="pt",             do_rescale=True,             rescale_factor=-1.0,           ...

[View in documentation](test_processing_mllama.py_docs.md)

### `end_header_id`

Occurrences: 8

Context: ...%}{{ '<|start_header_id|>' + message['role'] + '<|end_header_id|>\n\n' }}{% if message['content'] is string %}{{ ...

[View in documentation](test_processing_mllama.py_docs.md)

### `end_of_header`

Occurrences: 3

Context: ...   9125,  # "system"                 128007,  # <|end_of_header|>                 271,  # "\n\n"                 ...

[View in documentation](test_processing_mllama.py_docs.md)

### `end_of_text`

Occurrences: 1

Context: ...ext = "<|begin_of_text|>This is a test sentence.<|end_of_text|>"         inputs = processor(text=text)         ...

[View in documentation](test_processing_mllama.py_docs.md)

### `eot_id`

Occurrences: 7

Context: ...'text'] }}{% endif %}{% endfor %}{% endif %}{{ '<|eot_id|>' }}{% endfor %}{% if add_generation_prompt %}{{...

[View in documentation](test_processing_mllama.py_docs.md)

### `expected_ids`

Occurrences: 12

Context: ...dd_generation_prompt=True, tokenize=True)         expected_ids = [             [                 128000,  # <|be...

[View in documentation](test_processing_mllama.py_docs.md)

### `expected_ids_i`

Occurrences: 2

Context: ... 256))         for input_ids_i, attention_mask_i, expected_ids_i in zip(             inputs["input_ids"], inputs["...

[View in documentation](test_processing_mllama.py_docs.md)

### `expected_rendered`

Occurrences: 4

Context: ..._generation_prompt=True, tokenize=False)          expected_rendered = (             "<|begin_of_text|>"             "...

[View in documentation](test_processing_mllama.py_docs.md)

### `first_image_first_tile_attention`

Occurrences: 9

Context: ...ple_mask = cross_attention_mask[0].copy()         first_image_first_tile_attention = first_sample_mask[:, :1, :1]  # text tokens, im...

[View in documentation](test_processing_mllama.py_docs.md)

### `first_sample_mask`

Occurrences: 2

Context: ...rst sample is attended to all text tokens         first_sample_mask = cross_attention_mask[0].copy()         first_im...

[View in documentation](test_processing_mllama.py_docs.md)

### `from_pretrained`

Occurrences: 5

Context: ...g/mllama-11b"         processor = MllamaProcessor.from_pretrained(cls.checkpoint)         cls.image1 = Image.new("R...

[View in documentation](test_processing_mllama.py_docs.md)

### `get_attributes`

Occurrences: 1

Context: ... if "image_processor" not in self.processor_class.get_attributes():             self.skipTest(f"image_processor at...

[View in documentation](test_processing_mllama.py_docs.md)

### `get_processor`

Occurrences: 1

Context: ...cation=True` is set."""          processor = self.get_processor()          input_str = self.prepare_text_inputs(b...

[View in documentation](test_processing_mllama.py_docs.md)

### `ignore_errors`

Occurrences: 1

Context: ...ge2.close()         shutil.rmtree(cls.tmpdirname, ignore_errors=True)      def prepare_processor_dict(self):     ...

[View in documentation](test_processing_mllama.py_docs.md)

### `image_input`

Occurrences: 5

Context: ..._inputs(batch_size=2, modalities="image")         image_input = self.prepare_image_inputs(batch_size=2)        ...

[View in documentation](test_processing_mllama.py_docs.md)

### `image_processor`

Occurrences: 2

Context: ... nesting, so we better throw an error         if "image_processor" not in self.processor_class.get_attributes():   ...

[View in documentation](test_processing_mllama.py_docs.md)

### `image_str`

Occurrences: 2

Context: ... Test a single sample with image and text         image_str = "<|image|>"         text_str = "This is a test ...

[View in documentation](test_processing_mllama.py_docs.md)

### `image_token`

Occurrences: 2

Context: ...image2 = Image.new("RGB", (512, 128))         cls.image_token = processor.image_token         cls.image_token_i...

[View in documentation](test_processing_mllama.py_docs.md)

### `image_token_id`

Occurrences: 6

Context: ...s.image_token = processor.image_token         cls.image_token_id = processor.image_token_id         cls.pad_token_...

[View in documentation](test_processing_mllama.py_docs.md)

### `images_input_name`

Occurrences: 1

Context: ...      )          self.assertLessEqual(inputs[self.images_input_name][0][0].mean(), 0)         self.assertTrue(       ...

[View in documentation](test_processing_mllama.py_docs.md)

### `input_ids`

Occurrences: 10

Context: ...              ],             },         ]         input_ids = processor.apply_chat_template(messages, add_gen...

[View in documentation](test_processing_mllama.py_docs.md)

### `input_ids_i`

Occurrences: 3

Context: ...lues"].shape, (2, 2, 4, 3, 256, 256))         for input_ids_i, attention_mask_i, expected_ids_i in zip(        ...

[View in documentation](test_processing_mllama.py_docs.md)

### `input_str`

Occurrences: 5

Context: ...rocessor_without_typed_kwargs(processor)          input_str = self.prepare_text_inputs(batch_size=2, modaliti...

[View in documentation](test_processing_mllama.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...ch, require_vision from transformers.utils import is_vision_available  from ...test_processing_common import ProcessorT...

[View in documentation](test_processing_mllama.py_docs.md)

### `json`

Occurrences: 3

Context: ...ions and # limitations under the License.  import json import shutil import tempfile import unittest  im...

[View in documentation](test_processing_mllama.py_docs.md)

### `max_length`

Occurrences: 2

Context: ...=-1.0,             padding="longest",             max_length=76,         )          self.assertLessEqual(input...

[View in documentation](test_processing_mllama.py_docs.md)

### `messages_list`

Occurrences: 2

Context: ...d_ids)          # text format for content         messages_list = [             {                 "role": "user",...

[View in documentation](test_processing_mllama.py_docs.md)

### `messages_str`

Occurrences: 2

Context: ...               ],             }         ]         messages_str = [             {                 "role": "user",...

[View in documentation](test_processing_mllama.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...rt shutil import tempfile import unittest  import numpy as np  from transformers import MllamaProcessor f...

[View in documentation](test_processing_mllama.py_docs.md)

### `pad_ids`

Occurrences: 3

Context: ...ntion_mask"], expected_ids         ):             pad_ids = [id for id, m in zip(input_ids_i, attention_mas...

[View in documentation](test_processing_mllama.py_docs.md)

### `pad_token_id`

Occurrences: 3

Context: ...e_token_id = processor.image_token_id         cls.pad_token_id = processor.tokenizer.pad_token_id         cls.bo...

[View in documentation](test_processing_mllama.py_docs.md)

### `pixel_values`

Occurrences: 3

Context: ... "height": 224})         self.assertEqual(inputs["pixel_values"].shape, (1, 1, 4, 3, 224, 224))          # Test ...

[View in documentation](test_processing_mllama.py_docs.md)

### `prepare_components`

Occurrences: 1

Context: ...ssor_class}")         processor_components = self.prepare_components()         processor_kwargs = self.prepare_process...

[View in documentation](test_processing_mllama.py_docs.md)

### `prepare_image_inputs`

Occurrences: 4

Context: ...s images to be an explicitly nested batch     def prepare_image_inputs(self, batch_size: int | None = None):         """...

[View in documentation](test_processing_mllama.py_docs.md)

### `prepare_processor_dict`

Occurrences: 3

Context: ...tree(cls.tmpdirname, ignore_errors=True)      def prepare_processor_dict(self):         return {"chat_template": "{% for m...

[View in documentation](test_processing_mllama.py_docs.md)

### `prepare_text_inputs`

Occurrences: 2

Context: ...typed_kwargs(processor)          input_str = self.prepare_text_inputs(batch_size=2, modalities="image")         image_i...

[View in documentation](test_processing_mllama.py_docs.md)

### `processor_class`

Occurrences: 5

Context: ...est(ProcessorTesterMixin, unittest.TestCase):     processor_class = MllamaProcessor      @classmethod     def setUp...

[View in documentation](test_processing_mllama.py_docs.md)

### `processor_components`

Occurrences: 2

Context: ...e not present in {self.processor_class}")         processor_components = self.prepare_components()         processor_kwa...

[View in documentation](test_processing_mllama.py_docs.md)

### `processor_dict`

Occurrences: 2

Context: ...o we check if the same template is loaded         processor_dict = self.prepare_processor_dict()         self.asse...

[View in documentation](test_processing_mllama.py_docs.md)

### `processor_dict_loaded`

Occurrences: 2

Context: ...or_class.from_pretrained(self.tmpdirname)         processor_dict_loaded = json.loads(processor_loaded.to_json_string())  ...

[View in documentation](test_processing_mllama.py_docs.md)

### `processor_kwargs`

Occurrences: 2

Context: ...or_components = self.prepare_components()         processor_kwargs = self.prepare_processor_dict()         processor...

[View in documentation](test_processing_mllama.py_docs.md)

### `processor_loaded`

Occurrences: 3

Context: ...   def test_chat_template_is_saved(self):         processor_loaded = self.processor_class.from_pretrained(self.tmpdi...

[View in documentation](test_processing_mllama.py_docs.md)

### `rendered_list`

Occurrences: 2

Context: ... two sentences",             }         ]          rendered_list = processor.apply_chat_template(messages_list, ad...

[View in documentation](test_processing_mllama.py_docs.md)

### `rendered_str`

Occurrences: 2

Context: ...d_generation_prompt=True, tokenize=False)         rendered_str = processor.apply_chat_template(messages_str, add...

[View in documentation](test_processing_mllama.py_docs.md)

### `require_torch`

Occurrences: 2

Context: ...aProcessor from transformers.testing_utils import require_torch, require_vision from transformers.utils import is...

[View in documentation](test_processing_mllama.py_docs.md)

### `require_vision`

Occurrences: 2

Context: ... transformers.testing_utils import require_torch, require_vision from transformers.utils import is_vision_availabl...

[View in documentation](test_processing_mllama.py_docs.md)

### `rescale_factor`

Occurrences: 1

Context: ...rs="pt",             do_rescale=True,             rescale_factor=-1.0,             padding="longest",             ...

[View in documentation](test_processing_mllama.py_docs.md)

### `return_tensors`

Occurrences: 3

Context: ..._str,             images=image_input,             return_tensors="pt",             do_rescale=True,             re...

[View in documentation](test_processing_mllama.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ...tmpdirname = tempfile.mkdtemp()         processor.save_pretrained(cls.tmpdirname)      @classmethod     def tearDow...

[View in documentation](test_processing_mllama.py_docs.md)

### `second_image_two_tiles_attention`

Occurrences: 3

Context: ..._image_first_tile_attention}",         )          second_image_two_tiles_attention = second_sample_mask[8:, 1:2, :2]  # text tokens,...

[View in documentation](test_processing_mllama.py_docs.md)

### `second_sample_mask`

Occurrences: 7

Context: ...ion}",         )          # second sample         second_sample_mask = cross_attention_mask[1].copy()         first_im...

[View in documentation](test_processing_mllama.py_docs.md)

### `setUpClass`

Occurrences: 1

Context: ...class = MllamaProcessor      @classmethod     def setUpClass(cls):         cls.checkpoint = "hf-internal-testi...

[View in documentation](test_processing_mllama.py_docs.md)

### `shutil`

Occurrences: 2

Context: ...imitations under the License.  import json import shutil import tempfile import unittest  import numpy as ...

[View in documentation](test_processing_mllama.py_docs.md)

### `skip_processor_without_typed_kwargs`

Occurrences: 1

Context: ...ssor_components, **processor_kwargs)         self.skip_processor_without_typed_kwargs(processor)          input_str = self.prepare_text...

[View in documentation](test_processing_mllama.py_docs.md)

### `start_header_id`

Occurrences: 11

Context: ...oop.index0 == 0 %}{{ bos_token }}{% endif %}{{ '<|start_header_id|>' + message['role'] + '<|end_header_id|>\n\n' }}...

[View in documentation](test_processing_mllama.py_docs.md)

### `tearDownClass`

Occurrences: 1

Context: ...trained(cls.tmpdirname)      @classmethod     def tearDownClass(cls):         cls.image1.close()         cls.imag...

[View in documentation](test_processing_mllama.py_docs.md)

### `tempfile`

Occurrences: 2

Context: ...er the License.  import json import shutil import tempfile import unittest  import numpy as np  from transfo...

[View in documentation](test_processing_mllama.py_docs.md)

### `test_apply_chat_template`

Occurrences: 1

Context: ...ocessor_dict.get("chat_template", None))      def test_apply_chat_template(self):         # Message contains content which a...

[View in documentation](test_processing_mllama.py_docs.md)

### `test_chat_template_is_saved`

Occurrences: 1

Context: ...r image in images]         return images      def test_chat_template_is_saved(self):         processor_loaded = self.processor_...

[View in documentation](test_processing_mllama.py_docs.md)

### `test_process_interleaved_images_prompts_image_error`

Occurrences: 1

Context: ...l zeros: {second_sample_mask}"         )      def test_process_interleaved_images_prompts_image_error(self):         text = [             "This is a te...

[View in documentation](test_processing_mllama.py_docs.md)

### `test_process_interleaved_images_prompts_image_splitting`

Occurrences: 1

Context: ...assertEqual(rendered_list, rendered_str)      def test_process_interleaved_images_prompts_image_splitting(self):         processor = MllamaProcessor.from_p...

[View in documentation](test_processing_mllama.py_docs.md)

### `test_processing_common`

Occurrences: 1

Context: ...formers.utils import is_vision_available  from ...test_processing_common import ProcessorTesterMixin, url_to_local_path   ...

[View in documentation](test_processing_mllama.py_docs.md)

### `test_processor_text_has_no_visual`

Occurrences: 1

Context: ... image ttogether with multimodal inputs")     def test_processor_text_has_no_visual(self):         pass ...

[View in documentation](test_processing_mllama.py_docs.md)

### `test_special_mm_token_truncation`

Occurrences: 1

Context: ...self.text_input_name][1]) < 76         )      def test_special_mm_token_truncation(self):         """Tests that special vision token...

[View in documentation](test_processing_mllama.py_docs.md)

### `test_unstructured_kwargs_batched`

Occurrences: 1

Context: ...or(text=text, images=None, padding=True)      def test_unstructured_kwargs_batched(self):         # Overridden because Mllama expect...

[View in documentation](test_processing_mllama.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...sformers import MllamaProcessor from transformers.testing_utils import require_torch, require_vision from transfo...

[View in documentation](test_processing_mllama.py_docs.md)

### `text_input_name`

Occurrences: 3

Context: ...     self.assertTrue(             len(inputs[self.text_input_name][0]) == len(inputs[self.text_input_name][1])     ...

[View in documentation](test_processing_mllama.py_docs.md)

### `text_str`

Occurrences: 2

Context: ... and text         image_str = "<|image|>"         text_str = "This is a test sentence."         text = image...

[View in documentation](test_processing_mllama.py_docs.md)

### `that`

Occurrences: 7

Context: ...to be saved as separate file and loaded back from that file         # so we check if the same template i...

[View in documentation](test_processing_mllama.py_docs.md)

### `to_json_string`

Occurrences: 1

Context: ...ocessor_dict_loaded = json.loads(processor_loaded.to_json_string())         # chat templates aren't serialized to ...

[View in documentation](test_processing_mllama.py_docs.md)

### `transformers`

Occurrences: 6

Context: ...empfile import unittest  import numpy as np  from transformers import MllamaProcessor from transformers.testing_...

[View in documentation](test_processing_mllama.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...np  from transformers import MllamaProcessor from transformers.testing_utils import require_torch, require_vision from transfo...

[View in documentation](test_processing_mllama.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...g_utils import require_torch, require_vision from transformers.utils import is_vision_available  from ...test_processi...

[View in documentation](test_processing_mllama.py_docs.md)

### `unittest`

Occurrences: 3

Context: ... import json import shutil import tempfile import unittest  import numpy as np  from transformers import Mll...

[View in documentation](test_processing_mllama.py_docs.md)

### `url_to_local_path`

Occurrences: 3

Context: ...st_processing_common import ProcessorTesterMixin, url_to_local_path   if is_vision_available():     from PIL import I...

[View in documentation](test_processing_mllama.py_docs.md)

