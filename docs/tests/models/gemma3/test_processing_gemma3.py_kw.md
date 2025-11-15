# Keywords: test_processing_gemma3.py

**File**: `tests/models/gemma3/test_processing_gemma3.py`
**Keywords extracted**: 79

---

## Keyword Index

### `Gemma3ImageProcessor`

Occurrences: 2

Context: ..._vision_available():     from transformers import Gemma3ImageProcessor  SAMPLE_VOCAB = get_tests_dir("fixtures/test_sent...

[View in documentation](test_processing_gemma3.py_docs.md)

### `Gemma3Processor`

Occurrences: 3

Context: ...empfile import unittest  from transformers import Gemma3Processor, GemmaTokenizer from transformers.testing_utils i...

[View in documentation](test_processing_gemma3.py_docs.md)

### `Gemma3ProcessorTest`

Occurrences: 1

Context: ...est_sentencepiece.model")   @require_vision class Gemma3ProcessorTest(ProcessorTesterMixin, unittest.TestCase):     pro...

[View in documentation](test_processing_gemma3.py_docs.md)

### `GemmaTokenizer`

Occurrences: 2

Context: ...ittest  from transformers import Gemma3Processor, GemmaTokenizer from transformers.testing_utils import get_tests_...

[View in documentation](test_processing_gemma3.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2025 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_processing_gemma3.py_docs.md)

### `LlavaProcessorTest`

Occurrences: 1

Context: ...ied from tests.models.llava.test_processing_llava.LlavaProcessorTest.test_get_num_vision_tokens     def test_get_num_v...

[View in documentation](test_processing_gemma3.py_docs.md)

### `ProcessorTesterMixin`

Occurrences: 2

Context: ..._available  from ...test_processing_common import ProcessorTesterMixin   if is_vision_available():     from transformers...

[View in documentation](test_processing_gemma3.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...emma3ProcessorTest(ProcessorTesterMixin, unittest.TestCase):     processor_class = Gemma3Processor      @cla...

[View in documentation](test_processing_gemma3.py_docs.md)

### `ValueError`

Occurrences: 3

Context: ...e should be `None`         with self.assertRaises(ValueError):             _ = processor(text=text_no_image, i...

[View in documentation](test_processing_gemma3.py_docs.md)

### `add_generation_prompt`

Occurrences: 1

Context: ...  {{ '<end_of_turn>\n' }}\n{%- endfor -%}\n{%- if add_generation_prompt -%}\n    {{'<start_of_turn>model\n'}}\n{%- endif ...

[View in documentation](test_processing_gemma3.py_docs.md)

### `batch_size`

Occurrences: 4

Context: ...y nested batch     def prepare_image_inputs(self, batch_size: int | None = None):         """This function pre...

[View in documentation](test_processing_gemma3.py_docs.md)

### `boi_token`

Occurrences: 5

Context: ..."image_token": "<image_soft_token>",             "boi_token": "<start_of_image>",             "eoi_token": "<...

[View in documentation](test_processing_gemma3.py_docs.md)

### `bos_token`

Occurrences: 1

Context: ...        return {             "chat_template": "{{ bos_token }}\n{%- if messages[0]['role'] == 'system' -%}\n ...

[View in documentation](test_processing_gemma3.py_docs.md)

### `chat_template`

Occurrences: 1

Context: ...e_processor_dict():         return {             "chat_template": "{{ bos_token }}\n{%- if messages[0]['role'] ==...

[View in documentation](test_processing_gemma3.py_docs.md)

### `do_pan_and_scan`

Occurrences: 2

Context: ...   gemma3_image_processor_kwargs = {             "do_pan_and_scan": True,             "pan_and_scan_min_crop_size":...

[View in documentation](test_processing_gemma3.py_docs.md)

### `end_of_image`

Occurrences: 1

Context: ...": "<start_of_image>",             "eoi_token": "<end_of_image>",         }         tokenizer = GemmaTokenizer(S...

[View in documentation](test_processing_gemma3.py_docs.md)

### `end_of_turn`

Occurrences: 1

Context: ...d content type\") }}\n    {%- endif -%}\n    {{ '<end_of_turn>\n' }}\n{%- endfor -%}\n{%- if add_generation_pro...

[View in documentation](test_processing_gemma3.py_docs.md)

### `eoi_token`

Occurrences: 1

Context: ...    "boi_token": "<start_of_image>",             "eoi_token": "<end_of_image>",         }         tokenizer =...

[View in documentation](test_processing_gemma3.py_docs.md)

### `extra_special_tokens`

Occurrences: 3

Context: ...*gemma3_image_processor_kwargs         )          extra_special_tokens = {             "image_token": "<image_soft_token...

[View in documentation](test_processing_gemma3.py_docs.md)

### `first_user_prefix`

Occurrences: 3

Context: ... messages[0]['role'] == 'system' -%}\n    {%- set first_user_prefix = messages[0]['content'][0]['text'] + '\n\n' -%}\...

[View in documentation](test_processing_gemma3.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ... }         image_processor = Gemma3ImageProcessor.from_pretrained(             "google/siglip-so400m-patch14-384", ...

[View in documentation](test_processing_gemma3.py_docs.md)

### `get_component`

Occurrences: 2

Context: ...mage_tokens(self):         image_processor = self.get_component("image_processor")         tokenizer = self.get_c...

[View in documentation](test_processing_gemma3.py_docs.md)

### `get_processor`

Occurrences: 2

Context: ...sed internally in vLLM"          processor = self.get_processor()          output = processor._get_num_multimodal...

[View in documentation](test_processing_gemma3.py_docs.md)

### `get_tests_dir`

Occurrences: 2

Context: ...aTokenizer from transformers.testing_utils import get_tests_dir, require_vision from transformers.utils import is...

[View in documentation](test_processing_gemma3.py_docs.md)

### `ignore_errors`

Occurrences: 1

Context: ...Class(cls):         shutil.rmtree(cls.tmpdirname, ignore_errors=True)      # TODO: raushan or arthur: add the rea...

[View in documentation](test_processing_gemma3.py_docs.md)

### `image_input`

Occurrences: 5

Context: ...f.prepare_text_inputs(modalities="image")         image_input = self.prepare_image_inputs()         inputs = pr...

[View in documentation](test_processing_gemma3.py_docs.md)

### `image_processor`

Occurrences: 7

Context: ...an_min_ratio_to_activate": 1.2,         }         image_processor = Gemma3ImageProcessor.from_pretrained(          ...

[View in documentation](test_processing_gemma3.py_docs.md)

### `image_seq_length`

Occurrences: 2

Context: ...of_turn>model\n'}}\n{%- endif -%}\n",            "image_seq_length": 3,         }  # fmt: skip      # Override as Ge...

[View in documentation](test_processing_gemma3.py_docs.md)

### `image_sizes`

Occurrences: 1

Context: ...    output = processor._get_num_multimodal_tokens(image_sizes=[(100, 100), (300, 100), (500, 30)])         self...

[View in documentation](test_processing_gemma3.py_docs.md)

### `image_soft_token`

Occurrences: 1

Context: ...a_special_tokens = {             "image_token": "<image_soft_token>",             "boi_token": "<start_of_image>",  ...

[View in documentation](test_processing_gemma3.py_docs.md)

### `image_token`

Occurrences: 2

Context: ... )          extra_special_tokens = {             "image_token": "<image_soft_token>",             "boi_token": ...

[View in documentation](test_processing_gemma3.py_docs.md)

### `images_input_name`

Occurrences: 3

Context: ...ertListEqual(             out_batch_oneimage[self.images_input_name].tolist(), out_multiimages[self.images_input_name...

[View in documentation](test_processing_gemma3.py_docs.md)

### `input_str`

Occurrences: 5

Context: ...rocessor_components, **processor_kwargs)          input_str = self.prepare_text_inputs(modalities="image")   ...

[View in documentation](test_processing_gemma3.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...ir, require_vision from transformers.utils import is_vision_available  from ...test_processing_common import ProcessorT...

[View in documentation](test_processing_gemma3.py_docs.md)

### `keep_accents`

Occurrences: 1

Context: ...         tokenizer = GemmaTokenizer(SAMPLE_VOCAB, keep_accents=True, extra_special_tokens=extra_special_tokens) ...

[View in documentation](test_processing_gemma3.py_docs.md)

### `loop_messages`

Occurrences: 3

Context: ...]['content'][0]['text'] + '\n\n' -%}\n    {%- set loop_messages = messages[1:] -%}\n{%- else -%}\n    {%- set fir...

[View in documentation](test_processing_gemma3.py_docs.md)

### `max_length`

Occurrences: 1

Context: ...ue,                 padding=True,                 max_length=5,             ) ...

[View in documentation](test_processing_gemma3.py_docs.md)

### `num_image_patches`

Occurrences: 2

Context: ...num_image_tokens"]), 3)          self.assertTrue("num_image_patches" in output)         self.assertEqual(len(output["...

[View in documentation](test_processing_gemma3.py_docs.md)

### `num_image_tokens`

Occurrences: 2

Context: ... (300, 100), (500, 30)])         self.assertTrue("num_image_tokens" in output)         self.assertEqual(len(output["...

[View in documentation](test_processing_gemma3.py_docs.md)

### `out_batch_oneimage`

Occurrences: 2

Context: ...ages=[image, image], return_tensors="np")         out_batch_oneimage = processor(             text=[text_single_image,...

[View in documentation](test_processing_gemma3.py_docs.md)

### `out_multiimages`

Occurrences: 2

Context: ... to which text by nesting the images list         out_multiimages = processor(text=text_multi_images, images=[image...

[View in documentation](test_processing_gemma3.py_docs.md)

### `pan_and_scan_max_num_crops`

Occurrences: 1

Context: ...  "pan_and_scan_min_crop_size": 256,             "pan_and_scan_max_num_crops": 4,             "pan_and_scan_min_ratio_to_activ...

[View in documentation](test_processing_gemma3.py_docs.md)

### `pan_and_scan_min_crop_size`

Occurrences: 2

Context: ...            "do_pan_and_scan": True,             "pan_and_scan_min_crop_size": 256,             "pan_and_scan_max_num_crops": ...

[View in documentation](test_processing_gemma3.py_docs.md)

### `pan_and_scan_min_ratio_to_activate`

Occurrences: 1

Context: ...    "pan_and_scan_max_num_crops": 4,             "pan_and_scan_min_ratio_to_activate": 1.2,         }         image_processor = Gemma3...

[View in documentation](test_processing_gemma3.py_docs.md)

### `prepare_components`

Occurrences: 1

Context: ...d_scan(self):         processor_components = self.prepare_components()         processor_kwargs = self.prepare_process...

[View in documentation](test_processing_gemma3.py_docs.md)

### `prepare_image_inputs`

Occurrences: 5

Context: ...s images to be an explicitly nested batch     def prepare_image_inputs(self, batch_size: int | None = None):         """...

[View in documentation](test_processing_gemma3.py_docs.md)

### `prepare_processor_dict`

Occurrences: 3

Context: ...ra_special_tokens)         processor_kwargs = cls.prepare_processor_dict()         processor = Gemma3Processor(image_proce...

[View in documentation](test_processing_gemma3.py_docs.md)

### `prepare_text_inputs`

Occurrences: 2

Context: ...ts, **processor_kwargs)          input_str = self.prepare_text_inputs(modalities="image")         image_input = self.pr...

[View in documentation](test_processing_gemma3.py_docs.md)

### `processor_class`

Occurrences: 3

Context: ...est(ProcessorTesterMixin, unittest.TestCase):     processor_class = Gemma3Processor      @classmethod     def setUp...

[View in documentation](test_processing_gemma3.py_docs.md)

### `processor_components`

Occurrences: 2

Context: ...      )      def test_pan_and_scan(self):         processor_components = self.prepare_components()         processor_kwa...

[View in documentation](test_processing_gemma3.py_docs.md)

### `processor_kwargs`

Occurrences: 4

Context: ...xtra_special_tokens=extra_special_tokens)         processor_kwargs = cls.prepare_processor_dict()         processor ...

[View in documentation](test_processing_gemma3.py_docs.md)

### `raise_exception`

Occurrences: 2

Context: ...'user') != (loop.index0 % 2 == 0) -%}\n        {{ raise_exception(\"Conversation roles must alternate user/assistan...

[View in documentation](test_processing_gemma3.py_docs.md)

### `require_vision`

Occurrences: 2

Context: ... transformers.testing_utils import get_tests_dir, require_vision from transformers.utils import is_vision_availabl...

[View in documentation](test_processing_gemma3.py_docs.md)

### `return_tensors`

Occurrences: 7

Context: ...  _ = processor(text=text_no_image, images=image, return_tensors="np")          # We can't be sure what is users i...

[View in documentation](test_processing_gemma3.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ...=tokenizer, **processor_kwargs)         processor.save_pretrained(cls.tmpdirname)         cls.image_token = process...

[View in documentation](test_processing_gemma3.py_docs.md)

### `setUpClass`

Occurrences: 1

Context: ...class = Gemma3Processor      @classmethod     def setUpClass(cls):         cls.tmpdirname = tempfile.mkdtemp()...

[View in documentation](test_processing_gemma3.py_docs.md)

### `shutil`

Occurrences: 2

Context: ...ions and # limitations under the License.  import shutil import tempfile import unittest  from transformer...

[View in documentation](test_processing_gemma3.py_docs.md)

### `start_of_image`

Occurrences: 2

Context: ... "<image_soft_token>",             "boi_token": "<start_of_image>",             "eoi_token": "<end_of_image>",    ...

[View in documentation](test_processing_gemma3.py_docs.md)

### `start_of_turn`

Occurrences: 2

Context: ... message['role'] -%}\n    {%- endif -%}\n    {{ '<start_of_turn>' + role + '\n' + (first_user_prefix if loop.firs...

[View in documentation](test_processing_gemma3.py_docs.md)

### `tearDownClass`

Occurrences: 1

Context: ...um_image_patches"]), 3)      @classmethod     def tearDownClass(cls):         shutil.rmtree(cls.tmpdirname, ignor...

[View in documentation](test_processing_gemma3.py_docs.md)

### `tempfile`

Occurrences: 2

Context: ...itations under the License.  import shutil import tempfile import unittest  from transformers import Gemma3P...

[View in documentation](test_processing_gemma3.py_docs.md)

### `test_get_num_vision_tokens`

Occurrences: 2

Context: ...ls.llava.test_processing_llava.LlavaProcessorTest.test_get_num_vision_tokens     def test_get_num_vision_tokens(self):        ...

[View in documentation](test_processing_gemma3.py_docs.md)

### `test_pan_and_scan`

Occurrences: 1

Context: ...lf.images_input_name].tolist()         )      def test_pan_and_scan(self):         processor_components = self.prepar...

[View in documentation](test_processing_gemma3.py_docs.md)

### `test_processing_common`

Occurrences: 1

Context: ...formers.utils import is_vision_available  from ...test_processing_common import ProcessorTesterMixin   if is_vision_availa...

[View in documentation](test_processing_gemma3.py_docs.md)

### `test_processing_llava`

Occurrences: 1

Context: ...r.boi_token      # Copied from tests.models.llava.test_processing_llava.LlavaProcessorTest.test_get_num_vision_tokens    ...

[View in documentation](test_processing_gemma3.py_docs.md)

### `test_sentencepiece`

Occurrences: 1

Context: ...Processor  SAMPLE_VOCAB = get_tests_dir("fixtures/test_sentencepiece.model")   @require_vision class Gemma3ProcessorTe...

[View in documentation](test_processing_gemma3.py_docs.md)

### `test_special_mm_token_truncation`

Occurrences: 1

Context: ...en(inputs[self.text_input_name][0]), 67)      def test_special_mm_token_truncation(self):         """Tests that special vision token...

[View in documentation](test_processing_gemma3.py_docs.md)

### `test_text_with_image_tokens`

Occurrences: 1

Context: ...r image in images]         return images      def test_text_with_image_tokens(self):         image_processor = self.get_compone...

[View in documentation](test_processing_gemma3.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...Gemma3Processor, GemmaTokenizer from transformers.testing_utils import get_tests_dir, require_vision from transfo...

[View in documentation](test_processing_gemma3.py_docs.md)

### `tests.models.llava.test_processing_llava.LlavaProcessorTest.test_get_num_vision_tokens`

Occurrences: 1

Context: ...ge_token = processor.boi_token      # Copied from tests.models.llava.test_processing_llava.LlavaProcessorTest.test_get_num_vision_tokens     def test_get_num_vision_tokens(self):        ...

[View in documentation](test_processing_gemma3.py_docs.md)

### `text_input_name`

Occurrences: 1

Context: ...me]), 5)         self.assertEqual(len(inputs[self.text_input_name][0]), 67)      def test_special_mm_token_truncati...

[View in documentation](test_processing_gemma3.py_docs.md)

### `text_multi_images`

Occurrences: 2

Context: ...kenizer, image_processor=image_processor)         text_multi_images = f"{processor.boi_token}{processor.boi_token}Dum...

[View in documentation](test_processing_gemma3.py_docs.md)

### `text_no_image`

Occurrences: 2

Context: ...age = f"{processor.boi_token}Dummy text!"         text_no_image = "Dummy text!"          image = self.prepare_ima...

[View in documentation](test_processing_gemma3.py_docs.md)

### `text_single_image`

Occurrences: 5

Context: ...i_token}{processor.boi_token}Dummy text!"         text_single_image = f"{processor.boi_token}Dummy text!"         tex...

[View in documentation](test_processing_gemma3.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...port shutil import tempfile import unittest  from transformers import Gemma3Processor, GemmaTokenizer from trans...

[View in documentation](test_processing_gemma3.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...rmers import Gemma3Processor, GemmaTokenizer from transformers.testing_utils import get_tests_dir, require_vision from transfo...

[View in documentation](test_processing_gemma3.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...g_utils import get_tests_dir, require_vision from transformers.utils import is_vision_available  from ...test_processi...

[View in documentation](test_processing_gemma3.py_docs.md)

### `unittest`

Occurrences: 2

Context: ...he License.  import shutil import tempfile import unittest  from transformers import Gemma3Processor, GemmaT...

[View in documentation](test_processing_gemma3.py_docs.md)

