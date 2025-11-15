# Keywords: test_processing_idefics2.py

**File**: `tests/models/idefics2/test_processing_idefics2.py`
**Keywords extracted**: 64

---

## Keyword Index

### `AutoProcessor`

Occurrences: 4

Context: ...ailable():     from transformers import (         AutoProcessor,         Idefics2Processor,     )   @require_torc...

[View in documentation](test_processing_idefics2.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 HuggingFace Inc. # # Licensed under the Apache License, Versi...

[View in documentation](test_processing_idefics2.py_docs.md)

### `Idefics2Processor`

Occurrences: 4

Context: ...empfile import unittest  from transformers import Idefics2Processor from transformers.image_utils import load_image f...

[View in documentation](test_processing_idefics2.py_docs.md)

### `Idefics2ProcessorTest`

Occurrences: 1

Context: ...sor,     )   @require_torch @require_vision class Idefics2ProcessorTest(ProcessorTesterMixin, unittest.TestCase):     pro...

[View in documentation](test_processing_idefics2.py_docs.md)

### `ProcessorTesterMixin`

Occurrences: 2

Context: ..._available  from ...test_processing_common import ProcessorTesterMixin, url_to_local_path   if is_vision_available():   ...

[View in documentation](test_processing_idefics2.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...fics2ProcessorTest(ProcessorTesterMixin, unittest.TestCase):     processor_class = Idefics2Processor      @c...

[View in documentation](test_processing_idefics2.py_docs.md)

### `ValueError`

Occurrences: 8

Context: ...1], [self.image2]]         with self.assertRaises(ValueError):             processor(text=text, images=images,...

[View in documentation](test_processing_idefics2.py_docs.md)

### `add_generation_prompt`

Occurrences: 1

Context: ...endered = processor.apply_chat_template(messages, add_generation_prompt=True)          expected_rendered = (             ...

[View in documentation](test_processing_idefics2.py_docs.md)

### `add_special_tokens`

Occurrences: 8

Context: ...         tokenized_sentence = tokenizer(text_str, add_special_tokens=False)         expected_input_ids = [[self.bos_to...

[View in documentation](test_processing_idefics2.py_docs.md)

### `apply_chat_template`

Occurrences: 1

Context: ... are added correctly         rendered = processor.apply_chat_template(messages, add_generation_prompt=True)          ex...

[View in documentation](test_processing_idefics2.py_docs.md)

### `attention_mask`

Occurrences: 4

Context: ...ected_input_ids)         self.assertEqual(inputs["attention_mask"], [[1] * len(expected_input_ids[0])])         se...

[View in documentation](test_processing_idefics2.py_docs.md)

### `bos_token`

Occurrences: 3

Context: ...36805947.jpg"             )         )         cls.bos_token = processor.tokenizer.bos_token         cls.image...

[View in documentation](test_processing_idefics2.py_docs.md)

### `bos_token_id`

Occurrences: 8

Context: ...e_token = processor.fake_image_token          cls.bos_token_id = processor.tokenizer.convert_tokens_to_ids(cls.b...

[View in documentation](test_processing_idefics2.py_docs.md)

### `convert_tokens_to_ids`

Occurrences: 3

Context: ...n          cls.bos_token_id = processor.tokenizer.convert_tokens_to_ids(cls.bos_token)         cls.image_token_id = proce...

[View in documentation](test_processing_idefics2.py_docs.md)

### `do_image_splitting`

Occurrences: 4

Context: ...et_processor()          processor.image_processor.do_image_splitting = False          # Test that a single image is pr...

[View in documentation](test_processing_idefics2.py_docs.md)

### `end_of_utterance`

Occurrences: 3

Context: ...  "User: What do these images show?<image><image><end_of_utterance>\n"             "Assistant: The first image shows...

[View in documentation](test_processing_idefics2.py_docs.md)

### `expected_input_ids`

Occurrences: 10

Context: ...nizer(text_str, add_special_tokens=False)         expected_input_ids = [[self.bos_token_id] + [self.fake_image_token_i...

[View in documentation](test_processing_idefics2.py_docs.md)

### `expected_rendered`

Occurrences: 2

Context: ...te(messages, add_generation_prompt=True)          expected_rendered = (             "User: What do these images show?...

[View in documentation](test_processing_idefics2.py_docs.md)

### `fake_image_token`

Occurrences: 3

Context: ...s.image_token = processor.image_token         cls.fake_image_token = processor.fake_image_token          cls.bos_tok...

[View in documentation](test_processing_idefics2.py_docs.md)

### `fake_image_token_id`

Occurrences: 19

Context: ...onvert_tokens_to_ids(cls.image_token)         cls.fake_image_token_id = processor.tokenizer.convert_tokens_to_ids(cls.f...

[View in documentation](test_processing_idefics2.py_docs.md)

### `from_pretrained`

Occurrences: 4

Context: ....mkdtemp()          processor = Idefics2Processor.from_pretrained("HuggingFaceM4/idefics2-8b", image_seq_len=2)    ...

[View in documentation](test_processing_idefics2.py_docs.md)

### `get_image_processor`

Occurrences: 1

Context: ...ned(self.tmpdirname, **kwargs).tokenizer      def get_image_processor(self, **kwargs):         return AutoProcessor.fro...

[View in documentation](test_processing_idefics2.py_docs.md)

### `get_processor`

Occurrences: 7

Context: ...lf.tmpdirname, **kwargs).image_processor      def get_processor(self, **kwargs):         return AutoProcessor.fro...

[View in documentation](test_processing_idefics2.py_docs.md)

### `get_tokenizer`

Occurrences: 4

Context: ....image_seq_len = processor.image_seq_len      def get_tokenizer(self, **kwargs):         return AutoProcessor.fro...

[View in documentation](test_processing_idefics2.py_docs.md)

### `ignore_errors`

Occurrences: 1

Context: ...ge3.close()         shutil.rmtree(cls.tmpdirname, ignore_errors=True)      def test_process_interleaved_images_pr...

[View in documentation](test_processing_idefics2.py_docs.md)

### `image_processor`

Occurrences: 5

Context: ...cessor.from_pretrained(self.tmpdirname, **kwargs).image_processor      def get_processor(self, **kwargs):         r...

[View in documentation](test_processing_idefics2.py_docs.md)

### `image_seq_len`

Occurrences: 14

Context: ...ssor.from_pretrained("HuggingFaceM4/idefics2-8b", image_seq_len=2)          processor.save_pretrained(cls.tmpdirn...

[View in documentation](test_processing_idefics2.py_docs.md)

### `image_str`

Occurrences: 18

Context: ... Test a single sample with image and text         image_str = "<image>"         text_str = "In this image, we...

[View in documentation](test_processing_idefics2.py_docs.md)

### `image_token`

Occurrences: 3

Context: ...token = processor.tokenizer.bos_token         cls.image_token = processor.image_token         cls.fake_image_to...

[View in documentation](test_processing_idefics2.py_docs.md)

### `image_token_id`

Occurrences: 11

Context: ....convert_tokens_to_ids(cls.bos_token)         cls.image_token_id = processor.tokenizer.convert_tokens_to_ids(cls.i...

[View in documentation](test_processing_idefics2.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...ormers import Idefics2Processor from transformers.image_utils import load_image from transformers.testing_utils...

[View in documentation](test_processing_idefics2.py_docs.md)

### `input_ids`

Occurrences: 14

Context: ... [self.fake_image_token_id] + tokenized_sentence["input_ids"]]         self.assertEqual(inputs["input_ids"], ...

[View in documentation](test_processing_idefics2.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...ch, require_vision from transformers.utils import is_vision_available  from ...test_processing_common import ProcessorT...

[View in documentation](test_processing_idefics2.py_docs.md)

### `load_image`

Occurrences: 4

Context: ...cs2Processor from transformers.image_utils import load_image from transformers.testing_utils import require_to...

[View in documentation](test_processing_idefics2.py_docs.md)

### `n_image_repeat`

Occurrences: 3

Context: ...see"         text = text_str + image_str          n_image_repeat = 5 if processor.image_processor.do_image_splitti...

[View in documentation](test_processing_idefics2.py_docs.md)

### `pad_len`

Occurrences: 6

Context: ...the first input to match the second input         pad_len = len(expected_input_ids_2) - len(expected_input_...

[View in documentation](test_processing_idefics2.py_docs.md)

### `pixel_attention_mask`

Occurrences: 7

Context: ...1, 3, 653, 980))         self.assertEqual(inputs["pixel_attention_mask"].shape, (1, 1, 653, 980))         # fmt: on     ...

[View in documentation](test_processing_idefics2.py_docs.md)

### `pixel_values`

Occurrences: 7

Context: ...ges=self.image1)         self.assertEqual(inputs["pixel_values"].shape, (1, 1, 3, 653, 980))         self.assert...

[View in documentation](test_processing_idefics2.py_docs.md)

### `prepare_processor_dict`

Occurrences: 1

Context: ....tmpdirname, **kwargs)      @staticmethod     def prepare_processor_dict():         return {"image_seq_len": 2}      @clas...

[View in documentation](test_processing_idefics2.py_docs.md)

### `processor_class`

Occurrences: 1

Context: ...est(ProcessorTesterMixin, unittest.TestCase):     processor_class = Idefics2Processor      @classmethod     def set...

[View in documentation](test_processing_idefics2.py_docs.md)

### `require_torch`

Occurrences: 2

Context: ...load_image from transformers.testing_utils import require_torch, require_vision from transformers.utils import is...

[View in documentation](test_processing_idefics2.py_docs.md)

### `require_vision`

Occurrences: 2

Context: ... transformers.testing_utils import require_torch, require_vision from transformers.utils import is_vision_availabl...

[View in documentation](test_processing_idefics2.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ...idefics2-8b", image_seq_len=2)          processor.save_pretrained(cls.tmpdirname)          cls.image1 = load_image(...

[View in documentation](test_processing_idefics2.py_docs.md)

### `setUpClass`

Occurrences: 1

Context: ...ass = Idefics2Processor      @classmethod     def setUpClass(cls):         cls.tmpdirname = tempfile.mkdtemp()...

[View in documentation](test_processing_idefics2.py_docs.md)

### `shutil`

Occurrences: 2

Context: ...ions and # limitations under the License.  import shutil import tempfile import unittest  from transformer...

[View in documentation](test_processing_idefics2.py_docs.md)

### `tearDownClass`

Occurrences: 1

Context: ...rn {"image_seq_len": 2}      @classmethod     def tearDownClass(cls):         cls.image1.close()         cls.imag...

[View in documentation](test_processing_idefics2.py_docs.md)

### `tempfile`

Occurrences: 2

Context: ...itations under the License.  import shutil import tempfile import unittest  from transformers import Idefics...

[View in documentation](test_processing_idefics2.py_docs.md)

### `test_add_special_tokens_processor`

Occurrences: 1

Context: ...pe, (2, 10, 767, 980))         # fmt: on      def test_add_special_tokens_processor(self):         processor = self.get_processor()  ...

[View in documentation](test_processing_idefics2.py_docs.md)

### `test_apply_chat_template`

Occurrences: 1

Context: ...(text=text, images=images, padding=True)      def test_apply_chat_template(self):         # Message contains content which a...

[View in documentation](test_processing_idefics2.py_docs.md)

### `test_non_nested_images_with_batched_text`

Occurrences: 1

Context: ...], expected_input_ids)         # fmt: on      def test_non_nested_images_with_batched_text(self):         processor = self.get_processor()  ...

[View in documentation](test_processing_idefics2.py_docs.md)

### `test_process_interleaved_images_prompts_image_error`

Occurrences: 1

Context: ...ttention_mask"].shape, (2, 2, 767, 980))      def test_process_interleaved_images_prompts_image_error(self):         processor = self.get_processor()  ...

[View in documentation](test_processing_idefics2.py_docs.md)

### `test_process_interleaved_images_prompts_image_splitting`

Occurrences: 1

Context: ...ape, (2, 2, 767, 980))         # fmt: on      def test_process_interleaved_images_prompts_image_splitting(self):         processor = self.get_processor()  ...

[View in documentation](test_processing_idefics2.py_docs.md)

### `test_process_interleaved_images_prompts_no_image_splitting`

Occurrences: 1

Context: ...tree(cls.tmpdirname, ignore_errors=True)      def test_process_interleaved_images_prompts_no_image_splitting(self):         tokenizer = self.get_tokenizer()  ...

[View in documentation](test_processing_idefics2.py_docs.md)

### `test_processing_common`

Occurrences: 1

Context: ...formers.utils import is_vision_available  from ...test_processing_common import ProcessorTesterMixin, url_to_local_path   ...

[View in documentation](test_processing_idefics2.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...s.image_utils import load_image from transformers.testing_utils import require_torch, require_vision from transfo...

[View in documentation](test_processing_idefics2.py_docs.md)

### `text_str`

Occurrences: 9

Context: ...ge and text         image_str = "<image>"         text_str = "In this image, we see"         text = image_st...

[View in documentation](test_processing_idefics2.py_docs.md)

### `tokenized_sentence`

Occurrences: 7

Context: ..., images=self.image1)          # fmt: off         tokenized_sentence = tokenizer(text_str, add_special_tokens=False)  ...

[View in documentation](test_processing_idefics2.py_docs.md)

### `transformers`

Occurrences: 5

Context: ...port shutil import tempfile import unittest  from transformers import Idefics2Processor from transformers.image_...

[View in documentation](test_processing_idefics2.py_docs.md)

### `transformers.image_utils`

Occurrences: 1

Context: ...  from transformers import Idefics2Processor from transformers.image_utils import load_image from transformers.testing_utils...

[View in documentation](test_processing_idefics2.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...m transformers.image_utils import load_image from transformers.testing_utils import require_torch, require_vision from transfo...

[View in documentation](test_processing_idefics2.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...g_utils import require_torch, require_vision from transformers.utils import is_vision_available  from ...test_processi...

[View in documentation](test_processing_idefics2.py_docs.md)

### `unittest`

Occurrences: 2

Context: ...he License.  import shutil import tempfile import unittest  from transformers import Idefics2Processor from ...

[View in documentation](test_processing_idefics2.py_docs.md)

### `url_to_local_path`

Occurrences: 4

Context: ...st_processing_common import ProcessorTesterMixin, url_to_local_path   if is_vision_available():     from transformers...

[View in documentation](test_processing_idefics2.py_docs.md)

