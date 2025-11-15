# Keywords: test_fbgemm_fp8.py

**File**: `tests/quantization/fbgemm_fp8/test_fbgemm_fp8.py`
**Keywords extracted**: 72

---

## Keyword Index

### `AutoConfig`

Occurrences: 2

Context: ...empfile import unittest  from transformers import AutoConfig, AutoModelForCausalLM, AutoTokenizer, FbgemmFp8Co...

[View in documentation](test_fbgemm_fp8.py_docs.md)

### `AutoTokenizer`

Occurrences: 2

Context: ...sformers import AutoConfig, AutoModelForCausalLM, AutoTokenizer, FbgemmFp8Config, OPTForCausalLM from transformer...

[View in documentation](test_fbgemm_fp8.py_docs.md)

### `FbgemmFp8ConfigTest`

Occurrences: 1

Context: ...ort init_empty_weights   @require_torch_gpu class FbgemmFp8ConfigTest(unittest.TestCase):     def test_to_dict(self):  ...

[View in documentation](test_fbgemm_fp8.py_docs.md)

### `FbgemmFp8Linear`

Occurrences: 9

Context: ...""          from transformers.integrations import FbgemmFp8Linear, replace_with_fbgemm_fp8_linear          model_id...

[View in documentation](test_fbgemm_fp8.py_docs.md)

### `FbgemmFp8LinearTest`

Occurrences: 1

Context: ...gpu @require_accelerate @require_fbgemm_gpu class FbgemmFp8LinearTest(unittest.TestCase):     def test_linear_preserves...

[View in documentation](test_fbgemm_fp8.py_docs.md)

### `FbgemmFp8Test`

Occurrences: 1

Context: ...gpu @require_accelerate @require_read_token class FbgemmFp8Test(unittest.TestCase):     model_name = "meta-llama/...

[View in documentation](test_fbgemm_fp8.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_fbgemm_fp8.py_docs.md)

### `TemporaryDirectory`

Occurrences: 4

Context: ...aved and loaded         """         with tempfile.TemporaryDirectory() as tmpdirname:             self.quantized_model...

[View in documentation](test_fbgemm_fp8.py_docs.md)

### `TestCase`

Occurrences: 3

Context: ...uire_torch_gpu class FbgemmFp8ConfigTest(unittest.TestCase):     def test_to_dict(self):         """        ...

