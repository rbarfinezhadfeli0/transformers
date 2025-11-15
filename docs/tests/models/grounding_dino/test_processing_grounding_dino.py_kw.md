# Keywords: test_processing_grounding_dino.py

**File**: `tests/models/grounding_dino/test_processing_grounding_dino.py`
**Keywords extracted**: 129

---

## Keyword Index

### `BertTokenizer`

Occurrences: 7

Context: ...unittest  import pytest  from transformers import BertTokenizer, BertTokenizerFast, GroundingDinoProcessor from t...

[View in documentation](test_processing_grounding_dino.py_docs.md)

### `BertTokenizerFast`

Occurrences: 4

Context: ...t pytest  from transformers import BertTokenizer, BertTokenizerFast, GroundingDinoProcessor from transformers.models....

[View in documentation](test_processing_grounding_dino.py_docs.md)

### `GroundingDino`

Occurrences: 6

Context: ....CLIPProcessorTest.get_image_processor with CLIP->GroundingDino     def get_image_processor(cls, **kwargs):      ...

[View in documentation](test_processing_grounding_dino.py_docs.md)

### `GroundingDinoImageProcessor`

Occurrences: 7

Context: ..._vision_available():     from transformers import GroundingDinoImageProcessor   @require_torch @require_vision class GroundingD...

[View in documentation](test_processing_grounding_dino.py_docs.md)

### `GroundingDinoObjectDetectionOutput`

Occurrences: 2

Context: ...els.grounding_dino.modeling_grounding_dino import GroundingDinoObjectDetectionOutput  if is_vision_available():     from transformers ...

[View in documentation](test_processing_grounding_dino.py_docs.md)

### `GroundingDinoProcessor`

Occurrences: 15

Context: ...sformers import BertTokenizer, BertTokenizerFast, GroundingDinoProcessor from transformers.models.bert.tokenization_bert i...

[View in documentation](test_processing_grounding_dino.py_docs.md)

### `GroundingDinoProcessorTest`

Occurrences: 1

Context: ...eProcessor   @require_torch @require_vision class GroundingDinoProcessorTest(ProcessorTesterMixin, unittest.TestCase):     fro...

[View in documentation](test_processing_grounding_dino.py_docs.md)

### `GroundingDinoTokenizer`

Occurrences: 2

Context: ..._load_pretrained_default with CLIP->GroundingDino,GroundingDinoTokenizer->BertTokenizer     def test_save_load_pretrained_...

[View in documentation](test_processing_grounding_dino.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_processing_grounding_dino.py_docs.md)

### `ProcessorTesterMixin`

Occurrences: 2

Context: ..._available  from ...test_processing_common import ProcessorTesterMixin   if is_torch_available():     import torch      ...

[View in documentation](test_processing_grounding_dino.py_docs.md)

### `TemporaryDirectory`

Occurrences: 2

Context: ...self.get_image_processor()          with tempfile.TemporaryDirectory() as tmpdir:             processor_slow = Groundi...

[View in documentation](test_processing_grounding_dino.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...gDinoProcessorTest(ProcessorTesterMixin, unittest.TestCase):     from_pretrained_id = "IDEA-Research/groundi...

[View in documentation](test_processing_grounding_dino.py_docs.md)

### `VOCAB_FILES_NAMES`

Occurrences: 2

Context: ...transformers.models.bert.tokenization_bert import VOCAB_FILES_NAMES from transformers.testing_utils import require_to...

[View in documentation](test_processing_grounding_dino.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...els          if batch_size < 1:             raise ValueError("batch_size must be greater than 0")          if ...

[View in documentation](test_processing_grounding_dino.py_docs.md)

### `assert_close`

Occurrences: 2

Context: ...2, 0.7222, 0.6829, 0.7220])         torch.testing.assert_close(post_processed[0]["scores"], expected_scores, rto...

[View in documentation](test_processing_grounding_dino.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ...(inputs.keys()), {"input_ids", "token_type_ids", "attention_mask", "pixel_values", "pixel_mask"}         )        ...

[View in documentation](test_processing_grounding_dino.py_docs.md)

### `batch_decode`

Occurrences: 2

Context: ... 1, 8, 9]]          decoded_processor = processor.batch_decode(predicted_ids)         decoded_tok = tokenizer.ba...

