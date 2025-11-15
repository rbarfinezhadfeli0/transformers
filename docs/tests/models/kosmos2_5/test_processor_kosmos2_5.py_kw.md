# Keywords: test_processor_kosmos2_5.py

**File**: `tests/models/kosmos2_5/test_processor_kosmos2_5.py`
**Keywords extracted**: 93

---

## Keyword Index

### `AutoProcessor`

Occurrences: 5

Context: ...ort Image      from transformers import (         AutoProcessor,         AutoTokenizer,         Kosmos2_5ImagePro...

[View in documentation](test_processor_kosmos2_5.py_docs.md)

### `AutoTokenizer`

Occurrences: 3

Context: ...nsformers import (         AutoProcessor,         AutoTokenizer,         Kosmos2_5ImageProcessor,         Kosmos2...

[View in documentation](test_processor_kosmos2_5.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...utf-8 # Copyright 2024 Microsoft Research and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_processor_kosmos2_5.py_docs.md)

### `Image`

Occurrences: 2

Context: ...h   if is_vision_available():     from PIL import Image      from transformers import (         AutoProce...

[View in documentation](test_processor_kosmos2_5.py_docs.md)

### `Kosmos2_5ProcessorTest`

Occurrences: 1

Context: ...ainedTokenizerFast,     )   @require_vision class Kosmos2_5ProcessorTest(ProcessorTesterMixin, unittest.TestCase):     pro...

[View in documentation](test_processor_kosmos2_5.py_docs.md)

### `PreTrainedTokenizerFast`

Occurrences: 2

Context: ...ageProcessor,         Kosmos2_5Processor,         PreTrainedTokenizerFast,     )   @require_vision class Kosmos2_5Processor...

[View in documentation](test_processor_kosmos2_5.py_docs.md)

### `ProcessorTesterMixin`

Occurrences: 2

Context: ..._available  from ...test_processing_common import ProcessorTesterMixin, url_to_local_path   if is_vision_available():   ...

[View in documentation](test_processor_kosmos2_5.py_docs.md)

### `TemporaryDirectory`

Occurrences: 2

Context: ...ort tempfile import unittest from tempfile import TemporaryDirectory  import numpy as np import pytest  from transform...

[View in documentation](test_processor_kosmos2_5.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...os2_5ProcessorTest(ProcessorTesterMixin, unittest.TestCase):     processor_class = Kosmos2_5Processor     im...

[View in documentation](test_processor_kosmos2_5.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...hen no input is passed         with pytest.raises(ValueError):             processor()      @require_torch    ...

[View in documentation](test_processor_kosmos2_5.py_docs.md)

### `all_kwargs`

Occurrences: 4

Context: ...    # Define the kwargs for each modality         all_kwargs = {             "common_kwargs": {"return_tensors...

[View in documentation](test_processor_kosmos2_5.py_docs.md)

### `assert_allclose`

Occurrences: 4

Context: ...patches.shape, (1, 4096, 770))         np.testing.assert_allclose(             outputs.flattened_patches[0][1][:10]...

[View in documentation](test_processor_kosmos2_5.py_docs.md)

### `attention_mask`

Occurrences: 3

Context: ...            "flattened_patches",                 "attention_mask",                 "width",                 "heigh...

[View in documentation](test_processor_kosmos2_5.py_docs.md)

### `batch_decode`

Occurrences: 2

Context: ... 1, 8, 9]]          decoded_processor = processor.batch_decode(predicted_ids)         decoded_tok = tokenizer.ba...

[View in documentation](test_processor_kosmos2_5.py_docs.md)

### `batch_size`

Occurrences: 2

Context: ...or)          input_str = self.prepare_text_inputs(batch_size=2)         image_input = self.prepare_image_input...

[View in documentation](test_processor_kosmos2_5.py_docs.md)

### `bos_token`

Occurrences: 2

Context: ...        tokenizer_add_kwargs = self.get_tokenizer(bos_token="(BOS)", eos_token="(EOS)")         image_process...

[View in documentation](test_processor_kosmos2_5.py_docs.md)

### `common_kwargs`

Occurrences: 2

Context: ...each modality         all_kwargs = {             "common_kwargs": {"return_tensors": "pt"},             "images_k...

[View in documentation](test_processor_kosmos2_5.py_docs.md)

### `decoded_processor`

Occurrences: 2

Context: ..., 5, 8, 1, 0, 8], [3, 4, 3, 1, 1, 8, 9]]          decoded_processor = processor.batch_decode(predicted_ids)         d...

