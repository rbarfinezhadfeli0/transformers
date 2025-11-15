# Keywords: test_processing_pix2struct.py

**File**: `tests/models/pix2struct/test_processing_pix2struct.py`
**Keywords extracted**: 89

---

## Keyword Index

### `AutoProcessor`

Occurrences: 3

Context: ...ailable():     from transformers import (         AutoProcessor,         Pix2StructImageProcessor,         Pix2St...

[View in documentation](test_processing_pix2struct.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2023 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_processing_pix2struct.py_docs.md)

### `Pix2StructProcessorTest`

Occurrences: 1

Context: ...zer,     )   @require_vision @require_torch class Pix2StructProcessorTest(ProcessorTesterMixin, unittest.TestCase):     pro...

[View in documentation](test_processing_pix2struct.py_docs.md)

### `PreTrainedTokenizerFast`

Occurrences: 2

Context: ...geProcessor,         Pix2StructProcessor,         PreTrainedTokenizerFast,         T5Tokenizer,     )   @require_vision @re...

[View in documentation](test_processing_pix2struct.py_docs.md)

### `ProcessorTesterMixin`

Occurrences: 2

Context: ..._available  from ...test_processing_common import ProcessorTesterMixin   if is_vision_available():     from transformers...

[View in documentation](test_processing_pix2struct.py_docs.md)

### `TemporaryDirectory`

Occurrences: 1

Context: ..._additional_features(self):         with tempfile.TemporaryDirectory() as tmpdir:             processor = Pix2StructPr...

[View in documentation](test_processing_pix2struct.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...tructProcessorTest(ProcessorTesterMixin, unittest.TestCase):     processor_class = Pix2StructProcessor     t...

[View in documentation](test_processing_pix2struct.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...hen no input is passed         with pytest.raises(ValueError):             processor()      def test_processor...

[View in documentation](test_processing_pix2struct.py_docs.md)

### `add_special_tokens`

Occurrences: 1

Context: ...tokenizer(input_str, return_token_type_ids=False, add_special_tokens=True)          for key in encoded_tok:           ...

[View in documentation](test_processing_pix2struct.py_docs.md)

### `all_kwargs`

Occurrences: 4

Context: ...    # Define the kwargs for each modality         all_kwargs = {             "common_kwargs": {"return_tensors...

[View in documentation](test_processing_pix2struct.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ...      list(inputs.keys()), ["flattened_patches", "attention_mask", "decoder_attention_mask", "decoder_input_ids"] ...

[View in documentation](test_processing_pix2struct.py_docs.md)

### `batch_decode`

Occurrences: 2

Context: ... 1, 8, 9]]          decoded_processor = processor.batch_decode(predicted_ids)         decoded_tok = tokenizer.ba...

[View in documentation](test_processing_pix2struct.py_docs.md)

### `batch_size`

Occurrences: 2

Context: ...or)          input_str = self.prepare_text_inputs(batch_size=2)         image_input = self.prepare_image_input...

[View in documentation](test_processing_pix2struct.py_docs.md)

### `bos_token`

Occurrences: 2

Context: ...        tokenizer_add_kwargs = self.get_tokenizer(bos_token="(BOS)", eos_token="(EOS)")             image_pro...

[View in documentation](test_processing_pix2struct.py_docs.md)

### `common_kwargs`

Occurrences: 2

Context: ...each modality         all_kwargs = {             "common_kwargs": {"return_tensors": "pt"},             "images_k...

[View in documentation](test_processing_pix2struct.py_docs.md)

### `decoded_processor`

Occurrences: 2

Context: ..., 5, 8, 1, 0, 8], [3, 4, 3, 1, 1, 8, 9]]          decoded_processor = processor.batch_decode(predicted_ids)         d...

[View in documentation](test_processing_pix2struct.py_docs.md)

### `decoded_tok`

Occurrences: 2

Context: ...r = processor.batch_decode(predicted_ids)         decoded_tok = tokenizer.batch_decode(predicted_ids)          ...

[View in documentation](test_processing_pix2struct.py_docs.md)

### `decoder_attention_mask`

Occurrences: 1

