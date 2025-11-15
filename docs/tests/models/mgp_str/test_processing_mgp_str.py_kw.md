# Keywords: test_processing_mgp_str.py

**File**: `tests/models/mgp_str/test_processing_mgp_str.py`
**Keywords extracted**: 84

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2023 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_processing_mgp_str.py_docs.md)

### `Image`

Occurrences: 2

Context: ...h   if is_vision_available():     from PIL import Image      from transformers import MgpstrProcessor, Vi...

[View in documentation](test_processing_mgp_str.py_docs.md)

### `MgpstrProcessor`

Occurrences: 12

Context: ...tions under the License. """Testing suite for the MgpstrProcessor."""  import json import os import shutil import t...

[View in documentation](test_processing_mgp_str.py_docs.md)

### `MgpstrProcessorTest`

Occurrences: 1

Context: ...eProcessor   @require_torch @require_vision class MgpstrProcessorTest(unittest.TestCase):     image_processing_class = ...

[View in documentation](test_processing_mgp_str.py_docs.md)

### `MgpstrTokenizer`

Occurrences: 4

Context: ...mpy as np import pytest  from transformers import MgpstrTokenizer from transformers.models.mgp_str.tokenization_mgp...

[View in documentation](test_processing_mgp_str.py_docs.md)

### `ProcessorTesterMixin`

Occurrences: 1

Context: ...pdirname)      # We copy here rather than use the ProcessorTesterMixin as this processor has a `char_tokenizer` instead ...

[View in documentation](test_processing_mgp_str.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ... one specifies numpify=True,         or a list of PyTorch tensors if one specifies torchify=True.         "...

[View in documentation](test_processing_mgp_str.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...require_vision class MgpstrProcessorTest(unittest.TestCase):     image_processing_class = ViTImageProcessor ...

[View in documentation](test_processing_mgp_str.py_docs.md)

### `VOCAB_FILES_NAMES`

Occurrences: 2

Context: ...ormers.models.mgp_str.tokenization_mgp_str import VOCAB_FILES_NAMES from transformers.testing_utils import require_to...

[View in documentation](test_processing_mgp_str.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...hen no input is passed         with pytest.raises(ValueError):             processor()      def test_tokenizer...

[View in documentation](test_processing_mgp_str.py_docs.md)

### `batch_decode`

Occurrences: 2

Context: ...de(predicted_ids)         decoded_tok = tokenizer.batch_decode(predicted_ids)         decode_strs = [seq.replace...

[View in documentation](test_processing_mgp_str.py_docs.md)

### `bos_token`

Occurrences: 2

Context: ...        tokenizer_add_kwargs = self.get_tokenizer(bos_token="(BOS)", eos_token="(EOS)")         image_process...

[View in documentation](test_processing_mgp_str.py_docs.md)

### `bpe_input`

Occurrences: 2

Context: ...      char_input = torch.randn(1, 27, 38)         bpe_input = torch.randn(1, 27, 50257)         wp_input = to...

[View in documentation](test_processing_mgp_str.py_docs.md)

### `bpe_preds`

Occurrences: 1

Context: ...s()), ["generated_text", "scores", "char_preds", "bpe_preds", "wp_preds"]) ...

[View in documentation](test_processing_mgp_str.py_docs.md)

### `char_decode`

Occurrences: 1

Context: ... 1, 8, 9]]          decoded_processor = processor.char_decode(predicted_ids)         decoded_tok = tokenizer.ba...

[View in documentation](test_processing_mgp_str.py_docs.md)

### `char_input`

Occurrences: 2

Context: ...enizer, image_processor=image_processor)          char_input = torch.randn(1, 27, 38)         bpe_input = torc...

[View in documentation](test_processing_mgp_str.py_docs.md)

### `char_preds`

Occurrences: 1

Context: ...st(results.keys()), ["generated_text", "scores", "char_preds", "bpe_preds", "wp_preds"]) ...

[View in documentation](test_processing_mgp_str.py_docs.md)

