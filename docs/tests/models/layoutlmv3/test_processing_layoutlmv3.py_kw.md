# Keywords: test_processing_layoutlmv3.py

**File**: `tests/models/layoutlmv3/test_processing_layoutlmv3.py`
**Keywords extracted**: 84

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2022 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_processing_layoutlmv3.py_docs.md)

### `LayoutLMv3ImageProcessor`

Occurrences: 11

Context: ...sseract_available():     from transformers import LayoutLMv3ImageProcessor   @require_pytesseract @require_tokenizers class ...

[View in documentation](test_processing_layoutlmv3.py_docs.md)

### `LayoutLMv3Processor`

Occurrences: 13

Context: ...erFast from transformers.models.layoutlmv3 import LayoutLMv3Processor, LayoutLMv3Tokenizer, LayoutLMv3TokenizerFast fro...

[View in documentation](test_processing_layoutlmv3.py_docs.md)

### `LayoutLMv3ProcessorIntegrationTests`

Occurrences: 1

Context: ...s tests @require_torch @require_pytesseract class LayoutLMv3ProcessorIntegrationTests(unittest.TestCase):     @cached_property     def ...

[View in documentation](test_processing_layoutlmv3.py_docs.md)

### `LayoutLMv3ProcessorTest`

Occurrences: 1

Context: ...   @require_pytesseract @require_tokenizers class LayoutLMv3ProcessorTest(ProcessorTesterMixin, unittest.TestCase):     tok...

[View in documentation](test_processing_layoutlmv3.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 2

Context: ... import cached_property  from transformers import PreTrainedTokenizer, PreTrainedTokenizerBase, PreTrainedTokenizerFast...

[View in documentation](test_processing_layoutlmv3.py_docs.md)

### `PreTrainedTokenizerBase`

Occurrences: 2

Context: ...ty  from transformers import PreTrainedTokenizer, PreTrainedTokenizerBase, PreTrainedTokenizerFast from transformers.models...

[View in documentation](test_processing_layoutlmv3.py_docs.md)

### `PreTrainedTokenizerFast`

Occurrences: 2

Context: ...ort PreTrainedTokenizer, PreTrainedTokenizerBase, PreTrainedTokenizerFast from transformers.models.layoutlmv3 import Layout...

[View in documentation](test_processing_layoutlmv3.py_docs.md)

### `ProcessorTesterMixin`

Occurrences: 2

Context: ..._available  from ...test_processing_common import ProcessorTesterMixin   if is_pytesseract_available():     from transfo...

[View in documentation](test_processing_layoutlmv3.py_docs.md)

### `Sennrich`

Occurrences: 1

Context: ...ssor      def setUp(self):         # Adapted from Sennrich et al. 2015 and https://github.com/rsennrich/subw...

[View in documentation](test_processing_layoutlmv3.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...tLMv3ProcessorTest(ProcessorTesterMixin, unittest.TestCase):     tokenizer_class = LayoutLMv3Tokenizer     r...

[View in documentation](test_processing_layoutlmv3.py_docs.md)

### `VOCAB_FILES_NAMES`

Occurrences: 3

Context: ....models.layoutlmv3.tokenization_layoutlmv3 import VOCAB_FILES_NAMES from transformers.testing_utils import require_py...

[View in documentation](test_processing_layoutlmv3.py_docs.md)

### `actual_keys`

Occurrences: 20

Context: ... "bbox", "input_ids", "pixel_values"]             actual_keys = sorted(input_processor.keys())             self...

[View in documentation](test_processing_layoutlmv3.py_docs.md)

### `add_visual_labels`

Occurrences: 2

Context: ...izer.from_pretrained("microsoft/layoutlmv3-base", add_visual_labels=False)         fast_tokenizer = LayoutLMv3Tokeniz...

[View in documentation](test_processing_layoutlmv3.py_docs.md)

### `apply_ocr`

Occurrences: 9

Context: ...ize": True,             "size": 224,             "apply_ocr": True,         }          image_processor = Layo...

[View in documentation](test_processing_layoutlmv3.py_docs.md)

### `attention_mask`

Occurrences: 10

Context: ...      # verify keys             expected_keys = ["attention_mask", "bbox", "input_ids", "pixel_values"]           ...

[View in documentation](test_processing_layoutlmv3.py_docs.md)

### `bos_token`

Occurrences: 4

Context: ...        tokenizer_add_kwargs = self.get_tokenizer(bos_token="(BOS)", eos_token="(EOS)")         image_process...

[View in documentation](test_processing_layoutlmv3.py_docs.md)

### `cached_property`

Occurrences: 3

Context: ...rt tempfile import unittest from functools import cached_property  from transformers import PreTrainedTokenizer, Pr...

[View in documentation](test_processing_layoutlmv3.py_docs.md)

### `datasets`

Occurrences: 1

Context: ...ument images from the DocVQA dataset         from datasets import load_dataset          ds = load_dataset("h...

[View in documentation](test_processing_layoutlmv3.py_docs.md)

### `do_resize`

Occurrences: 5

Context: ...s))          image_processor_map = {             "do_resize": True,             "size": 224,             "app...

[View in documentation](test_processing_layoutlmv3.py_docs.md)

### `eos_token`

Occurrences: 4

Context: ...dd_kwargs = self.get_tokenizer(bos_token="(BOS)", eos_token="(EOS)")         image_processor_add_kwargs = sel...

[View in documentation](test_processing_layoutlmv3.py_docs.md)

### `expected_bbox`

Occurrences: 8

Context: ..._decoding)              # verify bbox             expected_bbox = [                 [0, 0, 0, 0],                ...

