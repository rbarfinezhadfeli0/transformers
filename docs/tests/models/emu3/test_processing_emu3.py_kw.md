# Keywords: test_processing_emu3.py

**File**: `tests/models/emu3/test_processing_emu3.py`
**Keywords extracted**: 61

---

## Keyword Index

### `Emu3ImageProcessor`

Occurrences: 2

Context: ..._vision_available():     from transformers import Emu3ImageProcessor   class Emu3ProcessorTest(ProcessorTesterMixin, u...

[View in documentation](test_processing_emu3.py_docs.md)

### `Emu3Processor`

Occurrences: 2

Context: ...est  import numpy as np  from transformers import Emu3Processor, GPT2TokenizerFast from transformers.utils import...

[View in documentation](test_processing_emu3.py_docs.md)

### `Emu3ProcessorTest`

Occurrences: 1

Context: ...om transformers import Emu3ImageProcessor   class Emu3ProcessorTest(ProcessorTesterMixin, unittest.TestCase):     pro...

[View in documentation](test_processing_emu3.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_processing_emu3.py_docs.md)

### `LlavaProcessorTest`

Occurrences: 1

Context: ...ied from tests.models.llava.test_processing_llava.LlavaProcessorTest.test_get_num_vision_tokens     def test_get_num_v...

[View in documentation](test_processing_emu3.py_docs.md)

### `ProcessorTesterMixin`

Occurrences: 2

Context: ..._available  from ...test_processing_common import ProcessorTesterMixin   if is_vision_available():     from transformers...

[View in documentation](test_processing_emu3.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch emu3 model."""  import tempfile import unittest  ...

[View in documentation](test_processing_emu3.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ... Emu3ProcessorTest(ProcessorTesterMixin, unittest.TestCase):     processor_class = Emu3Processor      @class...

[View in documentation](test_processing_emu3.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...ld not be provided         with self.assertRaises(ValueError):             inputs = processor(                ...

[View in documentation](test_processing_emu3.py_docs.md)

### `add_generation_prompt`

Occurrences: 1

Context: ...ration %}{% endfor %}{% endif %}{% endfor %}{% if add_generation_prompt %}{{ 'ASSISTANT:' }}{% endif %}",         }  # fm...

[View in documentation](test_processing_emu3.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ...sertListEqual(list(inputs.keys()), ["input_ids", "attention_mask", "image_sizes"])         self.assertEqual(inputs...

[View in documentation](test_processing_emu3.py_docs.md)

### `boi_token`

Occurrences: 1

Context: ...           "image_token": "<image>",             "boi_token": "<|image start|>",             "eoi_token": "<|...

[View in documentation](test_processing_emu3.py_docs.md)

### `chat_template`

Occurrences: 2

Context: ...e_processor=image_processor, tokenizer=tokenizer, chat_template="dummy_template"         )         processor.save...

[View in documentation](test_processing_emu3.py_docs.md)

### `do_resize`

Occurrences: 1

Context: ...ts = processor(text=input_str, images=orig_image, do_resize=False, return_tensors="np")         normalized_im...

[View in documentation](test_processing_emu3.py_docs.md)

### `dummy_template`

Occurrences: 1

Context: ...ge_processor, tokenizer=tokenizer, chat_template="dummy_template"         )         processor.save_pretrained(cls....

[View in documentation](test_processing_emu3.py_docs.md)

### `eof_token`

Occurrences: 1

Context: ...e_wrapper_token": "<|image token|>",             "eof_token": "<|extra_201|>",         }         tokenizer = ...

[View in documentation](test_processing_emu3.py_docs.md)

### `eoi_token`

Occurrences: 1

Context: ...     "boi_token": "<|image start|>",             "eoi_token": "<|image end|>",             "image_wrapper_tok...

[View in documentation](test_processing_emu3.py_docs.md)

### `extra_special_tokens`

Occurrences: 3

Context: ...r(min_pixels=28 * 28, max_pixels=56 * 56)         extra_special_tokens = {             "image_token": "<image>",        ...

[View in documentation](test_processing_emu3.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ...,         }         tokenizer = GPT2TokenizerFast.from_pretrained(             "openai-community/gpt2", extra_speci...

[View in documentation](test_processing_emu3.py_docs.md)

### `get_processor`

Occurrences: 1

Context: ...sed internally in vLLM"          processor = self.get_processor()          output = processor._get_num_multimodal...

[View in documentation](test_processing_emu3.py_docs.md)

### `image_input`

Occurrences: 2

Context: ...ate one         input_str = "lower newer"         image_input = self.prepare_image_inputs()         inputs = pr...

[View in documentation](test_processing_emu3.py_docs.md)

### `image_processor`

Occurrences: 3

Context: ...      cls.tmpdirname = tempfile.mkdtemp()         image_processor = Emu3ImageProcessor(min_pixels=28 * 28, max_pixe...

[View in documentation](test_processing_emu3.py_docs.md)

### `image_sizes`

Occurrences: 2

Context: ...(inputs.keys()), ["input_ids", "attention_mask", "image_sizes"])         self.assertEqual(inputs[self.text_inpu...

[View in documentation](test_processing_emu3.py_docs.md)

### `image_token`

Occurrences: 3

Context: ...56)         extra_special_tokens = {             "image_token": "<image>",             "boi_token": "<|image st...

[View in documentation](test_processing_emu3.py_docs.md)

### `image_wrapper_token`

Occurrences: 1

Context: ...       "eoi_token": "<|image end|>",             "image_wrapper_token": "<|image token|>",             "eof_token": "<|...

[View in documentation](test_processing_emu3.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ...      self.assertListEqual(list(inputs.keys()), ["input_ids", "attention_mask", "image_sizes"])         self....

[View in documentation](test_processing_emu3.py_docs.md)

### `input_str`

Occurrences: 5

Context: ...input because the model will generate one         input_str = "lower newer"         image_input = self.prepar...

[View in documentation](test_processing_emu3.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ... GPT2TokenizerFast from transformers.utils import is_vision_available  from ...test_processing_common import ProcessorT...

[View in documentation](test_processing_emu3.py_docs.md)

### `max_pixels`

Occurrences: 1

Context: ...rocessor = Emu3ImageProcessor(min_pixels=28 * 28, max_pixels=56 * 56)         extra_special_tokens = {        ...

[View in documentation](test_processing_emu3.py_docs.md)

### `min_pixels`

Occurrences: 1

Context: ...mp()         image_processor = Emu3ImageProcessor(min_pixels=28 * 28, max_pixels=56 * 56)         extra_specia...

[View in documentation](test_processing_emu3.py_docs.md)

### `normalized_image_input`

Occurrences: 2

Context: ...ge, do_resize=False, return_tensors="np")         normalized_image_input = inputs.pixel_values         unnormalized_images...

[View in documentation](test_processing_emu3.py_docs.md)

### `num_image_patches`

Occurrences: 2

Context: ...num_image_tokens"]), 3)          self.assertTrue("num_image_patches" in output)         self.assertEqual(len(output["...

[View in documentation](test_processing_emu3.py_docs.md)

### `num_image_tokens`

Occurrences: 2

Context: ... (300, 100), (500, 30)])         self.assertTrue("num_image_tokens" in output)         self.assertEqual(len(output["...

[View in documentation](test_processing_emu3.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...odel."""  import tempfile import unittest  import numpy as np  from transformers import Emu3Processor, GP...

[View in documentation](test_processing_emu3.py_docs.md)

### `orig_image`

Occurrences: 3

Context: ...image_input = self.prepare_image_inputs()         orig_image = np.array(orig_image_input).transpose(2, 0, 1)  ...

[View in documentation](test_processing_emu3.py_docs.md)

### `orig_image_input`

Occurrences: 2

Context: ...nents)          input_str = "lower newer"         orig_image_input = self.prepare_image_inputs()         orig_image ...

[View in documentation](test_processing_emu3.py_docs.md)

### `pad_token_id`

Occurrences: 1

Context: ...=extra_special_tokens         )         tokenizer.pad_token_id = 0         tokenizer.sep_token_id = 1         pr...

