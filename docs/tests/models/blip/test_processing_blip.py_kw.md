# Keywords: test_processing_blip.py

**File**: `tests/models/blip/test_processing_blip.py`
**Keywords extracted**: 70

---

## Keyword Index

### `AutoProcessor`

Occurrences: 3

Context: ..._vision_available():     from transformers import AutoProcessor, BertTokenizer, BlipImageProcessor, BlipProcessor...

[View in documentation](test_processing_blip.py_docs.md)

### `BertModel`

Occurrences: 1

Context: ....from_pretrained("hf-internal-testing/tiny-random-BertModel")          processor = BlipProcessor(image_proces...

[View in documentation](test_processing_blip.py_docs.md)

### `BertTokenizer`

Occurrences: 2

Context: ...le():     from transformers import AutoProcessor, BertTokenizer, BlipImageProcessor, BlipProcessor, PreTrainedTok...

[View in documentation](test_processing_blip.py_docs.md)

### `BlipImageProcessor`

Occurrences: 3

Context: ...transformers import AutoProcessor, BertTokenizer, BlipImageProcessor, BlipProcessor, PreTrainedTokenizerFast   @requir...

[View in documentation](test_processing_blip.py_docs.md)

### `BlipProcessor`

Occurrences: 9

Context: ...AutoProcessor, BertTokenizer, BlipImageProcessor, BlipProcessor, PreTrainedTokenizerFast   @require_vision class ...

[View in documentation](test_processing_blip.py_docs.md)

### `BlipProcessorTest`

Occurrences: 1

Context: ..., PreTrainedTokenizerFast   @require_vision class BlipProcessorTest(ProcessorTesterMixin, unittest.TestCase):     pro...

[View in documentation](test_processing_blip.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2022 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_processing_blip.py_docs.md)

### `PreTrainedTokenizerFast`

Occurrences: 2

Context: ...BertTokenizer, BlipImageProcessor, BlipProcessor, PreTrainedTokenizerFast   @require_vision class BlipProcessorTest(Process...

[View in documentation](test_processing_blip.py_docs.md)

### `ProcessorTesterMixin`

Occurrences: 2

Context: ..._available  from ...test_processing_common import ProcessorTesterMixin   if is_vision_available():     from transformers...

[View in documentation](test_processing_blip.py_docs.md)

### `TemporaryDirectory`

Occurrences: 1

Context: ..._additional_features(self):         with tempfile.TemporaryDirectory() as tmpdir:             processor = BlipProcesso...

[View in documentation](test_processing_blip.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ... BlipProcessorTest(ProcessorTesterMixin, unittest.TestCase):     processor_class = BlipProcessor      @class...

[View in documentation](test_processing_blip.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...hen no input is passed         with pytest.raises(ValueError):             processor()      def test_tokenizer...

[View in documentation](test_processing_blip.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ...st(inputs.keys()), ["pixel_values", "input_ids", "attention_mask"])          # test if it raises when no input is ...

[View in documentation](test_processing_blip.py_docs.md)

### `batch_decode`

Occurrences: 2

Context: ... 1, 8, 9]]          decoded_processor = processor.batch_decode(predicted_ids)         decoded_tok = tokenizer.ba...

[View in documentation](test_processing_blip.py_docs.md)

### `batch_size`

Occurrences: 1

Context: ...]         image_input = self.prepare_image_inputs(batch_size=2)         inputs = processor(             text=i...

[View in documentation](test_processing_blip.py_docs.md)

### `bos_token`

Occurrences: 2

Context: ...        tokenizer_add_kwargs = self.get_tokenizer(bos_token="(BOS)", eos_token="(EOS)")             image_pro...

[View in documentation](test_processing_blip.py_docs.md)

### `crop_size`

Occurrences: 1

Context: ...put,             return_tensors="pt",             crop_size={"height": 214, "width": 214},             size={...

[View in documentation](test_processing_blip.py_docs.md)

### `decoded_processor`

Occurrences: 2

Context: ..., 5, 8, 1, 0, 8], [3, 4, 3, 1, 1, 8, 9]]          decoded_processor = processor.batch_decode(predicted_ids)         d...

[View in documentation](test_processing_blip.py_docs.md)

### `decoded_tok`

Occurrences: 2

Context: ...r = processor.batch_decode(predicted_ids)         decoded_tok = tokenizer.batch_decode(predicted_ids)          ...

[View in documentation](test_processing_blip.py_docs.md)

### `do_normalize`

Occurrences: 2

Context: ...e_processor_add_kwargs = self.get_image_processor(do_normalize=False, padding_value=1.0)              processor ...

[View in documentation](test_processing_blip.py_docs.md)

### `encoded_processor`

Occurrences: 2

Context: ...ssor)          input_str = "lower newer"          encoded_processor = processor(text=input_str)          encoded_tok ...

