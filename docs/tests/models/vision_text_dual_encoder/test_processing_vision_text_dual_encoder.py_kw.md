# Keywords: test_processing_vision_text_dual_encoder.py

**File**: `tests/models/vision_text_dual_encoder/test_processing_vision_text_dual_encoder.py`
**Keywords extracted**: 71

---

## Keyword Index

### `BertTokenizer`

Occurrences: 4

Context: ....bert.tokenization_bert import VOCAB_FILES_NAMES, BertTokenizer from transformers.testing_utils import require_to...

[View in documentation](test_processing_vision_text_dual_encoder.py_docs.md)

### `BertTokenizerFast`

Occurrences: 3

Context: ...empfile import unittest  from transformers import BertTokenizerFast from transformers.models.bert.tokenization_bert i...

[View in documentation](test_processing_vision_text_dual_encoder.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2021 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_processing_vision_text_dual_encoder.py_docs.md)

### `ProcessorTesterMixin`

Occurrences: 2

Context: ..._available  from ...test_processing_common import ProcessorTesterMixin   if is_vision_available():     from transformers...

[View in documentation](test_processing_vision_text_dual_encoder.py_docs.md)

### `TemporaryDirectory`

Occurrences: 2

Context: ..._processor=image_processor)         with tempfile.TemporaryDirectory() as tmpdir:             processor.save_pretraine...

[View in documentation](test_processing_vision_text_dual_encoder.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...coderProcessorTest(ProcessorTesterMixin, unittest.TestCase):     processor_class = VisionTextDualEncoderProc...

[View in documentation](test_processing_vision_text_dual_encoder.py_docs.md)

### `VOCAB_FILES_NAMES`

Occurrences: 2

Context: ...transformers.models.bert.tokenization_bert import VOCAB_FILES_NAMES, BertTokenizer from transformers.testing_utils im...

[View in documentation](test_processing_vision_text_dual_encoder.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...no input is passed         with self.assertRaises(ValueError):             processor()      def test_tokenizer...

[View in documentation](test_processing_vision_text_dual_encoder.py_docs.md)

### `VisionTextDualEncoderProcessor`

Occurrences: 11

Context: ..._vision_available():     from transformers import VisionTextDualEncoderProcessor, ViTImageProcessor, ViTImageProcessorFast   @requ...

[View in documentation](test_processing_vision_text_dual_encoder.py_docs.md)

### `VisionTextDualEncoderProcessorTest`

Occurrences: 1

Context: ...rFast   @require_tokenizers @require_vision class VisionTextDualEncoderProcessorTest(ProcessorTesterMixin, unittest.TestCase):     pro...

[View in documentation](test_processing_vision_text_dual_encoder.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ... ["pixel_values", "input_ids", "token_type_ids", "attention_mask"])          # test if it raises when no input is ...

[View in documentation](test_processing_vision_text_dual_encoder.py_docs.md)

### `batch_decode`

Occurrences: 2

Context: ... 1, 8, 9]]          decoded_processor = processor.batch_decode(predicted_ids)         decoded_tok = tokenizer.ba...

[View in documentation](test_processing_vision_text_dual_encoder.py_docs.md)

### `bos_token`

Occurrences: 2

Context: ...        tokenizer_add_kwargs = self.get_tokenizer(bos_token="(BOS)", eos_token="(EOS)")             image_pro...

[View in documentation](test_processing_vision_text_dual_encoder.py_docs.md)

### `decoded_processor`

Occurrences: 2

Context: ..., 5, 8, 1, 0, 8], [3, 4, 3, 1, 1, 8, 9]]          decoded_processor = processor.batch_decode(predicted_ids)         d...

[View in documentation](test_processing_vision_text_dual_encoder.py_docs.md)

### `decoded_tok`

Occurrences: 2

Context: ...r = processor.batch_decode(predicted_ids)         decoded_tok = tokenizer.batch_decode(predicted_ids)          ...

[View in documentation](test_processing_vision_text_dual_encoder.py_docs.md)

### `do_normalize`

Occurrences: 3

Context: ..."size": {"height": 18, "width": 18},             "do_normalize": True,             "image_mean": [0.5, 0.5, 0.5]...

[View in documentation](test_processing_vision_text_dual_encoder.py_docs.md)

### `do_resize`

Occurrences: 1

