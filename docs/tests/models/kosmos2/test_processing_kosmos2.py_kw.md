# Keywords: test_processing_kosmos2.py

**File**: `tests/models/kosmos2/test_processing_kosmos2.py`
**Keywords extracted**: 108

---

## Keyword Index

### `AutoProcessor`

Occurrences: 3

Context: ...ort Image      from transformers import (         AutoProcessor,         CLIPImageProcessor,         Kosmos2Proce...

[View in documentation](test_processing_kosmos2.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2023 Microsoft Research and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_processing_kosmos2.py_docs.md)

### `Image`

Occurrences: 2

Context: ...h   if is_vision_available():     from PIL import Image      from transformers import (         AutoProce...

[View in documentation](test_processing_kosmos2.py_docs.md)

### `Kosmos2ProcessorTest`

Occurrences: 1

Context: ...cepiece @require_tokenizers @require_vision class Kosmos2ProcessorTest(ProcessorTesterMixin, unittest.TestCase):     pro...

[View in documentation](test_processing_kosmos2.py_docs.md)

### `PreTrainedTokenizerFast`

Occurrences: 2

Context: ...ImageProcessor,         Kosmos2Processor,         PreTrainedTokenizerFast,         XLMRobertaTokenizer,         XLMRobertaT...

[View in documentation](test_processing_kosmos2.py_docs.md)

### `ProcessorTesterMixin`

Occurrences: 2

Context: ..._available  from ...test_processing_common import ProcessorTesterMixin, url_to_local_path   if is_vision_available():   ...

[View in documentation](test_processing_kosmos2.py_docs.md)

### `SentencePiece`

Occurrences: 1

Context: ...cessor(do_center_crop=False)          # We have a SentencePiece fixture for testing         slow_tokenizer = XLMR...

[View in documentation](test_processing_kosmos2.py_docs.md)

### `TemporaryDirectory`

Occurrences: 3

Context: ...ort tempfile import unittest from tempfile import TemporaryDirectory  import numpy as np import pytest  from transform...

[View in documentation](test_processing_kosmos2.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...smos2ProcessorTest(ProcessorTesterMixin, unittest.TestCase):     processor_class = Kosmos2Processor      @cl...

[View in documentation](test_processing_kosmos2.py_docs.md)

### `ValueError`

Occurrences: 3

Context: ...hen no input is passed         with pytest.raises(ValueError):             processor()      def test_tokenizer...

[View in documentation](test_processing_kosmos2.py_docs.md)

### `add_eos_token`

Occurrences: 8

Context: ...    encoded_processor = processor(text=input_str, add_eos_token=True)          encoded_tok = tokenizer(input_str,...

[View in documentation](test_processing_kosmos2.py_docs.md)

### `all_kwargs`

Occurrences: 4

Context: ...    # Define the kwargs for each modality         all_kwargs = {             "common_kwargs": {"return_tensors...

[View in documentation](test_processing_kosmos2.py_docs.md)

### `assert_allclose`

Occurrences: 4

Context: ..._input_ids[0]) - 1),         )         np.testing.assert_allclose(outputs.pixel_values[0][:3, :3, :3], EXPECTED_PIX...

[View in documentation](test_processing_kosmos2.py_docs.md)

### `attention_mask`

Occurrences: 9

Context: ...st(inputs.keys()), ["pixel_values", "input_ids", "attention_mask", "image_embeds_position_mask"]         )        ...

[View in documentation](test_processing_kosmos2.py_docs.md)

### `batch_bboxes`

Occurrences: 6

Context: ... [texts[0], texts[1], texts[1], texts[2]]         batch_bboxes = [             None,  # no phrase             [[...

[View in documentation](test_processing_kosmos2.py_docs.md)

### `batch_decode`

Occurrences: 2

Context: ... 1, 8, 9]]          decoded_processor = processor.batch_decode(predicted_ids)         decoded_tok = tokenizer.ba...

[View in documentation](test_processing_kosmos2.py_docs.md)

### `batch_image`

Occurrences: 6

Context: ...0, 1023)]]],         ]         # fmt: on          batch_image = [image] * 4         batch_text = [texts[0], tex...

[View in documentation](test_processing_kosmos2.py_docs.md)

### `batch_size`

Occurrences: 1

