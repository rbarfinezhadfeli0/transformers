# Keywords: test_processing_got_ocr2.py

**File**: `tests/models/got_ocr2/test_processing_got_ocr2.py`
**Keywords extracted**: 51

---

## Keyword Index

### `AutoProcessor`

Occurrences: 3

Context: ...empfile import unittest  from transformers import AutoProcessor, GotOcr2Processor, PreTrainedTokenizerFast from t...

[View in documentation](test_processing_got_ocr2.py_docs.md)

### `GotOcr2ImageProcessor`

Occurrences: 2

Context: ..._vision_available():     from transformers import GotOcr2ImageProcessor   @require_vision class GotOcr2ProcessorTest(Proc...

[View in documentation](test_processing_got_ocr2.py_docs.md)

### `GotOcr2ProcessorTest`

Occurrences: 1

Context: ...ort GotOcr2ImageProcessor   @require_vision class GotOcr2ProcessorTest(ProcessorTesterMixin, unittest.TestCase):     pro...

[View in documentation](test_processing_got_ocr2.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_processing_got_ocr2.py_docs.md)

### `PreTrainedTokenizerFast`

Occurrences: 2

Context: ...nsformers import AutoProcessor, GotOcr2Processor, PreTrainedTokenizerFast from transformers.testing_utils import require_vi...

[View in documentation](test_processing_got_ocr2.py_docs.md)

### `ProcessorTesterMixin`

Occurrences: 2

Context: ..._available  from ...test_processing_common import ProcessorTesterMixin   if is_vision_available():     from transformers...

[View in documentation](test_processing_got_ocr2.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...tOcr2ProcessorTest(ProcessorTesterMixin, unittest.TestCase):     processor_class = GotOcr2Processor      @cl...

[View in documentation](test_processing_got_ocr2.py_docs.md)

### `batch_size`

Occurrences: 2

Context: ...cessor()          text = self.prepare_text_inputs(batch_size=3, modalities="image")         image_inputs = sel...

[View in documentation](test_processing_got_ocr2.py_docs.md)

### `crop_to_patches`

Occurrences: 1

Context: ...uts = processor(image_input, return_tensors="pt", crop_to_patches=True, max_patches=6)         self.assertEqual(inp...

[View in documentation](test_processing_got_ocr2.py_docs.md)

### `from_pretrained`

Occurrences: 3

Context: ...sor()         tokenizer = PreTrainedTokenizerFast.from_pretrained("stepfun-ai/GOT-OCR-2.0-hf")         processor_kw...

[View in documentation](test_processing_got_ocr2.py_docs.md)

### `get_image_processor`

Occurrences: 1

Context: ...ned(self.tmpdirname, **kwargs).tokenizer      def get_image_processor(self, **kwargs):         return AutoProcessor.fro...

[View in documentation](test_processing_got_ocr2.py_docs.md)

### `get_processor`

Occurrences: 2

Context: ... test_ocr_queries(self):         processor = self.get_processor()         image_input = self.prepare_image_inputs...

[View in documentation](test_processing_got_ocr2.py_docs.md)

### `get_tokenizer`

Occurrences: 1

Context: ...ls.image_token = processor.img_pad_token      def get_tokenizer(self, **kwargs):         return AutoProcessor.fro...

[View in documentation](test_processing_got_ocr2.py_docs.md)

### `ignore_errors`

Occurrences: 1

Context: ...Class(cls):         shutil.rmtree(cls.tmpdirname, ignore_errors=True)      def test_ocr_queries(self):         pr...

[View in documentation](test_processing_got_ocr2.py_docs.md)

### `image_input`

Occurrences: 8

Context: ...         processor = self.get_processor()         image_input = self.prepare_image_inputs()         inputs = pr...

[View in documentation](test_processing_got_ocr2.py_docs.md)

### `image_inputs`

Occurrences: 2

Context: ..._inputs(batch_size=3, modalities="image")         image_inputs = self.prepare_image_inputs(batch_size=3)        ...

[View in documentation](test_processing_got_ocr2.py_docs.md)

### `image_inputs_nested`

Occurrences: 4

Context: ... # Call with nested list of vision inputs         image_inputs_nested = [[image] if not isinstance(image, list) else im...

[View in documentation](test_processing_got_ocr2.py_docs.md)

### `image_processor`

Occurrences: 3

Context: ...     cls.tmpdirname = tempfile.mkdtemp()          image_processor = GotOcr2ImageProcessor()         tokenizer = Pre...

[View in documentation](test_processing_got_ocr2.py_docs.md)

### `image_token`

Occurrences: 1

Context: ...essor.save_pretrained(cls.tmpdirname)         cls.image_token = processor.img_pad_token      def get_tokenizer(...

[View in documentation](test_processing_got_ocr2.py_docs.md)

### `img_pad_token`

Occurrences: 1

Context: ...s.tmpdirname)         cls.image_token = processor.img_pad_token      def get_tokenizer(self, **kwargs):         r...

[View in documentation](test_processing_got_ocr2.py_docs.md)

### `input_ids`

Occurrences: 6

Context: ...rn_tensors="pt")         self.assertEqual(inputs["input_ids"].shape, (1, 286))         self.assertEqual(input...

[View in documentation](test_processing_got_ocr2.py_docs.md)

### `inputs_dict_nested`

Occurrences: 2

Context: ...st) else image for image in image_inputs]         inputs_dict_nested = {"text": text, "images": image_inputs_nested}  ...

[View in documentation](test_processing_got_ocr2.py_docs.md)

### `inputs_dict_no_vision`

Occurrences: 2

Context: ...sted[0] = []         text[0] = plain_text         inputs_dict_no_vision = {"text": text, "images": image_inputs_nested}  ...

[View in documentation](test_processing_got_ocr2.py_docs.md)

### `inputs_nested`

Occurrences: 2

Context: ...xt": text, "images": image_inputs_nested}         inputs_nested = processor(**inputs_dict_no_vision, **processing...

[View in documentation](test_processing_got_ocr2.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...ort require_vision from transformers.utils import is_vision_available  from ...test_processing_common import ProcessorT...

[View in documentation](test_processing_got_ocr2.py_docs.md)

### `max_patches`

Occurrences: 1

Context: ...input, return_tensors="pt", crop_to_patches=True, max_patches=6)         self.assertEqual(inputs["input_ids"].s...

[View in documentation](test_processing_got_ocr2.py_docs.md)

### `multi_page`

Occurrences: 3

Context: ...([image_input, image_input], return_tensors="pt", multi_page=True, format=True)         self.assertEqual(input...

[View in documentation](test_processing_got_ocr2.py_docs.md)

### `pixel_values`

Occurrences: 6

Context: ...shape, (1, 286))         self.assertEqual(inputs["pixel_values"].shape, (1, 3, 384, 384))          inputs = proc...

[View in documentation](test_processing_got_ocr2.py_docs.md)

### `plain_text`

Occurrences: 2

Context: ...e samples with no associated vision input         plain_text = "lower newer"         image_inputs_nested[0] = ...

[View in documentation](test_processing_got_ocr2.py_docs.md)

### `prepare_image_inputs`

Occurrences: 2

Context: ...= self.get_processor()         image_input = self.prepare_image_inputs()         inputs = processor(image_input, return_...

[View in documentation](test_processing_got_ocr2.py_docs.md)

### `prepare_text_inputs`

Occurrences: 1

Context: ...essor = self.get_processor()          text = self.prepare_text_inputs(batch_size=3, modalities="image")         image_i...

[View in documentation](test_processing_got_ocr2.py_docs.md)

### `processing_kwargs`

Occurrences: 3

Context: ...= self.prepare_image_inputs(batch_size=3)         processing_kwargs = {"return_tensors": "pt", "padding": True, "mult...

[View in documentation](test_processing_got_ocr2.py_docs.md)

### `processor_class`

Occurrences: 1

Context: ...est(ProcessorTesterMixin, unittest.TestCase):     processor_class = GotOcr2Processor      @classmethod     def setU...

[View in documentation](test_processing_got_ocr2.py_docs.md)

### `processor_kwargs`

Occurrences: 2

Context: ...m_pretrained("stepfun-ai/GOT-OCR-2.0-hf")         processor_kwargs = {}         processor = GotOcr2Processor(image_p...

[View in documentation](test_processing_got_ocr2.py_docs.md)

### `require_vision`

Occurrences: 2

Context: ...enizerFast from transformers.testing_utils import require_vision from transformers.utils import is_vision_availabl...

[View in documentation](test_processing_got_ocr2.py_docs.md)

### `return_tensors`

Occurrences: 7

Context: ..._inputs()         inputs = processor(image_input, return_tensors="pt")         self.assertEqual(inputs["input_ids"...

[View in documentation](test_processing_got_ocr2.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ... tokenizer, **processor_kwargs)         processor.save_pretrained(cls.tmpdirname)         cls.image_token = process...

[View in documentation](test_processing_got_ocr2.py_docs.md)

### `setUpClass`

Occurrences: 1

Context: ...lass = GotOcr2Processor      @classmethod     def setUpClass(cls):         cls.tmpdirname = tempfile.mkdtemp()...

[View in documentation](test_processing_got_ocr2.py_docs.md)

### `shutil`

Occurrences: 2

Context: ...ions and # limitations under the License.  import shutil import tempfile import unittest  from transformer...

[View in documentation](test_processing_got_ocr2.py_docs.md)

### `tearDownClass`

Occurrences: 1

Context: ...kwargs).image_processor      @classmethod     def tearDownClass(cls):         shutil.rmtree(cls.tmpdirname, ignor...

[View in documentation](test_processing_got_ocr2.py_docs.md)

### `tempfile`

Occurrences: 2

Context: ...itations under the License.  import shutil import tempfile import unittest  from transformers import AutoPro...

[View in documentation](test_processing_got_ocr2.py_docs.md)

### `test_ocr_queries`

Occurrences: 1

Context: ...tree(cls.tmpdirname, ignore_errors=True)      def test_ocr_queries(self):         processor = self.get_processor()  ...

[View in documentation](test_processing_got_ocr2.py_docs.md)

### `test_processing_common`

Occurrences: 1

Context: ...formers.utils import is_vision_available  from ...test_processing_common import ProcessorTesterMixin   if is_vision_availa...

[View in documentation](test_processing_got_ocr2.py_docs.md)

### `test_processor_text_has_no_visual`

Occurrences: 1

Context: ..."pixel_values"].shape, (7, 3, 384, 384))      def test_processor_text_has_no_visual(self):         # Overwritten: requires `multi_pag...

[View in documentation](test_processing_got_ocr2.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...cessor, PreTrainedTokenizerFast from transformers.testing_utils import require_vision from transformers.utils imp...

[View in documentation](test_processing_got_ocr2.py_docs.md)

### `text_input_name`

Occurrences: 3

Context: ...**processing_kwargs)         self.assertTrue(self.text_input_name in inputs)          # Call with one of the sample...

[View in documentation](test_processing_got_ocr2.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...port shutil import tempfile import unittest  from transformers import AutoProcessor, GotOcr2Processor, PreTraine...

[View in documentation](test_processing_got_ocr2.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...r, GotOcr2Processor, PreTrainedTokenizerFast from transformers.testing_utils import require_vision from transformers.utils imp...

[View in documentation](test_processing_got_ocr2.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...sformers.testing_utils import require_vision from transformers.utils import is_vision_available  from ...test_processi...

[View in documentation](test_processing_got_ocr2.py_docs.md)

### `unittest`

Occurrences: 2

Context: ...he License.  import shutil import tempfile import unittest  from transformers import AutoProcessor, GotOcr2P...

[View in documentation](test_processing_got_ocr2.py_docs.md)

