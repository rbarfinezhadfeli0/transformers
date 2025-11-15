# Keywords: test_processing_instructblipvideo.py

**File**: `tests/models/instructblipvideo/test_processing_instructblipvideo.py`
**Keywords extracted**: 71

---

## Keyword Index

### `AutoProcessor`

Occurrences: 4

Context: ...ailable():     from transformers import (         AutoProcessor,         BertTokenizerFast,         GPT2Tokenizer...

[View in documentation](test_processing_instructblipvideo.py_docs.md)

### `BertTokenizerFast`

Occurrences: 3

Context: ...nsformers import (         AutoProcessor,         BertTokenizerFast,         GPT2Tokenizer,         InstructBlipVideo...

[View in documentation](test_processing_instructblipvideo.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_processing_instructblipvideo.py_docs.md)

### `InstructBlipVideoProcessor`

Occurrences: 9

Context: ...BertTokenizerFast,         GPT2Tokenizer,         InstructBlipVideoProcessor,         PreTrainedTokenizerFast,     )      if i...

[View in documentation](test_processing_instructblipvideo.py_docs.md)

### `InstructBlipVideoProcessorTest`

Occurrences: 1

Context: ...oProcessor   @require_vision @require_torch class InstructBlipVideoProcessorTest(ProcessorTesterMixin, unittest.TestCase):     pro...

[View in documentation](test_processing_instructblipvideo.py_docs.md)

### `InstructBlipVideoVideoProcessor`

Occurrences: 3

Context: ...ion_available():         from transformers import InstructBlipVideoVideoProcessor   @require_vision @require_torch class InstructBl...

[View in documentation](test_processing_instructblipvideo.py_docs.md)

### `PreTrainedTokenizerFast`

Occurrences: 2

Context: ...izer,         InstructBlipVideoProcessor,         PreTrainedTokenizerFast,     )      if is_torchvision_available():       ...

[View in documentation](test_processing_instructblipvideo.py_docs.md)

### `ProcessorTesterMixin`

Occurrences: 2

Context: ..._available  from ...test_processing_common import ProcessorTesterMixin   if is_vision_available():     from transformers...

[View in documentation](test_processing_instructblipvideo.py_docs.md)

### `TemporaryDirectory`

Occurrences: 1

Context: ...rmer_tokenizer(),         )         with tempfile.TemporaryDirectory() as tmpdir:             processor.save_pretraine...

[View in documentation](test_processing_instructblipvideo.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...VideoProcessorTest(ProcessorTesterMixin, unittest.TestCase):     processor_class = InstructBlipVideoProcesso...

[View in documentation](test_processing_instructblipvideo.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...hen no input is passed         with pytest.raises(ValueError):             processor()      def test_tokenizer...

[View in documentation](test_processing_instructblipvideo.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ...put_ids", "qformer_attention_mask", "input_ids", "attention_mask", "pixel_values"],         )          # test if i...

[View in documentation](test_processing_instructblipvideo.py_docs.md)

### `batch_decode`

Occurrences: 2

Context: ... 1, 8, 9]]          decoded_processor = processor.batch_decode(predicted_ids)         decoded_tok = tokenizer.ba...

[View in documentation](test_processing_instructblipvideo.py_docs.md)

### `bos_token`

Occurrences: 2

Context: ...        tokenizer_add_kwargs = self.get_tokenizer(bos_token="(BOS)", eos_token="(EOS)")             video_pro...

[View in documentation](test_processing_instructblipvideo.py_docs.md)

### `decoded_processor`

Occurrences: 2

Context: ..., 5, 8, 1, 0, 8], [3, 4, 3, 1, 1, 8, 9]]          decoded_processor = processor.batch_decode(predicted_ids)         d...

[View in documentation](test_processing_instructblipvideo.py_docs.md)

### `decoded_tok`

Occurrences: 2

Context: ...r = processor.batch_decode(predicted_ids)         decoded_tok = tokenizer.batch_decode(predicted_ids)          ...

[View in documentation](test_processing_instructblipvideo.py_docs.md)

### `do_normalize`

Occurrences: 2

Context: ...o_processor_add_kwargs = self.get_video_processor(do_normalize=False, padding_value=1.0)              processor ...

