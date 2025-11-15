# Keywords: test_image_processing_auto.py

**File**: `tests/models/auto/test_image_processing_auto.py`
**Keywords extracted**: 67

---

## Keyword Index

### `AutoConfig`

Occurrences: 3

Context: ... CONFIG_MAPPING,     IMAGE_PROCESSOR_MAPPING,     AutoConfig,     AutoImageProcessor,     CLIPConfig,     CLIP...

[View in documentation](test_image_processing_auto.py_docs.md)

### `AutoImageProcessor`

Occurrences: 28

Context: ...     IMAGE_PROCESSOR_MAPPING,     AutoConfig,     AutoImageProcessor,     CLIPConfig,     CLIPImageProcessor,     ViTI...

[View in documentation](test_image_processing_auto.py_docs.md)

### `AutoImageProcessorTest`

Occurrences: 1

Context: ... import CustomImageProcessor  # noqa E402   class AutoImageProcessorTest(unittest.TestCase):     def setUp(self):         ...

[View in documentation](test_image_processing_auto.py_docs.md)

### `CustomConfig`

Occurrences: 9

Context: ..."))  from test_module.custom_configuration import CustomConfig  # noqa E402 from test_module.custom_image_proces...

[View in documentation](test_image_processing_auto.py_docs.md)

### `CustomImageProcessor`

Occurrences: 4

Context: ...2 from test_module.custom_image_processing import CustomImageProcessor  # noqa E402   class AutoImageProcessorTest(unitt...

[View in documentation](test_image_processing_auto.py_docs.md)

### `DUMMY_UNKNOWN_IDENTIFIER`

Occurrences: 2

Context: ...sorFast, ) from transformers.testing_utils import DUMMY_UNKNOWN_IDENTIFIER, require_torchvision, require_vision   sys.path.a...

[View in documentation](test_image_processing_auto.py_docs.md)

### `EnvironmentError`

Occurrences: 3

Context: ...         with self.assertRaisesRegex(             EnvironmentError, "clip-base is not a local folder and is not a va...

[View in documentation](test_image_processing_auto.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2021 the HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](test_image_processing_auto.py_docs.md)

### `NewImageProcessor`

Occurrences: 8

Context: ....assertEqual(image_processor.__class__.__name__, "NewImageProcessor")          # Test the dynamic module is loaded on...

[View in documentation](test_image_processing_auto.py_docs.md)

### `Path`

Occurrences: 13

Context: ...port tempfile import unittest from pathlib import Path  import transformers from transformers import (  ...

[View in documentation](test_image_processing_auto.py_docs.md)

### `TemporaryDirectory`

Occurrences: 8

Context: ...l_directory_from_key(self):         with tempfile.TemporaryDirectory() as tmpdirname:             processor_tmpfile = ...

[View in documentation](test_image_processing_auto.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...noqa E402   class AutoImageProcessorTest(unittest.TestCase):     def setUp(self):         transformers.dynam...

[View in documentation](test_image_processing_auto.py_docs.md)

### `ValueError`

Occurrences: 3

Context: ...to load the model.         with self.assertRaises(ValueError):             image_processor = AutoImageProcesso...

[View in documentation](test_image_processing_auto.py_docs.md)

### `auto_map`

Occurrences: 1

Context: ...rtEqual(                 reloaded_image_processor.auto_map["AutoImageProcessor"], "image_processor.NewImageP...

[View in documentation](test_image_processing_auto.py_docs.md)

### `config_dict`

Occurrences: 3

Context: ...nough to load image processor locally             config_dict = AutoImageProcessor.from_pretrained(tmpdirname)....

[View in documentation](test_image_processing_auto.py_docs.md)

### `config_tmpfile`

Occurrences: 10

Context: ...dirname) / "preprocessor_config.json"             config_tmpfile = Path(tmpdirname) / "config.json"             js...

[View in documentation](test_image_processing_auto.py_docs.md)

### `custom_configuration`

Occurrences: 1

Context: ...arent.parent.parent / "utils"))  from test_module.custom_configuration import CustomConfig  # noqa E402 from test_module...

[View in documentation](test_image_processing_auto.py_docs.md)

### `custom_image_processing`

Occurrences: 1

Context: ...import CustomConfig  # noqa E402 from test_module.custom_image_processing import CustomImageProcessor  # noqa E402   class ...

[View in documentation](test_image_processing_auto.py_docs.md)

### `dict_as_saved`

Occurrences: 2

Context: ...ate variable is not incorrectly saved             dict_as_saved = json.loads(config.to_json_string())            ...

[View in documentation](test_image_processing_auto.py_docs.md)

### `dynamic_module_utils`

Occurrences: 1

Context: ...tCase):     def setUp(self):         transformers.dynamic_module_utils.TIME_OUT_REMOTE_CODE = 0      def test_image_proc...

