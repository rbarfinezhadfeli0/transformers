# Keywords: test_processing_layoutxlm.py

**File**: `tests/models/layoutxlm/test_processing_layoutxlm.py`
**Keywords extracted**: 91

---

## Keyword Index

### `FEATURE_EXTRACTOR_NAME`

Occurrences: 2

Context: ...torch,     slow, ) from transformers.utils import FEATURE_EXTRACTOR_NAME, is_pytesseract_available  from ...test_processin...

[View in documentation](test_processing_layoutxlm.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2021 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_processing_layoutxlm.py_docs.md)

### `LayoutLMv2ImageProcessor`

Occurrences: 10

Context: ...sseract_available():     from transformers import LayoutLMv2ImageProcessor   @require_pytesseract @require_sentencepiece @re...

[View in documentation](test_processing_layoutxlm.py_docs.md)

### `LayoutXLMProcessor`

Occurrences: 14

Context: ...zerFast from transformers.models.layoutxlm import LayoutXLMProcessor, LayoutXLMTokenizer, LayoutXLMTokenizerFast from ...

[View in documentation](test_processing_layoutxlm.py_docs.md)

### `LayoutXLMProcessorIntegrationTests`

Occurrences: 1

Context: ...cepiece @require_torch @require_pytesseract class LayoutXLMProcessorIntegrationTests(unittest.TestCase):     @cached_property     def ...

[View in documentation](test_processing_layoutxlm.py_docs.md)

### `LayoutXLMProcessorTest`

Occurrences: 1

Context: ... @require_sentencepiece @require_tokenizers class LayoutXLMProcessorTest(ProcessorTesterMixin, unittest.TestCase):     tok...

[View in documentation](test_processing_layoutxlm.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 2

Context: ... import cached_property  from transformers import PreTrainedTokenizer, PreTrainedTokenizerBase, PreTrainedTokenizerFast...

[View in documentation](test_processing_layoutxlm.py_docs.md)

### `PreTrainedTokenizerBase`

Occurrences: 2

Context: ...ty  from transformers import PreTrainedTokenizer, PreTrainedTokenizerBase, PreTrainedTokenizerFast from transformers.models...

[View in documentation](test_processing_layoutxlm.py_docs.md)

### `PreTrainedTokenizerFast`

Occurrences: 2

Context: ...ort PreTrainedTokenizer, PreTrainedTokenizerBase, PreTrainedTokenizerFast from transformers.models.layoutxlm import LayoutX...

[View in documentation](test_processing_layoutxlm.py_docs.md)

### `ProcessorTesterMixin`

Occurrences: 2

Context: ..._available  from ...test_processing_common import ProcessorTesterMixin   if is_pytesseract_available():     from transfo...

[View in documentation](test_processing_layoutxlm.py_docs.md)

### `TemporaryDirectory`

Occurrences: 2

Context: ..., tokenizer=tokenizer)              with tempfile.TemporaryDirectory() as tmpdir:                 processor.save_pretr...

[View in documentation](test_processing_layoutxlm.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...utXLMProcessorTest(ProcessorTesterMixin, unittest.TestCase):     tokenizer_class = LayoutXLMTokenizer     ru...

[View in documentation](test_processing_layoutxlm.py_docs.md)

### `actual_keys`

Occurrences: 20

Context: ..._mask", "bbox", "image", "input_ids"]             actual_keys = sorted(input_processor.keys())             self...

[View in documentation](test_processing_layoutxlm.py_docs.md)

### `apply_ocr`

Occurrences: 10

Context: ...ize": True,             "size": 224,             "apply_ocr": True,         }          cls.tmpdirname = tempf...

[View in documentation](test_processing_layoutxlm.py_docs.md)

### `attention_mask`

Occurrences: 10

Context: ...      # verify keys             expected_keys = ["attention_mask", "bbox", "image", "input_ids"]             actua...

[View in documentation](test_processing_layoutxlm.py_docs.md)

### `bos_token`

Occurrences: 4

Context: ...        tokenizer_add_kwargs = self.get_tokenizer(bos_token="(BOS)", eos_token="(EOS)")             image_pro...

[View in documentation](test_processing_layoutxlm.py_docs.md)

### `cached_property`

Occurrences: 3

Context: ...rt tempfile import unittest from functools import cached_property  from transformers import PreTrainedTokenizer, Pr...

[View in documentation](test_processing_layoutxlm.py_docs.md)

### `datasets`

Occurrences: 4

Context: ...oken down into multiple sequences).          from datasets import load_dataset          # set up         dat...

