# Keywords: test_processing_aria.py

**File**: `tests/models/aria/test_processing_aria.py`
**Keywords extracted**: 98

---

## Keyword Index

### `AriaProcessor`

Occurrences: 3

Context: ...est  import numpy as np  from transformers import AriaProcessor from transformers.image_utils import load_image f...

[View in documentation](test_processing_aria.py_docs.md)

### `AriaProcessorTest`

Occurrences: 1

Context: ...local_path   @require_torch @require_vision class AriaProcessorTest(ProcessorTesterMixin, unittest.TestCase):     pro...

[View in documentation](test_processing_aria.py_docs.md)

### `AutoProcessor`

Occurrences: 4

Context: ...m transformers.models.auto.processing_auto import AutoProcessor from transformers.testing_utils import require_to...

[View in documentation](test_processing_aria.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 HuggingFace Inc. # # Licensed under the Apache License, Versi...

[View in documentation](test_processing_aria.py_docs.md)

### `LlavaProcessorTest`

Occurrences: 1

Context: ...ied from tests.models.llava.test_processing_llava.LlavaProcessorTest.test_get_num_vision_tokens     def test_get_num_v...

[View in documentation](test_processing_aria.py_docs.md)

### `ProcessorTesterMixin`

Occurrences: 2

Context: ...ire_vision  from ...test_processing_common import ProcessorTesterMixin, url_to_local_path   @require_torch @require_visi...

[View in documentation](test_processing_aria.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ... AriaProcessorTest(ProcessorTesterMixin, unittest.TestCase):     processor_class = AriaProcessor      @class...

[View in documentation](test_processing_aria.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...g=True,         )          with self.assertRaises(ValueError):             _ = processor(                 text...

[View in documentation](test_processing_aria.py_docs.md)

### `add_generation_prompt`

Occurrences: 7

Context: ... return {             "chat_template": "{% if not add_generation_prompt is defined %}{% set add_generation_prompt = false...

[View in documentation](test_processing_aria.py_docs.md)

### `add_special_tokens`

Occurrences: 4

Context: ...ns_id = processor.tokenizer(cls.global_img_token, add_special_tokens=False)["input_ids"]         cls.padding_token_id ...

[View in documentation](test_processing_aria.py_docs.md)

### `apply_chat_template`

Occurrences: 4

Context: ... are added correctly         rendered = processor.apply_chat_template(messages, add_generation_prompt=True)         pri...

[View in documentation](test_processing_aria.py_docs.md)

### `attention_mask`

Occurrences: 2

Context: ...ected_input_ids)         self.assertEqual(inputs["attention_mask"], [[1] * len(expected_input_ids[0])])         se...

[View in documentation](test_processing_aria.py_docs.md)

### `batch_size`

Occurrences: 2

Context: ...r()          input_str = self.prepare_text_inputs(batch_size=2, modalities="image")         image_input = self...

[View in documentation](test_processing_aria.py_docs.md)

### `bos_token`

Occurrences: 2

Context: ...36805947.jpg"             )         )         cls.bos_token = "<|im_start|>"         cls.eos_token = "<|im_en...

[View in documentation](test_processing_aria.py_docs.md)

### `bos_token_id`

Occurrences: 1

Context: ...    cls.global_img_token = "<|img|>"          cls.bos_token_id = processor.tokenizer.convert_tokens_to_ids(cls.b...

[View in documentation](test_processing_aria.py_docs.md)

### `chat_template`

Occurrences: 2

Context: ...e_processor_dict():         return {             "chat_template": "{% if not add_generation_prompt is defined %}{...

[View in documentation](test_processing_aria.py_docs.md)

### `convert_tokens_to_ids`

Occurrences: 4

Context: ..."          cls.bos_token_id = processor.tokenizer.convert_tokens_to_ids(cls.bos_token)         cls.eos_token_id = process...

[View in documentation](test_processing_aria.py_docs.md)

### `do_image_splitting`

Occurrences: 1

Context: ...get_processor()         processor.image_processor.do_image_splitting = False          image_str = "<|img|>"         te...

[View in documentation](test_processing_aria.py_docs.md)

### `eos_token`

Occurrences: 2

Context: ...       cls.bos_token = "<|im_start|>"         cls.eos_token = "<|im_end|>"          cls.image_token = process...

[View in documentation](test_processing_aria.py_docs.md)

### `eos_token_id`

Occurrences: 1

Context: ....convert_tokens_to_ids(cls.bos_token)         cls.eos_token_id = processor.tokenizer.convert_tokens_to_ids(cls.e...

[View in documentation](test_processing_aria.py_docs.md)

### `expected_attention_mask`

Occurrences: 2

Context: ...input_ids_2) - len(expected_input_ids_1)          expected_attention_mask = [[0] * pad_len + [1] * len(expected_input_ids_1...

[View in documentation](test_processing_aria.py_docs.md)

### `expected_input_ids`

Occurrences: 4

Context: ...izer(text_str, add_special_tokens=False)          expected_input_ids = [[self.image_token_id] * self.image_seq_len + t...

[View in documentation](test_processing_aria.py_docs.md)

### `expected_rendered`

Occurrences: 2

Context: ...ion_prompt=True)         print(rendered)          expected_rendered = """<|im_start|>user What do these images show?<...

[View in documentation](test_processing_aria.py_docs.md)

### `fake_image_token`

Occurrences: 2

Context: ...ken = processor.tokenizer.image_token         cls.fake_image_token = "o"         cls.global_img_token = "<|img|>"   ...

[View in documentation](test_processing_aria.py_docs.md)

### `fake_image_token_id`

Occurrences: 1

Context: ...onvert_tokens_to_ids(cls.image_token)         cls.fake_image_token_id = processor.tokenizer.convert_tokens_to_ids(cls.f...

[View in documentation](test_processing_aria.py_docs.md)

### `fim_prefix`

Occurrences: 3

Context: ...item['text'] }}{% elif item['type'] == 'image' %}<fim_prefix><|img|><fim_suffix>{% endif %}{% endfor %}{% endi...

[View in documentation](test_processing_aria.py_docs.md)

### `fim_suffix`

Occurrences: 3

Context: ...lif item['type'] == 'image' %}<fim_prefix><|img|><fim_suffix>{% endif %}{% endfor %}{% endif %}<|im_end|>\n{% ...

[View in documentation](test_processing_aria.py_docs.md)

### `formatted_prompt_tokenized`

Occurrences: 4

Context: ...              },             ]         ]          formatted_prompt_tokenized = processor.apply_chat_template(             mess...

[View in documentation](test_processing_aria.py_docs.md)

### `from_pretrained`

Occurrences: 4

Context: ...pfile.mkdtemp()         processor = AriaProcessor.from_pretrained("m-ric/Aria_hf_2", size_conversion={490: 2, 980: ...

[View in documentation](test_processing_aria.py_docs.md)

### `get_image_processor`

Occurrences: 1

Context: ...ned(self.tmpdirname, **kwargs).tokenizer      def get_image_processor(self, **kwargs):         return AutoProcessor.fro...

[View in documentation](test_processing_aria.py_docs.md)

### `get_processor`

Occurrences: 8

Context: ...lf.tmpdirname, **kwargs).image_processor      def get_processor(self, **kwargs):         return AutoProcessor.fro...

[View in documentation](test_processing_aria.py_docs.md)

### `get_tokenizer`

Occurrences: 1

Context: ...{490: 2, 980: 2},         }  # fmt: skip      def get_tokenizer(self, **kwargs):         return AutoProcessor.fro...

[View in documentation](test_processing_aria.py_docs.md)

### `global_img_token`

Occurrences: 2

Context: ...en         cls.fake_image_token = "o"         cls.global_img_token = "<|img|>"          cls.bos_token_id = processor...

[View in documentation](test_processing_aria.py_docs.md)

### `global_img_tokens_id`

Occurrences: 1

Context: ...t_tokens_to_ids(cls.fake_image_token)         cls.global_img_tokens_id = processor.tokenizer(cls.global_img_token, add_s...

[View in documentation](test_processing_aria.py_docs.md)

### `ignore_errors`

Occurrences: 1

Context: ...ge3.close()         shutil.rmtree(cls.tmpdirname, ignore_errors=True)      # Copied from tests.models.llava.test_...

[View in documentation](test_processing_aria.py_docs.md)

### `im_end`

Occurrences: 5

Context: ...token = "<|im_start|>"         cls.eos_token = "<|im_end|>"          cls.image_token = processor.tokenizer...

[View in documentation](test_processing_aria.py_docs.md)

### `im_start`

Occurrences: 7

Context: ...           )         )         cls.bos_token = "<|im_start|>"         cls.eos_token = "<|im_end|>"          ...

[View in documentation](test_processing_aria.py_docs.md)

### `image_input`

Occurrences: 3

Context: ..._inputs(batch_size=2, modalities="image")         image_input = self.prepare_image_inputs(batch_size=2)        ...

[View in documentation](test_processing_aria.py_docs.md)

### `image_processor`

Occurrences: 4

Context: ...cessor.from_pretrained(self.tmpdirname, **kwargs).image_processor      def get_processor(self, **kwargs):         r...

[View in documentation](test_processing_aria.py_docs.md)

### `image_seq_len`

Occurrences: 3

Context: ...id = processor.tokenizer.pad_token_id         cls.image_seq_len = 2      @staticmethod     def prepare_processor_...

[View in documentation](test_processing_aria.py_docs.md)

### `image_sizes`

Occurrences: 1

Context: ...    output = processor._get_num_multimodal_tokens(image_sizes=[(100, 100), (300, 100), (500, 30)])         self...

[View in documentation](test_processing_aria.py_docs.md)

### `image_str`

Occurrences: 10

Context: ... Test a single sample with image and text         image_str = "<|img|>"         text_str = "In this image, we...

[View in documentation](test_processing_aria.py_docs.md)

### `image_token`

Occurrences: 3

Context: ...        cls.eos_token = "<|im_end|>"          cls.image_token = processor.tokenizer.image_token         cls.fak...

[View in documentation](test_processing_aria.py_docs.md)

### `image_token_id`

Occurrences: 3

Context: ...convert_tokens_to_ids(cls.eos_token)          cls.image_token_id = processor.tokenizer.convert_tokens_to_ids(cls.i...

[View in documentation](test_processing_aria.py_docs.md)

### `image_tokens`

Occurrences: 3

Context: ...er(text_str_2, add_special_tokens=False)          image_tokens = [self.image_token_id] * self.image_seq_len     ...

[View in documentation](test_processing_aria.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...ansformers import AriaProcessor from transformers.image_utils import load_image from transformers.models.auto.p...

[View in documentation](test_processing_aria.py_docs.md)

### `images_input_name`

Occurrences: 1

Context: ...)         self.assertListEqual(list(out_dict[self.images_input_name].shape), [1, 3, 980, 980])      def test_special_...

[View in documentation](test_processing_aria.py_docs.md)

### `images_kwargs`

Occurrences: 1

Context: ...= processor(images=self.image1, text="Ok<|img|>", images_kwargs={"split_image": True})         self.assertEqual(n...

[View in documentation](test_processing_aria.py_docs.md)

### `input_ids`

Occurrences: 6

Context: ...(cls.global_img_token, add_special_tokens=False)["input_ids"]         cls.padding_token_id = processor.tokeni...

[View in documentation](test_processing_aria.py_docs.md)

### `input_str`

Occurrences: 3

Context: ...        processor = self.get_processor()          input_str = self.prepare_text_inputs(batch_size=2, modaliti...

[View in documentation](test_processing_aria.py_docs.md)

### `load_image`

Occurrences: 4

Context: ...riaProcessor from transformers.image_utils import load_image from transformers.models.auto.processing_auto imp...

[View in documentation](test_processing_aria.py_docs.md)

### `max_image_size`

Occurrences: 1

Context: ...e=True,             return_dict=True,             max_image_size=980,             return_tensors="np",         )  ...

[View in documentation](test_processing_aria.py_docs.md)

### `max_length`

Occurrences: 4

Context: ...,             tokenize=True,             padding="max_length",             max_length=50,         )         se...

[View in documentation](test_processing_aria.py_docs.md)

### `num_image_patches`

Occurrences: 2

Context: ...num_image_tokens"]), 3)          self.assertTrue("num_image_patches" in output)         self.assertEqual(len(output["...

[View in documentation](test_processing_aria.py_docs.md)

### `num_image_tokens`

Occurrences: 2

Context: ... (300, 100), (500, 30)])         self.assertTrue("num_image_tokens" in output)         self.assertEqual(len(output["...

[View in documentation](test_processing_aria.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...rt shutil import tempfile import unittest  import numpy as np  from transformers import AriaProcessor fro...

[View in documentation](test_processing_aria.py_docs.md)

### `out_dict`

Occurrences: 2

Context: ...               ),             }         )         out_dict = processor.apply_chat_template(             mess...

[View in documentation](test_processing_aria.py_docs.md)

### `pad_len`

Occurrences: 2

Context: ...the first input to match the second input         pad_len = len(expected_input_ids_2) - len(expected_input_...

[View in documentation](test_processing_aria.py_docs.md)

### `pad_token_id`

Occurrences: 1

Context: ...       cls.padding_token_id = processor.tokenizer.pad_token_id         cls.image_seq_len = 2      @staticmethod ...

[View in documentation](test_processing_aria.py_docs.md)

### `padding_token_id`

Occurrences: 1

Context: ...dd_special_tokens=False)["input_ids"]         cls.padding_token_id = processor.tokenizer.pad_token_id         cls.im...

[View in documentation](test_processing_aria.py_docs.md)

### `pixel_mask`

Occurrences: 5

Context: ..., 980))         self.assertEqual(np.array(inputs["pixel_mask"]).shape, (2, 980, 980))      def test_process_in...

[View in documentation](test_processing_aria.py_docs.md)

### `pixel_values`

Occurrences: 5

Context: ... True})         self.assertEqual(np.array(inputs["pixel_values"]).shape, (2, 3, 980, 980))         self.assertEq...

[View in documentation](test_processing_aria.py_docs.md)

### `prepare_image_inputs`

Occurrences: 1

Context: ...2, modalities="image")         image_input = self.prepare_image_inputs(batch_size=2)          _ = processor(            ...

[View in documentation](test_processing_aria.py_docs.md)

### `prepare_processor_dict`

Occurrences: 1

Context: ... cls.image_seq_len = 2      @staticmethod     def prepare_processor_dict():         return {             "chat_template": ...

[View in documentation](test_processing_aria.py_docs.md)

### `prepare_text_inputs`

Occurrences: 1

Context: ... = self.get_processor()          input_str = self.prepare_text_inputs(batch_size=2, modalities="image")         image_i...

[View in documentation](test_processing_aria.py_docs.md)

### `processing_auto`

Occurrences: 1

Context: ...s import load_image from transformers.models.auto.processing_auto import AutoProcessor from transformers.testing_ut...

[View in documentation](test_processing_aria.py_docs.md)

### `processor_class`

Occurrences: 1

Context: ...est(ProcessorTesterMixin, unittest.TestCase):     processor_class = AriaProcessor      @classmethod     def setUpCl...

[View in documentation](test_processing_aria.py_docs.md)

### `require_torch`

Occurrences: 2

Context: ...oProcessor from transformers.testing_utils import require_torch, require_vision  from ...test_processing_common i...

[View in documentation](test_processing_aria.py_docs.md)

### `require_vision`

Occurrences: 2

Context: ... transformers.testing_utils import require_torch, require_vision  from ...test_processing_common import ProcessorT...

[View in documentation](test_processing_aria.py_docs.md)

### `return_dict`

Occurrences: 1

Context: ...ompt=True,             tokenize=True,             return_dict=True,             max_image_size=980,            ...

[View in documentation](test_processing_aria.py_docs.md)

### `return_tensors`

Occurrences: 3

Context: ...True,             max_image_size=980,             return_tensors="np",         )         self.assertListEqual(list...

[View in documentation](test_processing_aria.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ...ze_conversion={490: 2, 980: 2})         processor.save_pretrained(cls.tmpdirname)         cls.image1 = load_image( ...

[View in documentation](test_processing_aria.py_docs.md)

### `setUpClass`

Occurrences: 1

Context: ...r_class = AriaProcessor      @classmethod     def setUpClass(cls):         cls.tmpdirname = tempfile.mkdtemp()...

[View in documentation](test_processing_aria.py_docs.md)

### `shutil`

Occurrences: 2

Context: ...ions and # limitations under the License.  import shutil import tempfile import unittest  import numpy as ...

[View in documentation](test_processing_aria.py_docs.md)

### `size_conversion`

Occurrences: 2

Context: ... AriaProcessor.from_pretrained("m-ric/Aria_hf_2", size_conversion={490: 2, 980: 2})         processor.save_pretrain...

[View in documentation](test_processing_aria.py_docs.md)

### `split_image`

Occurrences: 3

Context: ...get_processor()         processor.image_processor.split_image = True          # Test that a single image is pro...

[View in documentation](test_processing_aria.py_docs.md)

### `tearDownClass`

Occurrences: 1

Context: ...f.tmpdirname, **kwargs)      @classmethod     def tearDownClass(cls):         cls.image1.close()         cls.imag...

[View in documentation](test_processing_aria.py_docs.md)

### `tempfile`

Occurrences: 2

Context: ...itations under the License.  import shutil import tempfile import unittest  import numpy as np  from transfo...

[View in documentation](test_processing_aria.py_docs.md)

### `test_apply_chat_template`

Occurrences: 1

Context: ...uts["pixel_mask"]).shape, (3, 980, 980))      def test_apply_chat_template(self):         # Message contains content which a...

[View in documentation](test_processing_aria.py_docs.md)

### `test_get_num_vision_tokens`

Occurrences: 2

Context: ...ls.llava.test_processing_llava.LlavaProcessorTest.test_get_num_vision_tokens     def test_get_num_vision_tokens(self):        ...

[View in documentation](test_processing_aria.py_docs.md)

### `test_image_chat_template_accepts_processing_kwargs`

Occurrences: 1

Context: ...assertEqual(rendered, expected_rendered)      def test_image_chat_template_accepts_processing_kwargs(self):         processor = self.get_processor()  ...

[View in documentation](test_processing_aria.py_docs.md)

### `test_non_nested_images_with_batched_text`

Occurrences: 1

Context: ....shape, (3, 980, 980))         # fmt: on      def test_non_nested_images_with_batched_text(self):         processor = self.get_processor()  ...

[View in documentation](test_processing_aria.py_docs.md)

### `test_process_interleaved_images_prompts_image_splitting`

Occurrences: 1

Context: ...ual(len(output["num_image_patches"]), 3)      def test_process_interleaved_images_prompts_image_splitting(self):         processor = self.get_processor()  ...

[View in documentation](test_processing_aria.py_docs.md)

### `test_process_interleaved_images_prompts_no_image_splitting`

Occurrences: 1

Context: ...uts["pixel_mask"]).shape, (2, 980, 980))      def test_process_interleaved_images_prompts_no_image_splitting(self):         processor = self.get_processor()  ...

[View in documentation](test_processing_aria.py_docs.md)

### `test_processing_common`

Occurrences: 1

Context: ...ils import require_torch, require_vision  from ...test_processing_common import ProcessorTesterMixin, url_to_local_path   ...

[View in documentation](test_processing_aria.py_docs.md)

### `test_processing_llava`

Occurrences: 1

Context: ...rrors=True)      # Copied from tests.models.llava.test_processing_llava.LlavaProcessorTest.test_get_num_vision_tokens    ...

[View in documentation](test_processing_aria.py_docs.md)

### `test_special_mm_token_truncation`

Occurrences: 1

Context: ...es_input_name].shape), [1, 3, 980, 980])      def test_special_mm_token_truncation(self):         """Tests that special vision token...

[View in documentation](test_processing_aria.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...ssing_auto import AutoProcessor from transformers.testing_utils import require_torch, require_vision  from ...tes...

[View in documentation](test_processing_aria.py_docs.md)

### `tests.models.llava.test_processing_llava.LlavaProcessorTest.test_get_num_vision_tokens`

Occurrences: 1

Context: ...mpdirname, ignore_errors=True)      # Copied from tests.models.llava.test_processing_llava.LlavaProcessorTest.test_get_num_vision_tokens     def test_get_num_vision_tokens(self):        ...

[View in documentation](test_processing_aria.py_docs.md)

### `text_str`

Occurrences: 3

Context: ...ge and text         image_str = "<|img|>"         text_str = "In this image, we see"         text = image_st...

[View in documentation](test_processing_aria.py_docs.md)

### `tokenized_sentence`

Occurrences: 2

Context: ..., images=self.image1)          # fmt: off         tokenized_sentence = processor.tokenizer(text_str, add_special_token...

[View in documentation](test_processing_aria.py_docs.md)

### `transformers`

Occurrences: 5

Context: ...empfile import unittest  import numpy as np  from transformers import AriaProcessor from transformers.image_util...

[View in documentation](test_processing_aria.py_docs.md)

### `transformers.image_utils`

Occurrences: 1

Context: ...s np  from transformers import AriaProcessor from transformers.image_utils import load_image from transformers.models.auto.p...

[View in documentation](test_processing_aria.py_docs.md)

### `transformers.models.auto.processing_auto`

Occurrences: 1

Context: ...m transformers.image_utils import load_image from transformers.models.auto.processing_auto import AutoProcessor from transformers.testing_ut...

[View in documentation](test_processing_aria.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...ls.auto.processing_auto import AutoProcessor from transformers.testing_utils import require_torch, require_vision  from ...tes...

[View in documentation](test_processing_aria.py_docs.md)

### `unittest`

Occurrences: 2

Context: ...he License.  import shutil import tempfile import unittest  import numpy as np  from transformers import Ari...

[View in documentation](test_processing_aria.py_docs.md)

### `url_to_local_path`

Occurrences: 5

Context: ...st_processing_common import ProcessorTesterMixin, url_to_local_path   @require_torch @require_vision class AriaProces...

[View in documentation](test_processing_aria.py_docs.md)

