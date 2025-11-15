# Keywords: test_processing_bridgetower.py

**File**: `tests/models/bridgetower/test_processing_bridgetower.py`
**Keywords extracted**: 57

---

## Keyword Index

### `AutoProcessor`

Occurrences: 3

Context: ...ailable():     from transformers import (         AutoProcessor,         BridgeTowerImageProcessor,         Bridg...

[View in documentation](test_processing_bridgetower.py_docs.md)

### `BridgeTower`

Occurrences: 1

Context: ...tokenizer = RobertaTokenizerFast.from_pretrained("BridgeTower/bridgetower-large-itm-mlm-itc")          processo...

[View in documentation](test_processing_bridgetower.py_docs.md)

### `BridgeTowerImageProcessor`

Occurrences: 2

Context: ...nsformers import (         AutoProcessor,         BridgeTowerImageProcessor,         BridgeTowerProcessor,         RobertaTok...

[View in documentation](test_processing_bridgetower.py_docs.md)

### `BridgeTowerProcessor`

Occurrences: 3

Context: ...essor,         BridgeTowerImageProcessor,         BridgeTowerProcessor,         RobertaTokenizerFast,     )   @require_v...

[View in documentation](test_processing_bridgetower.py_docs.md)

### `BridgeTowerProcessorTest`

Occurrences: 1

Context: ...bertaTokenizerFast,     )   @require_vision class BridgeTowerProcessorTest(ProcessorTesterMixin, unittest.TestCase):     pro...

[View in documentation](test_processing_bridgetower.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2023 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_processing_bridgetower.py_docs.md)

### `ProcessorTesterMixin`

Occurrences: 2

Context: ..._available  from ...test_processing_common import ProcessorTesterMixin   if is_vision_available():     from transformers...

[View in documentation](test_processing_bridgetower.py_docs.md)

### `RobertaTokenizerFast`

Occurrences: 2

Context: ...eProcessor,         BridgeTowerProcessor,         RobertaTokenizerFast,     )   @require_vision class BridgeTowerProcess...

[View in documentation](test_processing_bridgetower.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...TowerProcessorTest(ProcessorTesterMixin, unittest.TestCase):     processor_class = BridgeTowerProcessor     ...

[View in documentation](test_processing_bridgetower.py_docs.md)

### `all_kwargs`

Occurrences: 4

Context: ...    # Define the kwargs for each modality         all_kwargs = {             "common_kwargs": {"return_tensors...

[View in documentation](test_processing_bridgetower.py_docs.md)

### `batch_size`

Occurrences: 1

Context: ...]         image_input = self.prepare_image_inputs(batch_size=2)         inputs = processor(             text=i...

[View in documentation](test_processing_bridgetower.py_docs.md)

### `common`

Occurrences: 1

Context: ...rue)      # Some kwargs tests are overridden from common tests to handle shortest_edge     # and size_divi...

[View in documentation](test_processing_bridgetower.py_docs.md)

### `common_kwargs`

Occurrences: 2

