# Keywords: test_processing_udop.py

**File**: `tests/models/udop/test_processing_udop.py`
**Keywords extracted**: 94

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_processing_udop.py_docs.md)

### `LayoutLMv3ImageProcessor`

Occurrences: 11

Context: ...sseract_available():     from transformers import LayoutLMv3ImageProcessor   @require_pytesseract @require_sentencepiece @re...

[View in documentation](test_processing_udop.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 2

Context: ...t cached_property  from transformers import (     PreTrainedTokenizer,     PreTrainedTokenizerBase,     PreTrainedToken...

[View in documentation](test_processing_udop.py_docs.md)

### `PreTrainedTokenizerBase`

Occurrences: 2

Context: ...ransformers import (     PreTrainedTokenizer,     PreTrainedTokenizerBase,     PreTrainedTokenizerFast,     UdopProcessor, ...

[View in documentation](test_processing_udop.py_docs.md)

### `PreTrainedTokenizerFast`

Occurrences: 2

Context: ...rainedTokenizer,     PreTrainedTokenizerBase,     PreTrainedTokenizerFast,     UdopProcessor,     UdopTokenizer,     UdopTo...

[View in documentation](test_processing_udop.py_docs.md)

### `ProcessorTesterMixin`

Occurrences: 2

Context: ..._available  from ...test_processing_common import ProcessorTesterMixin   if is_torch_available():     import torch   if ...

[View in documentation](test_processing_udop.py_docs.md)

### `TemporaryDirectory`

Occurrences: 2

Context: ...r, tokenizer=tokenizer)             with tempfile.TemporaryDirectory() as tmpdir:                 processor.save_pretr...

[View in documentation](test_processing_udop.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ... UdopProcessorTest(ProcessorTesterMixin, unittest.TestCase):     tokenizer_class = UdopTokenizer     rust_to...

[View in documentation](test_processing_udop.py_docs.md)

### `UdopProcessor`

Occurrences: 16

Context: ...edTokenizerBase,     PreTrainedTokenizerFast,     UdopProcessor,     UdopTokenizer,     UdopTokenizerFast, ) from...

[View in documentation](test_processing_udop.py_docs.md)

### `UdopProcessorIntegrationTests`

Occurrences: 1

Context: ...cepiece @require_torch @require_pytesseract class UdopProcessorIntegrationTests(unittest.TestCase):     @cached_property     def ...

[View in documentation](test_processing_udop.py_docs.md)

### `UdopProcessorTest`

Occurrences: 1

Context: ... @require_sentencepiece @require_tokenizers class UdopProcessorTest(ProcessorTesterMixin, unittest.TestCase):     tok...

[View in documentation](test_processing_udop.py_docs.md)

### `UdopTokenizer`

Occurrences: 6

Context: ...  PreTrainedTokenizerFast,     UdopProcessor,     UdopTokenizer,     UdopTokenizerFast, ) from transformers.testi...

[View in documentation](test_processing_udop.py_docs.md)

### `UdopTokenizerFast`

Occurrences: 5

Context: ...erFast,     UdopProcessor,     UdopTokenizer,     UdopTokenizerFast, ) from transformers.testing_utils import (     r...

[View in documentation](test_processing_udop.py_docs.md)

### `actual_keys`

Occurrences: 20

Context: ... "bbox", "input_ids", "pixel_values"]             actual_keys = sorted(input_processor.keys())             self...

[View in documentation](test_processing_udop.py_docs.md)

### `apply_ocr`

Occurrences: 10

Context: ...do_resize=True,             size=224,             apply_ocr=True,         )         tokenizer = UdopTokenizer...

[View in documentation](test_processing_udop.py_docs.md)

### `attention_mask`

Occurrences: 11

