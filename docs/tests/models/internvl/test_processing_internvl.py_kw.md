# Keywords: test_processing_internvl.py

**File**: `tests/models/internvl/test_processing_internvl.py`
**Keywords extracted**: 105

---

## Keyword Index

### `AutoProcessor`

Occurrences: 5

Context: ...ed import parameterized  from transformers import AutoProcessor, AutoTokenizer, InternVLProcessor from transforme...

[View in documentation](test_processing_internvl.py_docs.md)

### `AutoTokenizer`

Occurrences: 2

Context: ...eterized  from transformers import AutoProcessor, AutoTokenizer, InternVLProcessor from transformers.testing_util...

[View in documentation](test_processing_internvl.py_docs.md)

### `GotOcr2ImageProcessor`

Occurrences: 2

Context: ..._vision_available():     from transformers import GotOcr2ImageProcessor, InternVLVideoProcessor   @require_vision class I...

[View in documentation](test_processing_internvl.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2025 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_processing_internvl.py_docs.md)

### `InternVLProcessorTest`

Occurrences: 1

Context: ...r, InternVLVideoProcessor   @require_vision class InternVLProcessorTest(ProcessorTesterMixin, unittest.TestCase):     pro...

[View in documentation](test_processing_internvl.py_docs.md)

### `LlavaProcessorTest`

Occurrences: 1

Context: ...ied from tests.models.llava.test_processing_llava.LlavaProcessorTest.test_get_num_vision_tokens     def test_get_num_v...

[View in documentation](test_processing_internvl.py_docs.md)

### `ProcessorTesterMixin`

Occurrences: 2

Context: ..._available  from ...test_processing_common import ProcessorTesterMixin, url_to_local_path   if is_torch_available():    ...

[View in documentation](test_processing_internvl.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...ernVLProcessorTest(ProcessorTesterMixin, unittest.TestCase):     processor_class = InternVLProcessor     vid...

[View in documentation](test_processing_internvl.py_docs.md)

### `_test_apply_chat_template`

Occurrences: 1

Context: ...deos_input_name]), 2)      @require_torch     def _test_apply_chat_template(         self,         modality: str,         bat...

[View in documentation](test_processing_internvl.py_docs.md)

### `actual_num_frames`

Occurrences: 2

Context: ...s_kwargs={"size": (448, 448)},         )          actual_num_frames = inputs.pixel_values.shape[0]         expected_n...

[View in documentation](test_processing_internvl.py_docs.md)

### `add_generation_prompt`

Occurrences: 10

Context: ..._chat_template(             messages,             add_generation_prompt=True,             tokenize=True,             retu...

[View in documentation](test_processing_internvl.py_docs.md)

### `add_special_tokens`

Occurrences: 4

Context: ...enize=True, return_tensors="pt"         )         add_special_tokens = True         if processor.tokenizer.bos_token i...

[View in documentation](test_processing_internvl.py_docs.md)

### `apply_chat_template`

Occurrences: 11