[View in documentation](test_processing_grounding_dino.py_docs.md)

### `batch_size`

Occurrences: 13

Context: ...ssor.save_pretrained(cls.tmpdirname)          cls.batch_size = 7         cls.num_queries = 5         cls.embed...

[View in documentation](test_processing_grounding_dino.py_docs.md)

### `bos_token`

Occurrences: 2

Context: ...dd_kwargs = BertTokenizer.from_pretrained(tmpdir, bos_token="(BOS)", eos_token="(EOS)")             image_pro...

[View in documentation](test_processing_grounding_dino.py_docs.md)

### `decoded_processor`

Occurrences: 2

Context: ..., 5, 8, 1, 0, 8], [3, 4, 3, 1, 1, 8, 9]]          decoded_processor = processor.batch_decode(predicted_ids)         d...

[View in documentation](test_processing_grounding_dino.py_docs.md)

### `decoded_tok`

Occurrences: 2

Context: ...r = processor.batch_decode(predicted_ids)         decoded_tok = tokenizer.batch_decode(predicted_ids)          ...

[View in documentation](test_processing_grounding_dino.py_docs.md)

### `do_normalize`

Occurrences: 3

Context: ...o_resize=True,             size=None,             do_normalize=True,             image_mean=[0.5, 0.5, 0.5],    ...

[View in documentation](test_processing_grounding_dino.py_docs.md)

### `do_pad`

Occurrences: 1

Context: ...,             rescale_factor=1 / 255,             do_pad=True,         )         tokenizer = BertTokenizer...

[View in documentation](test_processing_grounding_dino.py_docs.md)

### `do_rescale`

Occurrences: 1

Context: ...           image_std=[0.5, 0.5, 0.5],             do_rescale=True,             rescale_factor=1 / 255,        ...

[View in documentation](test_processing_grounding_dino.py_docs.md)

### `do_resize`

Occurrences: 1

Context: ...cessor = GroundingDinoImageProcessor(             do_resize=True,             size=None,             do_norma...

[View in documentation](test_processing_grounding_dino.py_docs.md)

### `embed_dim`

Occurrences: 2

Context: ..._size = 7         cls.num_queries = 5         cls.embed_dim = 5         cls.seq_length = 5      def prepare_t...

[View in documentation](test_processing_grounding_dino.py_docs.md)

### `encoded_processor`

Occurrences: 2

Context: ...ssor)          input_str = "lower newer"          encoded_processor = processor(text=input_str)          encoded_tok ...

[View in documentation](test_processing_grounding_dino.py_docs.md)

### `encoded_tok`

Occurrences: 3

Context: ...ed_processor = processor(text=input_str)          encoded_tok = tokenizer(input_str)          for key in encode...

[View in documentation](test_processing_grounding_dino.py_docs.md)

### `eos_token`

Occurrences: 2

Context: ...enizer.from_pretrained(tmpdir, bos_token="(BOS)", eos_token="(EOS)")             image_processor_add_kwargs =...

[View in documentation](test_processing_grounding_dino.py_docs.md)

### `expected_box_slice`

Occurrences: 2

Context: ..., expected_scores, rtol=1e-4, atol=1e-4)          expected_box_slice = torch.tensor([0.6908, 0.4354, 1.0737, 1.3947]) ...

[View in documentation](test_processing_grounding_dino.py_docs.md)

### `expected_scores`

Occurrences: 2

Context: ...0]["scores"].shape, (self.num_queries,))          expected_scores = torch.tensor([0.7050, 0.7222, 0.7222, 0.6829, 0...

[View in documentation](test_processing_grounding_dino.py_docs.md)

### `formatted_labels`

Occurrences: 4

Context: ...irname)          # check for single input         formatted_labels = "a cat. a remote control."         labels = ["a...

[View in documentation](test_processing_grounding_dino.py_docs.md)

### `from_pretrained`

Occurrences: 10

Context: ...True,         )         tokenizer = BertTokenizer.from_pretrained(cls.from_pretrained_id)          processor = Grou...

[View in documentation](test_processing_grounding_dino.py_docs.md)

