# Keywords: test_eetq.py

**File**: `tests/quantization/eetq_integration/test_eetq.py`
**Keywords extracted**: 58

---

## Keyword Index

### `AutoConfig`

Occurrences: 2

Context: ...empfile import unittest  from transformers import AutoConfig, AutoModelForCausalLM, AutoTokenizer, EetqConfig,...

[View in documentation](test_eetq.py_docs.md)

### `AutoTokenizer`

Occurrences: 2

Context: ...sformers import AutoConfig, AutoModelForCausalLM, AutoTokenizer, EetqConfig, OPTForCausalLM from transformers.tes...

[View in documentation](test_eetq.py_docs.md)

### `EetqConfig`

Occurrences: 7

Context: ... AutoConfig, AutoModelForCausalLM, AutoTokenizer, EetqConfig, OPTForCausalLM from transformers.testing_utils i...

[View in documentation](test_eetq.py_docs.md)

### `EetqConfigTest`

Occurrences: 1

Context: ...ort init_empty_weights   @require_torch_gpu class EetqConfigTest(unittest.TestCase):     def test_to_dict(self):  ...

[View in documentation](test_eetq.py_docs.md)

### `EetqLinear`

Occurrences: 3

Context: ...ted properly         """         from eetq import EetqLinear          from transformers.integrations import re...

[View in documentation](test_eetq.py_docs.md)

### `EetqTest`

Occurrences: 1

Context: ...torch_gpu @require_eetq @require_accelerate class EetqTest(unittest.TestCase):     model_name = "facebook/op...

[View in documentation](test_eetq.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_eetq.py_docs.md)

### `TemporaryDirectory`

Occurrences: 1

Context: ...aved and loaded         """         with tempfile.TemporaryDirectory() as tmpdirname:             self.quantized_model...

[View in documentation](test_eetq.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ... @require_torch_gpu class EetqConfigTest(unittest.TestCase):     def test_to_dict(self):         """        ...

[View in documentation](test_eetq.py_docs.md)

### `accelerate`

Occurrences: 1

Context: ...ort torch  if is_accelerate_available():     from accelerate import init_empty_weights   @require_torch_gpu cl...

[View in documentation](test_eetq.py_docs.md)

### `backend_empty_cache`

Occurrences: 2

Context: ...alLM from transformers.testing_utils import (     backend_empty_cache,     require_accelerate,     require_eetq,     re...

[View in documentation](test_eetq.py_docs.md)

### `config_to_dict`

Occurrences: 3

Context: ...       quantization_config = EetqConfig()         config_to_dict = quantization_config.to_dict()          for key ...

[View in documentation](test_eetq.py_docs.md)

### `device_map`

Occurrences: 6

Context: ...for dinner?\nI'm having a steak and a salad"      device_map = "cuda"      # called only once for all test in ...

[View in documentation](test_eetq.py_docs.md)

### `eetq`

Occurrences: 2

Context: ...ot_convert": ["lm_head.weight"], "quant_method": "eetq", "weights": "int8"}         quantization_config ...

[View in documentation](test_eetq.py_docs.md)

### `from_dict`

Occurrences: 1

Context: ... "int8"}         quantization_config = EetqConfig.from_dict(dict)          self.assertEqual(dict["modules_to_...

[View in documentation](test_eetq.py_docs.md)

### `from_pretrained`

Occurrences: 5

Context: ...hts="int8")         cls.tokenizer = AutoTokenizer.from_pretrained(cls.model_name)         cls.quantized_model = Aut...

[View in documentation](test_eetq.py_docs.md)

### `hf_device_map`

Occurrences: 1

Context: ...    )         self.assertTrue(set(quantized_model.hf_device_map.values()) == {0, 1})          output = quantized_...

[View in documentation](test_eetq.py_docs.md)

### `init_empty_weights`

Occurrences: 3

Context: ...ccelerate_available():     from accelerate import init_empty_weights   @require_torch_gpu class EetqConfigTest(unittes...

[View in documentation](test_eetq.py_docs.md)

### `input_ids`

Occurrences: 6

Context: ...zed model is working properly         """         input_ids = self.tokenizer(self.input_text, return_tensors=...

[View in documentation](test_eetq.py_docs.md)

### `input_text`

Occurrences: 4

Context: ...tCase):     model_name = "facebook/opt-350m"      input_text = "What are we having for dinner?"     max_new_to...

[View in documentation](test_eetq.py_docs.md)

### `is_accelerate_available`

Occurrences: 2

Context: ...   torch_device, ) from transformers.utils import is_accelerate_available, is_torch_available   if is_torch_available():   ...

