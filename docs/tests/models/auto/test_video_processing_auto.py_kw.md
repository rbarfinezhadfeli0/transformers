# Keywords: test_video_processing_auto.py

**File**: `tests/models/auto/test_video_processing_auto.py`
**Keywords extracted**: 65

---

## Keyword Index

### `AutoConfig`

Occurrences: 3

Context: ... CONFIG_MAPPING,     VIDEO_PROCESSOR_MAPPING,     AutoConfig,     AutoVideoProcessor,     LlavaOnevisionConfig...

[View in documentation](test_video_processing_auto.py_docs.md)

### `AutoVideoProcessor`

Occurrences: 22

Context: ...     VIDEO_PROCESSOR_MAPPING,     AutoConfig,     AutoVideoProcessor,     LlavaOnevisionConfig,     LlavaOnevisionVide...

[View in documentation](test_video_processing_auto.py_docs.md)

### `AutoVideoProcessorTest`

Occurrences: 1

Context: ...ideoProcessor  # noqa E402   @require_torch class AutoVideoProcessorTest(unittest.TestCase):     def setUp(self):         ...

[View in documentation](test_video_processing_auto.py_docs.md)

### `CustomConfig`

Occurrences: 9

Context: ..."))  from test_module.custom_configuration import CustomConfig  # noqa E402 from test_module.custom_video_proces...

[View in documentation](test_video_processing_auto.py_docs.md)

### `CustomVideoProcessor`

Occurrences: 4

Context: ...2 from test_module.custom_video_processing import CustomVideoProcessor  # noqa E402   @require_torch class AutoVideoProc...

[View in documentation](test_video_processing_auto.py_docs.md)

### `DUMMY_UNKNOWN_IDENTIFIER`

Occurrences: 2

Context: ...ocessor, ) from transformers.testing_utils import DUMMY_UNKNOWN_IDENTIFIER, require_torch   sys.path.append(str(Path(__file_...

[View in documentation](test_video_processing_auto.py_docs.md)

### `EnvironmentError`

Occurrences: 3

Context: ...         with self.assertRaisesRegex(             EnvironmentError,             "llava-hf/llava-doesnt-exist is not ...

[View in documentation](test_video_processing_auto.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 the HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](test_video_processing_auto.py_docs.md)

### `LlavaOnevisionConfig`

Occurrences: 3

Context: ...PING,     AutoConfig,     AutoVideoProcessor,     LlavaOnevisionConfig,     LlavaOnevisionVideoProcessor, ) from transfo...

[View in documentation](test_video_processing_auto.py_docs.md)

### `LlavaOnevisionProcessor`

Occurrences: 5

Context: ...ocessor",                     "processor_class": "LlavaOnevisionProcessor",                 },                 open(process...

[View in documentation](test_video_processing_auto.py_docs.md)

### `LlavaOnevisionVideoProcessor`

Occurrences: 14

Context: ...AutoVideoProcessor,     LlavaOnevisionConfig,     LlavaOnevisionVideoProcessor, ) from transformers.testing_utils import DUMMY_U...

[View in documentation](test_video_processing_auto.py_docs.md)

### `NewVideoProcessor`

Occurrences: 7

Context: ....assertEqual(video_processor.__class__.__name__, "NewVideoProcessor")          # Test the dynamic module is loaded on...

[View in documentation](test_video_processing_auto.py_docs.md)

### `Path`

Occurrences: 11

Context: ...port tempfile import unittest from pathlib import Path  import transformers from transformers import (  ...

[View in documentation](test_video_processing_auto.py_docs.md)

### `TemporaryDirectory`

Occurrences: 7

Context: ...l_directory_from_key(self):         with tempfile.TemporaryDirectory() as tmpdirname:             processor_tmpfile = ...

[View in documentation](test_video_processing_auto.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...quire_torch class AutoVideoProcessorTest(unittest.TestCase):     def setUp(self):         transformers.dynam...

[View in documentation](test_video_processing_auto.py_docs.md)

### `ValueError`

Occurrences: 3

Context: ...to load the model.         with self.assertRaises(ValueError):             video_processor = AutoVideoProcesso...

[View in documentation](test_video_processing_auto.py_docs.md)

### `config_dict`

Occurrences: 3

Context: ...nough to load image processor locally             config_dict = AutoVideoProcessor.from_pretrained(tmpdirname)....

[View in documentation](test_video_processing_auto.py_docs.md)

### `config_tmpfile`

Occurrences: 8

Context: ...e) / "video_preprocessor_config.json"             config_tmpfile = Path(tmpdirname) / "config.json"             js...

[View in documentation](test_video_processing_auto.py_docs.md)

### `custom_configuration`

Occurrences: 1

Context: ...arent.parent.parent / "utils"))  from test_module.custom_configuration import CustomConfig  # noqa E402 from test_module...

[View in documentation](test_video_processing_auto.py_docs.md)

### `custom_video_processing`

Occurrences: 1

Context: ...import CustomConfig  # noqa E402 from test_module.custom_video_processing import CustomVideoProcessor  # noqa E402   @requi...

[View in documentation](test_video_processing_auto.py_docs.md)

### `dict_as_saved`

Occurrences: 2

Context: ...ate variable is not incorrectly saved             dict_as_saved = json.loads(config.to_json_string())            ...

[View in documentation](test_video_processing_auto.py_docs.md)

### `dynamic_module_utils`

Occurrences: 1

Context: ...tCase):     def setUp(self):         transformers.dynamic_module_utils.TIME_OUT_REMOTE_CODE = 0      def test_video_proc...