[View in documentation](test_processing_instructblipvideo.py_docs.md)

### `encoded_processor`

Occurrences: 3

Context: ...   )          input_str = ["lower newer"]         encoded_processor = processor(text=input_str)         encoded_token...

[View in documentation](test_processing_instructblipvideo.py_docs.md)

### `encoded_tokens`

Occurrences: 3

Context: ...ded_processor = processor(text=input_str)         encoded_tokens = tokenizer(input_str, return_token_type_ids=Fals...

[View in documentation](test_processing_instructblipvideo.py_docs.md)

### `encoded_tokens_qformer`

Occurrences: 3

Context: ...r(input_str, return_token_type_ids=False)         encoded_tokens_qformer = qformer_tokenizer(input_str, return_token_type_...

[View in documentation](test_processing_instructblipvideo.py_docs.md)

### `eos_token`

Occurrences: 2

Context: ...dd_kwargs = self.get_tokenizer(bos_token="(BOS)", eos_token="(EOS)")             video_processor_add_kwargs =...

[View in documentation](test_processing_instructblipvideo.py_docs.md)

### `from_pretrained`

Occurrences: 6

Context: ...ideoProcessor()         tokenizer = GPT2Tokenizer.from_pretrained("hf-internal-testing/tiny-random-GPT2Model")     ...

[View in documentation](test_processing_instructblipvideo.py_docs.md)

### `get_qformer_tokenizer`

Occurrences: 6

Context: ...ned(self.tmpdirname, **kwargs).tokenizer      def get_qformer_tokenizer(self, **kwargs):         return AutoProcessor.fro...

[View in documentation](test_processing_instructblipvideo.py_docs.md)

### `get_tokenizer`

Occurrences: 7

Context: ...rocessor.save_pretrained(cls.tmpdirname)      def get_tokenizer(self, **kwargs):         return AutoProcessor.fro...

[View in documentation](test_processing_instructblipvideo.py_docs.md)

### `get_video_processor`

Occurrences: 7

Context: ...:         return {"num_query_tokens": 1}      def get_video_processor(self, **kwargs):         return AutoProcessor.fro...

[View in documentation](test_processing_instructblipvideo.py_docs.md)

### `get_vocab`

Occurrences: 2

Context: ...  )          self.assertEqual(processor.tokenizer.get_vocab(), tokenizer_add_kwargs.get_vocab())         self...

[View in documentation](test_processing_instructblipvideo.py_docs.md)

### `ignore_errors`

Occurrences: 1

Context: ...Class(cls):         shutil.rmtree(cls.tmpdirname, ignore_errors=True)      def test_save_load_pretrained_addition...

[View in documentation](test_processing_instructblipvideo.py_docs.md)

### `image_input`

Occurrences: 5

Context: ...           **processor_kwargs,         )          image_input = self.prepare_image_inputs()          input_feat...

[View in documentation](test_processing_instructblipvideo.py_docs.md)

### `input_feat_extract`

Occurrences: 3

