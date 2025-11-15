# Keywords: test_configuration_common.py

**File**: `tests/test_configuration_common.py`
**Keywords extracted**: 78

---

## Keyword Index

### `AutoConfig`

Occurrences: 1

Context: ...ne:                     if sub_class.__name__ == "AutoConfig":                         sub_class = sub_class.f...

[View in documentation](test_configuration_common.py_docs.md)

### `ConfigTester`

Occurrences: 1

Context: ...ransformers_import(Path(__file__).parent)   class ConfigTester:     def __init__(self, parent, config_class=None...

[View in documentation](test_configuration_common.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2019 HuggingFace Inc. # # Licensed under the Apache License, Versi...

[View in documentation](test_configuration_common.py_docs.md)

### `NotImplementedError`

Occurrences: 4

Context: ...fig, name)}"                 )             except NotImplementedError:                 # Some models might not be able ...

[View in documentation](test_configuration_common.py_docs.md)

### `Path`

Occurrences: 2

Context: ...son import os import tempfile from pathlib import Path  from transformers import is_torch_available from...

[View in documentation](test_configuration_common.py_docs.md)

### `TemporaryDirectory`

Occurrences: 6

Context: ..._class(**self.inputs_dict)          with tempfile.TemporaryDirectory() as tmpdirname:             json_file_path = os....