### `from_pretrained_id`

Occurrences: 2

Context: ...est(ProcessorTesterMixin, unittest.TestCase):     from_pretrained_id = "IDEA-Research/grounding-dino-base"     process...

[View in documentation](test_processing_grounding_dino.py_docs.md)

### `get_fake_grounding_dino_input_ids`

Occurrences: 2

Context: ...ries, self.embed_dim),             input_ids=self.get_fake_grounding_dino_input_ids(),         )      def get_fake_grounding_dino_inp...

[View in documentation](test_processing_grounding_dino.py_docs.md)

### `get_fake_grounding_dino_output`

Occurrences: 2

Context: ...tree(cls.tmpdirname, ignore_errors=True)      def get_fake_grounding_dino_output(self):         torch.manual_seed(42)         retu...

[View in documentation](test_processing_grounding_dino.py_docs.md)

### `get_image_processor`

Occurrences: 9

Context: ...odels.clip.test_processing_clip.CLIPProcessorTest.get_image_processor with CLIP->GroundingDino     def get_image_proces...

[View in documentation](test_processing_grounding_dino.py_docs.md)

### `get_processor`

Occurrences: 1

Context: ...ave to be nested as well         processor = self.get_processor()          text = self.prepare_text_inputs(batch_...

[View in documentation](test_processing_grounding_dino.py_docs.md)

### `get_rust_tokenizer`

Occurrences: 3

Context: ...odels.clip.test_processing_clip.CLIPProcessorTest.get_rust_tokenizer with CLIP->Bert     def get_rust_tokenizer(cls, *...

[View in documentation](test_processing_grounding_dino.py_docs.md)

### `get_tokenizer`

Occurrences: 9

Context: ...odels.clip.test_processing_clip.CLIPProcessorTest.get_tokenizer with CLIP->Bert     def get_tokenizer(cls, **kwar...

[View in documentation](test_processing_grounding_dino.py_docs.md)

### `get_vocab`

Occurrences: 8

Context: ...        self.assertEqual(processor_slow.tokenizer.get_vocab(), tokenizer_slow.get_vocab())         self.asser...

[View in documentation](test_processing_grounding_dino.py_docs.md)

### `grounding_dino`

Occurrences: 1

Context: ...):     import torch      from transformers.models.grounding_dino.modeling_grounding_dino import GroundingDinoObjec...

[View in documentation](test_processing_grounding_dino.py_docs.md)

### `grounding_dino_output`

Occurrences: 2

Context: ...enizer, image_processor=image_processor)          grounding_dino_output = self.get_fake_grounding_dino_output()          ...

[View in documentation](test_processing_grounding_dino.py_docs.md)

### `ignore_errors`

Occurrences: 1

Context: ...Class(cls):         shutil.rmtree(cls.tmpdirname, ignore_errors=True)      def get_fake_grounding_dino_output(sel...

[View in documentation](test_processing_grounding_dino.py_docs.md)

### `image_input`

Occurrences: 5

Context: ...enizer, image_processor=image_processor)          image_input = self.prepare_image_inputs()          input_imag...

[View in documentation](test_processing_grounding_dino.py_docs.md)

### `image_inputs`

Occurrences: 2

Context: ..._inputs(batch_size=3, modalities="image")         image_inputs = self.prepare_image_inputs(batch_size=3)        ...

[View in documentation](test_processing_grounding_dino.py_docs.md)

### `image_inputs_nested`

Occurrences: 4

Context: ... # Call with nested list of vision inputs         image_inputs_nested = [[image] if not isinstance(image, list) else im...

[View in documentation](test_processing_grounding_dino.py_docs.md)

### `image_mean`

Occurrences: 1

Context: ...=None,             do_normalize=True,             image_mean=[0.5, 0.5, 0.5],             image_std=[0.5, 0.5,...

[View in documentation](test_processing_grounding_dino.py_docs.md)

### `image_processor`

Occurrences: 32

Context: ....join([x + "\n" for x in vocab_tokens]))          image_processor = GroundingDinoImageProcessor(             do_res...

[View in documentation](test_processing_grounding_dino.py_docs.md)

### `image_processor_add_kwargs`

Occurrences: 2

Context: ...bos_token="(BOS)", eos_token="(EOS)")             image_processor_add_kwargs = GroundingDinoImageProcessor.from_pretrained(   ...

[View in documentation](test_processing_grounding_dino.py_docs.md)

### `image_std`

Occurrences: 1

Context: ...          image_mean=[0.5, 0.5, 0.5],             image_std=[0.5, 0.5, 0.5],             do_rescale=True,    ...

[View in documentation](test_processing_grounding_dino.py_docs.md)

### `input_ids`

Occurrences: 12

Context: ...e, self.num_queries, self.embed_dim),             input_ids=self.get_fake_grounding_dino_input_ids(),        ...

[View in documentation](test_processing_grounding_dino.py_docs.md)

### `input_image_proc`

Occurrences: 3

Context: ...mage_input = self.prepare_image_inputs()          input_image_proc = image_processor(image_input, return_tensors="np...

[View in documentation](test_processing_grounding_dino.py_docs.md)

### `input_processor`

Occurrences: 2

Context: ...ocessor(image_input, return_tensors="np")         input_processor = processor(images=image_input, return_tensors="n...

[View in documentation](test_processing_grounding_dino.py_docs.md)

### `input_str`

Occurrences: 5

Context: ...enizer, image_processor=image_processor)          input_str = "lower newer"          encoded_processor = proc...

[View in documentation](test_processing_grounding_dino.py_docs.md)

### `inputs_dict_nested`

Occurrences: 2

Context: ...st) else image for image in image_inputs]         inputs_dict_nested = {"text": text, "images": image_inputs_nested}  ...