[View in documentation](test_processing_layoutxlm.py_docs.md)

### `do_resize`

Occurrences: 5

Context: ...ls):         image_processor_map = {             "do_resize": True,             "size": 224,             "app...

[View in documentation](test_processing_layoutxlm.py_docs.md)

### `encoded_inputs`

Occurrences: 2

Context: ...   word_labels = examples["ner_tags"]             encoded_inputs = processor(                 images,             ...

[View in documentation](test_processing_layoutxlm.py_docs.md)

### `eos_token`

Occurrences: 4

Context: ...dd_kwargs = self.get_tokenizer(bos_token="(BOS)", eos_token="(EOS)")             image_processor_add_kwargs =...

[View in documentation](test_processing_layoutxlm.py_docs.md)

### `expected_bbox`

Occurrences: 8

Context: ..._decoding)              # verify bbox             expected_bbox = [                 [0, 0, 0, 0],                ...

[View in documentation](test_processing_layoutxlm.py_docs.md)

### `expected_decoding`

Occurrences: 22

Context: ...his was obtained with Tesseract 4.1.1             expected_decoding = "<s> 11:14 to 11:39 a.m 11:39 to 11:44 a.m. 11:...

[View in documentation](test_processing_layoutxlm.py_docs.md)

### `expected_keys`

Occurrences: 20

Context: ...sors="pt")              # verify keys             expected_keys = ["attention_mask", "bbox", "image", "input_ids"...

[View in documentation](test_processing_layoutxlm.py_docs.md)

### `expected_labels`

Occurrences: 4

Context: ...ecoding)              # verify labels             expected_labels = [-100, 1, -100, 2, -100]             self.asser...

[View in documentation](test_processing_layoutxlm.py_docs.md)

### `fast_tokenizer`

Occurrences: 2

