# Keywords: test_processing_qwen3_vl.py

**File**: `tests/models/qwen3_vl/test_processing_qwen3_vl.py`
**Keywords extracted**: 110

---

## Keyword Index

### `AutoProcessor`

Occurrences: 5

Context: ...mpy as np import pytest  from transformers import AutoProcessor, Qwen2TokenizerFast from transformers.testing_uti...

[View in documentation](test_processing_qwen3_vl.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2025 The Qwen Team and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_processing_qwen3_vl.py_docs.md)

### `LlavaProcessorTest`

Occurrences: 1

Context: ...ied from tests.models.llava.test_processing_llava.LlavaProcessorTest.test_get_num_vision_tokens     def test_get_num_v...

[View in documentation](test_processing_qwen3_vl.py_docs.md)

### `ProcessorTesterMixin`

Occurrences: 2

Context: ..._available  from ...test_processing_common import ProcessorTesterMixin   if is_vision_available():     from transformers...

[View in documentation](test_processing_qwen3_vl.py_docs.md)

### `Qwen2VLImageProcessorFast`

Occurrences: 2

Context: ..._vision_available():     from transformers import Qwen2VLImageProcessorFast, Qwen3VLProcessor  if is_torch_available():     i...

[View in documentation](test_processing_qwen3_vl.py_docs.md)

### `Qwen3VLProcessorTest`

Occurrences: 1

Context: ..._vision @require_torch @require_torchvision class Qwen3VLProcessorTest(ProcessorTesterMixin, unittest.TestCase):     pro...

