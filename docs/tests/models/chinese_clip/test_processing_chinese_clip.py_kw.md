# Keywords: test_processing_chinese_clip.py

**File**: `tests/models/chinese_clip/test_processing_chinese_clip.py`
**Keywords extracted**: 78

---

## Keyword Index

### `BertTokenizer`

Occurrences: 3

Context: ...unittest  import pytest  from transformers import BertTokenizer, BertTokenizerFast from transformers.models.bert....

[View in documentation](test_processing_chinese_clip.py_docs.md)

### `BertTokenizerFast`

Occurrences: 4

Context: ...t pytest  from transformers import BertTokenizer, BertTokenizerFast from transformers.models.bert.tokenization_bert i...

[View in documentation](test_processing_chinese_clip.py_docs.md)

### `ChineseCLIPImageProcessor`

Occurrences: 6

Context: ..._vision_available():     from transformers import ChineseCLIPImageProcessor, ChineseCLIPProcessor   @require_vision class Chi...

[View in documentation](test_processing_chinese_clip.py_docs.md)

### `ChineseCLIPProcessorTest`

Occurrences: 1

Context: ...sor, ChineseCLIPProcessor   @require_vision class ChineseCLIPProcessorTest(ProcessorTesterMixin, unittest.TestCase):     pro...

[View in documentation](test_processing_chinese_clip.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2021 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_processing_chinese_clip.py_docs.md)

### `ProcessorTesterMixin`

Occurrences: 2

Context: ..._available  from ...test_processing_common import ProcessorTesterMixin   if is_vision_available():     from transformers...

[View in documentation](test_processing_chinese_clip.py_docs.md)

### `TemporaryDirectory`

Occurrences: 2

Context: ...self.get_image_processor()          with tempfile.TemporaryDirectory() as tmpdir:             processor_slow = Chinese...

[View in documentation](test_processing_chinese_clip.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...eCLIPProcessorTest(ProcessorTesterMixin, unittest.TestCase):     processor_class = ChineseCLIPProcessor     ...

[View in documentation](test_processing_chinese_clip.py_docs.md)

### `VOCAB_FILES_NAMES`

Occurrences: 2

Context: ...transformers.models.bert.tokenization_bert import VOCAB_FILES_NAMES from transformers.testing_utils import require_vi...

[View in documentation](test_processing_chinese_clip.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...hen no input is passed         with pytest.raises(ValueError):             processor()      def test_tokenizer...

[View in documentation](test_processing_chinese_clip.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ...(inputs.keys()), {"input_ids", "token_type_ids", "attention_mask", "pixel_values"})          # test if it raises w...

[View in documentation](test_processing_chinese_clip.py_docs.md)

### `batch_decode`

Occurrences: 2

Context: ... 1, 8, 9]]          decoded_processor = processor.batch_decode(predicted_ids)         decoded_tok = tokenizer.ba...

[View in documentation](test_processing_chinese_clip.py_docs.md)

### `cls_token`

Occurrences: 2

Context: ...        tokenizer_add_kwargs = self.get_tokenizer(cls_token="(CLS)", sep_token="(SEP)")             image_pro...

[View in documentation](test_processing_chinese_clip.py_docs.md)

### `crop_size`

Occurrences: 1

Context: ...             "do_center_crop": True,             "crop_size": {"height": 18, "width": 18},             "do_no...

[View in documentation](test_processing_chinese_clip.py_docs.md)

### `decoded_processor`

Occurrences: 2

Context: ..., 5, 8, 1, 0, 8], [3, 4, 3, 1, 1, 8, 9]]          decoded_processor = processor.batch_decode(predicted_ids)         d...

[View in documentation](test_processing_chinese_clip.py_docs.md)

### `decoded_tok`

Occurrences: 2

Context: ...r = processor.batch_decode(predicted_ids)         decoded_tok = tokenizer.batch_decode(predicted_ids)          ...

[View in documentation](test_processing_chinese_clip.py_docs.md)

### `do_center_crop`

Occurrences: 1

Context: ...ize": {"height": 224, "width": 224},             "do_center_crop": True,             "crop_size": {"height": 18, "...

[View in documentation](test_processing_chinese_clip.py_docs.md)

### `do_convert_rgb`

Occurrences: 1

Context: ...0.26862954, 0.26130258, 0.27577711],             "do_convert_rgb": True,         }         tokenizer = cls.get_tok...

[View in documentation](test_processing_chinese_clip.py_docs.md)

### `do_normalize`

Occurrences: 3

Context: ..._size": {"height": 18, "width": 18},             "do_normalize": True,             "image_mean": [0.48145466, 0....

[View in documentation](test_processing_chinese_clip.py_docs.md)

