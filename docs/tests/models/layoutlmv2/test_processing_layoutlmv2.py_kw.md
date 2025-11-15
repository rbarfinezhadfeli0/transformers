# Keywords: test_processing_layoutlmv2.py

**File**: `tests/models/layoutlmv2/test_processing_layoutlmv2.py`
**Keywords extracted**: 88

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2021 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_processing_layoutlmv2.py_docs.md)

### `LayoutLMv2ImageProcessor`

Occurrences: 11

Context: ...sseract_available():     from transformers import LayoutLMv2ImageProcessor   @require_pytesseract @require_tokenizers class ...

[View in documentation](test_processing_layoutlmv2.py_docs.md)

### `LayoutLMv2Processor`

Occurrences: 14

Context: ...erFast from transformers.models.layoutlmv2 import LayoutLMv2Processor, LayoutLMv2Tokenizer, LayoutLMv2TokenizerFast fro...

[View in documentation](test_processing_layoutlmv2.py_docs.md)

### `LayoutLMv2ProcessorIntegrationTests`

Occurrences: 1

Context: ...s tests @require_torch @require_pytesseract class LayoutLMv2ProcessorIntegrationTests(unittest.TestCase):     @cached_property     def ...

[View in documentation](test_processing_layoutlmv2.py_docs.md)

### `LayoutLMv2ProcessorTest`

Occurrences: 1

Context: ...   @require_pytesseract @require_tokenizers class LayoutLMv2ProcessorTest(ProcessorTesterMixin, unittest.TestCase):     tok...

[View in documentation](test_processing_layoutlmv2.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 2

Context: ... import cached_property  from transformers import PreTrainedTokenizer, PreTrainedTokenizerBase, PreTrainedTokenizerFast...

[View in documentation](test_processing_layoutlmv2.py_docs.md)

### `PreTrainedTokenizerBase`

Occurrences: 2

Context: ...ty  from transformers import PreTrainedTokenizer, PreTrainedTokenizerBase, PreTrainedTokenizerFast from transformers.models...

[View in documentation](test_processing_layoutlmv2.py_docs.md)

### `PreTrainedTokenizerFast`

Occurrences: 2

Context: ...ort PreTrainedTokenizer, PreTrainedTokenizerBase, PreTrainedTokenizerFast from transformers.models.layoutlmv2 import Layout...

[View in documentation](test_processing_layoutlmv2.py_docs.md)

### `ProcessorTesterMixin`

Occurrences: 2

Context: ..._available  from ...test_processing_common import ProcessorTesterMixin   if is_pytesseract_available():     from transfo...

[View in documentation](test_processing_layoutlmv2.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...tLMv2ProcessorTest(ProcessorTesterMixin, unittest.TestCase):     tokenizer_class = LayoutLMv2Tokenizer     r...

[View in documentation](test_processing_layoutlmv2.py_docs.md)

### `VOCAB_FILES_NAMES`

Occurrences: 2

Context: ....models.layoutlmv2.tokenization_layoutlmv2 import VOCAB_FILES_NAMES from transformers.testing_utils import require_py...

[View in documentation](test_processing_layoutlmv2.py_docs.md)

### `actual_keys`

Occurrences: 20

Context: ...mage", "input_ids", "token_type_ids"]             actual_keys = sorted(input_processor.keys())             self...

[View in documentation](test_processing_layoutlmv2.py_docs.md)

### `apply_ocr`

Occurrences: 9

Context: ...ize": True,             "size": 224,             "apply_ocr": True,         }          self.tmpdirname = temp...

[View in documentation](test_processing_layoutlmv2.py_docs.md)

### `attention_mask`

Occurrences: 10

Context: ...      # verify keys             expected_keys = ["attention_mask", "bbox", "image", "input_ids", "token_type_ids"]...

[View in documentation](test_processing_layoutlmv2.py_docs.md)

### `bos_token`

Occurrences: 4

Context: ...        tokenizer_add_kwargs = self.get_tokenizer(bos_token="(BOS)", eos_token="(EOS)")         image_process...

[View in documentation](test_processing_layoutlmv2.py_docs.md)

### `cached_property`

Occurrences: 3

Context: ...rt tempfile import unittest from functools import cached_property  from transformers import PreTrainedTokenizer, Pr...

[View in documentation](test_processing_layoutlmv2.py_docs.md)

### `datasets`

Occurrences: 4

Context: ...oken down into multiple sequences).          from datasets import load_dataset          # set up         dat...

[View in documentation](test_processing_layoutlmv2.py_docs.md)

### `do_resize`

Occurrences: 5

Context: ...  ]          image_processor_map = {             "do_resize": True,             "size": 224,             "app...

[View in documentation](test_processing_layoutlmv2.py_docs.md)

### `encoded_inputs`

Occurrences: 2

Context: ...   word_labels = examples["ner_tags"]             encoded_inputs = processor(                 images,             ...

[View in documentation](test_processing_layoutlmv2.py_docs.md)

### `eos_token`

Occurrences: 4

Context: ...dd_kwargs = self.get_tokenizer(bos_token="(BOS)", eos_token="(EOS)")         image_processor_add_kwargs = sel...

[View in documentation](test_processing_layoutlmv2.py_docs.md)

### `expected_bbox`

Occurrences: 8

Context: ..._decoding)              # verify bbox             expected_bbox = [                 [0, 0, 0, 0],                ...

[View in documentation](test_processing_layoutlmv2.py_docs.md)

### `expected_decoding`

Occurrences: 22

Context: ...his was obtained with Tesseract 4.1.1             expected_decoding = "[CLS] 11 : 14 to 11 : 39 a. m 11 : 39 to 11 : ...

[View in documentation](test_processing_layoutlmv2.py_docs.md)

### `expected_keys`

Occurrences: 20

Context: ...sors="pt")              # verify keys             expected_keys = ["attention_mask", "bbox", "image", "input_ids"...