Context: ...or)          input_str = self.prepare_text_inputs(batch_size=2)         # set image input to None         imag...

[View in documentation](test_processing_kosmos2.py_docs.md)

### `batch_text`

Occurrences: 6

Context: ...mt: on          batch_image = [image] * 4         batch_text = [texts[0], texts[1], texts[1], texts[2]]       ...

[View in documentation](test_processing_kosmos2.py_docs.md)

### `bos_token`

Occurrences: 2

Context: ...        tokenizer_add_kwargs = self.get_tokenizer(bos_token="(BOS)", eos_token="(EOS)")             image_pro...

[View in documentation](test_processing_kosmos2.py_docs.md)

### `check`

Occurrences: 13

Context: ...          ],             ]         )          def check(texts, bboxes, expected_input_ids):             o...

[View in documentation](test_processing_kosmos2.py_docs.md)

### `common_kwargs`

Occurrences: 2

Context: ...each modality         all_kwargs = {             "common_kwargs": {"return_tensors": "pt"},             "images_k...

[View in documentation](test_processing_kosmos2.py_docs.md)

### `decoded_processor`

Occurrences: 2

Context: ..., 5, 8, 1, 0, 8], [3, 4, 3, 1, 1, 8, 9]]          decoded_processor = processor.batch_decode(predicted_ids)         d...

[View in documentation](test_processing_kosmos2.py_docs.md)

### `decoded_tok`

Occurrences: 2

Context: ...r = processor.batch_decode(predicted_ids)         decoded_tok = tokenizer.batch_decode(predicted_ids)          ...

[View in documentation](test_processing_kosmos2.py_docs.md)

### `delimiter_of_multi_objects`

Occurrences: 1

Context: ... <object> <patch_index_0079> <patch_index_1016> </delimiter_of_multi_objects/> <patch_index_0135> <patch_index_1008> </object>...

[View in documentation](test_processing_kosmos2.py_docs.md)

### `do_center_crop`

Occurrences: 1

Context: ...p()          image_processor = CLIPImageProcessor(do_center_crop=False)          # We have a SentencePiece fixture...

[View in documentation](test_processing_kosmos2.py_docs.md)

### `do_normalize`

Occurrences: 2

Context: ...e_processor_add_kwargs = self.get_image_processor(do_normalize=False, padding_value=1.0)              processor ...

[View in documentation](test_processing_kosmos2.py_docs.md)

### `encoded_processor`

Occurrences: 2

Context: ...r)          input_str = "This is a test"          encoded_processor = processor(text=input_str, add_eos_token=True)  ...

[View in documentation](test_processing_kosmos2.py_docs.md)

### `encoded_tok`

Occurrences: 3

Context: ...ssor(text=input_str, add_eos_token=True)          encoded_tok = tokenizer(input_str, return_token_type_ids=Fals...

[View in documentation](test_processing_kosmos2.py_docs.md)

### `eos_token`

Occurrences: 2

Context: ...dd_kwargs = self.get_tokenizer(bos_token="(BOS)", eos_token="(EOS)")             image_processor_add_kwargs =...

[View in documentation](test_processing_kosmos2.py_docs.md)

### `expected_input_ids`

Occurrences: 58

Context: ...es + 1 bbox         ]          # fmt: off         expected_input_ids = [             [0, 64012, 1264, 17772, 1357, 12,...

[View in documentation](test_processing_kosmos2.py_docs.md)

### `fast_tokenizer`

Occurrences: 2

