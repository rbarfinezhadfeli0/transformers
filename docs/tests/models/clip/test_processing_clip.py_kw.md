# Keywords: test_processing_clip.py

**File**: `tests/models/clip/test_processing_clip.py`
**Keywords extracted**: 63

---

## Keyword Index

### `AutoTokenizer`

Occurrences: 2

Context: ...unittest  import pytest  from transformers import AutoTokenizer, CLIPTokenizer, CLIPTokenizerFast from transforme...

[View in documentation](test_processing_clip.py_docs.md)

### `CLIPImageProcessor`

Occurrences: 7

Context: ..._vision_available():     from transformers import CLIPImageProcessor, CLIPProcessor   TEST_MODEL_PATH = "openai/clip-v...

[View in documentation](test_processing_clip.py_docs.md)

### `CLIPProcessorTest`

Occurrences: 1

Context: ...ai/clip-vit-base-patch32"   @require_vision class CLIPProcessorTest(ProcessorTesterMixin, unittest.TestCase):     pro...

[View in documentation](test_processing_clip.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2021 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_processing_clip.py_docs.md)

### `ProcessorTesterMixin`

Occurrences: 2

Context: ..._available  from ...test_processing_common import ProcessorTesterMixin   if is_vision_available():     from transformers...

[View in documentation](test_processing_clip.py_docs.md)

### `TemporaryDirectory`

Occurrences: 2

Context: ...self.get_image_processor()          with tempfile.TemporaryDirectory() as tmpdir:             processor_slow = CLIPPro...

[View in documentation](test_processing_clip.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ... CLIPProcessorTest(ProcessorTesterMixin, unittest.TestCase):     processor_class = CLIPProcessor      @class...

[View in documentation](test_processing_clip.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...hen no input is passed         with pytest.raises(ValueError):             processor()      def test_tokenizer...

[View in documentation](test_processing_clip.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ...assertSetEqual(set(inputs.keys()), {"input_ids", "attention_mask", "pixel_values"})          # test if it raises w...

[View in documentation](test_processing_clip.py_docs.md)

### `batch_decode`

Occurrences: 2

Context: ... 1, 8, 9]]          decoded_processor = processor.batch_decode(predicted_ids)         decoded_tok = tokenizer.ba...

[View in documentation](test_processing_clip.py_docs.md)

### `bos_token`

Occurrences: 2

Context: ...dd_kwargs = CLIPTokenizer.from_pretrained(tmpdir, bos_token="(BOS)", eos_token="(EOS)")             image_pro...

[View in documentation](test_processing_clip.py_docs.md)

### `decoded_processor`

Occurrences: 2

Context: ..., 5, 8, 1, 0, 8], [3, 4, 3, 1, 1, 8, 9]]          decoded_processor = processor.batch_decode(predicted_ids)         d...

[View in documentation](test_processing_clip.py_docs.md)

### `decoded_tok`

Occurrences: 2

Context: ...r = processor.batch_decode(predicted_ids)         decoded_tok = tokenizer.batch_decode(predicted_ids)          ...

[View in documentation](test_processing_clip.py_docs.md)

### `do_normalize`

Occurrences: 2

Context: ...rocessor.from_pretrained(                 tmpdir, do_normalize=False, padding_value=1.0             )           ...

[View in documentation](test_processing_clip.py_docs.md)

### `encoded_processor`

Occurrences: 2

Context: ...ssor)          input_str = "lower newer"          encoded_processor = processor(text=input_str)          encoded_tok ...

[View in documentation](test_processing_clip.py_docs.md)

### `encoded_tok`

Occurrences: 3

Context: ...ed_processor = processor(text=input_str)          encoded_tok = tokenizer(input_str)          for key in encode...

[View in documentation](test_processing_clip.py_docs.md)

### `eos_token`

Occurrences: 2

Context: ...enizer.from_pretrained(tmpdir, bos_token="(BOS)", eos_token="(EOS)")             image_processor_add_kwargs =...

[View in documentation](test_processing_clip.py_docs.md)

### `from_pretrained`

Occurrences: 10

Context: ...pfile.mkdtemp()         tokenizer = AutoTokenizer.from_pretrained(TEST_MODEL_PATH)         image_processor = CLIPIm...

[View in documentation](test_processing_clip.py_docs.md)

### `get_image_processor`

Occurrences: 7

Context: ...s.tmpdirname, **kwargs)      @classmethod     def get_image_processor(cls, **kwargs):         return CLIPImageProcessor...

[View in documentation](test_processing_clip.py_docs.md)

### `get_rust_tokenizer`

Occurrences: 2

Context: ...s.tmpdirname, **kwargs)      @classmethod     def get_rust_tokenizer(cls, **kwargs):         return CLIPTokenizerFast....