[View in documentation](test_processor_kosmos2_5.py_docs.md)

### `decoded_tok`

Occurrences: 2

Context: ...r = processor.batch_decode(predicted_ids)         decoded_tok = tokenizer.batch_decode(predicted_ids)          ...

[View in documentation](test_processor_kosmos2_5.py_docs.md)

### `do_normalize`

Occurrences: 2

Context: ...e_processor_add_kwargs = self.get_image_processor(do_normalize=False, padding_value=1.0)          processor = Ko...

[View in documentation](test_processor_kosmos2_5.py_docs.md)

### `eos_token`

Occurrences: 2

Context: ...dd_kwargs = self.get_tokenizer(bos_token="(BOS)", eos_token="(EOS)")         image_processor_add_kwargs = sel...

[View in documentation](test_processor_kosmos2_5.py_docs.md)

### `expected_attention_mask`

Occurrences: 3

Context: ...[100288],             [100282],         ]         expected_attention_mask = [[1], [1]]          image = load_image(url)    ...

[View in documentation](test_processor_kosmos2_5.py_docs.md)

### `expected_input_ids`

Occurrences: 5

Context: ...s-2.5")         texts = ["<md>", "<ocr>"]         expected_input_ids = [             [100288],             [100282],  ...

[View in documentation](test_processor_kosmos2_5.py_docs.md)

### `flattened_patches`

Occurrences: 16

Context: ...ass = Kosmos2_5Processor     images_input_name = "flattened_patches"      def setUp(self):         self.tmpdirname = ...

[View in documentation](test_processor_kosmos2_5.py_docs.md)

### `from_pretrained`

Occurrences: 9

Context: ...mageProcessor()         tokenizer = AutoTokenizer.from_pretrained("microsoft/kosmos-2.5")         processor = Kosmo...

[View in documentation](test_processor_kosmos2_5.py_docs.md)

### `get_attributes`

Occurrences: 6

Context: ... if "image_processor" not in self.processor_class.get_attributes():             self.skipTest(f"image_processor at...

[View in documentation](test_processor_kosmos2_5.py_docs.md)

### `get_component`

Occurrences: 12

Context: ...processor_class}")         image_processor = self.get_component("image_processor", max_patches=1024, patch_size={...

[View in documentation](test_processor_kosmos2_5.py_docs.md)

### `get_image_processor`

Occurrences: 5

Context: ...ned(self.tmpdirname, **kwargs).tokenizer      def get_image_processor(self, **kwargs):         return AutoProcessor.fro...

[View in documentation](test_processor_kosmos2_5.py_docs.md)

### `get_tokenizer`

Occurrences: 5

Context: ...ocessor.save_pretrained(self.tmpdirname)      def get_tokenizer(self, **kwargs):         return AutoProcessor.fro...

[View in documentation](test_processor_kosmos2_5.py_docs.md)

### `get_vocab`

Occurrences: 2

Context: ...  )          self.assertEqual(processor.tokenizer.get_vocab(), tokenizer_add_kwargs.get_vocab())         self...

[View in documentation](test_processor_kosmos2_5.py_docs.md)

### `image_embeds_position_mask`

Occurrences: 3

Context: ...t",                 "input_ids",                 "image_embeds_position_mask",             ],         )         # test if it r...

[View in documentation](test_processor_kosmos2_5.py_docs.md)

### `image_input`

Occurrences: 14

Context: ...or)          input_str = "This is a test"         image_input = self.prepare_image_inputs()          # both ima...

[View in documentation](test_processor_kosmos2_5.py_docs.md)

### `image_path`

Occurrences: 3

Context: ...hich the expected values here are grabbed         image_path = os.path.join(self.tmpdirname, "image.png")     ...

[View in documentation](test_processor_kosmos2_5.py_docs.md)

### `image_processor`

Occurrences: 52

Context: ...     self.tmpdirname = tempfile.mkdtemp()         image_processor = Kosmos2_5ImageProcessor()         tokenizer = A...

[View in documentation](test_processor_kosmos2_5.py_docs.md)

### `image_processor_add_kwargs`

Occurrences: 2