[View in documentation](test_processing_layoutlmv2.py_docs.md)

### `expected_labels`

Occurrences: 4

Context: ...ecoding)              # verify labels             expected_labels = [-100, 1, -100, 2, -100]             self.asser...

[View in documentation](test_processing_layoutlmv2.py_docs.md)

### `fast_tokenizer`

Occurrences: 2

Context: ...ined("microsoft/layoutlmv2-base-uncased")         fast_tokenizer = LayoutLMv2TokenizerFast.from_pretrained("micros...

[View in documentation](test_processing_layoutlmv2.py_docs.md)

### `fixtures_docvqa`

Occurrences: 1

Context: ...t          ds = load_dataset("hf-internal-testing/fixtures_docvqa", split="test")         return ds[0]["image"].con...

[View in documentation](test_processing_layoutlmv2.py_docs.md)

### `from_pretrained`

Occurrences: 9

Context: ...nedTokenizer:         return self.tokenizer_class.from_pretrained(self.tmpdirname, **kwargs)      def get_rust_toke...

[View in documentation](test_processing_layoutlmv2.py_docs.md)

### `functools`

Occurrences: 1

Context: ...mport shutil import tempfile import unittest from functools import cached_property  from transformers import ...

[View in documentation](test_processing_layoutlmv2.py_docs.md)

### `get_image_processor`

Occurrences: 5

Context: ...rgs), self.get_rust_tokenizer(**kwargs)]      def get_image_processor(self, **kwargs):         return LayoutLMv2ImagePr...

[View in documentation](test_processing_layoutlmv2.py_docs.md)

### `get_images`

Occurrences: 6

Context: ...(unittest.TestCase):     @cached_property     def get_images(self):         # we verify our implementation on ...

[View in documentation](test_processing_layoutlmv2.py_docs.md)

### `get_rust_tokenizer`

Occurrences: 3

Context: ...om_pretrained(self.tmpdirname, **kwargs)      def get_rust_tokenizer(self, **kwargs) -> PreTrainedTokenizerFast:      ...

[View in documentation](test_processing_layoutlmv2.py_docs.md)

### `get_tokenizer`

Occurrences: 5

Context: ...   processor = LayoutLMv2Processor(tokenizer=self.get_tokenizer(), image_processor=image_processor)         proce...

[View in documentation](test_processing_layoutlmv2.py_docs.md)

### `get_tokenizers`

Occurrences: 8

Context: ...om_pretrained(self.tmpdirname, **kwargs)      def get_tokenizers(self, **kwargs) -> list[PreTrainedTokenizerBase]:...

[View in documentation](test_processing_layoutlmv2.py_docs.md)

### `get_vocab`

Occurrences: 6

Context: ...             self.assertEqual(processor.tokenizer.get_vocab(), tokenizer.get_vocab())             self.assert...

