# Keywords: test_fp_quant.py

**File**: `tests/quantization/fp_quant_integration/test_fp_quant.py`
**Keywords extracted**: 57

---

## Keyword Index

### `AutoModelForCausalLM`

Occurrences: 5

Context: ...empfile import unittest  from transformers import AutoModelForCausalLM, AutoTokenizer, FPQuantConfig from transformers.t...

[View in documentation](test_fp_quant.py_docs.md)

### `AutoTokenizer`

Occurrences: 2

Context: ...t  from transformers import AutoModelForCausalLM, AutoTokenizer, FPQuantConfig from transformers.testing_utils im...

[View in documentation](test_fp_quant.py_docs.md)

### `FPQuantBaseTest`

Occurrences: 7

Context: ...rator @require_fp_quant @require_accelerate class FPQuantBaseTest(unittest.TestCase):     model_name = "unsloth/Lla...

[View in documentation](test_fp_quant.py_docs.md)

### `FPQuantConfigTest`

Occurrences: 1

Context: ...orch_device, )   @require_torch_accelerator class FPQuantConfigTest(unittest.TestCase):     def test_to_dict(self):  ...

[View in documentation](test_fp_quant.py_docs.md)

### `FPQuantMXFP4GS128Test`

Occurrences: 1

Context: ...seudoquantization=False)   @require_qutlass class FPQuantMXFP4GS128Test(FPQuantBaseTest):     @classmethod     def getQua...

[View in documentation](test_fp_quant.py_docs.md)

### `FPQuantMXFP4PseudoquantTest`

Occurrences: 1

Context: ...ecial_tokens=True), self.EXPECTED_OUTPUT)   class FPQuantMXFP4PseudoquantTest(FPQuantBaseTest):     @classmethod     def getQua...

[View in documentation](test_fp_quant.py_docs.md)

### `FPQuantMXFP4Test`

Occurrences: 1

Context: ...pseudoquantization=True)   @require_qutlass class FPQuantMXFP4Test(FPQuantBaseTest):     @classmethod     def getQua...

[View in documentation](test_fp_quant.py_docs.md)

### `FPQuantNVFP4GS128Test`

Occurrences: 1

Context: ...hadamard_group_size=128)   @require_qutlass class FPQuantNVFP4GS128Test(FPQuantBaseTest):     @classmethod     def getQua...

[View in documentation](test_fp_quant.py_docs.md)

### `FPQuantNVFP4PseudoquantTest`

Occurrences: 1

Context: ...d_dtype="mxfp4", pseudoquantization=True)   class FPQuantNVFP4PseudoquantTest(FPQuantBaseTest):     @classmethod     def getQua...

[View in documentation](test_fp_quant.py_docs.md)

### `FPQuantNVFP4Test`

Occurrences: 1

Context: ...seudoquantization=False)   @require_qutlass class FPQuantNVFP4Test(FPQuantBaseTest):     @classmethod     def getQua...

[View in documentation](test_fp_quant.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2025 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_fp_quant.py_docs.md)

### `TemporaryDirectory`

Occurrences: 2

Context: ...aved and loaded         """         with tempfile.TemporaryDirectory() as tmpdirname:             self.quantized_model...

[View in documentation](test_fp_quant.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...orch_accelerator class FPQuantConfigTest(unittest.TestCase):     def test_to_dict(self):         """        ...

[View in documentation](test_fp_quant.py_docs.md)

### `backend_empty_cache`

Occurrences: 2