Context: ...zer(bos_token="(BOS)", eos_token="(EOS)")         image_processor_add_kwargs = self.get_image_processor(do_normalize=False, pa...

[View in documentation](test_processor_kosmos2_5.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...port numpy as np import pytest  from transformers.image_utils import load_image from transformers.testing_utils...

[View in documentation](test_processor_kosmos2_5.py_docs.md)

### `images_input_name`

Occurrences: 1

Context: ...se):     processor_class = Kosmos2_5Processor     images_input_name = "flattened_patches"      def setUp(self):      ...

[View in documentation](test_processor_kosmos2_5.py_docs.md)

### `images_kwargs`

Occurrences: 2

Context: ...n_kwargs": {"return_tensors": "pt"},             "images_kwargs": {"max_patches": 1024},             "text_kwargs...

[View in documentation](test_processor_kosmos2_5.py_docs.md)

### `input_ids`

Occurrences: 7

Context: ...idth",                 "height",                 "input_ids",                 "image_embeds_position_mask",  ...

[View in documentation](test_processor_kosmos2_5.py_docs.md)

### `input_str`

Occurrences: 14

Context: ...enizer, image_processor=image_processor)          input_str = "This is a test"         image_input = self.pre...

[View in documentation](test_processor_kosmos2_5.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ... require_vision, ) from transformers.utils import is_vision_available  from ...test_processing_common import ProcessorT...

[View in documentation](test_processor_kosmos2_5.py_docs.md)

### `load_image`

Occurrences: 2

Context: ...port pytest  from transformers.image_utils import load_image from transformers.testing_utils import (     requ...

[View in documentation](test_processor_kosmos2_5.py_docs.md)

### `max_length`

Occurrences: 11

Context: ...      tokenizer = self.get_component("tokenizer", max_length=117, padding="max_length")          processor = s...

[View in documentation](test_processor_kosmos2_5.py_docs.md)

### `max_patches`

Occurrences: 7

Context: ...processor = self.get_component("image_processor", max_patches=1024, patch_size={"height": 8, "width": 8})      ...

[View in documentation](test_processor_kosmos2_5.py_docs.md)

### `numpy`

Occurrences: 11

Context: ...t from tempfile import TemporaryDirectory  import numpy as np import pytest  from transformers.image_util...

[View in documentation](test_processor_kosmos2_5.py_docs.md)

### `padding_value`

Occurrences: 2

Context: ...gs = self.get_image_processor(do_normalize=False, padding_value=1.0)          processor = Kosmos2_5Processor.from...

[View in documentation](test_processor_kosmos2_5.py_docs.md)

### `patch_size`

Occurrences: 1

Context: ...et_component("image_processor", max_patches=1024, patch_size={"height": 8, "width": 8})         tokenizer = se...

[View in documentation](test_processor_kosmos2_5.py_docs.md)

### `pixel_values`

Occurrences: 2

Context: ...2.5 processor return "flattened_patches" and not "pixel_values"         if "image_processor" not in self.process...

[View in documentation](test_processor_kosmos2_5.py_docs.md)

### `predicted_ids`

Occurrences: 3

Context: ...enizer, image_processor=image_processor)          predicted_ids = [[1, 4, 5, 8, 1, 0, 8], [3, 4, 3, 1, 1, 8, 9]] ...

[View in documentation](test_processor_kosmos2_5.py_docs.md)

### `prepare_image_inputs`

Occurrences: 7

Context: ...str = "This is a test"         image_input = self.prepare_image_inputs()          # both image and text         inputs =...

[View in documentation](test_processor_kosmos2_5.py_docs.md)

### `prepare_text_inputs`

Occurrences: 6

Context: ...typed_kwargs(processor)          input_str = self.prepare_text_inputs()         image_input = self.prepare_image_inputs...

[View in documentation](test_processor_kosmos2_5.py_docs.md)

### `processor_class`

Occurrences: 19

Context: ...est(ProcessorTesterMixin, unittest.TestCase):     processor_class = Kosmos2_5Processor     images_input_name = "fla...

[View in documentation](test_processor_kosmos2_5.py_docs.md)

### `pytest`

Occurrences: 2

Context: ...ort TemporaryDirectory  import numpy as np import pytest  from transformers.image_utils import load_image ...

[View in documentation](test_processor_kosmos2_5.py_docs.md)

### `reloaded_image_processor`

Occurrences: 3