Context: ...nizer = XLMRobertaTokenizer(SAMPLE_VOCAB)         fast_tokenizer = XLMRobertaTokenizerFast(__slow_tokenizer=slow_t...

[View in documentation](test_processing_kosmos2.py_docs.md)

### `from_pretrained`

Occurrences: 7

Context: ...zer(self, **kwargs):         return AutoProcessor.from_pretrained(self.tmpdirname, **kwargs).tokenizer      def get...

[View in documentation](test_processing_kosmos2.py_docs.md)

### `get_attributes`

Occurrences: 6

Context: ... if "image_processor" not in self.processor_class.get_attributes():             self.skipTest(f"image_processor at...

[View in documentation](test_processing_kosmos2.py_docs.md)

### `get_component`

Occurrences: 12

Context: ...processor_class}")         image_processor = self.get_component("image_processor")         tokenizer = self.get_c...

[View in documentation](test_processing_kosmos2.py_docs.md)

### `get_image_processor`

Occurrences: 7

Context: ...ned(self.tmpdirname, **kwargs).tokenizer      def get_image_processor(self, **kwargs):         return AutoProcessor.fro...

[View in documentation](test_processing_kosmos2.py_docs.md)

### `get_tests_dir`

Occurrences: 2

Context: ...mage from transformers.testing_utils import (     get_tests_dir,     require_sentencepiece,     require_tokenizer...

[View in documentation](test_processing_kosmos2.py_docs.md)

### `get_tokenizer`

Occurrences: 7

Context: ...rocessor.save_pretrained(cls.tmpdirname)      def get_tokenizer(self, **kwargs):         return AutoProcessor.fro...

[View in documentation](test_processing_kosmos2.py_docs.md)

### `get_vocab`

Occurrences: 2

Context: ...  )          self.assertEqual(processor.tokenizer.get_vocab(), tokenizer_add_kwargs.get_vocab())         self...

[View in documentation](test_processing_kosmos2.py_docs.md)

### `ignore_errors`

Occurrences: 1

Context: ...Class(cls):         shutil.rmtree(cls.tmpdirname, ignore_errors=True)      def test_image_processor_load_save_rel...

[View in documentation](test_processing_kosmos2.py_docs.md)

### `image_embeds_position_mask`

Occurrences: 5

Context: ... ["pixel_values", "input_ids", "attention_mask", "image_embeds_position_mask"]         )          # test if it raises when no ...

[View in documentation](test_processing_kosmos2.py_docs.md)

### `image_input`

Occurrences: 17

Context: ...enizer, image_processor=image_processor)          image_input = self.prepare_image_inputs()          input_imag...

[View in documentation](test_processing_kosmos2.py_docs.md)

### `image_path`

Occurrences: 3

Context: ...hich the expected values here are grabbed         image_path = os.path.join(self.tmpdirname, "image.jpg")     ...

[View in documentation](test_processing_kosmos2.py_docs.md)

### `image_processor`

Occurrences: 61

Context: ...     cls.tmpdirname = tempfile.mkdtemp()          image_processor = CLIPImageProcessor(do_center_crop=False)       ...

[View in documentation](test_processing_kosmos2.py_docs.md)

### `image_processor_add_kwargs`

Occurrences: 2

