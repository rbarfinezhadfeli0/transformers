# Keywords: test_configuration_auto.py

**File**: `tests/models/auto/test_configuration_auto.py`
**Keywords extracted**: 59

---

## Keyword Index

### `AutoConfig`

Occurrences: 22

Context: ...ls.auto.configuration_auto import CONFIG_MAPPING, AutoConfig from transformers.models.bert.configuration_bert ...

[View in documentation](test_configuration_auto.py_docs.md)

### `AutoConfigTest`

Occurrences: 1

Context: ...t_tests_dir("fixtures/dummy-config.json")   class AutoConfigTest(unittest.TestCase):     def setUp(self):         ...

[View in documentation](test_configuration_auto.py_docs.md)

### `BertConfig`

Occurrences: 4

Context: ...ransformers.models.bert.configuration_bert import BertConfig from transformers.models.roberta.configuration_ro...

[View in documentation](test_configuration_auto.py_docs.md)

### `CONFIG_MAPPING`

Occurrences: 5

Context: ...ransformers.models.auto.configuration_auto import CONFIG_MAPPING, AutoConfig from transformers.models.bert.configu...

[View in documentation](test_configuration_auto.py_docs.md)

### `CustomConfig`

Occurrences: 5

Context: ..."))  from test_module.custom_configuration import CustomConfig  # noqa E402   SAMPLE_ROBERTA_CONFIG = get_tests_...

[View in documentation](test_configuration_auto.py_docs.md)

### `DUMMY_UNKNOWN_IDENTIFIER`

Occurrences: 3