Context: ...ge_processor.save_pretrained(tmp_dir)             reloaded_image_processor = Kosmos2_5ImageProcessor.from_pretrained(tmp_dir...

[View in documentation](test_processor_kosmos2_5.py_docs.md)

### `require_torch`

Occurrences: 9

Context: ...mage from transformers.testing_utils import (     require_torch,     require_vision, ) from transformers.utils im...

[View in documentation](test_processor_kosmos2_5.py_docs.md)

### `require_vision`

Occurrences: 8

Context: ...ers.testing_utils import (     require_torch,     require_vision, ) from transformers.utils import is_vision_avail...

[View in documentation](test_processor_kosmos2_5.py_docs.md)

### `rescale_factor`

Occurrences: 4

Context: ...   # Rewrite as KOSMOS-2.5 processor doesn't use `rescale_factor`         if "image_processor" not in self.process...

[View in documentation](test_processor_kosmos2_5.py_docs.md)

### `return_tensors`

Occurrences: 4

Context: ..._str,             images=image_input,             return_tensors="pt",             max_patches=1024,             p...

[View in documentation](test_processor_kosmos2_5.py_docs.md)

### `save_pretrained`

Occurrences: 3

Context: ...sor(image_processor, tokenizer)         processor.save_pretrained(self.tmpdirname)      def get_tokenizer(self, **k...

[View in documentation](test_processor_kosmos2_5.py_docs.md)

### `setUp`

Occurrences: 1

Context: ... images_input_name = "flattened_patches"      def setUp(self):         self.tmpdirname = tempfile.mkdtemp...

[View in documentation](test_processor_kosmos2_5.py_docs.md)

### `shutil`

Occurrences: 2

Context: ... limitations under the License.  import os import shutil import tempfile import unittest from tempfile imp...

[View in documentation](test_processor_kosmos2_5.py_docs.md)

### `skip_processor_without_typed_kwargs`

Occurrences: 7

Context: ...er, image_processor=image_processor)         self.skip_processor_without_typed_kwargs(processor)          input_str = self.prepare_text...

[View in documentation](test_processor_kosmos2_5.py_docs.md)

### `tearDown`

Occurrences: 1

Context: ...lf.tmpdirname, **kwargs).image_processor      def tearDown(self):         shutil.rmtree(self.tmpdirname)    ...

[View in documentation](test_processor_kosmos2_5.py_docs.md)

### `tempfile`

Occurrences: 3

Context: ...nder the License.  import os import shutil import tempfile import unittest from tempfile import TemporaryDir...

[View in documentation](test_processor_kosmos2_5.py_docs.md)

### `test_can_load_various_tokenizers`

Occurrences: 1

Context: ...istEqual(decoded_tok, decoded_processor)      def test_can_load_various_tokenizers(self):         for checkpoint in ["microsoft/kosm...

[View in documentation](test_processor_kosmos2_5.py_docs.md)

### `test_full_processor`

Occurrences: 1

Context: ..."input_ids"][0]), 76)      @require_torch     def test_full_processor(self):         url = url_to_local_path("https://h...

[View in documentation](test_processor_kosmos2_5.py_docs.md)

### `test_image_procesor_load_save_reload`

Occurrences: 1

Context: ...:         shutil.rmtree(self.tmpdirname)      def test_image_procesor_load_save_reload(self):         # make sure load from Hub repo. ->...

[View in documentation](test_processor_kosmos2_5.py_docs.md)

### `test_image_processor`

Occurrences: 1

Context: ...osmos-2.5 must have both image and text")     def test_image_processor(self):         pass      @unittest.skip(reason="k...

[View in documentation](test_processor_kosmos2_5.py_docs.md)

### `test_image_processor_defaults_preserved_by_image_kwargs`

Occurrences: 1

Context: ...)      @require_torch     @require_vision     def test_image_processor_defaults_preserved_by_image_kwargs(self):         # Rewrite as KOSMOS-2.5 processor ...

[View in documentation](test_processor_kosmos2_5.py_docs.md)

### `test_kwargs_overrides_default_image_processor_kwargs`

Occurrences: 1

Context: ...)      @require_torch     @require_vision     def test_kwargs_overrides_default_image_processor_kwargs(self):         # Rewrite as KOSMOS-2.5 processor ...

[View in documentation](test_processor_kosmos2_5.py_docs.md)

### `test_model_input_names`

Occurrences: 1

Context: ... tokenizer.__class__)      @require_torch     def test_model_input_names(self):         image_processor = self.get_image_p...

[View in documentation](test_processor_kosmos2_5.py_docs.md)

### `test_processing_common`

Occurrences: 1

Context: ...formers.utils import is_vision_available  from ...test_processing_common import ProcessorTesterMixin, url_to_local_path   ...

[View in documentation](test_processor_kosmos2_5.py_docs.md)

### `test_save_load_pretrained_additional_features`

Occurrences: 1