Context: ...bos_token="(BOS)", eos_token="(EOS)")             image_processor_add_kwargs = self.get_image_processor(do_normalize=False, pa...

[View in documentation](test_processing_kosmos2.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...port numpy as np import pytest  from transformers.image_utils import load_image from transformers.testing_utils...

[View in documentation](test_processing_kosmos2.py_docs.md)

### `images_kwargs`

Occurrences: 2

Context: ...n_kwargs": {"return_tensors": "pt"},             "images_kwargs": {"size": {"height": 214, "width": 214}},       ...

[View in documentation](test_processing_kosmos2.py_docs.md)

### `input_ids`

Occurrences: 16

Context: ...           list(inputs.keys()), ["pixel_values", "input_ids", "attention_mask", "image_embeds_position_mask"]...

[View in documentation](test_processing_kosmos2.py_docs.md)

### `input_image_processor`

Occurrences: 3

Context: ...mage_input = self.prepare_image_inputs()          input_image_processor = image_processor(image_input, return_tensors="np...

[View in documentation](test_processing_kosmos2.py_docs.md)

### `input_processor`

Occurrences: 2

Context: ...ocessor(image_input, return_tensors="np")         input_processor = processor(images=image_input, return_tensors="n...

[View in documentation](test_processing_kosmos2.py_docs.md)

### `input_str`

Occurrences: 17

Context: ...enizer, image_processor=image_processor)          input_str = "This is a test"          encoded_processor = p...

[View in documentation](test_processing_kosmos2.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ... require_vision, ) from transformers.utils import is_vision_available  from ...test_processing_common import ProcessorT...

[View in documentation](test_processing_kosmos2.py_docs.md)

### `load_image`

Occurrences: 2

Context: ...port pytest  from transformers.image_utils import load_image from transformers.testing_utils import (     get_...

[View in documentation](test_processing_kosmos2.py_docs.md)

### `max_length`

Occurrences: 8

Context: ...      tokenizer = self.get_component("tokenizer", max_length=117)          processor = self.processor_class(to...

[View in documentation](test_processing_kosmos2.py_docs.md)

### `num_image_tokens`

Occurrences: 14

Context: ...input_ids[5]))          # test with image         num_image_tokens = 64          outputs = processor(images=image, t...

[View in documentation](test_processing_kosmos2.py_docs.md)

### `numpy`

Occurrences: 18

Context: ...t from tempfile import TemporaryDirectory  import numpy as np import pytest  from transformers.image_util...

[View in documentation](test_processing_kosmos2.py_docs.md)

### `padding_side`

Occurrences: 1

Context: ...from_pretrained("microsoft/kosmos-2-patch14-224", padding_side="left")          # test with image in batch (left...

[View in documentation](test_processing_kosmos2.py_docs.md)

### `padding_value`

Occurrences: 2

Context: ...gs = self.get_image_processor(do_normalize=False, padding_value=1.0)              processor = Kosmos2Processor.fr...

[View in documentation](test_processing_kosmos2.py_docs.md)

### `pixel_values`

Occurrences: 9

Context: ...sertListEqual(             list(inputs.keys()), ["pixel_values", "input_ids", "attention_mask", "image_embeds_po...

[View in documentation](test_processing_kosmos2.py_docs.md)

### `predicted_ids`

Occurrences: 3

Context: ...enizer, image_processor=image_processor)          predicted_ids = [[1, 4, 5, 8, 1, 0, 8], [3, 4, 3, 1, 1, 8, 9]] ...

[View in documentation](test_processing_kosmos2.py_docs.md)

### `prepare_image_inputs`

Occurrences: 4

Context: ...ssor=image_processor)          image_input = self.prepare_image_inputs()          input_image_processor = image_processo...

[View in documentation](test_processing_kosmos2.py_docs.md)

### `prepare_text_inputs`

Occurrences: 6

Context: ..._typed_kwargs(processor)         input_str = self.prepare_text_inputs()         # set image input to None         image...

[View in documentation](test_processing_kosmos2.py_docs.md)

### `preprocess_examples`

Occurrences: 2

Context: ...est.raises(ValueError):             _ = processor.preprocess_examples(images=None, texts=texts[1], bboxes=[[None]])    ...

[View in documentation](test_processing_kosmos2.py_docs.md)

### `processor_class`

Occurrences: 19

Context: ...est(ProcessorTesterMixin, unittest.TestCase):     processor_class = Kosmos2Processor      @classmethod     def setU...

[View in documentation](test_processing_kosmos2.py_docs.md)

### `pytest`

Occurrences: 4

Context: ...ort TemporaryDirectory  import numpy as np import pytest  from transformers.image_utils import load_image ...

[View in documentation](test_processing_kosmos2.py_docs.md)

### `reloaded_image_processor`

Occurrences: 3

Context: ...ge_processor.save_pretrained(tmp_dir)             reloaded_image_processor = CLIPImageProcessor.from_pretrained(tmp_dir)    ...

[View in documentation](test_processing_kosmos2.py_docs.md)

### `require_sentencepiece`

Occurrences: 2

Context: ...ers.testing_utils import (     get_tests_dir,     require_sentencepiece,     require_tokenizers,     require_torch,     r...

[View in documentation](test_processing_kosmos2.py_docs.md)

### `require_tokenizers`

Occurrences: 2

Context: ...    get_tests_dir,     require_sentencepiece,     require_tokenizers,     require_torch,     require_vision, ) from tr...

[View in documentation](test_processing_kosmos2.py_docs.md)

### `require_torch`

Occurrences: 8

Context: ...equire_sentencepiece,     require_tokenizers,     require_torch,     require_vision, ) from transformers.utils im...

[View in documentation](test_processing_kosmos2.py_docs.md)

### `require_vision`

Occurrences: 8

Context: ...e,     require_tokenizers,     require_torch,     require_vision, ) from transformers.utils import is_vision_avail...

[View in documentation](test_processing_kosmos2.py_docs.md)

### `return_tensors`

Occurrences: 13

Context: ...ut_image_processor = image_processor(image_input, return_tensors="np")         input_processor = processor(images=...

[View in documentation](test_processing_kosmos2.py_docs.md)

### `return_token_type_ids`

Occurrences: 1

Context: ...True)          encoded_tok = tokenizer(input_str, return_token_type_ids=False)          for key in encoded_tok:          ...

[View in documentation](test_processing_kosmos2.py_docs.md)

### `save_pretrained`

Occurrences: 3

Context: ...mage_processor, fast_tokenizer)         processor.save_pretrained(cls.tmpdirname)      def get_tokenizer(self, **kw...

[View in documentation](test_processing_kosmos2.py_docs.md)

### `setUpClass`

Occurrences: 1

Context: ...lass = Kosmos2Processor      @classmethod     def setUpClass(cls):         cls.tmpdirname = tempfile.mkdtemp()...

[View in documentation](test_processing_kosmos2.py_docs.md)

### `shutil`

Occurrences: 2

Context: ... limitations under the License.  import os import shutil import tempfile import unittest from tempfile imp...

[View in documentation](test_processing_kosmos2.py_docs.md)

### `skip_processor_without_typed_kwargs`

Occurrences: 7

Context: ...er, image_processor=image_processor)         self.skip_processor_without_typed_kwargs(processor)         input_str = self.prepare_text_...

