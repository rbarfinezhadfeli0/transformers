# Keywords: test_processing_omdet_turbo.py

**File**: `tests/models/omdet_turbo/test_processing_omdet_turbo.py`
**Keywords extracted**: 93

---

## Keyword Index

### `AutoProcessor`

Occurrences: 3

Context: ...unittest  import pytest  from transformers import AutoProcessor, CLIPTokenizerFast, OmDetTurboProcessor from tran...

[View in documentation](test_processing_omdet_turbo.py_docs.md)

### `DetrImageProcessor`

Occurrences: 3

Context: ..._vision_available():     from transformers import DetrImageProcessor   @require_torch @require_vision class OmDetTurbo...

[View in documentation](test_processing_omdet_turbo.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_processing_omdet_turbo.py_docs.md)

### `OmDetTurboObjectDetectionOutput`

Occurrences: 2

Context: ...rs.models.omdet_turbo.modeling_omdet_turbo import OmDetTurboObjectDetectionOutput  if is_vision_available():     from transformers ...

[View in documentation](test_processing_omdet_turbo.py_docs.md)

### `OmDetTurboProcessor`

Occurrences: 10

Context: ...sformers import AutoProcessor, CLIPTokenizerFast, OmDetTurboProcessor from transformers.testing_utils import require_to...

[View in documentation](test_processing_omdet_turbo.py_docs.md)

### `OmDetTurboProcessorTest`

Occurrences: 1

Context: ...eProcessor   @require_torch @require_vision class OmDetTurboProcessorTest(ProcessorTesterMixin, unittest.TestCase):     pro...

[View in documentation](test_processing_omdet_turbo.py_docs.md)

### `ProcessorTesterMixin`

Occurrences: 2

Context: ..._available  from ...test_processing_common import ProcessorTesterMixin   IMAGE_MEAN = [123.675, 116.28, 103.53] IMAGE_ST...

[View in documentation](test_processing_omdet_turbo.py_docs.md)

### `TemporaryDirectory`

Occurrences: 1

Context: ..._additional_features(self):         with tempfile.TemporaryDirectory() as tmpdir:             processor = OmDetTurboPr...

[View in documentation](test_processing_omdet_turbo.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...TurboProcessorTest(ProcessorTesterMixin, unittest.TestCase):     processor_class = OmDetTurboProcessor     t...

[View in documentation](test_processing_omdet_turbo.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...hen no input is passed         with pytest.raises(ValueError):             processor()      def test_tokenizer...

[View in documentation](test_processing_omdet_turbo.py_docs.md)

### `assert_close`

Occurrences: 2

Context: ...9, 0.6513, 0.6444, 0.6252])         torch.testing.assert_close(post_processed[0]["scores"], expected_scores, rto...

[View in documentation](test_processing_omdet_turbo.py_docs.md)

### `batch_decode`

Occurrences: 2

Context: ... 1, 8, 9]]          decoded_processor = processor.batch_decode(predicted_ids)         decoded_tok = tokenizer.ba...

[View in documentation](test_processing_omdet_turbo.py_docs.md)

### `batch_size`

Occurrences: 6

Context: ...             "pixel_mask",         ]          cls.batch_size = 5         cls.num_queries = 5         cls.embed...

[View in documentation](test_processing_omdet_turbo.py_docs.md)

### `bos_token`

Occurrences: 2

Context: ...        tokenizer_add_kwargs = self.get_tokenizer(bos_token="(BOS)", eos_token="(EOS)")             image_pro...

[View in documentation](test_processing_omdet_turbo.py_docs.md)

### `classes_attention_mask`

Occurrences: 1

Context: ...k",             "classes_input_ids",             "classes_attention_mask",             "classes_structure",             "p...

[View in documentation](test_processing_omdet_turbo.py_docs.md)

### `classes_input_ids`

Occurrences: 2

Context: ...lass = OmDetTurboProcessor     text_input_name = "classes_input_ids"      @classmethod     def setUpClass(cls):      ...

[View in documentation](test_processing_omdet_turbo.py_docs.md)

### `classes_structure`

Occurrences: 4

Context: ...           "classes_attention_mask",             "classes_structure",             "pixel_values",             "pixel_...

[View in documentation](test_processing_omdet_turbo.py_docs.md)

### `decoded_processor`

Occurrences: 2

Context: ..., 5, 8, 1, 0, 8], [3, 4, 3, 1, 1, 8, 9]]          decoded_processor = processor.batch_decode(predicted_ids)         d...

[View in documentation](test_processing_omdet_turbo.py_docs.md)