[View in documentation](test_image_processing_auto.py_docs.md)

### `feature_extractor_type`

Occurrences: 2

Context: ...ig.json"             json.dump(                 {"feature_extractor_type": "CLIPFeatureExtractor", "processor_class": "CLI...

[View in documentation](test_image_processing_auto.py_docs.md)

### `force_download`

Occurrences: 1

Context: ...dynamic_image_processor", trust_remote_code=True, force_download=True         )         self.assertIsNot(image_pro...

[View in documentation](test_image_processing_auto.py_docs.md)

### `from_pretrained`

Occurrences: 24

Context: ...ortcut(self):         config = AutoImageProcessor.from_pretrained("openai/clip-vit-base-patch32")         self.asse...

[View in documentation](test_image_processing_auto.py_docs.md)

### `image_processor`

Occurrences: 26

Context: ...ow image processor is selected by default         image_processor = AutoImageProcessor.from_pretrained(checkpoint) ...

[View in documentation](test_image_processing_auto.py_docs.md)

### `image_processor_type`

Occurrences: 7

Context: ...ig.json"             json.dump(                 {"image_processor_type": "CLIPImageProcessor", "processor_class": "CLIPP...

[View in documentation](test_image_processing_auto.py_docs.md)

### `is_local`

Occurrences: 4

Context: ...ewImageProcessor(CLIPImageProcessor):             is_local = True          try:             AutoConfig.regis...

[View in documentation](test_image_processing_auto.py_docs.md)

### `json`

Occurrences: 25

Context: ...ions and # limitations under the License.  import json import os import sys import tempfile import unitt...

[View in documentation](test_image_processing_auto.py_docs.md)

### `model_config`

Occurrences: 2

Context: ...e.TemporaryDirectory() as tmpdirname:             model_config = CLIPConfig()              # Create a dummy conf...

[View in documentation](test_image_processing_auto.py_docs.md)

### `model_type`

Occurrences: 5

Context: ...file, "w"),             )             json.dump({"model_type": "clip"}, open(config_tmpfile, "w"))            ...

[View in documentation](test_image_processing_auto.py_docs.md)

### `new_image_processor`

Occurrences: 2

Context: ...rocessor.save_pretrained(tmp_dir)                 new_image_processor = AutoImageProcessor.from_pretrained(tmp_dir)    ...

[View in documentation](test_image_processing_auto.py_docs.md)

### `pathlib`

Occurrences: 1

Context: ...s import sys import tempfile import unittest from pathlib import Path  import transformers from transformer...

[View in documentation](test_image_processing_auto.py_docs.md)

### `preprocessor_config`

Occurrences: 6