[View in documentation](test_processing_kosmos2.py_docs.md)

### `slow_tokenizer`

Occurrences: 2

Context: ... have a SentencePiece fixture for testing         slow_tokenizer = XLMRobertaTokenizer(SAMPLE_VOCAB)         fast_...

[View in documentation](test_processing_kosmos2.py_docs.md)

### `tearDownClass`

Occurrences: 1

Context: ...kwargs).image_processor      @classmethod     def tearDownClass(cls):         shutil.rmtree(cls.tmpdirname, ignor...

[View in documentation](test_processing_kosmos2.py_docs.md)

### `tempfile`

Occurrences: 4

Context: ...nder the License.  import os import shutil import tempfile import unittest from tempfile import TemporaryDir...

[View in documentation](test_processing_kosmos2.py_docs.md)

### `test_full_processor`

Occurrences: 1

Context: ...k, decoded_processor)      @require_torch     def test_full_processor(self):         url = url_to_local_path("https://h...

[View in documentation](test_processing_kosmos2.py_docs.md)

### `test_image_processor`

Occurrences: 1

Context: ...sor.image_processor, CLIPImageProcessor)      def test_image_processor(self):         image_processor = self.get_image_p...

[View in documentation](test_processing_kosmos2.py_docs.md)

### `test_image_processor_load_save_reload`

Occurrences: 1

Context: ...tree(cls.tmpdirname, ignore_errors=True)      def test_image_processor_load_save_reload(self):         # make sure load from Hub repo. ->...

[View in documentation](test_processing_kosmos2.py_docs.md)

### `test_kwargs_overrides_default_tokenizer_kwargs`

Occurrences: 1

Context: ...e.     @require_vision     @require_torch     def test_kwargs_overrides_default_tokenizer_kwargs(self):         if "image_processor" not in self.p...

[View in documentation](test_processing_kosmos2.py_docs.md)

### `test_processing_common`

Occurrences: 1

Context: ...formers.utils import is_vision_available  from ...test_processing_common import ProcessorTesterMixin, url_to_local_path   ...

[View in documentation](test_processing_kosmos2.py_docs.md)

### `test_processor`

Occurrences: 1

Context: ...ncoded_tok[key], encoded_processor[key])      def test_processor(self):         image_processor = self.get_image_p...

[View in documentation](test_processing_kosmos2.py_docs.md)

### `test_save_load_pretrained_additional_features`

Occurrences: 1

Context: ...eloaded_image_processor.to_json_string()      def test_save_load_pretrained_additional_features(self):         with tempfile.TemporaryDirectory()...

[View in documentation](test_processing_kosmos2.py_docs.md)

### `test_sentencepiece`

Occurrences: 1

Context: ...t,     )   SAMPLE_VOCAB = get_tests_dir("fixtures/test_sentencepiece.model")   @require_sentencepiece @require_tokeniz...

[View in documentation](test_processing_kosmos2.py_docs.md)

### `test_structured_kwargs_nested`

Occurrences: 1

Context: ...gs     @require_torch     @require_vision     def test_structured_kwargs_nested(self):         if "image_processor" not in self.p...

[View in documentation](test_processing_kosmos2.py_docs.md)

### `test_structured_kwargs_nested_from_dict`

