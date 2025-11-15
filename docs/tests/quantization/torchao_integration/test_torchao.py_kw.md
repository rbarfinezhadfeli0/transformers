# Keywords: test_torchao.py

**File**: `tests/quantization/torchao_integration/test_torchao.py`
**Keywords extracted**: 143

---

## Keyword Index

### `AQMixin`

Occurrences: 2

Context: ... )     from torchao.quantization.autoquant import AQMixin      if version.parse(importlib.metadata.version(...

[View in documentation](test_torchao.py_docs.md)

### `AffineQuantizedTensor`

Occurrences: 18

Context: ... torchao     from torchao.dtypes import (         AffineQuantizedTensor,         TensorCoreTiledLayout,     )     from to...

[View in documentation](test_torchao.py_docs.md)

### `AutoModelForCausalLM`

Occurrences: 20

Context: ...ed import parameterized  from transformers import AutoModelForCausalLM, AutoTokenizer, TorchAoConfig from transformers.t...

[View in documentation](test_torchao.py_docs.md)

### `AutoTokenizer`

Occurrences: 18

Context: ...d  from transformers import AutoModelForCausalLM, AutoTokenizer, TorchAoConfig from transformers.testing_utils im...

[View in documentation](test_torchao.py_docs.md)

### `Float8WeightOnlyConfig`

Occurrences: 12

Context: ...antization import (         Float8Tensor,         Float8WeightOnlyConfig,         Int4WeightOnlyConfig,         Int8Dynami...

[View in documentation](test_torchao.py_docs.md)

### `FqnToConfig`

Occurrences: 6

Context: ....15.0"):         from torchao.quantization import FqnToConfig   def check_torchao_int4_wo_quantized(test_module...

[View in documentation](test_torchao.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_torchao.py_docs.md)

### `Int4CPULayout`

Occurrences: 4

Context: ...arse("0.8.0"):         from torchao.dtypes import Int4CPULayout     if version.parse(importlib.metadata.version("...

[View in documentation](test_torchao.py_docs.md)

### `Int4XPULayout`

Occurrences: 2

Context: ...rse("0.11.0"):         from torchao.dtypes import Int4XPULayout     if version.parse(importlib.metadata.version("...

[View in documentation](test_torchao.py_docs.md)

### `Int8DynamicActivationInt4WeightConfig`

Occurrences: 2

Context: ...tests")          from torchao.quantization import Int8DynamicActivationInt4WeightConfig          super().setUpClass()         cls.quant_s...

[View in documentation](test_torchao.py_docs.md)

### `IntxWeightOnlyConfig`

Occurrences: 2

Context: ...ightConfig,         Int8WeightOnlyConfig,         IntxWeightOnlyConfig,         MappingType,         ModuleFqnToConfig, ...

[View in documentation](test_torchao.py_docs.md)

### `MappingType`

Occurrences: 2

Context: ...OnlyConfig,         IntxWeightOnlyConfig,         MappingType,         ModuleFqnToConfig,         PerAxis,     ...

[View in documentation](test_torchao.py_docs.md)

### `ModuleFqnToConfig`

Occurrences: 6

Context: ...ntxWeightOnlyConfig,         MappingType,         ModuleFqnToConfig,         PerAxis,     )     from torchao.quantiza...

[View in documentation](test_torchao.py_docs.md)

### `PerAxis`

Occurrences: 2

Context: ...  MappingType,         ModuleFqnToConfig,         PerAxis,     )     from torchao.quantization.autoquant im...

[View in documentation](test_torchao.py_docs.md)

### `SkipTest`

Occurrences: 2

Context: ... "cuda" and major < 9:             raise unittest.SkipTest("CUDA compute capability 9.0 or higher required f...

[View in documentation](test_torchao.py_docs.md)

### `TemporaryDirectory`

Occurrences: 1

Context: ...ightOnlyConfig) else "auto"         with tempfile.TemporaryDirectory() as tmpdirname:             self.quantized_model...

[View in documentation](test_torchao.py_docs.md)

### `TensorCoreTiledLayout`

Occurrences: 4

Context: ...s import (         AffineQuantizedTensor,         TensorCoreTiledLayout,     )     from torchao.quantization import (    ...

[View in documentation](test_torchao.py_docs.md)

### `TestCase`

Occurrences: 3

Context: ...r_equal("0.8.0") class TorchAoConfigTest(unittest.TestCase):     def test_to_dict(self):         """        ...

[View in documentation](test_torchao.py_docs.md)

### `TinyLlama`

Occurrences: 4

Context: ...inner?"     max_new_tokens = 10     model_name = "TinyLlama/TinyLlama-1.1B-Chat-v1.0"     device = "cpu"     ...

[View in documentation](test_torchao.py_docs.md)

### `TorchAoAcceleratorTest`

Occurrences: 1

Context: ...ntizedTensor))   @require_torch_accelerator class TorchAoAcceleratorTest(TorchAoTest):     device = torch_device     quant...

[View in documentation](test_torchao.py_docs.md)

### `TorchAoConfig`

Occurrences: 26

Context: ...rmers import AutoModelForCausalLM, AutoTokenizer, TorchAoConfig from transformers.testing_utils import (     Expe...

[View in documentation](test_torchao.py_docs.md)

### `TorchAoConfigTest`

Occurrences: 1

Context: ...e_torchao_version_greater_or_equal("0.8.0") class TorchAoConfigTest(unittest.TestCase):     def test_to_dict(self):  ...

[View in documentation](test_torchao.py_docs.md)

### `TorchAoSafeSerializationTest`

Occurrences: 1

Context: ..._torchao_version_greater_or_equal("0.14.0") class TorchAoSafeSerializationTest(TorchAoSerializationTest):     # called only once...

[View in documentation](test_torchao.py_docs.md)

### `TorchAoSerializationA8W4Test`

Occurrences: 1

Context: ..._torchao_version_greater_or_equal("0.10.0") class TorchAoSerializationA8W4Test(TorchAoSerializationTest):     device = f"{torch_...

[View in documentation](test_torchao.py_docs.md)

### `TorchAoSerializationAcceleratorTest`

Occurrences: 1

Context: ...@require_torch_accelerator @require_torchao class TorchAoSerializationAcceleratorTest(TorchAoSerializationTest):     device = f"{torch_...

[View in documentation](test_torchao.py_docs.md)

### `TorchAoSerializationFP8AcceleratorTest`

Occurrences: 1

Context: ..._torchao_version_greater_or_equal("0.10.0") class TorchAoSerializationFP8AcceleratorTest(TorchAoSerializationTest):     device = f"{torch_...

[View in documentation](test_torchao.py_docs.md)

### `TorchAoSerializationTest`

Occurrences: 9

Context: ..._torchao_version_greater_or_equal("0.11.0") class TorchAoSerializationTest(unittest.TestCase):     input_text = "What are we...

[View in documentation](test_torchao.py_docs.md)

### `TorchAoSerializationW8A8AcceleratorTest`

Occurrences: 1

Context: ..._expectation()   @require_torch_accelerator class TorchAoSerializationW8A8AcceleratorTest(TorchAoSerializationTest):     device = f"{torch_...

[View in documentation](test_torchao.py_docs.md)

### `TorchAoSerializationW8A8CPUTest`

Occurrences: 1

Context: ...expected_output, safe_serialization=True)   class TorchAoSerializationW8A8CPUTest(TorchAoSerializationTest):     # called only once...

[View in documentation](test_torchao.py_docs.md)

### `TorchAoSerializationW8AcceleratorTest`

Occurrences: 1

Context: ...ca: (smiling)"   @require_torch_accelerator class TorchAoSerializationW8AcceleratorTest(TorchAoSerializationTest):     device = f"{torch_...

[View in documentation](test_torchao.py_docs.md)

### `TorchAoSerializationW8CPUTest`

Occurrences: 1

Context: ...utput(torch_device, self.EXPECTED_OUTPUT)   class TorchAoSerializationW8CPUTest(TorchAoSerializationTest):     # called only once...

[View in documentation](test_torchao.py_docs.md)

### `TorchAoTest`

Occurrences: 2

Context: ...e_torchao_version_greater_or_equal("0.8.0") class TorchAoTest(unittest.TestCase):     input_text = "What are we...

[View in documentation](test_torchao.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...weight_only")         with self.assertRaisesRegex(ValueError, "Unsupported string quantization type"):        ...

[View in documentation](test_torchao.py_docs.md)

### `backend_empty_cache`

Occurrences: 4

Context: ...mers.testing_utils import (     Expectations,     backend_empty_cache,     get_device_properties,     require_torch_acc...

[View in documentation](test_torchao.py_docs.md)

### `batch_size`

Occurrences: 3

Context: ...AQMixin))   def check_forward(test_module, model, batch_size=1, context_size=1024):     # Test forward pass   ...

[View in documentation](test_torchao.py_docs.md)

### `cache_implementation`

Occurrences: 2

Context: ... **input_ids, max_new_tokens=self.max_new_tokens, cache_implementation="static"         )         quantized_model.finali...

[View in documentation](test_torchao.py_docs.md)

### `check_autoquantized`

Occurrences: 2

Context: ...stance(weight.tensor_impl._layout, layout))   def check_autoquantized(test_module, qlayer):     weight = qlayer.weight ...

[View in documentation](test_torchao.py_docs.md)

### `check_forward`

Occurrences: 1

Context: ...ule.assertTrue(isinstance(weight, AQMixin))   def check_forward(test_module, model, batch_size=1, context_size=10...

[View in documentation](test_torchao.py_docs.md)

### `check_serialization_expected_output`

Occurrences: 5

Context: ...cial_tokens=True), self.EXPECTED_OUTPUT)      def check_serialization_expected_output(self, device, expected_output, safe_serialization...

[View in documentation](test_torchao.py_docs.md)

### `check_torchao_int4_wo_quantized`

Occurrences: 3

Context: ...rom torchao.quantization import FqnToConfig   def check_torchao_int4_wo_quantized(test_module, qlayer):     weight = qlayer.weight ...

[View in documentation](test_torchao.py_docs.md)

### `context_size`

Occurrences: 3

Context: ...f check_forward(test_module, model, batch_size=1, context_size=1024):     # Test forward pass     with torch.no_...

[View in documentation](test_torchao.py_docs.md)

### `device_map`

Occurrences: 19

Context: ...me,             dtype=torch.bfloat16,             device_map=self.device,             quantization_config=quan...

[View in documentation](test_torchao.py_docs.md)

### `device_map_offload`

Occurrences: 2

Context: ...operly with cpu/disk offload         """          device_map_offload = {             "model.embed_tokens": 0,         ...

[View in documentation](test_torchao.py_docs.md)

### `device_type`

Occurrences: 4

Context: ...    @classmethod     def setUpClass(cls):         device_type, major, minor = get_device_properties()         i...

[View in documentation](test_torchao.py_docs.md)

### `embed_tokens`

Occurrences: 3

Context: ...qnToConfig(             {"_default": None, "model.embed_tokens": embedding_config, "lm_head": embedding_config} ...

[View in documentation](test_torchao.py_docs.md)

### `embedding_config`

Occurrences: 3

Context: ...    mapping_type = MappingType.ASYMMETRIC         embedding_config = IntxWeightOnlyConfig(             weight_dtype=...

[View in documentation](test_torchao.py_docs.md)

### `expected_output`

Occurrences: 4

Context: ...check_serialization_expected_output(self, device, expected_output, safe_serialization=False):         """         T...

[View in documentation](test_torchao.py_docs.md)

### `feed_forward`

Occurrences: 3

Context: ...: linear2_config,                 "model.layers.0.feed_forward.experts.gate_up_proj": None,                 "_de...

[View in documentation](test_torchao.py_docs.md)

### `finalize_autoquant`

Occurrences: 1

Context: ...tation="static"         )         quantized_model.finalize_autoquant()          check_autoquantized(self, quantized_mo...

[View in documentation](test_torchao.py_docs.md)

### `from_pretrained`

Occurrences: 36

Context: ...t4         quantized_model = AutoModelForCausalLM.from_pretrained(             self.model_name,             dtype=t...

[View in documentation](test_torchao.py_docs.md)

### `gate_up_proj`

Occurrences: 4

Context: ...FqnToConfig(             {                 r"re:.*gate_up_proj": linear2_config,                 "model.layers.0...

[View in documentation](test_torchao.py_docs.md)

### `generated_text`

Occurrences: 2

Context: ..._ids, max_new_tokens=self.max_new_tokens)         generated_text = tokenizer.decode(output[0], skip_special_tokens...

[View in documentation](test_torchao.py_docs.md)

### `get_device_properties`

Occurrences: 3

Context: ... (     Expectations,     backend_empty_cache,     get_device_properties,     require_torch_accelerator,     require_torch...

[View in documentation](test_torchao.py_docs.md)

### `get_expectation`

Occurrences: 3

Context: ...on         cls.EXPECTED_OUTPUT = EXPECTED_OUTPUTS.get_expectation()      def test_int4wo_offload(self):         """...

[View in documentation](test_torchao.py_docs.md)

### `group_size`

Occurrences: 8

Context: ...        """         config = Int4WeightOnlyConfig(group_size=8, layout=TensorCoreTiledLayout())         quanti...

[View in documentation](test_torchao.py_docs.md)

### `hf_device_map`

Occurrences: 1

Context: ...ame)          self.assertTrue(set(quantized_model.hf_device_map.values()) == {0, 1})          input_ids = tokeniz...

[View in documentation](test_torchao.py_docs.md)

### `importlib.metadata`

Occurrences: 6

Context: ... limitations under the License.  import gc import importlib.metadata import tempfile import unittest  from packaging i...

[View in documentation](test_torchao.py_docs.md)

### `include_input_output_embeddings`

Occurrences: 2

Context: ...: embedding_config}         )         # need set `include_input_output_embeddings` to True         quant_config = TorchAoConfig(qua...

[View in documentation](test_torchao.py_docs.md)

### `inner_k_tiles`

Occurrences: 1

Context: ...ization_config.to_dict()         self.assertTrue("inner_k_tiles" in d["quant_type"]["default"]["_data"]["layout"]...

[View in documentation](test_torchao.py_docs.md)

### `input_ids`

Occurrences: 35

Context: ..._model.model.layers[0].self_attn.v_proj)          input_ids = tokenizer(self.input_text, return_tensors="pt")...

[View in documentation](test_torchao.py_docs.md)

### `input_text`

Occurrences: 19

Context: ...0.8.0") class TorchAoTest(unittest.TestCase):     input_text = "What are we having for dinner?"     max_new_to...

[View in documentation](test_torchao.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...   torch_device, ) from transformers.utils import is_torch_available, is_torchao_available   if is_torch_available(): ...

[View in documentation](test_torchao.py_docs.md)

### `is_torchao_available`

Occurrences: 5

Context: ...rom transformers.utils import is_torch_available, is_torchao_available   if is_torch_available():     import torch  if i...

[View in documentation](test_torchao.py_docs.md)

### `k_proj`

Occurrences: 4

Context: ...nstance(quantized_model.model.layers[1].self_attn.k_proj.weight, AffineQuantizedTensor))         tokenizer...

[View in documentation](test_torchao.py_docs.md)

### `linear_config`

Occurrences: 4

Context: ...   def test_per_module_config_skip(self):         linear_config = Int8WeightOnlyConfig()         config = ModuleF...

[View in documentation](test_torchao.py_docs.md)

### `lm_head`

Occurrences: 3

Context: ...": None, "model.embed_tokens": embedding_config, "lm_head": embedding_config}         )         # need set ...

[View in documentation](test_torchao.py_docs.md)

### `loaded_quantized_model`

Occurrences: 2

Context: ...afe_serialization=safe_serialization)             loaded_quantized_model = AutoModelForCausalLM.from_pretrained(tmpdirname...

[View in documentation](test_torchao.py_docs.md)

### `mapping_type`

Occurrences: 3

Context: ...rch.int8         granularity = PerAxis(0)         mapping_type = MappingType.ASYMMETRIC         embedding_config...

[View in documentation](test_torchao.py_docs.md)

### `max_new_tokens`

Occurrences: 38

Context: ...input_text = "What are we having for dinner?"     max_new_tokens = 10     model_name = "TinyLlama/TinyLlama-1.1B-C...

[View in documentation](test_torchao.py_docs.md)

### `model_name`

Occurrences: 36

Context: ...e having for dinner?"     max_new_tokens = 10     model_name = "TinyLlama/TinyLlama-1.1B-Chat-v1.0"     device...

[View in documentation](test_torchao.py_docs.md)

### `modules_to_not_convert`

Occurrences: 1

Context: ...      quantization_config = TorchAoConfig(config, modules_to_not_convert=["conv"])         repr(quantization_config)      ...

[View in documentation](test_torchao.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...ize=1024):     # Test forward pass     with torch.no_grad():         out = model(torch.zeros([batch_size, c...

[View in documentation](test_torchao.py_docs.md)

### `packaging`

Occurrences: 1

Context: ...ib.metadata import tempfile import unittest  from packaging import version from parameterized import paramete...

[View in documentation](test_torchao.py_docs.md)

### `parameterized`

Occurrences: 3

Context: ...port unittest  from packaging import version from parameterized import parameterized  from transformers import Au...

[View in documentation](test_torchao.py_docs.md)

### `q_pro`

Occurrences: 2

Context: ...                r"re:model\.layers\.+\.self_attn\.q_pro": linear1_config,                 "model.layers.3...

[View in documentation](test_torchao.py_docs.md)

### `q_proj`

Occurrences: 32

Context: ...efault": linear_config, "model.layers.0.self_attn.q_proj": None})         quant_config = TorchAoConfig(qua...

[View in documentation](test_torchao.py_docs.md)

### `quant_config`

Occurrences: 36

Context: ...ghtOnlyConfig(**self.quant_scheme_kwargs)         quant_config = TorchAoConfig(config)          # Note: we quant...

[View in documentation](test_torchao.py_docs.md)

### `quant_max`

Occurrences: 1

Context: ....quant_min, 0)     test_module.assertEqual(weight.quant_max, 15)     test_module.assertTrue(isinstance(weight...

[View in documentation](test_torchao.py_docs.md)

### `quant_min`

Occurrences: 1

Context: ... qlayer.weight     test_module.assertEqual(weight.quant_min, 0)     test_module.assertEqual(weight.quant_max,...

[View in documentation](test_torchao.py_docs.md)

### `quant_scheme`

Occurrences: 12

Context: ...    else {"group_size": 32}         )         cls.quant_scheme = Int4WeightOnlyConfig(**cls.quant_scheme_kwargs)...

[View in documentation](test_torchao.py_docs.md)

### `quant_scheme_kwargs`

Occurrences: 15

Context: .../TinyLlama-1.1B-Chat-v1.0"     device = "cpu"     quant_scheme_kwargs = (         {"group_size": 32, "layout": Int4CPUL...

[View in documentation](test_torchao.py_docs.md)

### `quant_type`

Occurrences: 11

Context: ...t()         self.assertTrue("inner_k_tiles" in d["quant_type"]["default"]["_data"]["layout"]["_data"])        ...

[View in documentation](test_torchao.py_docs.md)

### `quantization_config`

Occurrences: 26

Context: ...config format is properly set         """         quantization_config = TorchAoConfig("int4_weight_only")         torch...

[View in documentation](test_torchao.py_docs.md)

### `quantized_model`

Occurrences: 65

Context: ...ize the bfloat16 model on the fly to int4         quantized_model = AutoModelForCausalLM.from_pretrained(          ...

[View in documentation](test_torchao.py_docs.md)

### `require_torch_accelerator`

Occurrences: 9

Context: ...ckend_empty_cache,     get_device_properties,     require_torch_accelerator,     require_torch_multi_accelerator,     require...

[View in documentation](test_torchao.py_docs.md)

### `require_torch_multi_accelerator`

Occurrences: 2

Context: ...ce_properties,     require_torch_accelerator,     require_torch_multi_accelerator,     require_torchao,     require_torchao_version...

[View in documentation](test_torchao.py_docs.md)

### `require_torchao`

Occurrences: 5

Context: ...lerator,     require_torch_multi_accelerator,     require_torchao,     require_torchao_version_greater_or_equal,   ...

[View in documentation](test_torchao.py_docs.md)

### `require_torchao_version_greater_or_equal`

Occurrences: 17

Context: ...torch_multi_accelerator,     require_torchao,     require_torchao_version_greater_or_equal,     torch_device, ) from transformers.utils impo...

[View in documentation](test_torchao.py_docs.md)

### `return_tensors`

Occurrences: 17

Context: ...)          input_ids = tokenizer(self.input_text, return_tensors="pt").to(self.device)          output = quantized...

[View in documentation](test_torchao.py_docs.md)

### `rotary_emb`

Occurrences: 1

Context: ...,             "model.norm": 0,             "model.rotary_emb": 0,             "lm_head": 0,         }         ...

[View in documentation](test_torchao.py_docs.md)

### `safe_serialization`

Occurrences: 4

Context: ...on_expected_output(self, device, expected_output, safe_serialization=False):         """         Test if we can serial...

[View in documentation](test_torchao.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ...) as tmpdirname:             self.quantized_model.save_pretrained(tmpdirname, safe_serialization=safe_serialization...

[View in documentation](test_torchao.py_docs.md)

### `self_attn`

Occurrences: 40

Context: ...o_quantized(self, quantized_model.model.layers[0].self_attn.v_proj)          input_ids = tokenizer(self.input...

[View in documentation](test_torchao.py_docs.md)

### `setUp`

Occurrences: 1

Context: ...?\n- 1. What is the temperature outside"      def setUp(self):         self.quant_config = TorchAoConfig(...

[View in documentation](test_torchao.py_docs.md)

### `setUpClass`

Occurrences: 19

Context: ...r all test in this class     @classmethod     def setUpClass(cls):         cls.EXPECTED_OUTPUT = "What are we ...

[View in documentation](test_torchao.py_docs.md)

### `skip_on_empty`

Occurrences: 1

Context: ... []     )      @parameterized.expand(test_params, skip_on_empty=True)     def test_serialization_expected_output(...

[View in documentation](test_torchao.py_docs.md)

### `skip_special_tokens`

Occurrences: 17

Context: ...     self.assertEqual(tokenizer.decode(output[0], skip_special_tokens=True), self.EXPECTED_OUTPUT)      def test_int4wo...

[View in documentation](test_torchao.py_docs.md)

### `tearDown`

Occurrences: 3

Context: ...?\n- 1. What is the temperature outside"      def tearDown(self):         gc.collect()         backend_empty...

[View in documentation](test_torchao.py_docs.md)

### `tempfile`

Occurrences: 2

Context: ...ense.  import gc import importlib.metadata import tempfile import unittest  from packaging import version fr...

[View in documentation](test_torchao.py_docs.md)

### `tensor_impl`

Occurrences: 1

Context: ...yout     test_module.assertTrue(isinstance(weight.tensor_impl._layout, layout))   def check_autoquantized(test_...

[View in documentation](test_torchao.py_docs.md)

### `test_autoquant`

Occurrences: 1

Context: ...cial_tokens=True), self.EXPECTED_OUTPUT)      def test_autoquant(self):         """         Simple LLM model testi...

[View in documentation](test_torchao.py_docs.md)

### `test_fqn_to_config_exact_over_regex_precedence`

Occurrences: 1

Context: ...orchao_version_greater_or_equal("0.15.0")     def test_fqn_to_config_exact_over_regex_precedence(self):         linear1_config = Int8WeightOnlyCon...

[View in documentation](test_torchao.py_docs.md)

### `test_fqn_to_config_non_weight_param`

Occurrences: 1

Context: ...orchao_version_greater_or_equal("0.15.0")     def test_fqn_to_config_non_weight_param(self):         linear1_config = Int8WeightOnlyCon...

[View in documentation](test_torchao.py_docs.md)

### `test_fqn_to_config_param_over_module_precedence`

Occurrences: 1

Context: ...orchao_version_greater_or_equal("0.15.0")     def test_fqn_to_config_param_over_module_precedence(self):         linear1_config = Int8WeightOnlyCon...

[View in documentation](test_torchao.py_docs.md)

### `test_fqn_to_config_param_over_module_regex_precedence`

Occurrences: 1

Context: ...orchao_version_greater_or_equal("0.15.0")     def test_fqn_to_config_param_over_module_regex_precedence(self):         linear1_config = Int8WeightOnlyCon...

[View in documentation](test_torchao.py_docs.md)

### `test_fqn_to_config_regex_precedence`

Occurrences: 1

Context: ...orchao_version_greater_or_equal("0.15.0")     def test_fqn_to_config_regex_precedence(self):         linear1_config = Int8WeightOnlyCon...

[View in documentation](test_torchao.py_docs.md)

### `test_include_input_output_embeddings`

Occurrences: 1

Context: ...orchao_version_greater_or_equal("0.11.0")     def test_include_input_output_embeddings(self):         weight_dtype = torch.int8         ...

[View in documentation](test_torchao.py_docs.md)

### `test_int4wo_offload`

Occurrences: 1

Context: ...PUT = EXPECTED_OUTPUTS.get_expectation()      def test_int4wo_offload(self):         """         Simple test that check...

[View in documentation](test_torchao.py_docs.md)

### `test_int4wo_quant`

Occurrences: 1

Context: ...cache(torch_device)         gc.collect()      def test_int4wo_quant(self):         """         Simple LLM model testi...

[View in documentation](test_torchao.py_docs.md)

### `test_int4wo_quant_bfloat16_conversion`

Occurrences: 1

Context: ...cial_tokens=True), self.EXPECTED_OUTPUT)      def test_int4wo_quant_bfloat16_conversion(self):         """         Testing the dtype of m...

[View in documentation](test_torchao.py_docs.md)

### `test_int4wo_quant_multi_accelerator`

Occurrences: 1

Context: ...UT)      @require_torch_multi_accelerator     def test_int4wo_quant_multi_accelerator(self):         """         Simple test that check...

[View in documentation](test_torchao.py_docs.md)

### `test_int8_dynamic_activation_int8_weight_quant`

Occurrences: 1

Context: ...cial_tokens=True), self.EXPECTED_OUTPUT)      def test_int8_dynamic_activation_int8_weight_quant(self):         """         Simple LLM model testi...

[View in documentation](test_torchao.py_docs.md)

### `test_json_serializable`

Occurrences: 1

Context: ...onv"])         repr(quantization_config)      def test_json_serializable(self):         """         Check that the config ...

[View in documentation](test_torchao.py_docs.md)

### `test_module`

Occurrences: 10

Context: ...FqnToConfig   def check_torchao_int4_wo_quantized(test_module, qlayer):     weight = qlayer.weight     test_mod...

[View in documentation](test_torchao.py_docs.md)

### `test_module_fqn_to_config_regex_basic`

Occurrences: 1

Context: ...orchao_version_greater_or_equal("0.13.0")     def test_module_fqn_to_config_regex_basic(self):         linear_config = Int8WeightOnlyConf...

[View in documentation](test_torchao.py_docs.md)

### `test_module_fqn_to_config_regex_fullmatch`

Occurrences: 1

Context: ...orchao_version_greater_or_equal("0.13.0")     def test_module_fqn_to_config_regex_fullmatch(self):         """Testing that we will only match...

[View in documentation](test_torchao.py_docs.md)

### `test_module_fqn_to_config_regex_precedence`

Occurrences: 1

Context: ...orchao_version_greater_or_equal("0.13.0")     def test_module_fqn_to_config_regex_precedence(self):         linear1_config = Int8WeightOnlyCon...

[View in documentation](test_torchao.py_docs.md)

### `test_original_model_expected_output`

Occurrences: 1

Context: ...cache(torch_device)         gc.collect()      def test_original_model_expected_output(self):         input_ids = self.tokenizer(self.in...

[View in documentation](test_torchao.py_docs.md)

### `test_params`

Occurrences: 2

Context: ...el self.quantized_model         gc.collect()      test_params = (         [             (                 torch...

[View in documentation](test_torchao.py_docs.md)

### `test_per_module_config_skip`

Occurrences: 1

Context: ...orchao_version_greater_or_equal("0.11.0")     def test_per_module_config_skip(self):         linear_config = Int8WeightOnlyConf...

[View in documentation](test_torchao.py_docs.md)

### `test_post_init_check`

Occurrences: 1

Context: ..._config, key), torchao_orig_config[key])      def test_post_init_check(self):         """         Test kwargs validation...

[View in documentation](test_torchao.py_docs.md)

### `test_repr`

Occurrences: 1

Context: ...nfig("int4_weight_only", group_size1=32)      def test_repr(self):         """         Check that there is no...

[View in documentation](test_torchao.py_docs.md)

### `test_serialization_expected_output`

Occurrences: 2

Context: ...p_special_tokens=True), expected_output)      def test_serialization_expected_output(self):         self.check_serialization_expected_...

[View in documentation](test_torchao.py_docs.md)

### `test_serialization_expected_output_on_accelerator`

Occurrences: 2

Context: ...smiling)"      @require_torch_accelerator     def test_serialization_expected_output_on_accelerator(self):         """         Test if we can seriali...

[View in documentation](test_torchao.py_docs.md)

### `test_to_dict`

Occurrences: 1

Context: ...ass TorchAoConfigTest(unittest.TestCase):     def test_to_dict(self):         """         Makes sure the config ...

[View in documentation](test_torchao.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...M, AutoTokenizer, TorchAoConfig from transformers.testing_utils import (     Expectations,     backend_empty_cach...

[View in documentation](test_torchao.py_docs.md)

### `to_dict`

Occurrences: 2

Context: ...        torchao_orig_config = quantization_config.to_dict()          for key in torchao_orig_config:       ...

[View in documentation](test_torchao.py_docs.md)

### `to_json_string`

Occurrences: 1

Context: ...]["layout"]["_data"])         quantization_config.to_json_string(use_diff=False)   @require_torchao @require_torch...

[View in documentation](test_torchao.py_docs.md)

### `torch`

Occurrences: 13

Context: ...o_available   if is_torch_available():     import torch  if is_torchao_available():     import torchao   ...

[View in documentation](test_torchao.py_docs.md)

### `torch_device`

Occurrences: 12

Context: ...    require_torchao_version_greater_or_equal,     torch_device, ) from transformers.utils import is_torch_availa...

[View in documentation](test_torchao.py_docs.md)

### `torchao`

Occurrences: 19

Context: ...port torch  if is_torchao_available():     import torchao      # renamed in torchao 0.7.0, please install t...

[View in documentation](test_torchao.py_docs.md)

### `torchao.dtypes`

Occurrences: 3

Context: ...0.7.0, please install the latest torchao     from torchao.dtypes import (         AffineQuantizedTensor,         T...

[View in documentation](test_torchao.py_docs.md)

### `torchao.quantization`

Occurrences: 8

Context: ...or,         TensorCoreTiledLayout,     )     from torchao.quantization import (         Float8Tensor,         Float8Weig...

[View in documentation](test_torchao.py_docs.md)

### `torchao.quantization.autoquant`

Occurrences: 1

Context: ...oduleFqnToConfig,         PerAxis,     )     from torchao.quantization.autoquant import AQMixin      if version.parse(importlib.me...

[View in documentation](test_torchao.py_docs.md)

### `torchao_orig_config`

Occurrences: 3

Context: ...onfig = TorchAoConfig("int4_weight_only")         torchao_orig_config = quantization_config.to_dict()          for key ...

[View in documentation](test_torchao.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...ion from parameterized import parameterized  from transformers import AutoModelForCausalLM, AutoTokenizer, Torch...

[View in documentation](test_torchao.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...delForCausalLM, AutoTokenizer, TorchAoConfig from transformers.testing_utils import (     Expectations,     backend_empty_cach...

[View in documentation](test_torchao.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...ersion_greater_or_equal,     torch_device, ) from transformers.utils import is_torch_available, is_torchao_available  ...

[View in documentation](test_torchao.py_docs.md)

### `unittest`

Occurrences: 7

Context: ... import importlib.metadata import tempfile import unittest  from packaging import version from parameterized...

[View in documentation](test_torchao.py_docs.md)

### `use_diff`

Occurrences: 1

Context: ...ata"])         quantization_config.to_json_string(use_diff=False)   @require_torchao @require_torchao_versio...

[View in documentation](test_torchao.py_docs.md)

### `v_proj`

Occurrences: 3

Context: ...d(self, quantized_model.model.layers[0].self_attn.v_proj)          input_ids = tokenizer(self.input_text, ...

[View in documentation](test_torchao.py_docs.md)

### `version`

Occurrences: 21

Context: ...t tempfile import unittest  from packaging import version from parameterized import parameterized  from tra...

[View in documentation](test_torchao.py_docs.md)

### `weight_dtype`

Occurrences: 3

Context: ...st_include_input_output_embeddings(self):         weight_dtype = torch.int8         granularity = PerAxis(0)    ...

[View in documentation](test_torchao.py_docs.md)