[View in documentation](test_processing_grounding_dino.py_docs.md)

### `inputs_dict_no_vision`

Occurrences: 2

Context: ...sted[0] = []         text[0] = plain_text         inputs_dict_no_vision = {"text": text, "images": image_inputs_nested}  ...

[View in documentation](test_processing_grounding_dino.py_docs.md)

### `inputs_nested`

Occurrences: 2

Context: ...xt": text, "images": image_inputs_nested}         inputs_nested = processor(**inputs_dict_no_vision, **processing...

[View in documentation](test_processing_grounding_dino.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...ch, require_vision from transformers.utils import is_torch_available, is_vision_available  from ...test_processing_com...

[View in documentation](test_processing_grounding_dino.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...rom transformers.utils import is_torch_available, is_vision_available  from ...test_processing_common import ProcessorT...

[View in documentation](test_processing_grounding_dino.py_docs.md)

### `labels_longer`

Occurrences: 2

Context: ...     labels = ["a cat", "remote control"]         labels_longer = ["a person", "a car", "a dog", "a cat"]        ...

[View in documentation](test_processing_grounding_dino.py_docs.md)

### `manual_seed`

Occurrences: 1

Context: ...t_fake_grounding_dino_output(self):         torch.manual_seed(42)         return GroundingDinoObjectDetectionOu...

[View in documentation](test_processing_grounding_dino.py_docs.md)

### `modeling_grounding_dino`

Occurrences: 1

Context: ...orch      from transformers.models.grounding_dino.modeling_grounding_dino import GroundingDinoObjectDetectionOutput  if is_...

[View in documentation](test_processing_grounding_dino.py_docs.md)

### `num_queries`

Occurrences: 5

Context: ...pdirname)          cls.batch_size = 7         cls.num_queries = 5         cls.embed_dim = 5         cls.seq_len...

[View in documentation](test_processing_grounding_dino.py_docs.md)

### `padding_value`

Occurrences: 2

Context: ...ined(                 tmpdir, do_normalize=False, padding_value=1.0             )              processor = Ground...

[View in documentation](test_processing_grounding_dino.py_docs.md)

### `pixel_mask`

Occurrences: 1

Context: ...ken_type_ids", "attention_mask", "pixel_values", "pixel_mask"}         )          # test if it raises when no ...

[View in documentation](test_processing_grounding_dino.py_docs.md)

### `pixel_values`

Occurrences: 1

Context: ..."input_ids", "token_type_ids", "attention_mask", "pixel_values", "pixel_mask"}         )          # test if it r...