[View in documentation](test_processing_clip.py_docs.md)

### `get_tokenizer`

Occurrences: 7

Context: ...trained(cls.tmpdirname)      @classmethod     def get_tokenizer(cls, **kwargs):         return CLIPTokenizer.from...

[View in documentation](test_processing_clip.py_docs.md)

### `get_vocab`

Occurrences: 8

Context: ...        self.assertEqual(processor_slow.tokenizer.get_vocab(), tokenizer_slow.get_vocab())         self.asser...

[View in documentation](test_processing_clip.py_docs.md)

### `image_input`

Occurrences: 5

Context: ...enizer, image_processor=image_processor)          image_input = self.prepare_image_inputs()          input_imag...

[View in documentation](test_processing_clip.py_docs.md)

### `image_processor`

Occurrences: 30

Context: ...okenizer.from_pretrained(TEST_MODEL_PATH)         image_processor = CLIPImageProcessor.from_pretrained(TEST_MODEL_P...

[View in documentation](test_processing_clip.py_docs.md)

### `image_processor_add_kwargs`

Occurrences: 2

Context: ...bos_token="(BOS)", eos_token="(EOS)")             image_processor_add_kwargs = CLIPImageProcessor.from_pretrained(            ...

[View in documentation](test_processing_clip.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ...        self.assertSetEqual(set(inputs.keys()), {"input_ids", "attention_mask", "pixel_values"})          # t...

[View in documentation](test_processing_clip.py_docs.md)

### `input_image_proc`

Occurrences: 3

Context: ...mage_input = self.prepare_image_inputs()          input_image_proc = image_processor(image_input, return_tensors="np...

[View in documentation](test_processing_clip.py_docs.md)

### `input_processor`

Occurrences: 2

Context: ...ocessor(image_input, return_tensors="np")         input_processor = processor(images=image_input, return_tensors="n...

[View in documentation](test_processing_clip.py_docs.md)

### `input_str`

Occurrences: 5

Context: ...enizer, image_processor=image_processor)          input_str = "lower newer"          encoded_processor = proc...

[View in documentation](test_processing_clip.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...ort require_vision from transformers.utils import is_vision_available  from ...test_processing_common import ProcessorT...

[View in documentation](test_processing_clip.py_docs.md)

### `padding_value`

Occurrences: 2

Context: ...ined(                 tmpdir, do_normalize=False, padding_value=1.0             )              processor = CLIPPr...

[View in documentation](test_processing_clip.py_docs.md)

### `pixel_values`

Occurrences: 1

Context: ...(inputs.keys()), {"input_ids", "attention_mask", "pixel_values"})          # test if it raises when no input is ...

[View in documentation](test_processing_clip.py_docs.md)

### `predicted_ids`

Occurrences: 3

Context: ...enizer, image_processor=image_processor)          predicted_ids = [[1, 4, 5, 8, 1, 0, 8], [3, 4, 3, 1, 1, 8, 9]] ...

[View in documentation](test_processing_clip.py_docs.md)

### `prepare_image_inputs`

Occurrences: 2

Context: ...ssor=image_processor)          image_input = self.prepare_image_inputs()          input_image_proc = image_processor(ima...

[View in documentation](test_processing_clip.py_docs.md)

### `processor_class`

Occurrences: 1

Context: ...est(ProcessorTesterMixin, unittest.TestCase):     processor_class = CLIPProcessor      @classmethod     def setUpCl...

[View in documentation](test_processing_clip.py_docs.md)

### `processor_fast`

Occurrences: 7

Context: ...m_pretrained(tmpdir, use_fast=False)              processor_fast = CLIPProcessor(tokenizer=tokenizer_fast, image_p...

[View in documentation](test_processing_clip.py_docs.md)

### `processor_slow`

Occurrences: 7

Context: ...pfile.TemporaryDirectory() as tmpdir:             processor_slow = CLIPProcessor(tokenizer=tokenizer_slow, image_p...

[View in documentation](test_processing_clip.py_docs.md)

### `pytest`

Occurrences: 2

Context: ...rt shutil import tempfile import unittest  import pytest  from transformers import AutoTokenizer, CLIPToke...

[View in documentation](test_processing_clip.py_docs.md)

### `require_vision`

Occurrences: 2

Context: ...enizerFast from transformers.testing_utils import require_vision from transformers.utils import is_vision_availabl...

[View in documentation](test_processing_clip.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ...  input_image_proc = image_processor(image_input, return_tensors="np")         input_processor = processor(images=...

[View in documentation](test_processing_clip.py_docs.md)

### `save_pretrained`

Occurrences: 4

Context: ... tokenizer=tokenizer,         )         processor.save_pretrained(cls.tmpdirname)      @classmethod     def get_tok...

[View in documentation](test_processing_clip.py_docs.md)

### `setUpClass`

Occurrences: 1

Context: ...r_class = CLIPProcessor      @classmethod     def setUpClass(cls):         cls.tmpdirname = tempfile.mkdtemp()...

[View in documentation](test_processing_clip.py_docs.md)

### `shutil`

Occurrences: 2

Context: ...ions and # limitations under the License.  import shutil import tempfile import unittest  import pytest  f...

[View in documentation](test_processing_clip.py_docs.md)

### `tearDownClass`

Occurrences: 1

Context: ...s.tmpdirname, **kwargs)      @classmethod     def tearDownClass(cls):         shutil.rmtree(cls.tmpdirname)      ...

[View in documentation](test_processing_clip.py_docs.md)

### `tempfile`

Occurrences: 4

Context: ...itations under the License.  import shutil import tempfile import unittest  import pytest  from transformers...

[View in documentation](test_processing_clip.py_docs.md)

### `test_image_processor`

Occurrences: 1

Context: ...sor.image_processor, CLIPImageProcessor)      def test_image_processor(self):         image_processor = self.get_image_p...

[View in documentation](test_processing_clip.py_docs.md)

### `test_processing_common`

Occurrences: 1

Context: ...formers.utils import is_vision_available  from ...test_processing_common import ProcessorTesterMixin   if is_vision_availa...

[View in documentation](test_processing_clip.py_docs.md)

### `test_processor`

Occurrences: 1

Context: ...ncoded_tok[key], encoded_processor[key])      def test_processor(self):         image_processor = self.get_image_p...

[View in documentation](test_processing_clip.py_docs.md)

### `test_save_load_pretrained_additional_features`

Occurrences: 1

Context: ...ast.image_processor, CLIPImageProcessor)      def test_save_load_pretrained_additional_features(self):         with tempfile.TemporaryDirectory()...

[View in documentation](test_processing_clip.py_docs.md)

### `test_save_load_pretrained_default`

Occurrences: 1

Context: ...):         shutil.rmtree(cls.tmpdirname)      def test_save_load_pretrained_default(self):         tokenizer_slow = self.get_tokenize...

