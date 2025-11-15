# Keywords: test_processing_paligemma.py

**File**: `tests/models/paligemma/test_processing_paligemma.py`
**Keywords extracted**: 62

---

## Keyword Index

### `GemmaTokenizer`

Occurrences: 2

Context: ...empfile import unittest  from transformers import GemmaTokenizer, PaliGemmaProcessor from transformers.testing_uti...

[View in documentation](test_processing_paligemma.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_processing_paligemma.py_docs.md)

### `LlavaProcessorTest`

Occurrences: 1

Context: ...ied from tests.models.llava.test_processing_llava.LlavaProcessorTest.test_get_num_vision_tokens     def test_get_num_v...

[View in documentation](test_processing_paligemma.py_docs.md)

### `PaliGemmaProcessor`

Occurrences: 3

Context: ...nittest  from transformers import GemmaTokenizer, PaliGemmaProcessor from transformers.testing_utils import get_tests_...

[View in documentation](test_processing_paligemma.py_docs.md)

### `PaliGemmaProcessorTest`

Occurrences: 1

Context: ...est_sentencepiece.model")   @require_vision class PaliGemmaProcessorTest(ProcessorTesterMixin, unittest.TestCase):     pro...

[View in documentation](test_processing_paligemma.py_docs.md)

### `ProcessorTesterMixin`

Occurrences: 2

Context: ..._available  from ...test_processing_common import ProcessorTesterMixin   if is_vision_available():     from transformers...

[View in documentation](test_processing_paligemma.py_docs.md)

### `SiglipImageProcessor`

Occurrences: 2