Context: ...nfig from transformers.testing_utils import (     backend_empty_cache,     require_accelerate,     require_fp_quant,   ...

[View in documentation](test_fp_quant.py_docs.md)

### `config_to_dict`

Occurrences: 3

Context: ...    quantization_config = FPQuantConfig()         config_to_dict = quantization_config.to_dict()          for key ...

[View in documentation](test_fp_quant.py_docs.md)

### `device_map`

Occurrences: 7

Context: ...ens = 4      EXPECTED_OUTPUT = "1 2 3 4 5 6"      device_map = torch_device      @classmethod     def getQuant...

[View in documentation](test_fp_quant.py_docs.md)

### `embed_tokens`

Occurrences: 1

Context: ...  """         dict = {"modules_to_not_convert": ["embed_tokens", "lm_head"], "quant_method": "fp_quant"}        ...

[View in documentation](test_fp_quant.py_docs.md)

### `forward_dtype`

Occurrences: 6

Context: ...tizationConfig(cls):         return FPQuantConfig(forward_dtype="mxfp4", pseudoquantization=True)   class FPQuant...

[View in documentation](test_fp_quant.py_docs.md)

### `fp_quant`

Occurrences: 1

Context: ...t": ["embed_tokens", "lm_head"], "quant_method": "fp_quant"}         quantization_config = FPQuantConfig.fro...

[View in documentation](test_fp_quant.py_docs.md)

### `from_dict`

Occurrences: 1

Context: ...ant"}         quantization_config = FPQuantConfig.from_dict(dict)          self.assertEqual(dict["modules_to_...

[View in documentation](test_fp_quant.py_docs.md)

### `from_pretrained`

Occurrences: 5

Context: ...ionConfig()         cls.tokenizer = AutoTokenizer.from_pretrained(cls.model_name)         cls.quantized_model = Aut...

[View in documentation](test_fp_quant.py_docs.md)

### `getQuantizationConfig`

Occurrences: 8

Context: ...vice_map = torch_device      @classmethod     def getQuantizationConfig(cls):         unittest.skip("Subclass must implem...

[View in documentation](test_fp_quant.py_docs.md)

### `hadamard_group_size`

Occurrences: 2

Context: ...(forward_dtype="mxfp4", pseudoquantization=False, hadamard_group_size=128)   @require_qutlass class FPQuantNVFP4GS128Te...

[View in documentation](test_fp_quant.py_docs.md)

### `hf_device_map`

Occurrences: 2

Context: ...    )         self.assertTrue(set(quantized_model.hf_device_map.values()) == {0, 1})          output = quantized_...

[View in documentation](test_fp_quant.py_docs.md)

### `input_ids`

Occurrences: 8

Context: ...zed model is working properly         """         input_ids = self.tokenizer(self.input_text, return_tensors=...

[View in documentation](test_fp_quant.py_docs.md)

### `input_text`

Occurrences: 5

Context: ...se):     model_name = "unsloth/Llama-3.2-1B"      input_text = "1 2 3 4"     max_new_tokens = 4      EXPECTED_...

[View in documentation](test_fp_quant.py_docs.md)

### `lm_head`

Occurrences: 1

Context: ...ct = {"modules_to_not_convert": ["embed_tokens", "lm_head"], "quant_method": "fp_quant"}         quantizati...

[View in documentation](test_fp_quant.py_docs.md)

### `max_new_tokens`

Occurrences: 9

Context: ...oth/Llama-3.2-1B"      input_text = "1 2 3 4"     max_new_tokens = 4      EXPECTED_OUTPUT = "1 2 3 4 5 6"      dev...

[View in documentation](test_fp_quant.py_docs.md)

### `model_name`

Occurrences: 4

Context: ...ate class FPQuantBaseTest(unittest.TestCase):     model_name = "unsloth/Llama-3.2-1B"      input_text = "1 2 3...

[View in documentation](test_fp_quant.py_docs.md)

### `modules_to_not_convert`

Occurrences: 3

Context: ...the same as the dict         """         dict = {"modules_to_not_convert": ["embed_tokens", "lm_head"], "quant_method": "f...

[View in documentation](test_fp_quant.py_docs.md)

### `must`

Occurrences: 1

Context: ...ationConfig(cls):         unittest.skip("Subclass must implement this method")      # called only once f...

[View in documentation](test_fp_quant.py_docs.md)

### `quant_method`

Occurrences: 3

Context: ...es_to_not_convert": ["embed_tokens", "lm_head"], "quant_method": "fp_quant"}         quantization_config = FPQua...

[View in documentation](test_fp_quant.py_docs.md)

### `quantization_config`

Occurrences: 11

Context: ...the same as the config object         """         quantization_config = FPQuantConfig()         config_to_dict = quanti...

[View in documentation](test_fp_quant.py_docs.md)

### `quantized_model`

Occurrences: 7

Context: ...nizer.from_pretrained(cls.model_name)         cls.quantized_model = AutoModelForCausalLM.from_pretrained(          ...

[View in documentation](test_fp_quant.py_docs.md)

### `require_accelerate`

Occurrences: 2

Context: ...sting_utils import (     backend_empty_cache,     require_accelerate,     require_fp_quant,     require_qutlass,     r...

[View in documentation](test_fp_quant.py_docs.md)

### `require_fp_quant`

Occurrences: 2

Context: ... backend_empty_cache,     require_accelerate,     require_fp_quant,     require_qutlass,     require_torch_accelerat...

[View in documentation](test_fp_quant.py_docs.md)

### `require_qutlass`

Occurrences: 5

Context: ...    require_accelerate,     require_fp_quant,     require_qutlass,     require_torch_accelerator,     require_torch...

[View in documentation](test_fp_quant.py_docs.md)

### `require_torch_accelerator`

Occurrences: 3

Context: ...e,     require_fp_quant,     require_qutlass,     require_torch_accelerator,     require_torch_multi_accelerator,     slow,  ...

[View in documentation](test_fp_quant.py_docs.md)

### `require_torch_multi_accelerator`

Occurrences: 3

Context: ...quire_qutlass,     require_torch_accelerator,     require_torch_multi_accelerator,     slow,     torch_device, )   @require_torch_a...

[View in documentation](test_fp_quant.py_docs.md)

### `return_tensors`

Occurrences: 4

Context: ...      input_ids = self.tokenizer(self.input_text, return_tensors="pt").to(torch_device)          output = self.qua...

[View in documentation](test_fp_quant.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...) as tmpdirname:             self.quantized_model.save_pretrained(tmpdirname)              model = AutoModelForCaus...

[View in documentation](test_fp_quant.py_docs.md)

### `setUpClass`

Occurrences: 1

Context: ...r all test in this class     @classmethod     def setUpClass(cls):         """         Setup quantized model  ...

[View in documentation](test_fp_quant.py_docs.md)

### `skip_special_tokens`

Occurrences: 4

Context: ...self.assertEqual(self.tokenizer.decode(output[0], skip_special_tokens=True), self.EXPECTED_OUTPUT)      def test_save_p...

[View in documentation](test_fp_quant.py_docs.md)

### `tearDown`

Occurrences: 1

Context: ...config=cls.quantization_config         )      def tearDown(self):         gc.collect()         backend_empty...

[View in documentation](test_fp_quant.py_docs.md)

### `tempfile`

Occurrences: 3

Context: ... limitations under the License.  import gc import tempfile import unittest  from transformers import AutoMod...

[View in documentation](test_fp_quant.py_docs.md)

### `test_from_dict`

Occurrences: 1

Context: ...ation_config, key), config_to_dict[key])      def test_from_dict(self):         """         Simple test that check...

[View in documentation](test_fp_quant.py_docs.md)

### `test_quantized_model`

Occurrences: 1

Context: ...cache(torch_device)         gc.collect()      def test_quantized_model(self):         """         Simple test that check...

[View in documentation](test_fp_quant.py_docs.md)

### `test_quantized_model_multi_accelerator`

Occurrences: 1

Context: ...UT)      @require_torch_multi_accelerator     def test_quantized_model_multi_accelerator(self):         """         Simple test that check...

[View in documentation](test_fp_quant.py_docs.md)

### `test_save_pretrained`

Occurrences: 1

Context: ...cial_tokens=True), self.EXPECTED_OUTPUT)      def test_save_pretrained(self):         """         Simple test that check...

[View in documentation](test_fp_quant.py_docs.md)

### `test_save_pretrained_multi_accelerator`

Occurrences: 1

Context: ...UT)      @require_torch_multi_accelerator     def test_save_pretrained_multi_accelerator(self):         """         Simple test that check...