[View in documentation](test_eetq.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...ransformers.utils import is_accelerate_available, is_torch_available   if is_torch_available():     import torch  if i...

[View in documentation](test_eetq.py_docs.md)

### `lm_head`

Occurrences: 2

Context: ...  """         dict = {"modules_to_not_convert": ["lm_head.weight"], "quant_method": "eetq", "weights": "int...

[View in documentation](test_eetq.py_docs.md)

### `max_new_tokens`

Occurrences: 7

Context: ...input_text = "What are we having for dinner?"     max_new_tokens = 9      EXPECTED_OUTPUT = "What are we having fo...

[View in documentation](test_eetq.py_docs.md)

### `model_id`

Occurrences: 2

Context: ...grations import replace_with_eetq_linear          model_id = "facebook/opt-350m"         config = AutoConfig...

[View in documentation](test_eetq.py_docs.md)

### `model_name`

Occurrences: 4

Context: ...accelerate class EetqTest(unittest.TestCase):     model_name = "facebook/opt-350m"      input_text = "What are...

[View in documentation](test_eetq.py_docs.md)

### `modules_to_not_convert`

Occurrences: 5

Context: ...the same as the dict         """         dict = {"modules_to_not_convert": ["lm_head.weight"], "quant_method": "eetq", "we...

[View in documentation](test_eetq.py_docs.md)

### `nb_eetq_linear`

Occurrences: 6

Context: ... quantization_config=quantization_config)         nb_eetq_linear = 0         for module in model.modules():       ...

[View in documentation](test_eetq.py_docs.md)

### `nb_linears`

Occurrences: 4

Context: ...          model = OPTForCausalLM(config)          nb_linears = 0         for module in model.modules():       ...

[View in documentation](test_eetq.py_docs.md)

### `quant_method`

Occurrences: 3

Context: ...= {"modules_to_not_convert": ["lm_head.weight"], "quant_method": "eetq", "weights": "int8"}         quantization...

[View in documentation](test_eetq.py_docs.md)

### `quantization_config`

Occurrences: 19

Context: ...the same as the config object         """         quantization_config = EetqConfig()         config_to_dict = quantizat...

[View in documentation](test_eetq.py_docs.md)

### `quantized_model`

Occurrences: 6

Context: ...nizer.from_pretrained(cls.model_name)         cls.quantized_model = AutoModelForCausalLM.from_pretrained(          ...

[View in documentation](test_eetq.py_docs.md)

### `replace_with_eetq_linear`

Occurrences: 3

Context: ...ar          from transformers.integrations import replace_with_eetq_linear          model_id = "facebook/opt-350m"         c...

[View in documentation](test_eetq.py_docs.md)

### `require_accelerate`

Occurrences: 2

Context: ...sting_utils import (     backend_empty_cache,     require_accelerate,     require_eetq,     require_torch_gpu,     req...

[View in documentation](test_eetq.py_docs.md)

### `require_eetq`

Occurrences: 2

Context: ... backend_empty_cache,     require_accelerate,     require_eetq,     require_torch_gpu,     require_torch_multi_g...

[View in documentation](test_eetq.py_docs.md)

### `require_torch_gpu`

Occurrences: 3

Context: ...he,     require_accelerate,     require_eetq,     require_torch_gpu,     require_torch_multi_gpu,     slow,     torch...

[View in documentation](test_eetq.py_docs.md)

### `require_torch_multi_gpu`

Occurrences: 2

Context: ...ate,     require_eetq,     require_torch_gpu,     require_torch_multi_gpu,     slow,     torch_device, ) from transformers....

[View in documentation](test_eetq.py_docs.md)

### `return_tensors`

Occurrences: 3

Context: ...      input_ids = self.tokenizer(self.input_text, return_tensors="pt").to(torch_device)          output = self.qua...

[View in documentation](test_eetq.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ...) as tmpdirname:             self.quantized_model.save_pretrained(tmpdirname)              model = AutoModelForCaus...

[View in documentation](test_eetq.py_docs.md)

### `setUpClass`

Occurrences: 1

Context: ...r all test in this class     @classmethod     def setUpClass(cls):         """         Setup quantized model  ...

[View in documentation](test_eetq.py_docs.md)

### `skip_special_tokens`

Occurrences: 3

Context: ...self.assertEqual(self.tokenizer.decode(output[0], skip_special_tokens=True), self.EXPECTED_OUTPUT)      def test_save_p...

[View in documentation](test_eetq.py_docs.md)

### `tearDown`

Occurrences: 1

Context: ...ion_config=quantization_config         )      def tearDown(self):         gc.collect()         backend_empty...