[View in documentation](test_processing_blip.py_docs.md)

### `encoded_tok`

Occurrences: 3

Context: ...ed_processor = processor(text=input_str)          encoded_tok = tokenizer(input_str, return_token_type_ids=Fals...

[View in documentation](test_processing_blip.py_docs.md)

### `eos_token`

Occurrences: 2

Context: ...dd_kwargs = self.get_tokenizer(bos_token="(BOS)", eos_token="(EOS)")             image_processor_add_kwargs =...

[View in documentation](test_processing_blip.py_docs.md)

### `from_pretrained`

Occurrences: 4

Context: ...mageProcessor()         tokenizer = BertTokenizer.from_pretrained("hf-internal-testing/tiny-random-BertModel")     ...

[View in documentation](test_processing_blip.py_docs.md)

### `get_attributes`

Occurrences: 1

Context: ... if "image_processor" not in self.processor_class.get_attributes():             self.skipTest(f"image_processor at...

[View in documentation](test_processing_blip.py_docs.md)

### `get_component`

Occurrences: 2

Context: ...processor_class}")         image_processor = self.get_component("image_processor")         tokenizer = self.get_c...

[View in documentation](test_processing_blip.py_docs.md)

### `get_image_processor`

Occurrences: 7

Context: ...ned(self.tmpdirname, **kwargs).tokenizer      def get_image_processor(self, **kwargs):         return AutoProcessor.fro...

[View in documentation](test_processing_blip.py_docs.md)

### `get_tokenizer`

Occurrences: 7

Context: ...rocessor.save_pretrained(cls.tmpdirname)      def get_tokenizer(self, **kwargs):         return AutoProcessor.fro...

[View in documentation](test_processing_blip.py_docs.md)

### `get_vocab`

Occurrences: 2

Context: ...  )          self.assertEqual(processor.tokenizer.get_vocab(), tokenizer_add_kwargs.get_vocab())         self...

[View in documentation](test_processing_blip.py_docs.md)

### `ignore_errors`

Occurrences: 1

Context: ...Class(cls):         shutil.rmtree(cls.tmpdirname, ignore_errors=True)      def test_save_load_pretrained_addition...

[View in documentation](test_processing_blip.py_docs.md)

### `image_input`

Occurrences: 7

Context: ...enizer, image_processor=image_processor)          image_input = self.prepare_image_inputs()          input_feat...

[View in documentation](test_processing_blip.py_docs.md)

### `image_processor`

Occurrences: 25

Context: ...     cls.tmpdirname = tempfile.mkdtemp()          image_processor = BlipImageProcessor()         tokenizer = BertTo...

[View in documentation](test_processing_blip.py_docs.md)

### `image_processor_add_kwargs`

Occurrences: 2