[View in documentation](test_video_processing_auto.py_docs.md)

### `from_pretrained`

Occurrences: 19

Context: ...ortcut(self):         config = AutoVideoProcessor.from_pretrained("llava-hf/llava-onevision-qwen2-0.5b-ov-hf")     ...

[View in documentation](test_video_processing_auto.py_docs.md)

### `image_processor_type`

Occurrences: 1

Context: ...()              # Create a dummy config file with image_processor_type             processor_tmpfile = Path(tmpdirname) ...

[View in documentation](test_video_processing_auto.py_docs.md)

### `is_local`

Occurrences: 4

Context: ...cessor(LlavaOnevisionVideoProcessor):             is_local = True          try:             AutoConfig.regis...

[View in documentation](test_video_processing_auto.py_docs.md)

### `json`

Occurrences: 21

Context: ...ions and # limitations under the License.  import json import sys import tempfile import unittest from p...

[View in documentation](test_video_processing_auto.py_docs.md)

### `llava_onevision`

Occurrences: 4

Context: ...          )             json.dump({"model_type": "llava_onevision"}, open(config_tmpfile, "w"))              config...

[View in documentation](test_video_processing_auto.py_docs.md)

### `model_config`

Occurrences: 2

Context: ...e.TemporaryDirectory() as tmpdirname:             model_config = LlavaOnevisionConfig()              # Create a ...

[View in documentation](test_video_processing_auto.py_docs.md)

### `model_type`

Occurrences: 4

Context: ...file, "w"),             )             json.dump({"model_type": "llava_onevision"}, open(config_tmpfile, "w")) ...

[View in documentation](test_video_processing_auto.py_docs.md)

### `new_video_processor`

Occurrences: 2

Context: ...rocessor.save_pretrained(tmp_dir)                 new_video_processor = AutoVideoProcessor.from_pretrained(tmp_dir)    ...

[View in documentation](test_video_processing_auto.py_docs.md)

### `pathlib`

Occurrences: 1

Context: ...n import sys import tempfile import unittest from pathlib import Path  import transformers from transformer...

[View in documentation](test_video_processing_auto.py_docs.md)

### `preprocessor_config`

Occurrences: 1