[View in documentation](test_processing_qwen3_vl.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...en3VLProcessorTest(ProcessorTesterMixin, unittest.TestCase):     processor_class = Qwen3VLProcessor      @cl...

[View in documentation](test_processing_qwen3_vl.py_docs.md)

### `TypeError`

Occurrences: 1

Context: ...when no text is passed         with pytest.raises(TypeError):             processor(images=image_input)      ...

[View in documentation](test_processing_qwen3_vl.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...hen no input is passed         with pytest.raises(ValueError):             processor()          # test if it r...

[View in documentation](test_processing_qwen3_vl.py_docs.md)

### `_test_apply_chat_template`

Occurrences: 1

Context: ...mes))      @require_torch     @require_av     def _test_apply_chat_template(         self,         modality: str,         bat...

[View in documentation](test_processing_qwen3_vl.py_docs.md)

### `add_generation_prompt`

Occurrences: 13

Context: ...t = processor.apply_chat_template(batch_messages, add_generation_prompt=True, tokenize=False)         self.assertEqual(le...

[View in documentation](test_processing_qwen3_vl.py_docs.md)

### `add_special_tokens`

Occurrences: 4

Context: ..., return_tensors=return_tensors         )         add_special_tokens = True         if processor.tokenizer.bos_token i...

[View in documentation](test_processing_qwen3_vl.py_docs.md)

### `apply_chat_template`

Occurrences: 13

Context: ...n be applied         formatted_prompt = processor.apply_chat_template(batch_messages, add_generation_prompt=True, token...

[View in documentation](test_processing_qwen3_vl.py_docs.md)

### `attention_mask`

Occurrences: 5

Context: ...  list(inputs.keys()),             ["input_ids", "attention_mask", "pixel_values", "image_grid_thw"],         )   ...

[View in documentation](test_processing_qwen3_vl.py_docs.md)

### `batch_messages`

Occurrences: 8

Context: ... not present in {self.processor_class}")          batch_messages = [             [                 {              ...

[View in documentation](test_processing_qwen3_vl.py_docs.md)

### `batch_size`

Occurrences: 9

Context: ...ate(         self,         modality: str,         batch_size: int,         return_tensors: str,         input_...

[View in documentation](test_processing_qwen3_vl.py_docs.md)

### `bos_token`

Occurrences: 2

Context: ...cial_tokens = True         if processor.tokenizer.bos_token is not None and formatted_prompt[0].startswith(pr...

[View in documentation](test_processing_qwen3_vl.py_docs.md)

### `chat_template`

Occurrences: 2

Context: ...essor = self.get_processor()         if processor.chat_template is None:             self.skipTest("Processor has...

[View in documentation](test_processing_qwen3_vl.py_docs.md)

### `do_sample_frames`

Occurrences: 2

Context: ...s = processor(**inputs_dict, return_tensors="pt", do_sample_frames=False)          self.assertSetEqual(set(inputs.ke...

[View in documentation](test_processing_qwen3_vl.py_docs.md)

### `expected_output`

Occurrences: 4

Context: ...ecial_tokens=add_special_tokens         )         expected_output = tok_output.input_ids         self.assertListEqu...

[View in documentation](test_processing_qwen3_vl.py_docs.md)

### `expected_video_token_count`

Occurrences: 3

Context: ...o token count based on video_grid_thw             expected_video_token_count = 0             for thw in out_dict["video_grid_t...

[View in documentation](test_processing_qwen3_vl.py_docs.md)

### `formatted_prompt`

Occurrences: 7

Context: ...         # Test that jinja can be applied         formatted_prompt = processor.apply_chat_template(batch_messages, a...

[View in documentation](test_processing_qwen3_vl.py_docs.md)

### `formatted_prompt_tokenized`

Occurrences: 4

Context: ...y with `self.tokenizer` gives same output         formatted_prompt_tokenized = processor.apply_chat_template(             batc...

[View in documentation](test_processing_qwen3_vl.py_docs.md)

### `from_pretrained`

Occurrences: 6

Context: ...le.mkdtemp()         processor = Qwen3VLProcessor.from_pretrained(             "Qwen/Qwen3-VL-235B-A22B-Instruct", ...

[View in documentation](test_processing_qwen3_vl.py_docs.md)

### `get_attributes`

Occurrences: 1

Context: ...    if processor_name not in self.processor_class.get_attributes():             self.skipTest(f"{processor_name} a...

[View in documentation](test_processing_qwen3_vl.py_docs.md)

### `get_image_processor`

Occurrences: 4

Context: ...ned(self.tmpdirname, **kwargs).tokenizer      def get_image_processor(self, **kwargs):         return AutoProcessor.fro...

[View in documentation](test_processing_qwen3_vl.py_docs.md)

### `get_processor`

Occurrences: 6

Context: ...lf.tmpdirname, **kwargs).video_processor      def get_processor(self, **kwargs):         return AutoProcessor.fro...

[View in documentation](test_processing_qwen3_vl.py_docs.md)

### `get_tokenizer`

Occurrences: 4

Context: ... cls.image_token = processor.image_token      def get_tokenizer(self, **kwargs):         return AutoProcessor.fro...

[View in documentation](test_processing_qwen3_vl.py_docs.md)

### `get_video_processor`

Occurrences: 4

Context: ...lf.tmpdirname, **kwargs).image_processor      def get_video_processor(self, **kwargs):         return AutoProcessor.fro...

[View in documentation](test_processing_qwen3_vl.py_docs.md)

### `get_vocab`

Occurrences: 2

Context: ...ue)          self.assertEqual(processor.tokenizer.get_vocab(), tokenizer.get_vocab())         self.assertEqua...

[View in documentation](test_processing_qwen3_vl.py_docs.md)

### `ignore_errors`

Occurrences: 1

Context: ...Class(cls):         shutil.rmtree(cls.tmpdirname, ignore_errors=True)      # Copied from tests.models.llava.test_...

[View in documentation](test_processing_qwen3_vl.py_docs.md)

### `image`

Occurrences: 3

Context: ...     text = self.prepare_text_inputs(modalities=["image", "video"])         image_input = self.prepare_im...

[View in documentation](test_processing_qwen3_vl.py_docs.md)

### `image_grid_thw`

Occurrences: 1

Context: ... ["input_ids", "attention_mask", "pixel_values", "image_grid_thw"],         )          # test if it raises when no...

[View in documentation](test_processing_qwen3_vl.py_docs.md)

### `image_input`

Occurrences: 11

Context: ...ideo_processor=video_processor         )          image_input = self.prepare_image_inputs()          input_imag...

[View in documentation](test_processing_qwen3_vl.py_docs.md)

### `image_processor`

Occurrences: 14

Context: ...cessor.from_pretrained(self.tmpdirname, **kwargs).image_processor      def get_video_processor(self, **kwargs):    ...

[View in documentation](test_processing_qwen3_vl.py_docs.md)

### `image_sizes`

Occurrences: 1

Context: ...    output = processor._get_num_multimodal_tokens(image_sizes=[(100, 100), (300, 100), (500, 30)])         self...

[View in documentation](test_processing_qwen3_vl.py_docs.md)

### `image_token`

Occurrences: 2

Context: ...essor.save_pretrained(cls.tmpdirname)         cls.image_token = processor.image_token      def get_tokenizer(se...

[View in documentation](test_processing_qwen3_vl.py_docs.md)

### `images_input_name`

Occurrences: 2

Context: ...ensors="pt")         self.assertEqual(inputs[self.images_input_name].shape[0], 612)         inputs = processor(text=i...

[View in documentation](test_processing_qwen3_vl.py_docs.md)

### `input_data`

Occurrences: 2

Context: ...t_name: str,         processor_name: str,         input_data: list[str],     ):         processor = self.get_p...

[View in documentation](test_processing_qwen3_vl.py_docs.md)

### `input_ids`

Occurrences: 7

Context: ...l(             list(inputs.keys()),             ["input_ids", "attention_mask", "pixel_values", "image_grid_t...

[View in documentation](test_processing_qwen3_vl.py_docs.md)

### `input_image_proc`

Occurrences: 3

Context: ...mage_input = self.prepare_image_inputs()          input_image_proc = image_processor(image_input, return_tensors="pt...

[View in documentation](test_processing_qwen3_vl.py_docs.md)

### `input_name`

Occurrences: 5

Context: ...h_size: int,         return_tensors: str,         input_name: str,         processor_name: str,         input_...

[View in documentation](test_processing_qwen3_vl.py_docs.md)

### `input_processor`

Occurrences: 2

Context: ...ocessor(image_input, return_tensors="pt")         input_processor = processor(images=image_input, text="dummy", ret...

[View in documentation](test_processing_qwen3_vl.py_docs.md)

### `input_str`

Occurrences: 5

Context: ...ideo_processor=video_processor         )          input_str = "lower newer"         image_input = self.prepar...

[View in documentation](test_processing_qwen3_vl.py_docs.md)

### `inputs_dict`

Occurrences: 2

Context: ...ideo_inputs = self.prepare_video_inputs()         inputs_dict = {"text": text, "images": image_input, "videos":...

[View in documentation](test_processing_qwen3_vl.py_docs.md)

### `inspect`

Occurrences: 3

Context: ...ions and # limitations under the License.  import inspect import shutil import tempfile import unittest  im...

[View in documentation](test_processing_qwen3_vl.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...on, require_vision from transformers.utils import is_torch_available, is_vision_available  from ...test_processing_com...

[View in documentation](test_processing_qwen3_vl.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...rom transformers.utils import is_torch_available, is_vision_available  from ...test_processing_common import ProcessorT...

[View in documentation](test_processing_qwen3_vl.py_docs.md)

### `longest_edge`

Occurrences: 1

Context: ...e to 8192         processor.video_processor.size["longest_edge"] = 8192          # Add video URL for return dict...

[View in documentation](test_processing_qwen3_vl.py_docs.md)

### `max_frames`

Occurrences: 1

Context: ...       return_tensors=return_tensors,             max_frames=2,  # by default no more than 2 frames, otherwise...

[View in documentation](test_processing_qwen3_vl.py_docs.md)

### `max_length`

Occurrences: 2

Context: ...,             tokenize=True,             padding="max_length",             truncation=True,             return...

[View in documentation](test_processing_qwen3_vl.py_docs.md)

### `max_pixels`

Occurrences: 2

Context: ..."Qwen/Qwen3-VL-235B-A22B-Instruct", patch_size=4, max_pixels=56 * 56, min_pixels=28 * 28         )         pro...

[View in documentation](test_processing_qwen3_vl.py_docs.md)

### `min_pixels`

Occurrences: 1

Context: ...A22B-Instruct", patch_size=4, max_pixels=56 * 56, min_pixels=28 * 28         )         processor.save_pretrain...

[View in documentation](test_processing_qwen3_vl.py_docs.md)

### `mm_len`

Occurrences: 3

Context: ...ken_count += thw[0] * thw[1] * thw[2]             mm_len = expected_video_token_count         else:       ...

[View in documentation](test_processing_qwen3_vl.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ....assertSetEqual(set(inputs.keys()), set(processor.model_input_names))      @require_torch     @require_av     def _te...

[View in documentation](test_processing_qwen3_vl.py_docs.md)

### `num_frames`

Occurrences: 8

Context: ...   # Add video URL for return dict and load with `num_frames` arg         messages[0][0]["content"][0] = {    ...

[View in documentation](test_processing_qwen3_vl.py_docs.md)

### `num_image_patches`

Occurrences: 2

Context: ...num_image_tokens"]), 3)          self.assertTrue("num_image_patches" in output)         self.assertEqual(len(output["...

[View in documentation](test_processing_qwen3_vl.py_docs.md)

### `num_image_tokens`

Occurrences: 2

Context: ... (300, 100), (500, 30)])         self.assertTrue("num_image_tokens" in output)         self.assertEqual(len(output["...

[View in documentation](test_processing_qwen3_vl.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...rt shutil import tempfile import unittest  import numpy as np import pytest  from transformers import Aut...

[View in documentation](test_processing_qwen3_vl.py_docs.md)

### `out_dict`

Occurrences: 10

Context: ...nt"][0], {"type": modality, "url": url}]          out_dict = processor.apply_chat_template(             batc...

[View in documentation](test_processing_qwen3_vl.py_docs.md)

### `out_dict_text`

Occurrences: 4

Context: ...` returns text related inputs in the dict         out_dict_text = processor.apply_chat_template(             batc...

[View in documentation](test_processing_qwen3_vl.py_docs.md)

### `out_dict_with_video`

Occurrences: 13

Context: ...eo.mp4",         }         num_frames = 3         out_dict_with_video = processor.apply_chat_template(             mess...

[View in documentation](test_processing_qwen3_vl.py_docs.md)

### `patch_size`

Occurrences: 1

Context: ...(             "Qwen/Qwen3-VL-235B-A22B-Instruct", patch_size=4, max_pixels=56 * 56, min_pixels=28 * 28        ...

[View in documentation](test_processing_qwen3_vl.py_docs.md)

### `pixel_values`

Occurrences: 1

Context: ...()),             ["input_ids", "attention_mask", "pixel_values", "image_grid_thw"],         )          # test if...

[View in documentation](test_processing_qwen3_vl.py_docs.md)

### `prepare_image_inputs`

Occurrences: 4

Context: ...o_processor         )          image_input = self.prepare_image_inputs()          input_image_proc = image_processor(ima...

[View in documentation](test_processing_qwen3_vl.py_docs.md)

### `prepare_text_inputs`

Occurrences: 2

Context: ...essor = self.get_processor()          text = self.prepare_text_inputs(modalities=["image", "video"])         image_inpu...

[View in documentation](test_processing_qwen3_vl.py_docs.md)

### `prepare_video_inputs`

Occurrences: 1

Context: ...repare_image_inputs()         video_inputs = self.prepare_video_inputs()         inputs_dict = {"text": text, "images": ...

[View in documentation](test_processing_qwen3_vl.py_docs.md)

### `processor_class`

Occurrences: 3

Context: ...est(ProcessorTesterMixin, unittest.TestCase):     processor_class = Qwen3VLProcessor      @classmethod     def setU...

[View in documentation](test_processing_qwen3_vl.py_docs.md)

### `processor_name`

Occurrences: 3

Context: ...rn_tensors: str,         input_name: str,         processor_name: str,         input_data: list[str],     ):      ...

[View in documentation](test_processing_qwen3_vl.py_docs.md)

### `pytest`

Occurrences: 3

Context: ...mpfile import unittest  import numpy as np import pytest  from transformers import AutoProcessor, Qwen2Tok...

[View in documentation](test_processing_qwen3_vl.py_docs.md)

### `require_av`

Occurrences: 5

Context: ...enizerFast from transformers.testing_utils import require_av, require_torch, require_torchvision, require_visi...

[View in documentation](test_processing_qwen3_vl.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ...rom transformers.testing_utils import require_av, require_torch, require_torchvision, require_vision from transfo...

[View in documentation](test_processing_qwen3_vl.py_docs.md)

### `require_torchvision`

Occurrences: 2

Context: ...s.testing_utils import require_av, require_torch, require_torchvision, require_vision from transformers.utils import is...

[View in documentation](test_processing_qwen3_vl.py_docs.md)

### `require_vision`

Occurrences: 2

Context: ...t require_av, require_torch, require_torchvision, require_vision from transformers.utils import is_torch_available...

[View in documentation](test_processing_qwen3_vl.py_docs.md)

### `return_dict`

Occurrences: 10

Context: ...enized_prompt_100[0]), 100)          # Test that `return_dict=True` returns text related inputs in the dict    ...

[View in documentation](test_processing_qwen3_vl.py_docs.md)

### `return_tensor_to_type`

Occurrences: 2

Context: ...Equal(len(out_dict[input_name]), mm_len)          return_tensor_to_type = {"pt": torch.Tensor, "np": np.ndarray, None: li...

[View in documentation](test_processing_qwen3_vl.py_docs.md)

### `return_tensors`

Occurrences: 18

Context: ...  input_image_proc = image_processor(image_input, return_tensors="pt")         input_processor = processor(images=...

[View in documentation](test_processing_qwen3_vl.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...6, min_pixels=28 * 28         )         processor.save_pretrained(cls.tmpdirname)         cls.image_token = process...

[View in documentation](test_processing_qwen3_vl.py_docs.md)

### `setUpClass`

Occurrences: 1

Context: ...lass = Qwen3VLProcessor      @classmethod     def setUpClass(cls):         cls.tmpdirname = tempfile.mkdtemp()...

[View in documentation](test_processing_qwen3_vl.py_docs.md)

### `shutil`

Occurrences: 2

Context: ...tations under the License.  import inspect import shutil import tempfile import unittest  import numpy as ...

[View in documentation](test_processing_qwen3_vl.py_docs.md)

### `skip_processor_without_typed_kwargs`

Occurrences: 1

Context: ...    processor = self.get_processor()         self.skip_processor_without_typed_kwargs(processor)          input_str = self.prepare_text...

[View in documentation](test_processing_qwen3_vl.py_docs.md)

### `tearDownClass`

Occurrences: 1

Context: ...f.tmpdirname, **kwargs)      @classmethod     def tearDownClass(cls):         shutil.rmtree(cls.tmpdirname, ignor...

[View in documentation](test_processing_qwen3_vl.py_docs.md)

### `tempfile`

Occurrences: 2

Context: ...the License.  import inspect import shutil import tempfile import unittest  import numpy as np import pytest...

[View in documentation](test_processing_qwen3_vl.py_docs.md)

### `test_apply_chat_template_video_1`

Occurrences: 1

Context: ... directly, user can use `qwen-vl-utils`")     def test_apply_chat_template_video_1(self):         pass      @require_av     @unittes...

[View in documentation](test_processing_qwen3_vl.py_docs.md)

### `test_apply_chat_template_video_2`

Occurrences: 1

Context: ... directly, user can use `qwen-vl-utils`")     def test_apply_chat_template_video_2(self):         pass      @require_av     def test...

[View in documentation](test_processing_qwen3_vl.py_docs.md)

### `test_apply_chat_template_video_frame_sampling`

Occurrences: 1

Context: ...eo_2(self):         pass      @require_av     def test_apply_chat_template_video_frame_sampling(self):         processor = self.get_processor()  ...

[View in documentation](test_processing_qwen3_vl.py_docs.md)

### `test_get_num_vision_tokens`

Occurrences: 2

Context: ...ls.llava.test_processing_llava.LlavaProcessorTest.test_get_num_vision_tokens     def test_get_num_vision_tokens(self):        ...

[View in documentation](test_processing_qwen3_vl.py_docs.md)

### `test_image_processor`

Occurrences: 1

Context: ...ge_processor, Qwen2VLImageProcessorFast)      def test_image_processor(self):         image_processor = self.get_image_p...

[View in documentation](test_processing_qwen3_vl.py_docs.md)

### `test_kwargs_overrides_custom_image_processor_kwargs`

Occurrences: 1

Context: ...ith_video[self.videos_input_name]), 216)      def test_kwargs_overrides_custom_image_processor_kwargs(self):         processor = self.get_processor()  ...

[View in documentation](test_processing_qwen3_vl.py_docs.md)

### `test_model_input_names`

Occurrences: 1

Context: ...           processor(images=image_input)      def test_model_input_names(self):         processor = self.get_processor()  ...

[View in documentation](test_processing_qwen3_vl.py_docs.md)

### `test_processing_common`

Occurrences: 1

Context: ... is_torch_available, is_vision_available  from ...test_processing_common import ProcessorTesterMixin   if is_vision_availa...

[View in documentation](test_processing_qwen3_vl.py_docs.md)

### `test_processing_llava`

Occurrences: 1

Context: ...rrors=True)      # Copied from tests.models.llava.test_processing_llava.LlavaProcessorTest.test_get_num_vision_tokens    ...

[View in documentation](test_processing_qwen3_vl.py_docs.md)

### `test_processor`

Occurrences: 1

Context: ... input_processor[key].sum(), delta=1e-2)      def test_processor(self):         image_processor = self.get_image_p...

[View in documentation](test_processing_qwen3_vl.py_docs.md)

### `test_save_load_pretrained_default`

Occurrences: 1

Context: ...ual(len(output["num_image_patches"]), 3)      def test_save_load_pretrained_default(self):         tokenizer = self.get_tokenizer()  ...

[View in documentation](test_processing_qwen3_vl.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...toProcessor, Qwen2TokenizerFast from transformers.testing_utils import require_av, require_torch, require_torchvi...

[View in documentation](test_processing_qwen3_vl.py_docs.md)

### `tests.models.llava.test_processing_llava.LlavaProcessorTest.test_get_num_vision_tokens`

Occurrences: 1

Context: ...mpdirname, ignore_errors=True)      # Copied from tests.models.llava.test_processing_llava.LlavaProcessorTest.test_get_num_vision_tokens     def test_get_num_vision_tokens(self):        ...

[View in documentation](test_processing_qwen3_vl.py_docs.md)

### `tiny_video`

Occurrences: 1

Context: ...asets/raushan-testing-hf/videos-test/resolve/main/tiny_video.mp4",         }         num_frames = 3         ou...

[View in documentation](test_processing_qwen3_vl.py_docs.md)

### `to_json_string`

Occurrences: 2

Context: ...       self.assertEqual(processor.image_processor.to_json_string(), image_processor.to_json_string())         self...

[View in documentation](test_processing_qwen3_vl.py_docs.md)

### `tok_output`

Occurrences: 2

Context: ...):             add_special_tokens = False         tok_output = processor.tokenizer(             formatted_prom...

[View in documentation](test_processing_qwen3_vl.py_docs.md)

### `torch`

Occurrences: 2

Context: ...3VLProcessor  if is_torch_available():     import torch   @require_vision @require_torch @require_torchvi...

[View in documentation](test_processing_qwen3_vl.py_docs.md)

### `transformers`

Occurrences: 4

Context: ... unittest  import numpy as np import pytest  from transformers import AutoProcessor, Qwen2TokenizerFast from tra...

[View in documentation](test_processing_qwen3_vl.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...ers import AutoProcessor, Qwen2TokenizerFast from transformers.testing_utils import require_av, require_torch, require_torchvi...

[View in documentation](test_processing_qwen3_vl.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...e_torch, require_torchvision, require_vision from transformers.utils import is_torch_available, is_vision_available  f...

[View in documentation](test_processing_qwen3_vl.py_docs.md)

### `unittest`

Occurrences: 4

Context: ...port inspect import shutil import tempfile import unittest  import numpy as np import pytest  from transform...

[View in documentation](test_processing_qwen3_vl.py_docs.md)

### `use_fast`

Occurrences: 1

Context: ...Qwen3VLProcessor.from_pretrained(self.tmpdirname, use_fast=True)          self.assertEqual(processor.tokeniz...

[View in documentation](test_processing_qwen3_vl.py_docs.md)

### `video_grid_thw`

Occurrences: 2

Context: ...ls, calculate expected video token count based on video_grid_thw             expected_video_token_count = 0       ...

[View in documentation](test_processing_qwen3_vl.py_docs.md)

### `video_inputs`

Occurrences: 2

Context: ...image_input = self.prepare_image_inputs()         video_inputs = self.prepare_video_inputs()         inputs_dict...

[View in documentation](test_processing_qwen3_vl.py_docs.md)

### `video_processor`

Occurrences: 11

Context: ...cessor.from_pretrained(self.tmpdirname, **kwargs).video_processor      def get_processor(self, **kwargs):         r...

[View in documentation](test_processing_qwen3_vl.py_docs.md)

### `videos_input_name`

Occurrences: 8

Context: ...ld be None         )         self.assertTrue(self.videos_input_name in out_dict_with_video)         self.assertEqual(...

[View in documentation](test_processing_qwen3_vl.py_docs.md)

