# Keywords: test_processing_idefics3.py

**File**: `tests/models/idefics3/test_processing_idefics3.py`
**Keywords extracted**: 86

---

## Keyword Index

### `AutoProcessor`

Occurrences: 4

Context: ...m transformers.models.auto.processing_auto import AutoProcessor from transformers.testing_utils import require_to...

[View in documentation](test_processing_idefics3.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 HuggingFace Inc. # # Licensed under the Apache License, Versi...

[View in documentation](test_processing_idefics3.py_docs.md)

### `Idefics3Processor`

Occurrences: 3

Context: ...est  import numpy as np  from transformers import Idefics3Processor from transformers.image_utils import load_image f...

[View in documentation](test_processing_idefics3.py_docs.md)

### `Idefics3ProcessorTest`

Occurrences: 1

Context: ...local_path   @require_torch @require_vision class Idefics3ProcessorTest(ProcessorTesterMixin, unittest.TestCase):     pro...

[View in documentation](test_processing_idefics3.py_docs.md)

### `LlavaProcessorTest`

Occurrences: 1

Context: ...ied from tests.models.llava.test_processing_llava.LlavaProcessorTest.test_get_num_vision_tokens     def test_get_num_v...

[View in documentation](test_processing_idefics3.py_docs.md)

### `ProcessorTesterMixin`

Occurrences: 2

Context: ...ire_vision  from ...test_processing_common import ProcessorTesterMixin, url_to_local_path   @require_torch @require_visi...

[View in documentation](test_processing_idefics3.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...fics3ProcessorTest(ProcessorTesterMixin, unittest.TestCase):     processor_class = Idefics3Processor      @c...

[View in documentation](test_processing_idefics3.py_docs.md)

### `ValueError`

Occurrences: 12

Context: ...1], [self.image2]]         with self.assertRaises(ValueError):             processor(text=text, images=images,...

[View in documentation](test_processing_idefics3.py_docs.md)

### `add_generation_prompt`

Occurrences: 1

Context: ...endered = processor.apply_chat_template(messages, add_generation_prompt=True)          expected_rendered = (             ...

[View in documentation](test_processing_idefics3.py_docs.md)

### `add_special_tokens`

Occurrences: 15

Context: ...ns_id = processor.tokenizer(cls.global_img_token, add_special_tokens=False)["input_ids"]         cls.padding_token_id ...

[View in documentation](test_processing_idefics3.py_docs.md)

### `apply_chat_template`

Occurrences: 1

Context: ... are added correctly         rendered = processor.apply_chat_template(messages, add_generation_prompt=True)          ex...

[View in documentation](test_processing_idefics3.py_docs.md)

### `attention_mask`

Occurrences: 7

Context: ...ected_input_ids)         self.assertEqual(inputs["attention_mask"], [[1] * len(expected_input_ids[0])])         se...

[View in documentation](test_processing_idefics3.py_docs.md)

### `batch_inputs`

Occurrences: 5

Context: ... ["First text.", "Second piece of text."]         batch_inputs = processor(text=texts, padding=True)          to...

[View in documentation](test_processing_idefics3.py_docs.md)

### `begin_of_text`

Occurrences: 1

Context: ...ue)          expected_rendered = (             "<|begin_of_text|>User: What do these images show?<image><image><e...

[View in documentation](test_processing_idefics3.py_docs.md)

### `bos_token`

Occurrences: 3

Context: ...36805947.jpg"             )         )         cls.bos_token = processor.tokenizer.bos_token         cls.image...

[View in documentation](test_processing_idefics3.py_docs.md)

### `bos_token_id`

Occurrences: 11

Context: ...g_token = processor.global_image_tag          cls.bos_token_id = processor.tokenizer.convert_tokens_to_ids(cls.b...

[View in documentation](test_processing_idefics3.py_docs.md)

### `convert_tokens_to_ids`

Occurrences: 3

Context: ...g          cls.bos_token_id = processor.tokenizer.convert_tokens_to_ids(cls.bos_token)         cls.image_token_id = proce...

[View in documentation](test_processing_idefics3.py_docs.md)

### `do_image_splitting`

Occurrences: 3

Context: ...get_processor()         processor.image_processor.do_image_splitting = False          # Test that a single image is pr...

[View in documentation](test_processing_idefics3.py_docs.md)

### `end_of_utterance`

Occurrences: 3

Context: ...t|>User: What do these images show?<image><image><end_of_utterance>\n"             "Assistant: The first image shows...

[View in documentation](test_processing_idefics3.py_docs.md)

### `expected_input_ids`

Occurrences: 10

Context: ...nizer(text_str, add_special_tokens=False)         expected_input_ids = [[self.bos_token_id] + [self.fake_image_token_i...

[View in documentation](test_processing_idefics3.py_docs.md)

### `expected_rendered`

Occurrences: 2

Context: ...te(messages, add_generation_prompt=True)          expected_rendered = (             "<|begin_of_text|>User: What do t...

[View in documentation](test_processing_idefics3.py_docs.md)

### `fake_image_token`

Occurrences: 3

Context: ...s.image_token = processor.image_token         cls.fake_image_token = processor.fake_image_token         cls.global_i...

[View in documentation](test_processing_idefics3.py_docs.md)

### `fake_image_token_id`

Occurrences: 8

Context: ...onvert_tokens_to_ids(cls.image_token)         cls.fake_image_token_id = processor.tokenizer.convert_tokens_to_ids(cls.f...

[View in documentation](test_processing_idefics3.py_docs.md)

### `from_pretrained`

Occurrences: 4

Context: ...e.mkdtemp()         processor = Idefics3Processor.from_pretrained("HuggingFaceM4/Idefics3-8B-Llama3", image_seq_len...

[View in documentation](test_processing_idefics3.py_docs.md)

### `get_image_processor`

Occurrences: 1

Context: ...ned(self.tmpdirname, **kwargs).tokenizer      def get_image_processor(self, **kwargs):         return AutoProcessor.fro...

[View in documentation](test_processing_idefics3.py_docs.md)

### `get_processor`

Occurrences: 10

Context: ...lf.tmpdirname, **kwargs).image_processor      def get_processor(self, **kwargs):         return AutoProcessor.fro...

[View in documentation](test_processing_idefics3.py_docs.md)

### `get_split_image_expected_tokens`

Occurrences: 6

Context: ...ual(len(output["num_image_patches"]), 3)      def get_split_image_expected_tokens(self, processor, image_rows, image_cols):        ...

[View in documentation](test_processing_idefics3.py_docs.md)

### `get_tokenizer`

Occurrences: 1

Context: ....image_seq_len = processor.image_seq_len      def get_tokenizer(self, **kwargs):         return AutoProcessor.fro...

[View in documentation](test_processing_idefics3.py_docs.md)

### `global_image_tag`

Occurrences: 1

Context: ...ge_token         cls.global_img_token = processor.global_image_tag          cls.bos_token_id = processor.tokenizer.c...

[View in documentation](test_processing_idefics3.py_docs.md)

### `global_img_token`

Occurrences: 2

Context: ...ge_token = processor.fake_image_token         cls.global_img_token = processor.global_image_tag          cls.bos_tok...

[View in documentation](test_processing_idefics3.py_docs.md)

### `global_img_tokens_id`

Occurrences: 4

Context: ...t_tokens_to_ids(cls.fake_image_token)         cls.global_img_tokens_id = processor.tokenizer(cls.global_img_token, add_s...

[View in documentation](test_processing_idefics3.py_docs.md)

### `ignore_errors`

Occurrences: 1

Context: ...ge3.close()         shutil.rmtree(cls.tmpdirname, ignore_errors=True)      def test_process_interleaved_images_pr...

[View in documentation](test_processing_idefics3.py_docs.md)

### `image_cols`

Occurrences: 2

Context: ...mage_expected_tokens(self, processor, image_rows, image_cols):         text_split_images = []         for n_h ...

[View in documentation](test_processing_idefics3.py_docs.md)

### `image_processor`

Occurrences: 4

Context: ...cessor.from_pretrained(self.tmpdirname, **kwargs).image_processor      def get_processor(self, **kwargs):         r...

[View in documentation](test_processing_idefics3.py_docs.md)

### `image_rows`

Occurrences: 2

Context: ... get_split_image_expected_tokens(self, processor, image_rows, image_cols):         text_split_images = []     ...

[View in documentation](test_processing_idefics3.py_docs.md)

### `image_seq_len`

Occurrences: 8

Context: ...om_pretrained("HuggingFaceM4/Idefics3-8B-Llama3", image_seq_len=2)         processor.save_pretrained(cls.tmpdirna...

[View in documentation](test_processing_idefics3.py_docs.md)

### `image_sizes`

Occurrences: 1

Context: ...    output = processor._get_num_multimodal_tokens(image_sizes=[(100, 100), (300, 100), (500, 30)])         self...

[View in documentation](test_processing_idefics3.py_docs.md)

### `image_str`

Occurrences: 18

Context: ... Test a single sample with image and text         image_str = "<image>"         text_str = "In this image, we...

[View in documentation](test_processing_idefics3.py_docs.md)

### `image_token`

Occurrences: 3

Context: ...token = processor.tokenizer.bos_token         cls.image_token = processor.image_token         cls.fake_image_to...

[View in documentation](test_processing_idefics3.py_docs.md)

### `image_token_id`

Occurrences: 5

Context: ....convert_tokens_to_ids(cls.bos_token)         cls.image_token_id = processor.tokenizer.convert_tokens_to_ids(cls.i...

[View in documentation](test_processing_idefics3.py_docs.md)

### `image_tokens`

Occurrences: 3

Context: ...zer(text_str_2, add_special_tokens=False)         image_tokens = [self.fake_image_token_id] + self.global_img_to...

[View in documentation](test_processing_idefics3.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...ormers import Idefics3Processor from transformers.image_utils import load_image from transformers.models.auto.p...

[View in documentation](test_processing_idefics3.py_docs.md)

### `input_ids`

Occurrences: 24

Context: ...(cls.global_img_token, add_special_tokens=False)["input_ids"]         cls.padding_token_id = processor.tokeni...

[View in documentation](test_processing_idefics3.py_docs.md)

### `load_image`

Occurrences: 4

Context: ...cs3Processor from transformers.image_utils import load_image from transformers.models.auto.processing_auto imp...

[View in documentation](test_processing_idefics3.py_docs.md)

### `num_image_patches`

Occurrences: 2

Context: ...num_image_tokens"]), 3)          self.assertTrue("num_image_patches" in output)         self.assertEqual(len(output["...

[View in documentation](test_processing_idefics3.py_docs.md)

### `num_image_tokens`

Occurrences: 2

Context: ... (300, 100), (500, 30)])         self.assertTrue("num_image_tokens" in output)         self.assertEqual(len(output["...

[View in documentation](test_processing_idefics3.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...rt shutil import tempfile import unittest  import numpy as np  from transformers import Idefics3Processor...

[View in documentation](test_processing_idefics3.py_docs.md)

### `pad_len`

Occurrences: 14

Context: ...the first input to match the second input         pad_len = len(expected_input_ids_2) - len(expected_input_...

[View in documentation](test_processing_idefics3.py_docs.md)

### `pad_token_id`

Occurrences: 1

Context: ...       cls.padding_token_id = processor.tokenizer.pad_token_id         cls.image_seq_len = processor.image_seq_l...

[View in documentation](test_processing_idefics3.py_docs.md)

### `padding_token_id`

Occurrences: 5

Context: ...dd_special_tokens=False)["input_ids"]         cls.padding_token_id = processor.tokenizer.pad_token_id         cls.im...

[View in documentation](test_processing_idefics3.py_docs.md)

### `pixel_attention_mask`

Occurrences: 8

Context: ..._size))         self.assertEqual(np.array(inputs["pixel_attention_mask"]).shape, (1, 1, *image1_expected_size))         ...

[View in documentation](test_processing_idefics3.py_docs.md)

### `pixel_values`

Occurrences: 8

Context: ...4, 364)         self.assertEqual(np.array(inputs["pixel_values"]).shape, (1, 1, 3, *image1_expected_size))      ...

[View in documentation](test_processing_idefics3.py_docs.md)

### `prepare_processor_dict`

Occurrences: 1

Context: ....tmpdirname, **kwargs)      @staticmethod     def prepare_processor_dict():         return {"image_seq_len": 2}      # Cop...

[View in documentation](test_processing_idefics3.py_docs.md)

### `processing_auto`

Occurrences: 1

Context: ...s import load_image from transformers.models.auto.processing_auto import AutoProcessor from transformers.testing_ut...

[View in documentation](test_processing_idefics3.py_docs.md)

### `processor_class`

Occurrences: 1

Context: ...est(ProcessorTesterMixin, unittest.TestCase):     processor_class = Idefics3Processor      @classmethod     def set...

[View in documentation](test_processing_idefics3.py_docs.md)

### `require_torch`

Occurrences: 4

Context: ...oProcessor from transformers.testing_utils import require_torch, require_vision  from ...test_processing_common i...

[View in documentation](test_processing_idefics3.py_docs.md)

### `require_vision`

Occurrences: 4

Context: ... transformers.testing_utils import require_torch, require_vision  from ...test_processing_common import ProcessorT...

[View in documentation](test_processing_idefics3.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ...s3-8B-Llama3", image_seq_len=2)         processor.save_pretrained(cls.tmpdirname)         cls.image1 = load_image( ...

[View in documentation](test_processing_idefics3.py_docs.md)

### `setUpClass`

Occurrences: 1

Context: ...ass = Idefics3Processor      @classmethod     def setUpClass(cls):         cls.tmpdirname = tempfile.mkdtemp()...

[View in documentation](test_processing_idefics3.py_docs.md)

### `shutil`

Occurrences: 2

Context: ...ions and # limitations under the License.  import shutil import tempfile import unittest  import numpy as ...

[View in documentation](test_processing_idefics3.py_docs.md)

### `tearDownClass`

Occurrences: 1

Context: ...eturn text_split_images      @classmethod     def tearDownClass(cls):         cls.image1.close()         cls.imag...

[View in documentation](test_processing_idefics3.py_docs.md)

### `tempfile`

Occurrences: 2

Context: ...itations under the License.  import shutil import tempfile import unittest  import numpy as np  from transfo...

[View in documentation](test_processing_idefics3.py_docs.md)

### `test_add_special_tokens_processor`

Occurrences: 1

Context: ...pe, (2, 30, 364, 364))         # fmt: on      def test_add_special_tokens_processor(self):         processor = self.get_processor()  ...

[View in documentation](test_processing_idefics3.py_docs.md)

### `test_apply_chat_template`

Occurrences: 1

Context: ...(text=text, images=images, padding=True)      def test_apply_chat_template(self):         # Message contains content which a...

[View in documentation](test_processing_idefics3.py_docs.md)

### `test_get_num_vision_tokens`

Occurrences: 2

Context: ...ls.llava.test_processing_llava.LlavaProcessorTest.test_get_num_vision_tokens     def test_get_num_vision_tokens(self):        ...

[View in documentation](test_processing_idefics3.py_docs.md)

### `test_missing_images_error`

Occurrences: 1

Context: ...)      @require_torch     @require_vision     def test_missing_images_error(self):         """Test that appropriate error is ...

[View in documentation](test_processing_idefics3.py_docs.md)

### `test_non_nested_images_with_batched_text`

Occurrences: 1

Context: ...], expected_input_ids)         # fmt: on      def test_non_nested_images_with_batched_text(self):         processor = self.get_processor()  ...

[View in documentation](test_processing_idefics3.py_docs.md)

### `test_process_interleaved_images_prompts_image_error`

Occurrences: 2

Context: ...s2.test_processing_idefics2.Idefics2ProcessorTest.test_process_interleaved_images_prompts_image_error     def test_process_interleaved_images_prompts_i...

[View in documentation](test_processing_idefics3.py_docs.md)

### `test_process_interleaved_images_prompts_image_splitting`

Occurrences: 1

Context: ...ape, (2, 2, 364, 364))         # fmt: on      def test_process_interleaved_images_prompts_image_splitting(self):         processor = self.get_processor()  ...

[View in documentation](test_processing_idefics3.py_docs.md)

### `test_process_interleaved_images_prompts_no_image_splitting`

Occurrences: 1

Context: ...tree(cls.tmpdirname, ignore_errors=True)      def test_process_interleaved_images_prompts_no_image_splitting(self):         processor = self.get_processor()  ...

[View in documentation](test_processing_idefics3.py_docs.md)

### `test_processing_common`

Occurrences: 1

Context: ...ils import require_torch, require_vision  from ...test_processing_common import ProcessorTesterMixin, url_to_local_path   ...

[View in documentation](test_processing_idefics3.py_docs.md)

### `test_processing_llava`

Occurrences: 1

Context: ...eq_len": 2}      # Copied from tests.models.llava.test_processing_llava.LlavaProcessorTest.test_get_num_vision_tokens    ...

[View in documentation](test_processing_idefics3.py_docs.md)

### `test_text_only_inference`

Occurrences: 1

Context: ...)      @require_torch     @require_vision     def test_text_only_inference(self):         """Test that the processor works c...

[View in documentation](test_processing_idefics3.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...ssing_auto import AutoProcessor from transformers.testing_utils import require_torch, require_vision  from ...tes...

[View in documentation](test_processing_idefics3.py_docs.md)

### `tests.models.idefics2.test_processing_idefics2.Idefics2ProcessorTest.test_process_interleaved_images_prompts_image_error`

Occurrences: 1

Context: ...sk"]).shape, (2, 2, 364, 364))      # Copied from tests.models.idefics2.test_processing_idefics2.Idefics2ProcessorTest.test_process_interleaved_images_prompts_image_error     def test_process_interleaved_images_prompts_i...

[View in documentation](test_processing_idefics3.py_docs.md)

### `tests.models.llava.test_processing_llava.LlavaProcessorTest.test_get_num_vision_tokens`

Occurrences: 1

Context: ...   return {"image_seq_len": 2}      # Copied from tests.models.llava.test_processing_llava.LlavaProcessorTest.test_get_num_vision_tokens     def test_get_num_vision_tokens(self):        ...

[View in documentation](test_processing_idefics3.py_docs.md)

### `text_split_images`

Occurrences: 8

Context: ...self, processor, image_rows, image_cols):         text_split_images = []         for n_h in range(image_rows):       ...

[View in documentation](test_processing_idefics3.py_docs.md)

### `text_str`

Occurrences: 9

Context: ...ge and text         image_str = "<image>"         text_str = "In this image, we see"         text = image_st...

[View in documentation](test_processing_idefics3.py_docs.md)

### `tokenized_sentence`

Occurrences: 9

Context: ..., images=self.image1)          # fmt: off         tokenized_sentence = processor.tokenizer(text_str, add_special_token...

[View in documentation](test_processing_idefics3.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...empfile import unittest  import numpy as np  from transformers import Idefics3Processor from transformers.image_...

[View in documentation](test_processing_idefics3.py_docs.md)

### `transformers.image_utils`

Occurrences: 1

Context: ...  from transformers import Idefics3Processor from transformers.image_utils import load_image from transformers.models.auto.p...

[View in documentation](test_processing_idefics3.py_docs.md)

### `transformers.models.auto.processing_auto`

Occurrences: 1

Context: ...m transformers.image_utils import load_image from transformers.models.auto.processing_auto import AutoProcessor from transformers.testing_ut...

[View in documentation](test_processing_idefics3.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...ls.auto.processing_auto import AutoProcessor from transformers.testing_utils import require_torch, require_vision  from ...tes...

[View in documentation](test_processing_idefics3.py_docs.md)

### `unittest`

Occurrences: 2

Context: ...he License.  import shutil import tempfile import unittest  import numpy as np  from transformers import Ide...

[View in documentation](test_processing_idefics3.py_docs.md)

### `url_to_local_path`

Occurrences: 4

Context: ...st_processing_common import ProcessorTesterMixin, url_to_local_path   @require_torch @require_vision class Idefics3Pr...

[View in documentation](test_processing_idefics3.py_docs.md)