[View in documentation](test_processing_emu3.py_docs.md)

### `pixel_values`

Occurrences: 2

Context: ...ors="np")         normalized_image_input = inputs.pixel_values         unnormalized_images = processor.postproce...

[View in documentation](test_processing_emu3.py_docs.md)

### `prepare_components`

Occurrences: 2

Context: ...ration(self):         processor_components = self.prepare_components()         processor = self.processor_class(**proc...

[View in documentation](test_processing_emu3.py_docs.md)

### `prepare_image_inputs`

Occurrences: 2

Context: ...ut_str = "lower newer"         image_input = self.prepare_image_inputs()         inputs = processor(text=input_str, retu...

[View in documentation](test_processing_emu3.py_docs.md)

### `prepare_processor_dict`

Occurrences: 1

Context: ... processor.image_token      @staticmethod     def prepare_processor_dict():         return {             "chat_template": ...

[View in documentation](test_processing_emu3.py_docs.md)

### `processor_class`

Occurrences: 4

Context: ...est(ProcessorTesterMixin, unittest.TestCase):     processor_class = Emu3Processor      @classmethod     def setUpCl...

[View in documentation](test_processing_emu3.py_docs.md)

### `processor_components`

Occurrences: 4

Context: ... def test_processor_for_generation(self):         processor_components = self.prepare_components()         processor = s...

[View in documentation](test_processing_emu3.py_docs.md)

### `return_for_image_generation`

Occurrences: 3

Context: ...puts()         inputs = processor(text=input_str, return_for_image_generation=True, return_tensors="pt")         self.assertLis...

[View in documentation](test_processing_emu3.py_docs.md)

### `return_tensors`

Occurrences: 4

Context: ...text=input_str, return_for_image_generation=True, return_tensors="pt")         self.assertListEqual(list(inputs.ke...

[View in documentation](test_processing_emu3.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ...late="dummy_template"         )         processor.save_pretrained(cls.tmpdirname)         cls.image_token = process...

[View in documentation](test_processing_emu3.py_docs.md)

### `sep_token_id`

Occurrences: 1

Context: ...     tokenizer.pad_token_id = 0         tokenizer.sep_token_id = 1         processor = cls.processor_class(     ...

[View in documentation](test_processing_emu3.py_docs.md)

### `setUpClass`

Occurrences: 1

Context: ...r_class = Emu3Processor      @classmethod     def setUpClass(cls):         cls.tmpdirname = tempfile.mkdtemp()...

[View in documentation](test_processing_emu3.py_docs.md)

### `tempfile`

Occurrences: 2

Context: ...ting suite for the PyTorch emu3 model."""  import tempfile import unittest  import numpy as np  from transfo...

[View in documentation](test_processing_emu3.py_docs.md)

### `test_get_num_vision_tokens`

Occurrences: 2

Context: ...ls.llava.test_processing_llava.LlavaProcessorTest.test_get_num_vision_tokens     def test_get_num_vision_tokens(self):        ...

[View in documentation](test_processing_emu3.py_docs.md)

### `test_processing_common`

Occurrences: 1

Context: ...formers.utils import is_vision_available  from ...test_processing_common import ProcessorTesterMixin   if is_vision_availa...

[View in documentation](test_processing_emu3.py_docs.md)

### `test_processing_llava`

Occurrences: 1

Context: ...max() >= 1)      # Copied from tests.models.llava.test_processing_llava.LlavaProcessorTest.test_get_num_vision_tokens    ...

[View in documentation](test_processing_emu3.py_docs.md)

### `test_processor_for_generation`

Occurrences: 1

Context: ...' }}{% endif %}",         }  # fmt: skip      def test_processor_for_generation(self):         processor_components = self.prepar...

[View in documentation](test_processing_emu3.py_docs.md)

### `test_processor_postprocess`

Occurrences: 1

Context: ...=True, return_tensors="pt"             )      def test_processor_postprocess(self):         processor_components = self.prepar...

[View in documentation](test_processing_emu3.py_docs.md)

### `tests.models.llava.test_processing_llava.LlavaProcessorTest.test_get_num_vision_tokens`

Occurrences: 1

Context: ...normalized_images).max() >= 1)      # Copied from tests.models.llava.test_processing_llava.LlavaProcessorTest.test_get_num_vision_tokens     def test_get_num_vision_tokens(self):        ...

[View in documentation](test_processing_emu3.py_docs.md)

### `text_input_name`

Occurrences: 1

Context: ...age_sizes"])         self.assertEqual(inputs[self.text_input_name].shape[-1], 8)          # when `return_for_image_...

[View in documentation](test_processing_emu3.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...empfile import unittest  import numpy as np  from transformers import Emu3Processor, GPT2TokenizerFast from tran...

[View in documentation](test_processing_emu3.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...mers import Emu3Processor, GPT2TokenizerFast from transformers.utils import is_vision_available  from ...test_processi...

[View in documentation](test_processing_emu3.py_docs.md)

### `unittest`

Occurrences: 2

Context: ...he PyTorch emu3 model."""  import tempfile import unittest  import numpy as np  from transformers import Emu...

[View in documentation](test_processing_emu3.py_docs.md)

### `unnormalized_images`

Occurrences: 2

Context: ...malized_image_input = inputs.pixel_values         unnormalized_images = processor.postprocess(normalized_image_input, r...

[View in documentation](test_processing_emu3.py_docs.md)

