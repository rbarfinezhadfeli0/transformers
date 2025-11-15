# Keywords: test_processing_instructblip.py

**File**: `tests/models/instructblip/test_processing_instructblip.py`
**Keywords extracted**: 64

---

## Keyword Index

### `AutoProcessor`

Occurrences: 4

Context: ...ailable():     from transformers import (         AutoProcessor,         BertTokenizerFast,         BlipImageProc...

[View in documentation](test_processing_instructblip.py_docs.md)

### `BertTokenizerFast`

Occurrences: 3

Context: ...nsformers import (         AutoProcessor,         BertTokenizerFast,         BlipImageProcessor,         GPT2Tokenize...

[View in documentation](test_processing_instructblip.py_docs.md)

### `BlipImageProcessor`

Occurrences: 3

Context: ...AutoProcessor,         BertTokenizerFast,         BlipImageProcessor,         GPT2Tokenizer,         InstructBlipProce...

[View in documentation](test_processing_instructblip.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2023 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_processing_instructblip.py_docs.md)

### `InstructBlipProcessor`

Occurrences: 8

Context: ...lipImageProcessor,         GPT2Tokenizer,         InstructBlipProcessor,         PreTrainedTokenizerFast,     )   @requir...

[View in documentation](test_processing_instructblip.py_docs.md)

### `InstructBlipProcessorTest`

Occurrences: 1

Context: ...ainedTokenizerFast,     )   @require_vision class InstructBlipProcessorTest(ProcessorTesterMixin, unittest.TestCase):     pro...

[View in documentation](test_processing_instructblip.py_docs.md)

### `PreTrainedTokenizerFast`

Occurrences: 2

Context: ...Tokenizer,         InstructBlipProcessor,         PreTrainedTokenizerFast,     )   @require_vision class InstructBlipProces...

[View in documentation](test_processing_instructblip.py_docs.md)

### `ProcessorTesterMixin`

Occurrences: 2

Context: ..._available  from ...test_processing_common import ProcessorTesterMixin   if is_vision_available():     from transformers...

[View in documentation](test_processing_instructblip.py_docs.md)

### `TemporaryDirectory`

Occurrences: 1

Context: ...rmer_tokenizer(),         )         with tempfile.TemporaryDirectory() as tmpdir:             processor.save_pretraine...

[View in documentation](test_processing_instructblip.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...tBlipProcessorTest(ProcessorTesterMixin, unittest.TestCase):     processor_class = InstructBlipProcessor    ...

[View in documentation](test_processing_instructblip.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...hen no input is passed         with pytest.raises(ValueError):             processor()      def test_tokenizer...

[View in documentation](test_processing_instructblip.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ...put_ids", "qformer_attention_mask", "input_ids", "attention_mask", "pixel_values"],         )          # test if i...

[View in documentation](test_processing_instructblip.py_docs.md)

### `batch_decode`

Occurrences: 2

Context: ... 1, 8, 9]]          decoded_processor = processor.batch_decode(predicted_ids)         decoded_tok = tokenizer.ba...

[View in documentation](test_processing_instructblip.py_docs.md)

### `bos_token`

Occurrences: 2

Context: ...        tokenizer_add_kwargs = self.get_tokenizer(bos_token="(BOS)", eos_token="(EOS)")             image_pro...

[View in documentation](test_processing_instructblip.py_docs.md)

### `decoded_processor`

Occurrences: 2

Context: ..., 5, 8, 1, 0, 8], [3, 4, 3, 1, 1, 8, 9]]          decoded_processor = processor.batch_decode(predicted_ids)         d...

[View in documentation](test_processing_instructblip.py_docs.md)

### `decoded_tok`

Occurrences: 2

Context: ...r = processor.batch_decode(predicted_ids)         decoded_tok = tokenizer.batch_decode(predicted_ids)          ...

[View in documentation](test_processing_instructblip.py_docs.md)

### `do_normalize`

Occurrences: 2

Context: ...e_processor_add_kwargs = self.get_image_processor(do_normalize=False, padding_value=1.0)              processor ...

[View in documentation](test_processing_instructblip.py_docs.md)

### `eos_token`

Occurrences: 2

Context: ...dd_kwargs = self.get_tokenizer(bos_token="(BOS)", eos_token="(EOS)")             image_processor_add_kwargs =...

[View in documentation](test_processing_instructblip.py_docs.md)

### `from_pretrained`

Occurrences: 6

Context: ...mageProcessor()         tokenizer = GPT2Tokenizer.from_pretrained("hf-internal-testing/tiny-random-GPT2Model")     ...

[View in documentation](test_processing_instructblip.py_docs.md)

### `get_image_processor`

Occurrences: 6

Context: ...ned(self.tmpdirname, **kwargs).tokenizer      def get_image_processor(self, **kwargs):         return AutoProcessor.fro...

[View in documentation](test_processing_instructblip.py_docs.md)