Context: ...]))          image_processor_map = {             "do_resize": True,             "size": {"height": 18, "width...

[View in documentation](test_processing_vision_text_dual_encoder.py_docs.md)

### `encoded_processor`

Occurrences: 2

Context: ...ssor)          input_str = "lower newer"          encoded_processor = processor(text=input_str)          encoded_tok ...

[View in documentation](test_processing_vision_text_dual_encoder.py_docs.md)

### `encoded_tok`

Occurrences: 3

Context: ...ed_processor = processor(text=input_str)          encoded_tok = tokenizer(input_str)          for key in encode...

[View in documentation](test_processing_vision_text_dual_encoder.py_docs.md)

### `eos_token`

Occurrences: 2

Context: ...dd_kwargs = self.get_tokenizer(bos_token="(BOS)", eos_token="(EOS)")             image_processor_add_kwargs =...

[View in documentation](test_processing_vision_text_dual_encoder.py_docs.md)

### `from_pretrained`

Occurrences: 5

Context: ...izer(cls, **kwargs):         return BertTokenizer.from_pretrained(cls.tmpdirname, **kwargs)      @classmethod     d...

[View in documentation](test_processing_vision_text_dual_encoder.py_docs.md)

### `get_image_processor`

Occurrences: 8

Context: ...s.tmpdirname, **kwargs)      @classmethod     def get_image_processor(cls, **kwargs):         if is_torchvision_availab...

[View in documentation](test_processing_vision_text_dual_encoder.py_docs.md)

### `get_tokenizer`

Occurrences: 9

Context: ...or(**image_processor_map)         tokenizer = cls.get_tokenizer()         processor = VisionTextDualEncoderProces...

[View in documentation](test_processing_vision_text_dual_encoder.py_docs.md)

### `get_vocab`

Occurrences: 4

Context: ...ir)          self.assertEqual(processor.tokenizer.get_vocab(), tokenizer.get_vocab())         self.assertIsIn...

[View in documentation](test_processing_vision_text_dual_encoder.py_docs.md)

### `ignore_errors`

Occurrences: 1

Context: ...Class(cls):         shutil.rmtree(cls.tmpdirname, ignore_errors=True)      def test_save_load_pretrained_default(...

[View in documentation](test_processing_vision_text_dual_encoder.py_docs.md)

### `image_input`

Occurrences: 5

Context: ...enizer, image_processor=image_processor)          image_input = self.prepare_image_inputs()          input_feat...

[View in documentation](test_processing_vision_text_dual_encoder.py_docs.md)

### `image_mean`

Occurrences: 1

Context: ...},             "do_normalize": True,             "image_mean": [0.5, 0.5, 0.5],             "image_std": [0.5,...

[View in documentation](test_processing_vision_text_dual_encoder.py_docs.md)

### `image_processor`

Occurrences: 25

Context: ...  "image_std": [0.5, 0.5, 0.5],         }         image_processor = ViTImageProcessor(**image_processor_map)       ...

[View in documentation](test_processing_vision_text_dual_encoder.py_docs.md)

### `image_processor_add_kwargs`

Occurrences: 2

Context: ...bos_token="(BOS)", eos_token="(EOS)")             image_processor_add_kwargs = self.get_image_processor(do_normalize=False, pa...

[View in documentation](test_processing_vision_text_dual_encoder.py_docs.md)

### `image_processor_map`

Occurrences: 2

Context: ....join([x + "\n" for x in vocab_tokens]))          image_processor_map = {             "do_resize": True,             "s...

[View in documentation](test_processing_vision_text_dual_encoder.py_docs.md)

### `image_std`

Occurrences: 1

Context: ...      "image_mean": [0.5, 0.5, 0.5],             "image_std": [0.5, 0.5, 0.5],         }         image_proces...

[View in documentation](test_processing_vision_text_dual_encoder.py_docs.md)

### `input_feat_extract`

Occurrences: 3