[View in documentation](test_fbgemm_fp8.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...         with self.assertRaisesRegex(             ValueError, "You are attempting to load an FP8 model with a ...

[View in documentation](test_fbgemm_fp8.py_docs.md)

### `accelerate`

Occurrences: 1

Context: ...ort torch  if is_accelerate_available():     from accelerate import init_empty_weights   @require_torch_gpu cl...

[View in documentation](test_fbgemm_fp8.py_docs.md)

### `activation_scale_ub`

Occurrences: 1

Context: ...            quantization_config = FbgemmFp8Config(activation_scale_ub=1000.0)              model = AutoModelForCausalLM...

[View in documentation](test_fbgemm_fp8.py_docs.md)

### `backend_empty_cache`

Occurrences: 2

Context: ...alLM from transformers.testing_utils import (     backend_empty_cache,     require_accelerate,     require_fbgemm_gpu, ...

[View in documentation](test_fbgemm_fp8.py_docs.md)

### `config_to_dict`

Occurrences: 3

Context: ...  quantization_config = FbgemmFp8Config()         config_to_dict = quantization_config.to_dict()          for key ...

[View in documentation](test_fbgemm_fp8.py_docs.md)

### `device_map`

Occurrences: 12

Context: ...for dinner?\nI'm having a steak and a salad"      device_map = "cuda"      offload_device_map = {         "mod...

[View in documentation](test_fbgemm_fp8.py_docs.md)

### `down_proj`

Occurrences: 1

Context: ...       self.assertEqual(model.model.layers[1].mlp.down_proj.input_scale_ub.item(), 1000.0)              input...

[View in documentation](test_fbgemm_fp8.py_docs.md)

### `embed_tokens`

Occurrences: 1

Context: ..."cuda"      offload_device_map = {         "model.embed_tokens": 0,         "model.layers.0": 0,         "model....

[View in documentation](test_fbgemm_fp8.py_docs.md)

### `from_dict`

Occurrences: 1

Context: ...8"}         quantization_config = FbgemmFp8Config.from_dict(dict)          self.assertEqual(dict["modules_to_...

[View in documentation](test_fbgemm_fp8.py_docs.md)

### `from_pretrained`

Occurrences: 9

Context: ...Fp8Config()         cls.tokenizer = AutoTokenizer.from_pretrained(cls.model_name)         cls.quantized_model = Aut...

[View in documentation](test_fbgemm_fp8.py_docs.md)

### `hf_device_map`

Occurrences: 2

Context: ...    )         self.assertTrue(set(quantized_model.hf_device_map.values()) == {0, 1})          output = quantized_...

[View in documentation](test_fbgemm_fp8.py_docs.md)

### `in_features`

Occurrences: 2

Context: ...   Test that FbgemmFp8Linear preserves shape when in_features == out_features.         """         from transfo...

[View in documentation](test_fbgemm_fp8.py_docs.md)

### `include_buffers`

Occurrences: 2

Context: ... FbgemmFp8Linear          with init_empty_weights(include_buffers=True):             linear = FbgemmFp8Linear(1024,...

[View in documentation](test_fbgemm_fp8.py_docs.md)

### `init_empty_weights`

Occurrences: 5

Context: ...ccelerate_available():     from accelerate import init_empty_weights   @require_torch_gpu class FbgemmFp8ConfigTest(un...

[View in documentation](test_fbgemm_fp8.py_docs.md)

### `input_ids`

Occurrences: 12

Context: ...zed model is working properly         """         input_ids = self.tokenizer(self.input_text, return_tensors=...

[View in documentation](test_fbgemm_fp8.py_docs.md)

### `input_scale_ub`

Occurrences: 1

Context: ...f.assertEqual(model.model.layers[1].mlp.down_proj.input_scale_ub.item(), 1000.0)              input_ids = self.tok...

[View in documentation](test_fbgemm_fp8.py_docs.md)

### `input_text`

Occurrences: 7

Context: ...   model_name = "meta-llama/Meta-Llama-3-8B"      input_text = "What are we having for dinner?"     max_new_to...

[View in documentation](test_fbgemm_fp8.py_docs.md)

### `is_accelerate_available`

Occurrences: 2

Context: ...   torch_device, ) from transformers.utils import is_accelerate_available, is_torch_available   if is_torch_available():   ...

[View in documentation](test_fbgemm_fp8.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...ransformers.utils import is_accelerate_available, is_torch_available   if is_torch_available():     import torch  if i...

[View in documentation](test_fbgemm_fp8.py_docs.md)

### `lm_head`

Occurrences: 2

Context: ...  """         dict = {"modules_to_not_convert": ["lm_head.weight"], "quant_method": "fbgemm_fp8"}         q...

[View in documentation](test_fbgemm_fp8.py_docs.md)

### `max_new_tokens`

Occurrences: 13

Context: ...input_text = "What are we having for dinner?"     max_new_tokens = 9      EXPECTED_OUTPUT = "What are we having fo...

[View in documentation](test_fbgemm_fp8.py_docs.md)

### `model_id`

Occurrences: 2

Context: ...p8Linear, replace_with_fbgemm_fp8_linear          model_id = "facebook/opt-350m"         config = AutoConfig...

[View in documentation](test_fbgemm_fp8.py_docs.md)

### `model_name`

Occurrences: 5

Context: ...token class FbgemmFp8Test(unittest.TestCase):     model_name = "meta-llama/Meta-Llama-3-8B"      input_text = ...

[View in documentation](test_fbgemm_fp8.py_docs.md)

### `modules_to_not_convert`

Occurrences: 4

Context: ...the same as the dict         """         dict = {"modules_to_not_convert": ["lm_head.weight"], "quant_method": "fbgemm_fp8...

[View in documentation](test_fbgemm_fp8.py_docs.md)

### `nb_fbgemm_linear`

Occurrences: 6

Context: ... quantization_config=quantization_config)         nb_fbgemm_linear = 0         for module in model.modules():       ...

[View in documentation](test_fbgemm_fp8.py_docs.md)

### `nb_linears`

Occurrences: 4

Context: ...          model = OPTForCausalLM(config)          nb_linears = 0         for module in model.modules():       ...

[View in documentation](test_fbgemm_fp8.py_docs.md)

### `offload_device_map`

Occurrences: 3

Context: ... steak and a salad"      device_map = "cuda"      offload_device_map = {         "model.embed_tokens": 0,         "mod...

[View in documentation](test_fbgemm_fp8.py_docs.md)

### `out_features`

Occurrences: 2

Context: ...gemmFp8Linear preserves shape when in_features == out_features.         """         from transformers.integratio...

[View in documentation](test_fbgemm_fp8.py_docs.md)

### `quant_method`

Occurrences: 3

Context: ...= {"modules_to_not_convert": ["lm_head.weight"], "quant_method": "fbgemm_fp8"}         quantization_config = Fbg...

[View in documentation](test_fbgemm_fp8.py_docs.md)

### `quantization_config`

Occurrences: 24

Context: ...the same as the config object         """         quantization_config = FbgemmFp8Config()         config_to_dict = quan...

[View in documentation](test_fbgemm_fp8.py_docs.md)

### `quantized_model`

Occurrences: 11

Context: ...nizer.from_pretrained(cls.model_name)         cls.quantized_model = AutoModelForCausalLM.from_pretrained(          ...

[View in documentation](test_fbgemm_fp8.py_docs.md)

### `require_accelerate`

Occurrences: 3

Context: ...sting_utils import (     backend_empty_cache,     require_accelerate,     require_fbgemm_gpu,     require_read_token, ...

[View in documentation](test_fbgemm_fp8.py_docs.md)

### `require_fbgemm_gpu`

Occurrences: 3

Context: ... backend_empty_cache,     require_accelerate,     require_fbgemm_gpu,     require_read_token,     require_torch_gpu,  ...

[View in documentation](test_fbgemm_fp8.py_docs.md)

### `require_read_token`

Occurrences: 2

Context: ...  require_accelerate,     require_fbgemm_gpu,     require_read_token,     require_torch_gpu,     require_torch_multi_g...

[View in documentation](test_fbgemm_fp8.py_docs.md)

### `require_torch_gpu`

Occurrences: 4

Context: ...  require_fbgemm_gpu,     require_read_token,     require_torch_gpu,     require_torch_multi_gpu,     slow,     torch...

[View in documentation](test_fbgemm_fp8.py_docs.md)

### `require_torch_multi_gpu`

Occurrences: 3

Context: ...   require_read_token,     require_torch_gpu,     require_torch_multi_gpu,     slow,     torch_device, ) from transformers....

[View in documentation](test_fbgemm_fp8.py_docs.md)

### `return_tensors`

Occurrences: 6

Context: ...      input_ids = self.tokenizer(self.input_text, return_tensors="pt").to(torch_device)          output = self.qua...

[View in documentation](test_fbgemm_fp8.py_docs.md)

### `save_pretrained`

Occurrences: 4

Context: ...) as tmpdirname:             self.quantized_model.save_pretrained(tmpdirname)              model = AutoModelForCaus...

[View in documentation](test_fbgemm_fp8.py_docs.md)

### `setUpClass`

Occurrences: 1

Context: ...r all test in this class     @classmethod     def setUpClass(cls):         """         Setup quantized model  ...

[View in documentation](test_fbgemm_fp8.py_docs.md)

### `skip_special_tokens`

Occurrences: 6

Context: ...self.assertEqual(self.tokenizer.decode(output[0], skip_special_tokens=True), self.EXPECTED_OUTPUT)      def test_save_p...

[View in documentation](test_fbgemm_fp8.py_docs.md)

### `tearDown`

Occurrences: 1

Context: ...ion_config=quantization_config         )      def tearDown(self):         gc.collect()         backend_empty...

[View in documentation](test_fbgemm_fp8.py_docs.md)

### `tempfile`

Occurrences: 5

Context: ... limitations under the License.  import gc import tempfile import unittest  from transformers import AutoCon...

[View in documentation](test_fbgemm_fp8.py_docs.md)

### `test_change_loading_attributes`

Occurrences: 1

Context: ...cial_tokens=True), self.EXPECTED_OUTPUT)      def test_change_loading_attributes(self):         """         Simple test that check...

[View in documentation](test_fbgemm_fp8.py_docs.md)

### `test_from_dict`

Occurrences: 1

Context: ...ation_config, key), config_to_dict[key])      def test_from_dict(self):         """         Simple test that check...

[View in documentation](test_fbgemm_fp8.py_docs.md)

### `test_linear_preserves_shape`

Occurrences: 1

Context: ...s FbgemmFp8LinearTest(unittest.TestCase):     def test_linear_preserves_shape(self):         """         Test that FbgemmFp8Lin...

[View in documentation](test_fbgemm_fp8.py_docs.md)

### `test_linear_with_diff_feature_size_preserves_shape`

Occurrences: 1

Context: ...     self.assertEqual(x_.shape, x.shape)      def test_linear_with_diff_feature_size_preserves_shape(self):         """         Test that FbgemmFp8Lin...

[View in documentation](test_fbgemm_fp8.py_docs.md)

### `test_quantized_model`

Occurrences: 1

Context: ...Equal(nb_linears - 25, nb_fbgemm_linear)      def test_quantized_model(self):         """         Simple test that check...

[View in documentation](test_fbgemm_fp8.py_docs.md)

### `test_quantized_model_conversion`

Occurrences: 1

Context: ...cache(torch_device)         gc.collect()      def test_quantized_model_conversion(self):         """         Simple test that check...

[View in documentation](test_fbgemm_fp8.py_docs.md)

### `test_quantized_model_multi_gpu`

Occurrences: 1

Context: ...TED_OUTPUT)      @require_torch_multi_gpu     def test_quantized_model_multi_gpu(self):         """         Simple test that check...

[View in documentation](test_fbgemm_fp8.py_docs.md)

### `test_quantized_model_offload`

Occurrences: 1

Context: ...cial_tokens=True), self.EXPECTED_OUTPUT)      def test_quantized_model_offload(self):         """         Simple test that check...

[View in documentation](test_fbgemm_fp8.py_docs.md)

### `test_save_pretrained`

Occurrences: 1

Context: ...cial_tokens=True), self.EXPECTED_OUTPUT)      def test_save_pretrained(self):         """         Simple test that check...