Context: ...om_pretrained("microsoft/layoutxlm-base")         fast_tokenizer = LayoutXLMTokenizerFast.from_pretrained("microso...

[View in documentation](test_processing_layoutxlm.py_docs.md)

### `feature_extraction_file`

Occurrences: 2

Context: ...  cls.tmpdirname = tempfile.mkdtemp()         cls.feature_extraction_file = os.path.join(cls.tmpdirname, FEATURE_EXTRACTOR_...

[View in documentation](test_processing_layoutxlm.py_docs.md)

### `fixtures_docvqa`

Occurrences: 1

Context: ...t          ds = load_dataset("hf-internal-testing/fixtures_docvqa", split="test")         return ds[0]["image"].con...

[View in documentation](test_processing_layoutxlm.py_docs.md)

### `from_pretrained`

Occurrences: 9

Context: ...inedTokenizer:         return cls.tokenizer_class.from_pretrained(cls.tokenizer_pretrained_name, **kwargs)      @cl...

[View in documentation](test_processing_layoutxlm.py_docs.md)

### `functools`

Occurrences: 1

Context: ...mport shutil import tempfile import unittest from functools import cached_property  from transformers import ...

[View in documentation](test_processing_layoutxlm.py_docs.md)

### `get_image_processor`

Occurrences: 6

Context: ...ned(cls.tmpdirname)         image_processor = cls.get_image_processor()         image_processor.save_pretrained(cls.tmp...

[View in documentation](test_processing_layoutxlm.py_docs.md)

### `get_images`

Occurrences: 6

Context: ...(unittest.TestCase):     @cached_property     def get_images(self):         # we verify our implementation on ...

[View in documentation](test_processing_layoutxlm.py_docs.md)

### `get_rust_tokenizer`

Occurrences: 3

Context: ...trained_name, **kwargs)      @classmethod     def get_rust_tokenizer(cls, **kwargs) -> PreTrainedTokenizerFast:       ...

[View in documentation](test_processing_layoutxlm.py_docs.md)

### `get_tokenizer`

Occurrences: 5

Context: ...g/tiny-random-layoutxlm"          tokenizer = cls.get_tokenizer()         tokenizer.save_pretrained(cls.tmpdirnam...

[View in documentation](test_processing_layoutxlm.py_docs.md)

### `get_tokenizers`

Occurrences: 8

Context: ...trained_name, **kwargs)      @classmethod     def get_tokenizers(cls, **kwargs) -> list[PreTrainedTokenizerBase]: ...

[View in documentation](test_processing_layoutxlm.py_docs.md)

### `get_vocab`

Occurrences: 6

Context: ...             self.assertEqual(processor.tokenizer.get_vocab(), tokenizer.get_vocab())             self.assert...

[View in documentation](test_processing_layoutxlm.py_docs.md)

### `ignore_errors`

Occurrences: 1

Context: ...Class(cls):         shutil.rmtree(cls.tmpdirname, ignore_errors=True)      def test_save_load_pretrained_default(...

[View in documentation](test_processing_layoutxlm.py_docs.md)

### `image_processor`

Occurrences: 32

Context: ...tokenizer.save_pretrained(cls.tmpdirname)         image_processor = cls.get_image_processor()         image_process...

[View in documentation](test_processing_layoutxlm.py_docs.md)

### `image_processor_add_kwargs`

Occurrences: 4

Context: ...bos_token="(BOS)", eos_token="(EOS)")             image_processor_add_kwargs = self.get_image_processor(do_resize=False, size=...

[View in documentation](test_processing_layoutxlm.py_docs.md)

### `image_processor_map`

Occurrences: 2

Context: ...    @classmethod     def setUpClass(cls):         image_processor_map = {             "do_resize": True,             "s...

[View in documentation](test_processing_layoutxlm.py_docs.md)

### `input_feat_extract`

Occurrences: 4

Context: ...tokenizer)              # not batched             input_feat_extract = image_processor(images[0], return_tensors="pt")...

[View in documentation](test_processing_layoutxlm.py_docs.md)

### `input_ids`

Occurrences: 33

Context: ... still have 1-to-1 mapping between the images and input_ids (sequences that are too long are broken down into...

[View in documentation](test_processing_layoutxlm.py_docs.md)

### `input_processor`

Occurrences: 39

Context: ...essor(images[0], return_tensors="pt")             input_processor = processor(images[0], return_tensors="pt")      ...

[View in documentation](test_processing_layoutxlm.py_docs.md)

### `is_pytesseract_available`

Occurrences: 2

Context: ...transformers.utils import FEATURE_EXTRACTOR_NAME, is_pytesseract_available  from ...test_processing_common import ProcessorT...

[View in documentation](test_processing_layoutxlm.py_docs.md)

### `json`

Occurrences: 2

Context: ...ions and # limitations under the License.  import json import os import shutil import tempfile import un...

[View in documentation](test_processing_layoutxlm.py_docs.md)

### `load_dataset`

Occurrences: 4

Context: ...ultiple sequences).          from datasets import load_dataset          # set up         datasets = load_dataset...

[View in documentation](test_processing_layoutxlm.py_docs.md)

### `max_length`

Occurrences: 4

Context: ...         word_labels=word_labels,                 max_length=512,                 padding="max_length",       ...

[View in documentation](test_processing_layoutxlm.py_docs.md)

### `ner_tags`

Occurrences: 1

Context: ...les["bboxes"]             word_labels = examples["ner_tags"]             encoded_inputs = processor(        ...

[View in documentation](test_processing_layoutxlm.py_docs.md)

### `pixel_values`

Occurrences: 2

Context: ...tAlmostEqual(                 input_feat_extract["pixel_values"].sum(), input_processor["image"].sum(), delta=1e...

[View in documentation](test_processing_layoutxlm.py_docs.md)

### `preprocess_data`

Occurrences: 2

Context: ...ft/layoutxlm-base", apply_ocr=False)          def preprocess_data(examples):             images = [image.convert("R...

[View in documentation](test_processing_layoutxlm.py_docs.md)

### `processor_class`

Occurrences: 1

Context: ...rust_tokenizer_class = LayoutXLMTokenizerFast     processor_class = LayoutXLMProcessor      @classmethod     def se...

[View in documentation](test_processing_layoutxlm.py_docs.md)

### `require_pytesseract`

Occurrences: 3

Context: ...Fast from transformers.testing_utils import (     require_pytesseract,     require_sentencepiece,     require_tokenizer...

[View in documentation](test_processing_layoutxlm.py_docs.md)

### `require_sentencepiece`

Occurrences: 3

Context: ...sting_utils import (     require_pytesseract,     require_sentencepiece,     require_tokenizers,     require_torch,     s...

[View in documentation](test_processing_layoutxlm.py_docs.md)

### `require_tokenizers`

Occurrences: 2

Context: ...quire_pytesseract,     require_sentencepiece,     require_tokenizers,     require_torch,     slow, ) from transformers...

[View in documentation](test_processing_layoutxlm.py_docs.md)

### `require_torch`

Occurrences: 2

Context: ...equire_sentencepiece,     require_tokenizers,     require_torch,     slow, ) from transformers.utils import FEATU...

[View in documentation](test_processing_layoutxlm.py_docs.md)

### `return_offsets_mapping`

Occurrences: 1

Context: ...=True,                 stride=50,                 return_offsets_mapping=True,                 return_tensors="pt",       ...

[View in documentation](test_processing_layoutxlm.py_docs.md)

### `return_overflowing_tokens`

Occurrences: 1

Context: ...                 truncation=True,                 return_overflowing_tokens=True,                 stride=50,                 ...

[View in documentation](test_processing_layoutxlm.py_docs.md)

### `return_tensors`

Occurrences: 13

Context: ...     return_offsets_mapping=True,                 return_tensors="pt",             )             return encoded_in...

[View in documentation](test_processing_layoutxlm.py_docs.md)

### `rust_tokenizer_class`

Occurrences: 2

Context: ...se):     tokenizer_class = LayoutXLMTokenizer     rust_tokenizer_class = LayoutXLMTokenizerFast     processor_class = La...

[View in documentation](test_processing_layoutxlm.py_docs.md)

### `save_pretrained`

Occurrences: 5

Context: ...tokenizer = cls.get_tokenizer()         tokenizer.save_pretrained(cls.tmpdirname)         image_processor = cls.get...

[View in documentation](test_processing_layoutxlm.py_docs.md)

### `setUpClass`

Occurrences: 1

Context: ...ss = LayoutXLMProcessor      @classmethod     def setUpClass(cls):         image_processor_map = {            ...

[View in documentation](test_processing_layoutxlm.py_docs.md)

### `shutil`

Occurrences: 2

Context: ... under the License.  import json import os import shutil import tempfile import unittest from functools im...

[View in documentation](test_processing_layoutxlm.py_docs.md)

### `slow_tokenizer`

Occurrences: 2

Context: ...ed_property     def get_tokenizers(self):         slow_tokenizer = LayoutXLMTokenizer.from_pretrained("microsoft/l...

[View in documentation](test_processing_layoutxlm.py_docs.md)

### `tearDownClass`

Occurrences: 1

Context: ...s.tmpdirname, **kwargs)      @classmethod     def tearDownClass(cls):         shutil.rmtree(cls.tmpdirname, ignor...

[View in documentation](test_processing_layoutxlm.py_docs.md)

### `tempfile`

Occurrences: 4

Context: ...ense.  import json import os import shutil import tempfile import unittest from functools import cached_prop...

[View in documentation](test_processing_layoutxlm.py_docs.md)

### `test_overflowing_tokens`

Occurrences: 1

Context: ...sor, LayoutLMv2ImageProcessor)      @slow     def test_overflowing_tokens(self):         # In the case of overflowing token...

[View in documentation](test_processing_layoutxlm.py_docs.md)

### `test_processing_common`

Occurrences: 1

Context: ...EXTRACTOR_NAME, is_pytesseract_available  from ...test_processing_common import ProcessorTesterMixin   if is_pytesseract_a...

[View in documentation](test_processing_layoutxlm.py_docs.md)

### `test_processor_case_1`

Occurrences: 1

Context: ...low_tokenizer, fast_tokenizer]      @slow     def test_processor_case_1(self):         # case 1: document image classific...

[View in documentation](test_processing_layoutxlm.py_docs.md)

### `test_processor_case_2`

Occurrences: 1

Context: ...l(decoding, expected_decoding)      @slow     def test_processor_case_2(self):         # case 2: document image classific...

[View in documentation](test_processing_layoutxlm.py_docs.md)

### `test_processor_case_3`

Occurrences: 1

Context: ...ox[1].tolist(), expected_bbox)      @slow     def test_processor_case_3(self):         # case 3: token classification (tr...

[View in documentation](test_processing_layoutxlm.py_docs.md)

### `test_processor_case_4`

Occurrences: 1

Context: ...[1].tolist(), expected_labels)      @slow     def test_processor_case_4(self):         # case 4: visual question answerin...