[View in documentation](test_processing_clip.py_docs.md)

### `test_tokenizer`

Occurrences: 1

Context: ... input_processor[key].sum(), delta=1e-2)      def test_tokenizer(self):         image_processor = self.get_image_p...

[View in documentation](test_processing_clip.py_docs.md)

### `test_tokenizer_decode`

Occurrences: 1

Context: ...ses(ValueError):             processor()      def test_tokenizer_decode(self):         image_processor = self.get_image_p...

[View in documentation](test_processing_clip.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...LIPTokenizer, CLIPTokenizerFast from transformers.testing_utils import require_vision from transformers.utils imp...

[View in documentation](test_processing_clip.py_docs.md)

### `to_json_string`

Occurrences: 6

Context: ...  self.assertEqual(processor_slow.image_processor.to_json_string(), image_processor.to_json_string())         self...

[View in documentation](test_processing_clip.py_docs.md)

### `tokenizer_add_kwargs`

Occurrences: 2

Context: ...   processor.save_pretrained(tmpdir)              tokenizer_add_kwargs = CLIPTokenizer.from_pretrained(tmpdir, bos_token...

[View in documentation](test_processing_clip.py_docs.md)

### `tokenizer_fast`

Occurrences: 4

Context: ...    tokenizer_slow = self.get_tokenizer()         tokenizer_fast = self.get_rust_tokenizer()         image_process...

[View in documentation](test_processing_clip.py_docs.md)

### `tokenizer_slow`

Occurrences: 4

Context: ... test_save_load_pretrained_default(self):         tokenizer_slow = self.get_tokenizer()         tokenizer_fast = s...

[View in documentation](test_processing_clip.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...ort tempfile import unittest  import pytest  from transformers import AutoTokenizer, CLIPTokenizer, CLIPTokenize...

[View in documentation](test_processing_clip.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...oTokenizer, CLIPTokenizer, CLIPTokenizerFast from transformers.testing_utils import require_vision from transformers.utils imp...

[View in documentation](test_processing_clip.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...sformers.testing_utils import require_vision from transformers.utils import is_vision_available  from ...test_processi...

[View in documentation](test_processing_clip.py_docs.md)

### `unittest`

Occurrences: 2

Context: ...he License.  import shutil import tempfile import unittest  import pytest  from transformers import AutoToke...

[View in documentation](test_processing_clip.py_docs.md)

### `use_fast`

Occurrences: 1

Context: ...ssor_slow = CLIPProcessor.from_pretrained(tmpdir, use_fast=False)              processor_fast = CLIPProcesso...

[View in documentation](test_processing_clip.py_docs.md)

