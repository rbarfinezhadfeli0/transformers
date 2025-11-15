# Keywords: test_processing_smolvlm.py

**File**: `tests/models/smolvlm/test_processing_smolvlm.py`
**Keywords extracted**: 114

---

## Keyword Index

### `AutoProcessor`

Occurrences: 5

Context: ...m transformers.models.auto.processing_auto import AutoProcessor from transformers.testing_utils import require_av...

[View in documentation](test_processing_smolvlm.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 HuggingFace Inc. # # Licensed under the Apache License, Versi...

[View in documentation](test_processing_smolvlm.py_docs.md)

### `ProcessorTesterMixin`

Occurrences: 2

Context: ...ire_vision  from ...test_processing_common import ProcessorTesterMixin, url_to_local_path   @require_torch @require_visi...

[View in documentation](test_processing_smolvlm.py_docs.md)

### `SmolVLMProcessor`

Occurrences: 3

Context: ...est  import numpy as np  from transformers import SmolVLMProcessor from transformers.image_utils import load_image f...

[View in documentation](test_processing_smolvlm.py_docs.md)

### `SmolVLMProcessorTest`

Occurrences: 1

Context: ...local_path   @require_torch @require_vision class SmolVLMProcessorTest(ProcessorTesterMixin, unittest.TestCase):     pro...

[View in documentation](test_processing_smolvlm.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...olVLMProcessorTest(ProcessorTesterMixin, unittest.TestCase):     processor_class = SmolVLMProcessor     vide...

[View in documentation](test_processing_smolvlm.py_docs.md)

### `ValueError`

Occurrences: 13

Context: ...1], [self.image2]]         with self.assertRaises(ValueError):             processor(text=text, images=images,...

[View in documentation](test_processing_smolvlm.py_docs.md)

### `add_generation_prompt`

Occurrences: 4

Context: ...{% endfor %}<end_of_utterance>\n{% endfor %}{% if add_generation_prompt %}{{ 'Assistant:' }}{% endif %}",         }      ...

[View in documentation](test_processing_smolvlm.py_docs.md)

### `add_special_tokens`

Occurrences: 15

Context: ...ns_id = processor.tokenizer(cls.global_img_token, add_special_tokens=False)["input_ids"]         cls.padding_token_id ...

[View in documentation](test_processing_smolvlm.py_docs.md)

### `apply_chat_template`

Occurrences: 3

Context: ... are added correctly         rendered = processor.apply_chat_template(messages, add_generation_prompt=True)          ex...

[View in documentation](test_processing_smolvlm.py_docs.md)

### `attention_mask`

Occurrences: 7

Context: ...ected_input_ids)         self.assertEqual(inputs["attention_mask"], [[1] * len(expected_input_ids[0])])         se...

[View in documentation](test_processing_smolvlm.py_docs.md)

### `batch_inputs`

Occurrences: 5

Context: ... ["First text.", "Second piece of text."]         batch_inputs = processor(text=texts, padding=True)          to...

[View in documentation](test_processing_smolvlm.py_docs.md)

### `batch_size`

Occurrences: 11

