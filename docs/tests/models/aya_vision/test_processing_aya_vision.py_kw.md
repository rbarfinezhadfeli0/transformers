# Keywords: test_processing_aya_vision.py

**File**: `tests/models/aya_vision/test_processing_aya_vision.py`
**Keywords extracted**: 65

---

## Keyword Index

### `AutoProcessor`

Occurrences: 4

Context: ...empfile import unittest  from transformers import AutoProcessor, AutoTokenizer, AyaVisionProcessor from transform...

[View in documentation](test_processing_aya_vision.py_docs.md)

### `AutoTokenizer`

Occurrences: 2

Context: ...unittest  from transformers import AutoProcessor, AutoTokenizer, AyaVisionProcessor from transformers.testing_uti...

[View in documentation](test_processing_aya_vision.py_docs.md)

### `AyaVisionProcessor`

Occurrences: 3

Context: ...transformers import AutoProcessor, AutoTokenizer, AyaVisionProcessor from transformers.testing_utils import require_to...

[View in documentation](test_processing_aya_vision.py_docs.md)

### `AyaVisionProcessorTest`

Occurrences: 1

Context: ...ort GotOcr2ImageProcessor   @require_vision class AyaVisionProcessorTest(ProcessorTesterMixin, unittest.TestCase):     pro...

[View in documentation](test_processing_aya_vision.py_docs.md)

### `GotOcr2ImageProcessor`

Occurrences: 2