Context: ...mage_input = self.prepare_image_inputs()          input_feat_extract = image_processor(image_input, return_tensors="pt...

[View in documentation](test_processing_vision_text_dual_encoder.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ...tListEqual(list(inputs.keys()), ["pixel_values", "input_ids", "token_type_ids", "attention_mask"])          #...

[View in documentation](test_processing_vision_text_dual_encoder.py_docs.md)

### `input_processor`

Occurrences: 2

Context: ...ocessor(image_input, return_tensors="pt")         input_processor = processor(images=image_input, return_tensors="p...

[View in documentation](test_processing_vision_text_dual_encoder.py_docs.md)

### `input_str`

Occurrences: 5

Context: ...enizer, image_processor=image_processor)          input_str = "lower newer"          encoded_processor = proc...

[View in documentation](test_processing_vision_text_dual_encoder.py_docs.md)

### `is_torchvision_available`

Occurrences: 2

Context: ...rs, require_vision from transformers.utils import is_torchvision_available, is_vision_available  from ...test_processing_com...

[View in documentation](test_processing_vision_text_dual_encoder.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...ansformers.utils import is_torchvision_available, is_vision_available  from ...test_processing_common import ProcessorT...

[View in documentation](test_processing_vision_text_dual_encoder.py_docs.md)

### `padding_value`

Occurrences: 2

Context: ...gs = self.get_image_processor(do_normalize=False, padding_value=1.0)              processor = VisionTextDualEncod...

[View in documentation](test_processing_vision_text_dual_encoder.py_docs.md)

### `pixel_values`

Occurrences: 1

Context: ...      self.assertListEqual(list(inputs.keys()), ["pixel_values", "input_ids", "token_type_ids", "attention_mask"...

[View in documentation](test_processing_vision_text_dual_encoder.py_docs.md)

### `predicted_ids`

Occurrences: 3

Context: ...enizer, image_processor=image_processor)          predicted_ids = [[1, 4, 5, 8, 1, 0, 8], [3, 4, 3, 1, 1, 8, 9]] ...

[View in documentation](test_processing_vision_text_dual_encoder.py_docs.md)

### `prepare_image_inputs`

Occurrences: 2

Context: ...ssor=image_processor)          image_input = self.prepare_image_inputs()          input_feat_extract = image_processor(i...

[View in documentation](test_processing_vision_text_dual_encoder.py_docs.md)

### `processor_class`

Occurrences: 1

Context: ...est(ProcessorTesterMixin, unittest.TestCase):     processor_class = VisionTextDualEncoderProcessor      @classmetho...

[View in documentation](test_processing_vision_text_dual_encoder.py_docs.md)

### `require_tokenizers`

Occurrences: 2

Context: ...tTokenizer from transformers.testing_utils import require_tokenizers, require_vision from transformers.utils import is...

[View in documentation](test_processing_vision_text_dual_encoder.py_docs.md)

### `require_vision`

Occurrences: 2

Context: ...sformers.testing_utils import require_tokenizers, require_vision from transformers.utils import is_torchvision_ava...

[View in documentation](test_processing_vision_text_dual_encoder.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ...input_feat_extract = image_processor(image_input, return_tensors="pt")         input_processor = processor(images=...

[View in documentation](test_processing_vision_text_dual_encoder.py_docs.md)

### `save_pretrained`

Occurrences: 3

Context: ...mage_processor=image_processor)         processor.save_pretrained(cls.tmpdirname)      @classmethod     def get_tok...

[View in documentation](test_processing_vision_text_dual_encoder.py_docs.md)

### `setUpClass`

Occurrences: 1

Context: ...extDualEncoderProcessor      @classmethod     def setUpClass(cls):         cls.tmpdirname = tempfile.mkdtemp()...

[View in documentation](test_processing_vision_text_dual_encoder.py_docs.md)

### `shutil`

Occurrences: 2

Context: ... limitations under the License.  import os import shutil import tempfile import unittest  from transformer...

[View in documentation](test_processing_vision_text_dual_encoder.py_docs.md)

### `tearDownClass`

Occurrences: 1

Context: ...s.tmpdirname, **kwargs)      @classmethod     def tearDownClass(cls):         shutil.rmtree(cls.tmpdirname, ignor...

[View in documentation](test_processing_vision_text_dual_encoder.py_docs.md)

### `tempfile`

Occurrences: 4

Context: ...nder the License.  import os import shutil import tempfile import unittest  from transformers import BertTok...

[View in documentation](test_processing_vision_text_dual_encoder.py_docs.md)

### `test_image_processor`

Occurrences: 1

Context: ...TImageProcessor, ViTImageProcessorFast))      def test_image_processor(self):         image_processor = self.get_image_p...

[View in documentation](test_processing_vision_text_dual_encoder.py_docs.md)

### `test_processing_common`

Occurrences: 1

Context: ...rchvision_available, is_vision_available  from ...test_processing_common import ProcessorTesterMixin   if is_vision_availa...

[View in documentation](test_processing_vision_text_dual_encoder.py_docs.md)

### `test_processor`

Occurrences: 1

Context: ...ncoded_tok[key], encoded_processor[key])      def test_processor(self):         image_processor = self.get_image_p...

[View in documentation](test_processing_vision_text_dual_encoder.py_docs.md)

### `test_save_load_pretrained_additional_features`

Occurrences: 1

Context: ...TImageProcessor, ViTImageProcessorFast))      def test_save_load_pretrained_additional_features(self):         with tempfile.TemporaryDirectory()...

