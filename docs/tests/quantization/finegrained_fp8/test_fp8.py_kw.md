# Keywords: test_fp8.py

**File**: `tests/quantization/finegrained_fp8/test_fp8.py`
**Keywords extracted**: 76

---

## Keyword Index

### `AutoConfig`

Occurrences: 2

Context: ...empfile import unittest  from transformers import AutoConfig, AutoModelForCausalLM, AutoTokenizer, FineGrained...

[View in documentation](test_fp8.py_docs.md)

### `AutoTokenizer`

Occurrences: 2

Context: ...sformers import AutoConfig, AutoModelForCausalLM, AutoTokenizer, FineGrainedFP8Config, OPTForCausalLM from transf...

[View in documentation](test_fp8.py_docs.md)

### `FP8Linear`

Occurrences: 9

Context: ...""          from transformers.integrations import FP8Linear, replace_with_fp8_linear          model_id = "fac...

[View in documentation](test_fp8.py_docs.md)

### `FP8LinearTest`

Occurrences: 2

Context: ...d get_device_properties()[2] < 9)),     "Skipping FP8LinearTest because it is not supported on GPU with capabilit...

[View in documentation](test_fp8.py_docs.md)

### `FP8QuantizerTest`

Occurrences: 2

Context: ...d get_device_properties()[2] < 9)),     "Skipping FP8QuantizerTest because it is not supported on GPU with capabilit...

[View in documentation](test_fp8.py_docs.md)

### `FineGrainedFP8ConfigTest`

Occurrences: 1

Context: ..._empty_weights   @require_torch_accelerator class FineGrainedFP8ConfigTest(unittest.TestCase):     def test_to_dict(self):  ...

[View in documentation](test_fp8.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2025 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_fp8.py_docs.md)

### `TemporaryDirectory`

Occurrences: 3

Context: ...aved and loaded         """         with tempfile.TemporaryDirectory() as tmpdirname:             self.quantized_model...

[View in documentation](test_fp8.py_docs.md)

### `TestCase`

Occurrences: 3

Context: ...celerator class FineGrainedFP8ConfigTest(unittest.TestCase):     def test_to_dict(self):         """        ...

