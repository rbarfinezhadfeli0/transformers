# Keywords: test_processing_idefics.py

**File**: `tests/models/idefics/test_processing_idefics.py`
**Keywords extracted**: 68

---

## Keyword Index

### `AutoProcessor`

Occurrences: 3

Context: ...mport numpy as np  from transformers import (     AutoProcessor,     IdeficsImageProcessor,     IdeficsProcessor,...

[View in documentation](test_processing_idefics.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2022 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_processing_idefics.py_docs.md)

### `IdeficsImageProcessor`

Occurrences: 3

Context: ...from transformers import (     AutoProcessor,     IdeficsImageProcessor,     IdeficsProcessor,     LlamaTokenizerFast,   ...

[View in documentation](test_processing_idefics.py_docs.md)

### `IdeficsProcessor`

Occurrences: 9

Context: ...    AutoProcessor,     IdeficsImageProcessor,     IdeficsProcessor,     LlamaTokenizerFast,     PreTrainedTokenizerF...

[View in documentation](test_processing_idefics.py_docs.md)

### `IdeficsProcessorTest`

Occurrences: 1

Context: ...port Image   @require_torch @require_vision class IdeficsProcessorTest(ProcessorTesterMixin, unittest.TestCase):     pro...

[View in documentation](test_processing_idefics.py_docs.md)

### `Image`

Occurrences: 2

Context: ...ch  if is_vision_available():     from PIL import Image   @require_torch @require_vision class IdeficsPro...

[View in documentation](test_processing_idefics.py_docs.md)

### `LlamaTokenizerFast`

Occurrences: 2

Context: ... IdeficsImageProcessor,     IdeficsProcessor,     LlamaTokenizerFast,     PreTrainedTokenizerFast, ) from transformers...

[View in documentation](test_processing_idefics.py_docs.md)

### `PreTrainedTokenizerFast`

Occurrences: 2

Context: ...    IdeficsProcessor,     LlamaTokenizerFast,     PreTrainedTokenizerFast, ) from transformers.testing_utils import require...

[View in documentation](test_processing_idefics.py_docs.md)

### `ProcessorTesterMixin`

Occurrences: 2

Context: ..._available  from ...test_processing_common import ProcessorTesterMixin   if is_torch_available():     import torch  if i...

[View in documentation](test_processing_idefics.py_docs.md)

### `TemporaryDirectory`

Occurrences: 1

Context: ..._additional_features(self):         with tempfile.TemporaryDirectory() as tmpdir:             processor = IdeficsProce...

[View in documentation](test_processing_idefics.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...eficsProcessorTest(ProcessorTesterMixin, unittest.TestCase):     processor_class = IdeficsProcessor      @cl...

[View in documentation](test_processing_idefics.py_docs.md)

### `attention_mask`

Occurrences: 5

Context: ...  cls.input_keys = ["pixel_values", "input_ids", "attention_mask", "image_attention_mask"]      def get_tokenizer(...

[View in documentation](test_processing_idefics.py_docs.md)

### `batch_decode`

Occurrences: 2

Context: ... 1, 8, 9]]          decoded_processor = processor.batch_decode(predicted_ids)         decoded_tok = tokenizer.ba...

[View in documentation](test_processing_idefics.py_docs.md)

### `bos_token`

Occurrences: 2

Context: ...        tokenizer_add_kwargs = self.get_tokenizer(bos_token="(BOS)", eos_token="(EOS)")             image_pro...

[View in documentation](test_processing_idefics.py_docs.md)

### `decoded_longest`

Occurrences: 4

Context: ...nizer.decode(max_length["input_ids"][-1])         decoded_longest = processor.tokenizer.decode(longest["input_ids"]...

[View in documentation](test_processing_idefics.py_docs.md)

### `decoded_max_length`

Occurrences: 4

Context: ...rue, max_length=30, return_tensors="pt")          decoded_max_length = processor.tokenizer.decode(max_length["input_id...

[View in documentation](test_processing_idefics.py_docs.md)

### `decoded_processor`

Occurrences: 2

Context: ..., 5, 8, 1, 0, 8], [3, 4, 3, 1, 1, 8, 9]]          decoded_processor = processor.batch_decode(predicted_ids)         d...