Context: ...keys()), ["flattened_patches", "attention_mask", "decoder_attention_mask", "decoder_input_ids"]         )          # test ...

[View in documentation](test_processing_pix2struct.py_docs.md)

### `decoder_input_ids`

Occurrences: 10

Context: ...lass = Pix2StructProcessor     text_input_name = "decoder_input_ids"     images_input_name = "flattened_patches"     ...

[View in documentation](test_processing_pix2struct.py_docs.md)

### `do_normalize`

Occurrences: 2

Context: ...e_processor_add_kwargs = self.get_image_processor(do_normalize=False, padding_value=1.0)              processor ...

[View in documentation](test_processing_pix2struct.py_docs.md)

### `encoded_processor`

Occurrences: 2

Context: ...  input_str = self.prepare_text_inputs()          encoded_processor = processor(text=input_str)          encoded_tok ...

[View in documentation](test_processing_pix2struct.py_docs.md)

### `encoded_tok`

Occurrences: 3

Context: ...ed_processor = processor(text=input_str)          encoded_tok = tokenizer(input_str, return_token_type_ids=Fals...

[View in documentation](test_processing_pix2struct.py_docs.md)

### `eos_token`

Occurrences: 2

Context: ...dd_kwargs = self.get_tokenizer(bos_token="(BOS)", eos_token="(EOS)")             image_processor_add_kwargs =...

[View in documentation](test_processing_pix2struct.py_docs.md)

### `expected_hidden_size`

Occurrences: 3

Context: ...    max_patches = [512, 1024, 2048, 4096]         expected_hidden_size = [770, 770, 770, 770]         # with text       ...

[View in documentation](test_processing_pix2struct.py_docs.md)

### `flattened_patches`

Occurrences: 14

Context: ...me = "decoder_input_ids"     images_input_name = "flattened_patches"      @classmethod     def setUpClass(cls):      ...

[View in documentation](test_processing_pix2struct.py_docs.md)

### `from_pretrained`

Occurrences: 4

Context: ...tImageProcessor()         tokenizer = T5Tokenizer.from_pretrained("google-t5/t5-small")          processor = Pix2St...

[View in documentation](test_processing_pix2struct.py_docs.md)

### `get_attributes`

Occurrences: 6

Context: ... if "image_processor" not in self.processor_class.get_attributes():             self.skipTest(f"image_processor at...

[View in documentation](test_processing_pix2struct.py_docs.md)

### `get_component`

Occurrences: 12

Context: ...processor_class}")         image_processor = self.get_component("image_processor", max_patches=1024, patch_size={...

[View in documentation](test_processing_pix2struct.py_docs.md)

### `get_image_processor`

Occurrences: 8

Context: ...ned(self.tmpdirname, **kwargs).tokenizer      def get_image_processor(self, **kwargs):         return AutoProcessor.fro...

[View in documentation](test_processing_pix2struct.py_docs.md)

### `get_processor`

Occurrences: 1

Context: ...model_input_names(self):         processor = self.get_processor()          text = self.prepare_text_inputs(modali...

[View in documentation](test_processing_pix2struct.py_docs.md)

### `get_tokenizer`

Occurrences: 8

Context: ...rocessor.save_pretrained(cls.tmpdirname)      def get_tokenizer(self, **kwargs):         return AutoProcessor.fro...

[View in documentation](test_processing_pix2struct.py_docs.md)

### `get_vocab`

Occurrences: 2

Context: ...  )          self.assertEqual(processor.tokenizer.get_vocab(), tokenizer_add_kwargs.get_vocab())         self...

[View in documentation](test_processing_pix2struct.py_docs.md)

### `ignore_errors`

Occurrences: 1

Context: ...Class(cls):         shutil.rmtree(cls.tmpdirname, ignore_errors=True)      def test_save_load_pretrained_addition...

[View in documentation](test_processing_pix2struct.py_docs.md)

### `image_input`

Occurrences: 23

Context: ...enizer, image_processor=image_processor)          image_input = self.prepare_image_inputs()          input_feat...

[View in documentation](test_processing_pix2struct.py_docs.md)

### `image_processor`

Occurrences: 60

