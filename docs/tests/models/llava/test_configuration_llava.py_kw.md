# Keywords: test_configuration_llava.py

**File**: `tests/models/llava/test_configuration_llava.py`
**Keywords extracted**: 35

---

## Keyword Index

### `LlavaConfig`

Occurrences: 8

Context: ...empfile import unittest  from transformers import LlavaConfig   class LlavaConfigTest(unittest.TestCase):     d...

[View in documentation](test_configuration_llava.py_docs.md)

### `LlavaConfigTest`

Occurrences: 1

Context: ...est  from transformers import LlavaConfig   class LlavaConfigTest(unittest.TestCase):     def test_llava_reload(sel...

[View in documentation](test_configuration_llava.py_docs.md)

### `TemporaryDirectory`

Occurrences: 3

Context: ...t llava configs         """         with tempfile.TemporaryDirectory() as tmp_dir:             config = LlavaConfig() ...

[View in documentation](test_configuration_llava.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...port LlavaConfig   class LlavaConfigTest(unittest.TestCase):     def test_llava_reload(self):         """   ...

[View in documentation](test_configuration_llava.py_docs.md)

### `default_values`

Occurrences: 4

Context: ...bitrarily composed subconfigs         """         default_values = LlavaConfig().to_diff_dict()         default_va...

[View in documentation](test_configuration_llava.py_docs.md)

### `from_pretrained`

Occurrences: 3

Context: ...ined(tmp_dir)              reloaded = LlavaConfig.from_pretrained(tmp_dir)             assert config.to_dict() == r...

[View in documentation](test_configuration_llava.py_docs.md)

### `head_dim`

Occurrences: 2

Context: ...            "model_type": "pixtral",             "head_dim": 64,             "hidden_act": "silu",          ...

[View in documentation](test_configuration_llava.py_docs.md)

### `hidden_act`

Occurrences: 1

Context: ...ixtral",             "head_dim": 64,             "hidden_act": "silu",             "image_size": 1024,        ...

[View in documentation](test_configuration_llava.py_docs.md)

### `hidden_size`

Occurrences: 1

Context: ...            "model_type": "mistral",             "hidden_size": 5120,             "head_dim": 128,             ...

[View in documentation](test_configuration_llava.py_docs.md)

### `image_size`

Occurrences: 1

Context: ...4,             "hidden_act": "silu",             "image_size": 1024,             "is_composition": True,      ...

[View in documentation](test_configuration_llava.py_docs.md)

### `intermediate_size`

Occurrences: 1

Context: ...          "num_attention_heads": 32,             "intermediate_size": 14336,             "is_composition": True,     ...

[View in documentation](test_configuration_llava.py_docs.md)

### `is_composition`

Occurrences: 2

Context: ...lu",             "image_size": 1024,             "is_composition": True,             "patch_size": 16,            ...

[View in documentation](test_configuration_llava.py_docs.md)

### `max_position_embeddings`

Occurrences: 1

Context: ...             "is_composition": True,             "max_position_embeddings": 1024000,             "num_hidden_layers": 40,  ...

[View in documentation](test_configuration_llava.py_docs.md)

### `model_type`

Occurrences: 4

Context: ...       """         vision_config = {             "model_type": "pixtral",             "head_dim": 64,         ...

[View in documentation](test_configuration_llava.py_docs.md)

### `num_attention_heads`

Occurrences: 1

Context: ...: 5120,             "head_dim": 128,             "num_attention_heads": 32,             "intermediate_size": 14336,    ...

[View in documentation](test_configuration_llava.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ... "max_position_embeddings": 1024000,             "num_hidden_layers": 40,             "num_key_value_heads": 8,      ...

[View in documentation](test_configuration_llava.py_docs.md)

### `num_key_value_heads`

Occurrences: 1

Context: ...            "num_hidden_layers": 40,             "num_key_value_heads": 8,             "rms_norm_eps": 1e-05,          ...

[View in documentation](test_configuration_llava.py_docs.md)

### `patch_size`

Occurrences: 1

Context: ...             "is_composition": True,             "patch_size": 16,             "rope_theta": 10000.0,         ...

[View in documentation](test_configuration_llava.py_docs.md)

### `rms_norm_eps`

Occurrences: 1

Context: ...           "num_key_value_heads": 8,             "rms_norm_eps": 1e-05,             "rope_theta": 1000000000.0, ...

[View in documentation](test_configuration_llava.py_docs.md)

### `rope_theta`

Occurrences: 2

Context: ... True,             "patch_size": 16,             "rope_theta": 10000.0,             "tie_word_embeddings": Fal...

[View in documentation](test_configuration_llava.py_docs.md)

### `save_pretrained`

Occurrences: 3

Context: ...        config = LlavaConfig()             config.save_pretrained(tmp_dir)              reloaded = LlavaConfig.from...

[View in documentation](test_configuration_llava.py_docs.md)

### `sliding_window`

Occurrences: 1

Context: ...         "rope_theta": 1000000000.0,             "sliding_window": None,             "vocab_size": 131072,        ...

[View in documentation](test_configuration_llava.py_docs.md)

### `tempfile`

Occurrences: 4

Context: ...import tempfile import unittest  from transformers import LlavaCo...

[View in documentation](test_configuration_llava.py_docs.md)

### `test_arbitrary_reload`

Occurrences: 1

Context: ...t config.to_dict() == reloaded.to_dict()      def test_arbitrary_reload(self):         """         Simple test for reload...

[View in documentation](test_configuration_llava.py_docs.md)

### `test_llava_reload`

Occurrences: 1

Context: ...class LlavaConfigTest(unittest.TestCase):     def test_llava_reload(self):         """         Simple test for reload...

[View in documentation](test_configuration_llava.py_docs.md)

### `test_pixtral_reload`

Occurrences: 1

Context: ...t config.to_dict() == reloaded.to_dict()      def test_pixtral_reload(self):         """         Simple test for reload...

[View in documentation](test_configuration_llava.py_docs.md)

### `text_config`

Occurrences: 4

Context: ... "tie_word_embeddings": False,         }          text_config = {             "model_type": "mistral",         ...

[View in documentation](test_configuration_llava.py_docs.md)

### `tie_word_embeddings`

Occurrences: 1

Context: ...,             "rope_theta": 10000.0,             "tie_word_embeddings": False,         }          text_config = {      ...

[View in documentation](test_configuration_llava.py_docs.md)

### `tmp_dir`

Occurrences: 9

Context: ..."""         with tempfile.TemporaryDirectory() as tmp_dir:             config = LlavaConfig()             c...

[View in documentation](test_configuration_llava.py_docs.md)

### `to_dict`

Occurrences: 6

Context: ...rom_pretrained(tmp_dir)             assert config.to_dict() == reloaded.to_dict()      def test_pixtral_rel...

[View in documentation](test_configuration_llava.py_docs.md)

### `to_diff_dict`

Occurrences: 1

Context: ...       """         default_values = LlavaConfig().to_diff_dict()         default_values["vision_config"]["model_...

[View in documentation](test_configuration_llava.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...import tempfile import unittest  from transformers import LlavaConfig   class LlavaConfigTest(unitte...

[View in documentation](test_configuration_llava.py_docs.md)

### `unittest`

Occurrences: 2

Context: ...import tempfile import unittest  from transformers import LlavaConfig   class Lla...

[View in documentation](test_configuration_llava.py_docs.md)

### `vision_config`

Occurrences: 4

Context: ...for reloading pixtral configs         """         vision_config = {             "model_type": "pixtral",         ...

[View in documentation](test_configuration_llava.py_docs.md)

### `vocab_size`

Occurrences: 1

Context: ...             "sliding_window": None,             "vocab_size": 131072,         }          with tempfile.Tempor...

[View in documentation](test_configuration_llava.py_docs.md)

