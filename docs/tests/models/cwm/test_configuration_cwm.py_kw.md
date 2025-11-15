# Keywords: test_configuration_cwm.py

**File**: `tests/models/cwm/test_configuration_cwm.py`
**Keywords extracted**: 52

---

## Keyword Index

### `ConfigTester`

Occurrences: 3

Context: ...e_torch  from ...test_configuration_common import ConfigTester   class CwmConfigTest(unittest.TestCase):     def...

[View in documentation](test_configuration_cwm.py_docs.md)

### `CwmConfig`

Occurrences: 12

Context: ...ort unittest  from transformers.models.cwm import CwmConfig from transformers.testing_utils import require_to...

[View in documentation](test_configuration_cwm.py_docs.md)

### `CwmConfigTest`

Occurrences: 1

Context: ..._configuration_common import ConfigTester   class CwmConfigTest(unittest.TestCase):     def test_default_config(s...

[View in documentation](test_configuration_cwm.py_docs.md)

### `CwmConfigTester`

Occurrences: 1

Context: ...fig, "attention_dropout"))   @require_torch class CwmConfigTester(ConfigTester):     def __init__(self, parent, con...

[View in documentation](test_configuration_cwm.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2025 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_configuration_cwm.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...mport ConfigTester   class CwmConfigTest(unittest.TestCase):     def test_default_config(self):         """T...

[View in documentation](test_configuration_cwm.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...ypes_length(self):         with self.assertRaises(ValueError):             CwmConfig(                 num_hidd...

[View in documentation](test_configuration_cwm.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...orch class CwmConfigTester(ConfigTester):     def __init__(self, parent, config_class=None, **kwargs):      ...

[View in documentation](test_configuration_cwm.py_docs.md)

### `attention_dropout`

Occurrences: 1

Context: ...eters"))         self.assertTrue(hasattr(config, "attention_dropout"))   @require_torch class CwmConfigTester(ConfigT...

[View in documentation](test_configuration_cwm.py_docs.md)

### `config_class`

Occurrences: 6

Context: ...ter(ConfigTester):     def __init__(self, parent, config_class=None, **kwargs):         super().__init__(parent,...

[View in documentation](test_configuration_cwm.py_docs.md)

### `config_dict`

Occurrences: 4

Context: ...          num_hidden_layers=6,         )          config_dict = config.to_dict()         self.assertIn("sliding...

[View in documentation](test_configuration_cwm.py_docs.md)

### `config_tester`

Occurrences: 2

Context: ...f):         config_class = CwmConfig         self.config_tester = ConfigTester(self, config_class=config_class)  ...

[View in documentation](test_configuration_cwm.py_docs.md)

### `custom_rope_parameters`

Occurrences: 3

Context: ...   def test_rope_parameters_config(self):         custom_rope_parameters = {             "factor": 8.0,             "high_...

[View in documentation](test_configuration_cwm.py_docs.md)

### `expected_types`

Occurrences: 2

Context: ... config = CwmConfig(num_hidden_layers=8)          expected_types = [             "full_attention",  # layer 0: 0 %...

[View in documentation](test_configuration_cwm.py_docs.md)

### `from_dict`

Occurrences: 1

Context: ...es", config_dict)          new_config = CwmConfig.from_dict(config_dict)         self.assertEqual(new_config....

[View in documentation](test_configuration_cwm.py_docs.md)

### `full_attention`

Occurrences: 7

Context: ...layer_types_config(self):         layer_types = ["full_attention", "sliding_attention", "sliding_attention", "full...

[View in documentation](test_configuration_cwm.py_docs.md)

### `hidden_size`

Occurrences: 1

Context: ...tributes         self.assertTrue(hasattr(config, "hidden_size"))         self.assertTrue(hasattr(config, "num_a...

[View in documentation](test_configuration_cwm.py_docs.md)

### `high_freq_factor`

Occurrences: 1

Context: ...eters = {             "factor": 8.0,             "high_freq_factor": 2.0,             "low_freq_factor": 0.5,       ...

[View in documentation](test_configuration_cwm.py_docs.md)

### `intermediate_size`

Occurrences: 1

Context: ...heads"))         self.assertTrue(hasattr(config, "intermediate_size"))         self.assertTrue(hasattr(config, "rope_...

[View in documentation](test_configuration_cwm.py_docs.md)

### `invalid_attention`

Occurrences: 1

Context: ..._hidden_layers=2, layer_types=["full_attention", "invalid_attention"])      def test_automatic_layer_types_generation...

[View in documentation](test_configuration_cwm.py_docs.md)

### `layer_types`

Occurrences: 14

Context: ...indow, 8192)         self.assertIsInstance(config.layer_types, list)          # Llama3 defaults         self.as...

[View in documentation](test_configuration_cwm.py_docs.md)

### `low_freq_factor`

Occurrences: 1

Context: ...            "high_freq_factor": 2.0,             "low_freq_factor": 0.5,             "original_max_position_embeddi...

[View in documentation](test_configuration_cwm.py_docs.md)

### `new_config`

Occurrences: 3

Context: ...elf.assertIn("layer_types", config_dict)          new_config = CwmConfig.from_dict(config_dict)         self.a...

[View in documentation](test_configuration_cwm.py_docs.md)

### `num_attention_heads`

Occurrences: 1

Context: ..._size"))         self.assertTrue(hasattr(config, "num_attention_heads"))         self.assertTrue(hasattr(config, "num_k...

[View in documentation](test_configuration_cwm.py_docs.md)

### `num_hidden_layers`

Occurrences: 6

Context: ...on", "full_attention"]         config = CwmConfig(num_hidden_layers=4, layer_types=layer_types)          self.assertE...

[View in documentation](test_configuration_cwm.py_docs.md)

### `num_key_value_heads`

Occurrences: 1

Context: ...heads"))         self.assertTrue(hasattr(config, "num_key_value_heads"))         self.assertTrue(hasattr(config, "inter...

[View in documentation](test_configuration_cwm.py_docs.md)

### `original_max_position_embeddings`

Occurrences: 1

Context: ...             "low_freq_factor": 0.5,             "original_max_position_embeddings": 4096,             "rope_type": "llama3",       ...

[View in documentation](test_configuration_cwm.py_docs.md)

### `require_torch`

Occurrences: 2

Context: ... CwmConfig from transformers.testing_utils import require_torch  from ...test_configuration_common import ConfigT...

[View in documentation](test_configuration_cwm.py_docs.md)

### `rope_parameters`

Occurrences: 5

Context: ...size, 128256)         self.assertIsNotNone(config.rope_parameters)         self.assertEqual(config.rope_parameters[...

[View in documentation](test_configuration_cwm.py_docs.md)

### `rope_theta`

Occurrences: 1

Context: ...,             "rope_type": "llama3",             "rope_theta": 1_000_000.0,         }          config = CwmCon...

[View in documentation](test_configuration_cwm.py_docs.md)

### `rope_type`

Occurrences: 2

Context: ...         self.assertEqual(config.rope_parameters["rope_type"], "llama3")      def test_custom_sliding_window_...

[View in documentation](test_configuration_cwm.py_docs.md)

### `run_common_tests`

Occurrences: 1

Context: ...ig_class=config_class)         self.config_tester.run_common_tests() ...

[View in documentation](test_configuration_cwm.py_docs.md)

### `sliding_attention`

Occurrences: 10

Context: ...(self):         layer_types = ["full_attention", "sliding_attention", "sliding_attention", "full_attention"]         ...

[View in documentation](test_configuration_cwm.py_docs.md)

### `sliding_window`

Occurrences: 7

Context: ...   # CWM defaults         self.assertEqual(config.sliding_window, 8192)         self.assertIsInstance(config.layer...

[View in documentation](test_configuration_cwm.py_docs.md)

### `test_automatic_layer_types_generation`

Occurrences: 1

Context: ...["full_attention", "invalid_attention"])      def test_automatic_layer_types_generation(self):         # Test default pattern (every 4th ...

[View in documentation](test_configuration_cwm.py_docs.md)

### `test_config`

Occurrences: 1

Context: ...nt, config_class=config_class, **kwargs)      def test_config(self):         config_class = CwmConfig         s...

[View in documentation](test_configuration_cwm.py_docs.md)

### `test_config_inheritance_from_llama`

Occurrences: 1

Context: ..._config.layer_types, config.layer_types)      def test_config_inheritance_from_llama(self):         config = CwmConfig()          # Ll...

[View in documentation](test_configuration_cwm.py_docs.md)

### `test_config_serialization`

Occurrences: 1

Context: ...rope_parameters, custom_rope_parameters)      def test_config_serialization(self):         config = CwmConfig(             sl...

[View in documentation](test_configuration_cwm.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...rmers.testing_utils import require_torch  from ...test_configuration_common import ConfigTester   class CwmConfigTest(unittes...

[View in documentation](test_configuration_cwm.py_docs.md)

### `test_custom_layer_types_config`

Occurrences: 1

Context: ...assertEqual(config.sliding_window, 4096)      def test_custom_layer_types_config(self):         layer_types = ["full_attention", "...

[View in documentation](test_configuration_cwm.py_docs.md)

### `test_custom_sliding_window_config`

Occurrences: 1

Context: ....rope_parameters["rope_type"], "llama3")      def test_custom_sliding_window_config(self):         config = CwmConfig(sliding_window=...

[View in documentation](test_configuration_cwm.py_docs.md)

### `test_default_config`

Occurrences: 1

Context: ...  class CwmConfigTest(unittest.TestCase):     def test_default_config(self):         """Test default CWM configuration"...

[View in documentation](test_configuration_cwm.py_docs.md)

### `test_invalid_layer_type_value`

Occurrences: 1

Context: ... Only 2 types for 4 layers             )      def test_invalid_layer_type_value(self):         with self.assertRaises(ValueError)...

[View in documentation](test_configuration_cwm.py_docs.md)

### `test_invalid_layer_types_length`

Occurrences: 1

Context: ....layer_types), config.num_hidden_layers)      def test_invalid_layer_types_length(self):         with self.assertRaises(ValueError)...