[View in documentation](test_processing_layoutlmv2.py_docs.md)

### `image_processor`

Occurrences: 31

Context: ....join([x + "\n" for x in vocab_tokens]))          image_processor = LayoutLMv2ImageProcessor(**image_processor_map)...

[View in documentation](test_processing_layoutlmv2.py_docs.md)

### `image_processor_add_kwargs`

Occurrences: 4

Context: ...zer(bos_token="(BOS)", eos_token="(EOS)")         image_processor_add_kwargs = self.get_image_processor(do_resize=False, size=...

[View in documentation](test_processing_layoutlmv2.py_docs.md)

### `image_processor_map`

Occurrences: 2

Context: ...  "low",             "lowest",         ]          image_processor_map = {             "do_resize": True,             "s...

[View in documentation](test_processing_layoutlmv2.py_docs.md)

### `input_ids`

Occurrences: 33

Context: ... still have 1-to-1 mapping between the images and input_ids (sequences that are too long are broken down into...

[View in documentation](test_processing_layoutlmv2.py_docs.md)

### `input_image_proc`

Occurrences: 4

Context: ...tokenizer)              # not batched             input_image_proc = image_processor(images[0], return_tensors="pt")...

[View in documentation](test_processing_layoutlmv2.py_docs.md)

### `input_processor`

Occurrences: 39

Context: ...essor(images[0], return_tensors="pt")             input_processor = processor(images[0], return_tensors="pt")      ...

[View in documentation](test_processing_layoutlmv2.py_docs.md)

### `is_pytesseract_available`

Occurrences: 2

Context: ...equire_torch, slow from transformers.utils import is_pytesseract_available  from ...test_processing_common import ProcessorT...

[View in documentation](test_processing_layoutlmv2.py_docs.md)

### `load_dataset`

Occurrences: 4

Context: ...ultiple sequences).          from datasets import load_dataset          # set up         datasets = load_dataset...

[View in documentation](test_processing_layoutlmv2.py_docs.md)

### `max_length`

Occurrences: 3

Context: ...word_labels=word_labels,                 padding="max_length",                 truncation=True,               ...

[View in documentation](test_processing_layoutlmv2.py_docs.md)

### `ner_tags`

Occurrences: 1

Context: ...les["bboxes"]             word_labels = examples["ner_tags"]             encoded_inputs = processor(        ...

[View in documentation](test_processing_layoutlmv2.py_docs.md)

### `no_ocr`

Occurrences: 1

Context: ...ed("microsoft/layoutlmv2-base-uncased", revision="no_ocr")          def preprocess_data(examples):        ...

[View in documentation](test_processing_layoutlmv2.py_docs.md)

### `pixel_values`

Occurrences: 2

Context: ...         self.assertAlmostEqual(input_image_proc["pixel_values"].sum(), input_processor["image"].sum(), delta=1e...

[View in documentation](test_processing_layoutlmv2.py_docs.md)

### `preprocess_data`

Occurrences: 2

Context: ...v2-base-uncased", revision="no_ocr")          def preprocess_data(examples):             images = [image.convert("R...

[View in documentation](test_processing_layoutlmv2.py_docs.md)

### `processor_class`

Occurrences: 1

Context: ...ust_tokenizer_class = LayoutLMv2TokenizerFast     processor_class = LayoutLMv2Processor      def setUp(self):      ...

[View in documentation](test_processing_layoutlmv2.py_docs.md)

### `require_pytesseract`

Occurrences: 3

Context: ...ILES_NAMES from transformers.testing_utils import require_pytesseract, require_tokenizers, require_torch, slow from tra...

[View in documentation](test_processing_layoutlmv2.py_docs.md)

### `require_tokenizers`

Occurrences: 2

Context: ...formers.testing_utils import require_pytesseract, require_tokenizers, require_torch, slow from transformers.utils impo...

[View in documentation](test_processing_layoutlmv2.py_docs.md)

### `require_torch`

Occurrences: 2

Context: ...s import require_pytesseract, require_tokenizers, require_torch, slow from transformers.utils import is_pytessera...

[View in documentation](test_processing_layoutlmv2.py_docs.md)

### `return_offsets_mapping`

Occurrences: 1

Context: ...=True,                 stride=50,                 return_offsets_mapping=True,                 return_tensors="pt",       ...

[View in documentation](test_processing_layoutlmv2.py_docs.md)

### `return_overflowing_tokens`

Occurrences: 1

Context: ...                 truncation=True,                 return_overflowing_tokens=True,                 stride=50,                 ...

[View in documentation](test_processing_layoutlmv2.py_docs.md)

### `return_tensors`

Occurrences: 13

Context: ...     return_offsets_mapping=True,                 return_tensors="pt",             )             return encoded_in...

[View in documentation](test_processing_layoutlmv2.py_docs.md)

### `rust_tokenizer_class`

Occurrences: 2

Context: ...e):     tokenizer_class = LayoutLMv2Tokenizer     rust_tokenizer_class = LayoutLMv2TokenizerFast     processor_class = L...

