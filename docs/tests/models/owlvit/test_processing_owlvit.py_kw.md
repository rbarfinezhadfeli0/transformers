# Keywords: test_processing_owlvit.py

**File**: `tests/models/owlvit/test_processing_owlvit.py`
**Keywords extracted**: 90

---

## Keyword Index

### `CLIPTokenizer`

Occurrences: 4

Context: ...unittest  import pytest  from transformers import CLIPTokenizer, CLIPTokenizerFast from transformers.models.clip....

[View in documentation](test_processing_owlvit.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2022 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_processing_owlvit.py_docs.md)

### `OwlViTImageProcessor`

Occurrences: 7

Context: ..._vision_available():     from transformers import OwlViTImageProcessor, OwlViTProcessor   @require_vision class OwlViTPr...

[View in documentation](test_processing_owlvit.py_docs.md)

### `OwlViTProcessorTest`

Occurrences: 1

Context: ...rocessor, OwlViTProcessor   @require_vision class OwlViTProcessorTest(ProcessorTesterMixin, unittest.TestCase):     pro...

[View in documentation](test_processing_owlvit.py_docs.md)

### `ProcessorTesterMixin`

Occurrences: 2

Context: ..._available  from ...test_processing_common import ProcessorTesterMixin   if is_vision_available():     from transformers...

[View in documentation](test_processing_owlvit.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...wlViTProcessorTest(ProcessorTesterMixin, unittest.TestCase):     processor_class = OwlViTProcessor      def ...

[View in documentation](test_processing_owlvit.py_docs.md)

### `VOCAB_FILES_NAMES`

Occurrences: 3

Context: ...transformers.models.clip.tokenization_clip import VOCAB_FILES_NAMES from transformers.testing_utils import require_vi...

[View in documentation](test_processing_owlvit.py_docs.md)

### `ValueError`

Occurrences: 4

Context: ...hen no input is passed         with pytest.raises(ValueError):             processor()      def test_processor...

[View in documentation](test_processing_owlvit.py_docs.md)

### `attention_mask`

Occurrences: 4

Context: ...sertListEqual(list(inputs.keys()), ["input_ids", "attention_mask", "pixel_values"])          # test if it raises w...

[View in documentation](test_processing_owlvit.py_docs.md)

### `batch_decode`

Occurrences: 2

Context: ... 1, 8, 9]]          decoded_processor = processor.batch_decode(predicted_ids)         decoded_tok = tokenizer.ba...

[View in documentation](test_processing_owlvit.py_docs.md)

### `batch_size`

Occurrences: 2

Context: ...ext=input_texts)          seq_length = 16         batch_size = len(input_texts)         num_max_text_queries =...

[View in documentation](test_processing_owlvit.py_docs.md)

### `bos_token`

Occurrences: 2

Context: ...        tokenizer_add_kwargs = self.get_tokenizer(bos_token="(BOS)", eos_token="(EOS)")         image_process...

[View in documentation](test_processing_owlvit.py_docs.md)

### `crop_size`

Occurrences: 1

Context: ...             "do_center_crop": True,             "crop_size": 18,             "do_normalize": True,          ...

[View in documentation](test_processing_owlvit.py_docs.md)

### `decoded_processor`

Occurrences: 2

Context: ..., 5, 8, 1, 0, 8], [3, 4, 3, 1, 1, 8, 9]]          decoded_processor = processor.batch_decode(predicted_ids)         d...

[View in documentation](test_processing_owlvit.py_docs.md)

### `decoded_tok`

Occurrences: 2

Context: ...r = processor.batch_decode(predicted_ids)         decoded_tok = tokenizer.batch_decode(predicted_ids)          ...

[View in documentation](test_processing_owlvit.py_docs.md)

### `do_center_crop`

Occurrences: 1

Context: ...size": True,             "size": 20,             "do_center_crop": True,             "crop_size": 18,             ...

[View in documentation](test_processing_owlvit.py_docs.md)

### `do_normalize`

Occurrences: 3