### `get_qformer_tokenizer`

Occurrences: 5

Context: ...lf.tmpdirname, **kwargs).image_processor      def get_qformer_tokenizer(self, **kwargs):         return AutoProcessor.fro...

[View in documentation](test_processing_instructblip.py_docs.md)

### `get_tokenizer`

Occurrences: 6

Context: ...rocessor.save_pretrained(cls.tmpdirname)      def get_tokenizer(self, **kwargs):         return AutoProcessor.fro...

[View in documentation](test_processing_instructblip.py_docs.md)

### `get_vocab`

Occurrences: 2

Context: ...  )          self.assertEqual(processor.tokenizer.get_vocab(), tokenizer_add_kwargs.get_vocab())         self...

[View in documentation](test_processing_instructblip.py_docs.md)

### `ignore_errors`

Occurrences: 1

Context: ...Class(cls):         shutil.rmtree(cls.tmpdirname, ignore_errors=True)      def test_save_load_pretrained_addition...

[View in documentation](test_processing_instructblip.py_docs.md)

### `image_input`

Occurrences: 5

Context: ...           **processor_kwargs,         )          image_input = self.prepare_image_inputs()          input_feat...

[View in documentation](test_processing_instructblip.py_docs.md)

### `image_processor`

Occurrences: 16

Context: ...     cls.tmpdirname = tempfile.mkdtemp()          image_processor = BlipImageProcessor()         tokenizer = GPT2To...

[View in documentation](test_processing_instructblip.py_docs.md)

### `image_processor_add_kwargs`

Occurrences: 2

Context: ...bos_token="(BOS)", eos_token="(EOS)")             image_processor_add_kwargs = self.get_image_processor(do_normalize=False, pa...

[View in documentation](test_processing_instructblip.py_docs.md)

### `input_feat_extract`

Occurrences: 3

Context: ...mage_input = self.prepare_image_inputs()          input_feat_extract = image_processor(image_input, return_tensors="np...

[View in documentation](test_processing_instructblip.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ... ["qformer_input_ids", "qformer_attention_mask", "input_ids", "attention_mask", "pixel_values"],         )   ...

[View in documentation](test_processing_instructblip.py_docs.md)

### `input_processor`

Occurrences: 2

Context: ...ocessor(image_input, return_tensors="np")         input_processor = processor(images=image_input, return_tensors="n...

[View in documentation](test_processing_instructblip.py_docs.md)

### `input_str`

Occurrences: 2

Context: ...           **processor_kwargs,         )          input_str = "lower newer"         image_input = self.prepar...

[View in documentation](test_processing_instructblip.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...ort require_vision from transformers.utils import is_vision_available  from ...test_processing_common import ProcessorT...

[View in documentation](test_processing_instructblip.py_docs.md)

### `num_query_tokens`

Occurrences: 1

Context: ...ef prepare_processor_dict(self):         return {"num_query_tokens": 1}      @classmethod     def tearDownClass(cls)...

[View in documentation](test_processing_instructblip.py_docs.md)

### `padding_value`

Occurrences: 2

Context: ...gs = self.get_image_processor(do_normalize=False, padding_value=1.0)              processor = InstructBlipProcess...

[View in documentation](test_processing_instructblip.py_docs.md)

### `pixel_values`

Occurrences: 1

Context: ..._attention_mask", "input_ids", "attention_mask", "pixel_values"],         )          # test if it raises when no...

[View in documentation](test_processing_instructblip.py_docs.md)

### `predicted_ids`

Occurrences: 3

Context: ...           **processor_kwargs,         )          predicted_ids = [[1, 4, 5, 8, 1, 0, 8], [3, 4, 3, 1, 1, 8, 9]] ...

[View in documentation](test_processing_instructblip.py_docs.md)

### `prepare_image_inputs`

Occurrences: 2

Context: ...sor_kwargs,         )          image_input = self.prepare_image_inputs()          input_feat_extract = image_processor(i...

[View in documentation](test_processing_instructblip.py_docs.md)

### `prepare_processor_dict`

Occurrences: 4

Context: ....tmpdirname, **kwargs).qformer_tokenizer      def prepare_processor_dict(self):         return {"num_query_tokens": 1}    ...

[View in documentation](test_processing_instructblip.py_docs.md)

### `processor_class`

Occurrences: 1

Context: ...est(ProcessorTesterMixin, unittest.TestCase):     processor_class = InstructBlipProcessor      @classmethod     def...

[View in documentation](test_processing_instructblip.py_docs.md)

### `processor_kwargs`

Occurrences: 6

Context: ..._tokenizer = self.get_qformer_tokenizer()         processor_kwargs = self.prepare_processor_dict()          processo...

[View in documentation](test_processing_instructblip.py_docs.md)

### `pytest`

Occurrences: 2

Context: ...rt shutil import tempfile import unittest  import pytest  from transformers.testing_utils import require_v...

[View in documentation](test_processing_instructblip.py_docs.md)

### `qformer_attention_mask`

Occurrences: 1

Context: ...nputs.keys()),             ["qformer_input_ids", "qformer_attention_mask", "input_ids", "attention_mask", "pixel_values"],...