[View in documentation](test_configuration_common.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...t_init:             with self.parent.assertRaises(ValueError):                 config = self.config_class()   ...

[View in documentation](test_configuration_common.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...h(__file__).parent)   class ConfigTester:     def __init__(self, parent, config_class=None, has_text_modalit...

[View in documentation](test_configuration_common.py_docs.md)

### `check_config_arguments_init`

Occurrences: 2

Context: ...     self.parent.assertIsNotNone(config)      def check_config_arguments_init(self):         if self.config_class.sub_configs: ...

[View in documentation](test_configuration_common.py_docs.md)

### `check_config_can_be_init_without_params`

Occurrences: 2

Context: ...ent.assertEqual(len(config.label2id), 3)      def check_config_can_be_init_without_params(self):         if self.config_class.has_no_defaul...

[View in documentation](test_configuration_common.py_docs.md)

### `checkpoint`

Occurrences: 3

Context: ...of the         subconfig that are loaded from the checkpoint.         """         # Check only composite confi...

[View in documentation](test_configuration_common.py_docs.md)

### `common_properties`

Occurrences: 15

Context: ...arent, config_class=None, has_text_modality=True, common_properties=None, **kwargs):         self.parent = parent    ...

[View in documentation](test_configuration_common.py_docs.md)

### `config_class`

Occurrences: 25

Context: ...lass ConfigTester:     def __init__(self, parent, config_class=None, has_text_modality=True, common_properties=N...

[View in documentation](test_configuration_common.py_docs.md)

### `config_common_kwargs`

Occurrences: 3

Context: ...port  from .utils.test_configuration_utils import config_common_kwargs   transformers_module = direct_transformers_impor...

[View in documentation](test_configuration_common.py_docs.md)

### `config_first`

Occurrences: 9

Context: ...reate_and_test_config_to_json_file(self):         config_first = self.config_class(**self.inputs_dict)          ...

[View in documentation](test_configuration_common.py_docs.md)

### `config_reloaded`

Occurrences: 2

Context: ...are identical except for `vocab_size`             config_reloaded = self.config_class.from_pretrained(tmpdirname, *...

[View in documentation](test_configuration_common.py_docs.md)

### `config_second`

Occurrences: 6

Context: ...ig_first.to_json_file(json_file_path)             config_second = self.config_class.from_json_file(json_file_path...

[View in documentation](test_configuration_common.py_docs.md)

### `copy`

Occurrences: 3

Context: ...n compliance with the License. # You may obtain a copy of the License at # #     http://www.apache.org/l...

[View in documentation](test_configuration_common.py_docs.md)

### `create_and_test_config_common_properties`

Occurrences: 2

Context: ...lf.common_properties = common_properties      def create_and_test_config_common_properties(self):         config = self.config_class(**self....

[View in documentation](test_configuration_common.py_docs.md)

### `create_and_test_config_from_and_save_pretrained`

Occurrences: 2

Context: ...econd.to_dict(), config_first.to_dict())      def create_and_test_config_from_and_save_pretrained(self):         config_first = self.config_class(*...

[View in documentation](test_configuration_common.py_docs.md)

### `create_and_test_config_from_and_save_pretrained_composite`

Occurrences: 2

Context: ...econd.to_dict(), config_first.to_dict())      def create_and_test_config_from_and_save_pretrained_composite(self):         """         Tests that composite o...

[View in documentation](test_configuration_common.py_docs.md)

### `create_and_test_config_from_and_save_pretrained_subfolder`

Occurrences: 2

Context: ..._class.from_pretrained(f".{tmpdirname}")      def create_and_test_config_from_and_save_pretrained_subfolder(self):         config_first = self.config_class(*...

[View in documentation](test_configuration_common.py_docs.md)

### `create_and_test_config_from_pretrained_custom_kwargs`

Occurrences: 2

Context: ...o_dict(), sub_config_loaded_2.to_dict())      def create_and_test_config_from_pretrained_custom_kwargs(self):         """         Tests that passing cus...

[View in documentation](test_configuration_common.py_docs.md)

### `create_and_test_config_to_json_file`

Occurrences: 2

Context: ...self.parent.assertEqual(obj[key], value)      def create_and_test_config_to_json_file(self):         config_first = self.config_class(*...

[View in documentation](test_configuration_common.py_docs.md)

### `create_and_test_config_to_json_string`

Occurrences: 2

Context: ...ntedError is raised                 pass      def create_and_test_config_to_json_string(self):         config = self.config_class(**self....

[View in documentation](test_configuration_common.py_docs.md)

### `create_and_test_config_with_num_labels`

Occurrences: 2

Context: ...eloaded_dict, original_text_config_dict)      def create_and_test_config_with_num_labels(self):         config = self.config_class(**self....

[View in documentation](test_configuration_common.py_docs.md)

### `defaults`

Occurrences: 1

Context: ...lues are loaded from checkpoint and not init from defaults         non_default_inputs = self.parent.model_te...

[View in documentation](test_configuration_common.py_docs.md)

### `direct_transformers_import`

Occurrences: 2

Context: ...is_torch_available from transformers.utils import direct_transformers_import  from .utils.test_configuration_utils import conf...

[View in documentation](test_configuration_common.py_docs.md)

### `for_model`

Occurrences: 1

Context: ...g":                         sub_class = sub_class.for_model(**general_config_dict[sub_config_key]).__class__ ...

[View in documentation](test_configuration_common.py_docs.md)

### `from_json_file`

Occurrences: 1

Context: ...th)             config_second = self.config_class.from_json_file(json_file_path)          self.parent.assertEqual(...

[View in documentation](test_configuration_common.py_docs.md)

### `from_pretrained`

Occurrences: 10

Context: ...me)             config_second = self.config_class.from_pretrained(tmpdirname)          self.parent.assertEqual(conf...

[View in documentation](test_configuration_common.py_docs.md)

### `general_config_dict`

Occurrences: 5

Context: ...fig_class.from_pretrained(tmpdirname)             general_config_dict = config.to_dict()              # Iterate over al...

[View in documentation](test_configuration_common.py_docs.md)

### `general_config_file`

Occurrences: 1

Context: ...ould be able to call `sub_config.from_pretrained('general_config_file')`         and get a result same as if we loaded ...

[View in documentation](test_configuration_common.py_docs.md)

### `general_config_loaded`

Occurrences: 3

Context: ...   config.save_pretrained(tmpdirname)             general_config_loaded = self.config_class.from_pretrained(tmpdirname)  ...

[View in documentation](test_configuration_common.py_docs.md)

### `get_config`

Occurrences: 2

Context: ... config or not hasattr(self.parent.model_tester, "get_config"):             return          # First create a c...

[View in documentation](test_configuration_common.py_docs.md)

### `get_text_config`

Occurrences: 3

Context: ...onfig_class(**self.inputs_dict)         if config.get_text_config() is config or not hasattr(self.parent.model_test...

[View in documentation](test_configuration_common.py_docs.md)

### `has_no_defaults_at_init`

Occurrences: 1

Context: ...ithout_params(self):         if self.config_class.has_no_defaults_at_init:             with self.parent.assertRaises(ValueE...

[View in documentation](test_configuration_common.py_docs.md)

### `has_text_modality`

Occurrences: 4

Context: ...    def __init__(self, parent, config_class=None, has_text_modality=True, common_properties=None, **kwargs):         ...

[View in documentation](test_configuration_common.py_docs.md)

### `hidden_size`

Occurrences: 1

Context: ...dict)         common_properties = (             ["hidden_size", "num_attention_heads", "num_hidden_layers"]    ...

[View in documentation](test_configuration_common.py_docs.md)

### `inputs_dict`

Occurrences: 10

Context: ...as_text_modality = has_text_modality         self.inputs_dict = kwargs         self.common_properties = common_...

[View in documentation](test_configuration_common.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...rom pathlib import Path  from transformers import is_torch_available from transformers.utils import direct_transformer...

[View in documentation](test_configuration_common.py_docs.md)

### `json`

Occurrences: 3

Context: ...imitations under the License.  import copy import json import os import tempfile from pathlib import Pat...

[View in documentation](test_configuration_common.py_docs.md)

### `json_file_path`

Occurrences: 3

Context: ...e.TemporaryDirectory() as tmpdirname:             json_file_path = os.path.join(tmpdirname, "config.json")        ...

[View in documentation](test_configuration_common.py_docs.md)

### `model_tester`

Occurrences: 2

Context: ...ext_config() is config or not hasattr(self.parent.model_tester, "get_config"):             return          # Fir...

[View in documentation](test_configuration_common.py_docs.md)

### `non_default_inputs`

Occurrences: 2

Context: ...rom checkpoint and not init from defaults         non_default_inputs = self.parent.model_tester.get_config().to_dict()...

[View in documentation](test_configuration_common.py_docs.md)

### `num_attention_heads`

Occurrences: 1

Context: ...ommon_properties = (             ["hidden_size", "num_attention_heads", "num_hidden_layers"]             if self.common...

[View in documentation](test_configuration_common.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...          ["hidden_size", "num_attention_heads", "num_hidden_layers"]             if self.common_properties is None a...

[View in documentation](test_configuration_common.py_docs.md)

### `num_labels`

Occurrences: 2

Context: ...   config = self.config_class(**self.inputs_dict, num_labels=5)         self.parent.assertEqual(len(config.id2...

[View in documentation](test_configuration_common.py_docs.md)

### `original_text_config`

Occurrences: 3

Context: ...= self.config_class(**non_default_inputs)         original_text_config = config.get_text_config()         text_config_ke...

[View in documentation](test_configuration_common.py_docs.md)

### `original_text_config_dict`

Occurrences: 3

Context: ...text_config_key: {"vocab_size": 20}})             original_text_config_dict = original_text_config.to_dict()             orig...

[View in documentation](test_configuration_common.py_docs.md)

### `pathlib`

Occurrences: 1

Context: ...t copy import json import os import tempfile from pathlib import Path  from transformers import is_torch_av...

[View in documentation](test_configuration_common.py_docs.md)

### `prop_name`

Occurrences: 1

Context: ... # Test if config class can be called with Config(prop_name=..)         for idx, name in enumerate(common_pro...

[View in documentation](test_configuration_common.py_docs.md)

### `results`

Occurrences: 1

Context: ...       # Verify that loading with subconfig class results in same dict as if we loaded with general composi...

[View in documentation](test_configuration_common.py_docs.md)

### `run_common_tests`

Occurrences: 1

Context: ... properly set in the config:\n{errors}")      def run_common_tests(self):         self.create_and_test_config_common...

[View in documentation](test_configuration_common.py_docs.md)

### `save_pretrained`

Occurrences: 5

Context: ...rectory() as tmpdirname:             config_first.save_pretrained(tmpdirname)             config_second = self.conf...

[View in documentation](test_configuration_common.py_docs.md)

### `sub_class`

Occurrences: 7

Context: ...oaded.sub_configs             for sub_config_key, sub_class in sub_configs.items():                 if genera...

[View in documentation](test_configuration_common.py_docs.md)

### `sub_config`

Occurrences: 2

Context: ...     has a sub-config, we should be able to call `sub_config.from_pretrained('general_config_file')`         a...

[View in documentation](test_configuration_common.py_docs.md)

### `sub_config_key`

Occurrences: 6

Context: ...general_config_loaded.sub_configs             for sub_config_key, sub_class in sub_configs.items():               ...

[View in documentation](test_configuration_common.py_docs.md)

### `sub_config_loaded`

Occurrences: 6

Context: ...ub_config_key]).__class__                         sub_config_loaded = sub_class.from_pretrained(tmpdirname)          ...

[View in documentation](test_configuration_common.py_docs.md)

### `sub_config_loaded_dict`

Occurrences: 3

Context: ...eneral composite config class                     sub_config_loaded_dict = sub_config_loaded.to_dict()                    ...

[View in documentation](test_configuration_common.py_docs.md)

### `sub_configs`

Occurrences: 6

Context: ...mmon_properties is None and not self.config_class.sub_configs             else self.common_properties         )...

[View in documentation](test_configuration_common.py_docs.md)

### `sub_tmpdirname`

Occurrences: 2

Context: ...e.TemporaryDirectory() as tmpdirname:             sub_tmpdirname = os.path.join(tmpdirname, subfolder)            ...

[View in documentation](test_configuration_common.py_docs.md)

### `tempfile`

Occurrences: 7

Context: ...icense.  import copy import json import os import tempfile from pathlib import Path  from transformers impor...

[View in documentation](test_configuration_common.py_docs.md)

### `test_configuration_utils`

Occurrences: 1

Context: ...ls import direct_transformers_import  from .utils.test_configuration_utils import config_common_kwargs   transformers_module...

[View in documentation](test_configuration_common.py_docs.md)

### `text_config_key`

Occurrences: 5

Context: ...al_text_config = config.get_text_config()         text_config_key = [key for key in config if getattr(config, key) ...

[View in documentation](test_configuration_common.py_docs.md)

### `text_config_reloaded_dict`

Occurrences: 2

Context: ..._text_config_dict["vocab_size"] = 20              text_config_reloaded_dict = config_reloaded.get_text_config().to_dict()    ...

[View in documentation](test_configuration_common.py_docs.md)

### `to_dict`

Occurrences: 13

Context: ...h)          self.parent.assertEqual(config_second.to_dict(), config_first.to_dict())      def create_and_te...

[View in documentation](test_configuration_common.py_docs.md)

### `to_json_file`

Occurrences: 1

Context: ...pdirname, "config.json")             config_first.to_json_file(json_file_path)             config_second = self....

[View in documentation](test_configuration_common.py_docs.md)

### `to_json_string`

Occurrences: 1

Context: ...self.inputs_dict)         obj = json.loads(config.to_json_string())         for key, value in self.inputs_dict.ite...

[View in documentation](test_configuration_common.py_docs.md)

### `torch`

Occurrences: 3

Context: ...                 else:                     import torch                      if config.dtype != torch.flo...

[View in documentation](test_configuration_common.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...os import tempfile from pathlib import Path  from transformers import is_torch_available from transformers.utils...

[View in documentation](test_configuration_common.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ... from transformers import is_torch_available from transformers.utils import direct_transformers_import  from .utils.te...

[View in documentation](test_configuration_common.py_docs.md)

### `transformers_module`

Occurrences: 1

Context: ...configuration_utils import config_common_kwargs   transformers_module = direct_transformers_import(Path(__file__).paren...

[View in documentation](test_configuration_common.py_docs.md)

### `transformers_version`

Occurrences: 3

Context: ...retrained(tmpdirname)                      # Pop `transformers_version`, it never exists when a config is part of a gene...

[View in documentation](test_configuration_common.py_docs.md)

### `type_from_general_config`

Occurrences: 2

Context: ...same as in the general config                     type_from_general_config = type(getattr(general_config_loaded, sub_config_...

[View in documentation](test_configuration_common.py_docs.md)

### `vocab_size`

Occurrences: 6

Context: ..._modality:             common_properties.extend(["vocab_size"])          # Test that config has the common pro...

[View in documentation](test_configuration_common.py_docs.md)

### `wrong_values`

Occurrences: 5

Context: ...     config = self.config_class(**kwargs)         wrong_values = []         for key, value in config_common_kwar...

[View in documentation](test_configuration_common.py_docs.md)