Context: ...: True,             "crop_size": 18,             "do_normalize": True,             "image_mean": [0.48145466, 0....

[View in documentation](test_processing_owlvit.py_docs.md)

### `do_resize`

Occurrences: 1

Context: ...s))          image_processor_map = {             "do_resize": True,             "size": 20,             "do_c...

[View in documentation](test_processing_owlvit.py_docs.md)

### `encoded_processor`

Occurrences: 2

Context: ...ssor)          input_str = "lower newer"          encoded_processor = processor(text=input_str, return_tensors="np") ...

[View in documentation](test_processing_owlvit.py_docs.md)

### `encoded_tok`

Occurrences: 3

Context: ...sor(text=input_str, return_tensors="np")          encoded_tok = tokenizer(input_str, return_tensors="np")      ...

[View in documentation](test_processing_owlvit.py_docs.md)

### `eos_token`

Occurrences: 2

Context: ...dd_kwargs = self.get_tokenizer(bos_token="(BOS)", eos_token="(EOS)")         image_processor_add_kwargs = sel...

[View in documentation](test_processing_owlvit.py_docs.md)

### `from_pretrained`

Occurrences: 11

Context: ...)          image_processor = OwlViTImageProcessor.from_pretrained(self.tmpdirname)         image_processor.save_pre...

[View in documentation](test_processing_owlvit.py_docs.md)

### `get_image_processor`

Occurrences: 9

Context: ...elf.tmpdirname, pad_token="!", **kwargs)      def get_image_processor(self, **kwargs):         return OwlViTImageProces...

[View in documentation](test_processing_owlvit.py_docs.md)

### `get_rust_tokenizer`

Occurrences: 2

Context: ...elf.tmpdirname, pad_token="!", **kwargs)      def get_rust_tokenizer(self, **kwargs):         return CLIPTokenizerFast...

[View in documentation](test_processing_owlvit.py_docs.md)

### `get_tokenizer`

Occurrences: 10

Context: ...       processor = OwlViTProcessor(tokenizer=self.get_tokenizer(), image_processor=image_processor)         proce...

[View in documentation](test_processing_owlvit.py_docs.md)

### `get_vocab`

Occurrences: 8

Context: ...        self.assertEqual(processor_slow.tokenizer.get_vocab(), tokenizer_slow.get_vocab())         self.asser...

[View in documentation](test_processing_owlvit.py_docs.md)

### `image_input`

Occurrences: 7

Context: ...enizer, image_processor=image_processor)          image_input = self.prepare_image_inputs()          input_imag...

[View in documentation](test_processing_owlvit.py_docs.md)

### `image_mean`

Occurrences: 1

Context: ...8,             "do_normalize": True,             "image_mean": [0.48145466, 0.4578275, 0.40821073],           ...

[View in documentation](test_processing_owlvit.py_docs.md)

### `image_processor`

Occurrences: 35

Context: ...62954, 0.26130258, 0.27577711],         }         image_processor = OwlViTImageProcessor(**image_processor_map)    ...

[View in documentation](test_processing_owlvit.py_docs.md)

### `image_processor_add_kwargs`

Occurrences: 2

Context: ...zer(bos_token="(BOS)", eos_token="(EOS)")         image_processor_add_kwargs = self.get_image_processor(do_normalize=False)   ...

[View in documentation](test_processing_owlvit.py_docs.md)

### `image_processor_map`

Occurrences: 2

Context: ...             fp.write("\n".join(merges))          image_processor_map = {             "do_resize": True,             "s...

[View in documentation](test_processing_owlvit.py_docs.md)

### `image_std`

Occurrences: 1

Context: ...[0.48145466, 0.4578275, 0.40821073],             "image_std": [0.26862954, 0.26130258, 0.27577711],         }...

[View in documentation](test_processing_owlvit.py_docs.md)

### `input_ids`

Occurrences: 11

Context: ...      self.assertListEqual(list(inputs.keys()), ["input_ids", "attention_mask", "pixel_values"])          # t...

[View in documentation](test_processing_owlvit.py_docs.md)

### `input_image_proc`

Occurrences: 3