Context: ...y nested batch     def prepare_image_inputs(self, batch_size: int | None = None):         """This function pre...

[View in documentation](test_processing_smolvlm.py_docs.md)

### `bos_token`

Occurrences: 3

Context: ...36805947.jpg"             )         )         cls.bos_token = processor.tokenizer.bos_token         cls.image...

[View in documentation](test_processing_smolvlm.py_docs.md)

### `bos_token_id`

Occurrences: 1

Context: ...token = processor.global_image_token          cls.bos_token_id = processor.tokenizer.convert_tokens_to_ids(cls.b...

[View in documentation](test_processing_smolvlm.py_docs.md)

### `chat_template`

Occurrences: 2

Context: ...rn {             "image_seq_len": 2,             "chat_template": "<|im_start|>{% for message in messages %}{{mes...

[View in documentation](test_processing_smolvlm.py_docs.md)

### `convert_tokens_to_ids`

Occurrences: 3

Context: ...n          cls.bos_token_id = processor.tokenizer.convert_tokens_to_ids(cls.bos_token)         cls.image_token_id = proce...

[View in documentation](test_processing_smolvlm.py_docs.md)

### `do_image_splitting`

Occurrences: 3

Context: ...ocessor"] = self.get_component("image_processor", do_image_splitting=False)         processor_kwargs = self.prepare_pr...

[View in documentation](test_processing_smolvlm.py_docs.md)

### `do_rescale`

Occurrences: 1

Context: ...put,             return_tensors="pt",             do_rescale=True,             rescale_factor=-1.0,           ...

[View in documentation](test_processing_smolvlm.py_docs.md)

### `end_of_utterance`

Occurrences: 4

Context: ... 'image' %}{{ '<image>' }}{% endif %}{% endfor %}<end_of_utterance>\n{% endfor %}{% if add_generation_prompt %}{{ 'A...

[View in documentation](test_processing_smolvlm.py_docs.md)

### `expected_input_ids`

Occurrences: 10

Context: ...nizer(text_str, add_special_tokens=False)         expected_input_ids = [[self.fake_image_token_id] + self.global_img_t...

[View in documentation](test_processing_smolvlm.py_docs.md)

### `expected_rendered`

Occurrences: 2

Context: ...te(messages, add_generation_prompt=True)          expected_rendered = (             "<|im_start|>User: What do these ...

[View in documentation](test_processing_smolvlm.py_docs.md)

### `fake_image_token`

Occurrences: 3

Context: ...s.video_token = processor.video_token         cls.fake_image_token = processor.fake_image_token         cls.global_i...

[View in documentation](test_processing_smolvlm.py_docs.md)

### `fake_image_token_id`

Occurrences: 8

Context: ...onvert_tokens_to_ids(cls.image_token)         cls.fake_image_token_id = processor.tokenizer.convert_tokens_to_ids(cls.f...

[View in documentation](test_processing_smolvlm.py_docs.md)

### `from_pretrained`

Occurrences: 5

Context: ...essor_dict()         processor = SmolVLMProcessor.from_pretrained("HuggingFaceTB/SmolVLM2-256M-Video-Instruct", **p...

[View in documentation](test_processing_smolvlm.py_docs.md)

### `get_attributes`

Occurrences: 2

Context: ... if "image_processor" not in self.processor_class.get_attributes():             self.skipTest(f"image_processor at...

[View in documentation](test_processing_smolvlm.py_docs.md)

### `get_component`

Occurrences: 8

Context: ...         processor_components["tokenizer"] = self.get_component("tokenizer", padding_side="left")         process...

[View in documentation](test_processing_smolvlm.py_docs.md)

### `get_image_processor`

Occurrences: 1

Context: ...ned(self.tmpdirname, **kwargs).tokenizer      def get_image_processor(self, **kwargs):         return AutoProcessor.fro...

[View in documentation](test_processing_smolvlm.py_docs.md)

### `get_processor`

Occurrences: 8

Context: ...lf.tmpdirname, **kwargs).video_processor      def get_processor(self, **kwargs):         return AutoProcessor.fro...

[View in documentation](test_processing_smolvlm.py_docs.md)

### `get_split_image_expected_tokens`

Occurrences: 6

Context: ...     return [[video_input]] * batch_size      def get_split_image_expected_tokens(self, processor, image_rows, image_cols):        ...

[View in documentation](test_processing_smolvlm.py_docs.md)

### `get_tokenizer`

Occurrences: 1

Context: ...tree(cls.tmpdirname, ignore_errors=True)      def get_tokenizer(self, **kwargs):         return AutoProcessor.fro...

[View in documentation](test_processing_smolvlm.py_docs.md)

### `get_video_processor`

Occurrences: 1

Context: ...lf.tmpdirname, **kwargs).image_processor      def get_video_processor(self, **kwargs):         return AutoProcessor.fro...

[View in documentation](test_processing_smolvlm.py_docs.md)

### `global_image_token`

Occurrences: 1

Context: ...ge_token         cls.global_img_token = processor.global_image_token          cls.bos_token_id = processor.tokenizer.c...

[View in documentation](test_processing_smolvlm.py_docs.md)

### `global_img_token`

Occurrences: 2

Context: ...ge_token = processor.fake_image_token         cls.global_img_token = processor.global_image_token          cls.bos_t...

[View in documentation](test_processing_smolvlm.py_docs.md)

### `global_img_tokens_id`

Occurrences: 4

Context: ...t_tokens_to_ids(cls.fake_image_token)         cls.global_img_tokens_id = processor.tokenizer(cls.global_img_token, add_s...

[View in documentation](test_processing_smolvlm.py_docs.md)

### `ignore_errors`

Occurrences: 1

Context: ...ge3.close()         shutil.rmtree(cls.tmpdirname, ignore_errors=True)      def get_tokenizer(self, **kwargs):    ...

[View in documentation](test_processing_smolvlm.py_docs.md)

### `im_start`

Occurrences: 2

Context: ...mage_seq_len": 2,             "chat_template": "<|im_start|>{% for message in messages %}{{message['role'] |...

[View in documentation](test_processing_smolvlm.py_docs.md)

### `image_cols`

Occurrences: 2

Context: ...mage_expected_tokens(self, processor, image_rows, image_cols):         text_split_images = []         for n_h ...

[View in documentation](test_processing_smolvlm.py_docs.md)

### `image_input`

Occurrences: 5

Context: ..._inputs(batch_size=2, modalities="image")         image_input = self.prepare_image_inputs(batch_size=2)        ...

[View in documentation](test_processing_smolvlm.py_docs.md)

### `image_processor`

Occurrences: 12

Context: ...cessor.from_pretrained(self.tmpdirname, **kwargs).image_processor      def get_video_processor(self, **kwargs):    ...

[View in documentation](test_processing_smolvlm.py_docs.md)

### `image_rows`

Occurrences: 2

Context: ... get_split_image_expected_tokens(self, processor, image_rows, image_cols):         text_split_images = []     ...

[View in documentation](test_processing_smolvlm.py_docs.md)

### `image_seq_len`

Occurrences: 7

Context: ...id = processor.tokenizer.pad_token_id         cls.image_seq_len = processor.image_seq_len      @classmethod     d...

[View in documentation](test_processing_smolvlm.py_docs.md)

### `image_str`

Occurrences: 18

Context: ... Test a single sample with image and text         image_str = "<image>"         text_str = "In this image, we...

[View in documentation](test_processing_smolvlm.py_docs.md)

### `image_token`

Occurrences: 3

Context: ...token = processor.tokenizer.bos_token         cls.image_token = processor.image_token         cls.video_token =...

[View in documentation](test_processing_smolvlm.py_docs.md)

### `image_token_id`

Occurrences: 5

Context: ....convert_tokens_to_ids(cls.bos_token)         cls.image_token_id = processor.tokenizer.convert_tokens_to_ids(cls.i...

[View in documentation](test_processing_smolvlm.py_docs.md)

### `image_tokens`

Occurrences: 3

Context: ...zer(text_str_2, add_special_tokens=False)         image_tokens = [self.fake_image_token_id] + self.global_img_to...

[View in documentation](test_processing_smolvlm.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...formers import SmolVLMProcessor from transformers.image_utils import load_image from transformers.models.auto.p...

[View in documentation](test_processing_smolvlm.py_docs.md)

### `input_ids`

Occurrences: 26

Context: ...(cls.global_img_token, add_special_tokens=False)["input_ids"]         cls.padding_token_id = processor.tokeni...

[View in documentation](test_processing_smolvlm.py_docs.md)

### `input_str`

Occurrences: 7

Context: ...rocessor_without_typed_kwargs(processor)          input_str = self.prepare_text_inputs(batch_size=2, modaliti...

[View in documentation](test_processing_smolvlm.py_docs.md)

### `load_image`

Occurrences: 4

Context: ...VLMProcessor from transformers.image_utils import load_image from transformers.models.auto.processing_auto imp...

[View in documentation](test_processing_smolvlm.py_docs.md)

### `longest_edge`

Occurrences: 1

Context: ...    truncation=True,             max_image_size={"longest_edge": 300},         )          self.assertEqual(input...

[View in documentation](test_processing_smolvlm.py_docs.md)

### `max_image_size`

Occurrences: 1

Context: ...ngth=76,             truncation=True,             max_image_size={"longest_edge": 300},         )          self.as...

[View in documentation](test_processing_smolvlm.py_docs.md)

### `max_length`

Occurrences: 5

Context: ...        return_tensors="pt",             padding="max_length",             max_length=76,             truncati...

[View in documentation](test_processing_smolvlm.py_docs.md)

### `num_frames`

Occurrences: 4

Context: ...              },             ]         ]          num_frames = 3         out_dict_with_video = processor.apply...

[View in documentation](test_processing_smolvlm.py_docs.md)

### `numpy`

Occurrences: 2

Context: ...rt shutil import tempfile import unittest  import numpy as np  from transformers import SmolVLMProcessor ...

[View in documentation](test_processing_smolvlm.py_docs.md)

### `out_dict_with_video`

Occurrences: 8

Context: ...      ]         ]          num_frames = 3         out_dict_with_video = processor.apply_chat_template(             mess...

[View in documentation](test_processing_smolvlm.py_docs.md)

### `pad_len`

Occurrences: 14

Context: ...the first input to match the second input         pad_len = len(expected_input_ids_2) - len(expected_input_...

[View in documentation](test_processing_smolvlm.py_docs.md)

### `pad_token_id`

Occurrences: 1

Context: ...       cls.padding_token_id = processor.tokenizer.pad_token_id         cls.image_seq_len = processor.image_seq_l...

[View in documentation](test_processing_smolvlm.py_docs.md)

### `padding_side`

Occurrences: 3

Context: ...ts["tokenizer"] = self.get_component("tokenizer", padding_side="left")         processor_components["image_proce...

[View in documentation](test_processing_smolvlm.py_docs.md)

### `padding_token_id`

Occurrences: 5

Context: ...dd_special_tokens=False)["input_ids"]         cls.padding_token_id = processor.tokenizer.pad_token_id         cls.im...

[View in documentation](test_processing_smolvlm.py_docs.md)

### `pixel_attention_mask`

Occurrences: 8

Context: ..._size))         self.assertEqual(np.array(inputs["pixel_attention_mask"]).shape, (1, 1, *image1_expected_size))         ...

[View in documentation](test_processing_smolvlm.py_docs.md)

### `pixel_values`

Occurrences: 11

Context: ...class = SmolVLMProcessor     videos_input_name = "pixel_values"      @classmethod     def setUpClass(cls):      ...

[View in documentation](test_processing_smolvlm.py_docs.md)

### `prepare_components`

Occurrences: 4

Context: ...itting(self):         processor_components = self.prepare_components()         processor_components["tokenizer"] = sel...

[View in documentation](test_processing_smolvlm.py_docs.md)

### `prepare_image_inputs`

Occurrences: 4

Context: ...es/video to be an explicitly nested batch     def prepare_image_inputs(self, batch_size: int | None = None):         """...