[View in documentation](test_processing_layoutxlm.py_docs.md)

### `test_processor_case_5`

Occurrences: 1

Context: ...ox[1].tolist(), expected_bbox)      @slow     def test_processor_case_5(self):         # case 5: visual question answerin...

[View in documentation](test_processing_layoutxlm.py_docs.md)

### `test_save_load_pretrained_additional_features`

Occurrences: 1

Context: ...age_processor, LayoutLMv2ImageProcessor)      def test_save_load_pretrained_additional_features(self):         with tempfile.TemporaryDirectory()...

[View in documentation](test_processing_layoutxlm.py_docs.md)

### `test_save_load_pretrained_default`

Occurrences: 1

Context: ...tree(cls.tmpdirname, ignore_errors=True)      def test_save_load_pretrained_default(self):         image_processor = self.get_image_p...

[View in documentation](test_processing_layoutxlm.py_docs.md)

### `test_save_pretrained`

Occurrences: 1

Context: ..._tokenization_layoutxlm.LayoutXLMTokenizationTest.test_save_pretrained`         cls.tokenizer_pretrained_name = "hf-inte...

[View in documentation](test_processing_layoutxlm.py_docs.md)

### `test_tokenization_layoutxlm`

Occurrences: 1

Context: ...age_processor_map) + "\n")          # taken from `test_tokenization_layoutxlm.LayoutXLMTokenizationTest.test_save_pretrained`  ...

[View in documentation](test_processing_layoutxlm.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...kenizer, LayoutXLMTokenizerFast from transformers.testing_utils import (     require_pytesseract,     require_sen...

[View in documentation](test_processing_layoutxlm.py_docs.md)

### `to_json_string`

Occurrences: 6

Context: ...       self.assertEqual(processor.image_processor.to_json_string(), image_processor.to_json_string())             ...

[View in documentation](test_processing_layoutxlm.py_docs.md)

### `tokenizer_add_kwargs`

Occurrences: 4

Context: ...tmpdir)              # slow tokenizer             tokenizer_add_kwargs = self.get_tokenizer(bos_token="(BOS)", eos_token...

[View in documentation](test_processing_layoutxlm.py_docs.md)

### `tokenizer_class`

Occurrences: 2

Context: ...est(ProcessorTesterMixin, unittest.TestCase):     tokenizer_class = LayoutXLMTokenizer     rust_tokenizer_class = L...

[View in documentation](test_processing_layoutxlm.py_docs.md)

### `tokenizer_pretrained_name`

Occurrences: 3

Context: ...okenizationTest.test_save_pretrained`         cls.tokenizer_pretrained_name = "hf-internal-testing/tiny-random-layoutxlm"    ...