Occurrences: 1

Context: ...gs     @require_torch     @require_vision     def test_structured_kwargs_nested_from_dict(self):         if "image_processor" not in self.p...

[View in documentation](test_processing_kosmos2.py_docs.md)

### `test_tokenizer`

Occurrences: 1

Context: ... input_processor[key].sum(), delta=1e-2)      def test_tokenizer(self):         image_processor = self.get_image_p...

[View in documentation](test_processing_kosmos2.py_docs.md)

### `test_tokenizer_decode`

Occurrences: 1

Context: ...ses(ValueError):             processor()      def test_tokenizer_decode(self):         image_processor = self.get_image_p...

[View in documentation](test_processing_kosmos2.py_docs.md)

### `test_tokenizer_defaults_preserved_by_kwargs`

Occurrences: 1

Context: ...e.     @require_vision     @require_torch     def test_tokenizer_defaults_preserved_by_kwargs(self):         if "image_processor" not in self.p...

[View in documentation](test_processing_kosmos2.py_docs.md)

### `test_unstructured_kwargs`

Occurrences: 1

Context: ...e.     @require_torch     @require_vision     def test_unstructured_kwargs(self):         if "image_processor" not in self.p...

[View in documentation](test_processing_kosmos2.py_docs.md)

### `test_unstructured_kwargs_batched`

Occurrences: 1

Context: ...e.     @require_torch     @require_vision     def test_unstructured_kwargs_batched(self):         if "image_processor" not in self.p...

[View in documentation](test_processing_kosmos2.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...s.image_utils import load_image from transformers.testing_utils import (     get_tests_dir,     require_sentencep...

[View in documentation](test_processing_kosmos2.py_docs.md)

### `tmp_dir`

Occurrences: 3

Context: ...atch14-224")         with TemporaryDirectory() as tmp_dir:             image_processor.save_pretrained(tmp_...

[View in documentation](test_processing_kosmos2.py_docs.md)

### `to_dict`

Occurrences: 2

Context: ...ained(tmp_dir)             assert image_processor.to_dict() == reloaded_image_processor.to_dict()          ...

[View in documentation](test_processing_kosmos2.py_docs.md)

### `to_json_string`

Occurrences: 4

Context: ...ssor.to_dict()             assert image_processor.to_json_string() == reloaded_image_processor.to_json_string()   ...

[View in documentation](test_processing_kosmos2.py_docs.md)

### `tokenizer_add_kwargs`

Occurrences: 2

Context: ...   processor.save_pretrained(tmpdir)              tokenizer_add_kwargs = self.get_tokenizer(bos_token="(BOS)", eos_token...

[View in documentation](test_processing_kosmos2.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...Directory  import numpy as np import pytest  from transformers.image_utils import load_image from transformers.t...

[View in documentation](test_processing_kosmos2.py_docs.md)

### `transformers.image_utils`

Occurrences: 1

Context: ...Directory  import numpy as np import pytest  from transformers.image_utils import load_image from transformers.testing_utils...

[View in documentation](test_processing_kosmos2.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...m transformers.image_utils import load_image from transformers.testing_utils import (     get_tests_dir,     require_sentencep...

[View in documentation](test_processing_kosmos2.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...rs,     require_torch,     require_vision, ) from transformers.utils import is_vision_available  from ...test_processi...

[View in documentation](test_processing_kosmos2.py_docs.md)

### `two_dogs`

Occurrences: 1

Context: ...ce.co/microsoft/kosmos-2-patch14-224/resolve/main/two_dogs.jpg")          processor = Kosmos2Processor.from_...

[View in documentation](test_processing_kosmos2.py_docs.md)

### `unittest`

Occurrences: 2

Context: ....  import os import shutil import tempfile import unittest from tempfile import TemporaryDirectory  import n...

[View in documentation](test_processing_kosmos2.py_docs.md)

### `url_to_local_path`

Occurrences: 2

Context: ...st_processing_common import ProcessorTesterMixin, url_to_local_path   if is_vision_available():     from PIL import I...

[View in documentation](test_processing_kosmos2.py_docs.md)

### `which`

Occurrences: 1

Context: ...match the official (microsoft) Kosmos-2 demo from which the expected values here are grabbed         imag...

[View in documentation](test_processing_kosmos2.py_docs.md)