[View in documentation](test_processing_vision_text_dual_encoder.py_docs.md)

### `test_save_load_pretrained_default`

Occurrences: 1

Context: ...tree(cls.tmpdirname, ignore_errors=True)      def test_save_load_pretrained_default(self):         tokenizer = self.get_tokenizer()  ...

[View in documentation](test_processing_vision_text_dual_encoder.py_docs.md)

### `test_tokenizer`

Occurrences: 1

Context: ... input_processor[key].sum(), delta=1e-2)      def test_tokenizer(self):         image_processor = self.get_image_p...

[View in documentation](test_processing_vision_text_dual_encoder.py_docs.md)

### `test_tokenizer_decode`

Occurrences: 1

Context: ...ses(ValueError):             processor()      def test_tokenizer_decode(self):         image_processor = self.get_image_p...

[View in documentation](test_processing_vision_text_dual_encoder.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...OCAB_FILES_NAMES, BertTokenizer from transformers.testing_utils import require_tokenizers, require_vision from tr...

[View in documentation](test_processing_vision_text_dual_encoder.py_docs.md)

### `to_json_string`

Occurrences: 4

Context: ...       self.assertEqual(processor.image_processor.to_json_string(), image_processor.to_json_string())         self...

[View in documentation](test_processing_vision_text_dual_encoder.py_docs.md)

### `token_type_ids`

Occurrences: 1

Context: ...st(inputs.keys()), ["pixel_values", "input_ids", "token_type_ids", "attention_mask"])          # test if it raises...

[View in documentation](test_processing_vision_text_dual_encoder.py_docs.md)

### `tokenization_bert`

Occurrences: 1

Context: ...t BertTokenizerFast from transformers.models.bert.tokenization_bert import VOCAB_FILES_NAMES, BertTokenizer from tran...

[View in documentation](test_processing_vision_text_dual_encoder.py_docs.md)

### `tokenizer_add_kwargs`

Occurrences: 2

Context: ...   processor.save_pretrained(tmpdir)              tokenizer_add_kwargs = self.get_tokenizer(bos_token="(BOS)", eos_token...

[View in documentation](test_processing_vision_text_dual_encoder.py_docs.md)

### `transformers`

Occurrences: 5

Context: ...port shutil import tempfile import unittest  from transformers import BertTokenizerFast from transformers.models...

[View in documentation](test_processing_vision_text_dual_encoder.py_docs.md)

### `transformers.models.bert.tokenization_bert`

Occurrences: 1

Context: ...  from transformers import BertTokenizerFast from transformers.models.bert.tokenization_bert import VOCAB_FILES_NAMES, BertTokenizer from tran...

[View in documentation](test_processing_vision_text_dual_encoder.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...bert import VOCAB_FILES_NAMES, BertTokenizer from transformers.testing_utils import require_tokenizers, require_vision from tr...

[View in documentation](test_processing_vision_text_dual_encoder.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...ls import require_tokenizers, require_vision from transformers.utils import is_torchvision_available, is_vision_availa...

[View in documentation](test_processing_vision_text_dual_encoder.py_docs.md)

### `unittest`

Occurrences: 2

Context: ....  import os import shutil import tempfile import unittest  from transformers import BertTokenizerFast from ...

[View in documentation](test_processing_vision_text_dual_encoder.py_docs.md)

### `vocab_file`

Occurrences: 3

Context: ...", ",", "low", "lowest"]  # fmt: skip         cls.vocab_file = os.path.join(cls.tmpdirname, VOCAB_FILES_NAMES[...

[View in documentation](test_processing_vision_text_dual_encoder.py_docs.md)

### `vocab_tokens`

Occurrences: 2

Context: ...     cls.tmpdirname = tempfile.mkdtemp()          vocab_tokens = ["[UNK]", "[CLS]", "[SEP]", "[PAD]", "[MASK]", ...

[View in documentation](test_processing_vision_text_dual_encoder.py_docs.md)

### `vocab_writer`

Occurrences: 2

Context: ...th open(cls.vocab_file, "w", encoding="utf-8") as vocab_writer:             vocab_writer.write("".join([x + "\n"...

[View in documentation](test_processing_vision_text_dual_encoder.py_docs.md)

