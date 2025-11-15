# Keywords: test_processing_trocr.py

**File**: `tests/models/trocr/test_processing_trocr.py`
**Keywords extracted**: 64

---

## Keyword Index

### `ProcessorTesterMixin`

Occurrences: 2

Context: ..._available  from ...test_processing_common import ProcessorTesterMixin   if is_vision_available():     from transformers...

[View in documentation](test_processing_trocr.py_docs.md)

### `TemporaryDirectory`

Occurrences: 2

Context: ...d_pretrained_default(self):         with tempfile.TemporaryDirectory() as tmpdir:             image_processor = self.g...

[View in documentation](test_processing_trocr.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...TrOCRProcessorTest(ProcessorTesterMixin, unittest.TestCase):     text_input_name = "labels"     processor_cl...

[View in documentation](test_processing_trocr.py_docs.md)

### `TrOCRProcessor`

Occurrences: 11

Context: ..._vision_available():     from transformers import TrOCRProcessor, ViTImageProcessor, XLMRobertaTokenizerFast   @re...

[View in documentation](test_processing_trocr.py_docs.md)

### `TrOCRProcessorTest`

Occurrences: 1

Context: ...cepiece @require_tokenizers @require_vision class TrOCRProcessorTest(ProcessorTesterMixin, unittest.TestCase):     tex...

[View in documentation](test_processing_trocr.py_docs.md)

### `VOCAB_FILES_NAMES`

Occurrences: 2

Context: ...odels.xlm_roberta.tokenization_xlm_roberta import VOCAB_FILES_NAMES from transformers.testing_utils import (     requ...

[View in documentation](test_processing_trocr.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...hen no input is passed         with pytest.raises(ValueError):             processor()      def test_tokenizer...

[View in documentation](test_processing_trocr.py_docs.md)

### `batch_decode`

Occurrences: 2

Context: ... 1, 8, 9]]          decoded_processor = processor.batch_decode(predicted_ids)         decoded_tok = tokenizer.ba...

[View in documentation](test_processing_trocr.py_docs.md)

### `bos_token`

Occurrences: 2

Context: ...        tokenizer_add_kwargs = self.get_tokenizer(bos_token="(BOS)", eos_token="(EOS)")             image_pro...

[View in documentation](test_processing_trocr.py_docs.md)

### `decoded_processor`

Occurrences: 2

Context: ..., 5, 8, 1, 0, 8], [3, 4, 3, 1, 1, 8, 9]]          decoded_processor = processor.batch_decode(predicted_ids)         d...

[View in documentation](test_processing_trocr.py_docs.md)

### `decoded_tok`

Occurrences: 2

Context: ...r = processor.batch_decode(predicted_ids)         decoded_tok = tokenizer.batch_decode(predicted_ids)          ...

[View in documentation](test_processing_trocr.py_docs.md)

### `do_normalize`

Occurrences: 2

Context: ...e_processor_add_kwargs = self.get_image_processor(do_normalize=False, padding_value=1.0)              processor ...

[View in documentation](test_processing_trocr.py_docs.md)

### `encoded_processor`

Occurrences: 2

Context: ...essor)         input_str = "lower newer"          encoded_processor = processor(text=input_str)         encoded_tok =...

[View in documentation](test_processing_trocr.py_docs.md)

### `encoded_tok`

Occurrences: 3

Context: ...ded_processor = processor(text=input_str)         encoded_tok = tokenizer(input_str)          for key in encode...

[View in documentation](test_processing_trocr.py_docs.md)

### `eos_token`

Occurrences: 2

Context: ...dd_kwargs = self.get_tokenizer(bos_token="(BOS)", eos_token="(EOS)")             image_processor_add_kwargs =...

[View in documentation](test_processing_trocr.py_docs.md)

### `from_pretrained`

Occurrences: 6

Context: ...s]))          image_processor = ViTImageProcessor.from_pretrained("hf-internal-testing/tiny-random-vit")         to...

[View in documentation](test_processing_trocr.py_docs.md)

### `get_image_processor`

Occurrences: 8

Context: ...om_pretrained(self.tmpdirname, **kwargs)      def get_image_processor(self, **kwargs):         return ViTImageProcessor...

[View in documentation](test_processing_trocr.py_docs.md)

### `get_tokenizer`

Occurrences: 8

Context: ...tree(cls.tmpdirname, ignore_errors=True)      def get_tokenizer(self, **kwargs):         return XLMRobertaTokeniz...

[View in documentation](test_processing_trocr.py_docs.md)

### `get_vocab`

Occurrences: 4

Context: ...ast)         self.assertEqual(processor.tokenizer.get_vocab(), tokenizer.get_vocab())         self.assertIsIn...

[View in documentation](test_processing_trocr.py_docs.md)

### `ignore_errors`

Occurrences: 1

Context: ...Class(cls):         shutil.rmtree(cls.tmpdirname, ignore_errors=True)      def get_tokenizer(self, **kwargs):    ...

[View in documentation](test_processing_trocr.py_docs.md)