Context: ...bos_token="(BOS)", eos_token="(EOS)")             image_processor_add_kwargs = self.get_image_processor(do_normalize=False, pa...

[View in documentation](test_processing_blip.py_docs.md)

### `input_feat_extract`

Occurrences: 3

Context: ...mage_input = self.prepare_image_inputs()          input_feat_extract = image_processor(image_input, return_tensors="np...

[View in documentation](test_processing_blip.py_docs.md)

### `input_ids`

Occurrences: 2

Context: ...tListEqual(list(inputs.keys()), ["pixel_values", "input_ids", "attention_mask"])          # test if it raises...

[View in documentation](test_processing_blip.py_docs.md)

### `input_processor`

Occurrences: 2

Context: ...ocessor(image_input, return_tensors="np")         input_processor = processor(images=image_input, return_tensors="n...

[View in documentation](test_processing_blip.py_docs.md)

### `input_str`

Occurrences: 7

Context: ...enizer, image_processor=image_processor)          input_str = "lower newer"          encoded_processor = proc...

[View in documentation](test_processing_blip.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...ch, require_vision from transformers.utils import is_vision_available  from ...test_processing_common import ProcessorT...

[View in documentation](test_processing_blip.py_docs.md)

### `max_length`

Occurrences: 1

Context: ... 214},             padding="longest",             max_length=76,         )         self.assertEqual(inputs["pi...

[View in documentation](test_processing_blip.py_docs.md)

### `padding_value`

Occurrences: 2

Context: ...gs = self.get_image_processor(do_normalize=False, padding_value=1.0)              processor = BlipProcessor.from_...

[View in documentation](test_processing_blip.py_docs.md)

### `pixel_values`

Occurrences: 2

Context: ...      self.assertListEqual(list(inputs.keys()), ["pixel_values", "input_ids", "attention_mask"])          # test...

[View in documentation](test_processing_blip.py_docs.md)

### `predicted_ids`

Occurrences: 3

Context: ...enizer, image_processor=image_processor)          predicted_ids = [[1, 4, 5, 8, 1, 0, 8], [3, 4, 3, 1, 1, 8, 9]] ...

[View in documentation](test_processing_blip.py_docs.md)

### `prepare_image_inputs`

Occurrences: 3

Context: ...ssor=image_processor)          image_input = self.prepare_image_inputs()          input_feat_extract = image_processor(i...

[View in documentation](test_processing_blip.py_docs.md)

### `processor_class`

Occurrences: 4

Context: ...est(ProcessorTesterMixin, unittest.TestCase):     processor_class = BlipProcessor      @classmethod     def setUpCl...

[View in documentation](test_processing_blip.py_docs.md)

### `pytest`

Occurrences: 2

Context: ...rt shutil import tempfile import unittest  import pytest  from transformers.testing_utils import require_t...

[View in documentation](test_processing_blip.py_docs.md)

### `require_torch`

Occurrences: 2

Context: ...rt pytest  from transformers.testing_utils import require_torch, require_vision from transformers.utils import is...

[View in documentation](test_processing_blip.py_docs.md)

### `require_vision`

Occurrences: 3

Context: ... transformers.testing_utils import require_torch, require_vision from transformers.utils import is_vision_availabl...

[View in documentation](test_processing_blip.py_docs.md)

### `return_tensors`

Occurrences: 3

Context: ...input_feat_extract = image_processor(image_input, return_tensors="np")         input_processor = processor(images=...

[View in documentation](test_processing_blip.py_docs.md)

### `return_token_type_ids`

Occurrences: 1

Context: ..._str)          encoded_tok = tokenizer(input_str, return_token_type_ids=False)          for key in encoded_tok:          ...

[View in documentation](test_processing_blip.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...or(image_processor, tokenizer)          processor.save_pretrained(cls.tmpdirname)      def get_tokenizer(self, **kw...

[View in documentation](test_processing_blip.py_docs.md)

### `setUpClass`

Occurrences: 1

Context: ...r_class = BlipProcessor      @classmethod     def setUpClass(cls):         cls.tmpdirname = tempfile.mkdtemp()...

[View in documentation](test_processing_blip.py_docs.md)

### `shutil`

Occurrences: 2

Context: ...sions and # limitations under the License. import shutil import tempfile import unittest  import pytest  f...

[View in documentation](test_processing_blip.py_docs.md)

### `skip_processor_without_typed_kwargs`

Occurrences: 1

Context: ...er, image_processor=image_processor)         self.skip_processor_without_typed_kwargs(processor)          input_str = ["lower newer", "...

[View in documentation](test_processing_blip.py_docs.md)

### `tearDownClass`

Occurrences: 1

Context: ...kwargs).image_processor      @classmethod     def tearDownClass(cls):         shutil.rmtree(cls.tmpdirname, ignor...

[View in documentation](test_processing_blip.py_docs.md)

### `tempfile`

Occurrences: 3

Context: ...mitations under the License. import shutil import tempfile import unittest  import pytest  from transformers...

[View in documentation](test_processing_blip.py_docs.md)

### `test_image_processor`

Occurrences: 1

Context: ...sor.image_processor, BlipImageProcessor)      def test_image_processor(self):         image_processor = self.get_image_p...

[View in documentation](test_processing_blip.py_docs.md)

### `test_processing_common`

Occurrences: 1

Context: ...formers.utils import is_vision_available  from ...test_processing_common import ProcessorTesterMixin   if is_vision_availa...

[View in documentation](test_processing_blip.py_docs.md)

### `test_processor`

Occurrences: 1

Context: ...ncoded_tok[key], encoded_processor[key])      def test_processor(self):         image_processor = self.get_image_p...

[View in documentation](test_processing_blip.py_docs.md)

### `test_save_load_pretrained_additional_features`

Occurrences: 1

Context: ...tree(cls.tmpdirname, ignore_errors=True)      def test_save_load_pretrained_additional_features(self):         with tempfile.TemporaryDirectory()...

[View in documentation](test_processing_blip.py_docs.md)

### `test_tokenizer`

Occurrences: 1

Context: ... input_processor[key].sum(), delta=1e-2)      def test_tokenizer(self):         image_processor = self.get_image_p...

[View in documentation](test_processing_blip.py_docs.md)

### `test_tokenizer_decode`

Occurrences: 1

Context: ...ses(ValueError):             processor()      def test_tokenizer_decode(self):         image_processor = self.get_image_p...

[View in documentation](test_processing_blip.py_docs.md)

### `test_unstructured_kwargs_batched`

Occurrences: 1

Context: ...)      @require_torch     @require_vision     def test_unstructured_kwargs_batched(self):         if "image_processor" not in self.p...

