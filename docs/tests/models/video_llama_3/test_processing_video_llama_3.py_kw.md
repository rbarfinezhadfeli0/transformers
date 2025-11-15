# Keywords: test_processing_video_llama_3.py

**File**: `tests/models/video_llama_3/test_processing_video_llama_3.py`
**Keywords extracted**: 105

---

## Keyword Index

### `AutoProcessor`

Occurrences: 5

Context: ...t from PIL import Image  from transformers import AutoProcessor, Qwen2Tokenizer from transformers.testing_utils i...

[View in documentation](test_processing_video_llama_3.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 the HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_processing_video_llama_3.py_docs.md)

### `Image`

Occurrences: 3

Context: ... import numpy as np import pytest from PIL import Image  from transformers import AutoProcessor, Qwen2Tok...

[View in documentation](test_processing_video_llama_3.py_docs.md)

### `LlavaProcessorTest`

Occurrences: 1

Context: ...ied from tests.models.llava.test_processing_llava.LlavaProcessorTest.test_get_num_vision_tokens     def test_get_num_v...

[View in documentation](test_processing_video_llama_3.py_docs.md)

### `ProcessorTesterMixin`

Occurrences: 2

Context: ..._available  from ...test_processing_common import ProcessorTesterMixin   if is_vision_available():     from transformers...

[View in documentation](test_processing_video_llama_3.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...lama3ProcessorTest(ProcessorTesterMixin, unittest.TestCase):     processor_class = VideoLlama3Processor     ...

[View in documentation](test_processing_video_llama_3.py_docs.md)

### `TypeError`

Occurrences: 1

Context: ...when no text is passed         with pytest.raises(TypeError):             processor(images=image_input)      ...

[View in documentation](test_processing_video_llama_3.py_docs.md)

### `ValueError`

Occurrences: 5

Context: ...)[0]         if batch_size < 1:             raise ValueError("batch_size must be greater than 0")         retu...

[View in documentation](test_processing_video_llama_3.py_docs.md)

### `VideoLlama3ImageProcessor`

Occurrences: 2

Context: ...ion_available():         from transformers import VideoLlama3ImageProcessor, VideoLlama3VideoProcessor  if is_torch_available...

[View in documentation](test_processing_video_llama_3.py_docs.md)

### `VideoLlama3Processor`

Occurrences: 7

Context: ..._vision_available():     from transformers import VideoLlama3Processor      if is_torchvision_available():         from ...

[View in documentation](test_processing_video_llama_3.py_docs.md)

### `VideoLlama3ProcessorTest`

Occurrences: 1

Context: ..._vision @require_torch @require_torchvision class VideoLlama3ProcessorTest(ProcessorTesterMixin, unittest.TestCase):     pro...

[View in documentation](test_processing_video_llama_3.py_docs.md)

### `_test_apply_chat_template`

Occurrences: 1