### `image_input`

Occurrences: 5

Context: ...kenizer, image_processor=image_processor)         image_input = self.prepare_image_inputs()          input_feat...

[View in documentation](test_processing_trocr.py_docs.md)

### `image_processor`

Occurrences: 25

Context: ....join([x + "\n" for x in vocab_tokens]))          image_processor = ViTImageProcessor.from_pretrained("hf-internal-...

[View in documentation](test_processing_trocr.py_docs.md)

### `image_processor_add_kwargs`

Occurrences: 2

Context: ...bos_token="(BOS)", eos_token="(EOS)")             image_processor_add_kwargs = self.get_image_processor(do_normalize=False, pa...

[View in documentation](test_processing_trocr.py_docs.md)

### `input_feat_extract`

Occurrences: 3

Context: ...mage_input = self.prepare_image_inputs()          input_feat_extract = image_processor(image_input, return_tensors="np...

[View in documentation](test_processing_trocr.py_docs.md)

### `input_processor`

Occurrences: 2

Context: ...ocessor(image_input, return_tensors="np")         input_processor = processor(images=image_input, return_tensors="n...

[View in documentation](test_processing_trocr.py_docs.md)

### `input_str`

Occurrences: 5

Context: ...kenizer, image_processor=image_processor)         input_str = "lower newer"          encoded_processor = proc...

[View in documentation](test_processing_trocr.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ... require_vision, ) from transformers.utils import is_vision_available  from ...test_processing_common import ProcessorT...

[View in documentation](test_processing_trocr.py_docs.md)

### `padding_value`

Occurrences: 2

Context: ...gs = self.get_image_processor(do_normalize=False, padding_value=1.0)              processor = TrOCRProcessor.from...

[View in documentation](test_processing_trocr.py_docs.md)

### `pixel_values`

Occurrences: 1

Context: ...      self.assertListEqual(list(inputs.keys()), ["pixel_values", "labels"])          # test if it raises when no...

[View in documentation](test_processing_trocr.py_docs.md)

### `predicted_ids`

Occurrences: 3

Context: ...kenizer, image_processor=image_processor)         predicted_ids = [[1, 4, 5, 8, 1, 0, 8], [3, 4, 3, 1, 1, 8, 9]] ...

[View in documentation](test_processing_trocr.py_docs.md)

### `prepare_image_inputs`

Occurrences: 2

Context: ...essor=image_processor)         image_input = self.prepare_image_inputs()          input_feat_extract = image_processor(i...

[View in documentation](test_processing_trocr.py_docs.md)

### `processor_class`

Occurrences: 1

Context: ...est.TestCase):     text_input_name = "labels"     processor_class = TrOCRProcessor      @classmethod     def setUpC...

[View in documentation](test_processing_trocr.py_docs.md)

### `pytest`

Occurrences: 2

Context: ...rt shutil import tempfile import unittest  import pytest  from transformers.models.xlm_roberta.tokenizatio...

[View in documentation](test_processing_trocr.py_docs.md)

### `require_sentencepiece`

Occurrences: 2

Context: ...AMES from transformers.testing_utils import (     require_sentencepiece,     require_tokenizers,     require_vision, ) fr...

[View in documentation](test_processing_trocr.py_docs.md)

### `require_tokenizers`

Occurrences: 2

Context: ...ing_utils import (     require_sentencepiece,     require_tokenizers,     require_vision, ) from transformers.utils im...

[View in documentation](test_processing_trocr.py_docs.md)

### `require_vision`

Occurrences: 2

Context: ...equire_sentencepiece,     require_tokenizers,     require_vision, ) from transformers.utils import is_vision_avail...

[View in documentation](test_processing_trocr.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ...input_feat_extract = image_processor(image_input, return_tensors="np")         input_processor = processor(images=...

[View in documentation](test_processing_trocr.py_docs.md)

### `save_pretrained`

Occurrences: 3

Context: ...processor, tokenizer=tokenizer)         processor.save_pretrained(cls.tmpdirname)      @classmethod     def tearDow...

[View in documentation](test_processing_trocr.py_docs.md)

### `setUpClass`

Occurrences: 1

Context: ..._class = TrOCRProcessor      @classmethod     def setUpClass(cls):         cls.tmpdirname = tempfile.mkdtemp()...

[View in documentation](test_processing_trocr.py_docs.md)

### `shutil`

Occurrences: 2

Context: ...import os import shutil import tempfile import unittest  import pytest  f...

[View in documentation](test_processing_trocr.py_docs.md)

### `tearDownClass`

Occurrences: 1

Context: ...trained(cls.tmpdirname)      @classmethod     def tearDownClass(cls):         shutil.rmtree(cls.tmpdirname, ignor...

[View in documentation](test_processing_trocr.py_docs.md)

### `tempfile`

Occurrences: 4

Context: ...import os import shutil import tempfile import unittest  import pytest  from transformers...

[View in documentation](test_processing_trocr.py_docs.md)

### `test_image_processor`

Occurrences: 1

Context: ...ssor.image_processor, ViTImageProcessor)      def test_image_processor(self):         image_processor = self.get_image_p...

[View in documentation](test_processing_trocr.py_docs.md)

### `test_processing_common`

Occurrences: 1

Context: ...formers.utils import is_vision_available  from ...test_processing_common import ProcessorTesterMixin   if is_vision_availa...

[View in documentation](test_processing_trocr.py_docs.md)

### `test_processor_text`

Occurrences: 1

Context: ...ncoded_tok[key], encoded_processor[key])      def test_processor_text(self):         image_processor = self.get_image_p...