Context: ...         self.assertListEqual(encoding_processor["attention_mask"], [1, 1, 1])         self.assertDictEqual(dict(e...

[View in documentation](test_processing_udop.py_docs.md)

### `bos_token`

Occurrences: 4

Context: ...        tokenizer_add_kwargs = self.get_tokenizer(bos_token="(BOS)", eos_token="(EOS)")             image_pro...

[View in documentation](test_processing_udop.py_docs.md)

### `cached_property`

Occurrences: 3

Context: ...rt tempfile import unittest from functools import cached_property  from transformers import (     PreTrainedTokeniz...

[View in documentation](test_processing_udop.py_docs.md)

### `datasets`

Occurrences: 4

Context: ...oken down into multiple sequences).          from datasets import load_dataset          # set up         dat...

[View in documentation](test_processing_udop.py_docs.md)

### `do_resize`

Occurrences: 5

Context: ...processor = LayoutLMv3ImageProcessor(             do_resize=True,             size=224,             apply_ocr...

[View in documentation](test_processing_udop.py_docs.md)

### `encoded_inputs`

Occurrences: 2

Context: ...   word_labels = examples["ner_tags"]             encoded_inputs = processor(                 images,             ...

[View in documentation](test_processing_udop.py_docs.md)

### `encoding_processor`

Occurrences: 5

Context: ...   expected_decoding = "hello world</s>"          encoding_processor = processor(text_target=text)         encoding_to...

[View in documentation](test_processing_udop.py_docs.md)

### `encoding_tokenizer`

Occurrences: 2

Context: ...g_processor = processor(text_target=text)         encoding_tokenizer = tokenizer(text_target=text)          self.asser...

[View in documentation](test_processing_udop.py_docs.md)

### `eos_token`

Occurrences: 4

Context: ...dd_kwargs = self.get_tokenizer(bos_token="(BOS)", eos_token="(EOS)")             image_processor_add_kwargs =...

[View in documentation](test_processing_udop.py_docs.md)

### `expected_bbox`

Occurrences: 8

Context: ..._decoding)              # verify bbox             expected_bbox = [                 [3, 2, 5, 1],                ...

[View in documentation](test_processing_udop.py_docs.md)

### `expected_decoding`

Occurrences: 24

Context: ..._processor)          text = "hello world"         expected_decoding = "hello world</s>"          encoding_processor =...

[View in documentation](test_processing_udop.py_docs.md)

### `expected_keys`

Occurrences: 20

Context: ...sors="pt")              # verify keys             expected_keys = ["attention_mask", "bbox", "input_ids", "pixel_...

[View in documentation](test_processing_udop.py_docs.md)

### `expected_labels`

Occurrences: 4

Context: ...ecoding)              # verify labels             expected_labels = [1, -100, 2, -100]             self.assertListE...

[View in documentation](test_processing_udop.py_docs.md)

### `fast_tokenizer`

Occurrences: 2

Context: ...r.from_pretrained("microsoft/udop-large")         fast_tokenizer = UdopTokenizerFast.from_pretrained("microsoft/ud...

[View in documentation](test_processing_udop.py_docs.md)

### `fixtures_docvqa`

Occurrences: 1

Context: ...t          ds = load_dataset("hf-internal-testing/fixtures_docvqa", split="test")         return ds[0]["image"].con...

[View in documentation](test_processing_udop.py_docs.md)

### `from_pretrained`

Occurrences: 10

Context: ...True,         )         tokenizer = UdopTokenizer.from_pretrained("microsoft/udop-large")         processor = UdopP...

[View in documentation](test_processing_udop.py_docs.md)

### `functools`

Occurrences: 1

Context: ...mport shutil import tempfile import unittest from functools import cached_property  from transformers import ...

[View in documentation](test_processing_udop.py_docs.md)

### `get_image_processor`

Occurrences: 7

Context: ...rosoft/udop-large"          image_processor = cls.get_image_processor()         tokenizer = cls.get_tokenizers()[0]    ...

[View in documentation](test_processing_udop.py_docs.md)

### `get_images`

Occurrences: 6

Context: ...(unittest.TestCase):     @cached_property     def get_images(self):         # we verify our implementation on ...

[View in documentation](test_processing_udop.py_docs.md)

### `get_rust_tokenizer`

Occurrences: 3

Context: ...s.tmpdirname, **kwargs)      @classmethod     def get_rust_tokenizer(cls, **kwargs) -> PreTrainedTokenizerFast:       ...

[View in documentation](test_processing_udop.py_docs.md)

### `get_tokenizer`

Occurrences: 5

Context: ...trained(cls.tmpdirname)      @classmethod     def get_tokenizer(cls, **kwargs) -> PreTrainedTokenizer:         re...

[View in documentation](test_processing_udop.py_docs.md)

### `get_tokenizers`

Occurrences: 9