Context: ...mage_input = self.prepare_image_inputs()          input_feat_extract = video_processor(image_input, return_tensors="pt...

[View in documentation](test_processing_instructblipvideo.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ... ["qformer_input_ids", "qformer_attention_mask", "input_ids", "attention_mask", "pixel_values"],         )   ...

[View in documentation](test_processing_instructblipvideo.py_docs.md)

### `input_processor`

Occurrences: 2

Context: ...ocessor(image_input, return_tensors="pt")         input_processor = processor(images=image_input, return_tensors="p...

[View in documentation](test_processing_instructblipvideo.py_docs.md)

### `input_str`

Occurrences: 6

Context: ...           **processor_kwargs,         )          input_str = ["lower newer"]         encoded_processor = pro...

[View in documentation](test_processing_instructblipvideo.py_docs.md)

### `is_torchvision_available`

Occurrences: 2

Context: ...ch, require_vision from transformers.utils import is_torchvision_available, is_vision_available  from ...test_processing_com...

[View in documentation](test_processing_instructblipvideo.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...ansformers.utils import is_torchvision_available, is_vision_available  from ...test_processing_common import ProcessorT...

[View in documentation](test_processing_instructblipvideo.py_docs.md)

### `num_query_tokens`

Occurrences: 1

Context: ...ef prepare_processor_dict(self):         return {"num_query_tokens": 1}      def get_video_processor(self, **kwargs)...

[View in documentation](test_processing_instructblipvideo.py_docs.md)

### `padding_value`

Occurrences: 2

Context: ...gs = self.get_video_processor(do_normalize=False, padding_value=1.0)              processor = InstructBlipVideoPr...

[View in documentation](test_processing_instructblipvideo.py_docs.md)

### `pixel_values`

Occurrences: 1

Context: ..._attention_mask", "input_ids", "attention_mask", "pixel_values"],         )          # test if it raises when no...

[View in documentation](test_processing_instructblipvideo.py_docs.md)

### `predicted_ids`

Occurrences: 3

Context: ...           **processor_kwargs,         )          predicted_ids = [[1, 4, 5, 8, 1, 0, 8], [3, 4, 3, 1, 1, 8, 9]] ...

[View in documentation](test_processing_instructblipvideo.py_docs.md)

### `prepare_image_inputs`

Occurrences: 2

Context: ...sor_kwargs,         )          image_input = self.prepare_image_inputs()          input_feat_extract = video_processor(i...

[View in documentation](test_processing_instructblipvideo.py_docs.md)

### `prepare_processor_dict`

Occurrences: 5

Context: ....tmpdirname, **kwargs).qformer_tokenizer      def prepare_processor_dict(self):         return {"num_query_tokens": 1}    ...

[View in documentation](test_processing_instructblipvideo.py_docs.md)

### `processor_class`

Occurrences: 1

Context: ...est(ProcessorTesterMixin, unittest.TestCase):     processor_class = InstructBlipVideoProcessor      @classmethod   ...

[View in documentation](test_processing_instructblipvideo.py_docs.md)

### `processor_kwargs`

Occurrences: 8

Context: ..._tokenizer = self.get_qformer_tokenizer()         processor_kwargs = self.prepare_processor_dict()          processo...

[View in documentation](test_processing_instructblipvideo.py_docs.md)

### `pytest`

Occurrences: 2

Context: ...rt shutil import tempfile import unittest  import pytest  from transformers.testing_utils import require_t...

[View in documentation](test_processing_instructblipvideo.py_docs.md)

### `qformer_attention_mask`

Occurrences: 1

Context: ...nputs.keys()),             ["qformer_input_ids", "qformer_attention_mask", "input_ids", "attention_mask", "pixel_values"],...

[View in documentation](test_processing_instructblipvideo.py_docs.md)

### `qformer_input_ids`

Occurrences: 1