Context: ...     cls.tmpdirname = tempfile.mkdtemp()          image_processor = Pix2StructImageProcessor()         tokenizer = ...

[View in documentation](test_processing_pix2struct.py_docs.md)

### `image_processor_add_kwargs`

Occurrences: 2

Context: ...bos_token="(BOS)", eos_token="(EOS)")             image_processor_add_kwargs = self.get_image_processor(do_normalize=False, pa...

[View in documentation](test_processing_pix2struct.py_docs.md)

### `images_input_name`

Occurrences: 1

Context: ...sor     text_input_name = "decoder_input_ids"     images_input_name = "flattened_patches"      @classmethod     def s...

[View in documentation](test_processing_pix2struct.py_docs.md)

### `images_kwargs`

Occurrences: 2

Context: ...n_kwargs": {"return_tensors": "pt"},             "images_kwargs": {"max_patches": 1024},             "text_kwargs...

[View in documentation](test_processing_pix2struct.py_docs.md)

### `input_feat_extract`

Occurrences: 3

Context: ...mage_input = self.prepare_image_inputs()          input_feat_extract = image_processor(image_input, return_tensors="np...

[View in documentation](test_processing_pix2struct.py_docs.md)

### `input_ids`

Occurrences: 4

Context: ...uct processor return "decoder_input_ids" and not "input_ids"         if "image_processor" not in self.process...

[View in documentation](test_processing_pix2struct.py_docs.md)

### `input_processor`

Occurrences: 2

Context: ...ocessor(image_input, return_tensors="np")         input_processor = processor(images=image_input, return_tensors="n...

[View in documentation](test_processing_pix2struct.py_docs.md)

### `input_str`

Occurrences: 20

Context: ...enizer, image_processor=image_processor)          input_str = self.prepare_text_inputs()          encoded_pro...

[View in documentation](test_processing_pix2struct.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...ch, require_vision from transformers.utils import is_vision_available  from ...test_processing_common import ProcessorT...

[View in documentation](test_processing_pix2struct.py_docs.md)

### `max_length`

Occurrences: 11

Context: ...      tokenizer = self.get_component("tokenizer", max_length=117, padding="max_length")          processor = s...

[View in documentation](test_processing_pix2struct.py_docs.md)

### `max_patch`

Occurrences: 6

Context: ...770, 770, 770]         # with text         for i, max_patch in enumerate(max_patches):             inputs = p...

[View in documentation](test_processing_pix2struct.py_docs.md)

### `max_patches`

Occurrences: 12

Context: ...ssor(text=input_str, images=image_input)          max_patches = [512, 1024, 2048, 4096]         expected_hidden...

[View in documentation](test_processing_pix2struct.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ....assertSetEqual(set(inputs.keys()), set(processor.model_input_names)) ...

[View in documentation](test_processing_pix2struct.py_docs.md)

### `padding_value`

Occurrences: 2

Context: ...gs = self.get_image_processor(do_normalize=False, padding_value=1.0)              processor = Pix2StructProcessor...

[View in documentation](test_processing_pix2struct.py_docs.md)

### `patch_size`

Occurrences: 1

Context: ...et_component("image_processor", max_patches=1024, patch_size={"height": 8, "width": 8})         print("image_p...

[View in documentation](test_processing_pix2struct.py_docs.md)

### `pixel_values`

Occurrences: 2

Context: ...uct processor return "flattened_patches" and not "pixel_values"         if "image_processor" not in self.process...

[View in documentation](test_processing_pix2struct.py_docs.md)

### `predicted_ids`

Occurrences: 3

Context: ...enizer, image_processor=image_processor)          predicted_ids = [[1, 4, 5, 8, 1, 0, 8], [3, 4, 3, 1, 1, 8, 9]] ...

[View in documentation](test_processing_pix2struct.py_docs.md)

### `prepare_image_inputs`

Occurrences: 10

Context: ...ssor=image_processor)          image_input = self.prepare_image_inputs()          input_feat_extract = image_processor(i...

[View in documentation](test_processing_pix2struct.py_docs.md)

### `prepare_text_inputs`

Occurrences: 10

Context: ...cessor=image_processor)          input_str = self.prepare_text_inputs()          encoded_processor = processor(text=inp...

[View in documentation](test_processing_pix2struct.py_docs.md)

### `processor_class`

Occurrences: 19

Context: ...est(ProcessorTesterMixin, unittest.TestCase):     processor_class = Pix2StructProcessor     text_input_name = "deco...

[View in documentation](test_processing_pix2struct.py_docs.md)

### `pytest`

Occurrences: 2

Context: ...rt shutil import tempfile import unittest  import pytest  from transformers.testing_utils import require_t...

[View in documentation](test_processing_pix2struct.py_docs.md)

### `require_torch`

Occurrences: 8

Context: ...rt pytest  from transformers.testing_utils import require_torch, require_vision from transformers.utils import is...

[View in documentation](test_processing_pix2struct.py_docs.md)

### `require_vision`

Occurrences: 8

Context: ... transformers.testing_utils import require_torch, require_vision from transformers.utils import is_vision_availabl...

[View in documentation](test_processing_pix2struct.py_docs.md)

### `return_tensors`

Occurrences: 7

Context: ...input_feat_extract = image_processor(image_input, return_tensors="np")         input_processor = processor(images=...

[View in documentation](test_processing_pix2struct.py_docs.md)

### `return_token_type_ids`

Occurrences: 1

Context: ..._str)          encoded_tok = tokenizer(input_str, return_token_type_ids=False, add_special_tokens=True)          for key ...

[View in documentation](test_processing_pix2struct.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...or(image_processor, tokenizer)          processor.save_pretrained(cls.tmpdirname)      def get_tokenizer(self, **kw...

[View in documentation](test_processing_pix2struct.py_docs.md)

### `setUpClass`

Occurrences: 1

Context: ...e = "flattened_patches"      @classmethod     def setUpClass(cls):         cls.tmpdirname = tempfile.mkdtemp()...

[View in documentation](test_processing_pix2struct.py_docs.md)

### `shutil`

Occurrences: 2

Context: ...sions and # limitations under the License. import shutil import tempfile import unittest  import pytest  f...

[View in documentation](test_processing_pix2struct.py_docs.md)

### `skip_processor_without_typed_kwargs`

Occurrences: 7

Context: ...er, image_processor=image_processor)         self.skip_processor_without_typed_kwargs(processor)          input_str = self.prepare_text...

[View in documentation](test_processing_pix2struct.py_docs.md)

### `tearDownClass`

Occurrences: 1

Context: ...kwargs).image_processor      @classmethod     def tearDownClass(cls):         shutil.rmtree(cls.tmpdirname, ignor...

[View in documentation](test_processing_pix2struct.py_docs.md)

### `tempfile`

Occurrences: 3

Context: ...mitations under the License. import shutil import tempfile import unittest  import pytest  from transformers...

[View in documentation](test_processing_pix2struct.py_docs.md)

### `test_image_processor`

Occurrences: 1

Context: ...age_processor, Pix2StructImageProcessor)      def test_image_processor(self):         image_processor = self.get_image_p...

[View in documentation](test_processing_pix2struct.py_docs.md)

### `test_image_processor_defaults_preserved_by_image_kwargs`

Occurrences: 1

Context: ...)      @require_torch     @require_vision     def test_image_processor_defaults_preserved_by_image_kwargs(self):         # Rewrite as pix2struct processor ...

[View in documentation](test_processing_pix2struct.py_docs.md)

### `test_kwargs_overrides_default_image_processor_kwargs`

Occurrences: 1

Context: ...)      @require_torch     @require_vision     def test_kwargs_overrides_default_image_processor_kwargs(self):         # Rewrite as pix2struct processor ...

[View in documentation](test_processing_pix2struct.py_docs.md)

### `test_model_input_names`

Occurrences: 1

Context: ...len(inputs["decoder_input_ids"][0]), 76)      def test_model_input_names(self):         processor = self.get_processor()  ...