[View in documentation](test_processing_layoutlmv3.py_docs.md)

### `expected_decoding`

Occurrences: 22

Context: ...his was obtained with Tesseract 4.1.1             expected_decoding = "<s> 11:14 to 11:39 a.m 11:39 to 11:44 a.m. 11:...

[View in documentation](test_processing_layoutlmv3.py_docs.md)

### `expected_keys`

Occurrences: 20

Context: ...sors="pt")              # verify keys             expected_keys = ["attention_mask", "bbox", "input_ids", "pixel_...

[View in documentation](test_processing_layoutlmv3.py_docs.md)

### `expected_labels`

Occurrences: 4

Context: ...ecoding)              # verify labels             expected_labels = [-100, 1, -100, 2, -100]             self.asser...

[View in documentation](test_processing_layoutlmv3.py_docs.md)

### `fast_tokenizer`

Occurrences: 2

Context: ...ayoutlmv3-base", add_visual_labels=False)         fast_tokenizer = LayoutLMv3TokenizerFast.from_pretrained("micros...

[View in documentation](test_processing_layoutlmv3.py_docs.md)

### `fixtures_docvqa`

Occurrences: 1

Context: ...t          ds = load_dataset("hf-internal-testing/fixtures_docvqa", split="test")         return ds[0]["image"].con...

[View in documentation](test_processing_layoutlmv3.py_docs.md)

### `from_pretrained`

Occurrences: 8

Context: ...nedTokenizer:         return self.tokenizer_class.from_pretrained(self.tmpdirname, **kwargs)      def get_rust_toke...

[View in documentation](test_processing_layoutlmv3.py_docs.md)

### `functools`

Occurrences: 1

Context: ...mport shutil import tempfile import unittest from functools import cached_property  from transformers import ...

[View in documentation](test_processing_layoutlmv3.py_docs.md)

### `get_image_processor`

Occurrences: 5

Context: ...rgs), self.get_rust_tokenizer(**kwargs)]      def get_image_processor(self, **kwargs):         return LayoutLMv3ImagePr...

[View in documentation](test_processing_layoutlmv3.py_docs.md)

### `get_images`

Occurrences: 6

Context: ...(unittest.TestCase):     @cached_property     def get_images(self):         # we verify our implementation on ...

[View in documentation](test_processing_layoutlmv3.py_docs.md)

### `get_rust_tokenizer`

Occurrences: 3

Context: ...om_pretrained(self.tmpdirname, **kwargs)      def get_rust_tokenizer(self, **kwargs) -> PreTrainedTokenizerFast:      ...

[View in documentation](test_processing_layoutlmv3.py_docs.md)

### `get_tokenizer`

Occurrences: 5

Context: ...   processor = LayoutLMv3Processor(tokenizer=self.get_tokenizer(), image_processor=image_processor)         proce...