### `char_tokenizer`

Occurrences: 5

Context: ...the ProcessorTesterMixin as this processor has a `char_tokenizer` instead of a     # tokenizer attribute, which me...

[View in documentation](test_processing_mgp_str.py_docs.md)

### `decode_strs`

Occurrences: 2

Context: ...k = tokenizer.batch_decode(predicted_ids)         decode_strs = [seq.replace(" ", "") for seq in decoded_tok]  ...

[View in documentation](test_processing_mgp_str.py_docs.md)

### `decoded_processor`

Occurrences: 2

Context: ..., 3, 1, 1, 8, 9], [3, 4, 3, 1, 1, 8, 9]]          decoded_processor = processor.char_decode(predicted_ids)         de...

[View in documentation](test_processing_mgp_str.py_docs.md)

### `decoded_tok`

Occurrences: 2

Context: ...or = processor.char_decode(predicted_ids)         decoded_tok = tokenizer.batch_decode(predicted_ids)         d...

[View in documentation](test_processing_mgp_str.py_docs.md)

### `do_normalize`

Occurrences: 3

Context: ...n")          image_processor_map = {             "do_normalize": False,             "do_resize": True,          ...

[View in documentation](test_processing_mgp_str.py_docs.md)

### `do_resize`

Occurrences: 1

Context: ...{             "do_normalize": False,             "do_resize": True,             "image_processor_type": "ViTI...

[View in documentation](test_processing_mgp_str.py_docs.md)

### `encoded_processor`

Occurrences: 2

Context: ...e_processor)          input_str = "test"          encoded_processor = processor(text=input_str)          encoded_tok ...

[View in documentation](test_processing_mgp_str.py_docs.md)

### `encoded_tok`

Occurrences: 3

Context: ...ed_processor = processor(text=input_str)          encoded_tok = tokenizer(input_str)         for key in encoded...

[View in documentation](test_processing_mgp_str.py_docs.md)

### `eos_token`

Occurrences: 2

Context: ...dd_kwargs = self.get_tokenizer(bos_token="(BOS)", eos_token="(EOS)")         image_processor_add_kwargs = sel...

[View in documentation](test_processing_mgp_str.py_docs.md)

### `from_pretrained`

Occurrences: 4

Context: ...r(self, **kwargs):         return MgpstrTokenizer.from_pretrained(self.tmpdirname, **kwargs)      def get_image_pro...

[View in documentation](test_processing_mgp_str.py_docs.md)

### `generated_text`

Occurrences: 1