### `do_resize`

Occurrences: 1

Context: ...]))          image_processor_map = {             "do_resize": True,             "size": {"height": 224, "widt...

[View in documentation](test_processing_chinese_clip.py_docs.md)

### `encoded_processor`

Occurrences: 2

Context: ...input_str = "Alexandra，T-shirt的价格是15便士。"          encoded_processor = processor(text=input_str)          encoded_tok ...

[View in documentation](test_processing_chinese_clip.py_docs.md)

### `encoded_tok`

Occurrences: 3

Context: ...ed_processor = processor(text=input_str)          encoded_tok = tokenizer(input_str)          for key in encode...

[View in documentation](test_processing_chinese_clip.py_docs.md)

### `from_pretrained`

Occurrences: 6

Context: ...izer(cls, **kwargs):         return BertTokenizer.from_pretrained(cls.tmpdirname, **kwargs)      @classmethod     d...

[View in documentation](test_processing_chinese_clip.py_docs.md)

### `get_image_processor`

Occurrences: 8

Context: ...s.tmpdirname, **kwargs)      @classmethod     def get_image_processor(cls, **kwargs):         return ChineseCLIPImagePr...

[View in documentation](test_processing_chinese_clip.py_docs.md)

### `get_rust_tokenizer`

Occurrences: 2

Context: ...s.tmpdirname, **kwargs)      @classmethod     def get_rust_tokenizer(cls, **kwargs):         return BertTokenizerFast....

[View in documentation](test_processing_chinese_clip.py_docs.md)

### `get_tokenizer`

Occurrences: 9

Context: ...ert_rgb": True,         }         tokenizer = cls.get_tokenizer()         image_processor = ChineseCLIPImageProce...

[View in documentation](test_processing_chinese_clip.py_docs.md)

### `get_vocab`

Occurrences: 8

Context: ...        self.assertEqual(processor_slow.tokenizer.get_vocab(), tokenizer_slow.get_vocab())         self.asser...

[View in documentation](test_processing_chinese_clip.py_docs.md)

### `ignore_errors`

Occurrences: 1

Context: ...Class(cls):         shutil.rmtree(cls.tmpdirname, ignore_errors=True)      def test_save_load_pretrained_default(...

[View in documentation](test_processing_chinese_clip.py_docs.md)

### `image_input`

Occurrences: 5

Context: ...enizer, image_processor=image_processor)          image_input = self.prepare_image_inputs()          input_feat...

[View in documentation](test_processing_chinese_clip.py_docs.md)

### `image_mean`

Occurrences: 1

Context: ...},             "do_normalize": True,             "image_mean": [0.48145466, 0.4578275, 0.40821073],           ...

[View in documentation](test_processing_chinese_clip.py_docs.md)

### `image_processor`

Occurrences: 30

Context: ...}         tokenizer = cls.get_tokenizer()         image_processor = ChineseCLIPImageProcessor(**image_processor_map...

[View in documentation](test_processing_chinese_clip.py_docs.md)

### `image_processor_add_kwargs`

Occurrences: 2

Context: ...cls_token="(CLS)", sep_token="(SEP)")             image_processor_add_kwargs = self.get_image_processor(do_normalize=False)   ...

[View in documentation](test_processing_chinese_clip.py_docs.md)

### `image_processor_map`

Occurrences: 2