Context: ...          processor_tmpfile = Path(tmpdirname) / "preprocessor_config.json"             config_tmpfile = Path(tmpdirnam...

[View in documentation](test_image_processing_auto.py_docs.md)

### `processor_class`

Occurrences: 6

Context: ...  {"image_processor_type": "CLIPImageProcessor", "processor_class": "CLIPProcessor"},                 open(processo...

[View in documentation](test_image_processing_auto.py_docs.md)

### `processor_tmpfile`

Occurrences: 13

Context: ...e.TemporaryDirectory() as tmpdirname:             processor_tmpfile = Path(tmpdirname) / "preprocessor_config.json"  ...

[View in documentation](test_image_processing_auto.py_docs.md)

### `processor_type`

Occurrences: 1

Context: ...# there are no models in the hub serialized with `processor_type=CLIPFeatureExtractor`         with tempfile.Tempo...

[View in documentation](test_image_processing_auto.py_docs.md)

### `reloaded_image_processor`

Occurrences: 7

Context: ...t the dynamic module is loaded only once.         reloaded_image_processor = AutoImageProcessor.from_pretrained(            ...

[View in documentation](test_image_processing_auto.py_docs.md)

### `require_torchvision`

Occurrences: 2

Context: ...rs.testing_utils import DUMMY_UNKNOWN_IDENTIFIER, require_torchvision, require_vision   sys.path.append(str(Path(__file...

[View in documentation](test_image_processing_auto.py_docs.md)

### `require_vision`

Occurrences: 2

Context: ...rt DUMMY_UNKNOWN_IDENTIFIER, require_torchvision, require_vision   sys.path.append(str(Path(__file__).parent.paren...

[View in documentation](test_image_processing_auto.py_docs.md)

### `save_pretrained`

Occurrences: 4

Context: ...    # save in new folder             model_config.save_pretrained(tmpdirname)             config.save_pretrained(tm...

[View in documentation](test_image_processing_auto.py_docs.md)

### `setUp`

Occurrences: 1

Context: ...utoImageProcessorTest(unittest.TestCase):     def setUp(self):         transformers.dynamic_module_utils....

[View in documentation](test_image_processing_auto.py_docs.md)

### `tempfile`

Occurrences: 9

Context: ...License.  import json import os import sys import tempfile import unittest from pathlib import Path  import ...

[View in documentation](test_image_processing_auto.py_docs.md)

### `test_dynamic_image_processor`

Occurrences: 8

Context: ...ageProcessor.from_pretrained("hf-internal-testing/test_dynamic_image_processor")         # If remote code is disabled, we can't ...

[View in documentation](test_image_processing_auto.py_docs.md)

### `test_from_pretrained_dynamic_image_processor`

Occurrences: 1

Context: ...ance(image_processor, ViTImageProcessor)      def test_from_pretrained_dynamic_image_processor(self):         # If remote code is not set, we wi...

[View in documentation](test_image_processing_auto.py_docs.md)

### `test_from_pretrained_dynamic_image_processor_conflict`

Occurrences: 1

Context: ...SOR_MAPPING._extra_content[CustomConfig]      def test_from_pretrained_dynamic_image_processor_conflict(self):         class NewImageProcessor(CLIPImageP...

[View in documentation](test_image_processing_auto.py_docs.md)

### `test_image_processor_from_local_directory_from_config`

Occurrences: 1

Context: ...rtIsInstance(config, CLIPImageProcessor)      def test_image_processor_from_local_directory_from_config(self):         with tempfile.TemporaryDirectory()...

[View in documentation](test_image_processing_auto.py_docs.md)

### `test_image_processor_from_local_directory_from_feature_extractor_key`

Occurrences: 1

Context: ...rtIsInstance(config, CLIPImageProcessor)      def test_image_processor_from_local_directory_from_feature_extractor_key(self):         # Ensure we can load the image pro...

[View in documentation](test_image_processing_auto.py_docs.md)

### `test_image_processor_from_local_directory_from_key`

Occurrences: 1

Context: ...rtIsInstance(config, CLIPImageProcessor)      def test_image_processor_from_local_directory_from_key(self):         with tempfile.TemporaryDirectory()...

[View in documentation](test_image_processing_auto.py_docs.md)

### `test_image_processor_from_local_file`

Occurrences: 1

Context: ...rtIsInstance(config, CLIPImageProcessor)      def test_image_processor_from_local_file(self):         with tempfile.TemporaryDirectory()...

[View in documentation](test_image_processing_auto.py_docs.md)

### `test_image_processor_from_model_shortcut`

Occurrences: 1

Context: ...ic_module_utils.TIME_OUT_REMOTE_CODE = 0      def test_image_processor_from_model_shortcut(self):         config = AutoImageProcessor.from_p...

[View in documentation](test_image_processing_auto.py_docs.md)

### `test_image_processor_from_new_filename`

Occurrences: 1

Context: ...rtIsInstance(config, CLIPImageProcessor)      def test_image_processor_from_new_filename(self):         with tempfile.TemporaryDirectory()...

[View in documentation](test_image_processing_auto.py_docs.md)

### `test_image_processor_not_found`

Occurrences: 1

Context: ...Y_UNKNOWN_IDENTIFIER, revision="aaaaaa")      def test_image_processor_not_found(self):         with self.assertRaisesRegex(      ...

[View in documentation](test_image_processing_auto.py_docs.md)

### `test_module`

Occurrences: 2

Context: ...__).parent.parent.parent.parent / "utils"))  from test_module.custom_configuration import CustomConfig  # noqa ...

[View in documentation](test_image_processing_auto.py_docs.md)

### `test_module.custom_configuration`

Occurrences: 1

Context: ...__).parent.parent.parent.parent / "utils"))  from test_module.custom_configuration import CustomConfig  # noqa E402 from test_module...

[View in documentation](test_image_processing_auto.py_docs.md)

### `test_module.custom_image_processing`

Occurrences: 1

Context: ...nfiguration import CustomConfig  # noqa E402 from test_module.custom_image_processing import CustomImageProcessor  # noqa E402   class ...

[View in documentation](test_image_processing_auto.py_docs.md)

### `test_new_image_processor_registration`

Occurrences: 1

Context: ...s__, reloaded_image_processor.__class__)      def test_new_image_processor_registration(self):         try:             AutoConfig.regist...

[View in documentation](test_image_processing_auto.py_docs.md)

### `test_repo_not_found`

Occurrences: 1

Context: ...rtIsInstance(config, CLIPImageProcessor)      def test_repo_not_found(self):         with self.assertRaisesRegex(      ...

[View in documentation](test_image_processing_auto.py_docs.md)

### `test_revision_not_found`

Occurrences: 1

Context: ...geProcessor.from_pretrained("clip-base")      def test_revision_not_found(self):         with self.assertRaisesRegex(      ...

[View in documentation](test_image_processing_auto.py_docs.md)

### `test_use_fast_selection`

Occurrences: 1

Context: ... @require_vision     @require_torchvision     def test_use_fast_selection(self):         checkpoint = "hf-internal-testing/...

[View in documentation](test_image_processing_auto.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...r,     ViTImageProcessorFast, ) from transformers.testing_utils import DUMMY_UNKNOWN_IDENTIFIER, require_torchvis...

[View in documentation](test_image_processing_auto.py_docs.md)

### `tmp_dir`

Occurrences: 7

Context: ...ed.         with tempfile.TemporaryDirectory() as tmp_dir:             image_processor.save_pretrained(tmp_...

[View in documentation](test_image_processing_auto.py_docs.md)

### `to_dict`

Occurrences: 1

Context: ... = AutoImageProcessor.from_pretrained(tmpdirname).to_dict()              config_dict.pop("image_processor_t...

[View in documentation](test_image_processing_auto.py_docs.md)

### `to_json_string`

Occurrences: 1

Context: ...ved             dict_as_saved = json.loads(config.to_json_string())             self.assertTrue("_processor_class"...

[View in documentation](test_image_processing_auto.py_docs.md)

### `transformers`

Occurrences: 4

Context: ... import unittest from pathlib import Path  import transformers from transformers import (     CONFIG_MAPPING,   ...

[View in documentation](test_image_processing_auto.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...ImageProcessor,     ViTImageProcessorFast, ) from transformers.testing_utils import DUMMY_UNKNOWN_IDENTIFIER, require_torchvis...

[View in documentation](test_image_processing_auto.py_docs.md)

### `trust_remote_code`

Occurrences: 7

Context: ...f-internal-testing/test_dynamic_image_processor", trust_remote_code=False             )          image_processor = Au...

[View in documentation](test_image_processing_auto.py_docs.md)

### `unittest`

Occurrences: 2

Context: ... json import os import sys import tempfile import unittest from pathlib import Path  import transformers fro...

[View in documentation](test_image_processing_auto.py_docs.md)

### `use_fast`

Occurrences: 5

Context: ...it"          # TODO: @yoni, change in v4.48 (when use_fast set to True by default)         # Slow image proc...

[View in documentation](test_image_processing_auto.py_docs.md)