### `decoded_tok`

Occurrences: 2

Context: ...r = processor.batch_decode(predicted_ids)         decoded_tok = tokenizer.batch_decode(predicted_ids)          ...

[View in documentation](test_processing_omdet_turbo.py_docs.md)

### `decoder_class_logits`

Occurrences: 1

Context: ...elf.batch_size, self.num_queries, 4),             decoder_class_logits=torch.rand(self.batch_size, self.num_queries, sel...

[View in documentation](test_processing_omdet_turbo.py_docs.md)

### `decoder_coord_logits`

Occurrences: 1

Context: ...turn OmDetTurboObjectDetectionOutput(             decoder_coord_logits=torch.rand(self.batch_size, self.num_queries, 4),...

[View in documentation](test_processing_omdet_turbo.py_docs.md)

### `do_normalize`

Occurrences: 2

Context: ...e_processor_add_kwargs = self.get_image_processor(do_normalize=False, padding_value=1.0)              processor ...

[View in documentation](test_processing_omdet_turbo.py_docs.md)

### `embed_dim`

Occurrences: 2

Context: ..._size = 5         cls.num_queries = 5         cls.embed_dim = 3      def get_tokenizer(self, **kwargs):      ...

[View in documentation](test_processing_omdet_turbo.py_docs.md)

### `encoded_processor`

Occurrences: 2

Context: ...nizer          input_str = "lower newer"          encoded_processor = processor(text=input_str, padding="max_length",...

[View in documentation](test_processing_omdet_turbo.py_docs.md)

### `encoded_tok`

Occurrences: 3

Context: ...length", truncation=True, max_length=77)          encoded_tok = tokenizer(input_str, padding="max_length", trun...

[View in documentation](test_processing_omdet_turbo.py_docs.md)

### `eos_token`

Occurrences: 2

Context: ...dd_kwargs = self.get_tokenizer(bos_token="(BOS)", eos_token="(EOS)")             image_processor_add_kwargs =...

[View in documentation](test_processing_omdet_turbo.py_docs.md)

### `expected_box_slice`

Occurrences: 2

Context: ..., expected_scores, rtol=1e-4, atol=1e-4)          expected_box_slice = torch.tensor([14.9657, 141.2052, 30.0000, 312.9...

[View in documentation](test_processing_omdet_turbo.py_docs.md)

### `expected_scores`

Occurrences: 2

Context: ...[0]["scores"].shape, (self.num_queries,))         expected_scores = torch.tensor([0.7310, 0.6579, 0.6513, 0.6444, 0...

[View in documentation](test_processing_omdet_turbo.py_docs.md)

### `from_pretrained`

Occurrences: 4

Context: ...Processor()         tokenizer = CLIPTokenizerFast.from_pretrained("openai/clip-vit-base-patch32")          processo...

[View in documentation](test_processing_omdet_turbo.py_docs.md)

### `get_fake_omdet_turbo_classes`

Occurrences: 3

Context: ..._omdet_turbo_output(self):         classes = self.get_fake_omdet_turbo_classes()         classes_structure = torch.tensor([len(s...

[View in documentation](test_processing_omdet_turbo.py_docs.md)

### `get_fake_omdet_turbo_output`

Occurrences: 2

Context: ...tree(cls.tmpdirname, ignore_errors=True)      def get_fake_omdet_turbo_output(self):         classes = self.get_fake_omdet_turb...

[View in documentation](test_processing_omdet_turbo.py_docs.md)

### `get_image_processor`

Occurrences: 8

Context: ...ned(self.tmpdirname, **kwargs).tokenizer      def get_image_processor(self, **kwargs):         return AutoProcessor.fro...

[View in documentation](test_processing_omdet_turbo.py_docs.md)

### `get_tokenizer`

Occurrences: 8

Context: ...um_queries = 5         cls.embed_dim = 3      def get_tokenizer(self, **kwargs):         return AutoProcessor.fro...

[View in documentation](test_processing_omdet_turbo.py_docs.md)

### `get_vocab`

Occurrences: 2

Context: ...  )          self.assertEqual(processor.tokenizer.get_vocab(), tokenizer_add_kwargs.get_vocab())         self...

[View in documentation](test_processing_omdet_turbo.py_docs.md)

### `ignore_errors`

Occurrences: 1

Context: ...Class(cls):         shutil.rmtree(cls.tmpdirname, ignore_errors=True)      def get_fake_omdet_turbo_output(self):...

[View in documentation](test_processing_omdet_turbo.py_docs.md)

### `image_input`

Occurrences: 5

Context: ...ocessor=image_processor).image_processor          image_input = self.prepare_image_inputs()          input_imag...

[View in documentation](test_processing_omdet_turbo.py_docs.md)

### `image_processor`

Occurrences: 23

Context: ...      cls.tmpdirname = tempfile.mkdtemp()         image_processor = DetrImageProcessor()         tokenizer = CLIPTo...

[View in documentation](test_processing_omdet_turbo.py_docs.md)

### `image_processor_add_kwargs`

Occurrences: 2

Context: ...bos_token="(BOS)", eos_token="(EOS)")             image_processor_add_kwargs = self.get_image_processor(do_normalize=False, pa...

[View in documentation](test_processing_omdet_turbo.py_docs.md)

### `input_classes`

Occurrences: 2

Context: ..._processor)          input_tasks = "task"         input_classes = ["class1", "class2"]         image_input = self...

[View in documentation](test_processing_omdet_turbo.py_docs.md)

### `input_image_proc`

Occurrences: 3

Context: ...mage_input = self.prepare_image_inputs()          input_image_proc = image_processor(image_input, return_tensors="np...

[View in documentation](test_processing_omdet_turbo.py_docs.md)

### `input_keys`

Occurrences: 2

Context: ...ssor.save_pretrained(cls.tmpdirname)          cls.input_keys = [             "tasks_input_ids",             "t...

[View in documentation](test_processing_omdet_turbo.py_docs.md)

### `input_processor`

Occurrences: 4

Context: ...ocessor(image_input, return_tensors="np")         input_processor = processor(images=image_input, return_tensors="n...

[View in documentation](test_processing_omdet_turbo.py_docs.md)

### `input_str`

Occurrences: 3

Context: ...age_processor=image_processor).tokenizer          input_str = "lower newer"          encoded_processor = proc...

[View in documentation](test_processing_omdet_turbo.py_docs.md)

### `input_tasks`

Occurrences: 2

Context: ...enizer, image_processor=image_processor)          input_tasks = "task"         input_classes = ["class1", "clas...

[View in documentation](test_processing_omdet_turbo.py_docs.md)

### `is_tensor`

Occurrences: 1

Context: ... key in self.input_keys:             assert torch.is_tensor(input_processor[key])         # test if it raises...

[View in documentation](test_processing_omdet_turbo.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...ch, require_vision from transformers.utils import is_torch_available, is_vision_available  from ...test_processing_com...

[View in documentation](test_processing_omdet_turbo.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...rom transformers.utils import is_torch_available, is_vision_available  from ...test_processing_common import ProcessorT...

[View in documentation](test_processing_omdet_turbo.py_docs.md)

### `manual_seed`

Occurrences: 1

Context: ...n(sublist) for sublist in classes])         torch.manual_seed(42)         return OmDetTurboObjectDetectionOutpu...

[View in documentation](test_processing_omdet_turbo.py_docs.md)

### `max_length`

Occurrences: 4

Context: ...ed_processor = processor(text=input_str, padding="max_length", truncation=True, max_length=77)          encode...

[View in documentation](test_processing_omdet_turbo.py_docs.md)

### `modeling_omdet_turbo`

Occurrences: 1

Context: ...t torch      from transformers.models.omdet_turbo.modeling_omdet_turbo import OmDetTurboObjectDetectionOutput  if is_vis...

[View in documentation](test_processing_omdet_turbo.py_docs.md)

### `num_queries`

Occurrences: 6

Context: ...        ]          cls.batch_size = 5         cls.num_queries = 5         cls.embed_dim = 3      def get_tokeni...

[View in documentation](test_processing_omdet_turbo.py_docs.md)

### `omdet_turbo`

Occurrences: 1

Context: ...):     import torch      from transformers.models.omdet_turbo.modeling_omdet_turbo import OmDetTurboObjectDetec...

[View in documentation](test_processing_omdet_turbo.py_docs.md)

### `omdet_turbo_classes`

Occurrences: 2

Context: ...tput = self.get_fake_omdet_turbo_output()         omdet_turbo_classes = self.get_fake_omdet_turbo_classes()          po...

[View in documentation](test_processing_omdet_turbo.py_docs.md)

### `omdet_turbo_output`

Occurrences: 2

Context: ...enizer, image_processor=image_processor)          omdet_turbo_output = self.get_fake_omdet_turbo_output()         omde...

[View in documentation](test_processing_omdet_turbo.py_docs.md)

### `padding_value`

Occurrences: 2

Context: ...gs = self.get_image_processor(do_normalize=False, padding_value=1.0)              processor = OmDetTurboProcessor...

[View in documentation](test_processing_omdet_turbo.py_docs.md)

### `pixel_mask`

Occurrences: 1

Context: ...ucture",             "pixel_values",             "pixel_mask",         ]          cls.batch_size = 5         c...

[View in documentation](test_processing_omdet_turbo.py_docs.md)

### `pixel_values`

Occurrences: 1

Context: ...k",             "classes_structure",             "pixel_values",             "pixel_mask",         ]          cl...

[View in documentation](test_processing_omdet_turbo.py_docs.md)

### `post_process_grounded_object_detection`

Occurrences: 1

Context: ...rbo_classes()          post_processed = processor.post_process_grounded_object_detection(             omdet_turbo_output, omdet_turbo_clas...

[View in documentation](test_processing_omdet_turbo.py_docs.md)

### `post_processed`

Occurrences: 7

Context: ...es = self.get_fake_omdet_turbo_classes()          post_processed = processor.post_process_grounded_object_detectio...

[View in documentation](test_processing_omdet_turbo.py_docs.md)

### `predicted_ids`

Occurrences: 3

Context: ...enizer, image_processor=image_processor)          predicted_ids = [[1, 4, 5, 8, 1, 0, 8], [3, 4, 3, 1, 1, 8, 9]] ...

[View in documentation](test_processing_omdet_turbo.py_docs.md)

### `prepare_image_inputs`

Occurrences: 2

Context: ...ssor).image_processor          image_input = self.prepare_image_inputs()          input_image_proc = image_processor(ima...

[View in documentation](test_processing_omdet_turbo.py_docs.md)

### `processor_class`

Occurrences: 1

Context: ...est(ProcessorTesterMixin, unittest.TestCase):     processor_class = OmDetTurboProcessor     text_input_name = "clas...

[View in documentation](test_processing_omdet_turbo.py_docs.md)

### `pytest`

Occurrences: 2

Context: ...rt shutil import tempfile import unittest  import pytest  from transformers import AutoProcessor, CLIPToke...

[View in documentation](test_processing_omdet_turbo.py_docs.md)

### `require_torch`

Occurrences: 2

Context: ...oProcessor from transformers.testing_utils import require_torch, require_vision from transformers.utils import is...

[View in documentation](test_processing_omdet_turbo.py_docs.md)

### `require_vision`

Occurrences: 2

Context: ... transformers.testing_utils import require_torch, require_vision from transformers.utils import is_torch_available...

[View in documentation](test_processing_omdet_turbo.py_docs.md)

### `return_tensors`

Occurrences: 3

Context: ...  input_image_proc = image_processor(image_input, return_tensors="np")         input_processor = processor(images=...

[View in documentation](test_processing_omdet_turbo.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...sor(image_processor, tokenizer)         processor.save_pretrained(cls.tmpdirname)          cls.input_keys = [      ...

[View in documentation](test_processing_omdet_turbo.py_docs.md)

### `setUpClass`

Occurrences: 1

Context: ...e = "classes_input_ids"      @classmethod     def setUpClass(cls):         cls.tmpdirname = tempfile.mkdtemp()...

[View in documentation](test_processing_omdet_turbo.py_docs.md)

### `shutil`

Occurrences: 2

Context: ...ons and # limitations under the License.   import shutil import tempfile import unittest  import pytest  f...

[View in documentation](test_processing_omdet_turbo.py_docs.md)

### `target_sizes`

Occurrences: 1

Context: ...         omdet_turbo_output, omdet_turbo_classes, target_sizes=[(400, 30) for _ in range(self.batch_size)]      ...

[View in documentation](test_processing_omdet_turbo.py_docs.md)

### `tasks_attention_mask`

Occurrences: 1

Context: ...s = [             "tasks_input_ids",             "tasks_attention_mask",             "classes_input_ids",             "c...

[View in documentation](test_processing_omdet_turbo.py_docs.md)

### `tasks_input_ids`

Occurrences: 1

Context: ...dirname)          cls.input_keys = [             "tasks_input_ids",             "tasks_attention_mask",            ...

[View in documentation](test_processing_omdet_turbo.py_docs.md)

### `tearDownClass`

Occurrences: 1

Context: ...kwargs).image_processor      @classmethod     def tearDownClass(cls):         shutil.rmtree(cls.tmpdirname, ignor...

[View in documentation](test_processing_omdet_turbo.py_docs.md)

### `tempfile`

Occurrences: 3

Context: ...tations under the License.   import shutil import tempfile import unittest  import pytest  from transformers...

[View in documentation](test_processing_omdet_turbo.py_docs.md)

### `test_image_processor`

Occurrences: 1

Context: ...sor.image_processor, DetrImageProcessor)      def test_image_processor(self):         image_processor = self.get_image_p...

[View in documentation](test_processing_omdet_turbo.py_docs.md)

### `test_post_process_grounded_object_detection`

Occurrences: 1

Context: ...eries)] for j in range(self.batch_size)]      def test_post_process_grounded_object_detection(self):         image_processor = self.get_image_p...

[View in documentation](test_processing_omdet_turbo.py_docs.md)

### `test_processing_common`

Occurrences: 1

Context: ... is_torch_available, is_vision_available  from ...test_processing_common import ProcessorTesterMixin   IMAGE_MEAN = [123.6...

[View in documentation](test_processing_omdet_turbo.py_docs.md)

### `test_processor`

Occurrences: 1

Context: ...ncoded_tok[key], encoded_processor[key])      def test_processor(self):         image_processor = self.get_image_p...

[View in documentation](test_processing_omdet_turbo.py_docs.md)

### `test_save_load_pretrained_additional_features`

Occurrences: 1

Context: ...xpected_box_slice, rtol=1e-4, atol=1e-4)      def test_save_load_pretrained_additional_features(self):         with tempfile.TemporaryDirectory()...

[View in documentation](test_processing_omdet_turbo.py_docs.md)

### `test_tokenizer`

Occurrences: 1

Context: ... input_processor[key].sum(), delta=1e-2)      def test_tokenizer(self):         image_processor = self.get_image_p...

[View in documentation](test_processing_omdet_turbo.py_docs.md)

### `test_tokenizer_decode`

Occurrences: 1

Context: ...ses(ValueError):             processor()      def test_tokenizer_decode(self):         image_processor = self.get_image_p...

[View in documentation](test_processing_omdet_turbo.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...enizerFast, OmDetTurboProcessor from transformers.testing_utils import require_torch, require_vision from transfo...

[View in documentation](test_processing_omdet_turbo.py_docs.md)

### `text_input_name`

Occurrences: 1

Context: ...e):     processor_class = OmDetTurboProcessor     text_input_name = "classes_input_ids"      @classmethod     def s...

[View in documentation](test_processing_omdet_turbo.py_docs.md)

### `text_labels`

Occurrences: 1

Context: ...cessed[0].keys()), ["boxes", "scores", "labels", "text_labels"])         self.assertEqual(post_processed[0]["bo...

[View in documentation](test_processing_omdet_turbo.py_docs.md)

### `to_json_string`

Occurrences: 2

Context: ...       self.assertEqual(processor.image_processor.to_json_string(), image_processor_add_kwargs.to_json_string())  ...

[View in documentation](test_processing_omdet_turbo.py_docs.md)

### `tokenizer_add_kwargs`

Occurrences: 2

Context: ...   processor.save_pretrained(tmpdir)              tokenizer_add_kwargs = self.get_tokenizer(bos_token="(BOS)", eos_token...

[View in documentation](test_processing_omdet_turbo.py_docs.md)

### `torch`

Occurrences: 10

Context: ....12, 57.375]  if is_torch_available():     import torch      from transformers.models.omdet_turbo.modelin...

[View in documentation](test_processing_omdet_turbo.py_docs.md)

### `transformers`

Occurrences: 5

Context: ...ort tempfile import unittest  import pytest  from transformers import AutoProcessor, CLIPTokenizerFast, OmDetTur...

[View in documentation](test_processing_omdet_turbo.py_docs.md)

### `transformers.models.omdet_turbo.modeling_omdet_turbo`

Occurrences: 1

Context: ... is_torch_available():     import torch      from transformers.models.omdet_turbo.modeling_omdet_turbo import OmDetTurboObjectDetectionOutput  if is_vis...

[View in documentation](test_processing_omdet_turbo.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...ssor, CLIPTokenizerFast, OmDetTurboProcessor from transformers.testing_utils import require_torch, require_vision from transfo...

[View in documentation](test_processing_omdet_turbo.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...g_utils import require_torch, require_vision from transformers.utils import is_torch_available, is_vision_available  f...

[View in documentation](test_processing_omdet_turbo.py_docs.md)

### `unittest`

Occurrences: 2

Context: ...e License.   import shutil import tempfile import unittest  import pytest  from transformers import AutoProc...

[View in documentation](test_processing_omdet_turbo.py_docs.md)