Context: ...l(             list(inputs.keys()),             ["qformer_input_ids", "qformer_attention_mask", "input_ids", "attenti...

[View in documentation](test_processing_instructblipvideo.py_docs.md)

### `qformer_tokenizer`

Occurrences: 18

Context: ...-internal-testing/tiny-random-GPT2Model")         qformer_tokenizer = BertTokenizerFast.from_pretrained("hf-internal-...

[View in documentation](test_processing_instructblipvideo.py_docs.md)

### `require_torch`

Occurrences: 2

Context: ...rt pytest  from transformers.testing_utils import require_torch, require_vision from transformers.utils import is...

[View in documentation](test_processing_instructblipvideo.py_docs.md)

### `require_vision`

Occurrences: 2

Context: ... transformers.testing_utils import require_torch, require_vision from transformers.utils import is_torchvision_ava...

[View in documentation](test_processing_instructblipvideo.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ...input_feat_extract = video_processor(image_input, return_tensors="pt")         input_processor = processor(images=...

[View in documentation](test_processing_instructblipvideo.py_docs.md)

### `return_token_type_ids`

Occurrences: 2

Context: ...tr)         encoded_tokens = tokenizer(input_str, return_token_type_ids=False)         encoded_tokens_qformer = qformer_t...

[View in documentation](test_processing_instructblipvideo.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ... tokenizer, qformer_tokenizer)          processor.save_pretrained(cls.tmpdirname)      def get_tokenizer(self, **kw...

[View in documentation](test_processing_instructblipvideo.py_docs.md)

### `setUpClass`

Occurrences: 1

Context: ...tructBlipVideoProcessor      @classmethod     def setUpClass(cls):         cls.tmpdirname = tempfile.mkdtemp()...

[View in documentation](test_processing_instructblipvideo.py_docs.md)

### `shutil`

Occurrences: 2

Context: ...sions and # limitations under the License. import shutil import tempfile import unittest  import pytest  f...

[View in documentation](test_processing_instructblipvideo.py_docs.md)

### `tearDownClass`

Occurrences: 1

Context: ...kwargs).video_processor      @classmethod     def tearDownClass(cls):         shutil.rmtree(cls.tmpdirname, ignor...

[View in documentation](test_processing_instructblipvideo.py_docs.md)

### `tempfile`

Occurrences: 3

Context: ...mitations under the License. import shutil import tempfile import unittest  import pytest  from transformers...

[View in documentation](test_processing_instructblipvideo.py_docs.md)

### `test_processing_common`

Occurrences: 1

Context: ...rchvision_available, is_vision_available  from ...test_processing_common import ProcessorTesterMixin   if is_vision_availa...

[View in documentation](test_processing_instructblipvideo.py_docs.md)

### `test_processor`

Occurrences: 1

Context: ...y], encoded_processor["qformer_" + key])      def test_processor(self):         video_processor = self.get_video_p...

[View in documentation](test_processing_instructblipvideo.py_docs.md)

### `test_save_load_pretrained_additional_features`

Occurrences: 1

Context: ...tree(cls.tmpdirname, ignore_errors=True)      def test_save_load_pretrained_additional_features(self):         processor = InstructBlipVideoProce...

[View in documentation](test_processing_instructblipvideo.py_docs.md)

### `test_tokenizer`

Occurrences: 1

Context: ... input_processor[key].sum(), delta=1e-2)      def test_tokenizer(self):         video_processor = self.get_video_p...

[View in documentation](test_processing_instructblipvideo.py_docs.md)

### `test_tokenizer_decode`

Occurrences: 1

Context: ...ses(ValueError):             processor()      def test_tokenizer_decode(self):         video_processor = self.get_video_p...

[View in documentation](test_processing_instructblipvideo.py_docs.md)

### `test_video_processor`

Occurrences: 1

Context: ...or.qformer_tokenizer, BertTokenizerFast)      def test_video_processor(self):         video_processor = self.get_video_p...

[View in documentation](test_processing_instructblipvideo.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...import unittest  import pytest  from transformers.testing_utils import require_torch, require_vision from transfo...

[View in documentation](test_processing_instructblipvideo.py_docs.md)

### `to_json_string`

Occurrences: 2

Context: ...       self.assertEqual(processor.video_processor.to_json_string(), video_processor_add_kwargs.to_json_string())  ...

[View in documentation](test_processing_instructblipvideo.py_docs.md)

### `tokenizer_add_kwargs`

Occurrences: 2

Context: ...   processor.save_pretrained(tmpdir)              tokenizer_add_kwargs = self.get_tokenizer(bos_token="(BOS)", eos_token...

[View in documentation](test_processing_instructblipvideo.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...ort tempfile import unittest  import pytest  from transformers.testing_utils import require_torch, require_visio...

[View in documentation](test_processing_instructblipvideo.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...ort tempfile import unittest  import pytest  from transformers.testing_utils import require_torch, require_vision from transfo...

[View in documentation](test_processing_instructblipvideo.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...g_utils import require_torch, require_vision from transformers.utils import is_torchvision_available, is_vision_availa...

[View in documentation](test_processing_instructblipvideo.py_docs.md)

### `unittest`

Occurrences: 2

Context: ...the License. import shutil import tempfile import unittest  import pytest  from transformers.testing_utils i...

[View in documentation](test_processing_instructblipvideo.py_docs.md)

### `video_processor`

Occurrences: 19

Context: ...     cls.tmpdirname = tempfile.mkdtemp()          video_processor = InstructBlipVideoVideoProcessor()         token...

[View in documentation](test_processing_instructblipvideo.py_docs.md)

### `video_processor_add_kwargs`

Occurrences: 2

Context: ...bos_token="(BOS)", eos_token="(EOS)")             video_processor_add_kwargs = self.get_video_processor(do_normalize=False, pa...

[View in documentation](test_processing_instructblipvideo.py_docs.md)