Context: ... ],         ]          inputs_batched = processor.apply_chat_template(             messages,             add_generation...

[View in documentation](test_processing_internvl.py_docs.md)

### `assert_close`

Occurrences: 2

Context: ...put_ids are left padded             torch.testing.assert_close(                 inputs["input_ids"][0], inputs_b...

[View in documentation](test_processing_internvl.py_docs.md)

### `assistant_message`

Occurrences: 2

Context: ...       # Test continue from final message         assistant_message = {             "role": "assistant",             ...

[View in documentation](test_processing_internvl.py_docs.md)

### `attention_mask`

Occurrences: 3

Context: ...ll(key in out_dict_text for key in ["input_ids", "attention_mask"]))         self.assertEqual(len(out_dict_text["i...

[View in documentation](test_processing_internvl.py_docs.md)

### `batch_idx`

Occurrences: 3

Context: ...t": "It is the sound of"}],         }         for batch_idx in range(batch_size):             batch_messages[...

[View in documentation](test_processing_internvl.py_docs.md)

### `batch_messages`

Occurrences: 12

Context: ... not present in {self.processor_class}")          batch_messages = [             [                 {              ...

[View in documentation](test_processing_internvl.py_docs.md)

### `batch_size`

Occurrences: 13

Context: ...ate(         self,         modality: str,         batch_size: int,         return_tensors: str,         input_...

[View in documentation](test_processing_internvl.py_docs.md)

### `bos_token`

Occurrences: 2

Context: ...cial_tokens = True         if processor.tokenizer.bos_token is not None and formatted_prompt[0].startswith(pr...

[View in documentation](test_processing_internvl.py_docs.md)

### `chat_template`

Occurrences: 2

Context: ...ssor = self.get_processor()          if processor.chat_template is None:             self.skipTest("Processor has...

[View in documentation](test_processing_internvl.py_docs.md)

### `content_type`

Occurrences: 2

Context: ...ssage.get("content", []):                     if (content_type := content.get("type")) == "image":              ...

[View in documentation](test_processing_internvl.py_docs.md)

### `continue_final_message`

Occurrences: 1

Context: ...t = processor.apply_chat_template(batch_messages, continue_final_message=True, tokenize=False)         for prompt in conti...

[View in documentation](test_processing_internvl.py_docs.md)

### `continue_prompt`

Occurrences: 2

Context: ...messages[batch_idx] + [assistant_message]         continue_prompt = processor.apply_chat_template(batch_messages, c...

[View in documentation](test_processing_internvl.py_docs.md)

### `do_center_crop`

Occurrences: 1

Context: .../ 255,             do_normalize=True,             do_center_crop=True,             image_mean=[0.485, 0.456, 0.406...

[View in documentation](test_processing_internvl.py_docs.md)

### `do_convert_rgb`

Occurrences: 2

Context: ...     image_std=[0.229, 0.224, 0.225],             do_convert_rgb=True,         )         video_processor = InternV...

[View in documentation](test_processing_internvl.py_docs.md)

### `do_normalize`

Occurrences: 2

Context: ...,             rescale_factor=1 / 255,             do_normalize=True,             do_center_crop=True,           ...

[View in documentation](test_processing_internvl.py_docs.md)

### `do_rescale`

Occurrences: 2

Context: ...dth": 20},             max_patches=2,             do_rescale=True,             rescale_factor=1 / 255,        ...

[View in documentation](test_processing_internvl.py_docs.md)

### `do_resize`

Occurrences: 2

Context: ...ge_processor = GotOcr2ImageProcessor(             do_resize=True,             size={"height": 20, "width": 20...

[View in documentation](test_processing_internvl.py_docs.md)

### `expected_num_frames`

Occurrences: 2

Context: ...num_frames = inputs.pixel_values.shape[0]         expected_num_frames = sum(x.shape[0] for x in videos[:batch_size])   ...

[View in documentation](test_processing_internvl.py_docs.md)

### `expected_output`

Occurrences: 2

Context: ...", add_special_tokens=add_special_tokens)         expected_output = tok_output.input_ids         self.assertListEqu...

[View in documentation](test_processing_internvl.py_docs.md)

### `final`

Occurrences: 1

Context: ...t[k], torch.Tensor)          # Test continue from final message         assistant_message = {            ...

[View in documentation](test_processing_internvl.py_docs.md)

### `fixtures_videos`

Occurrences: 1

Context: ...tps://huggingface.co/datasets/hf-internal-testing/fixtures_videos/resolve/main/tennis.mp4"                         ...

[View in documentation](test_processing_internvl.py_docs.md)

### `formatted_prompt`

Occurrences: 4

Context: ...         # Test that jinja can be applied         formatted_prompt = processor.apply_chat_template(batch_messages, a...

[View in documentation](test_processing_internvl.py_docs.md)

### `formatted_prompt_tokenized`

Occurrences: 2

Context: ...y with `self.tokenizer` gives same output         formatted_prompt_tokenized = processor.apply_chat_template(             batc...

[View in documentation](test_processing_internvl.py_docs.md)

### `from_pretrained`

Occurrences: 5

Context: ...True,         )         tokenizer = AutoTokenizer.from_pretrained("OpenGVLab/InternVL3-1B-hf", padding_side="left")...

[View in documentation](test_processing_internvl.py_docs.md)

### `get_attributes`

Occurrences: 1

Context: ...    if processor_name not in self.processor_class.get_attributes():             self.skipTest(f"{processor_name} a...

[View in documentation](test_processing_internvl.py_docs.md)

### `get_image_processor`

Occurrences: 1

Context: ...ned(self.tmpdirname, **kwargs).tokenizer      def get_image_processor(self, **kwargs):         return AutoProcessor.fro...

[View in documentation](test_processing_internvl.py_docs.md)

### `get_processor`

Occurrences: 6

Context: ...lf.tmpdirname, **kwargs).video_processor      def get_processor(self, **kwargs):         return AutoProcessor.fro...

[View in documentation](test_processing_internvl.py_docs.md)

### `get_tokenizer`

Occurrences: 1

Context: ...:         return {"image_seq_length": 2}      def get_tokenizer(self, **kwargs):         return AutoProcessor.fro...

[View in documentation](test_processing_internvl.py_docs.md)

### `get_video_processor`

Occurrences: 1

Context: ...lf.tmpdirname, **kwargs).image_processor      def get_video_processor(self, **kwargs):         return AutoProcessor.fro...

[View in documentation](test_processing_internvl.py_docs.md)

### `ignore_errors`

Occurrences: 1

Context: ...Class(cls):         shutil.rmtree(cls.tmpdirname, ignore_errors=True)      # Copied from tests.models.llava.test_...

[View in documentation](test_processing_internvl.py_docs.md)

### `image_mean`

Occurrences: 2

Context: ...rue,             do_center_crop=True,             image_mean=[0.485, 0.456, 0.406],             image_std=[0.2...

[View in documentation](test_processing_internvl.py_docs.md)

### `image_processor`

Occurrences: 4

Context: ...     cls.tmpdirname = tempfile.mkdtemp()          image_processor = GotOcr2ImageProcessor(             do_resize=Tr...

[View in documentation](test_processing_internvl.py_docs.md)

### `image_seq_length`

Occurrences: 1

Context: ...   def prepare_processor_dict():         return {"image_seq_length": 2}      def get_tokenizer(self, **kwargs):     ...

[View in documentation](test_processing_internvl.py_docs.md)

### `image_sizes`

Occurrences: 1

Context: ...    output = processor._get_num_multimodal_tokens(image_sizes=[(100, 100), (300, 100), (500, 30)])         self...

[View in documentation](test_processing_internvl.py_docs.md)

### `image_std`

Occurrences: 2

Context: ...    image_mean=[0.485, 0.456, 0.406],             image_std=[0.229, 0.224, 0.225],             do_convert_rgb...

[View in documentation](test_processing_internvl.py_docs.md)

### `image_token`

Occurrences: 2

Context: ...essor.save_pretrained(cls.tmpdirname)         cls.image_token = processor.image_token         cls.video_token =...

[View in documentation](test_processing_internvl.py_docs.md)

### `images_patches_index`

Occurrences: 4

Context: ...n the correct order when batched together         images_patches_index = 0         for i, message in enumerate(messages)...

[View in documentation](test_processing_internvl.py_docs.md)

### `input_data`

Occurrences: 2

Context: ...t_name: str,         processor_name: str,         input_data: list[str],     ):         processor = self.get_p...

[View in documentation](test_processing_internvl.py_docs.md)

### `input_ids`

Occurrences: 10

Context: ...n batched inputs to check if the pixel_values and input_ids are reconstructed in the correct order when batch...

[View in documentation](test_processing_internvl.py_docs.md)

### `input_name`

Occurrences: 1

Context: ...h_size: int,         return_tensors: str,         input_name: str,         processor_name: str,         input_...

[View in documentation](test_processing_internvl.py_docs.md)

### `inputs_batched`

Occurrences: 3

Context: ...              }             ],         ]          inputs_batched = processor.apply_chat_template(             mess...

[View in documentation](test_processing_internvl.py_docs.md)

### `inspect`

Occurrences: 3

Context: ...ions and # limitations under the License.  import inspect import shutil import tempfile import unittest  fr...

[View in documentation](test_processing_internvl.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...ch, require_vision from transformers.utils import is_torch_available, is_vision_available  from ...test_processing_com...

[View in documentation](test_processing_internvl.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...rom transformers.utils import is_torch_available, is_vision_available  from ...test_processing_common import ProcessorT...

[View in documentation](test_processing_internvl.py_docs.md)

### `max_length`

Occurrences: 2

Context: ...,             tokenize=True,             padding="max_length",             truncation=True,             return...

[View in documentation](test_processing_internvl.py_docs.md)

### `max_patches`

Occurrences: 1

Context: ...    size={"height": 20, "width": 20},             max_patches=2,             do_rescale=True,             resca...

[View in documentation](test_processing_internvl.py_docs.md)

### `message_thread`

Occurrences: 2

Context: ...nes = 0  # i.e. images + video frames         for message_thread in batch_messages:             for message in mes...

[View in documentation](test_processing_internvl.py_docs.md)

### `num_frames`

Occurrences: 10

Context: ...nsors="pt",             padding=True,             num_frames=8,         )          # Process non batched input...

[View in documentation](test_processing_internvl.py_docs.md)

### `num_image_patches`

Occurrences: 2

Context: ...num_image_tokens"]), 3)          self.assertTrue("num_image_patches" in output)         self.assertEqual(len(output["...

[View in documentation](test_processing_internvl.py_docs.md)

### `num_image_tokens`

Occurrences: 2

Context: ... (300, 100), (500, 30)])         self.assertTrue("num_image_tokens" in output)         self.assertEqual(len(output["...

[View in documentation](test_processing_internvl.py_docs.md)

### `num_pixel_planes`

Occurrences: 4

Context: ...e output length does not equal batch size         num_pixel_planes = 0  # i.e. images + video frames         for mes...

[View in documentation](test_processing_internvl.py_docs.md)

### `out_dict`

Occurrences: 7

Context: ...no more than 2 frames, otherwise too slow         out_dict = processor.apply_chat_template(             batc...

[View in documentation](test_processing_internvl.py_docs.md)

### `out_dict_text`

Occurrences: 4

Context: ...` returns text related inputs in the dict         out_dict_text = processor.apply_chat_template(             batc...

[View in documentation](test_processing_internvl.py_docs.md)

### `out_dict_with_video`

Occurrences: 9

Context: ...      ]         ]          num_frames = 3         out_dict_with_video = processor.apply_chat_template(             mess...

[View in documentation](test_processing_internvl.py_docs.md)

### `padding_side`

Occurrences: 1

Context: ...izer.from_pretrained("OpenGVLab/InternVL3-1B-hf", padding_side="left")         processor_kwargs = cls.prepare_pr...

[View in documentation](test_processing_internvl.py_docs.md)

### `parameterized`

Occurrences: 3

Context: ...port shutil import tempfile import unittest  from parameterized import parameterized  from transformers import Au...

[View in documentation](test_processing_internvl.py_docs.md)

### `pixel_values`

Occurrences: 7

Context: ...lass = InternVLProcessor     videos_input_name = "pixel_values"      @classmethod     def setUpClass(cls):      ...

[View in documentation](test_processing_internvl.py_docs.md)

### `prepare_processor_dict`

Occurrences: 2

Context: ...dding_side="left")         processor_kwargs = cls.prepare_processor_dict()         processor = InternVLProcessor(         ...

[View in documentation](test_processing_internvl.py_docs.md)

### `processor_class`

Occurrences: 3

Context: ...est(ProcessorTesterMixin, unittest.TestCase):     processor_class = InternVLProcessor     videos_input_name = "pixe...

[View in documentation](test_processing_internvl.py_docs.md)

### `processor_kwargs`

Occurrences: 2

Context: ...ab/InternVL3-1B-hf", padding_side="left")         processor_kwargs = cls.prepare_processor_dict()         processor ...

[View in documentation](test_processing_internvl.py_docs.md)

### `processor_name`

Occurrences: 3

Context: ...rn_tensors: str,         input_name: str,         processor_name: str,         input_data: list[str],     ):      ...

[View in documentation](test_processing_internvl.py_docs.md)

### `require_av`

Occurrences: 3

Context: ...LProcessor from transformers.testing_utils import require_av, require_torch, require_vision from transformers....

[View in documentation](test_processing_internvl.py_docs.md)

### `require_torch`

Occurrences: 5

Context: ...rom transformers.testing_utils import require_av, require_torch, require_vision from transformers.utils import is...

[View in documentation](test_processing_internvl.py_docs.md)

### `require_vision`

Occurrences: 2

Context: ...s.testing_utils import require_av, require_torch, require_vision from transformers.utils import is_torch_available...

[View in documentation](test_processing_internvl.py_docs.md)

### `rescale_factor`

Occurrences: 2

Context: ...tches=2,             do_rescale=True,             rescale_factor=1 / 255,             do_normalize=True,          ...

[View in documentation](test_processing_internvl.py_docs.md)

### `return_dict`

Occurrences: 9

Context: ...ompt=True,             tokenize=True,             return_dict=True,             return_tensors="pt",           ...

[View in documentation](test_processing_internvl.py_docs.md)

### `return_tensors`

Occurrences: 12

Context: ...e=True,             return_dict=True,             return_tensors="pt",             padding=True,             num_f...

[View in documentation](test_processing_internvl.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ...  **processor_kwargs,         )         processor.save_pretrained(cls.tmpdirname)         cls.image_token = process...

[View in documentation](test_processing_internvl.py_docs.md)

### `setUpClass`

Occurrences: 1

Context: ...t_name = "pixel_values"      @classmethod     def setUpClass(cls):         cls.tmpdirname = tempfile.mkdtemp()...

[View in documentation](test_processing_internvl.py_docs.md)

### `shutil`

Occurrences: 2

Context: ...tations under the License.  import inspect import shutil import tempfile import unittest  from parameteriz...

[View in documentation](test_processing_internvl.py_docs.md)

### `tearDownClass`

Occurrences: 1

Context: ...f.tmpdirname, **kwargs)      @classmethod     def tearDownClass(cls):         shutil.rmtree(cls.tmpdirname, ignor...

[View in documentation](test_processing_internvl.py_docs.md)

### `tempfile`

Occurrences: 2

Context: ...the License.  import inspect import shutil import tempfile import unittest  from parameterized import parame...

[View in documentation](test_processing_internvl.py_docs.md)

### `test_apply_chat_template_video_frame_sampling`

Occurrences: 1

Context: ...pe[0]      @require_torch     @require_av     def test_apply_chat_template_video_frame_sampling(self):         processor = self.get_processor()  ...

[View in documentation](test_processing_internvl.py_docs.md)

### `test_frames_binding`

Occurrences: 1

Context: ...d.expand([(1,), (2,)])     @require_torch     def test_frames_binding(self, batch_size: int):         texts = [        ...

[View in documentation](test_processing_internvl.py_docs.md)

### `test_get_num_vision_tokens`

Occurrences: 2

Context: ...ls.llava.test_processing_llava.LlavaProcessorTest.test_get_num_vision_tokens     def test_get_num_vision_tokens(self):        ...

[View in documentation](test_processing_internvl.py_docs.md)

### `test_process_interleaved_images_videos`

Occurrences: 1

Context: ...), 3)      @require_av     @require_torch     def test_process_interleaved_images_videos(self):         processor = self.get_processor()  ...

[View in documentation](test_processing_internvl.py_docs.md)

### `test_processing_common`

Occurrences: 1

Context: ... is_torch_available, is_vision_available  from ...test_processing_common import ProcessorTesterMixin, url_to_local_path   ...

[View in documentation](test_processing_internvl.py_docs.md)

### `test_processing_llava`

Occurrences: 1

Context: ...rrors=True)      # Copied from tests.models.llava.test_processing_llava.LlavaProcessorTest.test_get_num_vision_tokens    ...

[View in documentation](test_processing_internvl.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...utoTokenizer, InternVLProcessor from transformers.testing_utils import require_av, require_torch, require_vision ...

[View in documentation](test_processing_internvl.py_docs.md)

### `tests.models.llava.test_processing_llava.LlavaProcessorTest.test_get_num_vision_tokens`

Occurrences: 1

Context: ...mpdirname, ignore_errors=True)      # Copied from tests.models.llava.test_processing_llava.LlavaProcessorTest.test_get_num_vision_tokens     def test_get_num_vision_tokens(self):        ...

[View in documentation](test_processing_internvl.py_docs.md)

### `tiny_video`

Occurrences: 1

Context: ...asets/raushan-testing-hf/videos-test/resolve/main/tiny_video.mp4"                             ),              ...

[View in documentation](test_processing_internvl.py_docs.md)

### `tok_output`

Occurrences: 2

Context: ...):             add_special_tokens = False         tok_output = processor.tokenizer(formatted_prompt, return_te...

[View in documentation](test_processing_internvl.py_docs.md)

### `torch`

Occurrences: 6

Context: ..._local_path   if is_torch_available():     import torch   if is_vision_available():     from transformers...

[View in documentation](test_processing_internvl.py_docs.md)

### `transformers`

Occurrences: 6

Context: ...st  from parameterized import parameterized  from transformers import AutoProcessor, AutoTokenizer, InternVLProc...

[View in documentation](test_processing_internvl.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...oProcessor, AutoTokenizer, InternVLProcessor from transformers.testing_utils import require_av, require_torch, require_vision ...

[View in documentation](test_processing_internvl.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...rt require_av, require_torch, require_vision from transformers.utils import is_torch_available, is_vision_available  f...

[View in documentation](test_processing_internvl.py_docs.md)

### `unittest`

Occurrences: 2

Context: ...port inspect import shutil import tempfile import unittest  from parameterized import parameterized  from tr...

[View in documentation](test_processing_internvl.py_docs.md)

### `url_to_local_path`

Occurrences: 8

Context: ...st_processing_common import ProcessorTesterMixin, url_to_local_path   if is_torch_available():     import torch   if ...

[View in documentation](test_processing_internvl.py_docs.md)

### `video_processor`

Occurrences: 4

Context: ...           do_convert_rgb=True,         )         video_processor = InternVLVideoProcessor(             do_resize=T...

[View in documentation](test_processing_internvl.py_docs.md)

### `video_token`

Occurrences: 2

Context: ...s.image_token = processor.image_token         cls.video_token = processor.video_token      @staticmethod     de...

[View in documentation](test_processing_internvl.py_docs.md)

### `videos_input_name`

Occurrences: 9

Context: ...ase):     processor_class = InternVLProcessor     videos_input_name = "pixel_values"      @classmethod     def setUpC...

[View in documentation](test_processing_internvl.py_docs.md)

### `videos_kwargs`

Occurrences: 1

Context: ...          videos=videos[:batch_size],             videos_kwargs={"size": (448, 448)},         )          actual_n...

[View in documentation](test_processing_internvl.py_docs.md)