[View in documentation](test_configuration_cwm.py_docs.md)

### `test_rope_parameters_config`

Occurrences: 1

Context: ...qual(config.layer_types, expected_types)      def test_rope_parameters_config(self):         custom_rope_parameters = {        ...

[View in documentation](test_configuration_cwm.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...ers.models.cwm import CwmConfig from transformers.testing_utils import require_torch  from ...test_configuration_...

[View in documentation](test_configuration_cwm.py_docs.md)

### `to_dict`

Occurrences: 1

Context: ...layers=6,         )          config_dict = config.to_dict()         self.assertIn("sliding_window", config_...

[View in documentation](test_configuration_cwm.py_docs.md)

### `transformers.models.cwm`

Occurrences: 1

Context: ...tations under the License.  import unittest  from transformers.models.cwm import CwmConfig from transformers.testing_utils ...

[View in documentation](test_configuration_cwm.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...rom transformers.models.cwm import CwmConfig from transformers.testing_utils import require_torch  from ...test_configuration_...

[View in documentation](test_configuration_cwm.py_docs.md)

### `unittest`

Occurrences: 2

Context: ...ions and # limitations under the License.  import unittest  from transformers.models.cwm import CwmConfig fr...

[View in documentation](test_configuration_cwm.py_docs.md)

### `vocab_size`

Occurrences: 1

Context: ...# Llama3 defaults         self.assertEqual(config.vocab_size, 128256)         self.assertIsNotNone(config.rope...

[View in documentation](test_configuration_cwm.py_docs.md)

