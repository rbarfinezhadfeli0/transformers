# Keywords: test_processing_chameleon.py

**File**: `tests/models/chameleon/test_processing_chameleon.py`
**Keywords extracted**: 48

---

## Keyword Index

### `ChameleonImageProcessor`

Occurrences: 2

Context: ..._vision_available():     from transformers import ChameleonImageProcessor   SAMPLE_VOCAB = get_tests_dir("fixtures/test_sen...

[View in documentation](test_processing_chameleon.py_docs.md)

### `ChameleonProcessor`

Occurrences: 2

Context: ...empfile import unittest  from transformers import ChameleonProcessor, LlamaTokenizer from transformers.testing_utils i...

[View in documentation](test_processing_chameleon.py_docs.md)

### `ChameleonProcessorTest`

Occurrences: 1

Context: ..._dir("fixtures/test_sentencepiece.model")   class ChameleonProcessorTest(ProcessorTesterMixin, unittest.TestCase):     pro...

[View in documentation](test_processing_chameleon.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_processing_chameleon.py_docs.md)

### `LlamaTokenizer`

Occurrences: 2

Context: ...est  from transformers import ChameleonProcessor, LlamaTokenizer from transformers.testing_utils import get_tests_...

[View in documentation](test_processing_chameleon.py_docs.md)

### `LlavaProcessorTest`

Occurrences: 1

Context: ...ied from tests.models.llava.test_processing_llava.LlavaProcessorTest.test_get_num_vision_tokens     def test_get_num_v...

[View in documentation](test_processing_chameleon.py_docs.md)

### `ProcessorTesterMixin`

Occurrences: 2

Context: ..._available  from ...test_processing_common import ProcessorTesterMixin   if is_vision_available():     from transformers...

[View in documentation](test_processing_chameleon.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch chameleon model."""  import tempfile import unitt...

[View in documentation](test_processing_chameleon.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...eleonProcessorTest(ProcessorTesterMixin, unittest.TestCase):     processor_class = ChameleonProcessor      @...

[View in documentation](test_processing_chameleon.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...g=True,         )          with self.assertRaises(ValueError):             _ = processor(                 text...

[View in documentation](test_processing_chameleon.py_docs.md)

### `add_special_tokens`

Occurrences: 1

Context: ...     tokenizer.sep_token_id = 1         tokenizer.add_special_tokens({"additional_special_tokens": ["<image>"]})      ...

[View in documentation](test_processing_chameleon.py_docs.md)

### `additional_special_tokens`

Occurrences: 1

Context: ...ken_id = 1         tokenizer.add_special_tokens({"additional_special_tokens": ["<image>"]})         processor = cls.processor...

[View in documentation](test_processing_chameleon.py_docs.md)

### `batch_size`

Occurrences: 2

Context: ...r()          input_str = self.prepare_text_inputs(batch_size=2, modalities="image")         image_input = self...

[View in documentation](test_processing_chameleon.py_docs.md)

### `get_processor`

Occurrences: 2

Context: ...cation=True` is set."""          processor = self.get_processor()          input_str = self.prepare_text_inputs(b...

[View in documentation](test_processing_chameleon.py_docs.md)

### `get_tests_dir`

Occurrences: 2

Context: ...aTokenizer from transformers.testing_utils import get_tests_dir from transformers.utils import is_vision_availabl...

[View in documentation](test_processing_chameleon.py_docs.md)

### `image_input`

Occurrences: 3

Context: ..._inputs(batch_size=2, modalities="image")         image_input = self.prepare_image_inputs(batch_size=2)        ...

[View in documentation](test_processing_chameleon.py_docs.md)

### `image_processor`

Occurrences: 3

Context: ...      cls.tmpdirname = tempfile.mkdtemp()         image_processor = ChameleonImageProcessor()         tokenizer = L...

[View in documentation](test_processing_chameleon.py_docs.md)

### `image_seq_length`

Occurrences: 2

Context: ...e_processor=image_processor, tokenizer=tokenizer, image_seq_length=2)         processor.save_pretrained(cls.tmpdirna...

[View in documentation](test_processing_chameleon.py_docs.md)

### `image_sizes`

Occurrences: 1

Context: ...    output = processor._get_num_multimodal_tokens(image_sizes=[(100, 100), (300, 100), (500, 30)])         self...

[View in documentation](test_processing_chameleon.py_docs.md)

### `image_token`

Occurrences: 2

Context: ...essor.save_pretrained(cls.tmpdirname)         cls.image_token = processor.image_token      def test_special_mm_...

[View in documentation](test_processing_chameleon.py_docs.md)

### `input_str`

Occurrences: 3

Context: ...        processor = self.get_processor()          input_str = self.prepare_text_inputs(batch_size=2, modaliti...

[View in documentation](test_processing_chameleon.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...port get_tests_dir from transformers.utils import is_vision_available  from ...test_processing_common import ProcessorT...

[View in documentation](test_processing_chameleon.py_docs.md)

### `max_length`

Occurrences: 1

Context: ...ue,                 padding=True,                 max_length=20,             )      @staticmethod     def prep...

[View in documentation](test_processing_chameleon.py_docs.md)

### `num_image_patches`

Occurrences: 2

Context: ...num_image_tokens"]), 3)          self.assertTrue("num_image_patches" in output)         self.assertEqual(len(output["...

[View in documentation](test_processing_chameleon.py_docs.md)

### `num_image_tokens`

Occurrences: 2

Context: ... (300, 100), (500, 30)])         self.assertTrue("num_image_tokens" in output)         self.assertEqual(len(output["...

[View in documentation](test_processing_chameleon.py_docs.md)

### `pad_token_id`

Occurrences: 1

Context: ...enizer(vocab_file=SAMPLE_VOCAB)         tokenizer.pad_token_id = 0         tokenizer.sep_token_id = 1         to...

[View in documentation](test_processing_chameleon.py_docs.md)

### `prepare_image_inputs`

Occurrences: 1

Context: ...2, modalities="image")         image_input = self.prepare_image_inputs(batch_size=2)          _ = processor(            ...

[View in documentation](test_processing_chameleon.py_docs.md)

### `prepare_processor_dict`

Occurrences: 1

Context: ...ngth=20,             )      @staticmethod     def prepare_processor_dict():         return {"image_seq_length": 2}  # fmt:...

[View in documentation](test_processing_chameleon.py_docs.md)

### `prepare_text_inputs`

Occurrences: 1

Context: ... = self.get_processor()          input_str = self.prepare_text_inputs(batch_size=2, modalities="image")         image_i...

[View in documentation](test_processing_chameleon.py_docs.md)

### `processor_class`

Occurrences: 2

Context: ...est(ProcessorTesterMixin, unittest.TestCase):     processor_class = ChameleonProcessor      @classmethod     def se...

[View in documentation](test_processing_chameleon.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ..._str,             images=image_input,             return_tensors="pt",             truncation=None,             pa...

[View in documentation](test_processing_chameleon.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ...=tokenizer, image_seq_length=2)         processor.save_pretrained(cls.tmpdirname)         cls.image_token = process...

[View in documentation](test_processing_chameleon.py_docs.md)

### `sep_token_id`

Occurrences: 1

Context: ...     tokenizer.pad_token_id = 0         tokenizer.sep_token_id = 1         tokenizer.add_special_tokens({"additi...

[View in documentation](test_processing_chameleon.py_docs.md)

### `setUpClass`

Occurrences: 1

Context: ...ss = ChameleonProcessor      @classmethod     def setUpClass(cls):         cls.tmpdirname = tempfile.mkdtemp()...

[View in documentation](test_processing_chameleon.py_docs.md)

### `tempfile`

Occurrences: 2

Context: ...suite for the PyTorch chameleon model."""  import tempfile import unittest  from transformers import Chamele...

[View in documentation](test_processing_chameleon.py_docs.md)

### `test_get_num_vision_tokens`

Occurrences: 2

Context: ...ls.llava.test_processing_llava.LlavaProcessorTest.test_get_num_vision_tokens     def test_get_num_vision_tokens(self):        ...

[View in documentation](test_processing_chameleon.py_docs.md)

### `test_processing_common`

Occurrences: 1

Context: ...formers.utils import is_vision_available  from ...test_processing_common import ProcessorTesterMixin   if is_vision_availa...

[View in documentation](test_processing_chameleon.py_docs.md)

### `test_processing_llava`

Occurrences: 1

Context: ...# fmt: skip      # Copied from tests.models.llava.test_processing_llava.LlavaProcessorTest.test_get_num_vision_tokens    ...

[View in documentation](test_processing_chameleon.py_docs.md)

### `test_sentencepiece`

Occurrences: 1

Context: ...rocessor   SAMPLE_VOCAB = get_tests_dir("fixtures/test_sentencepiece.model")   class ChameleonProcessorTest(ProcessorT...

[View in documentation](test_processing_chameleon.py_docs.md)

### `test_special_mm_token_truncation`

Occurrences: 1

Context: ... cls.image_token = processor.image_token      def test_special_mm_token_truncation(self):         """Tests that special vision token...

[View in documentation](test_processing_chameleon.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...meleonProcessor, LlamaTokenizer from transformers.testing_utils import get_tests_dir from transformers.utils impo...

[View in documentation](test_processing_chameleon.py_docs.md)

### `tests.models.llava.test_processing_llava.LlavaProcessorTest.test_get_num_vision_tokens`

Occurrences: 1

Context: ...e_seq_length": 2}  # fmt: skip      # Copied from tests.models.llava.test_processing_llava.LlavaProcessorTest.test_get_num_vision_tokens     def test_get_num_vision_tokens(self):        ...

[View in documentation](test_processing_chameleon.py_docs.md)

### `transformers`

Occurrences: 4

Context: ... model."""  import tempfile import unittest  from transformers import ChameleonProcessor, LlamaTokenizer from tr...

[View in documentation](test_processing_chameleon.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...rs import ChameleonProcessor, LlamaTokenizer from transformers.testing_utils import get_tests_dir from transformers.utils impo...

[View in documentation](test_processing_chameleon.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...nsformers.testing_utils import get_tests_dir from transformers.utils import is_vision_available  from ...test_processi...

[View in documentation](test_processing_chameleon.py_docs.md)

### `unittest`

Occurrences: 2

Context: ...Torch chameleon model."""  import tempfile import unittest  from transformers import ChameleonProcessor, Lla...

[View in documentation](test_processing_chameleon.py_docs.md)

### `vocab_file`

Occurrences: 1

Context: ...ageProcessor()         tokenizer = LlamaTokenizer(vocab_file=SAMPLE_VOCAB)         tokenizer.pad_token_id = 0 ...

[View in documentation](test_processing_chameleon.py_docs.md)