Context: ...cls.get_image_processor()         tokenizer = cls.get_tokenizers()[0]         processor = UdopProcessor(image_proc...

[View in documentation](test_processing_udop.py_docs.md)

### `get_vocab`

Occurrences: 6

Context: ...             self.assertEqual(processor.tokenizer.get_vocab(), tokenizer.get_vocab())             self.assert...

[View in documentation](test_processing_udop.py_docs.md)

### `ignore_errors`

Occurrences: 1

Context: ...Class(cls):         shutil.rmtree(cls.tmpdirname, ignore_errors=True)      def test_save_load_pretrained_default(...

[View in documentation](test_processing_udop.py_docs.md)

### `image_processor`

Occurrences: 37

Context: ...      cls.tmpdirname = tempfile.mkdtemp()         image_processor = LayoutLMv3ImageProcessor(             do_resize...

[View in documentation](test_processing_udop.py_docs.md)

### `image_processor_add_kwargs`

Occurrences: 4

Context: ...bos_token="(BOS)", eos_token="(EOS)")             image_processor_add_kwargs = self.get_image_processor(do_resize=False, size=...

[View in documentation](test_processing_udop.py_docs.md)

### `input_ids`

Occurrences: 35

Context: ...         self.assertListEqual(encoding_processor["input_ids"], [21820, 296, 1])         self.assertListEqual(...

[View in documentation](test_processing_udop.py_docs.md)

### `input_image_processor`

Occurrences: 4

Context: ...tokenizer)              # not batched             input_image_processor = image_processor(images[0], return_tensors="pt")...

[View in documentation](test_processing_udop.py_docs.md)

### `input_processor`

Occurrences: 39

Context: ...essor(images[0], return_tensors="pt")             input_processor = processor(images[0], return_tensors="pt")      ...

[View in documentation](test_processing_udop.py_docs.md)

### `is_pytesseract_available`

Occurrences: 2

Context: ...torch,     slow, ) from transformers.utils import is_pytesseract_available, is_torch_available  from ...test_processing_comm...

[View in documentation](test_processing_udop.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...ansformers.utils import is_pytesseract_available, is_torch_available  from ...test_processing_common import ProcessorT...

[View in documentation](test_processing_udop.py_docs.md)

### `load_dataset`

Occurrences: 4

Context: ...ultiple sequences).          from datasets import load_dataset          # set up         datasets = load_dataset...

[View in documentation](test_processing_udop.py_docs.md)

### `max_length`

Occurrences: 4

Context: ...         word_labels=word_labels,                 max_length=512,                 padding="max_length",       ...

[View in documentation](test_processing_udop.py_docs.md)

### `ner_tags`

Occurrences: 1

Context: ...les["bboxes"]             word_labels = examples["ner_tags"]             encoded_inputs = processor(        ...

[View in documentation](test_processing_udop.py_docs.md)

### `pixel_values`

Occurrences: 17

Context: ...rain"])          self.assertEqual(len(train_data["pixel_values"]), len(train_data["input_ids"]))      @unittest....

[View in documentation](test_processing_udop.py_docs.md)

### `preprocess_data`

Occurrences: 2

Context: ...rosoft/udop-large", apply_ocr=False)          def preprocess_data(examples):             images = [image.convert("R...

[View in documentation](test_processing_udop.py_docs.md)

### `processor_class`

Occurrences: 1

Context: ...     rust_tokenizer_class = UdopTokenizerFast     processor_class = UdopProcessor     maxDiff = None      @classmet...

[View in documentation](test_processing_udop.py_docs.md)

### `require_pytesseract`

Occurrences: 3

Context: ...t, ) from transformers.testing_utils import (     require_pytesseract,     require_sentencepiece,     require_tokenizer...

[View in documentation](test_processing_udop.py_docs.md)

### `require_sentencepiece`

Occurrences: 3

Context: ...sting_utils import (     require_pytesseract,     require_sentencepiece,     require_tokenizers,     require_torch,     s...

[View in documentation](test_processing_udop.py_docs.md)

### `require_tokenizers`

Occurrences: 2

Context: ...quire_pytesseract,     require_sentencepiece,     require_tokenizers,     require_torch,     slow, ) from transformers...

[View in documentation](test_processing_udop.py_docs.md)

### `require_torch`

Occurrences: 2

Context: ...equire_sentencepiece,     require_tokenizers,     require_torch,     slow, ) from transformers.utils import is_py...

[View in documentation](test_processing_udop.py_docs.md)

### `return_offsets_mapping`

Occurrences: 1

Context: ...=True,                 stride=50,                 return_offsets_mapping=True,                 return_tensors="pt",       ...

[View in documentation](test_processing_udop.py_docs.md)

### `return_overflowing_tokens`

Occurrences: 1

Context: ...                 truncation=True,                 return_overflowing_tokens=True,                 stride=50,                 ...

[View in documentation](test_processing_udop.py_docs.md)

### `return_tensors`

Occurrences: 13

Context: ...     return_offsets_mapping=True,                 return_tensors="pt",             )             return encoded_in...

[View in documentation](test_processing_udop.py_docs.md)

### `rust_tokenizer_class`

Occurrences: 2

Context: ...estCase):     tokenizer_class = UdopTokenizer     rust_tokenizer_class = UdopTokenizerFast     processor_class = UdopPro...