[View in documentation](test_processing_idefics.py_docs.md)

### `decoded_tok`

Occurrences: 2

Context: ...r = processor.batch_decode(predicted_ids)         decoded_tok = tokenizer.batch_decode(predicted_ids)          ...

[View in documentation](test_processing_idefics.py_docs.md)

### `do_normalize`

Occurrences: 2

Context: ...e_processor_add_kwargs = self.get_image_processor(do_normalize=False, padding_value=1.0)              processor ...

[View in documentation](test_processing_idefics.py_docs.md)

### `eos_token`

Occurrences: 2

Context: ...dd_kwargs = self.get_tokenizer(bos_token="(BOS)", eos_token="(EOS)")             image_processor_add_kwargs =...

[View in documentation](test_processing_idefics.py_docs.md)

### `from_pretrained`

Occurrences: 4

Context: ...sors="pt")         tokenizer = LlamaTokenizerFast.from_pretrained("HuggingFaceM4/tiny-random-idefics")          pro...

[View in documentation](test_processing_idefics.py_docs.md)

### `get_image_processor`

Occurrences: 7

Context: ...ned(self.tmpdirname, **kwargs).tokenizer      def get_image_processor(self, **kwargs):         return AutoProcessor.fro...

[View in documentation](test_processing_idefics.py_docs.md)

### `get_tokenizer`

Occurrences: 7

Context: ...attention_mask", "image_attention_mask"]      def get_tokenizer(self, **kwargs):         return AutoProcessor.fro...

[View in documentation](test_processing_idefics.py_docs.md)

### `get_vocab`

Occurrences: 2

Context: ...  )          self.assertEqual(processor.tokenizer.get_vocab(), tokenizer_add_kwargs.get_vocab())         self...

[View in documentation](test_processing_idefics.py_docs.md)

### `ignore_errors`

Occurrences: 1