[View in documentation](test_processing_layoutxlm.py_docs.md)

### `train_data`

Occurrences: 3

Context: ...     )             return encoded_inputs          train_data = preprocess_data(datasets["train"])          sel...

[View in documentation](test_processing_layoutxlm.py_docs.md)

### `transformers`

Occurrences: 5

Context: ...ttest from functools import cached_property  from transformers import PreTrainedTokenizer, PreTrainedTokenizerBa...

[View in documentation](test_processing_layoutxlm.py_docs.md)

### `transformers.models.layoutxlm`

Occurrences: 1

Context: ...rainedTokenizerBase, PreTrainedTokenizerFast from transformers.models.layoutxlm import LayoutXLMProcessor, LayoutXLMTokenizer, La...

[View in documentation](test_processing_layoutxlm.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ..., LayoutXLMTokenizer, LayoutXLMTokenizerFast from transformers.testing_utils import (     require_pytesseract,     require_sen...

[View in documentation](test_processing_layoutxlm.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...e_tokenizers,     require_torch,     slow, ) from transformers.utils import FEATURE_EXTRACTOR_NAME, is_pytesseract_ava...

[View in documentation](test_processing_layoutxlm.py_docs.md)

### `unittest`

Occurrences: 3

Context: ...on import os import shutil import tempfile import unittest from functools import cached_property  from trans...

[View in documentation](test_processing_layoutxlm.py_docs.md)

### `use_fast`

Occurrences: 1

Context: ...etrained(                 tmpdir,                 use_fast=False,                 bos_token="(BOS)",        ...

[View in documentation](test_processing_layoutxlm.py_docs.md)

### `use_xlm`

Occurrences: 1

Context: ...sor.from_pretrained(             self.tmpdirname, use_xlm=True, bos_token="(BOS)", eos_token="(EOS)", do_re...

[View in documentation](test_processing_layoutxlm.py_docs.md)

### `word_labels`

Occurrences: 9

Context: ...           boxes = examples["bboxes"]             word_labels = examples["ner_tags"]             encoded_inputs...

[View in documentation](test_processing_layoutxlm.py_docs.md)