[View in documentation](test_processing_grounding_dino.py_docs.md)

### `plain_text`

Occurrences: 2

Context: ...e samples with no associated vision input         plain_text = ["lower newer"]         image_inputs_nested[0] ...

[View in documentation](test_processing_grounding_dino.py_docs.md)

### `post_process_grounded_object_detection`

Occurrences: 1

Context: ...dino_output()          post_processed = processor.post_process_grounded_object_detection(grounding_dino_output)          self.assertEqual(...

[View in documentation](test_processing_grounding_dino.py_docs.md)

### `post_processed`

Occurrences: 7

Context: ... = self.get_fake_grounding_dino_output()          post_processed = processor.post_process_grounded_object_detectio...

[View in documentation](test_processing_grounding_dino.py_docs.md)

### `pred_boxes`

Occurrences: 1

Context: ...n GroundingDinoObjectDetectionOutput(             pred_boxes=torch.rand(self.batch_size, self.num_queries, 4),...

[View in documentation](test_processing_grounding_dino.py_docs.md)

### `predicted_ids`

Occurrences: 3

Context: ...enizer, image_processor=image_processor)          predicted_ids = [[1, 4, 5, 8, 1, 0, 8], [3, 4, 3, 1, 1, 8, 9]] ...

[View in documentation](test_processing_grounding_dino.py_docs.md)

### `prepare_image_inputs`

Occurrences: 3

Context: ...ssor=image_processor)          image_input = self.prepare_image_inputs()          input_image_proc = image_processor(ima...

[View in documentation](test_processing_grounding_dino.py_docs.md)

### `prepare_text_inputs`

Occurrences: 2

Context: ...embed_dim = 5         cls.seq_length = 5      def prepare_text_inputs(self, batch_size: int | None = None, **kwargs):  ...

[View in documentation](test_processing_grounding_dino.py_docs.md)

### `processing_kwargs`

Occurrences: 3

Context: ...= self.prepare_image_inputs(batch_size=3)         processing_kwargs = {"return_tensors": "pt", "padding": True}      ...

[View in documentation](test_processing_grounding_dino.py_docs.md)

### `processor_class`

Occurrences: 1

Context: ...ined_id = "IDEA-Research/grounding-dino-base"     processor_class = GroundingDinoProcessor      @classmethod     de...

[View in documentation](test_processing_grounding_dino.py_docs.md)

### `processor_fast`

Occurrences: 7

Context: ...m_pretrained(tmpdir, use_fast=False)              processor_fast = GroundingDinoProcessor(tokenizer=tokenizer_fast...

[View in documentation](test_processing_grounding_dino.py_docs.md)

### `processor_slow`

Occurrences: 7

Context: ...pfile.TemporaryDirectory() as tmpdir:             processor_slow = GroundingDinoProcessor(tokenizer=tokenizer_slow...

[View in documentation](test_processing_grounding_dino.py_docs.md)

### `pytest`

Occurrences: 2

Context: ...rt shutil import tempfile import unittest  import pytest  from transformers import BertTokenizer, BertToke...

[View in documentation](test_processing_grounding_dino.py_docs.md)

### `require_torch`

Occurrences: 2

Context: ...ILES_NAMES from transformers.testing_utils import require_torch, require_vision from transformers.utils import is...

[View in documentation](test_processing_grounding_dino.py_docs.md)

### `require_vision`

Occurrences: 2

Context: ... transformers.testing_utils import require_torch, require_vision from transformers.utils import is_torch_available...

[View in documentation](test_processing_grounding_dino.py_docs.md)

### `rescale_factor`

Occurrences: 1

Context: ...5, 0.5],             do_rescale=True,             rescale_factor=1 / 255,             do_pad=True,         )      ...

[View in documentation](test_processing_grounding_dino.py_docs.md)

### `return_tensors`

Occurrences: 7

Context: ...  input_image_proc = image_processor(image_input, return_tensors="np")         input_processor = processor(images=...

[View in documentation](test_processing_grounding_dino.py_docs.md)

### `save_pretrained`

Occurrences: 4

Context: ...or(image_processor, tokenizer)          processor.save_pretrained(cls.tmpdirname)          cls.batch_size = 7      ...

[View in documentation](test_processing_grounding_dino.py_docs.md)

### `seq_length`

Occurrences: 1

Context: ...queries = 5         cls.embed_dim = 5         cls.seq_length = 5      def prepare_text_inputs(self, batch_size...

[View in documentation](test_processing_grounding_dino.py_docs.md)

### `setUpClass`

Occurrences: 1

Context: ... GroundingDinoProcessor      @classmethod     def setUpClass(cls):         cls.tmpdirname = tempfile.mkdtemp()...

[View in documentation](test_processing_grounding_dino.py_docs.md)

### `shutil`

Occurrences: 2

Context: ... limitations under the License.  import os import shutil import tempfile import unittest  import pytest  f...

[View in documentation](test_processing_grounding_dino.py_docs.md)

### `tearDownClass`

Occurrences: 1

Context: ...s.tmpdirname, **kwargs)      @classmethod     def tearDownClass(cls):         shutil.rmtree(cls.tmpdirname, ignor...

[View in documentation](test_processing_grounding_dino.py_docs.md)

### `tempfile`

Occurrences: 4

Context: ...nder the License.  import os import shutil import tempfile import unittest  import pytest  from transformers...

[View in documentation](test_processing_grounding_dino.py_docs.md)

### `test_image_processor`

Occurrences: 2

Context: ...odels.clip.test_processing_clip.CLIPProcessorTest.test_image_processor with CLIP->GroundingDino     def test_image_proce...

[View in documentation](test_processing_grounding_dino.py_docs.md)

### `test_post_process_grounded_object_detection`

Occurrences: 1

Context: ...ck([input_ids] * self.batch_size, dim=0)      def test_post_process_grounded_object_detection(self):         image_processor = self.get_image_p...

[View in documentation](test_processing_grounding_dino.py_docs.md)

### `test_processing_clip`

Occurrences: 8

Context: ... @classmethod     # Copied from tests.models.clip.test_processing_clip.CLIPProcessorTest.get_tokenizer with CLIP->Bert  ...

[View in documentation](test_processing_grounding_dino.py_docs.md)

### `test_processing_common`

Occurrences: 1

Context: ... is_torch_available, is_vision_available  from ...test_processing_common import ProcessorTesterMixin   if is_torch_availab...

[View in documentation](test_processing_grounding_dino.py_docs.md)

### `test_processor`

Occurrences: 1

Context: ...ncoded_tok[key], encoded_processor[key])      def test_processor(self):         image_processor = self.get_image_p...

[View in documentation](test_processing_grounding_dino.py_docs.md)

### `test_processor_text_has_no_visual`

Occurrences: 1

Context: ...]} != {inputs2['input_ids']}",         )      def test_processor_text_has_no_visual(self):         # Overwritten: text inputs have to...

