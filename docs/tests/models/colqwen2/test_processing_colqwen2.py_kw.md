# Keywords: test_processing_colqwen2.py

**File**: `tests/models/colqwen2/test_processing_colqwen2.py`
**Keywords extracted**: 80

---

## Keyword Index

### `AutoProcessor`

Occurrences: 3

Context: ... unittest  import torch  from transformers import AutoProcessor, Qwen2VLProcessor from transformers.models.colqwe...

[View in documentation](test_processing_colqwen2.py_docs.md)

### `ColPali`

Occurrences: 1

Context: ...rocessor.model_input_names))      @unittest.skip("ColPali can't process text+image inputs at the same time"...

[View in documentation](test_processing_colqwen2.py_docs.md)

### `ColQwen2Processor`

Occurrences: 4

Context: ...ormers.models.colqwen2.processing_colqwen2 import ColQwen2Processor from transformers.testing_utils import get_tests_...

[View in documentation](test_processing_colqwen2.py_docs.md)

### `ColQwen2ProcessorTest`

Occurrences: 1

Context: ...ce.model")   @require_torch @require_vision class ColQwen2ProcessorTest(ProcessorTesterMixin, unittest.TestCase):     pro...

[View in documentation](test_processing_colqwen2.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_processing_colqwen2.py_docs.md)

### `LlavaProcessorTest`

Occurrences: 1

Context: ...ied from tests.models.llava.test_processing_llava.LlavaProcessorTest.test_get_num_vision_tokens     def test_get_num_v...

[View in documentation](test_processing_colqwen2.py_docs.md)

### `ProcessorTesterMixin`

Occurrences: 2

Context: ..._available  from ...test_processing_common import ProcessorTesterMixin   if is_vision_available():     from transformers...

[View in documentation](test_processing_colqwen2.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...Qwen2ProcessorTest(ProcessorTesterMixin, unittest.TestCase):     processor_class = ColQwen2Processor      @c...

[View in documentation](test_processing_colqwen2.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...are_image_inputs()         with self.assertRaises(ValueError):             _ = processor(                 imag...

[View in documentation](test_processing_colqwen2.py_docs.md)

### `all_kwargs`

Occurrences: 4

Context: ...    # Define the kwargs for each modality         all_kwargs = {             "common_kwargs": {"return_tensors...

[View in documentation](test_processing_colqwen2.py_docs.md)

### `batch_feature`

Occurrences: 7

Context: ...r,         )          # Process the image         batch_feature = processor.process_images(images=image_input, re...

[View in documentation](test_processing_colqwen2.py_docs.md)

### `batch_size`

Occurrences: 1

Context: ...          image_input = self.prepare_image_inputs(batch_size=2)         inputs = processor(             images...

[View in documentation](test_processing_colqwen2.py_docs.md)

### `common_kwargs`

Occurrences: 2

Context: ...each modality         all_kwargs = {             "common_kwargs": {"return_tensors": "pt"},             "images_k...

[View in documentation](test_processing_colqwen2.py_docs.md)

### `do_rescale`

Occurrences: 10

Context: ...by_image_kwargs(self):         """         We use do_rescale=True, rescale_factor=-1.0 to ensure that image_pr...

[View in documentation](test_processing_colqwen2.py_docs.md)

### `from_pretrained`

Occurrences: 3

Context: ...le.mkdtemp()         processor = Qwen2VLProcessor.from_pretrained("Qwen/Qwen2-VL-2B-Instruct")         processor.sa...

[View in documentation](test_processing_colqwen2.py_docs.md)

### `get_attributes`

Occurrences: 9

Context: ... if "image_processor" not in self.processor_class.get_attributes():             self.skipTest(f"image_processor at...

[View in documentation](test_processing_colqwen2.py_docs.md)

### `get_component`

Occurrences: 10

Context: ...are_image_inputs()         image_processor = self.get_component("image_processor")         tokenizer = self.get_c...

[View in documentation](test_processing_colqwen2.py_docs.md)

### `get_image_processor`

Occurrences: 1

Context: ...ned(self.tmpdirname, **kwargs).tokenizer      def get_image_processor(self, **kwargs):         return AutoProcessor.fro...

[View in documentation](test_processing_colqwen2.py_docs.md)

### `get_processor`

Occurrences: 2

Context: ...sed internally in vLLM"          processor = self.get_processor()          output = processor._get_num_multimodal...

[View in documentation](test_processing_colqwen2.py_docs.md)

### `get_tests_dir`

Occurrences: 2

Context: ...2Processor from transformers.testing_utils import get_tests_dir, require_torch, require_vision from transformers....

[View in documentation](test_processing_colqwen2.py_docs.md)

### `get_tokenizer`

Occurrences: 1

Context: ...rocessor.save_pretrained(cls.tmpdirname)      def get_tokenizer(self, **kwargs):         return AutoProcessor.fro...

[View in documentation](test_processing_colqwen2.py_docs.md)

### `image_input`

Occurrences: 14

Context: ...(self):         # Processor configuration         image_input = self.prepare_image_inputs()         image_proce...

[View in documentation](test_processing_colqwen2.py_docs.md)

### `image_processor`

Occurrences: 34

Context: ...cessor.from_pretrained(self.tmpdirname, **kwargs).image_processor      @classmethod     def tearDownClass(cls):    ...

[View in documentation](test_processing_colqwen2.py_docs.md)

### `image_seq_length`

Occurrences: 2

Context: ...12, padding="max_length")         image_processor.image_seq_length = 14          # Get the processor         process...

[View in documentation](test_processing_colqwen2.py_docs.md)

### `image_sizes`

Occurrences: 1

Context: ...    output = processor._get_num_multimodal_tokens(image_sizes=[(100, 100), (300, 100), (500, 30)])         self...

[View in documentation](test_processing_colqwen2.py_docs.md)

### `images_input_name`

Occurrences: 3

Context: ...rs="pt")         self.assertLessEqual(inputs[self.images_input_name][0][0].mean(), 0)      def test_kwargs_overrides_...

[View in documentation](test_processing_colqwen2.py_docs.md)

### `images_kwargs`

Occurrences: 3

Context: ...              images=image_input,                 images_kwargs={"do_rescale": True, "rescale_factor": -1.0},    ...

[View in documentation](test_processing_colqwen2.py_docs.md)

### `input_ids`

Occurrences: 3

Context: ...pt")          # Assertions         self.assertIn("input_ids", batch_feature)         self.assertIsInstance(ba...

[View in documentation](test_processing_colqwen2.py_docs.md)

### `input_str`

Occurrences: 8

Context: ...processor_without_typed_kwargs(processor)         input_str = self.prepare_text_inputs()         inputs = pro...

[View in documentation](test_processing_colqwen2.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...ch, require_vision from transformers.utils import is_vision_available  from ...test_processing_common import ProcessorT...

[View in documentation](test_processing_colqwen2.py_docs.md)

### `max_length`

Occurrences: 19

Context: ...      tokenizer = self.get_component("tokenizer", max_length=112, padding="max_length")         image_processo...

[View in documentation](test_processing_colqwen2.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ....assertSetEqual(set(inputs.keys()), set(processor.model_input_names))      @unittest.skip("ColPali can't process text...

[View in documentation](test_processing_colqwen2.py_docs.md)

### `num_image_patches`

Occurrences: 2

Context: ...num_image_tokens"]), 3)          self.assertTrue("num_image_patches" in output)         self.assertEqual(len(output["...

[View in documentation](test_processing_colqwen2.py_docs.md)

### `num_image_tokens`

Occurrences: 2

Context: ... (300, 100), (500, 30)])         self.assertTrue("num_image_tokens" in output)         self.assertEqual(len(output["...

[View in documentation](test_processing_colqwen2.py_docs.md)

### `pixel_values`

Occurrences: 4

Context: ...pt")          # Assertions         self.assertIn("pixel_values", batch_feature)         self.assertEqual(batch_f...

[View in documentation](test_processing_colqwen2.py_docs.md)

### `prepare_components`

Occurrences: 9

Context: ...ssor_class}")         processor_components = self.prepare_components()         processor_components["tokenizer"] = sel...

[View in documentation](test_processing_colqwen2.py_docs.md)

### `prepare_image_inputs`

Occurrences: 7

Context: ...rocessor configuration         image_input = self.prepare_image_inputs()         image_processor = self.get_component("i...

[View in documentation](test_processing_colqwen2.py_docs.md)

### `prepare_text_inputs`

Occurrences: 4

Context: ..._typed_kwargs(processor)         input_str = self.prepare_text_inputs()         inputs = processor(text=input_str, retu...

[View in documentation](test_processing_colqwen2.py_docs.md)

### `process_images`

Occurrences: 1

Context: ...ocess the image         batch_feature = processor.process_images(images=image_input, return_tensors="pt")         ...

[View in documentation](test_processing_colqwen2.py_docs.md)

### `process_queries`

Occurrences: 1

Context: ...ocess the image         batch_feature = processor.process_queries(text=queries, return_tensors="pt")          # Ass...

[View in documentation](test_processing_colqwen2.py_docs.md)

### `processor_class`

Occurrences: 30

Context: ...est(ProcessorTesterMixin, unittest.TestCase):     processor_class = ColQwen2Processor      @classmethod     def set...

[View in documentation](test_processing_colqwen2.py_docs.md)

### `processor_components`

Occurrences: 24

Context: ...e not present in {self.processor_class}")         processor_components = self.prepare_components()         processor_com...

[View in documentation](test_processing_colqwen2.py_docs.md)

### `require_torch`

Occurrences: 2

Context: ... transformers.testing_utils import get_tests_dir, require_torch, require_vision from transformers.utils import is...

[View in documentation](test_processing_colqwen2.py_docs.md)

### `require_vision`

Occurrences: 2

Context: ...esting_utils import get_tests_dir, require_torch, require_vision from transformers.utils import is_vision_availabl...

[View in documentation](test_processing_colqwen2.py_docs.md)

### `rescale_factor`

Occurrences: 10

Context: ...elf):         """         We use do_rescale=True, rescale_factor=-1.0 to ensure that image_processor kwargs are pr...

[View in documentation](test_processing_colqwen2.py_docs.md)

### `return_tensors`

Occurrences: 11

Context: ...re = processor.process_images(images=image_input, return_tensors="pt")          # Assertions         self.assertIn...

[View in documentation](test_processing_colqwen2.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ...ed("Qwen/Qwen2-VL-2B-Instruct")         processor.save_pretrained(cls.tmpdirname)      def get_tokenizer(self, **kw...

[View in documentation](test_processing_colqwen2.py_docs.md)

### `setUpClass`

Occurrences: 1

Context: ...ass = ColQwen2Processor      @classmethod     def setUpClass(cls):         cls.tmpdirname = tempfile.mkdtemp()...

[View in documentation](test_processing_colqwen2.py_docs.md)

### `shutil`

Occurrences: 2

Context: ...ting suite for the ColQwen2 processor."""  import shutil import tempfile import unittest  import torch  fr...

[View in documentation](test_processing_colqwen2.py_docs.md)

### `skip_processor_without_typed_kwargs`

Occurrences: 10

Context: ...cessor_class(**processor_components)         self.skip_processor_without_typed_kwargs(processor)         input_str = self.prepare_text_...

[View in documentation](test_processing_colqwen2.py_docs.md)

### `tearDownClass`

Occurrences: 1

Context: ...kwargs).image_processor      @classmethod     def tearDownClass(cls):         shutil.rmtree(cls.tmpdirname)      ...

[View in documentation](test_processing_colqwen2.py_docs.md)

### `tempfile`

Occurrences: 2

Context: ... the ColQwen2 processor."""  import shutil import tempfile import unittest  import torch  from transformers ...

[View in documentation](test_processing_colqwen2.py_docs.md)

### `test_doubly_passed_kwargs`

Occurrences: 1

Context: ...self.images_input_name][0][0].mean(), 0)      def test_doubly_passed_kwargs(self):         if "image_processor" not in self.p...

[View in documentation](test_processing_colqwen2.py_docs.md)

### `test_get_num_vision_tokens`

Occurrences: 2

Context: ...ls.llava.test_processing_llava.LlavaProcessorTest.test_get_num_vision_tokens     def test_get_num_vision_tokens(self):        ...

[View in documentation](test_processing_colqwen2.py_docs.md)

### `test_image_processor_defaults_preserved_by_image_kwargs`

Occurrences: 1

Context: ...ts[self.text_input_name].shape[-1], 117)      def test_image_processor_defaults_preserved_by_image_kwargs(self):         """         We use do_rescale=True...

[View in documentation](test_processing_colqwen2.py_docs.md)

### `test_kwargs_overrides_default_image_processor_kwargs`

Occurrences: 1

Context: ...ts[self.text_input_name].shape[-1], 112)      def test_kwargs_overrides_default_image_processor_kwargs(self):         if "image_processor" not in self.p...

[View in documentation](test_processing_colqwen2.py_docs.md)

### `test_kwargs_overrides_default_tokenizer_kwargs`

Occurrences: 1

Context: ...self.images_input_name][0][0].mean(), 0)      def test_kwargs_overrides_default_tokenizer_kwargs(self):         if "image_processor" not in self.p...

[View in documentation](test_processing_colqwen2.py_docs.md)

### `test_model_input_names`

Occurrences: 1

Context: ...Can process only text or images at a time     def test_model_input_names(self):         processor = self.get_processor()  ...

[View in documentation](test_processing_colqwen2.py_docs.md)

### `test_process_images`

Occurrences: 1

Context: ...ual(len(output["num_image_patches"]), 3)      def test_process_images(self):         # Processor configuration         ...

[View in documentation](test_processing_colqwen2.py_docs.md)

### `test_process_queries`

Occurrences: 1

Context: ...lues"].shape, torch.Size([1, 56, 1176]))      def test_process_queries(self):         # Inputs         queries = [      ...

[View in documentation](test_processing_colqwen2.py_docs.md)

### `test_processing_common`

Occurrences: 1

Context: ...formers.utils import is_vision_available  from ...test_processing_common import ProcessorTesterMixin   if is_vision_availa...

[View in documentation](test_processing_colqwen2.py_docs.md)

### `test_processing_llava`

Occurrences: 1

Context: ...tmpdirname)      # Copied from tests.models.llava.test_processing_llava.LlavaProcessorTest.test_get_num_vision_tokens    ...

[View in documentation](test_processing_colqwen2.py_docs.md)

### `test_processor_text_has_no_visual`

Occurrences: 1

Context: ...cess text+image inputs at the same time")     def test_processor_text_has_no_visual(self):         pass ...

[View in documentation](test_processing_colqwen2.py_docs.md)

### `test_sentencepiece`

Occurrences: 1

Context: ...or,     )  SAMPLE_VOCAB = get_tests_dir("fixtures/test_sentencepiece.model")   @require_torch @require_vision class Co...

[View in documentation](test_processing_colqwen2.py_docs.md)

### `test_structured_kwargs_nested`

Occurrences: 1

Context: ...      return_tensors="pt",             )      def test_structured_kwargs_nested(self):         if "image_processor" not in self.p...

[View in documentation](test_processing_colqwen2.py_docs.md)

### `test_structured_kwargs_nested_from_dict`

Occurrences: 1

Context: ...uts[self.text_input_name].shape[-1], 76)      def test_structured_kwargs_nested_from_dict(self):         if "image_processor" not in self.p...

[View in documentation](test_processing_colqwen2.py_docs.md)

### `test_tokenizer_defaults_preserved_by_kwargs`

Occurrences: 1

Context: ...ne of images or text as input at a time.      def test_tokenizer_defaults_preserved_by_kwargs(self):         if "image_processor" not in self.p...

[View in documentation](test_processing_colqwen2.py_docs.md)

### `test_unstructured_kwargs`

Occurrences: 1

Context: ...self.images_input_name][0][0].mean(), 0)      def test_unstructured_kwargs(self):         if "image_processor" not in self.p...

[View in documentation](test_processing_colqwen2.py_docs.md)

### `test_unstructured_kwargs_batched`

Occurrences: 1

Context: ...uts[self.text_input_name].shape[-1], 76)      def test_unstructured_kwargs_batched(self):         if "image_processor" not in self.p...

[View in documentation](test_processing_colqwen2.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...lqwen2 import ColQwen2Processor from transformers.testing_utils import get_tests_dir, require_torch, require_visi...

[View in documentation](test_processing_colqwen2.py_docs.md)

### `tests.models.llava.test_processing_llava.LlavaProcessorTest.test_get_num_vision_tokens`

Occurrences: 1

Context: ... shutil.rmtree(cls.tmpdirname)      # Copied from tests.models.llava.test_processing_llava.LlavaProcessorTest.test_get_num_vision_tokens     def test_get_num_vision_tokens(self):        ...

[View in documentation](test_processing_colqwen2.py_docs.md)

### `text_input_name`

Occurrences: 5

Context: ...ensors="pt")         self.assertEqual(inputs[self.text_input_name].shape[-1], 117)      def test_image_processor_de...

[View in documentation](test_processing_colqwen2.py_docs.md)

### `text_kwargs`

Occurrences: 2

Context: ...ale": True, "rescale_factor": -1.0},             "text_kwargs": {"padding": "max_length", "max_length": 76},   ...

[View in documentation](test_processing_colqwen2.py_docs.md)

### `torch`

Occurrences: 3

Context: ...rt shutil import tempfile import unittest  import torch  from transformers import AutoProcessor, Qwen2VLP...

[View in documentation](test_processing_colqwen2.py_docs.md)

### `transformers`

Occurrences: 5

Context: ...port tempfile import unittest  import torch  from transformers import AutoProcessor, Qwen2VLProcessor from trans...

[View in documentation](test_processing_colqwen2.py_docs.md)

### `transformers.models.colqwen2.processing_colqwen2`

Occurrences: 1

Context: ...rmers import AutoProcessor, Qwen2VLProcessor from transformers.models.colqwen2.processing_colqwen2 import ColQwen2Processor from transformers.testin...

[View in documentation](test_processing_colqwen2.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...processing_colqwen2 import ColQwen2Processor from transformers.testing_utils import get_tests_dir, require_torch, require_visi...

[View in documentation](test_processing_colqwen2.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...get_tests_dir, require_torch, require_vision from transformers.utils import is_vision_available  from ...test_processi...

[View in documentation](test_processing_colqwen2.py_docs.md)

### `unittest`

Occurrences: 3

Context: ...ocessor."""  import shutil import tempfile import unittest  import torch  from transformers import AutoProce...

[View in documentation](test_processing_colqwen2.py_docs.md)

