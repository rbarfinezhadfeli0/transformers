# Keywords: test_modeling_rope_utils.py

**File**: `tests/utils/test_modeling_rope_utils.py`
**Keywords extracted**: 69

---

## Keyword Index

### `AssertionError`

Occurrences: 2

Context: ...ters = rope_config         with self.assertRaises(AssertionError):  # confirm that no warnings are thrown         ...

[View in documentation](test_modeling_rope_utils.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 HuggingFace Inc. # # Licensed under the Apache License, Versi...

[View in documentation](test_modeling_rope_utils.py_docs.md)

### `KeyError`

Occurrences: 2

Context: ...eta": 10000.0}             with self.assertRaises(KeyError):                 rope_config_validation(config) ...

[View in documentation](test_modeling_rope_utils.py_docs.md)

### `LlamaConfig`

Occurrences: 9

Context: ...rt math import unittest  from transformers import LlamaConfig from transformers.testing_utils import is_torch_a...

[View in documentation](test_modeling_rope_utils.py_docs.md)

### `LlamaRotaryEmbedding`

Occurrences: 7

Context: ...m transformers.models.llama.modeling_llama import LlamaRotaryEmbedding   @require_torch class RopeTest(unittest.TestCase...

[View in documentation](test_modeling_rope_utils.py_docs.md)

### `NoneType`

Occurrences: 1

Context: ...ypeError: '<' not supported between instances of 'NoneType' and 'int'" is not raised.             rope_confi...

[View in documentation](test_modeling_rope_utils.py_docs.md)

### `ROPE_INIT_FUNCTIONS`

Occurrences: 7

Context: ...):     import torch      from transformers import ROPE_INIT_FUNCTIONS     from transformers.modeling_rope_utils import ...

[View in documentation](test_modeling_rope_utils.py_docs.md)

### `RopeTest`

Occurrences: 1

Context: ...mport LlamaRotaryEmbedding   @require_torch class RopeTest(unittest.TestCase):     def test_rope_validation(...

[View in documentation](test_modeling_rope_utils.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...mbedding   @require_torch class RopeTest(unittest.TestCase):     def test_rope_validation(self):         con...

[View in documentation](test_modeling_rope_utils.py_docs.md)

### `TypeError`

Occurrences: 1

Context: ...ention_factor"), None)             # Verify that "TypeError: '<' not supported between instances of 'NoneType...

[View in documentation](test_modeling_rope_utils.py_docs.md)

### `all_rope_types`

Occurrences: 3

Context: ...ion(self):         config = LlamaConfig()         all_rope_types = ROPE_INIT_FUNCTIONS.keys()          # The base ...

[View in documentation](test_modeling_rope_utils.py_docs.md)

### `assert_close`

Occurrences: 12

Context: ...s always 1 for default RoPE         torch.testing.assert_close(inv_freq, EXPECTED_INV_FREQ)      def test_linear...

[View in documentation](test_modeling_rope_utils.py_docs.md)

### `attention_factor`

Occurrences: 7

Context: ...ar", "dynamic", "yarn", "longrope"],             "attention_factor": ["yarn", "longrope"],             "beta_fast": ...

[View in documentation](test_modeling_rope_utils.py_docs.md)

### `attention_scale`

Occurrences: 16

Context: ...compute_default_rope_parameters         inv_freq, attention_scale = rope_fn(config=config, device=torch_device)    ...

[View in documentation](test_modeling_rope_utils.py_docs.md)

### `beta_fast`

Occurrences: 9

Context: ...ntion_factor": ["yarn", "longrope"],             "beta_fast": ["yarn"],             "beta_slow": ["yarn"],   ...

[View in documentation](test_modeling_rope_utils.py_docs.md)

### `beta_slow`

Occurrences: 7

Context: ...,             "beta_fast": ["yarn"],             "beta_slow": ["yarn"],             "short_factor": ["longrop...

[View in documentation](test_modeling_rope_utils.py_docs.md)

### `compute_default_rope_parameters`

Occurrences: 6

Context: ...factor"))          rope_fn = LlamaRotaryEmbedding.compute_default_rope_parameters         inv_freq, attention_scale = rope_fn(confi...

[View in documentation](test_modeling_rope_utils.py_docs.md)

### `default_inv_freq`

Occurrences: 19

Context: ...Embedding.compute_default_rope_parameters         default_inv_freq, _ = default_rope_fn(config=config, device=torch_...

[View in documentation](test_modeling_rope_utils.py_docs.md)

### `default_rope_fn`

Occurrences: 2

Context: ...versely**)         config = LlamaConfig()         default_rope_fn = LlamaRotaryEmbedding.compute_default_rope_param...

[View in documentation](test_modeling_rope_utils.py_docs.md)

### `global_attn`

Occurrences: 2

Context: ...oPE per layer type         config.layer_types = ["global_attn", "local_attn"]         config.rope_parameters = ...

[View in documentation](test_modeling_rope_utils.py_docs.md)

### `hidden_size`

Occurrences: 6

Context: ...theta": 10000.0})         self.assertEqual(config.hidden_size, 4096)         self.assertEqual(config.num_attent...

[View in documentation](test_modeling_rope_utils.py_docs.md)

### `high_freq_factor`

Occurrences: 7

Context: ...           "low_freq_factor": 1,                 "high_freq_factor": 4,             }             _, attention_scale...

[View in documentation](test_modeling_rope_utils.py_docs.md)

### `ignore_keys`

Occurrences: 2

Context: ...del-specific RoPE kwargs and bypass warning with `ignore_keys`         model_specific_kwarg = "mrope_sections" ...

[View in documentation](test_modeling_rope_utils.py_docs.md)

### `inv_freq`

Occurrences: 30

Context: ...Embedding.compute_default_rope_parameters         inv_freq, attention_scale = rope_fn(config=config, device=...

[View in documentation](test_modeling_rope_utils.py_docs.md)

### `is_bounded_by_factor`

Occurrences: 4

Context: ...pe_fn(config=config, device=torch_device)         is_bounded_by_factor = [             ((default_inv_freq[idx] / factor)...

[View in documentation](test_modeling_rope_utils.py_docs.md)

### `is_interpolating`

Occurrences: 3

Context: ...pe_fn(config=config, device=torch_device)         is_interpolating = [             yarn_inv_freq_value < (default_in...

[View in documentation](test_modeling_rope_utils.py_docs.md)

### `is_scaled`

Occurrences: 2

Context: ...pe_fn(config=config, device=torch_device)         is_scaled = [yarn_inv_freq_value < default_inv_freq[idx] fo...

[View in documentation](test_modeling_rope_utils.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...lamaConfig from transformers.testing_utils import is_torch_available, require_torch, torch_device   if is_torch_availa...

[View in documentation](test_modeling_rope_utils.py_docs.md)

### `layer_types`

Occurrences: 1

Context: ... have separate RoPE per layer type         config.layer_types = ["global_attn", "local_attn"]         config.ro...

[View in documentation](test_modeling_rope_utils.py_docs.md)

### `local_attn`

Occurrences: 3

Context: ...ype         config.layer_types = ["global_attn", "local_attn"]         config.rope_parameters = {             ...

[View in documentation](test_modeling_rope_utils.py_docs.md)

### `long_factor`

Occurrences: 12

Context: ...       "short_factor": ["longrope"],             "long_factor": ["longrope"],         }         for rope_type i...

[View in documentation](test_modeling_rope_utils.py_docs.md)

### `low_freq_factor`

Occurrences: 6

Context: ..._max_position_embeddings": 2048,                 "low_freq_factor": 1,                 "high_freq_factor": 4,      ...

[View in documentation](test_modeling_rope_utils.py_docs.md)

### `math`

Occurrences: 9

Context: ...ons and # limitations under the License.   import math import unittest  from transformers import LlamaCo...

[View in documentation](test_modeling_rope_utils.py_docs.md)

### `max_position_embeddings`

Occurrences: 9

Context: ...   "original_max_position_embeddings": int(config.max_position_embeddings / 2.0),         }         config.rope_parameters ...

[View in documentation](test_modeling_rope_utils.py_docs.md)

### `model_specific_kwarg`

Occurrences: 4

Context: ...rgs and bypass warning with `ignore_keys`         model_specific_kwarg = "mrope_sections"  # e,g in Qwen2-VL          co...

[View in documentation](test_modeling_rope_utils.py_docs.md)

### `modeling_llama`

Occurrences: 1

Context: ...fig_validation     from transformers.models.llama.modeling_llama import LlamaRotaryEmbedding   @require_torch clas...

[View in documentation](test_modeling_rope_utils.py_docs.md)

### `modeling_rope_utils`

Occurrences: 5

Context: ... import ROPE_INIT_FUNCTIONS     from transformers.modeling_rope_utils import rope_config_validation     from transforme...

[View in documentation](test_modeling_rope_utils.py_docs.md)

### `mrope_sections`

Occurrences: 1

Context: ...ith `ignore_keys`         model_specific_kwarg = "mrope_sections"  # e,g in Qwen2-VL          config.rope_paramete...

[View in documentation](test_modeling_rope_utils.py_docs.md)

### `num_attention_heads`

Occurrences: 6

Context: ...idden_size, 4096)         self.assertEqual(config.num_attention_heads, 32)         self.assertFalse(hasattr(config, "pa...

[View in documentation](test_modeling_rope_utils.py_docs.md)

### `original_max_position_embeddings`

Occurrences: 9

Context: ...(self):         """Tests that models with no/bad `original_max_position_embeddings` raise a warning"""         config = LlamaConfig(...

[View in documentation](test_modeling_rope_utils.py_docs.md)

### `partial_rotary_factor`

Occurrences: 5

Context: ...ds, 32)         self.assertFalse(hasattr(config, "partial_rotary_factor"))          rope_fn = LlamaRotaryEmbedding.comput...

[View in documentation](test_modeling_rope_utils.py_docs.md)

### `require_torch`

Occurrences: 2

Context: ...sformers.testing_utils import is_torch_available, require_torch, torch_device   if is_torch_available():     impo...

[View in documentation](test_modeling_rope_utils.py_docs.md)

### `rope_config`

Occurrences: 6

Context: ...al_max_position_embeddings -> no warnings         rope_config = {             "rope_type": "yarn",             ...

[View in documentation](test_modeling_rope_utils.py_docs.md)

### `rope_config_validation`

Occurrences: 12

Context: ...     from transformers.modeling_rope_utils import rope_config_validation     from transformers.models.llama.modeling_llama...

[View in documentation](test_modeling_rope_utils.py_docs.md)

### `rope_fn`

Occurrences: 33

Context: ...asattr(config, "partial_rotary_factor"))          rope_fn = LlamaRotaryEmbedding.compute_default_rope_param...

[View in documentation](test_modeling_rope_utils.py_docs.md)

### `rope_parameters`

Occurrences: 32

Context: ...r rope_type in all_rope_types:             config.rope_parameters = {"rope_type": rope_type, "rope_theta": 10000.0}...

[View in documentation](test_modeling_rope_utils.py_docs.md)

### `rope_theta`

Occurrences: 29

Context: ...onfig.rope_parameters = {"rope_type": rope_type, "rope_theta": 10000.0}             with self.assertRaises(Key...

[View in documentation](test_modeling_rope_utils.py_docs.md)

### `rope_type`

Occurrences: 34

Context: ...PE types, then validation should fail         for rope_type in all_rope_types:             config.rope_parame...

[View in documentation](test_modeling_rope_utils.py_docs.md)

### `seq_len`

Occurrences: 14

Context: ...ng strategy, it will not scale unless we provide `seq_len` larger than the         # model's original train...

[View in documentation](test_modeling_rope_utils.py_docs.md)

### `short_factor`

Occurrences: 12

Context: ...,             "beta_slow": ["yarn"],             "short_factor": ["longrope"],             "long_factor": ["long...

[View in documentation](test_modeling_rope_utils.py_docs.md)

### `test_default_rope_numerically`

Occurrences: 1

Context: ...ertIn("implicit factor", logs.output[0])      def test_default_rope_numerically(self):         # Note: some RoPE scaling methods ...

[View in documentation](test_modeling_rope_utils.py_docs.md)

### `test_dynamic_rope_numerically`

Occurrences: 1

Context: ...ose(inv_freq, default_inv_freq / factor)      def test_dynamic_rope_numerically(self):         # fmt: off         EXPECTED_INV_FR...

[View in documentation](test_modeling_rope_utils.py_docs.md)

### `test_linear_rope_numerically`

Occurrences: 1

Context: ...ssert_close(inv_freq, EXPECTED_INV_FREQ)      def test_linear_rope_numerically(self):         # This is a linear scaling strateg...

[View in documentation](test_modeling_rope_utils.py_docs.md)

### `test_llama3_rope_numerically`

Occurrences: 1

Context: ...ch.tensor(long_factor).to(torch_device))      def test_llama3_rope_numerically(self):         # fmt: off         EXPECTED_INV_FR...

[View in documentation](test_modeling_rope_utils.py_docs.md)

### `test_longrope_rope_numerically`

Occurrences: 1

Context: ...ssert_close(inv_freq, EXPECTED_INV_FREQ)      def test_longrope_rope_numerically(self):         # input sanity checks: if these ch...

[View in documentation](test_modeling_rope_utils.py_docs.md)

### `test_rope_validation`

Occurrences: 1

Context: ..._torch class RopeTest(unittest.TestCase):     def test_rope_validation(self):         config = LlamaConfig()         all...

[View in documentation](test_modeling_rope_utils.py_docs.md)

### `test_yarn_original_original_max_position_embeddings_validation`

Occurrences: 1

Context: ...]         rope_config_validation(config)      def test_yarn_original_original_max_position_embeddings_validation(self):         """Tests that models with no/bad `...

[View in documentation](test_modeling_rope_utils.py_docs.md)

### `test_yarn_rope_numerically`

Occurrences: 1

Context: ...ssert_close(inv_freq, EXPECTED_INV_FREQ)      def test_yarn_rope_numerically(self):         # fmt: off         EXPECTED_INV_FR...

[View in documentation](test_modeling_rope_utils.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...transformers import LlamaConfig from transformers.testing_utils import is_torch_available, require_torch, torch_d...

[View in documentation](test_modeling_rope_utils.py_docs.md)

### `torch`

Occurrences: 22

Context: ...orch_device   if is_torch_available():     import torch      from transformers import ROPE_INIT_FUNCTIONS...

[View in documentation](test_modeling_rope_utils.py_docs.md)

### `torch_device`

Occurrences: 31

Context: ...g_utils import is_torch_available, require_torch, torch_device   if is_torch_available():     import torch      ...

[View in documentation](test_modeling_rope_utils.py_docs.md)

### `transformers`

Occurrences: 9

Context: ... the License.   import math import unittest  from transformers import LlamaConfig from transformers.testing_util...

[View in documentation](test_modeling_rope_utils.py_docs.md)

### `transformers.modeling_rope_utils`

Occurrences: 5

Context: ... transformers import ROPE_INIT_FUNCTIONS     from transformers.modeling_rope_utils import rope_config_validation     from transforme...

[View in documentation](test_modeling_rope_utils.py_docs.md)

### `transformers.models.llama.modeling_llama`

Occurrences: 1

Context: ...rope_utils import rope_config_validation     from transformers.models.llama.modeling_llama import LlamaRotaryEmbedding   @require_torch clas...

[View in documentation](test_modeling_rope_utils.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...ittest  from transformers import LlamaConfig from transformers.testing_utils import is_torch_available, require_torch, torch_d...

[View in documentation](test_modeling_rope_utils.py_docs.md)

### `unittest`

Occurrences: 2

Context: ...mitations under the License.   import math import unittest  from transformers import LlamaConfig from transf...

[View in documentation](test_modeling_rope_utils.py_docs.md)

### `valid_param_mapping`

Occurrences: 2

Context: ... raise an exception if incorrectly passed         valid_param_mapping = {             "factor": ["linear", "dynamic", "...

[View in documentation](test_modeling_rope_utils.py_docs.md)

### `valid_rope_types`

Occurrences: 2

Context: ...pe_type in all_rope_types:             for param, valid_rope_types in valid_param_mapping.items():                 #...

[View in documentation](test_modeling_rope_utils.py_docs.md)

### `yarn_inv_freq_value`

Occurrences: 6

Context: ...   ((default_inv_freq[idx] / factor) - margin) <= yarn_inv_freq_value <= (default_inv_freq[idx] + margin)             f...

[View in documentation](test_modeling_rope_utils.py_docs.md)

