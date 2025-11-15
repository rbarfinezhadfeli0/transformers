# Keywords: test_processor_glm4v.py

**File**: `tests/models/glm4v/test_processor_glm4v.py`
**Keywords extracted**: 83

---

## Keyword Index

### `AutoProcessor`

Occurrences: 5

Context: ...est  import numpy as np  from transformers import AutoProcessor from transformers.testing_utils import require_av...

[View in documentation](test_processor_glm4v.py_docs.md)

### `Glm4vProcessor`

Occurrences: 3

Context: ..._vision_available():     from transformers import Glm4vProcessor  if is_torch_available():     import torch   @req...

[View in documentation](test_processor_glm4v.py_docs.md)

### `Glm4vProcessorTest`

Occurrences: 1

Context: ...port torch   @require_vision @require_torch class Glm4vProcessorTest(ProcessorTesterMixin, unittest.TestCase):     pro...

[View in documentation](test_processor_glm4v.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2025 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_processor_glm4v.py_docs.md)

### `ProcessorTesterMixin`

Occurrences: 2

Context: ..._available  from ...test_processing_common import ProcessorTesterMixin, url_to_local_path   if is_vision_available():   ...

[View in documentation](test_processor_glm4v.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...Glm4vProcessorTest(ProcessorTesterMixin, unittest.TestCase):     processor_class = Glm4vProcessor      @clas...

[View in documentation](test_processor_glm4v.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...         with self.assertRaisesRegex(             ValueError, "Sampling frames from a list of images is not su...

[View in documentation](test_processor_glm4v.py_docs.md)

### `_test_apply_chat_template`

Occurrences: 1

Context: ...True)      @require_torch     @require_av     def _test_apply_chat_template(         self,         modality: str,         bat...

[View in documentation](test_processor_glm4v.py_docs.md)

### `add_generation_prompt`

Occurrences: 12

Context: ...t = processor.apply_chat_template(batch_messages, add_generation_prompt=True, tokenize=False)         self.assertEqual(le...

[View in documentation](test_processor_glm4v.py_docs.md)

### `add_special_tokens`

Occurrences: 4

Context: ..., return_tensors=return_tensors         )         add_special_tokens = True         if processor.tokenizer.bos_token i...

[View in documentation](test_processor_glm4v.py_docs.md)

### `apply_chat_template`

Occurrences: 12

Context: ...n be applied         formatted_prompt = processor.apply_chat_template(batch_messages, add_generation_prompt=True, token...

[View in documentation](test_processor_glm4v.py_docs.md)

### `attention_mask`

Occurrences: 4

Context: ...ll(key in out_dict_text for key in ["input_ids", "attention_mask"]))         self.assertEqual(len(out_dict_text["i...

[View in documentation](test_processor_glm4v.py_docs.md)

### `batch_messages`

Occurrences: 8

Context: ... not present in {self.processor_class}")          batch_messages = [             [                 {              ...

[View in documentation](test_processor_glm4v.py_docs.md)

### `batch_size`

Occurrences: 9

Context: ...ate(         self,         modality: str,         batch_size: int,         return_tensors: str,         input_...

[View in documentation](test_processor_glm4v.py_docs.md)

### `bos_token`

Occurrences: 2

Context: ...cial_tokens = True         if processor.tokenizer.bos_token is not None and formatted_prompt[0].startswith(pr...

[View in documentation](test_processor_glm4v.py_docs.md)

### `chat_template`

Occurrences: 2

Context: ...essor = self.get_processor()         if processor.chat_template is None:             self.skipTest("Processor has...

[View in documentation](test_processor_glm4v.py_docs.md)

### `do_sample_frames`

Occurrences: 6

Context: ...frames per second, otherwise too slow             do_sample_frames=bool(isinstance(input_data[0], str)),  # don't sa...

[View in documentation](test_processor_glm4v.py_docs.md)

### `expected_output`

Occurrences: 4

Context: ...ecial_tokens=add_special_tokens         )         expected_output = tok_output.input_ids         self.assertListEqu...

[View in documentation](test_processor_glm4v.py_docs.md)

### `expected_video_token_count`

Occurrences: 3

Context: ...o token count based on video_grid_thw             expected_video_token_count = 0             for thw in out_dict["video_grid_t...

[View in documentation](test_processor_glm4v.py_docs.md)

### `formatted_prompt`

Occurrences: 7

Context: ...         # Test that jinja can be applied         formatted_prompt = processor.apply_chat_template(batch_messages, a...

[View in documentation](test_processor_glm4v.py_docs.md)

### `formatted_prompt_tokenized`

Occurrences: 4

Context: ...y with `self.tokenizer` gives same output         formatted_prompt_tokenized = processor.apply_chat_template(             batc...

[View in documentation](test_processor_glm4v.py_docs.md)

### `from_pretrained`

Occurrences: 5

Context: ...file.mkdtemp()         processor = Glm4vProcessor.from_pretrained(             "THUDM/GLM-4.1V-9B-Thinking", patch_...

[View in documentation](test_processor_glm4v.py_docs.md)

### `get_attributes`

Occurrences: 1

Context: ...    if processor_name not in self.processor_class.get_attributes():             self.skipTest(f"{processor_name} a...

[View in documentation](test_processor_glm4v.py_docs.md)

### `get_image_processor`

Occurrences: 1

Context: ...ned(self.tmpdirname, **kwargs).tokenizer      def get_image_processor(self, **kwargs):         return AutoProcessor.fro...

[View in documentation](test_processor_glm4v.py_docs.md)

### `get_processor`

Occurrences: 4

Context: ...lf.tmpdirname, **kwargs).video_processor      def get_processor(self, **kwargs):         return AutoProcessor.fro...

[View in documentation](test_processor_glm4v.py_docs.md)

### `get_tokenizer`

Occurrences: 1

Context: ... cls.image_token = processor.image_token      def get_tokenizer(self, **kwargs):         return AutoProcessor.fro...

[View in documentation](test_processor_glm4v.py_docs.md)

### `get_video_processor`

Occurrences: 1

Context: ...lf.tmpdirname, **kwargs).image_processor      def get_video_processor(self, **kwargs):         return AutoProcessor.fro...

[View in documentation](test_processor_glm4v.py_docs.md)

### `ignore_errors`

Occurrences: 1

Context: ...Class(cls):         shutil.rmtree(cls.tmpdirname, ignore_errors=True)      @require_torch     @require_av     def...

[View in documentation](test_processor_glm4v.py_docs.md)

### `image_input`

Occurrences: 2

Context: ...ext_inputs(modalities=["image", "video"])         image_input = self.prepare_image_inputs()         video_input...

[View in documentation](test_processor_glm4v.py_docs.md)

### `image_processor`

Occurrences: 1

Context: ...cessor.from_pretrained(self.tmpdirname, **kwargs).image_processor      def get_video_processor(self, **kwargs):    ...

[View in documentation](test_processor_glm4v.py_docs.md)

### `image_token`

Occurrences: 2

Context: ...essor.save_pretrained(cls.tmpdirname)         cls.image_token = processor.image_token      def get_tokenizer(se...

[View in documentation](test_processor_glm4v.py_docs.md)

### `input_data`

Occurrences: 4

Context: ...t_name: str,         processor_name: str,         input_data: list[str],     ):         processor = self.get_p...

[View in documentation](test_processor_glm4v.py_docs.md)

### `input_ids`

Occurrences: 6

Context: ...ns         )         expected_output = tok_output.input_ids         self.assertListEqual(expected_output.toli...

[View in documentation](test_processor_glm4v.py_docs.md)

### `input_name`

Occurrences: 5

Context: ...h_size: int,         return_tensors: str,         input_name: str,         processor_name: str,         input_...

[View in documentation](test_processor_glm4v.py_docs.md)

### `inputs_dict`

Occurrences: 2

Context: ...ideo_inputs = self.prepare_video_inputs()         inputs_dict = {"text": text, "images": image_input, "videos":...

[View in documentation](test_processor_glm4v.py_docs.md)

### `inspect`

Occurrences: 3

Context: ...ions and # limitations under the License.  import inspect import shutil import tempfile import unittest  im...

[View in documentation](test_processor_glm4v.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...ch, require_vision from transformers.utils import is_torch_available, is_vision_available  from ...test_processing_com...

[View in documentation](test_processor_glm4v.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...rom transformers.utils import is_torch_available, is_vision_available  from ...test_processing_common import ProcessorT...

[View in documentation](test_processor_glm4v.py_docs.md)

### `longest_edge`

Occurrences: 1

Context: ...", patch_size=4, size={"shortest_edge": 12 * 12, "longest_edge": 18 * 18}         )         processor.save_pretr...

[View in documentation](test_processor_glm4v.py_docs.md)

### `max_length`

Occurrences: 2

Context: ...,             tokenize=True,             padding="max_length",             truncation=True,             return...

[View in documentation](test_processor_glm4v.py_docs.md)

### `mm_len`

Occurrences: 3

Context: ...ken_count += thw[0] * thw[1] * thw[2]             mm_len = expected_video_token_count         else:       ...

[View in documentation](test_processor_glm4v.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ....assertSetEqual(set(inputs.keys()), set(processor.model_input_names)) ...

[View in documentation](test_processor_glm4v.py_docs.md)

### `num_frames`

Occurrences: 1

Context: ...   # Add video URL for return dict and load with `num_frames` arg         messages[0][0]["content"][0] = {    ...

[View in documentation](test_processor_glm4v.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...rt shutil import tempfile import unittest  import numpy as np  from transformers import AutoProcessor fro...

[View in documentation](test_processor_glm4v.py_docs.md)

### `out_dict`

Occurrences: 10

Context: ...nt"][0], {"type": modality, "url": url}]          out_dict = processor.apply_chat_template(             batc...

[View in documentation](test_processor_glm4v.py_docs.md)

### `out_dict_text`

Occurrences: 4

Context: ...` returns text related inputs in the dict         out_dict_text = processor.apply_chat_template(             batc...

[View in documentation](test_processor_glm4v.py_docs.md)

### `out_dict_with_video`

Occurrences: 10

Context: ...th `video_fps` arg         video_fps = 10         out_dict_with_video = processor.apply_chat_template(             mess...

[View in documentation](test_processor_glm4v.py_docs.md)

### `patch_size`

Occurrences: 1

Context: ...rained(             "THUDM/GLM-4.1V-9B-Thinking", patch_size=4, size={"shortest_edge": 12 * 12, "longest_edge"...

[View in documentation](test_processor_glm4v.py_docs.md)

### `prepare_image_inputs`

Occurrences: 1

Context: ...es=["image", "video"])         image_input = self.prepare_image_inputs()         video_inputs = self.prepare_video_input...

[View in documentation](test_processor_glm4v.py_docs.md)

### `prepare_text_inputs`

Occurrences: 1

Context: ...essor = self.get_processor()          text = self.prepare_text_inputs(modalities=["image", "video"])         image_inpu...

[View in documentation](test_processor_glm4v.py_docs.md)

### `prepare_video_inputs`

Occurrences: 1

Context: ...repare_image_inputs()         video_inputs = self.prepare_video_inputs()         inputs_dict = {"text": text, "images": ...

[View in documentation](test_processor_glm4v.py_docs.md)

### `processor_class`

Occurrences: 3

Context: ...est(ProcessorTesterMixin, unittest.TestCase):     processor_class = Glm4vProcessor      @classmethod     def setUpC...

[View in documentation](test_processor_glm4v.py_docs.md)

### `processor_name`

Occurrences: 3

Context: ...rn_tensors: str,         input_name: str,         processor_name: str,         input_data: list[str],     ):      ...

[View in documentation](test_processor_glm4v.py_docs.md)

### `require_av`

Occurrences: 3

Context: ...oProcessor from transformers.testing_utils import require_av, require_torch, require_vision from transformers....

[View in documentation](test_processor_glm4v.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ...rom transformers.testing_utils import require_av, require_torch, require_vision from transformers.utils import is...

[View in documentation](test_processor_glm4v.py_docs.md)

### `require_vision`

Occurrences: 2

Context: ...s.testing_utils import require_av, require_torch, require_vision from transformers.utils import is_torch_available...

[View in documentation](test_processor_glm4v.py_docs.md)

### `return_dict`

Occurrences: 9

Context: ...enized_prompt_100[0]), 100)          # Test that `return_dict=True` returns text related inputs in the dict    ...

[View in documentation](test_processor_glm4v.py_docs.md)

### `return_tensor_to_type`

Occurrences: 2

Context: ...Equal(len(out_dict[input_name]), mm_len)          return_tensor_to_type = {"pt": torch.Tensor, "np": np.ndarray, None: li...

[View in documentation](test_processor_glm4v.py_docs.md)

### `return_tensors`

Occurrences: 14

Context: ...  modality: str,         batch_size: int,         return_tensors: str,         input_name: str,         processor_...

[View in documentation](test_processor_glm4v.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ...ngest_edge": 18 * 18}         )         processor.save_pretrained(cls.tmpdirname)         cls.image_token = process...

[View in documentation](test_processor_glm4v.py_docs.md)

### `setUpClass`

Occurrences: 1

Context: ..._class = Glm4vProcessor      @classmethod     def setUpClass(cls):         cls.tmpdirname = tempfile.mkdtemp()...

[View in documentation](test_processor_glm4v.py_docs.md)

### `shortest_edge`

Occurrences: 1

Context: ...THUDM/GLM-4.1V-9B-Thinking", patch_size=4, size={"shortest_edge": 12 * 12, "longest_edge": 18 * 18}         )    ...

[View in documentation](test_processor_glm4v.py_docs.md)

### `shutil`

Occurrences: 2

Context: ...tations under the License.  import inspect import shutil import tempfile import unittest  import numpy as ...

[View in documentation](test_processor_glm4v.py_docs.md)

### `tearDownClass`

Occurrences: 1

Context: ...f.tmpdirname, **kwargs)      @classmethod     def tearDownClass(cls):         shutil.rmtree(cls.tmpdirname, ignor...

[View in documentation](test_processor_glm4v.py_docs.md)

### `tempfile`

Occurrences: 2

Context: ...the License.  import inspect import shutil import tempfile import unittest  import numpy as np  from transfo...

[View in documentation](test_processor_glm4v.py_docs.md)

### `test_apply_chat_template_video_frame_sampling`

Occurrences: 1

Context: ...to_type[return_tensors])      @require_av     def test_apply_chat_template_video_frame_sampling(self):         processor = self.get_processor()  ...

[View in documentation](test_processor_glm4v.py_docs.md)

### `test_model_input_names`

Occurrences: 1

Context: ...    do_sample_frames=True,             )      def test_model_input_names(self):         processor = self.get_processor()  ...

[View in documentation](test_processor_glm4v.py_docs.md)

### `test_processing_common`

Occurrences: 1

Context: ... is_torch_available, is_vision_available  from ...test_processing_common import ProcessorTesterMixin, url_to_local_path   ...

[View in documentation](test_processor_glm4v.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...ansformers import AutoProcessor from transformers.testing_utils import require_av, require_torch, require_vision ...

[View in documentation](test_processor_glm4v.py_docs.md)

### `tiny_video`

Occurrences: 1

Context: ...asets/raushan-testing-hf/videos-test/resolve/main/tiny_video.mp4"             ),         }          # Load wit...

[View in documentation](test_processor_glm4v.py_docs.md)

### `tok_output`

Occurrences: 2

Context: ...):             add_special_tokens = False         tok_output = processor.tokenizer(             formatted_prom...

[View in documentation](test_processor_glm4v.py_docs.md)

### `torch`

Occurrences: 2

Context: ...m4vProcessor  if is_torch_available():     import torch   @require_vision @require_torch class Glm4vProce...

[View in documentation](test_processor_glm4v.py_docs.md)

### `transformers`

Occurrences: 6

Context: ...empfile import unittest  import numpy as np  from transformers import AutoProcessor from transformers.testing_ut...

[View in documentation](test_processor_glm4v.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...s np  from transformers import AutoProcessor from transformers.testing_utils import require_av, require_torch, require_vision ...

[View in documentation](test_processor_glm4v.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...rt require_av, require_torch, require_vision from transformers.utils import is_torch_available, is_vision_available  f...

[View in documentation](test_processor_glm4v.py_docs.md)

### `unittest`

Occurrences: 2

Context: ...port inspect import shutil import tempfile import unittest  import numpy as np  from transformers import Aut...

[View in documentation](test_processor_glm4v.py_docs.md)

### `url_to_local_path`

Occurrences: 4

Context: ...st_processing_common import ProcessorTesterMixin, url_to_local_path   if is_vision_available():     from transformers...

[View in documentation](test_processor_glm4v.py_docs.md)

### `video_fps`

Occurrences: 3

Context: ...4"             ),         }          # Load with `video_fps` arg         video_fps = 10         out_dict_with...

[View in documentation](test_processor_glm4v.py_docs.md)

### `video_grid_thw`

Occurrences: 2

Context: ...ls, calculate expected video token count based on video_grid_thw             expected_video_token_count = 0       ...

[View in documentation](test_processor_glm4v.py_docs.md)

### `video_inputs`

Occurrences: 2

Context: ...image_input = self.prepare_image_inputs()         video_inputs = self.prepare_video_inputs()         inputs_dict...

[View in documentation](test_processor_glm4v.py_docs.md)

### `video_processor`

Occurrences: 1

Context: ...cessor.from_pretrained(self.tmpdirname, **kwargs).video_processor      def get_processor(self, **kwargs):         r...

[View in documentation](test_processor_glm4v.py_docs.md)

### `videos_input_name`

Occurrences: 6

Context: ...video_fps,         )         self.assertTrue(self.videos_input_name in out_dict_with_video)         self.assertEqual(...

[View in documentation](test_processor_glm4v.py_docs.md)