Context: ..._vision_available():     from transformers import SiglipImageProcessor  SAMPLE_VOCAB = get_tests_dir("fixtures/test_sent...

[View in documentation](test_processing_paligemma.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...GemmaProcessorTest(ProcessorTesterMixin, unittest.TestCase):     processor_class = PaliGemmaProcessor      @...

[View in documentation](test_processing_paligemma.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...dd the second text         with self.assertRaises(ValueError):             out_noimage = processor(text=text_n...

[View in documentation](test_processing_paligemma.py_docs.md)

### `add_special_tokens`

Occurrences: 1

Context: ...AMPLE_VOCAB, keep_accents=True)         tokenizer.add_special_tokens({"additional_special_tokens": ["<image>"]})      ...

[View in documentation](test_processing_paligemma.py_docs.md)

### `additional_special_tokens`

Occurrences: 1

Context: ...ents=True)         tokenizer.add_special_tokens({"additional_special_tokens": ["<image>"]})         processor = PaliGemmaProc...

[View in documentation](test_processing_paligemma.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ...()         image_processor = SiglipImageProcessor.from_pretrained("google/siglip-so400m-patch14-384")         image...

[View in documentation](test_processing_paligemma.py_docs.md)

### `get_component`

Occurrences: 4

Context: ...are_image_inputs()         image_processor = self.get_component("image_processor")         tokenizer = self.get_c...

[View in documentation](test_processing_paligemma.py_docs.md)

### `get_processor`

Occurrences: 2

Context: ...sed internally in vLLM"          processor = self.get_processor()          output = processor._get_num_multimodal...

[View in documentation](test_processing_paligemma.py_docs.md)

### `get_tests_dir`

Occurrences: 2

Context: ...aProcessor from transformers.testing_utils import get_tests_dir, require_torch, require_vision from transformers....

[View in documentation](test_processing_paligemma.py_docs.md)

### `ignore_errors`

Occurrences: 1

Context: ...Class(cls):         shutil.rmtree(cls.tmpdirname, ignore_errors=True)      # Copied from tests.models.llava.test_...

[View in documentation](test_processing_paligemma.py_docs.md)

### `image_input`

Occurrences: 5

Context: ...(self):         input_str = "lower newer"         image_input = self.prepare_image_inputs()         image_proce...

[View in documentation](test_processing_paligemma.py_docs.md)

### `image_processor`

Occurrences: 13

Context: ...      cls.tmpdirname = tempfile.mkdtemp()         image_processor = SiglipImageProcessor.from_pretrained("google/si...

[View in documentation](test_processing_paligemma.py_docs.md)

### `image_seq_length`

Occurrences: 2

Context: ...glip-so400m-patch14-384")         image_processor.image_seq_length = 0  # TODO: raushan fix me in #37342         tok...

[View in documentation](test_processing_paligemma.py_docs.md)

### `image_sizes`

Occurrences: 1

Context: ...    output = processor._get_num_multimodal_tokens(image_sizes=[(100, 100), (300, 100), (500, 30)])         self...

[View in documentation](test_processing_paligemma.py_docs.md)

### `image_token`

Occurrences: 2

Context: ...essor.save_pretrained(cls.tmpdirname)         cls.image_token = processor.image_token      @classmethod     def...

[View in documentation](test_processing_paligemma.py_docs.md)

### `input_ids`

Occurrences: 3

Context: ...h"         )         self.assertEqual(len(inputs["input_ids"][0]), 112)      @require_torch     def test_call...

[View in documentation](test_processing_paligemma.py_docs.md)

### `input_str`

Occurrences: 5

Context: ...sion     def test_image_seq_length(self):         input_str = "lower newer"         image_input = self.prepar...

[View in documentation](test_processing_paligemma.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...ch, require_vision from transformers.utils import is_vision_available  from ...test_processing_common import ProcessorT...

[View in documentation](test_processing_paligemma.py_docs.md)

### `keep_accents`

Occurrences: 1

Context: ...         tokenizer = GemmaTokenizer(SAMPLE_VOCAB, keep_accents=True)         tokenizer.add_special_tokens({"addi...

[View in documentation](test_processing_paligemma.py_docs.md)

### `max_length`

Occurrences: 4

Context: ...      tokenizer = self.get_component("tokenizer", max_length=112, padding="max_length")         image_processo...

[View in documentation](test_processing_paligemma.py_docs.md)

### `num_image_patches`

Occurrences: 2

Context: ...num_image_tokens"]), 3)          self.assertTrue("num_image_patches" in output)         self.assertEqual(len(output["...

[View in documentation](test_processing_paligemma.py_docs.md)

### `num_image_tokens`

Occurrences: 2

Context: ... (300, 100), (500, 30)])         self.assertTrue("num_image_tokens" in output)         self.assertEqual(len(output["...

[View in documentation](test_processing_paligemma.py_docs.md)

### `out_images`

Occurrences: 2

Context: ...image>Dummy text!", "<image>Dummy text!"]         out_images = processor(text=text_batched_with_image, images=...

[View in documentation](test_processing_paligemma.py_docs.md)

### `out_multiimages`

Occurrences: 2

Context: ....tolist() == out_singlimage[k].tolist())          out_multiimages = processor(text=text_multi_images, images=[image...

[View in documentation](test_processing_paligemma.py_docs.md)

### `out_noimage`

Occurrences: 10

Context: ...     image = self.prepare_image_inputs()          out_noimage = processor(text=text_no_image, images=image, ret...

[View in documentation](test_processing_paligemma.py_docs.md)

### `out_noimage_nested`

Occurrences: 2

Context: ...ages=[image, image], return_tensors="np")         out_noimage_nested = processor(text=text_batched, images=[[image], [...

[View in documentation](test_processing_paligemma.py_docs.md)

### `out_singlimage`

Occurrences: 2

Context: ...image, images=image, return_tensors="np")         out_singlimage = processor(text=text_single_image, images=image,...

[View in documentation](test_processing_paligemma.py_docs.md)

### `prepare_image_inputs`

Occurrences: 3

Context: ...ut_str = "lower newer"         image_input = self.prepare_image_inputs()         image_processor = self.get_component("i...

[View in documentation](test_processing_paligemma.py_docs.md)

### `processor_class`

Occurrences: 3

Context: ...est(ProcessorTesterMixin, unittest.TestCase):     processor_class = PaliGemmaProcessor      @classmethod     def se...

[View in documentation](test_processing_paligemma.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ... transformers.testing_utils import get_tests_dir, require_torch, require_vision from transformers.utils import is...

[View in documentation](test_processing_paligemma.py_docs.md)

### `require_vision`

Occurrences: 3

Context: ...esting_utils import get_tests_dir, require_torch, require_vision from transformers.utils import is_vision_availabl...

[View in documentation](test_processing_paligemma.py_docs.md)

### `return_tensors`

Occurrences: 10

Context: ...(             text=input_str, images=image_input, return_tensors="pt", max_length=112, padding="max_length"       ...

[View in documentation](test_processing_paligemma.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ...processor, tokenizer=tokenizer)         processor.save_pretrained(cls.tmpdirname)         cls.image_token = process...

[View in documentation](test_processing_paligemma.py_docs.md)

### `setUpClass`

Occurrences: 1

Context: ...ss = PaliGemmaProcessor      @classmethod     def setUpClass(cls):         cls.tmpdirname = tempfile.mkdtemp()...

[View in documentation](test_processing_paligemma.py_docs.md)

### `shutil`

Occurrences: 2

Context: ...ions and # limitations under the License.  import shutil import tempfile import unittest  from transformer...

[View in documentation](test_processing_paligemma.py_docs.md)

### `tearDownClass`

Occurrences: 1

Context: ...= processor.image_token      @classmethod     def tearDownClass(cls):         shutil.rmtree(cls.tmpdirname, ignor...

[View in documentation](test_processing_paligemma.py_docs.md)

### `tempfile`

Occurrences: 2

Context: ...itations under the License.  import shutil import tempfile import unittest  from transformers import GemmaTo...

[View in documentation](test_processing_paligemma.py_docs.md)

### `test_call_with_suffix`

Occurrences: 1

Context: ...input_ids"][0]), 112)      @require_torch     def test_call_with_suffix(self):         input_str = "lower newer"         ...

[View in documentation](test_processing_paligemma.py_docs.md)

### `test_get_num_vision_tokens`

Occurrences: 2

Context: ...ls.llava.test_processing_llava.LlavaProcessorTest.test_get_num_vision_tokens     def test_get_num_vision_tokens(self):        ...

[View in documentation](test_processing_paligemma.py_docs.md)

### `test_image_seq_length`

Occurrences: 1

Context: ...)      @require_torch     @require_vision     def test_image_seq_length(self):         input_str = "lower newer"         ...

[View in documentation](test_processing_paligemma.py_docs.md)

### `test_processing_common`

Occurrences: 1

Context: ...formers.utils import is_vision_available  from ...test_processing_common import ProcessorTesterMixin   if is_vision_availa...

[View in documentation](test_processing_paligemma.py_docs.md)

### `test_processing_llava`

Occurrences: 1

Context: ...rrors=True)      # Copied from tests.models.llava.test_processing_llava.LlavaProcessorTest.test_get_num_vision_tokens    ...

[View in documentation](test_processing_paligemma.py_docs.md)

### `test_sentencepiece`

Occurrences: 1

Context: ...Processor  SAMPLE_VOCAB = get_tests_dir("fixtures/test_sentencepiece.model")   @require_vision class PaliGemmaProcesso...

[View in documentation](test_processing_paligemma.py_docs.md)

### `test_text_with_image_tokens`

Occurrences: 1

Context: ...bels"][0]), len(inputs["input_ids"][0]))      def test_text_with_image_tokens(self):         image_processor = self.get_compone...

[View in documentation](test_processing_paligemma.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...maTokenizer, PaliGemmaProcessor from transformers.testing_utils import get_tests_dir, require_torch, require_visi...

[View in documentation](test_processing_paligemma.py_docs.md)

### `tests.models.llava.test_processing_llava.LlavaProcessorTest.test_get_num_vision_tokens`

Occurrences: 1

Context: ...mpdirname, ignore_errors=True)      # Copied from tests.models.llava.test_processing_llava.LlavaProcessorTest.test_get_num_vision_tokens     def test_get_num_vision_tokens(self):        ...

[View in documentation](test_processing_paligemma.py_docs.md)

### `text_batched`

Occurrences: 3

Context: ...tolist() == out_multiimages[k].tolist())          text_batched = ["Dummy text!", "Dummy text!"]         text_bat...

[View in documentation](test_processing_paligemma.py_docs.md)

### `text_batched_with_image`

Occurrences: 2

Context: ..._batched = ["Dummy text!", "Dummy text!"]         text_batched_with_image = ["<image>Dummy text!", "<image>Dummy text!"]   ...

[View in documentation](test_processing_paligemma.py_docs.md)

### `text_multi_images`

Occurrences: 2

Context: ...kenizer, image_processor=image_processor)         text_multi_images = "<image><image>Dummy text!"         text_single...

[View in documentation](test_processing_paligemma.py_docs.md)

### `text_no_image`

Occurrences: 4

Context: ... text_single_image = "<image>Dummy text!"         text_no_image = "Dummy text!"          image = self.prepare_ima...

[View in documentation](test_processing_paligemma.py_docs.md)

### `text_single_image`

Occurrences: 2

Context: ...ulti_images = "<image><image>Dummy text!"         text_single_image = "<image>Dummy text!"         text_no_image = "D...

[View in documentation](test_processing_paligemma.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...port shutil import tempfile import unittest  from transformers import GemmaTokenizer, PaliGemmaProcessor from tr...

[View in documentation](test_processing_paligemma.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...rs import GemmaTokenizer, PaliGemmaProcessor from transformers.testing_utils import get_tests_dir, require_torch, require_visi...

[View in documentation](test_processing_paligemma.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...get_tests_dir, require_torch, require_vision from transformers.utils import is_vision_available  from ...test_processi...

[View in documentation](test_processing_paligemma.py_docs.md)

### `unittest`

Occurrences: 2

Context: ...he License.  import shutil import tempfile import unittest  from transformers import GemmaTokenizer, PaliGem...

[View in documentation](test_processing_paligemma.py_docs.md)