[View in documentation](test_processing_layoutlmv3.py_docs.md)

### `get_tokenizers`

Occurrences: 8

Context: ...om_pretrained(self.tmpdirname, **kwargs)      def get_tokenizers(self, **kwargs) -> list[PreTrainedTokenizerBase]:...

[View in documentation](test_processing_layoutlmv3.py_docs.md)

### `get_vocab`

Occurrences: 6

Context: ...             self.assertEqual(processor.tokenizer.get_vocab(), tokenizer.get_vocab())             self.assert...

[View in documentation](test_processing_layoutlmv3.py_docs.md)

### `image_processor`

Occurrences: 31

Context: ...            "apply_ocr": True,         }          image_processor = LayoutLMv3ImageProcessor(**image_processor_map)...

[View in documentation](test_processing_layoutlmv3.py_docs.md)

### `image_processor_add_kwargs`

Occurrences: 4

Context: ...zer(bos_token="(BOS)", eos_token="(EOS)")         image_processor_add_kwargs = self.get_image_processor(do_resize=False, size=...

[View in documentation](test_processing_layoutlmv3.py_docs.md)

### `image_processor_map`

Occurrences: 2

Context: ...             fp.write("\n".join(merges))          image_processor_map = {             "do_resize": True,             "s...

[View in documentation](test_processing_layoutlmv3.py_docs.md)

### `input_ids`

Occurrences: 31

Context: ...      expected_keys = ["attention_mask", "bbox", "input_ids", "pixel_values"]             actual_keys = sorte...

[View in documentation](test_processing_layoutlmv3.py_docs.md)

### `input_image_proc`

Occurrences: 4

Context: ...tokenizer)              # not batched             input_image_proc = image_processor(images[0], return_tensors="pt")...

[View in documentation](test_processing_layoutlmv3.py_docs.md)

### `input_processor`

Occurrences: 39

Context: ...essor(images[0], return_tensors="pt")             input_processor = processor(images[0], return_tensors="pt")      ...

[View in documentation](test_processing_layoutlmv3.py_docs.md)

### `is_pytesseract_available`

Occurrences: 2

Context: ...equire_torch, slow from transformers.utils import is_pytesseract_available  from ...test_processing_common import ProcessorT...

[View in documentation](test_processing_layoutlmv3.py_docs.md)

### `json`

Occurrences: 2

Context: ...ions and # limitations under the License.  import json import os import shutil import tempfile import un...

[View in documentation](test_processing_layoutlmv3.py_docs.md)

### `load_dataset`

Occurrences: 2

Context: ...m the DocVQA dataset         from datasets import load_dataset          ds = load_dataset("hf-internal-testing/f...

[View in documentation](test_processing_layoutlmv3.py_docs.md)

### `max_length`

Occurrences: 2

Context: ...ssor(                 images, questions, padding="max_length", max_length=20, truncation=True, return_tensors=...

[View in documentation](test_processing_layoutlmv3.py_docs.md)

### `merges_file`

Occurrences: 3

Context: ...me, VOCAB_FILES_NAMES["vocab_file"])         self.merges_file = os.path.join(self.tmpdirname, VOCAB_FILES_NAMES...

[View in documentation](test_processing_layoutlmv3.py_docs.md)

### `pixel_values`

Occurrences: 14

Context: ...d_keys = ["attention_mask", "bbox", "input_ids", "pixel_values"]             actual_keys = sorted(input_processo...

[View in documentation](test_processing_layoutlmv3.py_docs.md)

### `processor_class`

Occurrences: 1

Context: ...ust_tokenizer_class = LayoutLMv3TokenizerFast     processor_class = LayoutLMv3Processor      def setUp(self):      ...

[View in documentation](test_processing_layoutlmv3.py_docs.md)

### `require_pytesseract`

Occurrences: 3

Context: ...ILES_NAMES from transformers.testing_utils import require_pytesseract, require_tokenizers, require_torch, slow from tra...

[View in documentation](test_processing_layoutlmv3.py_docs.md)

### `require_tokenizers`

Occurrences: 2

Context: ...formers.testing_utils import require_pytesseract, require_tokenizers, require_torch, slow from transformers.utils impo...

[View in documentation](test_processing_layoutlmv3.py_docs.md)

### `require_torch`

Occurrences: 2

Context: ...s import require_pytesseract, require_tokenizers, require_torch, slow from transformers.utils import is_pytessera...

[View in documentation](test_processing_layoutlmv3.py_docs.md)

### `return_tensors`

Occurrences: 12

Context: ...    input_image_proc = image_processor(images[0], return_tensors="pt")             input_processor = processor(ima...

[View in documentation](test_processing_layoutlmv3.py_docs.md)

### `rust_tokenizer_class`

Occurrences: 2

Context: ...e):     tokenizer_class = LayoutLMv3Tokenizer     rust_tokenizer_class = LayoutLMv3TokenizerFast     processor_class = L...

[View in documentation](test_processing_layoutlmv3.py_docs.md)

### `save_pretrained`

Occurrences: 3

Context: ...mage_processor=image_processor)         processor.save_pretrained(self.tmpdirname)      def get_tokenizer(self, **k...

[View in documentation](test_processing_layoutlmv3.py_docs.md)

### `setUp`

Occurrences: 1

Context: ...   processor_class = LayoutLMv3Processor      def setUp(self):         # Adapted from Sennrich et al. 201...

[View in documentation](test_processing_layoutlmv3.py_docs.md)

### `shutil`

Occurrences: 2

Context: ... under the License.  import json import os import shutil import tempfile import unittest from functools im...

[View in documentation](test_processing_layoutlmv3.py_docs.md)

### `slow_tokenizer`

Occurrences: 2

Context: ...ed_property     def get_tokenizers(self):         slow_tokenizer = LayoutLMv3Tokenizer.from_pretrained("microsoft/...

[View in documentation](test_processing_layoutlmv3.py_docs.md)

### `special_tokens_map`

Occurrences: 1

Context: ...\u0120l o", "\u0120lo w", "e r", ""]         self.special_tokens_map = {"unk_token": "<unk>"}          self.vocab_file...

[View in documentation](test_processing_layoutlmv3.py_docs.md)

### `tearDown`

Occurrences: 1

Context: ...om_pretrained(self.tmpdirname, **kwargs)      def tearDown(self):         shutil.rmtree(self.tmpdirname)    ...

[View in documentation](test_processing_layoutlmv3.py_docs.md)

### `tempfile`

Occurrences: 2

Context: ...ense.  import json import os import shutil import tempfile import unittest from functools import cached_prop...

[View in documentation](test_processing_layoutlmv3.py_docs.md)

### `test_processing_common`

Occurrences: 1

Context: ...rs.utils import is_pytesseract_available  from ...test_processing_common import ProcessorTesterMixin   if is_pytesseract_a...

[View in documentation](test_processing_layoutlmv3.py_docs.md)

### `test_processor_case_1`

Occurrences: 1

Context: ...low_tokenizer, fast_tokenizer]      @slow     def test_processor_case_1(self):         # case 1: document image classific...

[View in documentation](test_processing_layoutlmv3.py_docs.md)

### `test_processor_case_2`

Occurrences: 1

Context: ...l(decoding, expected_decoding)      @slow     def test_processor_case_2(self):         # case 2: document image classific...

[View in documentation](test_processing_layoutlmv3.py_docs.md)

### `test_processor_case_3`

Occurrences: 1

Context: ...ox[1].tolist(), expected_bbox)      @slow     def test_processor_case_3(self):         # case 3: token classification (tr...

[View in documentation](test_processing_layoutlmv3.py_docs.md)

### `test_processor_case_4`

Occurrences: 1

Context: ...[1].tolist(), expected_labels)      @slow     def test_processor_case_4(self):         # case 4: visual question answerin...

[View in documentation](test_processing_layoutlmv3.py_docs.md)

### `test_processor_case_5`

Occurrences: 1

Context: ...ox[1].tolist(), expected_bbox)      @slow     def test_processor_case_5(self):         # case 5: visual question answerin...

[View in documentation](test_processing_layoutlmv3.py_docs.md)

### `test_save_load_pretrained_additional_features`

Occurrences: 1

Context: ...age_processor, LayoutLMv3ImageProcessor)      def test_save_load_pretrained_additional_features(self):         processor = LayoutLMv3Processor(im...

[View in documentation](test_processing_layoutlmv3.py_docs.md)

### `test_save_load_pretrained_default`

Occurrences: 1

Context: ...:         shutil.rmtree(self.tmpdirname)      def test_save_load_pretrained_default(self):         image_processor = self.get_image_p...

[View in documentation](test_processing_layoutlmv3.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...utlmv3 import VOCAB_FILES_NAMES from transformers.testing_utils import require_pytesseract, require_tokenizers, r...

[View in documentation](test_processing_layoutlmv3.py_docs.md)

### `to_json_string`

Occurrences: 6

Context: ...       self.assertEqual(processor.image_processor.to_json_string(), image_processor.to_json_string())             ...

[View in documentation](test_processing_layoutlmv3.py_docs.md)

### `tokenizer_add_kwargs`

Occurrences: 4

Context: ...elf.tmpdirname)          # slow tokenizer         tokenizer_add_kwargs = self.get_tokenizer(bos_token="(BOS)", eos_token...

[View in documentation](test_processing_layoutlmv3.py_docs.md)

### `tokenizer_class`

Occurrences: 2

Context: ...est(ProcessorTesterMixin, unittest.TestCase):     tokenizer_class = LayoutLMv3Tokenizer     rust_tokenizer_class = ...

[View in documentation](test_processing_layoutlmv3.py_docs.md)

### `transformers`

Occurrences: 6

Context: ...ttest from functools import cached_property  from transformers import PreTrainedTokenizer, PreTrainedTokenizerBa...

[View in documentation](test_processing_layoutlmv3.py_docs.md)

### `transformers.models.layoutlmv3`

Occurrences: 2

Context: ...rainedTokenizerBase, PreTrainedTokenizerFast from transformers.models.layoutlmv3 import LayoutLMv3Processor, LayoutLMv3Tokenizer, ...

[View in documentation](test_processing_layoutlmv3.py_docs.md)

### `transformers.models.layoutlmv3.tokenization_layoutlmv3`

Occurrences: 1

Context: ...LayoutLMv3Tokenizer, LayoutLMv3TokenizerFast from transformers.models.layoutlmv3.tokenization_layoutlmv3 import VOCAB_FILES_NAMES from transformers.testin...

[View in documentation](test_processing_layoutlmv3.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...nization_layoutlmv3 import VOCAB_FILES_NAMES from transformers.testing_utils import require_pytesseract, require_tokenizers, r...

[View in documentation](test_processing_layoutlmv3.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...act, require_tokenizers, require_torch, slow from transformers.utils import is_pytesseract_available  from ...test_pro...

[View in documentation](test_processing_layoutlmv3.py_docs.md)

### `unittest`

Occurrences: 3

Context: ...on import os import shutil import tempfile import unittest from functools import cached_property  from trans...

[View in documentation](test_processing_layoutlmv3.py_docs.md)

### `unk_token`

Occurrences: 1

Context: ...", "e r", ""]         self.special_tokens_map = {"unk_token": "<unk>"}          self.vocab_file = os.path.joi...

[View in documentation](test_processing_layoutlmv3.py_docs.md)

### `use_fast`

Occurrences: 1

Context: ...sor.from_pretrained(             self.tmpdirname, use_fast=False, bos_token="(BOS)", eos_token="(EOS)", do_r...

[View in documentation](test_processing_layoutlmv3.py_docs.md)

### `vocab_file`

Occurrences: 3

Context: ...tokens_map = {"unk_token": "<unk>"}          self.vocab_file = os.path.join(self.tmpdirname, VOCAB_FILES_NAMES...

[View in documentation](test_processing_layoutlmv3.py_docs.md)

### `vocab_tokens`

Occurrences: 2

Context: ...     self.tmpdirname = tempfile.mkdtemp()         vocab_tokens = dict(zip(vocab, range(len(vocab))))         mer...

[View in documentation](test_processing_layoutlmv3.py_docs.md)

### `word_labels`

Occurrences: 6

Context: ... boxes = [[1, 2, 3, 4], [5, 6, 7, 8]]             word_labels = [1, 2]             input_processor = processor(...

[View in documentation](test_processing_layoutlmv3.py_docs.md)