Context: ...nput)      @require_torch     @require_av     def _test_apply_chat_template(         self,         modality: str,         bat...

[View in documentation](test_processing_video_llama_3.py_docs.md)

### `add_generation_prompt`

Occurrences: 14

Context: ...t = processor.apply_chat_template(batch_messages, add_generation_prompt=True, tokenize=False)         self.assertEqual(le...

[View in documentation](test_processing_video_llama_3.py_docs.md)

### `add_special_tokens`

Occurrences: 4

Context: ..., return_tensors=return_tensors         )         add_special_tokens = True         if processor.tokenizer.bos_token i...

[View in documentation](test_processing_video_llama_3.py_docs.md)

### `apply_chat_template`

Occurrences: 14

Context: ...n be applied         formatted_prompt = processor.apply_chat_template(batch_messages, add_generation_prompt=True, token...

[View in documentation](test_processing_video_llama_3.py_docs.md)

### `attention_mask`

Occurrences: 5

Context: ...(             list(inputs.keys()), ["input_ids", "attention_mask", "pixel_values", "image_grid_thw", "image_merge_...

[View in documentation](test_processing_video_llama_3.py_docs.md)

### `batch_messages`

Occurrences: 8

Context: ... not present in {self.processor_class}")          batch_messages = [             [                 {              ...

[View in documentation](test_processing_video_llama_3.py_docs.md)

### `batch_size`

Occurrences: 16

Context: ...require_vision     def prepare_image_inputs(self, batch_size: int | None = None):         """This function pre...

[View in documentation](test_processing_video_llama_3.py_docs.md)

### `bos_token`

Occurrences: 2

Context: ...cial_tokens = True         if processor.tokenizer.bos_token is not None and formatted_prompt[0].startswith(pr...

[View in documentation](test_processing_video_llama_3.py_docs.md)

### `chat_template`

Occurrences: 2

Context: ...essor = self.get_processor()         if processor.chat_template is None:             self.skipTest("Processor has...

[View in documentation](test_processing_video_llama_3.py_docs.md)

### `do_sample_frames`

Occurrences: 2

Context: ...ames from a list of images is not supported! Set `do_sample_frames=False`"         ):             out_dict_with_vide...

[View in documentation](test_processing_video_llama_3.py_docs.md)

### `expected_output`

Occurrences: 4

Context: ...ecial_tokens=add_special_tokens         )         expected_output = tok_output.input_ids         self.assertListEqu...

[View in documentation](test_processing_video_llama_3.py_docs.md)

### `expected_video_token_count`

Occurrences: 3

Context: ...o token count based on video_grid_thw             expected_video_token_count = 0             for thw in out_dict["video_grid_t...

[View in documentation](test_processing_video_llama_3.py_docs.md)

### `formatted_prompt`

Occurrences: 7

Context: ...         # Test that jinja can be applied         formatted_prompt = processor.apply_chat_template(batch_messages, a...

[View in documentation](test_processing_video_llama_3.py_docs.md)

### `formatted_prompt_tokenized`

Occurrences: 4

Context: ...y with `self.tokenizer` gives same output         formatted_prompt_tokenized = processor.apply_chat_template(             batc...

[View in documentation](test_processing_video_llama_3.py_docs.md)

### `from_pretrained`

Occurrences: 6

Context: ...kdtemp()         processor = VideoLlama3Processor.from_pretrained(             "lkhl/VideoLLaMA3-2B-Image-HF", patc...

[View in documentation](test_processing_video_llama_3.py_docs.md)

### `get_attributes`

Occurrences: 1

Context: ...    if processor_name not in self.processor_class.get_attributes():             self.skipTest(f"{processor_name} a...

[View in documentation](test_processing_video_llama_3.py_docs.md)

### `get_image_processor`

Occurrences: 4

Context: ...ned(self.tmpdirname, **kwargs).tokenizer      def get_image_processor(self, **kwargs):         return AutoProcessor.fro...

[View in documentation](test_processing_video_llama_3.py_docs.md)

### `get_processor`

Occurrences: 6

Context: ...lf.tmpdirname, **kwargs).video_processor      def get_processor(self, **kwargs):         return AutoProcessor.fro...

[View in documentation](test_processing_video_llama_3.py_docs.md)

### `get_tokenizer`

Occurrences: 4

Context: ... cls.image_token = processor.image_token      def get_tokenizer(self, **kwargs):         return AutoProcessor.fro...

[View in documentation](test_processing_video_llama_3.py_docs.md)

### `get_video_processor`

Occurrences: 4

Context: ...lf.tmpdirname, **kwargs).image_processor      def get_video_processor(self, **kwargs):         return AutoProcessor.fro...

[View in documentation](test_processing_video_llama_3.py_docs.md)

### `get_vocab`

Occurrences: 2

Context: ...se)          self.assertEqual(processor.tokenizer.get_vocab(), tokenizer.get_vocab())         self.assertEqua...

[View in documentation](test_processing_video_llama_3.py_docs.md)

### `ignore_errors`

Occurrences: 1

Context: ...Class(cls):         shutil.rmtree(cls.tmpdirname, ignore_errors=True)      @require_vision     def prepare_image_...

[View in documentation](test_processing_video_llama_3.py_docs.md)

### `image_grid_thw`

Occurrences: 1

Context: ... ["input_ids", "attention_mask", "pixel_values", "image_grid_thw", "image_merge_sizes"]         )          # test ...

[View in documentation](test_processing_video_llama_3.py_docs.md)

### `image_input`

Occurrences: 12

Context: ...ideo_processor=video_processor         )          image_input = self.prepare_image_inputs()          input_imag...

[View in documentation](test_processing_video_llama_3.py_docs.md)

### `image_inputs`

Occurrences: 4

Context: ...his function prepares a list of PIL images"""     image_inputs = [np.random.randint(255, size=(3, 15, 50), dtype...

[View in documentation](test_processing_video_llama_3.py_docs.md)

### `image_merge_sizes`

Occurrences: 1

Context: ...tention_mask", "pixel_values", "image_grid_thw", "image_merge_sizes"]         )          # test if it raises when no ...

[View in documentation](test_processing_video_llama_3.py_docs.md)

### `image_processor`

Occurrences: 14

Context: ...cessor.from_pretrained(self.tmpdirname, **kwargs).image_processor      def get_video_processor(self, **kwargs):    ...

[View in documentation](test_processing_video_llama_3.py_docs.md)

### `image_sizes`

Occurrences: 1

Context: ...    output = processor._get_num_multimodal_tokens(image_sizes=[(100, 100), (300, 100), (500, 30)])         self...

[View in documentation](test_processing_video_llama_3.py_docs.md)

### `image_token`

Occurrences: 2

Context: ...essor.save_pretrained(cls.tmpdirname)         cls.image_token = processor.image_token      def get_tokenizer(se...

[View in documentation](test_processing_video_llama_3.py_docs.md)

### `images_input_name`

Occurrences: 2

Context: ...ensors="pt")         self.assertEqual(inputs[self.images_input_name].shape[0], 52)         inputs = processor(text=in...

[View in documentation](test_processing_video_llama_3.py_docs.md)

### `input_data`

Occurrences: 2

Context: ...t_name: str,         processor_name: str,         input_data: list[str],     ):         processor = self.get_p...

[View in documentation](test_processing_video_llama_3.py_docs.md)

### `input_ids`

Occurrences: 7

Context: ...sertListEqual(             list(inputs.keys()), ["input_ids", "attention_mask", "pixel_values", "image_grid_t...

[View in documentation](test_processing_video_llama_3.py_docs.md)

### `input_image_proc`

Occurrences: 3

Context: ...mage_input = self.prepare_image_inputs()          input_image_proc = image_processor(image_input, return_tensors="pt...

[View in documentation](test_processing_video_llama_3.py_docs.md)

### `input_name`

Occurrences: 5

Context: ...h_size: int,         return_tensors: str,         input_name: str,         processor_name: str,         input_...

[View in documentation](test_processing_video_llama_3.py_docs.md)

### `input_processor`

Occurrences: 2

Context: ...ocessor(image_input, return_tensors="pt")         input_processor = processor(images=image_input, text="dummy", ret...

[View in documentation](test_processing_video_llama_3.py_docs.md)

### `input_str`

Occurrences: 8

Context: ...ideo_processor=video_processor         )          input_str = "lower newer"         image_input = self.prepar...

[View in documentation](test_processing_video_llama_3.py_docs.md)

### `inspect`

Occurrences: 3

Context: ...ions and # limitations under the License.  import inspect import shutil import tempfile import unittest  im...

[View in documentation](test_processing_video_llama_3.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...on, require_vision from transformers.utils import is_torch_available, is_torchvision_available, is_vision_available  f...

[View in documentation](test_processing_video_llama_3.py_docs.md)

### `is_torchvision_available`

Occurrences: 2

Context: ...rom transformers.utils import is_torch_available, is_torchvision_available, is_vision_available  from ...test_processing_com...

[View in documentation](test_processing_video_llama_3.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...ort is_torch_available, is_torchvision_available, is_vision_available  from ...test_processing_common import ProcessorT...

[View in documentation](test_processing_video_llama_3.py_docs.md)

### `max_length`

Occurrences: 3

Context: ...,             tokenize=True,             padding="max_length",             truncation=True,             return...

[View in documentation](test_processing_video_llama_3.py_docs.md)

### `max_pixels`

Occurrences: 2

Context: ...    "lkhl/VideoLLaMA3-2B-Image-HF", patch_size=4, max_pixels=56 * 56, min_pixels=28 * 28         )         pro...

[View in documentation](test_processing_video_llama_3.py_docs.md)

### `min_pixels`

Occurrences: 1

Context: ...3-2B-Image-HF", patch_size=4, max_pixels=56 * 56, min_pixels=28 * 28         )         processor.save_pretrain...

[View in documentation](test_processing_video_llama_3.py_docs.md)

### `mm_len`

Occurrences: 3

Context: ...ken_count += thw[0] * thw[1] * thw[2]             mm_len = expected_video_token_count         else:       ...

[View in documentation](test_processing_video_llama_3.py_docs.md)

### `num_frames`

Occurrences: 8

Context: ...       return_tensors=return_tensors,             num_frames=2,  # by default no more than 2 frames, otherwise...

[View in documentation](test_processing_video_llama_3.py_docs.md)

### `num_image_patches`

Occurrences: 2

Context: ...num_image_tokens"]), 3)          self.assertTrue("num_image_patches" in output)         self.assertEqual(len(output["...

[View in documentation](test_processing_video_llama_3.py_docs.md)

### `num_image_tokens`

Occurrences: 2

Context: ... (300, 100), (500, 30)])         self.assertTrue("num_image_tokens" in output)         self.assertEqual(len(output["...

[View in documentation](test_processing_video_llama_3.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...rt shutil import tempfile import unittest  import numpy as np import pytest from PIL import Image  from t...

[View in documentation](test_processing_video_llama_3.py_docs.md)

### `out_dict`

Occurrences: 10

Context: ...nt"][0], {"type": modality, "url": url}]          out_dict = processor.apply_chat_template(             batc...

[View in documentation](test_processing_video_llama_3.py_docs.md)

### `out_dict_text`

Occurrences: 4

Context: ...` returns text related inputs in the dict         out_dict_text = processor.apply_chat_template(             batc...

[View in documentation](test_processing_video_llama_3.py_docs.md)

### `out_dict_with_video`

Occurrences: 14

Context: ...MB.mp4",         }         num_frames = 3         out_dict_with_video = processor.apply_chat_template(             mess...

[View in documentation](test_processing_video_llama_3.py_docs.md)

### `patch_size`

Occurrences: 1

Context: ...ined(             "lkhl/VideoLLaMA3-2B-Image-HF", patch_size=4, max_pixels=56 * 56, min_pixels=28 * 28        ...

[View in documentation](test_processing_video_llama_3.py_docs.md)

### `pixel_values`

Occurrences: 1

Context: ...(inputs.keys()), ["input_ids", "attention_mask", "pixel_values", "image_grid_thw", "image_merge_sizes"]         ...

[View in documentation](test_processing_video_llama_3.py_docs.md)

### `prepare_image_inputs`

Occurrences: 8

Context: ...  if is_torch_available():     import torch   def prepare_image_inputs():     """This function prepares a list of PIL im...

[View in documentation](test_processing_video_llama_3.py_docs.md)

### `prepare_text_inputs`

Occurrences: 2

Context: ...typed_kwargs(processor)          input_str = self.prepare_text_inputs()         image_input = self.prepare_image_inputs...

[View in documentation](test_processing_video_llama_3.py_docs.md)

### `processor_class`

Occurrences: 3

Context: ...est(ProcessorTesterMixin, unittest.TestCase):     processor_class = VideoLlama3Processor      @classmethod     def ...

[View in documentation](test_processing_video_llama_3.py_docs.md)

### `processor_name`

Occurrences: 3

Context: ...rn_tensors: str,         input_name: str,         processor_name: str,         input_data: list[str],     ):      ...

[View in documentation](test_processing_video_llama_3.py_docs.md)

### `pytest`

Occurrences: 3

Context: ...mpfile import unittest  import numpy as np import pytest from PIL import Image  from transformers import A...

[View in documentation](test_processing_video_llama_3.py_docs.md)

### `require_av`

Occurrences: 3

Context: ...2Tokenizer from transformers.testing_utils import require_av, require_torch, require_torchvision, require_visi...

[View in documentation](test_processing_video_llama_3.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ...rom transformers.testing_utils import require_av, require_torch, require_torchvision, require_vision from transfo...

[View in documentation](test_processing_video_llama_3.py_docs.md)

### `require_torchvision`

Occurrences: 2

Context: ...s.testing_utils import require_av, require_torch, require_torchvision, require_vision from transformers.utils import is...

[View in documentation](test_processing_video_llama_3.py_docs.md)

### `require_vision`

Occurrences: 3

Context: ...t require_av, require_torch, require_torchvision, require_vision from transformers.utils import is_torch_available...

[View in documentation](test_processing_video_llama_3.py_docs.md)

### `return_dict`

Occurrences: 11

Context: ...enized_prompt_100[0]), 100)          # Test that `return_dict=True` returns text related inputs in the dict    ...

[View in documentation](test_processing_video_llama_3.py_docs.md)

### `return_tensor_to_type`

Occurrences: 2

Context: ...Equal(len(out_dict[input_name]), mm_len)          return_tensor_to_type = {"pt": torch.Tensor, "np": np.ndarray, None: li...

[View in documentation](test_processing_video_llama_3.py_docs.md)

### `return_tensors`

Occurrences: 19

Context: ...  input_image_proc = image_processor(image_input, return_tensors="pt")         input_processor = processor(images=...

[View in documentation](test_processing_video_llama_3.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...6, min_pixels=28 * 28         )         processor.save_pretrained(cls.tmpdirname)         cls.image_token = process...

[View in documentation](test_processing_video_llama_3.py_docs.md)

### `setUpClass`

Occurrences: 1

Context: ... = VideoLlama3Processor      @classmethod     def setUpClass(cls):         cls.tmpdirname = tempfile.mkdtemp()...

[View in documentation](test_processing_video_llama_3.py_docs.md)

### `shutil`

Occurrences: 2

Context: ...tations under the License.  import inspect import shutil import tempfile import unittest  import numpy as ...

[View in documentation](test_processing_video_llama_3.py_docs.md)

### `skip_processor_without_typed_kwargs`

Occurrences: 1

Context: ...    processor = self.get_processor()         self.skip_processor_without_typed_kwargs(processor)          input_str = self.prepare_text...

[View in documentation](test_processing_video_llama_3.py_docs.md)

### `tearDownClass`

Occurrences: 1

Context: ...f.tmpdirname, **kwargs)      @classmethod     def tearDownClass(cls):         shutil.rmtree(cls.tmpdirname, ignor...

[View in documentation](test_processing_video_llama_3.py_docs.md)

### `tempfile`

Occurrences: 2

Context: ...the License.  import inspect import shutil import tempfile import unittest  import numpy as np import pytest...

[View in documentation](test_processing_video_llama_3.py_docs.md)

### `test_apply_chat_template_video_frame_sampling`

Occurrences: 1

Context: ...to_type[return_tensors])      @require_av     def test_apply_chat_template_video_frame_sampling(self):         processor = self.get_processor()  ...

[View in documentation](test_processing_video_llama_3.py_docs.md)

### `test_get_num_vision_tokens`

Occurrences: 2

Context: ...ls.llava.test_processing_llava.LlavaProcessorTest.test_get_num_vision_tokens     def test_get_num_vision_tokens(self):        ...

[View in documentation](test_processing_video_llama_3.py_docs.md)

### `test_image_processor`

Occurrences: 1

Context: ...eo_processor, VideoLlama3VideoProcessor)      def test_image_processor(self):         image_processor = self.get_image_p...

[View in documentation](test_processing_video_llama_3.py_docs.md)

### `test_kwargs_overrides_custom_image_processor_kwargs`

Occurrences: 1

Context: ...    do_sample_frames=True,             )      def test_kwargs_overrides_custom_image_processor_kwargs(self):         processor = self.get_processor()  ...

[View in documentation](test_processing_video_llama_3.py_docs.md)

### `test_processing_common`

Occurrences: 1

Context: ...rchvision_available, is_vision_available  from ...test_processing_common import ProcessorTesterMixin   if is_vision_availa...

[View in documentation](test_processing_video_llama_3.py_docs.md)

### `test_processing_llava`

Occurrences: 1

Context: ... batch_size      # Copied from tests.models.llava.test_processing_llava.LlavaProcessorTest.test_get_num_vision_tokens    ...

[View in documentation](test_processing_video_llama_3.py_docs.md)

### `test_processor`

Occurrences: 1

Context: ... input_processor[key].sum(), delta=1e-2)      def test_processor(self):         image_processor = self.get_image_p...

[View in documentation](test_processing_video_llama_3.py_docs.md)

### `test_save_load_pretrained_default`

Occurrences: 1

Context: ...ual(len(output["num_image_patches"]), 3)      def test_save_load_pretrained_default(self):         tokenizer = self.get_tokenizer()  ...

[View in documentation](test_processing_video_llama_3.py_docs.md)

### `test_special_mm_token_truncation`

Occurrences: 1

Context: ...ts[self.images_input_name].shape[0], 52)      def test_special_mm_token_truncation(self):         """Tests that special vision token...

[View in documentation](test_processing_video_llama_3.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...t AutoProcessor, Qwen2Tokenizer from transformers.testing_utils import require_av, require_torch, require_torchvi...

[View in documentation](test_processing_video_llama_3.py_docs.md)

### `tests.models.llava.test_processing_llava.LlavaProcessorTest.test_get_num_vision_tokens`

Occurrences: 1

Context: ...re_image_inputs() * batch_size      # Copied from tests.models.llava.test_processing_llava.LlavaProcessorTest.test_get_num_vision_tokens     def test_get_num_vision_tokens(self):        ...

[View in documentation](test_processing_video_llama_3.py_docs.md)

### `to_json_string`

Occurrences: 2

Context: ...       self.assertEqual(processor.image_processor.to_json_string(), image_processor.to_json_string())         self...

[View in documentation](test_processing_video_llama_3.py_docs.md)

### `tok_output`

Occurrences: 2

Context: ...):             add_special_tokens = False         tok_output = processor.tokenizer(             formatted_prom...

[View in documentation](test_processing_video_llama_3.py_docs.md)

### `torch`

Occurrences: 2

Context: ...deoProcessor  if is_torch_available():     import torch   def prepare_image_inputs():     """This functio...

[View in documentation](test_processing_video_llama_3.py_docs.md)

### `transformers`

Occurrences: 5

Context: ...y as np import pytest from PIL import Image  from transformers import AutoProcessor, Qwen2Tokenizer from transfo...

[View in documentation](test_processing_video_llama_3.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...formers import AutoProcessor, Qwen2Tokenizer from transformers.testing_utils import require_av, require_torch, require_torchvi...

[View in documentation](test_processing_video_llama_3.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...e_torch, require_torchvision, require_vision from transformers.utils import is_torch_available, is_torchvision_availab...

[View in documentation](test_processing_video_llama_3.py_docs.md)

### `unittest`

Occurrences: 2

Context: ...port inspect import shutil import tempfile import unittest  import numpy as np import pytest from PIL import...

[View in documentation](test_processing_video_llama_3.py_docs.md)

### `use_fast`

Occurrences: 1

Context: ...oLlama3Processor.from_pretrained(self.tmpdirname, use_fast=False)          self.assertEqual(processor.tokeni...

[View in documentation](test_processing_video_llama_3.py_docs.md)

### `video_grid_thw`

Occurrences: 2

Context: ...ls, calculate expected video token count based on video_grid_thw             expected_video_token_count = 0       ...

[View in documentation](test_processing_video_llama_3.py_docs.md)

### `video_processor`

Occurrences: 11

Context: ...cessor.from_pretrained(self.tmpdirname, **kwargs).video_processor      def get_processor(self, **kwargs):         r...

[View in documentation](test_processing_video_llama_3.py_docs.md)

### `videos_input_name`

Occurrences: 8

Context: ...um_frames,         )         self.assertTrue(self.videos_input_name in out_dict_with_video)         self.assertEqual(...

[View in documentation](test_processing_video_llama_3.py_docs.md)