[View in documentation](test_eetq.py_docs.md)

### `tempfile`

Occurrences: 2

Context: ... limitations under the License.  import gc import tempfile import unittest  from transformers import AutoCon...

[View in documentation](test_eetq.py_docs.md)

### `test_from_dict`

Occurrences: 1

Context: ...ation_config, key), config_to_dict[key])      def test_from_dict(self):         """         Simple test that check...

[View in documentation](test_eetq.py_docs.md)

### `test_quantized_model`

Occurrences: 1

Context: ...rtEqual(nb_linears - 25, nb_eetq_linear)      def test_quantized_model(self):         """         Simple test that check...

[View in documentation](test_eetq.py_docs.md)

### `test_quantized_model_conversion`

Occurrences: 1

Context: ...cache(torch_device)         gc.collect()      def test_quantized_model_conversion(self):         """         Simple test that check...

[View in documentation](test_eetq.py_docs.md)

### `test_quantized_model_multi_gpu`

Occurrences: 1

Context: ...TED_OUTPUT)      @require_torch_multi_gpu     def test_quantized_model_multi_gpu(self):         """         Simple test that check...

[View in documentation](test_eetq.py_docs.md)

### `test_save_pretrained`

Occurrences: 1

Context: ...cial_tokens=True), self.EXPECTED_OUTPUT)      def test_save_pretrained(self):         """         Simple test that check...

[View in documentation](test_eetq.py_docs.md)

### `test_to_dict`

Occurrences: 1

Context: ... class EetqConfigTest(unittest.TestCase):     def test_to_dict(self):         """         Simple test that check...

[View in documentation](test_eetq.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...zer, EetqConfig, OPTForCausalLM from transformers.testing_utils import (     backend_empty_cache,     require_acc...

[View in documentation](test_eetq.py_docs.md)

### `to_dict`

Occurrences: 1

Context: ...ig()         config_to_dict = quantization_config.to_dict()          for key in config_to_dict:            ...

[View in documentation](test_eetq.py_docs.md)

### `torch`

Occurrences: 2

Context: ...h_available   if is_torch_available():     import torch  if is_accelerate_available():     from accelerat...

[View in documentation](test_eetq.py_docs.md)

### `torch_device`

Occurrences: 5

Context: ...h_gpu,     require_torch_multi_gpu,     slow,     torch_device, ) from transformers.utils import is_accelerate_a...

[View in documentation](test_eetq.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...  import gc import tempfile import unittest  from transformers import AutoConfig, AutoModelForCausalLM, AutoToke...

[View in documentation](test_eetq.py_docs.md)

### `transformers.integrations`

Occurrences: 1

Context: ...        from eetq import EetqLinear          from transformers.integrations import replace_with_eetq_linear          model_id...

[View in documentation](test_eetq.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...M, AutoTokenizer, EetqConfig, OPTForCausalLM from transformers.testing_utils import (     backend_empty_cache,     require_acc...

[View in documentation](test_eetq.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...rch_multi_gpu,     slow,     torch_device, ) from transformers.utils import is_accelerate_available, is_torch_availabl...

[View in documentation](test_eetq.py_docs.md)

### `unittest`

Occurrences: 3

Context: ...er the License.  import gc import tempfile import unittest  from transformers import AutoConfig, AutoModelFo...

[View in documentation](test_eetq.py_docs.md)