[View in documentation](test_fp_quant.py_docs.md)

### `test_to_dict`

Occurrences: 1

Context: ...ass FPQuantConfigTest(unittest.TestCase):     def test_to_dict(self):         """         Simple test that check...

[View in documentation](test_fp_quant.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...M, AutoTokenizer, FPQuantConfig from transformers.testing_utils import (     backend_empty_cache,     require_acc...

[View in documentation](test_fp_quant.py_docs.md)

### `to_dict`

Occurrences: 1

Context: ...ig()         config_to_dict = quantization_config.to_dict()          for key in config_to_dict:            ...

[View in documentation](test_fp_quant.py_docs.md)

### `torch_device`

Occurrences: 7

Context: ...   require_torch_multi_accelerator,     slow,     torch_device, )   @require_torch_accelerator class FPQuantConf...

[View in documentation](test_fp_quant.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...  import gc import tempfile import unittest  from transformers import AutoModelForCausalLM, AutoTokenizer, FPQua...

[View in documentation](test_fp_quant.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...delForCausalLM, AutoTokenizer, FPQuantConfig from transformers.testing_utils import (     backend_empty_cache,     require_acc...

[View in documentation](test_fp_quant.py_docs.md)

### `unittest`

Occurrences: 4

Context: ...er the License.  import gc import tempfile import unittest  from transformers import AutoModelForCausalLM, A...

[View in documentation](test_fp_quant.py_docs.md)