[View in documentation](test_processing_layoutlmv2.py_docs.md)

### `save_pretrained`

Occurrences: 3

Context: ...mage_processor=image_processor)         processor.save_pretrained(self.tmpdirname)      def get_tokenizer(self, **k...

[View in documentation](test_processing_layoutlmv2.py_docs.md)

### `setUp`

Occurrences: 1

Context: ...   processor_class = LayoutLMv2Processor      def setUp(self):         vocab_tokens = [             "[UNK...

[View in documentation](test_processing_layoutlmv2.py_docs.md)

### `shutil`

Occurrences: 2

Context: ... limitations under the License.  import os import shutil import tempfile import unittest from functools im...

[View in documentation](test_processing_layoutlmv2.py_docs.md)

### `slow_tokenizer`

Occurrences: 2

Context: ...ed_property     def get_tokenizers(self):         slow_tokenizer = LayoutLMv2Tokenizer.from_pretrained("microsoft/...

[View in documentation](test_processing_layoutlmv2.py_docs.md)

### `tearDown`

Occurrences: 1

Context: ...om_pretrained(self.tmpdirname, **kwargs)      def tearDown(self):         shutil.rmtree(self.tmpdirname)    ...

[View in documentation](test_processing_layoutlmv2.py_docs.md)

### `tempfile`

Occurrences: 2

Context: ...nder the License.  import os import shutil import tempfile import unittest from functools import cached_prop...

[View in documentation](test_processing_layoutlmv2.py_docs.md)

### `test_overflowing_tokens`

Occurrences: 1

Context: ...sor, LayoutLMv2ImageProcessor)      @slow     def test_overflowing_tokens(self):         # In the case of overflowing token...

[View in documentation](test_processing_layoutlmv2.py_docs.md)

### `test_processing_common`

Occurrences: 1

Context: ...rs.utils import is_pytesseract_available  from ...test_processing_common import ProcessorTesterMixin   if is_pytesseract_a...

[View in documentation](test_processing_layoutlmv2.py_docs.md)

### `test_processor_case_1`

Occurrences: 1

Context: ...low_tokenizer, fast_tokenizer]      @slow     def test_processor_case_1(self):         # case 1: document image classific...

[View in documentation](test_processing_layoutlmv2.py_docs.md)

### `test_processor_case_2`

Occurrences: 1

Context: ...l(decoding, expected_decoding)      @slow     def test_processor_case_2(self):         # case 2: document image classific...

[View in documentation](test_processing_layoutlmv2.py_docs.md)

### `test_processor_case_3`

Occurrences: 1

Context: ...ox[1].tolist(), expected_bbox)      @slow     def test_processor_case_3(self):         # case 3: token classification (tr...

[View in documentation](test_processing_layoutlmv2.py_docs.md)

### `test_processor_case_4`

Occurrences: 1

Context: ...[1].tolist(), expected_labels)      @slow     def test_processor_case_4(self):         # case 4: visual question answerin...

[View in documentation](test_processing_layoutlmv2.py_docs.md)

### `test_processor_case_5`

Occurrences: 1

Context: ...ox[1].tolist(), expected_bbox)      @slow     def test_processor_case_5(self):         # case 5: visual question answerin...

[View in documentation](test_processing_layoutlmv2.py_docs.md)

### `test_save_load_pretrained_additional_features`

Occurrences: 1

