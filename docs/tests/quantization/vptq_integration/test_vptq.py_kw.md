# Keywords: test_vptq.py

**File**: `tests/quantization/vptq_integration/test_vptq.py`
**Keywords extracted**: 80

---

## Keyword Index

### `AutoConfig`

Occurrences: 2

Context: ...empfile import unittest  from transformers import AutoConfig, AutoModelForCausalLM, AutoTokenizer, VptqConfig ...

[View in documentation](test_vptq.py_docs.md)

### `AutoTokenizer`

Occurrences: 2

Context: ...sformers import AutoConfig, AutoModelForCausalLM, AutoTokenizer, VptqConfig from transformers.testing_utils impor...

[View in documentation](test_vptq.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_vptq.py_docs.md)

### `TemporaryDirectory`

Occurrences: 1

Context: ...aved and loaded         """         with tempfile.TemporaryDirectory() as tmpdirname:             self.quantized_model...

[View in documentation](test_vptq.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...nit_empty_weights   class VptqConfigTest(unittest.TestCase):     def test_to_dict(self):         """        ...

[View in documentation](test_vptq.py_docs.md)

### `VQuantLinear`

Occurrences: 3

Context: ...ted properly         """         from vptq import VQuantLinear          from transformers.integrations import re...

[View in documentation](test_vptq.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...ig = VptqConfig()          with self.assertRaises(ValueError):             _ = AutoModelForCausalLM.from_pretr...

[View in documentation](test_vptq.py_docs.md)

### `VptqConfig`

Occurrences: 5

Context: ... AutoConfig, AutoModelForCausalLM, AutoTokenizer, VptqConfig from transformers.testing_utils import (     back...

[View in documentation](test_vptq.py_docs.md)

### `VptqConfigTest`

Occurrences: 1

Context: ...from accelerate import init_empty_weights   class VptqConfigTest(unittest.TestCase):     def test_to_dict(self):  ...

[View in documentation](test_vptq.py_docs.md)

### `VptqTest`

Occurrences: 1

Context: ...torch_gpu @require_vptq @require_accelerate class VptqTest(unittest.TestCase):     model_name = "VPTQ-commun...

[View in documentation](test_vptq.py_docs.md)

### `accelerate`

Occurrences: 1

Context: ...ort torch  if is_accelerate_available():     from accelerate import init_empty_weights   class VptqConfigTest(...

[View in documentation](test_vptq.py_docs.md)

### `backend_empty_cache`

Occurrences: 2

Context: ...nfig from transformers.testing_utils import (     backend_empty_cache,     require_accelerate,     require_torch_gpu,  ...

[View in documentation](test_vptq.py_docs.md)

### `config_for_layers`

Occurrences: 2

Context: ... = value         quantization_config = VptqConfig(config_for_layers=layer_configs, shared_layer_config=shared_layer_c...

[View in documentation](test_vptq.py_docs.md)

### `device_map`

Occurrences: 6

Context: ...rking as a marketing specialist for a small"      device_map = "cuda"      # called only once for all test in ...

[View in documentation](test_vptq.py_docs.md)

### `do_sample`

Occurrences: 3

Context: ...(**input_ids, max_new_tokens=self.max_new_tokens, do_sample=False)         self.assertEqual(self.tokenizer.de...

[View in documentation](test_vptq.py_docs.md)

### `enable_norm`

Occurrences: 1

Context: ...  "fc2",         ]         value = {             "enable_norm": True,             "enable_perm": True,         ...

[View in documentation](test_vptq.py_docs.md)

### `enable_perm`

Occurrences: 1

Context: ...= {             "enable_norm": True,             "enable_perm": True,             "group_num": 1,             "...

[View in documentation](test_vptq.py_docs.md)

### `from_config`

Occurrences: 2

Context: ...ights():             model = AutoModelForCausalLM.from_config(config)          nb_linears = 0         for modul...

[View in documentation](test_vptq.py_docs.md)

### `from_pretrained`

Occurrences: 6

Context: ...        """         cls.tokenizer = AutoTokenizer.from_pretrained(cls.model_name)         cls.quantized_model = Aut...

[View in documentation](test_vptq.py_docs.md)

### `group_num`

Occurrences: 1

Context: ...ue,             "enable_perm": True,             "group_num": 1,             "group_size": 128,             "...

[View in documentation](test_vptq.py_docs.md)