[View in documentation](test_processing_smolvlm.py_docs.md)

### `prepare_processor_dict`

Occurrences: 7

Context: ...tempfile.mkdtemp()         processor_kwargs = cls.prepare_processor_dict()         processor = SmolVLMProcessor.from_pretr...

[View in documentation](test_processing_smolvlm.py_docs.md)

### `prepare_text_inputs`

Occurrences: 3

Context: ...typed_kwargs(processor)          input_str = self.prepare_text_inputs(batch_size=2, modalities="image")         image_i...

[View in documentation](test_processing_smolvlm.py_docs.md)

### `prepare_video_inputs`

Occurrences: 2

Context: ...r image in images]         return images      def prepare_video_inputs(self, batch_size: int | None = None):         """...

[View in documentation](test_processing_smolvlm.py_docs.md)

### `processing_auto`

Occurrences: 1

Context: ...s import load_image from transformers.models.auto.processing_auto import AutoProcessor from transformers.testing_ut...

[View in documentation](test_processing_smolvlm.py_docs.md)

### `processor_class`

Occurrences: 10

Context: ...est(ProcessorTesterMixin, unittest.TestCase):     processor_class = SmolVLMProcessor     videos_input_name = "pixel...

[View in documentation](test_processing_smolvlm.py_docs.md)

### `processor_components`

Occurrences: 13

Context: ..._images_prompts_no_image_splitting(self):         processor_components = self.prepare_components()         processor_com...

[View in documentation](test_processing_smolvlm.py_docs.md)

### `processor_kwargs`

Occurrences: 12

Context: ...      cls.tmpdirname = tempfile.mkdtemp()         processor_kwargs = cls.prepare_processor_dict()         processor ...

[View in documentation](test_processing_smolvlm.py_docs.md)

### `require_av`

Occurrences: 2

Context: ...oProcessor from transformers.testing_utils import require_av, require_torch, require_vision  from ...test_proc...

[View in documentation](test_processing_smolvlm.py_docs.md)

### `require_torch`

Occurrences: 7

Context: ...rom transformers.testing_utils import require_av, require_torch, require_vision  from ...test_processing_common i...

[View in documentation](test_processing_smolvlm.py_docs.md)

### `require_vision`

Occurrences: 6

Context: ...s.testing_utils import require_av, require_torch, require_vision  from ...test_processing_common import ProcessorT...

[View in documentation](test_processing_smolvlm.py_docs.md)

### `rescale_factor`

Occurrences: 1

Context: ...rs="pt",             do_rescale=True,             rescale_factor=-1.0,             padding="max_length",          ...

[View in documentation](test_processing_smolvlm.py_docs.md)

### `return_dict`

Occurrences: 2

Context: ...ompt=True,             tokenize=True,             return_dict=True,             num_frames=num_frames,         ...

[View in documentation](test_processing_smolvlm.py_docs.md)

### `return_tensors`

Occurrences: 6

Context: ...e,             num_frames=num_frames,             return_tensors="pt",         )         self.assertTrue(self.vide...

[View in documentation](test_processing_smolvlm.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ...-Instruct", **processor_kwargs)         processor.save_pretrained(cls.tmpdirname)         cls.image1 = load_image( ...

[View in documentation](test_processing_smolvlm.py_docs.md)

### `setUpClass`

Occurrences: 1

Context: ...t_name = "pixel_values"      @classmethod     def setUpClass(cls):         cls.tmpdirname = tempfile.mkdtemp()...

[View in documentation](test_processing_smolvlm.py_docs.md)

### `shutil`

Occurrences: 2

Context: ...ions and # limitations under the License.  import shutil import tempfile import unittest  import numpy as ...

[View in documentation](test_processing_smolvlm.py_docs.md)

### `skip_processor_without_typed_kwargs`

Occurrences: 2

Context: ...cessor, **processor_kwargs         )         self.skip_processor_without_typed_kwargs(processor)          input_str = self.prepare_text...

[View in documentation](test_processing_smolvlm.py_docs.md)

### `tearDownClass`

Occurrences: 1

Context: ...processor.image_seq_len      @classmethod     def tearDownClass(cls):         cls.image1.close()         cls.imag...

[View in documentation](test_processing_smolvlm.py_docs.md)

### `tempfile`

Occurrences: 2

Context: ...itations under the License.  import shutil import tempfile import unittest  import numpy as np  from transfo...

[View in documentation](test_processing_smolvlm.py_docs.md)

### `test_add_special_tokens_processor`

Occurrences: 1

Context: ...pe, (2, 30, 512, 512))         # fmt: on      def test_add_special_tokens_processor(self):         processor = self.get_processor()  ...

[View in documentation](test_processing_smolvlm.py_docs.md)

### `test_apply_chat_template`

Occurrences: 1

Context: ...(text=text, images=images, padding=True)      def test_apply_chat_template(self):         # Message contains content which a...

[View in documentation](test_processing_smolvlm.py_docs.md)

### `test_apply_chat_template_decoded_video_0`

Occurrences: 1

Context: ...eds to know video fps and duration"     )     def test_apply_chat_template_decoded_video_0(self):         pass ...

[View in documentation](test_processing_smolvlm.py_docs.md)

### `test_apply_chat_template_video_frame_sampling`

Occurrences: 1

Context: ...ered)      @require_av     @require_torch     def test_apply_chat_template_video_frame_sampling(self):         # overridden because SmolVLM has s...

[View in documentation](test_processing_smolvlm.py_docs.md)

### `test_missing_images_error`

Occurrences: 1

Context: ...)      @require_torch     @require_vision     def test_missing_images_error(self):         """Test that appropriate error is ...