[View in documentation](test_processing_udop.py_docs.md)

### `save_pretrained`

Occurrences: 4

Context: ...processor, tokenizer=tokenizer)         processor.save_pretrained(cls.tmpdirname)          cls.tokenizer_pretrained...

[View in documentation](test_processing_udop.py_docs.md)

### `setUpClass`

Occurrences: 1

Context: ...ssor     maxDiff = None      @classmethod     def setUpClass(cls):         cls.tmpdirname = tempfile.mkdtemp()...

[View in documentation](test_processing_udop.py_docs.md)

### `shutil`

Occurrences: 2

Context: ...ions and # limitations under the License.  import shutil import tempfile import unittest from functools im...

[View in documentation](test_processing_udop.py_docs.md)

### `slow_tokenizer`

Occurrences: 2

Context: ...ed_property     def get_tokenizers(self):         slow_tokenizer = UdopTokenizer.from_pretrained("microsoft/udop-l...

[View in documentation](test_processing_udop.py_docs.md)

### `tearDownClass`

Occurrences: 1

Context: ...st_tokenizer(**kwargs)]      @classmethod     def tearDownClass(cls):         shutil.rmtree(cls.tmpdirname, ignor...

[View in documentation](test_processing_udop.py_docs.md)

### `tempfile`

Occurrences: 4

Context: ...itations under the License.  import shutil import tempfile import unittest from functools import cached_prop...

[View in documentation](test_processing_udop.py_docs.md)

### `test_overflowing_tokens`

Occurrences: 1

Context: ...put_ids"]), expected_decoding)      @slow     def test_overflowing_tokens(self):         # In the case of overflowing token...

[View in documentation](test_processing_udop.py_docs.md)

### `test_processing_common`

Occurrences: 1

Context: ...ytesseract_available, is_torch_available  from ...test_processing_common import ProcessorTesterMixin   if is_torch_availab...

[View in documentation](test_processing_udop.py_docs.md)

### `test_processor_case_1`

Occurrences: 1

Context: ...low_tokenizer, fast_tokenizer]      @slow     def test_processor_case_1(self):         # case 1: document image classific...

[View in documentation](test_processing_udop.py_docs.md)

### `test_processor_case_2`

Occurrences: 1

Context: ...l(decoding, expected_decoding)      @slow     def test_processor_case_2(self):         # case 2: document image classific...

[View in documentation](test_processing_udop.py_docs.md)

### `test_processor_case_3`

Occurrences: 1

Context: ...ox[1].tolist(), expected_bbox)      @slow     def test_processor_case_3(self):         # case 3: token classification (tr...

[View in documentation](test_processing_udop.py_docs.md)

### `test_processor_case_4`

Occurrences: 1

Context: ...[1].tolist(), expected_labels)      @slow     def test_processor_case_4(self):         # case 4: visual question answerin...

[View in documentation](test_processing_udop.py_docs.md)

### `test_processor_case_5`

Occurrences: 1

Context: ...ox[1].tolist(), expected_bbox)      @slow     def test_processor_case_5(self):         # case 5: visual question answerin...

[View in documentation](test_processing_udop.py_docs.md)

### `test_processor_text_has_no_visual`

Occurrences: 1

Context: ...input with and without images for UDOP!")     def test_processor_text_has_no_visual(self):         pass   # different use cases tests...