[View in documentation](test_fbgemm_fp8.py_docs.md)

### `test_save_pretrained_multi_gpu`

Occurrences: 1

Context: ...TED_OUTPUT)      @require_torch_multi_gpu     def test_save_pretrained_multi_gpu(self):         """         Simple test that check...

[View in documentation](test_fbgemm_fp8.py_docs.md)

### `test_save_pretrained_offload`

Occurrences: 1

Context: ...config=quantization_config             )      def test_save_pretrained_offload(self):         """         Simple test that check...

[View in documentation](test_fbgemm_fp8.py_docs.md)

### `test_to_dict`

Occurrences: 1

Context: ...s FbgemmFp8ConfigTest(unittest.TestCase):     def test_to_dict(self):         """         Simple test that check...

[View in documentation](test_fbgemm_fp8.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...FbgemmFp8Config, OPTForCausalLM from transformers.testing_utils import (     backend_empty_cache,     require_acc...

[View in documentation](test_fbgemm_fp8.py_docs.md)

### `to_dict`

Occurrences: 1

Context: ...ig()         config_to_dict = quantization_config.to_dict()          for key in config_to_dict:            ...

[View in documentation](test_fbgemm_fp8.py_docs.md)

### `torch`

Occurrences: 4

Context: ...h_available   if is_torch_available():     import torch  if is_accelerate_available():     from accelerat...

[View in documentation](test_fbgemm_fp8.py_docs.md)

### `torch_device`

Occurrences: 8

Context: ...h_gpu,     require_torch_multi_gpu,     slow,     torch_device, ) from transformers.utils import is_accelerate_a...

[View in documentation](test_fbgemm_fp8.py_docs.md)

### `transformers`

Occurrences: 6

Context: ...  import gc import tempfile import unittest  from transformers import AutoConfig, AutoModelForCausalLM, AutoToke...

[View in documentation](test_fbgemm_fp8.py_docs.md)

### `transformers.integrations`

Occurrences: 3

Context: ...been converted properly         """          from transformers.integrations import FbgemmFp8Linear, replace_with_fbgemm_fp8_l...

[View in documentation](test_fbgemm_fp8.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...toTokenizer, FbgemmFp8Config, OPTForCausalLM from transformers.testing_utils import (     backend_empty_cache,     require_acc...

[View in documentation](test_fbgemm_fp8.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...rch_multi_gpu,     slow,     torch_device, ) from transformers.utils import is_accelerate_available, is_torch_availabl...

[View in documentation](test_fbgemm_fp8.py_docs.md)

### `unittest`

Occurrences: 4

Context: ...er the License.  import gc import tempfile import unittest  from transformers import AutoConfig, AutoModelFo...

[View in documentation](test_fbgemm_fp8.py_docs.md)