Context: ...age_processor, LayoutLMv2ImageProcessor)      def test_save_load_pretrained_additional_features(self):         processor = LayoutLMv2Processor(im...

[View in documentation](test_processing_layoutlmv2.py_docs.md)

### `test_save_load_pretrained_default`

Occurrences: 1

Context: ...:         shutil.rmtree(self.tmpdirname)      def test_save_load_pretrained_default(self):         image_processor = self.get_image_p...

[View in documentation](test_processing_layoutlmv2.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...utlmv2 import VOCAB_FILES_NAMES from transformers.testing_utils import require_pytesseract, require_tokenizers, r...

[View in documentation](test_processing_layoutlmv2.py_docs.md)

### `to_json_string`

Occurrences: 6

Context: ...       self.assertEqual(processor.image_processor.to_json_string(), image_processor.to_json_string())             ...

[View in documentation](test_processing_layoutlmv2.py_docs.md)

### `token_type_ids`

Occurrences: 10

Context: ...["attention_mask", "bbox", "image", "input_ids", "token_type_ids"]             actual_keys = sorted(input_processo...

[View in documentation](test_processing_layoutlmv2.py_docs.md)

### `tokenizer_add_kwargs`

Occurrences: 4

Context: ...elf.tmpdirname)          # slow tokenizer         tokenizer_add_kwargs = self.get_tokenizer(bos_token="(BOS)", eos_token...

[View in documentation](test_processing_layoutlmv2.py_docs.md)

### `tokenizer_class`

Occurrences: 2

Context: ...est(ProcessorTesterMixin, unittest.TestCase):     tokenizer_class = LayoutLMv2Tokenizer     rust_tokenizer_class = ...

[View in documentation](test_processing_layoutlmv2.py_docs.md)

### `train_data`

Occurrences: 3

Context: ...     )             return encoded_inputs          train_data = preprocess_data(datasets["train"])          sel...

[View in documentation](test_processing_layoutlmv2.py_docs.md)

### `transformers`

Occurrences: 6

Context: ...ttest from functools import cached_property  from transformers import PreTrainedTokenizer, PreTrainedTokenizerBa...

[View in documentation](test_processing_layoutlmv2.py_docs.md)

### `transformers.models.layoutlmv2`

Occurrences: 2

Context: ...rainedTokenizerBase, PreTrainedTokenizerFast from transformers.models.layoutlmv2 import LayoutLMv2Processor, LayoutLMv2Tokenizer, ...

[View in documentation](test_processing_layoutlmv2.py_docs.md)

### `transformers.models.layoutlmv2.tokenization_layoutlmv2`

Occurrences: 1

Context: ...LayoutLMv2Tokenizer, LayoutLMv2TokenizerFast from transformers.models.layoutlmv2.tokenization_layoutlmv2 import VOCAB_FILES_NAMES from transformers.testin...

[View in documentation](test_processing_layoutlmv2.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...nization_layoutlmv2 import VOCAB_FILES_NAMES from transformers.testing_utils import require_pytesseract, require_tokenizers, r...

[View in documentation](test_processing_layoutlmv2.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...act, require_tokenizers, require_torch, slow from transformers.utils import is_pytesseract_available  from ...test_pro...

[View in documentation](test_processing_layoutlmv2.py_docs.md)

### `unittest`

Occurrences: 3

Context: ....  import os import shutil import tempfile import unittest from functools import cached_property  from trans...

[View in documentation](test_processing_layoutlmv2.py_docs.md)

### `use_fast`

Occurrences: 1

Context: ...sor.from_pretrained(             self.tmpdirname, use_fast=False, bos_token="(BOS)", eos_token="(EOS)", do_r...

[View in documentation](test_processing_layoutlmv2.py_docs.md)

### `vocab_file`

Occurrences: 3

Context: ...self.tmpdirname = tempfile.mkdtemp()         self.vocab_file = os.path.join(self.tmpdirname, VOCAB_FILES_NAMES...

[View in documentation](test_processing_layoutlmv2.py_docs.md)

### `vocab_tokens`

Occurrences: 2

Context: ...LayoutLMv2Processor      def setUp(self):         vocab_tokens = [             "[UNK]",             "[CLS]",    ...

[View in documentation](test_processing_layoutlmv2.py_docs.md)

### `vocab_writer`

Occurrences: 2

Context: ...h open(self.vocab_file, "w", encoding="utf-8") as vocab_writer:             vocab_writer.write("".join([x + "\n"...

[View in documentation](test_processing_layoutlmv2.py_docs.md)

### `word_labels`

Occurrences: 9

Context: ...           boxes = examples["bboxes"]             word_labels = examples["ner_tags"]             encoded_inputs...

[View in documentation](test_processing_layoutlmv2.py_docs.md)