[View in documentation](test_processing_udop.py_docs.md)

### `test_save_load_pretrained_additional_features`

Occurrences: 1

Context: ...age_processor, LayoutLMv3ImageProcessor)      def test_save_load_pretrained_additional_features(self):         with tempfile.TemporaryDirectory()...

[View in documentation](test_processing_udop.py_docs.md)

### `test_save_load_pretrained_default`

Occurrences: 1

Context: ...tree(cls.tmpdirname, ignore_errors=True)      def test_save_load_pretrained_default(self):         image_processor = self.get_image_p...

[View in documentation](test_processing_udop.py_docs.md)

### `test_text_target`

Occurrences: 1

Context: ...age_processor, LayoutLMv3ImageProcessor)      def test_text_target(self):         image_processor = self.get_image_p...

[View in documentation](test_processing_udop.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...nizer,     UdopTokenizerFast, ) from transformers.testing_utils import (     require_pytesseract,     require_sen...

[View in documentation](test_processing_udop.py_docs.md)

### `text_pair`

Occurrences: 2

Context: ... input_processor = processor(images[0], question, text_pair=words, boxes=boxes, return_tensors="pt")         ...

[View in documentation](test_processing_udop.py_docs.md)

### `text_target`

Occurrences: 2

Context: ...orld</s>"          encoding_processor = processor(text_target=text)         encoding_tokenizer = tokenizer(text...

[View in documentation](test_processing_udop.py_docs.md)

### `to_json_string`

Occurrences: 6

Context: ...       self.assertEqual(processor.image_processor.to_json_string(), image_processor.to_json_string())             ...

[View in documentation](test_processing_udop.py_docs.md)

### `tokenizer_add_kwargs`

Occurrences: 4

Context: ...tmpdir)              # slow tokenizer             tokenizer_add_kwargs = self.get_tokenizer(bos_token="(BOS)", eos_token...

[View in documentation](test_processing_udop.py_docs.md)

### `tokenizer_class`

Occurrences: 2

Context: ...est(ProcessorTesterMixin, unittest.TestCase):     tokenizer_class = UdopTokenizer     rust_tokenizer_class = UdopTo...

[View in documentation](test_processing_udop.py_docs.md)

### `tokenizer_pretrained_name`

Occurrences: 3

Context: ...ssor.save_pretrained(cls.tmpdirname)          cls.tokenizer_pretrained_name = "microsoft/udop-large"          image_processor...

[View in documentation](test_processing_udop.py_docs.md)

### `torch`

Occurrences: 3

Context: ...TesterMixin   if is_torch_available():     import torch   if is_pytesseract_available():     from transfo...

[View in documentation](test_processing_udop.py_docs.md)

### `train_data`

Occurrences: 3

Context: ...     )             return encoded_inputs          train_data = preprocess_data(datasets["train"])          sel...

[View in documentation](test_processing_udop.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...ttest from functools import cached_property  from transformers import (     PreTrainedTokenizer,     PreTrainedT...

[View in documentation](test_processing_udop.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...     UdopTokenizer,     UdopTokenizerFast, ) from transformers.testing_utils import (     require_pytesseract,     require_sen...

[View in documentation](test_processing_udop.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...e_tokenizers,     require_torch,     slow, ) from transformers.utils import is_pytesseract_available, is_torch_availab...

[View in documentation](test_processing_udop.py_docs.md)

### `unittest`

Occurrences: 4

Context: ...he License.  import shutil import tempfile import unittest from functools import cached_property  from trans...

[View in documentation](test_processing_udop.py_docs.md)

### `use_fast`

Occurrences: 1

Context: ...etrained(                 tmpdir,                 use_fast=False,                 bos_token="(BOS)",        ...

[View in documentation](test_processing_udop.py_docs.md)

### `use_xlm`

Occurrences: 1

Context: ...sor.from_pretrained(             self.tmpdirname, use_xlm=True, bos_token="(BOS)", eos_token="(EOS)", do_re...

[View in documentation](test_processing_udop.py_docs.md)

### `word_labels`

Occurrences: 9

Context: ...           boxes = examples["bboxes"]             word_labels = examples["ner_tags"]             encoded_inputs...

[View in documentation](test_processing_udop.py_docs.md)

