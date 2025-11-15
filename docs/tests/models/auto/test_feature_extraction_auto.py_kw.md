# Keywords: test_feature_extraction_auto.py

**File**: `tests/models/auto/test_feature_extraction_auto.py`
**Keywords extracted**: 55

---

## Keyword Index

### `AutoConfig`

Occurrences: 3

Context: ...ONFIG_MAPPING,     FEATURE_EXTRACTOR_MAPPING,     AutoConfig,     AutoFeatureExtractor,     Wav2Vec2Config,   ...

[View in documentation](test_feature_extraction_auto.py_docs.md)

### `AutoFeatureExtractor`

Occurrences: 22

Context: ...   FEATURE_EXTRACTOR_MAPPING,     AutoConfig,     AutoFeatureExtractor,     Wav2Vec2Config,     Wav2Vec2FeatureExtractor...

[View in documentation](test_feature_extraction_auto.py_docs.md)

### `AutoFeatureExtractorTest`

Occurrences: 1

Context: ...t_tests_dir("fixtures/dummy-config.json")   class AutoFeatureExtractorTest(unittest.TestCase):     def setUp(self):         ...

[View in documentation](test_feature_extraction_auto.py_docs.md)

### `CustomConfig`

Occurrences: 9

Context: ..."))  from test_module.custom_configuration import CustomConfig  # noqa E402 from test_module.custom_feature_extr...

[View in documentation](test_feature_extraction_auto.py_docs.md)

### `CustomFeatureExtractor`

Occurrences: 4

Context: ...from test_module.custom_feature_extraction import CustomFeatureExtractor  # noqa E402   SAMPLE_FEATURE_EXTRACTION_CONFIG_D...

[View in documentation](test_feature_extraction_auto.py_docs.md)

### `DUMMY_UNKNOWN_IDENTIFIER`

Occurrences: 2