### `group_size`

Occurrences: 1

Context: ...": True,             "group_num": 1,             "group_size": 128,             "indices_as_float": False,    ...

[View in documentation](test_vptq.py_docs.md)

### `hf_device_map`

Occurrences: 1

Context: ...to")          self.assertTrue(set(quantized_model.hf_device_map.values()) == {0, 1})          output = quantized_...

[View in documentation](test_vptq.py_docs.md)

### `indices_as_float`

Occurrences: 1

Context: ...": 1,             "group_size": 128,             "indices_as_float": False,             "num_centroids": [-1, 128], ...

[View in documentation](test_vptq.py_docs.md)

### `init_empty_weights`

Occurrences: 3

Context: ...ccelerate_available():     from accelerate import init_empty_weights   class VptqConfigTest(unittest.TestCase):     de...

[View in documentation](test_vptq.py_docs.md)

### `input_ids`

Occurrences: 6

Context: ...zed model is working properly         """         input_ids = self.tokenizer(self.input_text, return_tensors=...

[View in documentation](test_vptq.py_docs.md)

### `input_text`

Occurrences: 4

Context: ...-Llama-3.1-8B-Instruct-v12-k65536-4096-woft"      input_text = "Hello my name is"     max_new_tokens = 32     ...

[View in documentation](test_vptq.py_docs.md)

### `is_accelerate_available`

Occurrences: 2

Context: ...   torch_device, ) from transformers.utils import is_accelerate_available, is_torch_available   if is_torch_available():   ...

[View in documentation](test_vptq.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...ransformers.utils import is_accelerate_available, is_torch_available   if is_torch_available():     import torch  if i...

[View in documentation](test_vptq.py_docs.md)

### `k_proj`

Occurrences: 1

Context: ...     names = [             "q_proj",             "k_proj",             "v_proj",             "out_proj",  ...

[View in documentation](test_vptq.py_docs.md)

### `layer_configs`

Occurrences: 5

Context: ...t.append(f"model.decoder.layers.{i}.fc1")         layer_configs = {}         layer_configs["model.decoder.project...

[View in documentation](test_vptq.py_docs.md)

### `layer_idx`

Occurrences: 1

Context: ...r += 1         # 25 comes from 24 decoder.layers.{layer_idx}.fc1         # and the last lm_head         self....

[View in documentation](test_vptq.py_docs.md)

### `linear_weights_not_to_quantize`

Occurrences: 1

Context: ...linears - 1, nb_vptq_linear)          # Try with `linear_weights_not_to_quantize`         with init_empty_weights():             m...

[View in documentation](test_vptq.py_docs.md)

### `lm_head`

Occurrences: 2

Context: ...f5e6b58ee3c5")         modules_to_not_convert = ["lm_head"]         names = [             "q_proj",        ...

[View in documentation](test_vptq.py_docs.md)

### `max_new_tokens`

Occurrences: 7

Context: ...96-woft"      input_text = "Hello my name is"     max_new_tokens = 32      EXPECTED_OUTPUT = "Hello my name is Sar...

[View in documentation](test_vptq.py_docs.md)

### `model_id`

Occurrences: 4

Context: ...   def test_raise_if_non_quantized(self):         model_id = "facebook/opt-125m"         quantization_config...

[View in documentation](test_vptq.py_docs.md)

### `model_name`

Occurrences: 4

Context: ...accelerate class VptqTest(unittest.TestCase):     model_name = "VPTQ-community/Meta-Llama-3.1-8B-Instruct-v12-...

[View in documentation](test_vptq.py_docs.md)

### `modules_to_not_convert`

Occurrences: 4

Context: ...b32f77e905cccbca1d970436fb0f5e6b58ee3c5")         modules_to_not_convert = ["lm_head"]         names = [             "q_pr...

[View in documentation](test_vptq.py_docs.md)

### `nb_linears`

Occurrences: 4

Context: ...AutoModelForCausalLM.from_config(config)          nb_linears = 0         for module in model.modules():       ...

[View in documentation](test_vptq.py_docs.md)

### `nb_vptq_linear`

Occurrences: 6

Context: ... quantization_config=quantization_config)         nb_vptq_linear = 0         for module in model.modules():       ...

[View in documentation](test_vptq.py_docs.md)

### `num_centroids`

Occurrences: 1

Context: ...          "indices_as_float": False,             "num_centroids": [-1, 128],             "num_res_centroids": [-1...

[View in documentation](test_vptq.py_docs.md)

### `num_res_centroids`

Occurrences: 1

Context: ...         "num_centroids": [-1, 128],             "num_res_centroids": [-1, 128],             "outlier_size": 0,      ...

[View in documentation](test_vptq.py_docs.md)

### `out_proj`

Occurrences: 1

Context: ...     "k_proj",             "v_proj",             "out_proj",             "fc1",             "fc2",         ]...

[View in documentation](test_vptq.py_docs.md)

### `outlier_size`

Occurrences: 1

Context: ...     "num_res_centroids": [-1, 128],             "outlier_size": 0,             "vector_lens": [-1, 12],        ...

[View in documentation](test_vptq.py_docs.md)

### `project_in`

Occurrences: 1

Context: ...ut"] = value         layer_configs["model.decoder.project_in"] = value         quantization_config = VptqConfi...

[View in documentation](test_vptq.py_docs.md)

### `project_out`

Occurrences: 1

Context: ...configs = {}         layer_configs["model.decoder.project_out"] = value         layer_configs["model.decoder.pr...

[View in documentation](test_vptq.py_docs.md)

### `q_proj`

Occurrences: 1

Context: ...vert = ["lm_head"]         names = [             "q_proj",             "k_proj",             "v_proj",    ...

[View in documentation](test_vptq.py_docs.md)

### `quant_method`

Occurrences: 2

Context: ...ict()          self.assertEqual(vptq_orig_config["quant_method"], quantization_config.quant_method)   @slow @req...

[View in documentation](test_vptq.py_docs.md)

### `quantization_config`

Occurrences: 12

Context: ...config format is properly set         """         quantization_config = VptqConfig()         vptq_orig_config = quantiz...