Context: ...Class(cls):         shutil.rmtree(cls.tmpdirname, ignore_errors=True)      def prepare_prompts(self):         """...

[View in documentation](test_processing_idefics.py_docs.md)

### `image_attention_mask`

Occurrences: 1

Context: ... ["pixel_values", "input_ids", "attention_mask", "image_attention_mask"]      def get_tokenizer(self, **kwargs):        ...

[View in documentation](test_processing_idefics.py_docs.md)

### `image_processor`

Occurrences: 18

Context: ...     cls.tmpdirname = tempfile.mkdtemp()          image_processor = IdeficsImageProcessor(return_tensors="pt")     ...

[View in documentation](test_processing_idefics.py_docs.md)

### `image_processor_add_kwargs`

Occurrences: 2

Context: ...bos_token="(BOS)", eos_token="(EOS)")             image_processor_add_kwargs = self.get_image_processor(do_normalize=False, pa...

[View in documentation](test_processing_idefics.py_docs.md)

### `input_ids`

Occurrences: 5

Context: ...name)          cls.input_keys = ["pixel_values", "input_ids", "attention_mask", "image_attention_mask"]      ...

[View in documentation](test_processing_idefics.py_docs.md)

### `input_keys`

Occurrences: 2

Context: ...ssor.save_pretrained(cls.tmpdirname)          cls.input_keys = ["pixel_values", "input_ids", "attention_mask",...

[View in documentation](test_processing_idefics.py_docs.md)

### `input_processor`

Occurrences: 2

Context: ...        # test that all prompts succeeded         input_processor = processor(text=prompts, return_tensors="pt", pa...

[View in documentation](test_processing_idefics.py_docs.md)

### `is_tensor`

Occurrences: 1

Context: ... key in self.input_keys:             assert torch.is_tensor(input_processor[key])      def test_tokenizer_dec...

[View in documentation](test_processing_idefics.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...ch, require_vision from transformers.utils import is_torch_available, is_vision_available  from ...test_processing_com...

[View in documentation](test_processing_idefics.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...rom transformers.utils import is_torch_available, is_vision_available  from ...test_processing_common import ProcessorT...

[View in documentation](test_processing_idefics.py_docs.md)

### `max_length`

Occurrences: 12

Context: ...for prompt in self.prepare_prompts()[2]]          max_length = processor(text=prompts, padding="max_length", t...

[View in documentation](test_processing_idefics.py_docs.md)

### `num_images`

Occurrences: 2

Context: ...unction prepares a list of PIL images"""          num_images = 2         images = [np.random.randint(255, size...

[View in documentation](test_processing_idefics.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...rt shutil import tempfile import unittest  import numpy as np  from transformers import (     AutoProcess...

[View in documentation](test_processing_idefics.py_docs.md)

### `padding_side`

Occurrences: 2

Context: ...rocessor()         tokenizer = self.get_tokenizer(padding_side="right")          processor = IdeficsProcessor(to...

[View in documentation](test_processing_idefics.py_docs.md)

### `padding_value`

Occurrences: 2

Context: ...gs = self.get_image_processor(do_normalize=False, padding_value=1.0)              processor = IdeficsProcessor.fr...

[View in documentation](test_processing_idefics.py_docs.md)

### `pixel_values`

Occurrences: 1

Context: ...ained(cls.tmpdirname)          cls.input_keys = ["pixel_values", "input_ids", "attention_mask", "image_attention...

[View in documentation](test_processing_idefics.py_docs.md)

### `predicted_attention_masks`

Occurrences: 6

Context: ...unk><unk><unk><unk><unk><unk>",         ]         predicted_attention_masks = [             ([1] * 10) + ([0] * 9),          ...

[View in documentation](test_processing_idefics.py_docs.md)

### `predicted_ids`

Occurrences: 3

Context: ...or=image_processor, return_tensors="pt")          predicted_ids = [[1, 4, 5, 8, 1, 0, 8], [3, 4, 3, 1, 1, 8, 9]] ...

[View in documentation](test_processing_idefics.py_docs.md)

### `predicted_tokens`

Occurrences: 6

Context: ...or=image_processor, return_tensors="pt")          predicted_tokens = [             "<s> Describe this image.\nAssist...

[View in documentation](test_processing_idefics.py_docs.md)

### `prepare_prompts`

Occurrences: 4

Context: ...tree(cls.tmpdirname, ignore_errors=True)      def prepare_prompts(self):         """This function prepares a list o...

[View in documentation](test_processing_idefics.py_docs.md)

### `processor_class`

Occurrences: 1

Context: ...est(ProcessorTesterMixin, unittest.TestCase):     processor_class = IdeficsProcessor      @classmethod     def setU...

[View in documentation](test_processing_idefics.py_docs.md)

### `require_torch`

Occurrences: 2

Context: ...zerFast, ) from transformers.testing_utils import require_torch, require_vision from transformers.utils import is...

[View in documentation](test_processing_idefics.py_docs.md)

### `require_vision`

Occurrences: 2

Context: ... transformers.testing_utils import require_torch, require_vision from transformers.utils import is_torch_available...

[View in documentation](test_processing_idefics.py_docs.md)

### `return_tensors`

Occurrences: 6

Context: ...          image_processor = IdeficsImageProcessor(return_tensors="pt")         tokenizer = LlamaTokenizerFast.from...

[View in documentation](test_processing_idefics.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...or(image_processor, tokenizer)          processor.save_pretrained(cls.tmpdirname)          cls.input_keys = ["pixel...

[View in documentation](test_processing_idefics.py_docs.md)

### `setUpClass`

Occurrences: 1

Context: ...lass = IdeficsProcessor      @classmethod     def setUpClass(cls):         cls.tmpdirname = tempfile.mkdtemp()...

[View in documentation](test_processing_idefics.py_docs.md)

### `shutil`

Occurrences: 2

Context: ...ions and # limitations under the License.  import shutil import tempfile import unittest  import numpy as ...

[View in documentation](test_processing_idefics.py_docs.md)

### `tearDownClass`

Occurrences: 1

Context: ...kwargs).image_processor      @classmethod     def tearDownClass(cls):         shutil.rmtree(cls.tmpdirname, ignor...

[View in documentation](test_processing_idefics.py_docs.md)

### `tempfile`

Occurrences: 3

Context: ...itations under the License.  import shutil import tempfile import unittest  import numpy as np  from transfo...

[View in documentation](test_processing_idefics.py_docs.md)

### `test_processing_common`

Occurrences: 1

Context: ... is_torch_available, is_vision_available  from ...test_processing_common import ProcessorTesterMixin   if is_torch_availab...

[View in documentation](test_processing_idefics.py_docs.md)

### `test_processor`

Occurrences: 1

Context: ....image_processor, IdeficsImageProcessor)      def test_processor(self):         image_processor = self.get_image_p...

[View in documentation](test_processing_idefics.py_docs.md)

### `test_save_load_pretrained_additional_features`

Occurrences: 1

Context: ...    ],         ]          return prompts      def test_save_load_pretrained_additional_features(self):         with tempfile.TemporaryDirectory()...

[View in documentation](test_processing_idefics.py_docs.md)

### `test_tokenizer_decode`

Occurrences: 1

Context: ...rt torch.is_tensor(input_processor[key])      def test_tokenizer_decode(self):         image_processor = self.get_image_p...

[View in documentation](test_processing_idefics.py_docs.md)

### `test_tokenizer_left_padding`

Occurrences: 1

Context: ....tolist(), predicted_attention_masks[0])      def test_tokenizer_left_padding(self):         """Identical to test_tokenizer_pad...

[View in documentation](test_processing_idefics.py_docs.md)

### `test_tokenizer_padding`

Occurrences: 2

Context: ...istEqual(decoded_tok, decoded_processor)      def test_tokenizer_padding(self):         image_processor = self.get_image_p...

[View in documentation](test_processing_idefics.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...     PreTrainedTokenizerFast, ) from transformers.testing_utils import require_torch, require_vision from transfo...

[View in documentation](test_processing_idefics.py_docs.md)

### `to_json_string`

Occurrences: 2

Context: ...       self.assertEqual(processor.image_processor.to_json_string(), image_processor_add_kwargs.to_json_string())  ...

[View in documentation](test_processing_idefics.py_docs.md)

### `tokenizer_add_kwargs`

Occurrences: 2

Context: ...   processor.save_pretrained(tmpdir)              tokenizer_add_kwargs = self.get_tokenizer(bos_token="(BOS)", eos_token...

[View in documentation](test_processing_idefics.py_docs.md)

### `torch`

Occurrences: 2

Context: ...TesterMixin   if is_torch_available():     import torch  if is_vision_available():     from PIL import Im...

[View in documentation](test_processing_idefics.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...empfile import unittest  import numpy as np  from transformers import (     AutoProcessor,     IdeficsImageProce...

[View in documentation](test_processing_idefics.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...okenizerFast,     PreTrainedTokenizerFast, ) from transformers.testing_utils import require_torch, require_vision from transfo...

[View in documentation](test_processing_idefics.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...g_utils import require_torch, require_vision from transformers.utils import is_torch_available, is_vision_available  f...

[View in documentation](test_processing_idefics.py_docs.md)

### `unittest`

Occurrences: 2

Context: ...he License.  import shutil import tempfile import unittest  import numpy as np  from transformers import (  ...

[View in documentation](test_processing_idefics.py_docs.md)