Context: ...tractor, ) from transformers.testing_utils import DUMMY_UNKNOWN_IDENTIFIER, get_tests_dir   sys.path.append(str(Path(__file_...

[View in documentation](test_feature_extraction_auto.py_docs.md)

### `EnvironmentError`

Occurrences: 3

Context: ...         with self.assertRaisesRegex(             EnvironmentError, "bert-base is not a local folder and is not a va...

[View in documentation](test_feature_extraction_auto.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2021 the HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](test_feature_extraction_auto.py_docs.md)

### `NewFeatureExtractor`

Occurrences: 8

Context: ...ssertEqual(feature_extractor.__class__.__name__, "NewFeatureExtractor")          # Test the dynamic module is loaded on...

[View in documentation](test_feature_extraction_auto.py_docs.md)

### `Path`

Occurrences: 2

Context: ...port tempfile import unittest from pathlib import Path  import transformers from transformers import (  ...

[View in documentation](test_feature_extraction_auto.py_docs.md)

### `TemporaryDirectory`

Occurrences: 3

Context: ...irectory_from_config(self):         with tempfile.TemporaryDirectory() as tmpdirname:             model_config = Wav2V...

[View in documentation](test_feature_extraction_auto.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ....json")   class AutoFeatureExtractorTest(unittest.TestCase):     def setUp(self):         transformers.dynam...

[View in documentation](test_feature_extraction_auto.py_docs.md)

### `ValueError`

Occurrences: 3

Context: ...to load the model.         with self.assertRaises(ValueError):             feature_extractor = AutoFeatureExtr...

[View in documentation](test_feature_extraction_auto.py_docs.md)

### `auto_map`

Occurrences: 1

Context: ...Equal(                 reloaded_feature_extractor.auto_map["AutoFeatureExtractor"], "feature_extractor.NewFe...

[View in documentation](test_feature_extraction_auto.py_docs.md)

### `config_dict`

Occurrences: 3

Context: ...ugh to load feature processor locally             config_dict = AutoFeatureExtractor.from_pretrained(SAMPLE_FEA...

[View in documentation](test_feature_extraction_auto.py_docs.md)

### `custom_configuration`

Occurrences: 1

Context: ...arent.parent.parent / "utils"))  from test_module.custom_configuration import CustomConfig  # noqa E402 from test_module...

[View in documentation](test_feature_extraction_auto.py_docs.md)

### `custom_feature_extraction`

Occurrences: 1

Context: ...import CustomConfig  # noqa E402 from test_module.custom_feature_extraction import CustomFeatureExtractor  # noqa E402   SAMP...

[View in documentation](test_feature_extraction_auto.py_docs.md)

### `dict_as_saved`

Occurrences: 2

Context: ...ate variable is not incorrectly saved             dict_as_saved = json.loads(config.to_json_string())            ...

[View in documentation](test_feature_extraction_auto.py_docs.md)

### `dummy_feature_extractor_config`

Occurrences: 1

Context: ...ATURE_EXTRACTION_CONFIG = get_tests_dir("fixtures/dummy_feature_extractor_config.json") SAMPLE_CONFIG = get_tests_dir("fixtures/du...

[View in documentation](test_feature_extraction_auto.py_docs.md)

### `dynamic_module_utils`

Occurrences: 1

Context: ...tCase):     def setUp(self):         transformers.dynamic_module_utils.TIME_OUT_REMOTE_CODE = 0      def test_feature_ex...

[View in documentation](test_feature_extraction_auto.py_docs.md)

### `feature_extractor`

Occurrences: 19

Context: ...  with self.assertRaises(ValueError):             feature_extractor = AutoFeatureExtractor.from_pretrained(          ...

[View in documentation](test_feature_extraction_auto.py_docs.md)

### `feature_extractor_type`

Occurrences: 2

Context: ...l_config = Wav2Vec2Config()              # remove feature_extractor_type to make sure config.json alone is enough to load ...

[View in documentation](test_feature_extraction_auto.py_docs.md)

### `from_pretrained`

Occurrences: 18

Context: ...tcut(self):         config = AutoFeatureExtractor.from_pretrained("facebook/wav2vec2-base-960h")         self.asser...

[View in documentation](test_feature_extraction_auto.py_docs.md)

### `get_tests_dir`

Occurrences: 4

Context: ...rs.testing_utils import DUMMY_UNKNOWN_IDENTIFIER, get_tests_dir   sys.path.append(str(Path(__file__).parent.paren...

[View in documentation](test_feature_extraction_auto.py_docs.md)

### `is_local`

Occurrences: 4

Context: ...eExtractor(Wav2Vec2FeatureExtractor):             is_local = True          try:             AutoConfig.regis...

[View in documentation](test_feature_extraction_auto.py_docs.md)

### `json`

Occurrences: 5

Context: ...ions and # limitations under the License.  import json import os import sys import tempfile import unitt...

[View in documentation](test_feature_extraction_auto.py_docs.md)

### `model_config`

Occurrences: 2

Context: ...e.TemporaryDirectory() as tmpdirname:             model_config = Wav2Vec2Config()              # remove feature_...

[View in documentation](test_feature_extraction_auto.py_docs.md)

### `new_feature_extractor`

Occurrences: 2

Context: ...xtractor.save_pretrained(tmp_dir)                 new_feature_extractor = AutoFeatureExtractor.from_pretrained(tmp_dir)  ...

[View in documentation](test_feature_extraction_auto.py_docs.md)

### `pathlib`

Occurrences: 1

Context: ...s import sys import tempfile import unittest from pathlib import Path  import transformers from transformer...

[View in documentation](test_feature_extraction_auto.py_docs.md)

### `reloaded_feature_extractor`

Occurrences: 5

Context: ...t the dynamic module is loaded only once.         reloaded_feature_extractor = AutoFeatureExtractor.from_pretrained(          ...

[View in documentation](test_feature_extraction_auto.py_docs.md)

### `save_pretrained`

Occurrences: 4

Context: ...    # save in new folder             model_config.save_pretrained(tmpdirname)             config.save_pretrained(tm...

[View in documentation](test_feature_extraction_auto.py_docs.md)

### `setUp`

Occurrences: 1

Context: ...oFeatureExtractorTest(unittest.TestCase):     def setUp(self):         transformers.dynamic_module_utils....

[View in documentation](test_feature_extraction_auto.py_docs.md)

### `tempfile`

Occurrences: 4

Context: ...License.  import json import os import sys import tempfile import unittest from pathlib import Path  import ...

[View in documentation](test_feature_extraction_auto.py_docs.md)

### `test_dynamic_feature_extractor`

Occurrences: 7

Context: ..._pretrained(                 "hf-internal-testing/test_dynamic_feature_extractor"             )         # If remote code is disabl...

[View in documentation](test_feature_extraction_auto.py_docs.md)

### `test_feature_extractor_from_local_directory_from_config`

Occurrences: 1

Context: ...stance(config, Wav2Vec2FeatureExtractor)      def test_feature_extractor_from_local_directory_from_config(self):         with tempfile.TemporaryDirectory()...

[View in documentation](test_feature_extraction_auto.py_docs.md)

### `test_feature_extractor_from_local_directory_from_key`

Occurrences: 1

Context: ...stance(config, Wav2Vec2FeatureExtractor)      def test_feature_extractor_from_local_directory_from_key(self):         config = AutoFeatureExtractor.from...

[View in documentation](test_feature_extraction_auto.py_docs.md)

### `test_feature_extractor_from_local_file`

Occurrences: 1

Context: ...stance(config, Wav2Vec2FeatureExtractor)      def test_feature_extractor_from_local_file(self):         config = AutoFeatureExtractor.from...

[View in documentation](test_feature_extraction_auto.py_docs.md)

### `test_feature_extractor_from_model_shortcut`

Occurrences: 1

Context: ...ic_module_utils.TIME_OUT_REMOTE_CODE = 0      def test_feature_extractor_from_model_shortcut(self):         config = AutoFeatureExtractor.from...

[View in documentation](test_feature_extraction_auto.py_docs.md)

### `test_feature_extractor_not_found`

Occurrences: 1

Context: ...Y_UNKNOWN_IDENTIFIER, revision="aaaaaa")      def test_feature_extractor_not_found(self):         with self.assertRaisesRegex(      ...

[View in documentation](test_feature_extraction_auto.py_docs.md)

### `test_from_pretrained_dynamic_feature_extractor`

Occurrences: 1

Context: ...d("hf-internal-testing/config-no-model")      def test_from_pretrained_dynamic_feature_extractor(self):         # If remote code is not set, we wi...

[View in documentation](test_feature_extraction_auto.py_docs.md)

### `test_from_pretrained_dynamic_feature_extractor_conflict`

Occurrences: 1

Context: ...TOR_MAPPING._extra_content[CustomConfig]      def test_from_pretrained_dynamic_feature_extractor_conflict(self):         class NewFeatureExtractor(Wav2Vec2...

[View in documentation](test_feature_extraction_auto.py_docs.md)

### `test_module`

Occurrences: 2

Context: ...__).parent.parent.parent.parent / "utils"))  from test_module.custom_configuration import CustomConfig  # noqa ...

[View in documentation](test_feature_extraction_auto.py_docs.md)

### `test_module.custom_configuration`

Occurrences: 1

Context: ...__).parent.parent.parent.parent / "utils"))  from test_module.custom_configuration import CustomConfig  # noqa E402 from test_module...

[View in documentation](test_feature_extraction_auto.py_docs.md)

### `test_module.custom_feature_extraction`

Occurrences: 1

Context: ...nfiguration import CustomConfig  # noqa E402 from test_module.custom_feature_extraction import CustomFeatureExtractor  # noqa E402   SAMP...

[View in documentation](test_feature_extraction_auto.py_docs.md)

### `test_new_feature_extractor_registration`

Occurrences: 1

Context: ...class__.__name__, "NewFeatureExtractor")      def test_new_feature_extractor_registration(self):         try:             AutoConfig.regist...

[View in documentation](test_feature_extraction_auto.py_docs.md)

### `test_repo_not_found`

Occurrences: 1

Context: ...stance(config, Wav2Vec2FeatureExtractor)      def test_repo_not_found(self):         with self.assertRaisesRegex(      ...

[View in documentation](test_feature_extraction_auto.py_docs.md)

### `test_revision_not_found`

Occurrences: 1

Context: ...reExtractor.from_pretrained("bert-base")      def test_revision_not_found(self):         with self.assertRaisesRegex(      ...

[View in documentation](test_feature_extraction_auto.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...    Wav2Vec2FeatureExtractor, ) from transformers.testing_utils import DUMMY_UNKNOWN_IDENTIFIER, get_tests_dir   ...

[View in documentation](test_feature_extraction_auto.py_docs.md)

### `tmp_dir`

Occurrences: 7

Context: ...ed.         with tempfile.TemporaryDirectory() as tmp_dir:             feature_extractor.save_pretrained(tm...

[View in documentation](test_feature_extraction_auto.py_docs.md)

### `to_dict`

Occurrences: 1

Context: ..._pretrained(SAMPLE_FEATURE_EXTRACTION_CONFIG_DIR).to_dict()              config_dict.pop("feature_extractor...

[View in documentation](test_feature_extraction_auto.py_docs.md)

### `to_json_string`

Occurrences: 1

Context: ...ved             dict_as_saved = json.loads(config.to_json_string())             self.assertTrue("_processor_class"...

[View in documentation](test_feature_extraction_auto.py_docs.md)

### `transformers`

Occurrences: 4

Context: ... import unittest from pathlib import Path  import transformers from transformers import (     CONFIG_MAPPING,   ...

[View in documentation](test_feature_extraction_auto.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...2Vec2Config,     Wav2Vec2FeatureExtractor, ) from transformers.testing_utils import DUMMY_UNKNOWN_IDENTIFIER, get_tests_dir   ...

[View in documentation](test_feature_extraction_auto.py_docs.md)

### `trust_remote_code`

Occurrences: 6

Context: ...internal-testing/test_dynamic_feature_extractor", trust_remote_code=False             )          feature_extractor = ...

[View in documentation](test_feature_extraction_auto.py_docs.md)

### `unittest`

Occurrences: 2

Context: ... json import os import sys import tempfile import unittest from pathlib import Path  import transformers fro...

[View in documentation](test_feature_extraction_auto.py_docs.md)