[View in documentation](test_vptq.py_docs.md)

### `quantized_model`

Occurrences: 6

Context: ...nizer.from_pretrained(cls.model_name)         cls.quantized_model = AutoModelForCausalLM.from_pretrained(          ...

[View in documentation](test_vptq.py_docs.md)

### `replace_with_vptq_linear`

Occurrences: 3

Context: ...ar          from transformers.integrations import replace_with_vptq_linear          model_id = "facebook/opt-350m"         c...

[View in documentation](test_vptq.py_docs.md)

### `require_accelerate`

Occurrences: 2

Context: ...sting_utils import (     backend_empty_cache,     require_accelerate,     require_torch_gpu,     require_torch_multi_g...

[View in documentation](test_vptq.py_docs.md)

### `require_torch_gpu`

Occurrences: 2

Context: ... backend_empty_cache,     require_accelerate,     require_torch_gpu,     require_torch_multi_gpu,     require_vptq,  ...

[View in documentation](test_vptq.py_docs.md)

### `require_torch_multi_gpu`

Occurrences: 2

Context: ...   require_accelerate,     require_torch_gpu,     require_torch_multi_gpu,     require_vptq,     slow,     torch_device, ) ...

[View in documentation](test_vptq.py_docs.md)

### `require_vptq`

Occurrences: 2

Context: ...quire_torch_gpu,     require_torch_multi_gpu,     require_vptq,     slow,     torch_device, ) from transformers....

[View in documentation](test_vptq.py_docs.md)

### `return_tensors`

Occurrences: 3

Context: ...      input_ids = self.tokenizer(self.input_text, return_tensors="pt").to(torch_device)          output = self.qua...

[View in documentation](test_vptq.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ...) as tmpdirname:             self.quantized_model.save_pretrained(tmpdirname)             model = AutoModelForCausa...

[View in documentation](test_vptq.py_docs.md)

### `setUpClass`

Occurrences: 1

Context: ...r all test in this class     @classmethod     def setUpClass(cls):         """         Setup quantized model  ...

[View in documentation](test_vptq.py_docs.md)

### `shared_layer_config`

Occurrences: 6

Context: ...       "vector_lens": [-1, 12],         }         shared_layer_config = {}         for name in names:             share...

[View in documentation](test_vptq.py_docs.md)

### `skip_special_tokens`

Occurrences: 3

Context: ...self.assertEqual(self.tokenizer.decode(output[0], skip_special_tokens=True), self.EXPECTED_OUTPUT)      def test_raise_...

[View in documentation](test_vptq.py_docs.md)

### `tearDown`

Occurrences: 1

Context: ...    device_map=cls.device_map,         )      def tearDown(self):         gc.collect()         backend_empty...

[View in documentation](test_vptq.py_docs.md)

### `tempfile`

Occurrences: 2

Context: ... limitations under the License.  import gc import tempfile import unittest  from transformers import AutoCon...

[View in documentation](test_vptq.py_docs.md)

### `test_quantized_model`

Occurrences: 1

Context: ...cache(torch_device)         gc.collect()      def test_quantized_model(self):         """         Simple test that check...