Context: ...eloaded_image_processor.to_json_string()      def test_save_load_pretrained_additional_features(self):         processor = Kosmos2_5Processor(tok...

[View in documentation](test_processor_kosmos2_5.py_docs.md)

### `test_structured_kwargs_nested`

Occurrences: 1

Context: ...)      @require_torch     @require_vision     def test_structured_kwargs_nested(self):         # Rewrite as KOSMOS-2.5 processor ...

[View in documentation](test_processor_kosmos2_5.py_docs.md)

### `test_structured_kwargs_nested_from_dict`

Occurrences: 1

Context: ...)      @require_torch     @require_vision     def test_structured_kwargs_nested_from_dict(self):         # Rewrite as KOSMOS-2.5 processor ...

[View in documentation](test_processor_kosmos2_5.py_docs.md)

### `test_tokenizer`

Occurrences: 1

Context: ...osmos-2.5 must have both image and text")     def test_tokenizer(self):         pass      def test_tokenizer_decod...

[View in documentation](test_processor_kosmos2_5.py_docs.md)

### `test_tokenizer_decode`

Occurrences: 1

Context: ...  def test_tokenizer(self):         pass      def test_tokenizer_decode(self):         image_processor = self.get_image_p...

[View in documentation](test_processor_kosmos2_5.py_docs.md)

### `test_unstructured_kwargs`

Occurrences: 1

Context: ...)      @require_torch     @require_vision     def test_unstructured_kwargs(self):         # Rewrite as KOSMOS-2.5 processor ...

[View in documentation](test_processor_kosmos2_5.py_docs.md)

### `test_unstructured_kwargs_batched`

Occurrences: 1

Context: ...)      @require_torch     @require_vision     def test_unstructured_kwargs_batched(self):         # Rewrite as KOSMOS-2.5 processor ...

[View in documentation](test_processor_kosmos2_5.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...s.image_utils import load_image from transformers.testing_utils import (     require_torch,     require_vision, )...

[View in documentation](test_processor_kosmos2_5.py_docs.md)

### `text_kwargs`

Occurrences: 2

Context: ...ages_kwargs": {"max_patches": 1024},             "text_kwargs": {"padding": "max_length", "max_length": 76},   ...

[View in documentation](test_processor_kosmos2_5.py_docs.md)

### `tmp_dir`

Occurrences: 3

Context: ...kosmos-2.5")         with TemporaryDirectory() as tmp_dir:             image_processor.save_pretrained(tmp_...

[View in documentation](test_processor_kosmos2_5.py_docs.md)

### `to_dict`

Occurrences: 2

Context: ...ained(tmp_dir)             assert image_processor.to_dict() == reloaded_image_processor.to_dict()          ...

[View in documentation](test_processor_kosmos2_5.py_docs.md)

### `to_json_string`

Occurrences: 4

Context: ...ssor.to_dict()             assert image_processor.to_json_string() == reloaded_image_processor.to_json_string()   ...

[View in documentation](test_processor_kosmos2_5.py_docs.md)

### `tokenizer_add_kwargs`

Occurrences: 2

Context: ...ocessor.save_pretrained(self.tmpdirname)          tokenizer_add_kwargs = self.get_tokenizer(bos_token="(BOS)", eos_token...

[View in documentation](test_processor_kosmos2_5.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...Directory  import numpy as np import pytest  from transformers.image_utils import load_image from transformers.t...

[View in documentation](test_processor_kosmos2_5.py_docs.md)

### `transformers.image_utils`

Occurrences: 1

Context: ...Directory  import numpy as np import pytest  from transformers.image_utils import load_image from transformers.testing_utils...

[View in documentation](test_processor_kosmos2_5.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...m transformers.image_utils import load_image from transformers.testing_utils import (     require_torch,     require_vision, )...

[View in documentation](test_processor_kosmos2_5.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...t (     require_torch,     require_vision, ) from transformers.utils import is_vision_available  from ...test_processi...

[View in documentation](test_processor_kosmos2_5.py_docs.md)

### `unittest`

Occurrences: 4

Context: ....  import os import shutil import tempfile import unittest from tempfile import TemporaryDirectory  import n...

[View in documentation](test_processor_kosmos2_5.py_docs.md)

### `url_to_local_path`

Occurrences: 2

Context: ...st_processing_common import ProcessorTesterMixin, url_to_local_path   if is_vision_available():     from PIL import I...

[View in documentation](test_processor_kosmos2_5.py_docs.md)

### `which`

Occurrences: 1

Context: ...match the official (microsoft) Kosmos-2 demo from which the expected values here are grabbed         imag...

[View in documentation](test_processor_kosmos2_5.py_docs.md)

