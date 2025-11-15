# Keywords: test_processing_align.py

**File**: `tests/models/align/test_processing_align.py`
**Keywords extracted**: 76

---

## Keyword Index

### `AlignProcessor`

Occurrences: 13

Context: ..._vision_available():     from transformers import AlignProcessor, EfficientNetImageProcessor   @require_vision cla...

[View in documentation](test_processing_align.py_docs.md)

### `AlignProcessorTest`

Occurrences: 1

Context: ...fficientNetImageProcessor   @require_vision class AlignProcessorTest(ProcessorTesterMixin, unittest.TestCase):     pro...

[View in documentation](test_processing_align.py_docs.md)

### `BertTokenizer`

Occurrences: 4

Context: ...unittest  import pytest  from transformers import BertTokenizer, BertTokenizerFast from transformers.models.bert....

[View in documentation](test_processing_align.py_docs.md)

### `BertTokenizerFast`

Occurrences: 4

Context: ...t pytest  from transformers import BertTokenizer, BertTokenizerFast from transformers.models.bert.tokenization_bert i...

[View in documentation](test_processing_align.py_docs.md)

### `EfficientNetImageProcessor`

Occurrences: 7

Context: ...e():     from transformers import AlignProcessor, EfficientNetImageProcessor   @require_vision class AlignProcessorTest(Proces...

[View in documentation](test_processing_align.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2023 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_processing_align.py_docs.md)

### `ProcessorTesterMixin`

Occurrences: 2

Context: ..._available  from ...test_processing_common import ProcessorTesterMixin   if is_vision_available():     from transformers...

[View in documentation](test_processing_align.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...AlignProcessorTest(ProcessorTesterMixin, unittest.TestCase):     processor_class = AlignProcessor      def s...

[View in documentation](test_processing_align.py_docs.md)

### `VOCAB_FILES_NAMES`

Occurrences: 2

Context: ...transformers.models.bert.tokenization_bert import VOCAB_FILES_NAMES from transformers.testing_utils import require_vi...

[View in documentation](test_processing_align.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...hen no input is passed         with pytest.raises(ValueError):             processor()      def test_tokenizer...

[View in documentation](test_processing_align.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ...(inputs.keys()), {"input_ids", "token_type_ids", "attention_mask", "pixel_values"})          # test if it raises w...

[View in documentation](test_processing_align.py_docs.md)

### `batch_decode`

Occurrences: 2

Context: ... 1, 8, 9]]          decoded_processor = processor.batch_decode(predicted_ids)         decoded_tok = tokenizer.ba...

[View in documentation](test_processing_align.py_docs.md)

### `bos_token`

Occurrences: 2

Context: ...        tokenizer_add_kwargs = self.get_tokenizer(bos_token="(BOS)", eos_token="(EOS)")         image_process...

[View in documentation](test_processing_align.py_docs.md)

### `decoded_processor`

Occurrences: 2

Context: ..., 5, 8, 1, 0, 8], [3, 4, 3, 1, 1, 8, 9]]          decoded_processor = processor.batch_decode(predicted_ids)         d...

[View in documentation](test_processing_align.py_docs.md)

### `decoded_tok`

Occurrences: 2

Context: ...r = processor.batch_decode(predicted_ids)         decoded_tok = tokenizer.batch_decode(predicted_ids)          ...

[View in documentation](test_processing_align.py_docs.md)

### `do_normalize`

Occurrences: 3

Context: ...size": True,             "size": 20,             "do_normalize": True,             "image_mean": [0.48145466, 0....

[View in documentation](test_processing_align.py_docs.md)

### `do_resize`

Occurrences: 1

Context: ...]))          image_processor_map = {             "do_resize": True,             "size": 20,             "do_n...

[View in documentation](test_processing_align.py_docs.md)

### `encoded_processor`

Occurrences: 2

Context: ...ssor)          input_str = "lower newer"          encoded_processor = processor(text=input_str)          encoded_tok ...

[View in documentation](test_processing_align.py_docs.md)

### `encoded_tok`

Occurrences: 3