[View in documentation](test_processing_pix2struct.py_docs.md)

### `test_processing_common`

Occurrences: 1

Context: ...formers.utils import is_vision_available  from ...test_processing_common import ProcessorTesterMixin   if is_vision_availa...

[View in documentation](test_processing_pix2struct.py_docs.md)

### `test_processor`

Occurrences: 1

Context: ...ncoded_tok[key], encoded_processor[key])      def test_processor(self):         image_processor = self.get_image_p...

[View in documentation](test_processing_pix2struct.py_docs.md)

### `test_processor_max_patches`

Occurrences: 1

Context: ...ses(ValueError):             processor()      def test_processor_max_patches(self):         image_processor = self.get_image_p...

[View in documentation](test_processing_pix2struct.py_docs.md)

### `test_save_load_pretrained_additional_features`

Occurrences: 1

Context: ...tree(cls.tmpdirname, ignore_errors=True)      def test_save_load_pretrained_additional_features(self):         with tempfile.TemporaryDirectory()...

[View in documentation](test_processing_pix2struct.py_docs.md)

### `test_structured_kwargs_nested`

Occurrences: 1

Context: ...)      @require_torch     @require_vision     def test_structured_kwargs_nested(self):         # Rewrite as pix2struct processor ...

[View in documentation](test_processing_pix2struct.py_docs.md)