Context: ...          processor_tmpfile = Path(tmpdirname) / "preprocessor_config.json"             config_tmpfile = Path(tmpdirnam...

[View in documentation](test_video_processing_auto.py_docs.md)

### `processor_class`

Occurrences: 5

Context: ...avaOnevisionVideoProcessor",                     "processor_class": "LlavaOnevisionProcessor",                 },  ...

[View in documentation](test_video_processing_auto.py_docs.md)

### `processor_tmpfile`

Occurrences: 11

Context: ...e.TemporaryDirectory() as tmpdirname:             processor_tmpfile = Path(tmpdirname) / "video_preprocessor_config.j...

[View in documentation](test_video_processing_auto.py_docs.md)

### `reloaded_video_processor`

Occurrences: 4

Context: ...t the dynamic module is loaded only once.         reloaded_video_processor = AutoVideoProcessor.from_pretrained(            ...

[View in documentation](test_video_processing_auto.py_docs.md)

### `require_torch`

Occurrences: 2

Context: ...rs.testing_utils import DUMMY_UNKNOWN_IDENTIFIER, require_torch   sys.path.append(str(Path(__file__).parent.paren...

[View in documentation](test_video_processing_auto.py_docs.md)

### `save_pretrained`

Occurrences: 4

Context: ...    # save in new folder             model_config.save_pretrained(tmpdirname)             config.save_pretrained(tm...

[View in documentation](test_video_processing_auto.py_docs.md)

### `setUp`

Occurrences: 1

Context: ...utoVideoProcessorTest(unittest.TestCase):     def setUp(self):         transformers.dynamic_module_utils....

[View in documentation](test_video_processing_auto.py_docs.md)

### `tempfile`

Occurrences: 8

Context: ...under the License.  import json import sys import tempfile import unittest from pathlib import Path  import ...

[View in documentation](test_video_processing_auto.py_docs.md)

### `test_dynamic_video_processor`

Occurrences: 7

Context: ...deoProcessor.from_pretrained("hf-internal-testing/test_dynamic_video_processor")         # If remote code is disabled, we can't ...

[View in documentation](test_video_processing_auto.py_docs.md)

### `test_from_pretrained_dynamic_video_processor`

Occurrences: 1

Context: ...d("hf-internal-testing/config-no-model")      def test_from_pretrained_dynamic_video_processor(self):         # If remote code is not set, we wi...

[View in documentation](test_video_processing_auto.py_docs.md)

### `test_from_pretrained_dynamic_video_processor_conflict`

Occurrences: 1

Context: ...SOR_MAPPING._extra_content[CustomConfig]      def test_from_pretrained_dynamic_video_processor_conflict(self):         class NewVideoProcessor(LlavaOnevi...

[View in documentation](test_video_processing_auto.py_docs.md)

### `test_module`

Occurrences: 2

Context: ...__).parent.parent.parent.parent / "utils"))  from test_module.custom_configuration import CustomConfig  # noqa ...

[View in documentation](test_video_processing_auto.py_docs.md)

### `test_module.custom_configuration`

Occurrences: 1

Context: ...__).parent.parent.parent.parent / "utils"))  from test_module.custom_configuration import CustomConfig  # noqa E402 from test_module...

[View in documentation](test_video_processing_auto.py_docs.md)

### `test_module.custom_video_processing`

Occurrences: 1

Context: ...nfiguration import CustomConfig  # noqa E402 from test_module.custom_video_processing import CustomVideoProcessor  # noqa E402   @requi...

[View in documentation](test_video_processing_auto.py_docs.md)

### `test_new_video_processor_registration`

Occurrences: 1

Context: ...__class__.__name__, "NewVideoProcessor")      def test_new_video_processor_registration(self):         try:             AutoConfig.regist...

[View in documentation](test_video_processing_auto.py_docs.md)

### `test_repo_not_found`

Occurrences: 1