[View in documentation](test_processing_smolvlm.py_docs.md)

### `test_non_nested_images_with_batched_text`

Occurrences: 1

Context: ...ages is error-prone and not recommended")     def test_non_nested_images_with_batched_text(self):         processor = self.get_processor()  ...

[View in documentation](test_processing_smolvlm.py_docs.md)

### `test_process_interleaved_images_prompts_image_error`

Occurrences: 2

Context: ...s2.test_processing_idefics2.Idefics2ProcessorTest.test_process_interleaved_images_prompts_image_error     def test_process_interleaved_images_prompts_i...

[View in documentation](test_processing_smolvlm.py_docs.md)

### `test_process_interleaved_images_prompts_image_splitting`

Occurrences: 1

Context: ...ape, (2, 2, 512, 512))         # fmt: on      def test_process_interleaved_images_prompts_image_splitting(self):         processor_components = self.prepar...

[View in documentation](test_processing_smolvlm.py_docs.md)

### `test_process_interleaved_images_prompts_no_image_splitting`

Occurrences: 1

Context: ...      )         return text_split_images      def test_process_interleaved_images_prompts_no_image_splitting(self):         processor_components = self.prepar...

[View in documentation](test_processing_smolvlm.py_docs.md)

### `test_processing_common`

Occurrences: 1