Context: ...mage_input = self.prepare_image_inputs()          input_image_proc = image_processor(image_input, return_tensors="np...

[View in documentation](test_processing_owlvit.py_docs.md)

### `input_processor`

Occurrences: 2

Context: ...ocessor(image_input, return_tensors="np")         input_processor = processor(images=image_input, return_tensors="n...

[View in documentation](test_processing_owlvit.py_docs.md)

### `input_str`

Occurrences: 5

Context: ...enizer, image_processor=image_processor)          input_str = "lower newer"          encoded_processor = proc...

[View in documentation](test_processing_owlvit.py_docs.md)

### `input_text`

Occurrences: 2

Context: ...ViTProcessor.from_pretrained(model_name)          input_text = ["cat", "nasa badge"]         inputs = processo...

[View in documentation](test_processing_owlvit.py_docs.md)

### `input_texts`

Occurrences: 6

Context: ...ViTProcessor.from_pretrained(model_name)          input_texts = [["cat", "nasa badge"], ["person"]]         inp...

[View in documentation](test_processing_owlvit.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...ort require_vision from transformers.utils import is_vision_available  from ...test_processing_common import ProcessorT...

[View in documentation](test_processing_owlvit.py_docs.md)

### `json`

Occurrences: 2

Context: ...ions and # limitations under the License.  import json import os import shutil import tempfile import un...

[View in documentation](test_processing_owlvit.py_docs.md)

### `merges_file`

Occurrences: 3

Context: ...me, VOCAB_FILES_NAMES["vocab_file"])         self.merges_file = os.path.join(self.tmpdirname, VOCAB_FILES_NAMES...

[View in documentation](test_processing_owlvit.py_docs.md)

### `model_name`

Occurrences: 6

Context: ... def test_processor_with_text_list(self):         model_name = "google/owlvit-base-patch32"         processor ...

[View in documentation](test_processing_owlvit.py_docs.md)

### `num_max_text_queries`

Occurrences: 2

Context: ... 16         batch_size = len(input_texts)         num_max_text_queries = max(len(texts) for texts in input_texts)       ...

[View in documentation](test_processing_owlvit.py_docs.md)

### `pad_token`

Occurrences: 3

Context: ...rn CLIPTokenizer.from_pretrained(self.tmpdirname, pad_token="!", **kwargs)      def get_rust_tokenizer(self, ...

[View in documentation](test_processing_owlvit.py_docs.md)

### `pixel_values`

Occurrences: 2

Context: ...(inputs.keys()), ["input_ids", "attention_mask", "pixel_values"])          # test if it raises when no input is ...

[View in documentation](test_processing_owlvit.py_docs.md)

### `predicted_ids`

Occurrences: 6

Context: ...6         input_ids = inputs["input_ids"]         predicted_ids = [             [49406, 2368, 49407, 0, 0, 0, 0, ...

[View in documentation](test_processing_owlvit.py_docs.md)

### `prepare_image_inputs`

Occurrences: 4

Context: ...ssor=image_processor)          image_input = self.prepare_image_inputs()          input_image_proc = image_processor(ima...

[View in documentation](test_processing_owlvit.py_docs.md)

### `processor_class`

Occurrences: 1

Context: ...est(ProcessorTesterMixin, unittest.TestCase):     processor_class = OwlViTProcessor      def setUp(self):         s...

[View in documentation](test_processing_owlvit.py_docs.md)

### `processor_fast`

Occurrences: 7

Context: ...trained(self.tmpdirname, use_fast=False)          processor_fast = OwlViTProcessor(tokenizer=tokenizer_fast, image...

[View in documentation](test_processing_owlvit.py_docs.md)

### `processor_slow`

Occurrences: 7

Context: ...e_processor = self.get_image_processor()          processor_slow = OwlViTProcessor(tokenizer=tokenizer_slow, image...

[View in documentation](test_processing_owlvit.py_docs.md)

### `pytest`

Occurrences: 5

Context: ...rt shutil import tempfile import unittest  import pytest  from transformers import CLIPTokenizer, CLIPToke...

[View in documentation](test_processing_owlvit.py_docs.md)

### `query_images`

Occurrences: 1

Context: ...)          inputs = processor(images=image_input, query_images=query_input)          self.assertListEqual(list(i...

[View in documentation](test_processing_owlvit.py_docs.md)

### `query_input`

Occurrences: 2

Context: ...image_input = self.prepare_image_inputs()         query_input = self.prepare_image_inputs()          inputs = p...

[View in documentation](test_processing_owlvit.py_docs.md)

### `query_pixel_values`

Occurrences: 1

Context: ...      self.assertListEqual(list(inputs.keys()), ["query_pixel_values", "pixel_values"])          # test if it raises w...

[View in documentation](test_processing_owlvit.py_docs.md)

### `require_vision`

Occurrences: 2

Context: ...ILES_NAMES from transformers.testing_utils import require_vision from transformers.utils import is_vision_availabl...

[View in documentation](test_processing_owlvit.py_docs.md)

### `return_tensors`

Occurrences: 4

Context: ...  input_image_proc = image_processor(image_input, return_tensors="np")         input_processor = processor(images=...

[View in documentation](test_processing_owlvit.py_docs.md)

### `save_pretrained`

Occurrences: 6

Context: ...mage_processor=image_processor)         processor.save_pretrained(self.tmpdirname)          image_processor = OwlVi...

[View in documentation](test_processing_owlvit.py_docs.md)

### `seq_length`

Occurrences: 6

Context: ...     inputs = processor(text=input_text)          seq_length = 16         self.assertListEqual(list(inputs.key...

[View in documentation](test_processing_owlvit.py_docs.md)

### `setUp`

Occurrences: 1

Context: ...):     processor_class = OwlViTProcessor      def setUp(self):         self.tmpdirname = tempfile.mkdtemp...

[View in documentation](test_processing_owlvit.py_docs.md)

### `shutil`

Occurrences: 2

Context: ... under the License.  import json import os import shutil import tempfile import unittest  import pytest  f...

[View in documentation](test_processing_owlvit.py_docs.md)

### `special_tokens_map`

Occurrences: 1

Context: ...", "l o", "lo w</w>", "e r</w>", ""]         self.special_tokens_map = {"unk_token": "<unk>"}          self.vocab_file...

[View in documentation](test_processing_owlvit.py_docs.md)

### `tearDown`

Occurrences: 1

Context: ...om_pretrained(self.tmpdirname, **kwargs)      def tearDown(self):         shutil.rmtree(self.tmpdirname)    ...

[View in documentation](test_processing_owlvit.py_docs.md)

### `tempfile`

Occurrences: 2

Context: ...ense.  import json import os import shutil import tempfile import unittest  import pytest  from transformers...

[View in documentation](test_processing_owlvit.py_docs.md)

### `test_image_processor`

Occurrences: 1

Context: ...r.image_processor, OwlViTImageProcessor)      def test_image_processor(self):         image_processor = self.get_image_p...

[View in documentation](test_processing_owlvit.py_docs.md)

### `test_processing_common`

Occurrences: 1

Context: ...formers.utils import is_vision_available  from ...test_processing_common import ProcessorTesterMixin   if is_vision_availa...

[View in documentation](test_processing_owlvit.py_docs.md)

### `test_processor`

Occurrences: 1

Context: ...t(), encoded_processor[key][0].tolist())      def test_processor(self):         image_processor = self.get_image_p...

[View in documentation](test_processing_owlvit.py_docs.md)

### `test_processor_case`

Occurrences: 1

Context: ...ses(ValueError):             processor()      def test_processor_case(self):         model_name = "google/owlvit-base-p...

[View in documentation](test_processing_owlvit.py_docs.md)

### `test_processor_case2`

Occurrences: 1

Context: ...al(list(input_ids[1]), predicted_ids[1])      def test_processor_case2(self):         image_processor = self.get_image_p...

[View in documentation](test_processing_owlvit.py_docs.md)

### `test_processor_with_nested_text_list`

Occurrences: 1

Context: ...ses(ValueError):             processor()      def test_processor_with_nested_text_list(self):         model_name = "google/owlvit-base-p...

[View in documentation](test_processing_owlvit.py_docs.md)

### `test_processor_with_text_list`

Occurrences: 1

Context: ...ses(ValueError):             processor()      def test_processor_with_text_list(self):         model_name = "google/owlvit-base-p...

[View in documentation](test_processing_owlvit.py_docs.md)

### `test_save_load_pretrained_additional_features`

Occurrences: 1

Context: ...t.image_processor, OwlViTImageProcessor)      def test_save_load_pretrained_additional_features(self):         processor = OwlViTProcessor(tokeni...

[View in documentation](test_processing_owlvit.py_docs.md)

### `test_save_load_pretrained_default`

Occurrences: 1

Context: ...:         shutil.rmtree(self.tmpdirname)      def test_save_load_pretrained_default(self):         tokenizer_slow = self.get_tokenize...

[View in documentation](test_processing_owlvit.py_docs.md)

### `test_tokenizer`

Occurrences: 1

Context: ... input_processor[key].sum(), delta=1e-2)      def test_tokenizer(self):         image_processor = self.get_image_p...

[View in documentation](test_processing_owlvit.py_docs.md)

### `test_tokenizer_decode`

Occurrences: 1

Context: ...ses(ValueError):             processor()      def test_tokenizer_decode(self):         image_processor = self.get_image_p...

[View in documentation](test_processing_owlvit.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...n_clip import VOCAB_FILES_NAMES from transformers.testing_utils import require_vision from transformers.utils imp...

[View in documentation](test_processing_owlvit.py_docs.md)

### `to_json_string`

Occurrences: 6

Context: ...  self.assertEqual(processor_slow.image_processor.to_json_string(), image_processor.to_json_string())         self...

[View in documentation](test_processing_owlvit.py_docs.md)

### `tokenization_clip`

Occurrences: 1

Context: ..., CLIPTokenizerFast from transformers.models.clip.tokenization_clip import VOCAB_FILES_NAMES from transformers.testin...

[View in documentation](test_processing_owlvit.py_docs.md)

### `tokenizer_add_kwargs`

Occurrences: 2

Context: ...ocessor.save_pretrained(self.tmpdirname)          tokenizer_add_kwargs = self.get_tokenizer(bos_token="(BOS)", eos_token...

[View in documentation](test_processing_owlvit.py_docs.md)

### `tokenizer_fast`

Occurrences: 4

Context: ...    tokenizer_slow = self.get_tokenizer()         tokenizer_fast = self.get_rust_tokenizer()         image_process...

[View in documentation](test_processing_owlvit.py_docs.md)

### `tokenizer_slow`

Occurrences: 4

Context: ... test_save_load_pretrained_default(self):         tokenizer_slow = self.get_tokenizer()         tokenizer_fast = s...

[View in documentation](test_processing_owlvit.py_docs.md)

### `transformers`

Occurrences: 5

Context: ...ort tempfile import unittest  import pytest  from transformers import CLIPTokenizer, CLIPTokenizerFast from tran...

[View in documentation](test_processing_owlvit.py_docs.md)

### `transformers.models.clip.tokenization_clip`

Occurrences: 1

Context: ...mers import CLIPTokenizer, CLIPTokenizerFast from transformers.models.clip.tokenization_clip import VOCAB_FILES_NAMES from transformers.testin...

[View in documentation](test_processing_owlvit.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...p.tokenization_clip import VOCAB_FILES_NAMES from transformers.testing_utils import require_vision from transformers.utils imp...

[View in documentation](test_processing_owlvit.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...sformers.testing_utils import require_vision from transformers.utils import is_vision_available  from ...test_processi...

[View in documentation](test_processing_owlvit.py_docs.md)

### `unittest`

Occurrences: 2

Context: ...on import os import shutil import tempfile import unittest  import pytest  from transformers import CLIPToke...

[View in documentation](test_processing_owlvit.py_docs.md)

### `unk_token`

Occurrences: 1

Context: ...e r</w>", ""]         self.special_tokens_map = {"unk_token": "<unk>"}          self.vocab_file = os.path.joi...

[View in documentation](test_processing_owlvit.py_docs.md)

### `use_fast`

Occurrences: 1

Context: ... OwlViTProcessor.from_pretrained(self.tmpdirname, use_fast=False)          processor_fast = OwlViTProcessor(...

[View in documentation](test_processing_owlvit.py_docs.md)

### `vocab_file`

Occurrences: 3

Context: ...tokens_map = {"unk_token": "<unk>"}          self.vocab_file = os.path.join(self.tmpdirname, VOCAB_FILES_NAMES...

[View in documentation](test_processing_owlvit.py_docs.md)

### `vocab_tokens`

Occurrences: 2

Context: ...toftext|>", "<|endoftext|>"]  # fmt: skip         vocab_tokens = dict(zip(vocab, range(len(vocab))))         mer...

[View in documentation](test_processing_owlvit.py_docs.md)