Context: ...ce(config, LlavaOnevisionVideoProcessor)      def test_repo_not_found(self):         with self.assertRaisesRegex(      ...

[View in documentation](test_video_processing_auto.py_docs.md)

### `test_revision_not_found`

Occurrences: 1

Context: ...retrained("llava-hf/llava-doesnt-exist")      def test_revision_not_found(self):         with self.assertRaisesRegex(      ...

[View in documentation](test_video_processing_auto.py_docs.md)

### `test_video_processor_from_local_directory_from_config`

Occurrences: 1

Context: ...ce(config, LlavaOnevisionVideoProcessor)      def test_video_processor_from_local_directory_from_config(self):         with tempfile.TemporaryDirectory()...

[View in documentation](test_video_processing_auto.py_docs.md)

### `test_video_processor_from_local_directory_from_key`

Occurrences: 1

Context: ...ce(config, LlavaOnevisionVideoProcessor)      def test_video_processor_from_local_directory_from_key(self):         with tempfile.TemporaryDirectory()...

[View in documentation](test_video_processing_auto.py_docs.md)

### `test_video_processor_from_local_directory_from_preprocessor_key`

Occurrences: 1

Context: ...ce(config, LlavaOnevisionVideoProcessor)      def test_video_processor_from_local_directory_from_preprocessor_key(self):         # Ensure we can load the image pro...

[View in documentation](test_video_processing_auto.py_docs.md)

### `test_video_processor_from_local_file`

Occurrences: 1

Context: ...ce(config, LlavaOnevisionVideoProcessor)      def test_video_processor_from_local_file(self):         with tempfile.TemporaryDirectory()...

[View in documentation](test_video_processing_auto.py_docs.md)

### `test_video_processor_from_model_shortcut`

Occurrences: 1

Context: ...ic_module_utils.TIME_OUT_REMOTE_CODE = 0      def test_video_processor_from_model_shortcut(self):         config = AutoVideoProcessor.from_p...

[View in documentation](test_video_processing_auto.py_docs.md)

### `test_video_processor_not_found`

Occurrences: 1

Context: ...Y_UNKNOWN_IDENTIFIER, revision="aaaaaa")      def test_video_processor_not_found(self):         with self.assertRaisesRegex(      ...

[View in documentation](test_video_processing_auto.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...LlavaOnevisionVideoProcessor, ) from transformers.testing_utils import DUMMY_UNKNOWN_IDENTIFIER, require_torch   ...

[View in documentation](test_video_processing_auto.py_docs.md)

### `tmp_dir`

Occurrences: 6

Context: ...ed.         with tempfile.TemporaryDirectory() as tmp_dir:             video_processor.save_pretrained(tmp_...

[View in documentation](test_video_processing_auto.py_docs.md)

### `to_dict`

Occurrences: 1

Context: ... = AutoVideoProcessor.from_pretrained(tmpdirname).to_dict()              config_dict.pop("video_processor_t...

[View in documentation](test_video_processing_auto.py_docs.md)

### `to_json_string`

Occurrences: 1

Context: ...ved             dict_as_saved = json.loads(config.to_json_string())             self.assertTrue("_processor_class"...

[View in documentation](test_video_processing_auto.py_docs.md)

### `transformers`

Occurrences: 4

Context: ... import unittest from pathlib import Path  import transformers from transformers import (     CONFIG_MAPPING,   ...

[View in documentation](test_video_processing_auto.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...nConfig,     LlavaOnevisionVideoProcessor, ) from transformers.testing_utils import DUMMY_UNKNOWN_IDENTIFIER, require_torch   ...

[View in documentation](test_video_processing_auto.py_docs.md)

### `trust_remote_code`

Occurrences: 6

Context: ...f-internal-testing/test_dynamic_video_processor", trust_remote_code=False             )          video_processor = Au...

[View in documentation](test_video_processing_auto.py_docs.md)

### `unittest`

Occurrences: 2

Context: ...e.  import json import sys import tempfile import unittest from pathlib import Path  import transformers fro...

[View in documentation](test_video_processing_auto.py_docs.md)

### `video_preprocessor_config`

Occurrences: 4

Context: ...          processor_tmpfile = Path(tmpdirname) / "video_preprocessor_config.json"             config_tmpfile = Path(tmpdirnam...

[View in documentation](test_video_processing_auto.py_docs.md)

### `video_processor`

Occurrences: 17

Context: ...  with self.assertRaises(ValueError):             video_processor = AutoVideoProcessor.from_pretrained("hf-internal...

[View in documentation](test_video_processing_auto.py_docs.md)

### `video_processor_type`

Occurrences: 7

Context: ...json.dump(                 {                     "video_processor_type": "LlavaOnevisionVideoProcessor",                ...

[View in documentation](test_video_processing_auto.py_docs.md)