[View in documentation](test_processing_instructblip.py_docs.md)

### `qformer_input_ids`

Occurrences: 1

Context: ...l(             list(inputs.keys()),             ["qformer_input_ids", "qformer_attention_mask", "input_ids", "attenti...

[View in documentation](test_processing_instructblip.py_docs.md)

### `qformer_tokenizer`

Occurrences: 14

Context: ...-internal-testing/tiny-random-GPT2Model")         qformer_tokenizer = BertTokenizerFast.from_pretrained("hf-internal-...

[View in documentation](test_processing_instructblip.py_docs.md)

### `require_vision`

Occurrences: 2

Context: ...rt pytest  from transformers.testing_utils import require_vision from transformers.utils import is_vision_availabl...

[View in documentation](test_processing_instructblip.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ...input_feat_extract = image_processor(image_input, return_tensors="np")         input_processor = processor(images=...

[View in documentation](test_processing_instructblip.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ... tokenizer, qformer_tokenizer)          processor.save_pretrained(cls.tmpdirname)      def get_tokenizer(self, **kw...

[View in documentation](test_processing_instructblip.py_docs.md)

### `setUpClass`

Occurrences: 1

Context: ...= InstructBlipProcessor      @classmethod     def setUpClass(cls):         cls.tmpdirname = tempfile.mkdtemp()...

[View in documentation](test_processing_instructblip.py_docs.md)

### `shutil`

Occurrences: 2

Context: ...sions and # limitations under the License. import shutil import tempfile import unittest  import pytest  f...

[View in documentation](test_processing_instructblip.py_docs.md)

### `tearDownClass`

Occurrences: 1

Context: ...{"num_query_tokens": 1}      @classmethod     def tearDownClass(cls):         shutil.rmtree(cls.tmpdirname, ignor...

[View in documentation](test_processing_instructblip.py_docs.md)

### `tempfile`

Occurrences: 3

Context: ...mitations under the License. import shutil import tempfile import unittest  import pytest  from transformers...

[View in documentation](test_processing_instructblip.py_docs.md)

### `test_image_processor`

Occurrences: 1

Context: ...or.qformer_tokenizer, BertTokenizerFast)      def test_image_processor(self):         image_processor = self.get_image_p...

[View in documentation](test_processing_instructblip.py_docs.md)

### `test_processing_common`

Occurrences: 1

Context: ...formers.utils import is_vision_available  from ...test_processing_common import ProcessorTesterMixin   if is_vision_availa...

[View in documentation](test_processing_instructblip.py_docs.md)

### `test_processor`

Occurrences: 1

Context: ... input_processor[key].sum(), delta=1e-2)      def test_processor(self):         image_processor = self.get_image_p...

[View in documentation](test_processing_instructblip.py_docs.md)

### `test_save_load_pretrained_additional_features`

Occurrences: 1

Context: ...tree(cls.tmpdirname, ignore_errors=True)      def test_save_load_pretrained_additional_features(self):         processor = InstructBlipProcessor(...

[View in documentation](test_processing_instructblip.py_docs.md)

### `test_tokenizer_decode`

Occurrences: 1

Context: ...ses(ValueError):             processor()      def test_tokenizer_decode(self):         image_processor = self.get_image_p...

[View in documentation](test_processing_instructblip.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...import unittest  import pytest  from transformers.testing_utils import require_vision from transformers.utils imp...

[View in documentation](test_processing_instructblip.py_docs.md)

### `to_json_string`

Occurrences: 2

Context: ...       self.assertEqual(processor.image_processor.to_json_string(), image_processor_add_kwargs.to_json_string())  ...

[View in documentation](test_processing_instructblip.py_docs.md)

### `tokenizer_add_kwargs`

Occurrences: 2

Context: ...   processor.save_pretrained(tmpdir)              tokenizer_add_kwargs = self.get_tokenizer(bos_token="(BOS)", eos_token...

[View in documentation](test_processing_instructblip.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...ort tempfile import unittest  import pytest  from transformers.testing_utils import require_vision from transfor...

[View in documentation](test_processing_instructblip.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...ort tempfile import unittest  import pytest  from transformers.testing_utils import require_vision from transformers.utils imp...

[View in documentation](test_processing_instructblip.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...sformers.testing_utils import require_vision from transformers.utils import is_vision_available  from ...test_processi...

[View in documentation](test_processing_instructblip.py_docs.md)

### `unittest`

Occurrences: 2

Context: ...the License. import shutil import tempfile import unittest  import pytest  from transformers.testing_utils i...

[View in documentation](test_processing_instructblip.py_docs.md)