Context: ...ed_processor = processor(text=input_str)          encoded_tok = tokenizer(input_str, padding="max_length", max_...

[View in documentation](test_processing_align.py_docs.md)

### `eos_token`

Occurrences: 2

Context: ...dd_kwargs = self.get_tokenizer(bos_token="(BOS)", eos_token="(EOS)")         image_processor_add_kwargs = sel...

[View in documentation](test_processing_align.py_docs.md)

### `from_pretrained`

Occurrences: 8

Context: ...     image_processor = EfficientNetImageProcessor.from_pretrained(self.tmpdirname)         image_processor.save_pre...

[View in documentation](test_processing_align.py_docs.md)

### `get_image_processor`

Occurrences: 8

Context: ...om_pretrained(self.tmpdirname, **kwargs)      def get_image_processor(self, **kwargs):         return EfficientNetImage...

[View in documentation](test_processing_align.py_docs.md)

### `get_rust_tokenizer`

Occurrences: 2

Context: ...om_pretrained(self.tmpdirname, **kwargs)      def get_rust_tokenizer(self, **kwargs):         return BertTokenizerFast...

[View in documentation](test_processing_align.py_docs.md)

### `get_tokenizer`

Occurrences: 9

Context: ...        processor = AlignProcessor(tokenizer=self.get_tokenizer(), image_processor=image_processor)         proce...

[View in documentation](test_processing_align.py_docs.md)

### `get_vocab`

Occurrences: 8

Context: ...        self.assertEqual(processor_slow.tokenizer.get_vocab(), tokenizer_slow.get_vocab())         self.asser...

[View in documentation](test_processing_align.py_docs.md)

### `image_input`

Occurrences: 5

Context: ...enizer, image_processor=image_processor)          image_input = self.prepare_image_inputs()          input_imag...

[View in documentation](test_processing_align.py_docs.md)

### `image_mean`

Occurrences: 1

Context: ...0,             "do_normalize": True,             "image_mean": [0.48145466, 0.4578275, 0.40821073],           ...

[View in documentation](test_processing_align.py_docs.md)

### `image_processor`

Occurrences: 32

