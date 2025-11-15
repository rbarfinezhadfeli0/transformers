# Keywords: test_mxfp4.py

**File**: `tests/quantization/mxfp4/test_mxfp4.py`
**Keywords extracted**: 132

---

## Keyword Index

### `AutoTokenizer`

Occurrences: 5

Context: ...ttest.mock import patch  from transformers import AutoTokenizer, GptOssForCausalLM, Mxfp4Config from transformers...

[View in documentation](test_mxfp4.py_docs.md)

### `ExitStack`

Occurrences: 2

Context: ...t tempfile import unittest from contextlib import ExitStack, contextmanager from unittest.mock import patch  ...

[View in documentation](test_mxfp4.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2025 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_mxfp4.py_docs.md)

### `ImportError`

Occurrences: 1

Context: ...tizer(config)              with self.assertRaises(ImportError):                 quantizer.validate_environment(...

[View in documentation](test_mxfp4.py_docs.md)

### `Mxfp4ConfigTest`

Occurrences: 1

Context: ...able", return_value=False))         yield   class Mxfp4ConfigTest(unittest.TestCase):     def test_basic_config_cre...

[View in documentation](test_mxfp4.py_docs.md)

### `Mxfp4HfQuantizer`

Occurrences: 32

Context: ...QuantizerTest(unittest.TestCase):     """Test the Mxfp4HfQuantizer class"""      def setUp(self):         gc.collect...

[View in documentation](test_mxfp4.py_docs.md)

### `Mxfp4IntegrationTest`

Occurrences: 1

Context: ... self.assertFalse(quantizer.is_trainable)   class Mxfp4IntegrationTest(unittest.TestCase):     """Test mxfp4 integration...

[View in documentation](test_mxfp4.py_docs.md)

### `Mxfp4ModelTest`

Occurrences: 1

Context: ...REQUIRE_TRITON_MXFP4 @require_kernels @slow class Mxfp4ModelTest(unittest.TestCase):     """Test mxfp4 with actual...

[View in documentation](test_mxfp4.py_docs.md)

### `Mxfp4QuantizerTest`

Occurrences: 1

Context: ...       self.assertTrue(config.dequantize)   class Mxfp4QuantizerTest(unittest.TestCase):     """Test the Mxfp4HfQuanti...

[View in documentation](test_mxfp4.py_docs.md)

### `RuntimeError`

Occurrences: 2

Context: ...tized = False              with self.assertRaises(RuntimeError):                 quantizer.validate_environment(...

[View in documentation](test_mxfp4.py_docs.md)

### `TemporaryDirectory`

Occurrences: 2

Context: ...pretrained(self.model_name)         with tempfile.TemporaryDirectory() as tmp:             # Save the model in mxfp4 f...

[View in documentation](test_mxfp4.py_docs.md)

### `TestCase`

Occurrences: 4

Context: ...))         yield   class Mxfp4ConfigTest(unittest.TestCase):     def test_basic_config_creation(self):      ...

[View in documentation](test_mxfp4.py_docs.md)

### `ValueError`

Occurrences: 4

Context: ...tized = False              with self.assertRaises(ValueError):                 quantizer.validate_environment(...

[View in documentation](test_mxfp4.py_docs.md)

### `_empty_accelerator_cache`

Occurrences: 6

Context: ... unittest.skip("test requires CUDA or XPU")   def _empty_accelerator_cache():     if torch.cuda.is_available():         torc...

[View in documentation](test_mxfp4.py_docs.md)

### `_patch_no_accelerator`

Occurrences: 3

Context: ...    torch.xpu.empty_cache()   @contextmanager def _patch_no_accelerator():     with ExitStack() as stack:         stack.e...

[View in documentation](test_mxfp4.py_docs.md)

### `check_inference_correctness_quantized`

Occurrences: 7

Context: ...ect()         _empty_accelerator_cache()      def check_inference_correctness_quantized(self, model, tokenizer):         # Check that inf...

[View in documentation](test_mxfp4.py_docs.md)

### `config_dict`

Occurrences: 7

Context: ...not_convert=["lm_head"], dequantize=True)         config_dict = config.to_dict()         self.assertEqual(confi...

[View in documentation](test_mxfp4.py_docs.md)

### `contextlib`

Occurrences: 1

Context: ....  import gc import tempfile import unittest from contextlib import ExitStack, contextmanager from unittest.mo...

[View in documentation](test_mxfp4.py_docs.md)

### `convert_moe_packed_tensors`

Occurrences: 2

Context: ...      from transformers.integrations.mxfp4 import convert_moe_packed_tensors          # Create dummy packed tensors         bl...

[View in documentation](test_mxfp4.py_docs.md)

### `dequantized_mem`

Occurrences: 2

Context: ... = quantized_model.get_memory_footprint()         dequantized_mem = dequantized_model.get_memory_footprint()       ...

[View in documentation](test_mxfp4.py_docs.md)

### `dequantized_model`

Occurrences: 2

Context: ...             device_map="auto",         )         dequantized_model = GptOssForCausalLM.from_pretrained(             ...

[View in documentation](test_mxfp4.py_docs.md)

### `device_map`

Occurrences: 15

Context: ...ding OpenAI MoE model with mxfp4 quantization and device_map"""          model = GptOssForCausalLM.from_pretra...

[View in documentation](test_mxfp4.py_docs.md)

### `dict`

Occurrences: 2

Context: ...):         """Test configuration serialization to dict"""         config = Mxfp4Config(modules_to_not_co...

[View in documentation](test_mxfp4.py_docs.md)

### `do_sample`

Occurrences: 1

Context: ...               max_new_tokens=10,                 do_sample=False,                 pad_token_id=tokenizer.eos...

[View in documentation](test_mxfp4.py_docs.md)

### `down_proj`

Occurrences: 2

Context: ...up_proj",             "model.layers.0.mlp.experts.down_proj",             "model.embed_tokens.weight",       ...

[View in documentation](test_mxfp4.py_docs.md)

### `down_proj_blocks`

Occurrences: 1

Context: ..._scales",             "model.layers.0.mlp.experts.down_proj_blocks",             "model.layers.0.mlp.experts.down_pr...

[View in documentation](test_mxfp4.py_docs.md)

### `down_proj_scales`

Occurrences: 2

Context: ..._blocks",             "model.layers.0.mlp.experts.down_proj_scales",             "model.embed_tokens.weight",       ...

[View in documentation](test_mxfp4.py_docs.md)

### `embed_tokens`

Occurrences: 4

Context: ...yers.0.mlp.experts.down_proj",             "model.embed_tokens.weight",         ]          updated_keys = quanti...

[View in documentation](test_mxfp4.py_docs.md)

### `empty_cache`

Occurrences: 2

Context: ... if torch.cuda.is_available():         torch.cuda.empty_cache()     elif hasattr(torch, "xpu") and torch.xpu.is...

[View in documentation](test_mxfp4.py_docs.md)

### `encoded_input`

Occurrences: 2

Context: ...ck that inference pass works on the model         encoded_input = tokenizer(self.input_text, return_tensors="pt")...

[View in documentation](test_mxfp4.py_docs.md)

### `enter_context`

Occurrences: 2

Context: ...r():     with ExitStack() as stack:         stack.enter_context(patch("torch.cuda.is_available", return_value=Fal...

[View in documentation](test_mxfp4.py_docs.md)

### `eos_token`

Occurrences: 1

Context: ...None:             tokenizer.pad_token = tokenizer.eos_token          with torch.no_grad():             output...

[View in documentation](test_mxfp4.py_docs.md)

### `eos_token_id`

Occurrences: 1

Context: ...ple=False,                 pad_token_id=tokenizer.eos_token_id,                 use_cache=False,             )  ...

[View in documentation](test_mxfp4.py_docs.md)

### `expected_keys`

Occurrences: 2

Context: ...    quantizer = Mxfp4HfQuantizer(config)          expected_keys = [             "model.layers.0.mlp.experts.gate_...

[View in documentation](test_mxfp4.py_docs.md)

### `expected_updated`

Occurrences: 2

Context: ...e_expected_keys(None, expected_keys, [])          expected_updated = [             "model.layers.0.mlp.experts.gate_...

[View in documentation](test_mxfp4.py_docs.md)

### `from_dict`

Occurrences: 1

Context: ... "dequantize": True}         config = Mxfp4Config.from_dict(config_dict)         self.assertEqual(config.modu...

[View in documentation](test_mxfp4.py_docs.md)

### `from_pretrained`

Occurrences: 14

Context: ... device_map"""          model = GptOssForCausalLM.from_pretrained(             self.model_name,             dtype=t...

[View in documentation](test_mxfp4.py_docs.md)

### `gate_up_proj`

Occurrences: 2

Context: ..._keys = [             "model.layers.0.mlp.experts.gate_up_proj",             "model.layers.0.mlp.experts.down_pr...

[View in documentation](test_mxfp4.py_docs.md)

### `gate_up_proj_blocks`

Occurrences: 3

Context: ...dated = [             "model.layers.0.mlp.experts.gate_up_proj_blocks",             "model.layers.0.mlp.experts.gate_up...

[View in documentation](test_mxfp4.py_docs.md)

### `gate_up_proj_scales`

Occurrences: 1

Context: ..._blocks",             "model.layers.0.mlp.experts.gate_up_proj_scales",             "model.layers.0.mlp.experts.down_pr...

[View in documentation](test_mxfp4.py_docs.md)

### `generated_text`

Occurrences: 2

Context: ...          use_cache=False,             )          generated_text = tokenizer.decode(output_sequences[0], skip_spec...

[View in documentation](test_mxfp4.py_docs.md)

### `get_device_capability`

Occurrences: 3

Context: ...pute capability"""         with patch("torch.cuda.get_device_capability", return_value=(7, 0)):             from transfor...

[View in documentation](test_mxfp4.py_docs.md)

### `get_loading_attributes`

Occurrences: 2

Context: ...est_get_loading_attributes(self):         """Test get_loading_attributes method"""         config = Mxfp4Config(dequantize...

[View in documentation](test_mxfp4.py_docs.md)

### `get_memory_footprint`

Occurrences: 2

Context: ...        )         quantized_mem = quantized_model.get_memory_footprint()         dequantized_mem = dequantized_model.get...

[View in documentation](test_mxfp4.py_docs.md)

### `get_param_name`

Occurrences: 4

Context: ..._up_proj_blocks"         updated_name = quantizer.get_param_name(param_name)         self.assertEqual(updated_name...

[View in documentation](test_mxfp4.py_docs.md)

### `input_text`

Occurrences: 2

Context: ...esting     model_name = "openai/gpt-oss-20b"      input_text = "Once upon a time"      # Expected outputs for ...

[View in documentation](test_mxfp4.py_docs.md)

### `is_available`

Occurrences: 8

Context: ...rch_available():     import torch   if torch.cuda.is_available():     REQUIRE_TRITON_MXFP4 = require_triton(min_...

[View in documentation](test_mxfp4.py_docs.md)

### `is_kernels_available`

Occurrences: 2

Context: ...   patch("transformers.quantizers.quantizer_mxfp4.is_kernels_available", return_value=False),         ):             fro...

[View in documentation](test_mxfp4.py_docs.md)

### `is_torch_available`

Occurrences: 3

Context: ...     slow, ) from transformers.utils import (     is_torch_available, )   if is_torch_available():     import torch   ...

[View in documentation](test_mxfp4.py_docs.md)

### `is_trainable`

Occurrences: 1

Context: ... not trainable         self.assertFalse(quantizer.is_trainable)   class Mxfp4IntegrationTest(unittest.TestCase):...

[View in documentation](test_mxfp4.py_docs.md)

### `is_triton_available`

Occurrences: 2

Context: ...   patch("transformers.quantizers.quantizer_mxfp4.is_triton_available", return_value=False),             patch("transfo...

[View in documentation](test_mxfp4.py_docs.md)

### `lm_head`

Occurrences: 7

Context: ..."         modules = ["model.layers.*.self_attn", "lm_head"]         config = Mxfp4Config(modules_to_not_con...

[View in documentation](test_mxfp4.py_docs.md)

### `loaded_model`

Occurrences: 10

Context: ...()             # test quantized model             loaded_model = GptOssForCausalLM.from_pretrained(             ...

[View in documentation](test_mxfp4.py_docs.md)

### `max_new_tokens`

Occurrences: 1

Context: ...                 **encoded_input,                 max_new_tokens=10,                 do_sample=False,             ...

[View in documentation](test_mxfp4.py_docs.md)

### `min_version`

Occurrences: 2

Context: ...able():     REQUIRE_TRITON_MXFP4 = require_triton(min_version="3.4.0") elif hasattr(torch, "xpu") and torch.xpu...

[View in documentation](test_mxfp4.py_docs.md)

### `model_name`

Occurrences: 9

Context: ... to real OpenAI MoE models for proper testing     model_name = "openai/gpt-oss-20b"      input_text = "Once up...

[View in documentation](test_mxfp4.py_docs.md)

### `modules_to_not_convert`

Occurrences: 7

Context: ....value, "mxfp4")         self.assertIsNone(config.modules_to_not_convert)         self.assertFalse(config.dequantize)     ...

[View in documentation](test_mxfp4.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...d_token = tokenizer.eos_token          with torch.no_grad():             output_sequences = model.generate(...

[View in documentation](test_mxfp4.py_docs.md)

### `non_quantized_model_name`

Occurrences: 3

Context: ...with mxfp4 quantization and device_map"""         non_quantized_model_name = "hf-internal-testing/gpt-oss-20b-bf16"         ...

[View in documentation](test_mxfp4.py_docs.md)

### `output_sequences`

Occurrences: 2

Context: ..._token          with torch.no_grad():             output_sequences = model.generate(                 **encoded_input...

[View in documentation](test_mxfp4.py_docs.md)

### `pad_token`

Occurrences: 2

Context: ...  # Set pad token if not set         if tokenizer.pad_token is None:             tokenizer.pad_token = tokeni...

[View in documentation](test_mxfp4.py_docs.md)

### `pad_token_id`

Occurrences: 1

Context: ...                 do_sample=False,                 pad_token_id=tokenizer.eos_token_id,                 use_cache...

[View in documentation](test_mxfp4.py_docs.md)

### `param_name`

Occurrences: 9

Context: ...)          # Should remove _blocks suffix         param_name = "model.layers.0.mlp.experts.gate_up_proj_blocks...

[View in documentation](test_mxfp4.py_docs.md)

### `patch`

Occurrences: 11

Context: ...itStack, contextmanager from unittest.mock import patch  from transformers import AutoTokenizer, GptOssFo...

[View in documentation](test_mxfp4.py_docs.md)

### `pre_quantized`

Occurrences: 6

Context: ... = Mxfp4HfQuantizer(config)             quantizer.pre_quantized = False              with self.assertRaises(Runti...

[View in documentation](test_mxfp4.py_docs.md)

### `quant_method`

Occurrences: 3

Context: ...g = Mxfp4Config()         self.assertEqual(config.quant_method.value, "mxfp4")         self.assertIsNone(config....

[View in documentation](test_mxfp4.py_docs.md)

### `quantization_config`

Occurrences: 12

Context: ...vironment()             self.assertTrue(quantizer.quantization_config.dequantize)      @require_torch_gpu     def test_...

[View in documentation](test_mxfp4.py_docs.md)

### `quantize_to_mxfp4`

Occurrences: 2

Context: ...      from transformers.integrations.mxfp4 import quantize_to_mxfp4         from transformers.quantizers.quantizer_mx...

[View in documentation](test_mxfp4.py_docs.md)

### `quantized_mem`

Occurrences: 2

Context: ...ion_config=quantization_config,         )         quantized_mem = quantized_model.get_memory_footprint()         ...

[View in documentation](test_mxfp4.py_docs.md)

### `quantized_model`

Occurrences: 2

Context: ...ion_config = Mxfp4Config(dequantize=True)         quantized_model = GptOssForCausalLM.from_pretrained(             ...

[View in documentation](test_mxfp4.py_docs.md)

### `quantized_w`

Occurrences: 2

Context: ...h.bfloat16, device=torch.device(device))          quantized_w, w_scale = quantize_to_mxfp4(w, quantizer._lazy_i...

[View in documentation](test_mxfp4.py_docs.md)

### `require_kernels`

Occurrences: 3

Context: ...nfig from transformers.testing_utils import (     require_kernels,     require_torch,     require_torch_gpu,     re...

[View in documentation](test_mxfp4.py_docs.md)

### `require_torch`

Occurrences: 4

Context: ...s.testing_utils import (     require_kernels,     require_torch,     require_torch_gpu,     require_torch_large_a...

[View in documentation](test_mxfp4.py_docs.md)

### `require_torch_gpu`

Occurrences: 4

Context: ...ort (     require_kernels,     require_torch,     require_torch_gpu,     require_torch_large_accelerator,     require...

[View in documentation](test_mxfp4.py_docs.md)

### `require_torch_large_accelerator`

Occurrences: 2

Context: ...ls,     require_torch,     require_torch_gpu,     require_torch_large_accelerator,     require_triton,     slow, ) from transformer...

[View in documentation](test_mxfp4.py_docs.md)

### `require_triton`

Occurrences: 3

Context: ...rch_gpu,     require_torch_large_accelerator,     require_triton,     slow, ) from transformers.utils import (    ...

[View in documentation](test_mxfp4.py_docs.md)

### `result_dtype`

Occurrences: 4

Context: ...ig)          # Should default to bfloat16         result_dtype = quantizer.update_dtype(None)         self.asser...

[View in documentation](test_mxfp4.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...       encoded_input = tokenizer(self.input_text, return_tensors="pt").to(model.device)          # Set pad token i...

[View in documentation](test_mxfp4.py_docs.md)

### `return_value`

Occurrences: 10

Context: ...ck.enter_context(patch("torch.cuda.is_available", return_value=False))         if hasattr(torch, "xpu"):        ...

[View in documentation](test_mxfp4.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ... Save the model in mxfp4 format             model.save_pretrained(tmp)             _empty_accelerator_cache()      ...

[View in documentation](test_mxfp4.py_docs.md)

### `self_attn`

Occurrences: 3

Context: ...not convert"""         modules = ["model.layers.*.self_attn", "lm_head"]         config = Mxfp4Config(modules...

[View in documentation](test_mxfp4.py_docs.md)

### `setUp`

Occurrences: 2

Context: ...   """Test the Mxfp4HfQuantizer class"""      def setUp(self):         gc.collect()         _empty_accele...

[View in documentation](test_mxfp4.py_docs.md)

### `should_convert_module`

Occurrences: 5

Context: ...      from transformers.integrations.mxfp4 import should_convert_module          # Should convert by default         self...

[View in documentation](test_mxfp4.py_docs.md)

### `skip_special_tokens`

Occurrences: 1

Context: ...ated_text = tokenizer.decode(output_sequences[0], skip_special_tokens=True)          self.assertIn(generated_text, self...

[View in documentation](test_mxfp4.py_docs.md)

### `tearDown`

Occurrences: 1

Context: ...ect()         _empty_accelerator_cache()      def tearDown(self):         gc.collect()         _empty_accele...

[View in documentation](test_mxfp4.py_docs.md)

### `tempfile`

Occurrences: 3

Context: ... limitations under the License.  import gc import tempfile import unittest from contextlib import ExitStack,...

[View in documentation](test_mxfp4.py_docs.md)

### `test_basic_config_creation`

Occurrences: 1

Context: ...class Mxfp4ConfigTest(unittest.TestCase):     def test_basic_config_creation(self):         """Test basic configuration creati...

[View in documentation](test_mxfp4.py_docs.md)

### `test_config_with_dequantize`

Occurrences: 1

Context: ...(config.modules_to_not_convert, modules)      def test_config_with_dequantize(self):         """Test configuration with dequant...

[View in documentation](test_mxfp4.py_docs.md)

### `test_config_with_modules_to_not_convert`

Occurrences: 1

Context: ...     self.assertFalse(config.dequantize)      def test_config_with_modules_to_not_convert(self):         """Test configuration with modules...

[View in documentation](test_mxfp4.py_docs.md)

### `test_convert_moe_packed_tensors`

Occurrences: 1

Context: ...experts"], patterns))      @require_torch     def test_convert_moe_packed_tensors(self):         """Test unpacking of quantized ten...

[View in documentation](test_mxfp4.py_docs.md)

### `test_from_dict`

Occurrences: 1

Context: ...ertTrue("dequantize" not in config_dict)      def test_from_dict(self):         """Test configuration creation fro...

[View in documentation](test_mxfp4.py_docs.md)

### `test_get_loading_attributes`

Occurrences: 1

Context: ...      self.assertTrue(config.dequantize)      def test_get_loading_attributes(self):         """Test get_loading_attributes met...

[View in documentation](test_mxfp4.py_docs.md)

### `test_get_param_name_dequantize`

Occurrences: 1

Context: ...et(updated_keys), set(expected_updated))      def test_get_param_name_dequantize(self):         """Test parameter name updating wh...

[View in documentation](test_mxfp4.py_docs.md)

### `test_get_param_name_no_dequantize`

Occurrences: 1

Context: ...dated_name, "model.embed_tokens.weight")      def test_get_param_name_no_dequantize(self):         """Test parameter name updating wh...

[View in documentation](test_mxfp4.py_docs.md)

### `test_gpt_oss_model_loading_dequantized_with_device_map`

Occurrences: 1

Context: ..._correctness_quantized(model, tokenizer)      def test_gpt_oss_model_loading_dequantized_with_device_map(self):         """Test loading OpenAI MoE model w...

[View in documentation](test_mxfp4.py_docs.md)

### `test_gpt_oss_model_loading_quantized_with_device_map`

Occurrences: 1

Context: ...n(generated_text, self.EXPECTED_OUTPUTS)      def test_gpt_oss_model_loading_quantized_with_device_map(self):         """Test loading OpenAI MoE model w...

[View in documentation](test_mxfp4.py_docs.md)

### `test_is_trainable`

Occurrences: 1

Context: ...lf.assertEqual(updated_name, param_name)      def test_is_trainable(self):         """Test trainability"""         fr...

[View in documentation](test_mxfp4.py_docs.md)

### `test_memory_footprint_comparison`

Occurrences: 1

Context: ...date_environment(device_map={"": "cpu"})      def test_memory_footprint_comparison(self):         """Test memory footprint differenc...

[View in documentation](test_mxfp4.py_docs.md)

### `test_model_device_map_validation`

Occurrences: 1

Context: ..._correctness_quantized(model, tokenizer)      def test_model_device_map_validation(self):         """Test device map validation"""  ...

[View in documentation](test_mxfp4.py_docs.md)

### `test_quantize_to_mxfp4`

Occurrences: 1

Context: ...4     @require_kernels     @require_torch     def test_quantize_to_mxfp4(self):         """Test quantization function"""  ...

[View in documentation](test_mxfp4.py_docs.md)

### `test_quantizer_validation_low_compute_capability`

Occurrences: 1

Context: ...ate_environment()      @require_torch_gpu     def test_quantizer_validation_low_compute_capability(self):         """Test quantizer validation with ...

[View in documentation](test_mxfp4.py_docs.md)

### `test_quantizer_validation_low_compute_capability_with_dequantize`

Occurrences: 1

Context: ...onfig.dequantize)      @require_torch_gpu     def test_quantizer_validation_low_compute_capability_with_dequantize(self):         """Test quantizer validation with ...

[View in documentation](test_mxfp4.py_docs.md)

### `test_quantizer_validation_low_compute_capability_with_prequantized`

Occurrences: 1

Context: ...ate_environment()      @require_torch_gpu     def test_quantizer_validation_low_compute_capability_with_prequantized(self):         """Test quantizer validation with ...

[View in documentation](test_mxfp4.py_docs.md)

### `test_quantizer_validation_missing_triton`

Occurrences: 1

Context: ...        quantizer.validate_environment()      def test_quantizer_validation_missing_triton(self):         """Test quantizer validation when ...

[View in documentation](test_mxfp4.py_docs.md)

### `test_quantizer_validation_missing_triton_pre_quantized_no_dequantize`

Occurrences: 1

Context: ...        quantizer.validate_environment()      def test_quantizer_validation_missing_triton_pre_quantized_no_dequantize(self):         """Test quantizer validation when ...

[View in documentation](test_mxfp4.py_docs.md)

### `test_quantizer_validation_no_accelerator`

Occurrences: 1

Context: ...        quantizer.validate_environment()      def test_quantizer_validation_no_accelerator(self):         """Test quantizer validation when ...

[View in documentation](test_mxfp4.py_docs.md)

### `test_quantizer_validation_no_torch`

Occurrences: 1

Context: ...ect()         _empty_accelerator_cache()      def test_quantizer_validation_no_torch(self):         """Test quantizer validation when ...

[View in documentation](test_mxfp4.py_docs.md)

### `test_quantizer_validation_order_dequantize_before_accelerator_check`

Occurrences: 1

Context: ... capability error when dequantize=True")      def test_quantizer_validation_order_dequantize_before_accelerator_check(self):         """Test that dequantize check happ...

[View in documentation](test_mxfp4.py_docs.md)

### `test_save_mxfp4`

Occurrences: 1

Context: ...sertLess(quantized_mem, dequantized_mem)      def test_save_mxfp4(self):         """Test saving quantized OpenAI Mo...

[View in documentation](test_mxfp4.py_docs.md)

### `test_save_mxfp4_non_quantized`

Occurrences: 1

Context: ...tness_quantized(loaded_model, tokenizer)      def test_save_mxfp4_non_quantized(self):         """Test saving dequantized OpenAI ...

[View in documentation](test_mxfp4.py_docs.md)

### `test_should_convert_module`

Occurrences: 1

Context: ...  """Test mxfp4 integration functions"""      def test_should_convert_module(self):         """Test module conversion decision...

[View in documentation](test_mxfp4.py_docs.md)

### `test_to_dict`

Occurrences: 1

Context: ...f.assertEqual(attrs["dequantize"], True)      def test_to_dict(self):         """Test configuration serializatio...

[View in documentation](test_mxfp4.py_docs.md)

### `test_update_dtype`

Occurrences: 1

Context: ...uantizer.quantization_config.dequantize)      def test_update_dtype(self):         """Test torch dtype updating"""   ...

[View in documentation](test_mxfp4.py_docs.md)

### `test_update_expected_keys`

Occurrences: 1

Context: ...assertEqual(result_dtype, torch.float32)      def test_update_expected_keys(self):         """Test expected keys updating for...

[View in documentation](test_mxfp4.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ... GptOssForCausalLM, Mxfp4Config from transformers.testing_utils import (     require_kernels,     require_torch, ...

[View in documentation](test_mxfp4.py_docs.md)

### `to_dict`

Occurrences: 1

Context: ..."], dequantize=True)         config_dict = config.to_dict()         self.assertEqual(config_dict["quant_met...

[View in documentation](test_mxfp4.py_docs.md)

### `torch`

Occurrences: 44

Context: ...vailable, )   if is_torch_available():     import torch   if torch.cuda.is_available():     REQUIRE_TRITO...

[View in documentation](test_mxfp4.py_docs.md)

### `torch_dtype`

Occurrences: 6

Context: ...trained(             self.model_name,             torch_dtype=torch.bfloat16,             device_map="auto",   ...

[View in documentation](test_mxfp4.py_docs.md)

### `transformers`

Occurrences: 26

Context: ...textmanager from unittest.mock import patch  from transformers import AutoTokenizer, GptOssForCausalLM, Mxfp4Con...

[View in documentation](test_mxfp4.py_docs.md)

### `transformers.integrations.mxfp4`

Occurrences: 3

Context: ... module conversion decision logic"""         from transformers.integrations.mxfp4 import should_convert_module          # Should co...

[View in documentation](test_mxfp4.py_docs.md)

### `transformers.quantizers.quantizer_mxfp4`

Occurrences: 20

Context: ...hen torch is not available"""         with patch("transformers.quantizers.quantizer_mxfp4.is_torch_available", return_value=False):        ...

[View in documentation](test_mxfp4.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...utoTokenizer, GptOssForCausalLM, Mxfp4Config from transformers.testing_utils import (     require_kernels,     require_torch, ...

[View in documentation](test_mxfp4.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...accelerator,     require_triton,     slow, ) from transformers.utils import (     is_torch_available, )   if is_torch_...

[View in documentation](test_mxfp4.py_docs.md)

### `unittest`

Occurrences: 7

Context: ...er the License.  import gc import tempfile import unittest from contextlib import ExitStack, contextmanager ...

[View in documentation](test_mxfp4.py_docs.md)

### `unittest.mock`

Occurrences: 1

Context: ... contextlib import ExitStack, contextmanager from unittest.mock import patch  from transformers import AutoTokeni...

[View in documentation](test_mxfp4.py_docs.md)

### `update_dtype`

Occurrences: 2

Context: ...ault to bfloat16         result_dtype = quantizer.update_dtype(None)         self.assertEqual(result_dtype, torc...

[View in documentation](test_mxfp4.py_docs.md)

### `update_expected_keys`

Occurrences: 1

Context: ...ght",         ]          updated_keys = quantizer.update_expected_keys(None, expected_keys, [])          expected_update...

[View in documentation](test_mxfp4.py_docs.md)

### `updated_keys`

Occurrences: 2

Context: ...  "model.embed_tokens.weight",         ]          updated_keys = quantizer.update_expected_keys(None, expected_k...

[View in documentation](test_mxfp4.py_docs.md)

### `updated_name`

Occurrences: 8

Context: ...layers.0.mlp.experts.gate_up_proj_blocks"         updated_name = quantizer.get_param_name(param_name)         se...

[View in documentation](test_mxfp4.py_docs.md)

### `use_cache`

Occurrences: 1

Context: ..._token_id=tokenizer.eos_token_id,                 use_cache=False,             )          generated_text = to...

[View in documentation](test_mxfp4.py_docs.md)

### `validate_environment`

Occurrences: 10

Context: ...ertRaises(ImportError):                 quantizer.validate_environment()      def test_quantizer_validation_no_accelerat...

[View in documentation](test_mxfp4.py_docs.md)

### `w_scale`

Occurrences: 1

Context: ...evice=torch.device(device))          quantized_w, w_scale = quantize_to_mxfp4(w, quantizer._lazy_import_ker...

[View in documentation](test_mxfp4.py_docs.md)