Context: ....join([x + "\n" for x in vocab_tokens]))          image_processor_map = {             "do_resize": True,             "s...

[View in documentation](test_processing_chinese_clip.py_docs.md)

### `image_std`

Occurrences: 1

Context: ...[0.48145466, 0.4578275, 0.40821073],             "image_std": [0.26862954, 0.26130258, 0.27577711],          ...

[View in documentation](test_processing_chinese_clip.py_docs.md)

### `input_feat_extract`

Occurrences: 3

Context: ...mage_input = self.prepare_image_inputs()          input_feat_extract = image_processor(image_input, return_tensors="np...

[View in documentation](test_processing_chinese_clip.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ...        self.assertSetEqual(set(inputs.keys()), {"input_ids", "token_type_ids", "attention_mask", "pixel_valu...

[View in documentation](test_processing_chinese_clip.py_docs.md)

### `input_processor`

Occurrences: 2

Context: ...ocessor(image_input, return_tensors="np")         input_processor = processor(images=image_input, return_tensors="n...

[View in documentation](test_processing_chinese_clip.py_docs.md)

### `input_str`

Occurrences: 5

Context: ...enizer, image_processor=image_processor)          input_str = "Alexandra，T-shirt的价格是15便士。"          encoded_p...

[View in documentation](test_processing_chinese_clip.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...ort require_vision from transformers.utils import is_vision_available  from ...test_processing_common import ProcessorT...

[View in documentation](test_processing_chinese_clip.py_docs.md)

### `pixel_values`

Occurrences: 1

Context: ..."input_ids", "token_type_ids", "attention_mask", "pixel_values"})          # test if it raises when no input is ...

[View in documentation](test_processing_chinese_clip.py_docs.md)

### `predicted_ids`

Occurrences: 3

Context: ...enizer, image_processor=image_processor)          predicted_ids = [[1, 4, 5, 8, 1, 0, 8], [3, 4, 3, 1, 1, 8, 9]] ...

[View in documentation](test_processing_chinese_clip.py_docs.md)

### `prepare_image_inputs`

Occurrences: 2

Context: ...ssor=image_processor)          image_input = self.prepare_image_inputs()          input_feat_extract = image_processor(i...

[View in documentation](test_processing_chinese_clip.py_docs.md)

### `processor_class`

Occurrences: 1

Context: ...est(ProcessorTesterMixin, unittest.TestCase):     processor_class = ChineseCLIPProcessor      @classmethod     def ...

[View in documentation](test_processing_chinese_clip.py_docs.md)

### `processor_fast`

Occurrences: 7

Context: ...ned(self.tmpdirname, use_fast=False)              processor_fast = ChineseCLIPProcessor(tokenizer=tokenizer_fast, ...

[View in documentation](test_processing_chinese_clip.py_docs.md)

### `processor_slow`

Occurrences: 7

Context: ...pfile.TemporaryDirectory() as tmpdir:             processor_slow = ChineseCLIPProcessor(tokenizer=tokenizer_slow, ...

[View in documentation](test_processing_chinese_clip.py_docs.md)

### `pytest`

Occurrences: 2

Context: ...rt shutil import tempfile import unittest  import pytest  from transformers import BertTokenizer, BertToke...

[View in documentation](test_processing_chinese_clip.py_docs.md)

### `require_vision`

Occurrences: 2

Context: ...ILES_NAMES from transformers.testing_utils import require_vision from transformers.utils import is_vision_availabl...

[View in documentation](test_processing_chinese_clip.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ...input_feat_extract = image_processor(image_input, return_tensors="np")         input_processor = processor(images=...

[View in documentation](test_processing_chinese_clip.py_docs.md)

### `save_pretrained`

Occurrences: 4

Context: ...mage_processor=image_processor)         processor.save_pretrained(cls.tmpdirname)      @classmethod     def get_tok...

[View in documentation](test_processing_chinese_clip.py_docs.md)

### `sep_token`

Occurrences: 2

Context: ...dd_kwargs = self.get_tokenizer(cls_token="(CLS)", sep_token="(SEP)")             image_processor_add_kwargs =...

[View in documentation](test_processing_chinese_clip.py_docs.md)

### `setUpClass`

Occurrences: 1

Context: ... = ChineseCLIPProcessor      @classmethod     def setUpClass(cls):         cls.tmpdirname = tempfile.mkdtemp()...

[View in documentation](test_processing_chinese_clip.py_docs.md)

### `shutil`

Occurrences: 2

Context: ... limitations under the License.  import os import shutil import tempfile import unittest  import pytest  f...

[View in documentation](test_processing_chinese_clip.py_docs.md)

### `tearDownClass`

Occurrences: 1

Context: ...s.tmpdirname, **kwargs)      @classmethod     def tearDownClass(cls):         shutil.rmtree(cls.tmpdirname, ignor...

[View in documentation](test_processing_chinese_clip.py_docs.md)

### `tempfile`

Occurrences: 4

Context: ...nder the License.  import os import shutil import tempfile import unittest  import pytest  from transformers...

[View in documentation](test_processing_chinese_clip.py_docs.md)

### `test_image_processor`

Occurrences: 1

Context: ...ge_processor, ChineseCLIPImageProcessor)      def test_image_processor(self):         image_processor = self.get_image_p...

[View in documentation](test_processing_chinese_clip.py_docs.md)

### `test_processing_common`

Occurrences: 1

Context: ...formers.utils import is_vision_available  from ...test_processing_common import ProcessorTesterMixin   if is_vision_availa...

[View in documentation](test_processing_chinese_clip.py_docs.md)

### `test_processor`

Occurrences: 1

Context: ...ncoded_tok[key], encoded_processor[key])      def test_processor(self):         image_processor = self.get_image_p...

[View in documentation](test_processing_chinese_clip.py_docs.md)

### `test_save_load_pretrained_additional_features`

Occurrences: 1

Context: ...ge_processor, ChineseCLIPImageProcessor)      def test_save_load_pretrained_additional_features(self):         with tempfile.TemporaryDirectory()...

[View in documentation](test_processing_chinese_clip.py_docs.md)

### `test_save_load_pretrained_default`

Occurrences: 1

Context: ...tree(cls.tmpdirname, ignore_errors=True)      def test_save_load_pretrained_default(self):         tokenizer_slow = self.get_tokenize...

[View in documentation](test_processing_chinese_clip.py_docs.md)

### `test_tokenizer`

Occurrences: 1

Context: ... input_processor[key].sum(), delta=1e-2)      def test_tokenizer(self):         image_processor = self.get_image_p...

[View in documentation](test_processing_chinese_clip.py_docs.md)

### `test_tokenizer_decode`

Occurrences: 1

Context: ...ses(ValueError):             processor()      def test_tokenizer_decode(self):         image_processor = self.get_image_p...

[View in documentation](test_processing_chinese_clip.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...n_bert import VOCAB_FILES_NAMES from transformers.testing_utils import require_vision from transformers.utils imp...

[View in documentation](test_processing_chinese_clip.py_docs.md)

### `to_json_string`

Occurrences: 6

Context: ...  self.assertEqual(processor_slow.image_processor.to_json_string(), image_processor.to_json_string())         self...

[View in documentation](test_processing_chinese_clip.py_docs.md)

### `token_type_ids`

Occurrences: 1

Context: ...assertSetEqual(set(inputs.keys()), {"input_ids", "token_type_ids", "attention_mask", "pixel_values"})          # t...

[View in documentation](test_processing_chinese_clip.py_docs.md)

### `tokenization_bert`

Occurrences: 1

Context: ..., BertTokenizerFast from transformers.models.bert.tokenization_bert import VOCAB_FILES_NAMES from transformers.testin...

[View in documentation](test_processing_chinese_clip.py_docs.md)

### `tokenizer_add_kwargs`

Occurrences: 2

Context: ...   processor.save_pretrained(tmpdir)              tokenizer_add_kwargs = self.get_tokenizer(cls_token="(CLS)", sep_token...

[View in documentation](test_processing_chinese_clip.py_docs.md)

### `tokenizer_fast`

Occurrences: 4

Context: ...    tokenizer_slow = self.get_tokenizer()         tokenizer_fast = self.get_rust_tokenizer()         image_process...

[View in documentation](test_processing_chinese_clip.py_docs.md)

### `tokenizer_slow`

Occurrences: 4

Context: ... test_save_load_pretrained_default(self):         tokenizer_slow = self.get_tokenizer()         tokenizer_fast = s...

[View in documentation](test_processing_chinese_clip.py_docs.md)

### `transformers`

Occurrences: 5

Context: ...ort tempfile import unittest  import pytest  from transformers import BertTokenizer, BertTokenizerFast from tran...

[View in documentation](test_processing_chinese_clip.py_docs.md)

### `transformers.models.bert.tokenization_bert`

Occurrences: 1

Context: ...mers import BertTokenizer, BertTokenizerFast from transformers.models.bert.tokenization_bert import VOCAB_FILES_NAMES from transformers.testin...

[View in documentation](test_processing_chinese_clip.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...t.tokenization_bert import VOCAB_FILES_NAMES from transformers.testing_utils import require_vision from transformers.utils imp...

[View in documentation](test_processing_chinese_clip.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...sformers.testing_utils import require_vision from transformers.utils import is_vision_available  from ...test_processi...

[View in documentation](test_processing_chinese_clip.py_docs.md)

### `unittest`

Occurrences: 2

Context: ....  import os import shutil import tempfile import unittest  import pytest  from transformers import BertToke...

[View in documentation](test_processing_chinese_clip.py_docs.md)

### `use_fast`

Occurrences: 1

Context: ...eseCLIPProcessor.from_pretrained(self.tmpdirname, use_fast=False)              processor_fast = ChineseCLIPP...

[View in documentation](test_processing_chinese_clip.py_docs.md)

### `vocab_file`

Occurrences: 3

Context: ...  "t",             "shirt",         ]         cls.vocab_file = os.path.join(cls.tmpdirname, VOCAB_FILES_NAMES[...

[View in documentation](test_processing_chinese_clip.py_docs.md)

### `vocab_tokens`

Occurrences: 2

Context: ...     cls.tmpdirname = tempfile.mkdtemp()          vocab_tokens = [             "[UNK]",             "[CLS]",    ...

[View in documentation](test_processing_chinese_clip.py_docs.md)

### `vocab_writer`

Occurrences: 2

Context: ...th open(cls.vocab_file, "w", encoding="utf-8") as vocab_writer:             vocab_writer.write("".join([x + "\n"...

[View in documentation](test_processing_chinese_clip.py_docs.md)