[View in documentation](test_processing_grounding_dino.py_docs.md)

### `test_save_load_pretrained_additional_features`

Occurrences: 2

Context: ...odels.clip.test_processing_clip.CLIPProcessorTest.test_save_load_pretrained_additional_features with CLIP->GroundingDino,GroundingDinoTokenizer->...

[View in documentation](test_processing_grounding_dino.py_docs.md)

### `test_save_load_pretrained_default`

Occurrences: 2

Context: ...odels.clip.test_processing_clip.CLIPProcessorTest.test_save_load_pretrained_default with CLIP->GroundingDino,GroundingDinoTokenizer->...

[View in documentation](test_processing_grounding_dino.py_docs.md)

### `test_text_preprocessing_equivalence`

Occurrences: 1

Context: ...istEqual(decoded_tok, decoded_processor)      def test_text_preprocessing_equivalence(self):         processor = GroundingDinoProcessor...

[View in documentation](test_processing_grounding_dino.py_docs.md)

### `test_tokenizer`

Occurrences: 2

Context: ...odels.clip.test_processing_clip.CLIPProcessorTest.test_tokenizer with CLIP->GroundingDino     def test_tokenizer(s...

[View in documentation](test_processing_grounding_dino.py_docs.md)

### `test_tokenizer_decode`

Occurrences: 2

Context: ...odels.clip.test_processing_clip.CLIPProcessorTest.test_tokenizer_decode with CLIP->GroundingDino     def test_tokenizer_d...

[View in documentation](test_processing_grounding_dino.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...n_bert import VOCAB_FILES_NAMES from transformers.testing_utils import require_torch, require_vision from transfo...

[View in documentation](test_processing_grounding_dino.py_docs.md)

### `tests.models.clip.test_processing_clip.CLIPProcessorTest.get_image_processor`

Occurrences: 1

Context: ...me, **kwargs)      @classmethod     # Copied from tests.models.clip.test_processing_clip.CLIPProcessorTest.get_image_processor with CLIP->GroundingDino     def get_image_proces...

[View in documentation](test_processing_grounding_dino.py_docs.md)

### `tests.models.clip.test_processing_clip.CLIPProcessorTest.get_rust_tokenizer`

Occurrences: 1

Context: ...me, **kwargs)      @classmethod     # Copied from tests.models.clip.test_processing_clip.CLIPProcessorTest.get_rust_tokenizer with CLIP->Bert     def get_rust_tokenizer(cls, *...

