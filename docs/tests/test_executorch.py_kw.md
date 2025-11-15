# Keywords: test_executorch.py

**File**: `tests/test_executorch.py`
**Keywords extracted**: 50

---

## Keyword Index

### `AutoModelForCausalLM`

Occurrences: 2

Context: ... unittest  import torch  from transformers import AutoModelForCausalLM, set_seed from transformers.generation.configurat...

[View in documentation](test_executorch.py_docs.md)

### `ExecutorchTest`

Occurrences: 1

Context: ...utils import require_torch   @require_torch class ExecutorchTest(unittest.TestCase):     def setUp(self):         ...

[View in documentation](test_executorch.py_docs.md)

### `GenerationConfig`

Occurrences: 4

Context: ...ransformers.generation.configuration_utils import GenerationConfig from transformers.integrations.executorch import ...

[View in documentation](test_executorch.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2025 HuggingFace Inc. # # Licensed under the Apache License, Versi...

[View in documentation](test_executorch.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...ch   @require_torch class ExecutorchTest(unittest.TestCase):     def setUp(self):         if not is_torch_gr...

[View in documentation](test_executorch.py_docs.md)

### `TorchExportableModuleWithHybridCache`

Occurrences: 3

Context: ... (     TorchExportableModuleForDecoderOnlyLM,     TorchExportableModuleWithHybridCache,     TorchExportableModuleWithStaticCache, ) from...

[View in documentation](test_executorch.py_docs.md)

### `TorchExportableModuleWithStaticCache`

Occurrences: 3

Context: ...LM,     TorchExportableModuleWithHybridCache,     TorchExportableModuleWithStaticCache, ) from transformers.pytorch_utils import is_torc...

[View in documentation](test_executorch.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ... and inputs_embeds         with self.assertRaises(ValueError):             module.export(input_ids=self.input_...

[View in documentation](test_executorch.py_docs.md)

### `assert_close`

Occurrences: 6

Context: ...sition=self.cache_position)         torch.testing.assert_close(eager_output_ids, wrapped_output_ids, atol=1e-4, ...

[View in documentation](test_executorch.py_docs.md)

### `batch_size`

Occurrences: 3

Context: ...plementation="static",             cache_config={"batch_size": 1, "max_cache_len": 32, "device": "cpu"},      ...

[View in documentation](test_executorch.py_docs.md)

### `cache_config`

Occurrences: 3

Context: ...       cache_implementation="static",             cache_config={"batch_size": 1, "max_cache_len": 32, "device": ...

[View in documentation](test_executorch.py_docs.md)

### `cache_implementation`

Occurrences: 3

Context: ...onConfig(             use_cache=True,             cache_implementation="static",             cache_config={"batch_size":...

[View in documentation](test_executorch.py_docs.md)

### `cache_position`

Occurrences: 17

Context: ...1, 3, self.model.config.hidden_size)         self.cache_position = torch.arange(3, dtype=torch.long)      def test...

[View in documentation](test_executorch.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...orCausalLM, set_seed from transformers.generation.configuration_utils import GenerationConfig from transformers.integra...

[View in documentation](test_executorch.py_docs.md)

### `eager_output_embeds`

Occurrences: 6

Context: ...=1e-4)          # Test with inputs_embeds         eager_output_embeds = self.model(inputs_embeds=self.inputs_embeds, us...

[View in documentation](test_executorch.py_docs.md)

### `eager_output_ids`

Occurrences: 6

Context: ...elf.model)          # Test with input_ids         eager_output_ids = self.model(input_ids=self.input_ids, use_cache=...

[View in documentation](test_executorch.py_docs.md)

### `exported_output_embeds`

Occurrences: 2

Context: ...lf.inputs_embeds, use_cache=False).logits         exported_output_embeds = exported_program_embeds.module()(             i...

[View in documentation](test_executorch.py_docs.md)

### `exported_output_ids`

Occurrences: 2

Context: ...s=self.input_ids, use_cache=False).logits         exported_output_ids = exported_program_ids.module()(             inpu...

[View in documentation](test_executorch.py_docs.md)

### `exported_program_embeds`

Occurrences: 2

Context: ...         # Test export with inputs_embeds         exported_program_embeds = module.export(inputs_embeds=self.inputs_embeds,...

[View in documentation](test_executorch.py_docs.md)

### `exported_program_ids`

Occurrences: 2

Context: ...el)          # Test export with input_ids         exported_program_ids = module.export(input_ids=self.input_ids, cache_p...

[View in documentation](test_executorch.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ...seed(0)         self.model = AutoModelForCausalLM.from_pretrained("hf-internal-testing/tiny-random-LlamaForCausalLM...

[View in documentation](test_executorch.py_docs.md)

### `full_attention`

Occurrences: 1

Context: ...liding_window = 16         config.layer_types = ["full_attention"] * config.num_hidden_layers          generation_...

[View in documentation](test_executorch.py_docs.md)

### `generation_config`

Occurrences: 7

Context: ...ith static cache for the model         self.model.generation_config = GenerationConfig(             use_cache=True,  ...

[View in documentation](test_executorch.py_docs.md)

### `hidden_size`

Occurrences: 1

Context: ...puts_embeds = torch.randn(1, 3, self.model.config.hidden_size)         self.cache_position = torch.arange(3, dt...

[View in documentation](test_executorch.py_docs.md)

### `input_ids`

Occurrences: 21

Context: ...n": 32, "device": "cpu"},         )          self.input_ids = torch.tensor([[1, 2, 3]], dtype=torch.long)    ...

[View in documentation](test_executorch.py_docs.md)

### `inputs_embeds`

Occurrences: 21

Context: ...ensor([[1, 2, 3]], dtype=torch.long)         self.inputs_embeds = torch.randn(1, 3, self.model.config.hidden_size...

[View in documentation](test_executorch.py_docs.md)

### `is_torch_greater_or_equal_than_2_3`

Occurrences: 2

Context: ...icCache, ) from transformers.pytorch_utils import is_torch_greater_or_equal_than_2_3 from transformers.testing_utils import require_to...

[View in documentation](test_executorch.py_docs.md)

### `layer_types`

Occurrences: 1

Context: ...        config.sliding_window = 16         config.layer_types = ["full_attention"] * config.num_hidden_layers  ...

[View in documentation](test_executorch.py_docs.md)

### `max_cache_len`

Occurrences: 3

Context: ...tic",             cache_config={"batch_size": 1, "max_cache_len": 32, "device": "cpu"},         )          self.i...

[View in documentation](test_executorch.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ... config.layer_types = ["full_attention"] * config.num_hidden_layers          generation_config = GenerationConfig(   ...

[View in documentation](test_executorch.py_docs.md)

### `pytorch_utils`

Occurrences: 1

Context: ...ortableModuleWithStaticCache, ) from transformers.pytorch_utils import is_torch_greater_or_equal_than_2_3 from tr...

[View in documentation](test_executorch.py_docs.md)

### `require_torch`

Occurrences: 2

Context: ...l_than_2_3 from transformers.testing_utils import require_torch   @require_torch class ExecutorchTest(unittest.Te...

[View in documentation](test_executorch.py_docs.md)

### `setUp`

Occurrences: 1

Context: ... class ExecutorchTest(unittest.TestCase):     def setUp(self):         if not is_torch_greater_or_equal_t...

[View in documentation](test_executorch.py_docs.md)

### `set_seed`

Occurrences: 2

Context: ...h  from transformers import AutoModelForCausalLM, set_seed from transformers.generation.configuration_utils ...

[View in documentation](test_executorch.py_docs.md)

### `sliding_window`

Occurrences: 1

Context: ...        config = self.model.config         config.sliding_window = 16         config.layer_types = ["full_attentio...

[View in documentation](test_executorch.py_docs.md)

### `test_decoder_only_lm_export`

Occurrences: 1

Context: ...ValueError):             module.export()      def test_decoder_only_lm_export(self):         """Test TorchExportableModuleForDe...

[View in documentation](test_executorch.py_docs.md)

### `test_decoder_only_lm_export_validation`

Occurrences: 1

Context: ...ped_output_embeds, atol=1e-4, rtol=1e-4)      def test_decoder_only_lm_export_validation(self):         """Test TorchExportableModuleForDe...

[View in documentation](test_executorch.py_docs.md)

### `test_hybrid_cache_module_forward`

Occurrences: 1

Context: ...ped_output_embeds, atol=1e-4, rtol=1e-4)      def test_hybrid_cache_module_forward(self):         """Test TorchExportableModuleWithH...

[View in documentation](test_executorch.py_docs.md)

### `test_static_cache_module_forward`

Occurrences: 1

Context: ...tion = torch.arange(3, dtype=torch.long)      def test_static_cache_module_forward(self):         """Test TorchExportableModuleWithS...

[View in documentation](test_executorch.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...torch_greater_or_equal_than_2_3 from transformers.testing_utils import require_torch   @require_torch class Execu...

[View in documentation](test_executorch.py_docs.md)

### `torch`

Occurrences: 13

Context: ...tions under the License.  import unittest  import torch  from transformers import AutoModelForCausalLM, s...

[View in documentation](test_executorch.py_docs.md)

### `transformers`

Occurrences: 5

Context: ...the License.  import unittest  import torch  from transformers import AutoModelForCausalLM, set_seed from transf...

[View in documentation](test_executorch.py_docs.md)

### `transformers.generation.configuration_utils`

Occurrences: 1

Context: ...ormers import AutoModelForCausalLM, set_seed from transformers.generation.configuration_utils import GenerationConfig from transformers.integra...

[View in documentation](test_executorch.py_docs.md)

### `transformers.integrations.executorch`

Occurrences: 1

Context: ....configuration_utils import GenerationConfig from transformers.integrations.executorch import (     TorchExportableModuleForDecoderOnlyL...

[View in documentation](test_executorch.py_docs.md)

### `transformers.pytorch_utils`

Occurrences: 1

Context: ...     TorchExportableModuleWithStaticCache, ) from transformers.pytorch_utils import is_torch_greater_or_equal_than_2_3 from tr...

[View in documentation](test_executorch.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...ls import is_torch_greater_or_equal_than_2_3 from transformers.testing_utils import require_torch   @require_torch class Execu...

[View in documentation](test_executorch.py_docs.md)

### `unittest`

Occurrences: 2

Context: ...ions and # limitations under the License.  import unittest  import torch  from transformers import AutoModel...

[View in documentation](test_executorch.py_docs.md)

### `use_cache`

Occurrences: 9

Context: ...generation_config = GenerationConfig(             use_cache=True,             cache_implementation="static", ...

[View in documentation](test_executorch.py_docs.md)

### `wrapped_output_embeds`

Occurrences: 4

Context: ...lf.inputs_embeds, use_cache=False).logits         wrapped_output_embeds = module.forward(inputs_embeds=self.inputs_embeds...

[View in documentation](test_executorch.py_docs.md)

### `wrapped_output_ids`

Occurrences: 4

Context: ...s=self.input_ids, use_cache=False).logits         wrapped_output_ids = module.forward(input_ids=self.input_ids, cache_...

[View in documentation](test_executorch.py_docs.md)