Context: ...each modality         all_kwargs = {             "common_kwargs": {"return_tensors": "pt"},             "images_k...

[View in documentation](test_processing_bridgetower.py_docs.md)

### `crop_size`

Occurrences: 7

Context: ...onent(             "image_processor",             crop_size={"shortest_edge": 234, "longest_edge": 234},     ...

[View in documentation](test_processing_bridgetower.py_docs.md)

### `from_pretrained`

Occurrences: 3

Context: ...cessor()         tokenizer = RobertaTokenizerFast.from_pretrained("BridgeTower/bridgetower-large-itm-mlm-itc")     ...

[View in documentation](test_processing_bridgetower.py_docs.md)

### `get_attributes`

Occurrences: 6

Context: ... if "image_processor" not in self.processor_class.get_attributes():             self.skipTest(f"image_processor at...

[View in documentation](test_processing_bridgetower.py_docs.md)

### `get_component`

Occurrences: 12

Context: ...processor_class}")         image_processor = self.get_component(             "image_processor",             crop_...

[View in documentation](test_processing_bridgetower.py_docs.md)

### `get_image_processor`

Occurrences: 1

Context: ...ned(self.tmpdirname, **kwargs).tokenizer      def get_image_processor(self, **kwargs):         return AutoProcessor.fro...

[View in documentation](test_processing_bridgetower.py_docs.md)

### `get_tokenizer`

Occurrences: 1

Context: ...rocessor.save_pretrained(cls.tmpdirname)      def get_tokenizer(self, **kwargs):         return AutoProcessor.fro...

[View in documentation](test_processing_bridgetower.py_docs.md)

### `ignore_errors`

Occurrences: 1

Context: ...Class(cls):         shutil.rmtree(cls.tmpdirname, ignore_errors=True)      # Some kwargs tests are overridden fro...

[View in documentation](test_processing_bridgetower.py_docs.md)

### `image_input`

Occurrences: 12

Context: ...essor)          input_str = "lower newer"         image_input = self.prepare_image_inputs()          inputs = p...

[View in documentation](test_processing_bridgetower.py_docs.md)

### `image_processor`

Occurrences: 39

Context: ...     cls.tmpdirname = tempfile.mkdtemp()          image_processor = BridgeTowerImageProcessor()         tokenizer =...

[View in documentation](test_processing_bridgetower.py_docs.md)

### `images_kwargs`

Occurrences: 2

Context: ...n_kwargs": {"return_tensors": "pt"},             "images_kwargs": {                 "crop_size": {"shortest_edge"...

[View in documentation](test_processing_bridgetower.py_docs.md)

### `input_ids`

Occurrences: 4

Context: ...pe[2], 214)          self.assertEqual(len(inputs["input_ids"][0]), 76)      @require_torch     @require_visio...

[View in documentation](test_processing_bridgetower.py_docs.md)

### `input_str`

Occurrences: 12

Context: ...rocessor_without_typed_kwargs(processor)          input_str = "lower newer"         image_input = self.prepar...

[View in documentation](test_processing_bridgetower.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...ch, require_vision from transformers.utils import is_vision_available  from ...test_processing_common import ProcessorT...

[View in documentation](test_processing_bridgetower.py_docs.md)

### `longest_edge`

Occurrences: 1

Context: ...r",             crop_size={"shortest_edge": 234, "longest_edge": 234},         )         tokenizer = self.get_co...

[View in documentation](test_processing_bridgetower.py_docs.md)

### `max_length`

Occurrences: 10

Context: ...      tokenizer = self.get_component("tokenizer", max_length=117, padding="max_length")          processor = s...

[View in documentation](test_processing_bridgetower.py_docs.md)

### `pad_token`

Occurrences: 8

Context: ...enizer", max_length=117)         if not tokenizer.pad_token:             tokenizer.pad_token = "[TEST_PAD]"  ...

[View in documentation](test_processing_bridgetower.py_docs.md)

### `pixel_values`

Occurrences: 6

Context: ...image_input)         self.assertEqual(len(inputs["pixel_values"][0][0]), 234)      @require_torch     @require_v...

[View in documentation](test_processing_bridgetower.py_docs.md)

### `prepare_image_inputs`

Occurrences: 6