[View in documentation](test_processing_grounding_dino.py_docs.md)

### `tests.models.clip.test_processing_clip.CLIPProcessorTest.get_tokenizer`

Occurrences: 1

Context: ...tch_size - 2)      @classmethod     # Copied from tests.models.clip.test_processing_clip.CLIPProcessorTest.get_tokenizer with CLIP->Bert     def get_tokenizer(cls, **kwar...

[View in documentation](test_processing_grounding_dino.py_docs.md)

### `tests.models.clip.test_processing_clip.CLIPProcessorTest.test_image_processor`

Occurrences: 1

Context: ..., GroundingDinoImageProcessor)      # Copied from tests.models.clip.test_processing_clip.CLIPProcessorTest.test_image_processor with CLIP->GroundingDino     def test_image_proce...

[View in documentation](test_processing_grounding_dino.py_docs.md)

### `tests.models.clip.test_processing_clip.CLIPProcessorTest.test_save_load_pretrained_additional_features`

Occurrences: 1

Context: ..., GroundingDinoImageProcessor)      # Copied from tests.models.clip.test_processing_clip.CLIPProcessorTest.test_save_load_pretrained_additional_features with CLIP->GroundingDino,GroundingDinoTokenizer->...

[View in documentation](test_processing_grounding_dino.py_docs.md)

### `tests.models.clip.test_processing_clip.CLIPProcessorTest.test_save_load_pretrained_default`

Occurrences: 1

Context: ...x_slice, rtol=1e-4, atol=1e-4)      # Copied from tests.models.clip.test_processing_clip.CLIPProcessorTest.test_save_load_pretrained_default with CLIP->GroundingDino,GroundingDinoTokenizer->...

[View in documentation](test_processing_grounding_dino.py_docs.md)

### `tests.models.clip.test_processing_clip.CLIPProcessorTest.test_tokenizer`

Occurrences: 1

Context: ...cessor[key].sum(), delta=1e-2)      # Copied from tests.models.clip.test_processing_clip.CLIPProcessorTest.test_tokenizer with CLIP->GroundingDino     def test_tokenizer(s...

[View in documentation](test_processing_grounding_dino.py_docs.md)

### `tests.models.clip.test_processing_clip.CLIPProcessorTest.test_tokenizer_decode`

Occurrences: 1

Context: ...rror):             processor()      # Copied from tests.models.clip.test_processing_clip.CLIPProcessorTest.test_tokenizer_decode with CLIP->GroundingDino     def test_tokenizer_d...

[View in documentation](test_processing_grounding_dino.py_docs.md)

### `text_input_name`

Occurrences: 3

Context: ...**processing_kwargs)         self.assertTrue(self.text_input_name in inputs)          # Call with one of the sample...

[View in documentation](test_processing_grounding_dino.py_docs.md)

### `text_labels`

Occurrences: 1