Context: ...62954, 0.26130258, 0.27577711],         }         image_processor = EfficientNetImageProcessor(**image_processor_ma...

[View in documentation](test_processing_align.py_docs.md)

### `image_processor_add_kwargs`

Occurrences: 2

Context: ...zer(bos_token="(BOS)", eos_token="(EOS)")         image_processor_add_kwargs = self.get_image_processor(do_normalize=False, pa...

[View in documentation](test_processing_align.py_docs.md)

### `image_processor_map`

Occurrences: 2

Context: ....join([x + "\n" for x in vocab_tokens]))          image_processor_map = {             "do_resize": True,             "s...

[View in documentation](test_processing_align.py_docs.md)

### `image_std`

Occurrences: 1

Context: ...[0.48145466, 0.4578275, 0.40821073],             "image_std": [0.26862954, 0.26130258, 0.27577711],         }...

[View in documentation](test_processing_align.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ...        self.assertSetEqual(set(inputs.keys()), {"input_ids", "token_type_ids", "attention_mask", "pixel_valu...

[View in documentation](test_processing_align.py_docs.md)

### `input_image_proc`

Occurrences: 3

Context: ...mage_input = self.prepare_image_inputs()          input_image_proc = image_processor(image_input, return_tensors="np...

[View in documentation](test_processing_align.py_docs.md)

### `input_processor`

Occurrences: 2

Context: ...ocessor(image_input, return_tensors="np")         input_processor = processor(images=image_input, return_tensors="n...

[View in documentation](test_processing_align.py_docs.md)

### `input_str`

Occurrences: 5

Context: ...enizer, image_processor=image_processor)          input_str = "lower newer"          encoded_processor = proc...

[View in documentation](test_processing_align.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...ort require_vision from transformers.utils import is_vision_available  from ...test_processing_common import ProcessorT...

[View in documentation](test_processing_align.py_docs.md)

### `max_length`

Occurrences: 2

Context: ...      encoded_tok = tokenizer(input_str, padding="max_length", max_length=64)         for key in encoded_tok: ...

[View in documentation](test_processing_align.py_docs.md)

### `padding_value`

Occurrences: 2

Context: ...gs = self.get_image_processor(do_normalize=False, padding_value=1.0)          processor = AlignProcessor.from_pre...

[View in documentation](test_processing_align.py_docs.md)

### `pixel_values`

Occurrences: 1

Context: ..."input_ids", "token_type_ids", "attention_mask", "pixel_values"})          # test if it raises when no input is ...

[View in documentation](test_processing_align.py_docs.md)

### `predicted_ids`

Occurrences: 3

Context: ...enizer, image_processor=image_processor)          predicted_ids = [[1, 4, 5, 8, 1, 0, 8], [3, 4, 3, 1, 1, 8, 9]] ...

[View in documentation](test_processing_align.py_docs.md)

### `prepare_image_inputs`

Occurrences: 2

Context: ...ssor=image_processor)          image_input = self.prepare_image_inputs()          input_image_proc = image_processor(ima...

[View in documentation](test_processing_align.py_docs.md)

### `processor_class`

Occurrences: 1

Context: ...est(ProcessorTesterMixin, unittest.TestCase):     processor_class = AlignProcessor      def setUp(self):         se...

[View in documentation](test_processing_align.py_docs.md)

### `processor_fast`

Occurrences: 7

Context: ...trained(self.tmpdirname, use_fast=False)          processor_fast = AlignProcessor(tokenizer=tokenizer_fast, image_...

[View in documentation](test_processing_align.py_docs.md)

### `processor_slow`

Occurrences: 7

Context: ...e_processor = self.get_image_processor()          processor_slow = AlignProcessor(tokenizer=tokenizer_slow, image_...

[View in documentation](test_processing_align.py_docs.md)

### `pytest`

Occurrences: 2

Context: ...rt shutil import tempfile import unittest  import pytest  from transformers import BertTokenizer, BertToke...

[View in documentation](test_processing_align.py_docs.md)

### `require_vision`

Occurrences: 2

Context: ...ILES_NAMES from transformers.testing_utils import require_vision from transformers.utils import is_vision_availabl...

[View in documentation](test_processing_align.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ...  input_image_proc = image_processor(image_input, return_tensors="np")         input_processor = processor(images=...

[View in documentation](test_processing_align.py_docs.md)

### `save_pretrained`

Occurrences: 6

Context: ...mage_processor=image_processor)         processor.save_pretrained(self.tmpdirname)          image_processor = Effic...

[View in documentation](test_processing_align.py_docs.md)

### `setUp`

Occurrences: 1

Context: ...e):     processor_class = AlignProcessor      def setUp(self):         self.tmpdirname = tempfile.mkdtemp...

[View in documentation](test_processing_align.py_docs.md)

### `shutil`

Occurrences: 2

Context: ... limitations under the License.  import os import shutil import tempfile import unittest  import pytest  f...

[View in documentation](test_processing_align.py_docs.md)

### `tearDown`

Occurrences: 1

Context: ...om_pretrained(self.tmpdirname, **kwargs)      def tearDown(self):         shutil.rmtree(self.tmpdirname)    ...

[View in documentation](test_processing_align.py_docs.md)

### `tempfile`

Occurrences: 2

Context: ...nder the License.  import os import shutil import tempfile import unittest  import pytest  from transformers...

[View in documentation](test_processing_align.py_docs.md)

### `test_image_processor`

Occurrences: 1

Context: ...e_processor, EfficientNetImageProcessor)      def test_image_processor(self):         image_processor = self.get_image_p...

[View in documentation](test_processing_align.py_docs.md)

### `test_processing_common`

Occurrences: 1

Context: ...formers.utils import is_vision_available  from ...test_processing_common import ProcessorTesterMixin   if is_vision_availa...

[View in documentation](test_processing_align.py_docs.md)

### `test_processor`

Occurrences: 1

Context: ...ncoded_tok[key], encoded_processor[key])      def test_processor(self):         image_processor = self.get_image_p...

[View in documentation](test_processing_align.py_docs.md)

### `test_save_load_pretrained_additional_features`

Occurrences: 1

Context: ...e_processor, EfficientNetImageProcessor)      def test_save_load_pretrained_additional_features(self):         processor = AlignProcessor(tokeniz...

[View in documentation](test_processing_align.py_docs.md)

### `test_save_load_pretrained_default`

Occurrences: 1

Context: ...:         shutil.rmtree(self.tmpdirname)      def test_save_load_pretrained_default(self):         tokenizer_slow = self.get_tokenize...

[View in documentation](test_processing_align.py_docs.md)

### `test_tokenizer`

Occurrences: 1

Context: ... input_processor[key].sum(), delta=1e-2)      def test_tokenizer(self):         image_processor = self.get_image_p...

[View in documentation](test_processing_align.py_docs.md)

### `test_tokenizer_decode`

Occurrences: 1

Context: ...ses(ValueError):             processor()      def test_tokenizer_decode(self):         image_processor = self.get_image_p...

[View in documentation](test_processing_align.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...n_bert import VOCAB_FILES_NAMES from transformers.testing_utils import require_vision from transformers.utils imp...

[View in documentation](test_processing_align.py_docs.md)

### `to_json_string`

Occurrences: 6

Context: ...  self.assertEqual(processor_slow.image_processor.to_json_string(), image_processor.to_json_string())         self...

[View in documentation](test_processing_align.py_docs.md)

### `token_type_ids`

Occurrences: 1

Context: ...assertSetEqual(set(inputs.keys()), {"input_ids", "token_type_ids", "attention_mask", "pixel_values"})          # t...

[View in documentation](test_processing_align.py_docs.md)

### `tokenization_bert`

Occurrences: 1

Context: ..., BertTokenizerFast from transformers.models.bert.tokenization_bert import VOCAB_FILES_NAMES from transformers.testin...

[View in documentation](test_processing_align.py_docs.md)

### `tokenizer_add_kwargs`

Occurrences: 2

Context: ...ocessor.save_pretrained(self.tmpdirname)          tokenizer_add_kwargs = self.get_tokenizer(bos_token="(BOS)", eos_token...

[View in documentation](test_processing_align.py_docs.md)

### `tokenizer_fast`

Occurrences: 4

Context: ...    tokenizer_slow = self.get_tokenizer()         tokenizer_fast = self.get_rust_tokenizer()         image_process...

[View in documentation](test_processing_align.py_docs.md)

### `tokenizer_slow`

Occurrences: 4

Context: ... test_save_load_pretrained_default(self):         tokenizer_slow = self.get_tokenizer()         tokenizer_fast = s...

[View in documentation](test_processing_align.py_docs.md)

### `transformers`

Occurrences: 5

Context: ...ort tempfile import unittest  import pytest  from transformers import BertTokenizer, BertTokenizerFast from tran...

[View in documentation](test_processing_align.py_docs.md)

### `transformers.models.bert.tokenization_bert`

Occurrences: 1

Context: ...mers import BertTokenizer, BertTokenizerFast from transformers.models.bert.tokenization_bert import VOCAB_FILES_NAMES from transformers.testin...

[View in documentation](test_processing_align.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...t.tokenization_bert import VOCAB_FILES_NAMES from transformers.testing_utils import require_vision from transformers.utils imp...

[View in documentation](test_processing_align.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...sformers.testing_utils import require_vision from transformers.utils import is_vision_available  from ...test_processi...

[View in documentation](test_processing_align.py_docs.md)

### `unittest`

Occurrences: 2

Context: ....  import os import shutil import tempfile import unittest  import pytest  from transformers import BertToke...

[View in documentation](test_processing_align.py_docs.md)

### `use_fast`

Occurrences: 1

Context: ...= AlignProcessor.from_pretrained(self.tmpdirname, use_fast=False)          processor_fast = AlignProcessor(t...

[View in documentation](test_processing_align.py_docs.md)

### `vocab_file`

Occurrences: 3

Context: ...ow",             "lowest",         ]         self.vocab_file = os.path.join(self.tmpdirname, VOCAB_FILES_NAMES...

[View in documentation](test_processing_align.py_docs.md)

### `vocab_tokens`

Occurrences: 2

Context: ...    self.tmpdirname = tempfile.mkdtemp()          vocab_tokens = [             "[UNK]",             "[CLS]",    ...

[View in documentation](test_processing_align.py_docs.md)

### `vocab_writer`

Occurrences: 2

Context: ...h open(self.vocab_file, "w", encoding="utf-8") as vocab_writer:             vocab_writer.write("".join([x + "\n"...

[View in documentation](test_processing_align.py_docs.md)