[View in documentation](test_fp8.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...         with self.assertRaisesRegex(             ValueError, "You are attempting to load an FP8 model with a ...

[View in documentation](test_fp8.py_docs.md)

### `accelerate`

Occurrences: 1

Context: ...ort torch  if is_accelerate_available():     from accelerate import init_empty_weights   @require_torch_accele...

[View in documentation](test_fp8.py_docs.md)

### `backend_empty_cache`

Occurrences: 2

Context: ...alLM from transformers.testing_utils import (     backend_empty_cache,     get_device_properties,     require_accelerat...

[View in documentation](test_fp8.py_docs.md)

### `block_size`

Occurrences: 2

Context: ...t FP8Linear          linear = FP8Linear(256, 256, block_size=(128, 128), device=self.device)         x = torch...

[View in documentation](test_fp8.py_docs.md)

### `config_to_dict`

Occurrences: 3

Context: ...ntization_config = FineGrainedFP8Config()         config_to_dict = quantization_config.to_dict()          for key ...

[View in documentation](test_fp8.py_docs.md)

### `device_map`

Occurrences: 17

Context: ...n a time, there was a man who was very rich."     device_map = torch_device     offload_device_map = {        ...

[View in documentation](test_fp8.py_docs.md)

### `do_sample`

Occurrences: 5

Context: ...(**input_ids, max_new_tokens=self.max_new_tokens, do_sample=False)         output_tokens = self.tokenizer.dec...

[View in documentation](test_fp8.py_docs.md)

### `embed_tokens`

Occurrences: 1

Context: ..._device     offload_device_map = {         "model.embed_tokens": 0,         "model.layers.0": 0,         "model....

[View in documentation](test_fp8.py_docs.md)

### `from_dict`

Occurrences: 1

Context: ...       quantization_config = FineGrainedFP8Config.from_dict(dict)          self.assertEqual(dict["modules_to_...

[View in documentation](test_fp8.py_docs.md)

### `from_pretrained`

Occurrences: 9

Context: ...FP8Config()         cls.tokenizer = AutoTokenizer.from_pretrained(cls.model_name)         cls.quantized_model = Aut...

[View in documentation](test_fp8.py_docs.md)

### `get_device_properties`

Occurrences: 9

Context: ...sting_utils import (     backend_empty_cache,     get_device_properties,     require_accelerate,     require_read_token, ...

[View in documentation](test_fp8.py_docs.md)

### `hf_device_map`

Occurrences: 2

Context: ...    )         self.assertTrue(set(quantized_model.hf_device_map.values()) == {0, 1})          output = quantized_...

[View in documentation](test_fp8.py_docs.md)

### `in_features`

Occurrences: 2

Context: ...         Test that FP8Linear preserves shape when in_features == out_features.         """         from transfo...

[View in documentation](test_fp8.py_docs.md)

### `init_empty_weights`

Occurrences: 3

Context: ...ccelerate_available():     from accelerate import init_empty_weights   @require_torch_accelerator class FineGrainedFP8...

[View in documentation](test_fp8.py_docs.md)

### `input_ids`

Occurrences: 10

Context: ...zed model is working properly         """         input_ids = self.tokenizer(self.input_text, return_tensors=...

[View in documentation](test_fp8.py_docs.md)

### `input_text`

Occurrences: 6

Context: ...):     model_name = "meta-llama/Llama-3.2-1B"     input_text = "Once upon a time"     max_new_tokens = 10     ...

[View in documentation](test_fp8.py_docs.md)

### `is_accelerate_available`

Occurrences: 2

Context: ...   torch_device, ) from transformers.utils import is_accelerate_available, is_torch_available   if is_torch_available():   ...

[View in documentation](test_fp8.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...ransformers.utils import is_accelerate_available, is_torch_available   if is_torch_available():     import torch  if i...

[View in documentation](test_fp8.py_docs.md)

### `lm_head`

Occurrences: 2

Context: ...  """         dict = {"modules_to_not_convert": ["lm_head.weight"], "quant_method": "fp8"}         quantiza...

[View in documentation](test_fp8.py_docs.md)

### `max_new_tokens`

Occurrences: 11

Context: ...a-3.2-1B"     input_text = "Once upon a time"     max_new_tokens = 10     EXPECTED_OUTPUT = "Once upon a time, the...

[View in documentation](test_fp8.py_docs.md)

### `model_id`

Occurrences: 2

Context: ...mport FP8Linear, replace_with_fp8_linear          model_id = "facebook/opt-350m"         config = AutoConfig...

[View in documentation](test_fp8.py_docs.md)

### `model_name`

Occurrences: 6

Context: ... ) class FP8QuantizerTest(unittest.TestCase):     model_name = "meta-llama/Llama-3.2-1B"     input_text = "Onc...

[View in documentation](test_fp8.py_docs.md)

### `modules_to_not_convert`

Occurrences: 4

Context: ...the same as the dict         """         dict = {"modules_to_not_convert": ["lm_head.weight"], "quant_method": "fp8"}     ...

[View in documentation](test_fp8.py_docs.md)

### `nb_linears`

Occurrences: 4

Context: ...          model = OPTForCausalLM(config)          nb_linears = 0         for module in model.modules():       ...

[View in documentation](test_fp8.py_docs.md)

### `offload_device_map`

Occurrences: 3

Context: ...was very rich."     device_map = torch_device     offload_device_map = {         "model.embed_tokens": 0,         "mod...

[View in documentation](test_fp8.py_docs.md)

### `out_features`

Occurrences: 2

Context: ...hat FP8Linear preserves shape when in_features == out_features.         """         from transformers.integratio...

[View in documentation](test_fp8.py_docs.md)

### `output_tokens`

Occurrences: 2

Context: ...ens=self.max_new_tokens, do_sample=False)         output_tokens = self.tokenizer.decode(output[0], skip_special_t...

[View in documentation](test_fp8.py_docs.md)

### `q_proj`

Occurrences: 2

Context: ... = self.quantized_model.model.layers[0].self_attn.q_proj.weight         weight_scale_inv = self.quantized_...

[View in documentation](test_fp8.py_docs.md)

### `quant_method`

Occurrences: 3

Context: ...= {"modules_to_not_convert": ["lm_head.weight"], "quant_method": "fp8"}         quantization_config = FineGraine...

[View in documentation](test_fp8.py_docs.md)

### `quantization_config`

Occurrences: 25

Context: ...the same as the config object         """         quantization_config = FineGrainedFP8Config()         config_to_dict =...

[View in documentation](test_fp8.py_docs.md)

### `quantized_model`

Occurrences: 15

Context: ...nizer.from_pretrained(cls.model_name)         cls.quantized_model = AutoModelForCausalLM.from_pretrained(          ...

[View in documentation](test_fp8.py_docs.md)

### `require_accelerate`

Occurrences: 2

Context: ...ckend_empty_cache,     get_device_properties,     require_accelerate,     require_read_token,     require_torch_accele...

[View in documentation](test_fp8.py_docs.md)

### `require_read_token`

Occurrences: 2

Context: ...et_device_properties,     require_accelerate,     require_read_token,     require_torch_accelerator,     require_torch...

[View in documentation](test_fp8.py_docs.md)

### `require_torch_accelerator`

Occurrences: 4

Context: ...  require_accelerate,     require_read_token,     require_torch_accelerator,     require_torch_multi_accelerator,     slow,  ...

[View in documentation](test_fp8.py_docs.md)

### `require_torch_multi_accelerator`

Occurrences: 3

Context: ...re_read_token,     require_torch_accelerator,     require_torch_multi_accelerator,     slow,     torch_device, ) from transformers....

[View in documentation](test_fp8.py_docs.md)

### `return_tensors`

Occurrences: 5

Context: ...      input_ids = self.tokenizer(self.input_text, return_tensors="pt").to(self.device_map)          output = self....

[View in documentation](test_fp8.py_docs.md)

### `rotary_emb`

Occurrences: 1

Context: ...         "model.layers.15": "cpu",         "model.rotary_emb": "disk",         "model.norm": "disk",         "...

[View in documentation](test_fp8.py_docs.md)

### `save_pretrained`

Occurrences: 3

Context: ...) as tmpdirname:             self.quantized_model.save_pretrained(tmpdirname)              model = AutoModelForCaus...

[View in documentation](test_fp8.py_docs.md)

### `self_attn`

Occurrences: 2

Context: ...    weight = self.quantized_model.model.layers[0].self_attn.q_proj.weight         weight_scale_inv = self.qua...

[View in documentation](test_fp8.py_docs.md)

### `setUpClass`

Occurrences: 1

Context: ...    "lm_head": 0,     }      @classmethod     def setUpClass(cls):         """         Setup quantized model  ...

[View in documentation](test_fp8.py_docs.md)

### `skip_special_tokens`

Occurrences: 5

Context: ... output_tokens = self.tokenizer.decode(output[0], skip_special_tokens=True)         self.assertEqual(output_tokens, sel...

[View in documentation](test_fp8.py_docs.md)

### `tearDown`

Occurrences: 1

Context: ...config=cls.quantization_config         )      def tearDown(self):         gc.collect()         backend_empty...

[View in documentation](test_fp8.py_docs.md)

### `tempfile`

Occurrences: 4

Context: ... limitations under the License.  import gc import tempfile import unittest  from transformers import AutoCon...

[View in documentation](test_fp8.py_docs.md)

### `test_block_size`

Occurrences: 1

Context: ...* 128, weight_scale_inv.shape[1] * 128))      def test_block_size(self):         """         Simple test that check...

[View in documentation](test_fp8.py_docs.md)

### `test_from_dict`

Occurrences: 1

Context: ...ation_config, key), config_to_dict[key])      def test_from_dict(self):         """         Simple test that check...

[View in documentation](test_fp8.py_docs.md)

### `test_linear_preserves_shape`

Occurrences: 1

Context: ...est.TestCase):     device = torch_device      def test_linear_preserves_shape(self):         """         Test that FP8Linear pr...

[View in documentation](test_fp8.py_docs.md)

### `test_linear_with_diff_feature_size_preserves_shape`

Occurrences: 1

Context: ...     self.assertEqual(x_.shape, x.shape)      def test_linear_with_diff_feature_size_preserves_shape(self):         """         Test that FP8Linear ge...

[View in documentation](test_fp8.py_docs.md)

### `test_quantized_model`

Occurrences: 1

Context: ...ertEqual(nb_linears - 25, nb_fp8_linear)      def test_quantized_model(self):         """         Simple test that check...

[View in documentation](test_fp8.py_docs.md)

### `test_quantized_model_conversion`

Occurrences: 1

Context: ...cache(torch_device)         gc.collect()      def test_quantized_model_conversion(self):         """         Simple test that check...

[View in documentation](test_fp8.py_docs.md)

### `test_quantized_model_multi_accelerator`

Occurrences: 1

Context: ...2))      @require_torch_multi_accelerator     def test_quantized_model_multi_accelerator(self):         """         Simple test that check...

[View in documentation](test_fp8.py_docs.md)

### `test_quantized_model_offload`

Occurrences: 1

Context: ...cial_tokens=True), self.EXPECTED_OUTPUT)      def test_quantized_model_offload(self):         """         Simple test that check...

[View in documentation](test_fp8.py_docs.md)

### `test_save_pretrained`

Occurrences: 1

Context: ...ual(output_tokens, self.EXPECTED_OUTPUT)      def test_save_pretrained(self):         """         Simple test that check...