Context: ...t(post_processed[0].keys()), ["scores", "boxes", "text_labels", "labels"])         self.assertEqual(post_proces...

[View in documentation](test_processing_grounding_dino.py_docs.md)

### `to_json_string`

Occurrences: 6

Context: ...  self.assertEqual(processor_slow.image_processor.to_json_string(), image_processor.to_json_string())         self...

[View in documentation](test_processing_grounding_dino.py_docs.md)

### `token_type_ids`

Occurrences: 1

Context: ...l(             set(inputs.keys()), {"input_ids", "token_type_ids", "attention_mask", "pixel_values", "pixel_mask"}...

[View in documentation](test_processing_grounding_dino.py_docs.md)

### `tokenization_bert`

Occurrences: 1

Context: ...undingDinoProcessor from transformers.models.bert.tokenization_bert import VOCAB_FILES_NAMES from transformers.testin...

[View in documentation](test_processing_grounding_dino.py_docs.md)

### `tokenizer_add_kwargs`

Occurrences: 2

Context: ...   processor.save_pretrained(tmpdir)              tokenizer_add_kwargs = BertTokenizer.from_pretrained(tmpdir, bos_token...

[View in documentation](test_processing_grounding_dino.py_docs.md)

### `tokenizer_fast`

Occurrences: 4

Context: ...    tokenizer_slow = self.get_tokenizer()         tokenizer_fast = self.get_rust_tokenizer()         image_process...

[View in documentation](test_processing_grounding_dino.py_docs.md)

### `tokenizer_slow`

Occurrences: 4

Context: ... test_save_load_pretrained_default(self):         tokenizer_slow = self.get_tokenizer()         tokenizer_fast = s...

[View in documentation](test_processing_grounding_dino.py_docs.md)

### `torch`

Occurrences: 12

Context: ...TesterMixin   if is_torch_available():     import torch      from transformers.models.grounding_dino.mode...

[View in documentation](test_processing_grounding_dino.py_docs.md)

### `transformers`

Occurrences: 6

Context: ...ort tempfile import unittest  import pytest  from transformers import BertTokenizer, BertTokenizerFast, Groundin...

[View in documentation](test_processing_grounding_dino.py_docs.md)

### `transformers.models.bert.tokenization_bert`

Occurrences: 1

Context: ...r, BertTokenizerFast, GroundingDinoProcessor from transformers.models.bert.tokenization_bert import VOCAB_FILES_NAMES from transformers.testin...

[View in documentation](test_processing_grounding_dino.py_docs.md)

### `transformers.models.grounding_dino.modeling_grounding_dino`

Occurrences: 1

Context: ... is_torch_available():     import torch      from transformers.models.grounding_dino.modeling_grounding_dino import GroundingDinoObjectDetectionOutput  if is_...

[View in documentation](test_processing_grounding_dino.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...t.tokenization_bert import VOCAB_FILES_NAMES from transformers.testing_utils import require_torch, require_vision from transfo...

[View in documentation](test_processing_grounding_dino.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...g_utils import require_torch, require_vision from transformers.utils import is_torch_available, is_vision_available  f...

[View in documentation](test_processing_grounding_dino.py_docs.md)

### `unittest`

Occurrences: 2

Context: ....  import os import shutil import tempfile import unittest  import pytest  from transformers import BertToke...

[View in documentation](test_processing_grounding_dino.py_docs.md)

### `use_fast`

Occurrences: 1

Context: ... = GroundingDinoProcessor.from_pretrained(tmpdir, use_fast=False)              processor_fast = GroundingDin...

[View in documentation](test_processing_grounding_dino.py_docs.md)

### `vocab_file`

Occurrences: 3

Context: ...ing",",","low","lowest"]  # fmt: skip         cls.vocab_file = os.path.join(cls.tmpdirname, VOCAB_FILES_NAMES[...

[View in documentation](test_processing_grounding_dino.py_docs.md)

### `vocab_tokens`

Occurrences: 2

Context: ...     cls.tmpdirname = tempfile.mkdtemp()          vocab_tokens = ["[UNK]","[CLS]","[SEP]","[PAD]","[MASK]","want...

[View in documentation](test_processing_grounding_dino.py_docs.md)

### `vocab_writer`

Occurrences: 2

Context: ...th open(cls.vocab_file, "w", encoding="utf-8") as vocab_writer:             vocab_writer.write("".join([x + "\n"...

[View in documentation](test_processing_grounding_dino.py_docs.md)