[View in documentation](test_vptq.py_docs.md)

### `test_quantized_model_conversion`

Occurrences: 1

Context: ...cial_tokens=True), self.EXPECTED_OUTPUT)      def test_quantized_model_conversion(self):         """         Simple test that check...

[View in documentation](test_vptq.py_docs.md)

### `test_quantized_model_multi_gpu`

Occurrences: 1

Context: ...TED_OUTPUT)      @require_torch_multi_gpu     def test_quantized_model_multi_gpu(self):         """         Simple test that check...

[View in documentation](test_vptq.py_docs.md)

### `test_raise_if_non_quantized`

Occurrences: 1

Context: ...cial_tokens=True), self.EXPECTED_OUTPUT)      def test_raise_if_non_quantized(self):         model_id = "facebook/opt-125m"    ...

[View in documentation](test_vptq.py_docs.md)

### `test_save_pretrained`

Occurrences: 1

Context: ...quantization_config=quantization_config)      def test_save_pretrained(self):         """         Simple test that check...

[View in documentation](test_vptq.py_docs.md)

### `test_to_dict`

Occurrences: 1

Context: ... class VptqConfigTest(unittest.TestCase):     def test_to_dict(self):         """         Makes sure the config ...

[View in documentation](test_vptq.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...alLM, AutoTokenizer, VptqConfig from transformers.testing_utils import (     backend_empty_cache,     require_acc...

[View in documentation](test_vptq.py_docs.md)

### `to_dict`

Occurrences: 1

Context: ...()         vptq_orig_config = quantization_config.to_dict()          self.assertEqual(vptq_orig_config["qua...

[View in documentation](test_vptq.py_docs.md)

### `torch`

Occurrences: 2

Context: ...h_available   if is_torch_available():     import torch  if is_accelerate_available():     from accelerat...

[View in documentation](test_vptq.py_docs.md)

### `torch_device`

Occurrences: 5

Context: ..._torch_multi_gpu,     require_vptq,     slow,     torch_device, ) from transformers.utils import is_accelerate_a...

[View in documentation](test_vptq.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...  import gc import tempfile import unittest  from transformers import AutoConfig, AutoModelForCausalLM, AutoToke...

[View in documentation](test_vptq.py_docs.md)

### `transformers.integrations`

Occurrences: 1

Context: ...      from vptq import VQuantLinear          from transformers.integrations import replace_with_vptq_linear          model_id...

[View in documentation](test_vptq.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...oModelForCausalLM, AutoTokenizer, VptqConfig from transformers.testing_utils import (     backend_empty_cache,     require_acc...

[View in documentation](test_vptq.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ... require_vptq,     slow,     torch_device, ) from transformers.utils import is_accelerate_available, is_torch_availabl...

[View in documentation](test_vptq.py_docs.md)

### `unittest`

Occurrences: 3

Context: ...er the License.  import gc import tempfile import unittest  from transformers import AutoConfig, AutoModelFo...

[View in documentation](test_vptq.py_docs.md)

### `v_proj`

Occurrences: 1

Context: ...     "q_proj",             "k_proj",             "v_proj",             "out_proj",             "fc1",     ...

[View in documentation](test_vptq.py_docs.md)

### `vector_lens`

Occurrences: 1

Context: ...128],             "outlier_size": 0,             "vector_lens": [-1, 12],         }         shared_layer_config...

[View in documentation](test_vptq.py_docs.md)

### `vptq`

Occurrences: 1

Context: ... been converted properly         """         from vptq import VQuantLinear          from transformers.in...

[View in documentation](test_vptq.py_docs.md)

### `vptq_orig_config`

Occurrences: 2

Context: ...       quantization_config = VptqConfig()         vptq_orig_config = quantization_config.to_dict()          self.ass...

[View in documentation](test_vptq.py_docs.md)