[View in documentation](test_fp8.py_docs.md)

### `test_save_pretrained_multi_accelerators`

Occurrences: 1

Context: ...UT)      @require_torch_multi_accelerator     def test_save_pretrained_multi_accelerators(self):         """         Simple test that check...

[View in documentation](test_fp8.py_docs.md)

### `test_save_pretrained_offload`

Occurrences: 1

Context: ...g=self.quantization_config             )      def test_save_pretrained_offload(self):         """         Simple test that check...

[View in documentation](test_fp8.py_docs.md)

### `test_to_dict`

Occurrences: 1

Context: ...eGrainedFP8ConfigTest(unittest.TestCase):     def test_to_dict(self):         """         Simple test that check...

[View in documentation](test_fp8.py_docs.md)

### `test_weight_and_weight_scale_inv`

Occurrences: 1

Context: ...cial_tokens=True), self.EXPECTED_OUTPUT)      def test_weight_and_weight_scale_inv(self):         """         Simple test that check...

[View in documentation](test_fp8.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...rainedFP8Config, OPTForCausalLM from transformers.testing_utils import (     backend_empty_cache,     get_device_...

[View in documentation](test_fp8.py_docs.md)

### `to_dict`

Occurrences: 1

Context: ...ig()         config_to_dict = quantization_config.to_dict()          for key in config_to_dict:            ...

[View in documentation](test_fp8.py_docs.md)

### `torch`

Occurrences: 6

Context: ...h_available   if is_torch_available():     import torch  if is_accelerate_available():     from accelerat...

[View in documentation](test_fp8.py_docs.md)

### `torch_device`

Occurrences: 4

Context: ...   require_torch_multi_accelerator,     slow,     torch_device, ) from transformers.utils import is_accelerate_a...

[View in documentation](test_fp8.py_docs.md)

### `transformers`

Occurrences: 6

Context: ...  import gc import tempfile import unittest  from transformers import AutoConfig, AutoModelForCausalLM, AutoToke...

[View in documentation](test_fp8.py_docs.md)

### `transformers.integrations`

Occurrences: 3

Context: ...been converted properly         """          from transformers.integrations import FP8Linear, replace_with_fp8_linear        ...

[View in documentation](test_fp8.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...enizer, FineGrainedFP8Config, OPTForCausalLM from transformers.testing_utils import (     backend_empty_cache,     get_device_...

[View in documentation](test_fp8.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...i_accelerator,     slow,     torch_device, ) from transformers.utils import is_accelerate_available, is_torch_availabl...

[View in documentation](test_fp8.py_docs.md)

### `unittest`

Occurrences: 6

Context: ...er the License.  import gc import tempfile import unittest  from transformers import AutoConfig, AutoModelFo...

[View in documentation](test_fp8.py_docs.md)

### `weight_block_size`

Occurrences: 3

Context: ...l(self.quantized_model.config.quantization_config.weight_block_size, (128, 128))         quantization_config = FineGr...

[View in documentation](test_fp8.py_docs.md)

### `weight_scale_inv`

Occurrences: 6

Context: ...        Simple test that checks if the weight and weight_scale_inv are working properly         """         weight =...

[View in documentation](test_fp8.py_docs.md)