[View in documentation](test_processing_trocr.py_docs.md)

### `test_save_load_pretrained_additional_features`

Occurrences: 1

Context: ...ing(), image_processor.to_json_string())      def test_save_load_pretrained_additional_features(self):         with tempfile.TemporaryDirectory()...

[View in documentation](test_processing_trocr.py_docs.md)

### `test_save_load_pretrained_default`

Occurrences: 1

Context: ...om_pretrained(self.tmpdirname, **kwargs)      def test_save_load_pretrained_default(self):         with tempfile.TemporaryDirectory()...

[View in documentation](test_processing_trocr.py_docs.md)

### `test_tokenizer`

Occurrences: 1

Context: ... input_processor[key].sum(), delta=1e-2)      def test_tokenizer(self):         image_processor = self.get_image_p...

[View in documentation](test_processing_trocr.py_docs.md)

### `test_tokenizer_decode`

Occurrences: 1

Context: ...ses(ValueError):             processor()      def test_tokenizer_decode(self):         image_processor = self.get_image_p...

[View in documentation](test_processing_trocr.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...oberta import VOCAB_FILES_NAMES from transformers.testing_utils import (     require_sentencepiece,     require_t...

[View in documentation](test_processing_trocr.py_docs.md)

### `text_input_name`

Occurrences: 1

Context: ...est(ProcessorTesterMixin, unittest.TestCase):     text_input_name = "labels"     processor_class = TrOCRProcessor  ...

[View in documentation](test_processing_trocr.py_docs.md)

### `to_json_string`

Occurrences: 4

Context: ...       self.assertEqual(processor.image_processor.to_json_string(), image_processor.to_json_string())      def tes...

[View in documentation](test_processing_trocr.py_docs.md)

### `tokenization_xlm_roberta`

Occurrences: 1

Context: ...port pytest  from transformers.models.xlm_roberta.tokenization_xlm_roberta import VOCAB_FILES_NAMES from transformers.testin...

[View in documentation](test_processing_trocr.py_docs.md)

### `tokenizer_add_kwargs`

Occurrences: 2

Context: ...    processor.save_pretrained(tmpdir)             tokenizer_add_kwargs = self.get_tokenizer(bos_token="(BOS)", eos_token...

[View in documentation](test_processing_trocr.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...ort tempfile import unittest  import pytest  from transformers.models.xlm_roberta.tokenization_xlm_roberta impor...

[View in documentation](test_processing_trocr.py_docs.md)

### `transformers.models.xlm_roberta.tokenization_xlm_roberta`

Occurrences: 1

Context: ...ort tempfile import unittest  import pytest  from transformers.models.xlm_roberta.tokenization_xlm_roberta import VOCAB_FILES_NAMES from transformers.testin...

[View in documentation](test_processing_trocr.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...ization_xlm_roberta import VOCAB_FILES_NAMES from transformers.testing_utils import (     require_sentencepiece,     require_t...

[View in documentation](test_processing_trocr.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...   require_tokenizers,     require_vision, ) from transformers.utils import is_vision_available  from ...test_processi...

[View in documentation](test_processing_trocr.py_docs.md)

### `unittest`

Occurrences: 2

Context: ...import os import shutil import tempfile import unittest  import pytest  from transformers.models.xlm_robe...

[View in documentation](test_processing_trocr.py_docs.md)

### `vocab_file`

Occurrences: 3

Context: ...", ",", "low", "lowest"]  # fmt: skip         cls.vocab_file = os.path.join(cls.tmpdirname, VOCAB_FILES_NAMES[...

[View in documentation](test_processing_trocr.py_docs.md)

### `vocab_tokens`

Occurrences: 2

Context: ...     cls.tmpdirname = tempfile.mkdtemp()          vocab_tokens = ["[UNK]", "[CLS]", "[SEP]", "[PAD]", "[MASK]", ...

[View in documentation](test_processing_trocr.py_docs.md)

### `vocab_writer`

Occurrences: 2

Context: ...th open(cls.vocab_file, "w", encoding="utf-8") as vocab_writer:             vocab_writer.write("".join([x + "\n"...

[View in documentation](test_processing_trocr.py_docs.md)

### `xlm_roberta`

Occurrences: 1

Context: ...unittest  import pytest  from transformers.models.xlm_roberta.tokenization_xlm_roberta import VOCAB_FILES_NAMES...

[View in documentation](test_processing_trocr.py_docs.md)