Context: ...ertaConfig from transformers.testing_utils import DUMMY_UNKNOWN_IDENTIFIER, get_tests_dir   sys.path.append(str(Path(__file_...

[View in documentation](test_configuration_auto.py_docs.md)

### `EnvironmentError`

Occurrences: 2

Context: ...         with self.assertRaisesRegex(             EnvironmentError, "bert-base is not a local folder and is not a va...

[View in documentation](test_configuration_auto.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2019-present, the HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](test_configuration_auto.py_docs.md)

### `NewModelConfig`

Occurrences: 4

Context: ...     self.assertEqual(config.__class__.__name__, "NewModelConfig")          # Test the dynamic module is loaded on...

[View in documentation](test_configuration_auto.py_docs.md)

### `NewModelConfigLocal`

Occurrences: 4

Context: ...ined_dynamic_config_conflict(self):         class NewModelConfigLocal(BertConfig):             model_type = "new-model"...

[View in documentation](test_configuration_auto.py_docs.md)

### `Path`

Occurrences: 2

Context: ...port tempfile import unittest from pathlib import Path  import transformers import transformers.models.a...

[View in documentation](test_configuration_auto.py_docs.md)

### `RobertaConfig`

Occurrences: 5

Context: ...rmers.models.roberta.configuration_roberta import RobertaConfig from transformers.testing_utils import DUMMY_UNKN...

[View in documentation](test_configuration_auto.py_docs.md)

### `TemporaryDirectory`

Occurrences: 3

Context: ...rn_matching_fallback(self):         with tempfile.TemporaryDirectory() as tmp_dir:             # This model name conta...

[View in documentation](test_configuration_auto.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...mmy-config.json")   class AutoConfigTest(unittest.TestCase):     def setUp(self):         transformers.dynam...

[View in documentation](test_configuration_auto.py_docs.md)

### `ValueError`

Occurrences: 4

Context: ...raise an error             with self.assertRaises(ValueError):                 AutoConfig.register("model", Cu...

[View in documentation](test_configuration_auto.py_docs.md)

### `auto_map`

Occurrences: 1

Context: ...repo             self.assertEqual(reloaded_config.auto_map["AutoConfig"], "configuration.NewModelConfig")   ...

[View in documentation](test_configuration_auto.py_docs.md)

### `configuration_auto`

Occurrences: 1

Context: ...formers.models.auto from transformers.models.auto.configuration_auto import CONFIG_MAPPING, AutoConfig from transforme...

[View in documentation](test_configuration_auto.py_docs.md)

### `configuration_bert`

Occurrences: 1

Context: ...MAPPING, AutoConfig from transformers.models.bert.configuration_bert import BertConfig from transformers.models.robert...

[View in documentation](test_configuration_auto.py_docs.md)

### `configuration_roberta`

Occurrences: 1

Context: ...mport BertConfig from transformers.models.roberta.configuration_roberta import RobertaConfig from transformers.testing_ut...

[View in documentation](test_configuration_auto.py_docs.md)

### `custom_configuration`

Occurrences: 1

Context: ...arent.parent.parent / "utils"))  from test_module.custom_configuration import CustomConfig  # noqa E402   SAMPLE_ROBERTA...

[View in documentation](test_configuration_auto.py_docs.md)

### `dynamic_module_utils`

Occurrences: 1

Context: ...tCase):     def setUp(self):         transformers.dynamic_module_utils.TIME_OUT_REMOTE_CODE = 0      def test_module_spe...

[View in documentation](test_configuration_auto.py_docs.md)

### `exist_ok`

Occurrences: 1

Context: ..., "fake-roberta")             os.makedirs(folder, exist_ok=True)             with open(os.path.join(folder, ...

[View in documentation](test_configuration_auto.py_docs.md)

### `find_spec`

Occurrences: 1

Context: ...ec__)         self.assertIsNotNone(importlib.util.find_spec("transformers.models.auto"))      def test_config...

[View in documentation](test_configuration_auto.py_docs.md)

### `for_model`

Occurrences: 1

Context: ..._for_model_str(self):         config = AutoConfig.for_model("roberta")         self.assertIsInstance(config, ...

[View in documentation](test_configuration_auto.py_docs.md)

### `from_pretrained`

Occurrences: 15

Context: ...model_shortcut(self):         config = AutoConfig.from_pretrained("google-bert/bert-base-uncased")         self.ass...

[View in documentation](test_configuration_auto.py_docs.md)

### `get_tests_dir`

Occurrences: 2

Context: ...rs.testing_utils import DUMMY_UNKNOWN_IDENTIFIER, get_tests_dir   sys.path.append(str(Path(__file__).parent.paren...

[View in documentation](test_configuration_auto.py_docs.md)

### `importlib`

Occurrences: 2

Context: ...ions and # limitations under the License.  import importlib import json import os import sys import tempfile ...

[View in documentation](test_configuration_auto.py_docs.md)

### `json`

Occurrences: 4

Context: ...tions under the License.  import importlib import json import os import sys import tempfile import unitt...

[View in documentation](test_configuration_auto.py_docs.md)

### `model_type`

Occurrences: 1

Context: ...lass NewModelConfigLocal(BertConfig):             model_type = "new-model"          try:             AutoConfi...

[View in documentation](test_configuration_auto.py_docs.md)

### `new_config`

Occurrences: 2

Context: ...  config.save_pretrained(tmp_dir)                 new_config = AutoConfig.from_pretrained(tmp_dir)            ...

[View in documentation](test_configuration_auto.py_docs.md)

### `pathlib`

Occurrences: 1

Context: ...s import sys import tempfile import unittest from pathlib import Path  import transformers import transform...

[View in documentation](test_configuration_auto.py_docs.md)

### `reloaded_config`

Occurrences: 5

Context: ...t the dynamic module is loaded only once.         reloaded_config = AutoConfig.from_pretrained("hf-internal-testing...

[View in documentation](test_configuration_auto.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...aryDirectory() as tmp_dir:                 config.save_pretrained(tmp_dir)                 new_config = AutoConfig....

[View in documentation](test_configuration_auto.py_docs.md)

### `setUp`

Occurrences: 1

Context: ... class AutoConfigTest(unittest.TestCase):     def setUp(self):         transformers.dynamic_module_utils....

[View in documentation](test_configuration_auto.py_docs.md)

### `tempfile`

Occurrences: 4

Context: ...importlib import json import os import sys import tempfile import unittest from pathlib import Path  import ...

[View in documentation](test_configuration_auto.py_docs.md)

### `test_config_for_model_str`

Occurrences: 1

Context: ....assertIsInstance(config, RobertaConfig)      def test_config_for_model_str(self):         config = AutoConfig.for_model("rob...

[View in documentation](test_configuration_auto.py_docs.md)

### `test_config_from_model_shortcut`

Occurrences: 1

Context: ...l.find_spec("transformers.models.auto"))      def test_config_from_model_shortcut(self):         config = AutoConfig.from_pretraine...

[View in documentation](test_configuration_auto.py_docs.md)

### `test_config_model_type_from_local_file`

Occurrences: 1

Context: ...elf.assertIsInstance(config, BertConfig)      def test_config_model_type_from_local_file(self):         config = AutoConfig.from_pretraine...

[View in documentation](test_configuration_auto.py_docs.md)

### `test_config_model_type_from_model_identifier`

Occurrences: 1

Context: ....assertIsInstance(config, RobertaConfig)      def test_config_model_type_from_model_identifier(self):         config = AutoConfig.from_pretraine...

[View in documentation](test_configuration_auto.py_docs.md)

### `test_dynamic_model`

Occurrences: 7

Context: ...= AutoConfig.from_pretrained("hf-internal-testing/test_dynamic_model")         # If remote code is disabled, we can't ...

[View in documentation](test_configuration_auto.py_docs.md)

### `test_from_pretrained_dynamic_config`

Occurrences: 1

Context: ...Y_UNKNOWN_IDENTIFIER, revision="aaaaaa")      def test_from_pretrained_dynamic_config(self):         # If remote code is not set, we wi...

[View in documentation](test_configuration_auto.py_docs.md)

### `test_from_pretrained_dynamic_config_conflict`

Occurrences: 1

Context: ...ig.__class__.__name__, "NewModelConfig")      def test_from_pretrained_dynamic_config_conflict(self):         class NewModelConfigLocal(BertConf...

[View in documentation](test_configuration_auto.py_docs.md)

### `test_module`

Occurrences: 1

Context: ...__).parent.parent.parent.parent / "utils"))  from test_module.custom_configuration import CustomConfig  # noqa ...

[View in documentation](test_configuration_auto.py_docs.md)

### `test_module.custom_configuration`

Occurrences: 1

Context: ...__).parent.parent.parent.parent / "utils"))  from test_module.custom_configuration import CustomConfig  # noqa E402   SAMPLE_ROBERTA...

[View in documentation](test_configuration_auto.py_docs.md)

### `test_module_spec`

Occurrences: 1

Context: ...ic_module_utils.TIME_OUT_REMOTE_CODE = 0      def test_module_spec(self):         self.assertIsNotNone(transformers....

[View in documentation](test_configuration_auto.py_docs.md)

### `test_new_config_registration`

Occurrences: 1

Context: ...assertEqual(type(config), RobertaConfig)      def test_new_config_registration(self):         try:             AutoConfig.regist...

[View in documentation](test_configuration_auto.py_docs.md)

### `test_pattern_matching_fallback`

Occurrences: 1

Context: ....assertIsInstance(config, RobertaConfig)      def test_pattern_matching_fallback(self):         with tempfile.TemporaryDirectory()...

[View in documentation](test_configuration_auto.py_docs.md)

### `test_repo_not_found`

Occurrences: 1

Context: ... CONFIG_MAPPING._extra_content["custom"]      def test_repo_not_found(self):         with self.assertRaisesRegex(      ...

[View in documentation](test_configuration_auto.py_docs.md)

### `test_revision_not_found`

Occurrences: 1

Context: ... AutoConfig.from_pretrained("bert-base")      def test_revision_not_found(self):         with self.assertRaisesRegex(      ...

[View in documentation](test_configuration_auto.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...on_roberta import RobertaConfig from transformers.testing_utils import DUMMY_UNKNOWN_IDENTIFIER, get_tests_dir   ...

[View in documentation](test_configuration_auto.py_docs.md)

### `tmp_dir`

Occurrences: 9

Context: ...f):         with tempfile.TemporaryDirectory() as tmp_dir:             # This model name contains bert and ...

[View in documentation](test_configuration_auto.py_docs.md)

### `transformers`

Occurrences: 9

Context: ... import unittest from pathlib import Path  import transformers import transformers.models.auto from transformers...

[View in documentation](test_configuration_auto.py_docs.md)

### `transformers.models.auto`

Occurrences: 4

Context: ...m pathlib import Path  import transformers import transformers.models.auto from transformers.models.auto.configuration_auto ...

[View in documentation](test_configuration_auto.py_docs.md)

### `transformers.models.auto.configuration_auto`

Occurrences: 1

Context: ...transformers import transformers.models.auto from transformers.models.auto.configuration_auto import CONFIG_MAPPING, AutoConfig from transforme...

[View in documentation](test_configuration_auto.py_docs.md)

### `transformers.models.bert.configuration_bert`

Occurrences: 1

Context: ...ation_auto import CONFIG_MAPPING, AutoConfig from transformers.models.bert.configuration_bert import BertConfig from transformers.models.robert...

[View in documentation](test_configuration_auto.py_docs.md)

### `transformers.models.roberta.configuration_roberta`

Occurrences: 1

Context: ...ls.bert.configuration_bert import BertConfig from transformers.models.roberta.configuration_roberta import RobertaConfig from transformers.testing_ut...

[View in documentation](test_configuration_auto.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...a.configuration_roberta import RobertaConfig from transformers.testing_utils import DUMMY_UNKNOWN_IDENTIFIER, get_tests_dir   ...

[View in documentation](test_configuration_auto.py_docs.md)

### `trust_remote_code`

Occurrences: 6

Context: ...trained("hf-internal-testing/test_dynamic_model", trust_remote_code=False)          config = AutoConfig.from_pretrain...

[View in documentation](test_configuration_auto.py_docs.md)

### `unittest`

Occurrences: 2

Context: ... json import os import sys import tempfile import unittest from pathlib import Path  import transformers imp...

[View in documentation](test_configuration_auto.py_docs.md)