Context: ...ut_str = "lower newer"         image_input = self.prepare_image_inputs()          inputs = processor(text=input_str, ima...

[View in documentation](test_processing_bridgetower.py_docs.md)

### `processor_class`

Occurrences: 19

Context: ...est(ProcessorTesterMixin, unittest.TestCase):     processor_class = BridgeTowerProcessor      @classmethod     def ...

[View in documentation](test_processing_bridgetower.py_docs.md)

### `require_torch`

Occurrences: 7

Context: ... unittest  from transformers.testing_utils import require_torch, require_vision from transformers.utils import is...

[View in documentation](test_processing_bridgetower.py_docs.md)

### `require_vision`

Occurrences: 8

Context: ... transformers.testing_utils import require_torch, require_vision from transformers.utils import is_vision_availabl...

[View in documentation](test_processing_bridgetower.py_docs.md)

### `return_tensors`

Occurrences: 4

Context: ...    all_kwargs = {             "common_kwargs": {"return_tensors": "pt"},             "images_kwargs": {          ...

[View in documentation](test_processing_bridgetower.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ...or(image_processor, tokenizer)          processor.save_pretrained(cls.tmpdirname)      def get_tokenizer(self, **kw...

[View in documentation](test_processing_bridgetower.py_docs.md)

### `setUpClass`

Occurrences: 1

Context: ... = BridgeTowerProcessor      @classmethod     def setUpClass(cls):         cls.tmpdirname = tempfile.mkdtemp()...

[View in documentation](test_processing_bridgetower.py_docs.md)

### `shortest_edge`

Occurrences: 8

Context: ... tests are overridden from common tests to handle shortest_edge     # and size_divisor behaviour      @require_to...

[View in documentation](test_processing_bridgetower.py_docs.md)

### `shutil`

Occurrences: 2

Context: ...sions and # limitations under the License. import shutil import tempfile import unittest  from transformer...

[View in documentation](test_processing_bridgetower.py_docs.md)

### `size_divisor`

Occurrences: 1

Context: ...om common tests to handle shortest_edge     # and size_divisor behaviour      @require_torch     @require_vision...

[View in documentation](test_processing_bridgetower.py_docs.md)

### `skip_processor_without_typed_kwargs`

Occurrences: 7

Context: ...er, image_processor=image_processor)         self.skip_processor_without_typed_kwargs(processor)          input_str = "lower newer"    ...

[View in documentation](test_processing_bridgetower.py_docs.md)

### `tearDownClass`

Occurrences: 1

Context: ...kwargs).image_processor      @classmethod     def tearDownClass(cls):         shutil.rmtree(cls.tmpdirname, ignor...

[View in documentation](test_processing_bridgetower.py_docs.md)

### `tempfile`

Occurrences: 2

Context: ...mitations under the License. import shutil import tempfile import unittest  from transformers.testing_utils ...

[View in documentation](test_processing_bridgetower.py_docs.md)

### `test_image_processor_defaults_preserved_by_image_kwargs`

Occurrences: 1

Context: ...r      @require_torch     @require_vision     def test_image_processor_defaults_preserved_by_image_kwargs(self):         if "image_processor" not in self.p...

[View in documentation](test_processing_bridgetower.py_docs.md)

### `test_kwargs_overrides_default_image_processor_kwargs`

Occurrences: 1

Context: ...)      @require_torch     @require_vision     def test_kwargs_overrides_default_image_processor_kwargs(self):         if "image_processor" not in self.p...

[View in documentation](test_processing_bridgetower.py_docs.md)

### `test_processing_common`

Occurrences: 1

Context: ...formers.utils import is_vision_available  from ...test_processing_common import ProcessorTesterMixin   if is_vision_availa...

[View in documentation](test_processing_bridgetower.py_docs.md)

### `test_structured_kwargs_nested`

Occurrences: 1

Context: ...)      @require_torch     @require_vision     def test_structured_kwargs_nested(self):         if "image_processor" not in self.p...

[View in documentation](test_processing_bridgetower.py_docs.md)

### `test_structured_kwargs_nested_from_dict`

Occurrences: 1

Context: ...)      @require_torch     @require_vision     def test_structured_kwargs_nested_from_dict(self):         if "image_processor" not in self.p...

[View in documentation](test_processing_bridgetower.py_docs.md)

### `test_unstructured_kwargs`

Occurrences: 1

Context: ...)      @require_torch     @require_vision     def test_unstructured_kwargs(self):         if "image_processor" not in self.p...

[View in documentation](test_processing_bridgetower.py_docs.md)

### `test_unstructured_kwargs_batched`

Occurrences: 1

Context: ...)      @require_torch     @require_vision     def test_unstructured_kwargs_batched(self):         if "image_processor" not in self.p...

[View in documentation](test_processing_bridgetower.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...mport tempfile import unittest  from transformers.testing_utils import require_torch, require_vision from transfo...

[View in documentation](test_processing_bridgetower.py_docs.md)

### `text_kwargs`

Occurrences: 2

Context: ...shortest_edge": 214},             },             "text_kwargs": {"padding": "max_length", "max_length": 76},   ...

[View in documentation](test_processing_bridgetower.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...port shutil import tempfile import unittest  from transformers.testing_utils import require_torch, require_visio...

[View in documentation](test_processing_bridgetower.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...port shutil import tempfile import unittest  from transformers.testing_utils import require_torch, require_vision from transfo...

[View in documentation](test_processing_bridgetower.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...g_utils import require_torch, require_vision from transformers.utils import is_vision_available  from ...test_processi...

[View in documentation](test_processing_bridgetower.py_docs.md)

### `unittest`

Occurrences: 2

Context: ...the License. import shutil import tempfile import unittest  from transformers.testing_utils import require_t...

[View in documentation](test_processing_bridgetower.py_docs.md)