Context: ...     self.assertListEqual(list(results.keys()), ["generated_text", "scores", "char_preds", "bpe_preds", "wp_preds"...

[View in documentation](test_processing_mgp_str.py_docs.md)

### `get_image_processor`

Occurrences: 9

Context: ...om_pretrained(self.tmpdirname, **kwargs)      def get_image_processor(self, **kwargs):         return ViTImageProcessor...

[View in documentation](test_processing_mgp_str.py_docs.md)

### `get_tokenizer`

Occurrences: 10

Context: ...       processor = MgpstrProcessor(tokenizer=self.get_tokenizer(), image_processor=image_processor)         proce...

[View in documentation](test_processing_mgp_str.py_docs.md)

### `get_vocab`

Occurrences: 4

Context: ...        self.assertEqual(processor.char_tokenizer.get_vocab(), tokenizer.get_vocab())         self.assertIsIn...

[View in documentation](test_processing_mgp_str.py_docs.md)

### `image_input`

Occurrences: 5

Context: ...enizer, image_processor=image_processor)          image_input = self.prepare_image_inputs()          input_imag...

[View in documentation](test_processing_mgp_str.py_docs.md)

### `image_inputs`

Occurrences: 4

Context: ... one specifies torchify=True.         """         image_inputs = [np.random.randint(255, size=(3, 30, 400), dtyp...

[View in documentation](test_processing_mgp_str.py_docs.md)

### `image_processing_class`

Occurrences: 1

Context: ...class MgpstrProcessorTest(unittest.TestCase):     image_processing_class = ViTImageProcessor if is_vision_available() else...

[View in documentation](test_processing_mgp_str.py_docs.md)

### `image_processor`

Occurrences: 30

Context: ...: {"height": 32, "width": 128},         }         image_processor = ViTImageProcessor(**image_processor_map)       ...

[View in documentation](test_processing_mgp_str.py_docs.md)

### `image_processor_add_kwargs`

Occurrences: 2

Context: ...zer(bos_token="(BOS)", eos_token="(EOS)")         image_processor_add_kwargs = self.get_image_processor(do_normalize=False, pa...

[View in documentation](test_processing_mgp_str.py_docs.md)

### `image_processor_dict`

Occurrences: 1

Context: ...sion_available() else None      @property     def image_processor_dict(self):         return self.prepare_image_processo...

[View in documentation](test_processing_mgp_str.py_docs.md)

### `image_processor_map`

Occurrences: 2

Context: ...p.write(json.dumps(vocab_tokens) + "\n")          image_processor_map = {             "do_normalize": False,           ...

[View in documentation](test_processing_mgp_str.py_docs.md)

### `image_processor_type`

Occurrences: 1

Context: ...alse,             "do_resize": True,             "image_processor_type": "ViTImageProcessor",             "resample": 3,...

[View in documentation](test_processing_mgp_str.py_docs.md)

### `image_size`

Occurrences: 1

Context: ...ocessor_dict()      def setUp(self):         self.image_size = (3, 32, 128)         self.tmpdirname = tempfile...

[View in documentation](test_processing_mgp_str.py_docs.md)

### `input_image_proc`

Occurrences: 3

Context: ...mage_input = self.prepare_image_inputs()          input_image_proc = image_processor(image_input, return_tensors="np...

[View in documentation](test_processing_mgp_str.py_docs.md)

### `input_processor`

Occurrences: 2

Context: ...ocessor(image_input, return_tensors="np")         input_processor = processor(images=image_input, return_tensors="n...

[View in documentation](test_processing_mgp_str.py_docs.md)

### `input_str`

Occurrences: 5

Context: ...enizer, image_processor=image_processor)          input_str = "test"          encoded_processor = processor(t...

[View in documentation](test_processing_mgp_str.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...ch, require_vision from transformers.utils import is_torch_available, is_vision_available   if is_torch_available():  ...

[View in documentation](test_processing_mgp_str.py_docs.md)

### `is_vision_available`

Occurrences: 3

Context: ...rom transformers.utils import is_torch_available, is_vision_available   if is_torch_available():     import torch   if ...

[View in documentation](test_processing_mgp_str.py_docs.md)

### `json`

Occurrences: 2

Context: ...Testing suite for the MgpstrProcessor."""  import json import os import shutil import tempfile import un...

[View in documentation](test_processing_mgp_str.py_docs.md)

### `mgp_str`

Occurrences: 1

Context: ...s import MgpstrTokenizer from transformers.models.mgp_str.tokenization_mgp_str import VOCAB_FILES_NAMES fro...

[View in documentation](test_processing_mgp_str.py_docs.md)

### `numpy`

Occurrences: 2

Context: ...rt shutil import tempfile import unittest  import numpy as np import pytest  from transformers import Mgp...

[View in documentation](test_processing_mgp_str.py_docs.md)

### `padding_value`

Occurrences: 2

Context: ...gs = self.get_image_processor(do_normalize=False, padding_value=1.0)          processor = MgpstrProcessor.from_pr...

[View in documentation](test_processing_mgp_str.py_docs.md)

### `pixel_values`

Occurrences: 1

Context: ...      self.assertListEqual(list(inputs.keys()), ["pixel_values", "labels"])          # test if it raises when no...

[View in documentation](test_processing_mgp_str.py_docs.md)

### `predicted_ids`

Occurrences: 3

Context: ...enizer, image_processor=image_processor)          predicted_ids = [[1, 4, 5, 8, 1, 0, 8], [3, 4, 3, 1, 1, 8, 9], ...

[View in documentation](test_processing_mgp_str.py_docs.md)

### `prepare_image_inputs`

Occurrences: 3

Context: ...eed to be overridden.     @require_vision     def prepare_image_inputs(self):         """This function prepares a list o...

[View in documentation](test_processing_mgp_str.py_docs.md)

### `prepare_image_processor_dict`

Occurrences: 1

Context: ...f image_processor_dict(self):         return self.prepare_image_processor_dict()      def setUp(self):         self.image_size =...

[View in documentation](test_processing_mgp_str.py_docs.md)

### `pytest`

Occurrences: 2

Context: ...mpfile import unittest  import numpy as np import pytest  from transformers import MgpstrTokenizer from tr...

[View in documentation](test_processing_mgp_str.py_docs.md)

### `require_torch`

Occurrences: 2

Context: ...ILES_NAMES from transformers.testing_utils import require_torch, require_vision from transformers.utils import is...

[View in documentation](test_processing_mgp_str.py_docs.md)

### `require_vision`

Occurrences: 3

Context: ... transformers.testing_utils import require_torch, require_vision from transformers.utils import is_torch_available...

[View in documentation](test_processing_mgp_str.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ...  input_image_proc = image_processor(image_input, return_tensors="np")         input_processor = processor(images=...

[View in documentation](test_processing_mgp_str.py_docs.md)

### `save_pretrained`

Occurrences: 3

Context: ...mage_processor=image_processor)         processor.save_pretrained(self.tmpdirname)      # We copy here rather than ...

[View in documentation](test_processing_mgp_str.py_docs.md)

### `setUp`

Occurrences: 1

Context: ...turn self.prepare_image_processor_dict()      def setUp(self):         self.image_size = (3, 32, 128)    ...

[View in documentation](test_processing_mgp_str.py_docs.md)

### `shutil`

Occurrences: 2

Context: ...MgpstrProcessor."""  import json import os import shutil import tempfile import unittest  import numpy as ...

[View in documentation](test_processing_mgp_str.py_docs.md)

### `tearDown`

Occurrences: 1

Context: ...om_pretrained(self.tmpdirname, **kwargs)      def tearDown(self):         shutil.rmtree(self.tmpdirname)    ...

[View in documentation](test_processing_mgp_str.py_docs.md)

### `tempfile`

Occurrences: 2

Context: ...r."""  import json import os import shutil import tempfile import unittest  import numpy as np import pytest...

[View in documentation](test_processing_mgp_str.py_docs.md)

### `test_image_processor`

Occurrences: 1

Context: ...ssor.image_processor, ViTImageProcessor)      def test_image_processor(self):         image_processor = self.get_image_p...

[View in documentation](test_processing_mgp_str.py_docs.md)

### `test_processor`

Occurrences: 1

Context: ...ncoded_tok[key], encoded_processor[key])      def test_processor(self):         image_processor = self.get_image_p...

[View in documentation](test_processing_mgp_str.py_docs.md)

### `test_processor_batch_decode`

Occurrences: 1

Context: ...istEqual(decode_strs, decoded_processor)      def test_processor_batch_decode(self):         image_processor = self.get_image_p...

[View in documentation](test_processing_mgp_str.py_docs.md)

### `test_save_load_pretrained_additional_features`

Occurrences: 1

Context: ...ssor.image_processor, ViTImageProcessor)      def test_save_load_pretrained_additional_features(self):         tokenizer = self.get_tokenizer()  ...

[View in documentation](test_processing_mgp_str.py_docs.md)

### `test_save_load_pretrained_default`

Occurrences: 1

Context: ...:         shutil.rmtree(self.tmpdirname)      def test_save_load_pretrained_default(self):         tokenizer = self.get_tokenizer()  ...

[View in documentation](test_processing_mgp_str.py_docs.md)

### `test_tokenizer`

Occurrences: 1

Context: ... input_processor[key].sum(), delta=1e-2)      def test_tokenizer(self):         image_processor = self.get_image_p...

[View in documentation](test_processing_mgp_str.py_docs.md)

### `test_tokenizer_decode`

Occurrences: 1

Context: ...ses(ValueError):             processor()      def test_tokenizer_decode(self):         image_processor = self.get_image_p...

[View in documentation](test_processing_mgp_str.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...gp_str import VOCAB_FILES_NAMES from transformers.testing_utils import require_torch, require_vision from transfo...

[View in documentation](test_processing_mgp_str.py_docs.md)

### `to_json_string`

Occurrences: 4

Context: ...       self.assertEqual(processor.image_processor.to_json_string(), image_processor.to_json_string())         self...

[View in documentation](test_processing_mgp_str.py_docs.md)

### `tokenization_mgp_str`

Occurrences: 1

Context: ... MgpstrTokenizer from transformers.models.mgp_str.tokenization_mgp_str import VOCAB_FILES_NAMES from transformers.testin...

[View in documentation](test_processing_mgp_str.py_docs.md)

### `tokenizer_add_kwargs`

Occurrences: 2

Context: ...ocessor.save_pretrained(self.tmpdirname)          tokenizer_add_kwargs = self.get_tokenizer(bos_token="(BOS)", eos_token...

[View in documentation](test_processing_mgp_str.py_docs.md)

### `torch`

Occurrences: 4

Context: ...n_available   if is_torch_available():     import torch   if is_vision_available():     from PIL import I...

[View in documentation](test_processing_mgp_str.py_docs.md)

### `transformers`

Occurrences: 5

Context: ... unittest  import numpy as np import pytest  from transformers import MgpstrTokenizer from transformers.models.m...

[View in documentation](test_processing_mgp_str.py_docs.md)

### `transformers.models.mgp_str.tokenization_mgp_str`

Occurrences: 1

Context: ...st  from transformers import MgpstrTokenizer from transformers.models.mgp_str.tokenization_mgp_str import VOCAB_FILES_NAMES from transformers.testin...

[View in documentation](test_processing_mgp_str.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...okenization_mgp_str import VOCAB_FILES_NAMES from transformers.testing_utils import require_torch, require_vision from transfo...

[View in documentation](test_processing_mgp_str.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...g_utils import require_torch, require_vision from transformers.utils import is_torch_available, is_vision_available   ...

[View in documentation](test_processing_mgp_str.py_docs.md)

### `unittest`

Occurrences: 2

Context: ...on import os import shutil import tempfile import unittest  import numpy as np import pytest  from transform...

[View in documentation](test_processing_mgp_str.py_docs.md)

### `use_fast`

Occurrences: 1

Context: ... MgpstrProcessor.from_pretrained(self.tmpdirname, use_fast=False)          self.assertEqual(processor.char_t...

[View in documentation](test_processing_mgp_str.py_docs.md)

### `vocab_file`

Occurrences: 3

Context: ...dict(zip(vocab, range(len(vocab))))          self.vocab_file = os.path.join(self.tmpdirname, VOCAB_FILES_NAMES...

[View in documentation](test_processing_mgp_str.py_docs.md)

### `vocab_tokens`

Occurrences: 2

Context: ...u', 'v', 'w', 'x', 'y', 'z']  # fmt: skip         vocab_tokens = dict(zip(vocab, range(len(vocab))))          se...

[View in documentation](test_processing_mgp_str.py_docs.md)

### `wp_input`

Occurrences: 2

Context: ...    bpe_input = torch.randn(1, 27, 50257)         wp_input = torch.randn(1, 27, 30522)          results = pr...

[View in documentation](test_processing_mgp_str.py_docs.md)

### `wp_preds`

Occurrences: 1

Context: ...ated_text", "scores", "char_preds", "bpe_preds", "wp_preds"]) ...

[View in documentation](test_processing_mgp_str.py_docs.md)