### `test_structured_kwargs_nested_from_dict`

Occurrences: 1

Context: ...)      @require_torch     @require_vision     def test_structured_kwargs_nested_from_dict(self):         # Rewrite as pix2struct processor ...

[View in documentation](test_processing_pix2struct.py_docs.md)

### `test_tokenizer`

Occurrences: 1

Context: ... input_processor[key].sum(), delta=1e-2)      def test_tokenizer(self):         image_processor = self.get_image_p...

[View in documentation](test_processing_pix2struct.py_docs.md)

### `test_tokenizer_decode`

Occurrences: 1

Context: ..."][0].shape[1], expected_hidden_size[i])      def test_tokenizer_decode(self):         image_processor = self.get_image_p...

[View in documentation](test_processing_pix2struct.py_docs.md)

### `test_unstructured_kwargs`

Occurrences: 1

Context: ...)      @require_torch     @require_vision     def test_unstructured_kwargs(self):         # Rewrite as pix2struct processor ...

[View in documentation](test_processing_pix2struct.py_docs.md)

### `test_unstructured_kwargs_batched`

Occurrences: 1

Context: ...)      @require_torch     @require_vision     def test_unstructured_kwargs_batched(self):         # Rewrite as pix2struct processor ...

[View in documentation](test_processing_pix2struct.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...import unittest  import pytest  from transformers.testing_utils import require_torch, require_vision from transfo...

[View in documentation](test_processing_pix2struct.py_docs.md)

### `text_input_name`

Occurrences: 1

Context: ...e):     processor_class = Pix2StructProcessor     text_input_name = "decoder_input_ids"     images_input_name = "fl...

[View in documentation](test_processing_pix2struct.py_docs.md)

### `text_kwargs`

Occurrences: 2

Context: ...ages_kwargs": {"max_patches": 1024},             "text_kwargs": {"padding": "max_length", "max_length": 76},   ...

[View in documentation](test_processing_pix2struct.py_docs.md)

### `to_json_string`

Occurrences: 2

Context: ...       self.assertEqual(processor.image_processor.to_json_string(), image_processor_add_kwargs.to_json_string())  ...

[View in documentation](test_processing_pix2struct.py_docs.md)

### `tokenizer_add_kwargs`

Occurrences: 2

Context: ...   processor.save_pretrained(tmpdir)              tokenizer_add_kwargs = self.get_tokenizer(bos_token="(BOS)", eos_token...

[View in documentation](test_processing_pix2struct.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...ort tempfile import unittest  import pytest  from transformers.testing_utils import require_torch, require_visio...

[View in documentation](test_processing_pix2struct.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...ort tempfile import unittest  import pytest  from transformers.testing_utils import require_torch, require_vision from transfo...

[View in documentation](test_processing_pix2struct.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...g_utils import require_torch, require_vision from transformers.utils import is_vision_available  from ...test_processi...

[View in documentation](test_processing_pix2struct.py_docs.md)

### `unittest`

Occurrences: 2

Context: ...the License. import shutil import tempfile import unittest  import pytest  from transformers.testing_utils i...

[View in documentation](test_processing_pix2struct.py_docs.md)