Context: ...equire_av, require_torch, require_vision  from ...test_processing_common import ProcessorTesterMixin, url_to_local_path   ...

[View in documentation](test_processing_smolvlm.py_docs.md)

### `test_special_mm_token_truncation`

Occurrences: 1

Context: ... were passed" in str(context.exception))      def test_special_mm_token_truncation(self):         """Tests that special vision token...

[View in documentation](test_processing_smolvlm.py_docs.md)

### `test_text_only_inference`

Occurrences: 1

Context: ...)      @require_torch     @require_vision     def test_text_only_inference(self):         """Test that the processor works c...

[View in documentation](test_processing_smolvlm.py_docs.md)

### `test_unstructured_kwargs_batched`

Occurrences: 1

Context: ...M      @require_torch     @require_vision     def test_unstructured_kwargs_batched(self):         if "image_processor" not in self.p...

[View in documentation](test_processing_smolvlm.py_docs.md)

### `test_unstructured_kwargs_batched_video`

Occurrences: 1

Context: ...)      @require_torch     @require_vision     def test_unstructured_kwargs_batched_video(self):         if "video_processor" not in self.p...

[View in documentation](test_processing_smolvlm.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...ssing_auto import AutoProcessor from transformers.testing_utils import require_av, require_torch, require_vision ...

[View in documentation](test_processing_smolvlm.py_docs.md)

### `tests.models.idefics2.test_processing_idefics2.Idefics2ProcessorTest.test_process_interleaved_images_prompts_image_error`

Occurrences: 1

Context: ...sk"]).shape, (2, 2, 512, 512))      # Copied from tests.models.idefics2.test_processing_idefics2.Idefics2ProcessorTest.test_process_interleaved_images_prompts_image_error     def test_process_interleaved_images_prompts_i...

[View in documentation](test_processing_smolvlm.py_docs.md)

### `text_split_images`

Occurrences: 8

Context: ...self, processor, image_rows, image_cols):         text_split_images = []         for n_h in range(image_rows):       ...

[View in documentation](test_processing_smolvlm.py_docs.md)

### `text_str`

Occurrences: 9

Context: ...ge and text         image_str = "<image>"         text_str = "In this image, we see"         text = image_st...

[View in documentation](test_processing_smolvlm.py_docs.md)

### `tiny_video`

Occurrences: 1

Context: ...asets/raushan-testing-hf/videos-test/resolve/main/tiny_video.mp4"                             ),              ...

[View in documentation](test_processing_smolvlm.py_docs.md)

### `tokenized_sentence`

Occurrences: 9

Context: ..., images=self.image1)          # fmt: off         tokenized_sentence = processor.tokenizer(text_str, add_special_token...

[View in documentation](test_processing_smolvlm.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...empfile import unittest  import numpy as np  from transformers import SmolVLMProcessor from transformers.image_u...

[View in documentation](test_processing_smolvlm.py_docs.md)

### `transformers.image_utils`

Occurrences: 1

Context: ...p  from transformers import SmolVLMProcessor from transformers.image_utils import load_image from transformers.models.auto.p...

[View in documentation](test_processing_smolvlm.py_docs.md)

### `transformers.models.auto.processing_auto`

Occurrences: 1

Context: ...m transformers.image_utils import load_image from transformers.models.auto.processing_auto import AutoProcessor from transformers.testing_ut...

[View in documentation](test_processing_smolvlm.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...ls.auto.processing_auto import AutoProcessor from transformers.testing_utils import require_av, require_torch, require_vision ...

[View in documentation](test_processing_smolvlm.py_docs.md)

### `unittest`

Occurrences: 4

Context: ...he License.  import shutil import tempfile import unittest  import numpy as np  from transformers import Smo...

[View in documentation](test_processing_smolvlm.py_docs.md)

### `url_to_local_path`

Occurrences: 6

Context: ...st_processing_common import ProcessorTesterMixin, url_to_local_path   @require_torch @require_vision class SmolVLMPro...

[View in documentation](test_processing_smolvlm.py_docs.md)

### `video_input`

Occurrences: 5

Context: ...ction prepares a list of numpy videos."""         video_input = [np.random.randint(255, size=(3, 30, 400), dtyp...

[View in documentation](test_processing_smolvlm.py_docs.md)

### `video_processor`

Occurrences: 7

Context: ...cessor.from_pretrained(self.tmpdirname, **kwargs).video_processor      def get_processor(self, **kwargs):         r...

[View in documentation](test_processing_smolvlm.py_docs.md)

### `video_token`

Occurrences: 2

Context: ...s.image_token = processor.image_token         cls.video_token = processor.video_token         cls.fake_image_to...

[View in documentation](test_processing_smolvlm.py_docs.md)

### `videos_input_name`

Occurrences: 8

Context: ...Case):     processor_class = SmolVLMProcessor     videos_input_name = "pixel_values"      @classmethod     def setUpC...

[View in documentation](test_processing_smolvlm.py_docs.md)