Context: ..._vision_available():     from transformers import GotOcr2ImageProcessor   @require_vision class AyaVisionProcessorTest(Pr...

[View in documentation](test_processing_aya_vision.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2025 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_processing_aya_vision.py_docs.md)

### `LlavaProcessorTest`

Occurrences: 1

Context: ...ied from tests.models.llava.test_processing_llava.LlavaProcessorTest.test_get_num_vision_tokens     def test_get_num_v...

[View in documentation](test_processing_aya_vision.py_docs.md)

### `ProcessorTesterMixin`

Occurrences: 2

Context: ..._available  from ...test_processing_common import ProcessorTesterMixin, url_to_local_path   if is_torch_available():    ...

[View in documentation](test_processing_aya_vision.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...isionProcessorTest(ProcessorTesterMixin, unittest.TestCase):     processor_class = AyaVisionProcessor      @...

[View in documentation](test_processing_aya_vision.py_docs.md)

### `add_generation_prompt`

Occurrences: 2

Context: ..._chat_template(             messages,             add_generation_prompt=True,             tokenize=True,             retu...

[View in documentation](test_processing_aya_vision.py_docs.md)

### `apply_chat_template`

Occurrences: 2

Context: ... ],         ]          inputs_batched = processor.apply_chat_template(             messages,             add_generation...

[View in documentation](test_processing_aya_vision.py_docs.md)

### `assert_close`

Occurrences: 2

Context: ...put_ids are left padded             torch.testing.assert_close(                 inputs["input_ids"][0], inputs_b...

[View in documentation](test_processing_aya_vision.py_docs.md)

### `do_convert_rgb`

Occurrences: 1

Context: ...     image_std=[0.229, 0.224, 0.225],             do_convert_rgb=True,         )         tokenizer = AutoTokenizer...

[View in documentation](test_processing_aya_vision.py_docs.md)

### `do_normalize`

Occurrences: 1

Context: ...,             rescale_factor=1 / 255,             do_normalize=True,             image_mean=[0.485, 0.456, 0.406...

[View in documentation](test_processing_aya_vision.py_docs.md)

### `do_rescale`

Occurrences: 1

Context: ...dth": 20},             max_patches=2,             do_rescale=True,             rescale_factor=1 / 255,        ...

[View in documentation](test_processing_aya_vision.py_docs.md)

### `do_resize`

Occurrences: 1

Context: ...ge_processor = GotOcr2ImageProcessor(             do_resize=True,             size={"height": 20, "width": 20...

[View in documentation](test_processing_aya_vision.py_docs.md)

### `from_pretrained`

Occurrences: 5

Context: ...True,         )         tokenizer = AutoTokenizer.from_pretrained(             "hf-internal-testing/namespace-Coher...

[View in documentation](test_processing_aya_vision.py_docs.md)

### `get_image_processor`

Occurrences: 1

Context: ...ned(self.tmpdirname, **kwargs).tokenizer      def get_image_processor(self, **kwargs):         return AutoProcessor.fro...

[View in documentation](test_processing_aya_vision.py_docs.md)

### `get_processor`

Occurrences: 3

Context: ...lf.tmpdirname, **kwargs).image_processor      def get_processor(self, **kwargs):         return AutoProcessor.fro...

[View in documentation](test_processing_aya_vision.py_docs.md)

### `get_tokenizer`

Occurrences: 1

Context: ...eturn {"patch_size": 10, "img_size": 20}      def get_tokenizer(self, **kwargs):         return AutoProcessor.fro...

[View in documentation](test_processing_aya_vision.py_docs.md)

### `ignore_errors`

Occurrences: 1

Context: ...Class(cls):         shutil.rmtree(cls.tmpdirname, ignore_errors=True)      # Copied from tests.models.llava.test_...

[View in documentation](test_processing_aya_vision.py_docs.md)

### `image_mean`

Occurrences: 1

Context: .../ 255,             do_normalize=True,             image_mean=[0.485, 0.456, 0.406],             image_std=[0.2...

[View in documentation](test_processing_aya_vision.py_docs.md)

### `image_processor`

Occurrences: 4

Context: ...     cls.tmpdirname = tempfile.mkdtemp()          image_processor = GotOcr2ImageProcessor(             do_resize=Tr...

[View in documentation](test_processing_aya_vision.py_docs.md)

### `image_sizes`

Occurrences: 1

Context: ...    output = processor._get_num_multimodal_tokens(image_sizes=[(100, 100), (300, 100), (500, 30)])         self...

[View in documentation](test_processing_aya_vision.py_docs.md)

### `image_std`

Occurrences: 1

Context: ...    image_mean=[0.485, 0.456, 0.406],             image_std=[0.229, 0.224, 0.225],             do_convert_rgb...

[View in documentation](test_processing_aya_vision.py_docs.md)

### `image_token`

Occurrences: 2

Context: ...essor.save_pretrained(cls.tmpdirname)         cls.image_token = processor.image_token      @staticmethod     de...

[View in documentation](test_processing_aya_vision.py_docs.md)

### `images_patches_index`

Occurrences: 4

Context: ...n the correct order when batched together         images_patches_index = 0         for i, message in enumerate(messages)...

[View in documentation](test_processing_aya_vision.py_docs.md)

### `img_size`

Occurrences: 1

Context: ...cessor_dict():         return {"patch_size": 10, "img_size": 20}      def get_tokenizer(self, **kwargs):    ...

[View in documentation](test_processing_aya_vision.py_docs.md)

### `input_ids`

Occurrences: 6

Context: ...n batched inputs to check if the pixel_values and input_ids are reconstructed in the correct order when batch...

[View in documentation](test_processing_aya_vision.py_docs.md)

### `inputs_batched`

Occurrences: 3

Context: ...              }             ],         ]          inputs_batched = processor.apply_chat_template(             mess...

[View in documentation](test_processing_aya_vision.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...ch, require_vision from transformers.utils import is_torch_available, is_vision_available  from ...test_processing_com...

[View in documentation](test_processing_aya_vision.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...rom transformers.utils import is_torch_available, is_vision_available  from ...test_processing_common import ProcessorT...

[View in documentation](test_processing_aya_vision.py_docs.md)

### `max_patches`

Occurrences: 1

Context: ...    size={"height": 20, "width": 20},             max_patches=2,             do_rescale=True,             resca...

[View in documentation](test_processing_aya_vision.py_docs.md)

### `num_image_patches`

Occurrences: 2

Context: ...num_image_tokens"]), 3)          self.assertTrue("num_image_patches" in output)         self.assertEqual(len(output["...

[View in documentation](test_processing_aya_vision.py_docs.md)

### `num_image_tokens`

Occurrences: 2

Context: ... (300, 100), (500, 30)])         self.assertTrue("num_image_tokens" in output)         self.assertEqual(len(output["...

[View in documentation](test_processing_aya_vision.py_docs.md)

### `padding_side`

Occurrences: 1

Context: ...g/namespace-CohereForAI-repo_name_aya-vision-8b", padding_side="left"         )         processor_kwargs = cls.p...

[View in documentation](test_processing_aya_vision.py_docs.md)

### `patch_size`

Occurrences: 1

Context: ...   def prepare_processor_dict():         return {"patch_size": 10, "img_size": 20}      def get_tokenizer(self...

[View in documentation](test_processing_aya_vision.py_docs.md)

### `pixel_values`

Occurrences: 5

Context: ...     # Process non batched inputs to check if the pixel_values and input_ids are reconstructed in the correct or...

[View in documentation](test_processing_aya_vision.py_docs.md)

### `prepare_processor_dict`

Occurrences: 2

Context: ...e="left"         )         processor_kwargs = cls.prepare_processor_dict()         processor = AyaVisionProcessor.from_pre...

[View in documentation](test_processing_aya_vision.py_docs.md)

### `processor_class`

Occurrences: 1

Context: ...est(ProcessorTesterMixin, unittest.TestCase):     processor_class = AyaVisionProcessor      @classmethod     def se...

[View in documentation](test_processing_aya_vision.py_docs.md)

### `processor_kwargs`

Occurrences: 2

Context: ...vision-8b", padding_side="left"         )         processor_kwargs = cls.prepare_processor_dict()         processor ...

[View in documentation](test_processing_aya_vision.py_docs.md)

### `repo_name_aya`

Occurrences: 2

Context: ...       "hf-internal-testing/namespace-CohereForAI-repo_name_aya-vision-8b", padding_side="left"         )        ...

[View in documentation](test_processing_aya_vision.py_docs.md)

### `require_torch`

Occurrences: 2

Context: ...nProcessor from transformers.testing_utils import require_torch, require_vision from transformers.utils import is...

[View in documentation](test_processing_aya_vision.py_docs.md)

### `require_vision`

Occurrences: 2

Context: ... transformers.testing_utils import require_torch, require_vision from transformers.utils import is_torch_available...

[View in documentation](test_processing_aya_vision.py_docs.md)

### `rescale_factor`

Occurrences: 1

Context: ...tches=2,             do_rescale=True,             rescale_factor=1 / 255,             do_normalize=True,          ...

[View in documentation](test_processing_aya_vision.py_docs.md)

### `return_dict`

Occurrences: 2

Context: ...ompt=True,             tokenize=True,             return_dict=True,             return_tensors="pt",           ...

[View in documentation](test_processing_aya_vision.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ...e=True,             return_dict=True,             return_tensors="pt",             padding=True,         )        ...

[View in documentation](test_processing_aya_vision.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ...  **processor_kwargs,         )         processor.save_pretrained(cls.tmpdirname)         cls.image_token = process...

[View in documentation](test_processing_aya_vision.py_docs.md)

### `setUpClass`

Occurrences: 1

Context: ...ss = AyaVisionProcessor      @classmethod     def setUpClass(cls):         cls.tmpdirname = tempfile.mkdtemp()...

[View in documentation](test_processing_aya_vision.py_docs.md)

### `shutil`

Occurrences: 2

Context: ...ions and # limitations under the License.  import shutil import tempfile import unittest  from transformer...

[View in documentation](test_processing_aya_vision.py_docs.md)

### `tearDownClass`

Occurrences: 1

Context: ...f.tmpdirname, **kwargs)      @classmethod     def tearDownClass(cls):         shutil.rmtree(cls.tmpdirname, ignor...

[View in documentation](test_processing_aya_vision.py_docs.md)

### `tempfile`

Occurrences: 2

Context: ...itations under the License.  import shutil import tempfile import unittest  from transformers import AutoPro...

[View in documentation](test_processing_aya_vision.py_docs.md)

### `test_get_num_vision_tokens`

Occurrences: 2

Context: ...ls.llava.test_processing_llava.LlavaProcessorTest.test_get_num_vision_tokens     def test_get_num_vision_tokens(self):        ...

[View in documentation](test_processing_aya_vision.py_docs.md)

### `test_process_interleaved_images_videos`

Occurrences: 1

Context: ..._image_patches"]), 3)      @require_torch     def test_process_interleaved_images_videos(self):         processor = self.get_processor()  ...

[View in documentation](test_processing_aya_vision.py_docs.md)

### `test_processing_common`

Occurrences: 1

Context: ... is_torch_available, is_vision_available  from ...test_processing_common import ProcessorTesterMixin, url_to_local_path   ...

[View in documentation](test_processing_aya_vision.py_docs.md)

### `test_processing_llava`

Occurrences: 1

Context: ...rrors=True)      # Copied from tests.models.llava.test_processing_llava.LlavaProcessorTest.test_get_num_vision_tokens    ...

[View in documentation](test_processing_aya_vision.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...toTokenizer, AyaVisionProcessor from transformers.testing_utils import require_torch, require_vision from transfo...

[View in documentation](test_processing_aya_vision.py_docs.md)

### `tests.models.llava.test_processing_llava.LlavaProcessorTest.test_get_num_vision_tokens`

Occurrences: 1

Context: ...mpdirname, ignore_errors=True)      # Copied from tests.models.llava.test_processing_llava.LlavaProcessorTest.test_get_num_vision_tokens     def test_get_num_vision_tokens(self):        ...

[View in documentation](test_processing_aya_vision.py_docs.md)

### `torch`

Occurrences: 3

Context: ..._local_path   if is_torch_available():     import torch   if is_vision_available():     from transformers...

[View in documentation](test_processing_aya_vision.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...port shutil import tempfile import unittest  from transformers import AutoProcessor, AutoTokenizer, AyaVisionPro...

[View in documentation](test_processing_aya_vision.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...Processor, AutoTokenizer, AyaVisionProcessor from transformers.testing_utils import require_torch, require_vision from transfo...

[View in documentation](test_processing_aya_vision.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...g_utils import require_torch, require_vision from transformers.utils import is_torch_available, is_vision_available  f...

[View in documentation](test_processing_aya_vision.py_docs.md)

### `unittest`

Occurrences: 2

Context: ...he License.  import shutil import tempfile import unittest  from transformers import AutoProcessor, AutoToke...

[View in documentation](test_processing_aya_vision.py_docs.md)

### `url_to_local_path`

Occurrences: 4

Context: ...st_processing_common import ProcessorTesterMixin, url_to_local_path   if is_torch_available():     import torch   if ...

[View in documentation](test_processing_aya_vision.py_docs.md)