[View in documentation](test_processing_blip.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...import unittest  import pytest  from transformers.testing_utils import require_torch, require_vision from transfo...

[View in documentation](test_processing_blip.py_docs.md)

### `to_json_string`

Occurrences: 2

Context: ...       self.assertEqual(processor.image_processor.to_json_string(), image_processor_add_kwargs.to_json_string())  ...

[View in documentation](test_processing_blip.py_docs.md)

### `tokenizer_add_kwargs`

Occurrences: 2

Context: ...   processor.save_pretrained(tmpdir)              tokenizer_add_kwargs = self.get_tokenizer(bos_token="(BOS)", eos_token...

[View in documentation](test_processing_blip.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...ort tempfile import unittest  import pytest  from transformers.testing_utils import require_torch, require_visio...

[View in documentation](test_processing_blip.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...ort tempfile import unittest  import pytest  from transformers.testing_utils import require_torch, require_vision from transfo...

[View in documentation](test_processing_blip.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...g_utils import require_torch, require_vision from transformers.utils import is_vision_available  from ...test_processi...

[View in documentation](test_processing_blip.py_docs.md)

### `unittest`

Occurrences: 2

Context: ...the License. import shutil import tempfile import unittest  import pytest  from transformers.testing_utils i...

[View in documentation](test_processing_blip.py_docs.md)

