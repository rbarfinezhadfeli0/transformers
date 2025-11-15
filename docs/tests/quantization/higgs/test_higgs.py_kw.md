# Keywords: test_higgs.py

**File**: `tests/quantization/higgs/test_higgs.py`
**Keywords extracted**: 61

---

## Keyword Index

### `AutoConfig`

Occurrences: 2

Context: ...empfile import unittest  from transformers import AutoConfig, AutoModelForCausalLM, AutoTokenizer, HiggsConfig...

[View in documentation](test_higgs.py_docs.md)

### `AutoTokenizer`

Occurrences: 2

Context: ...sformers import AutoConfig, AutoModelForCausalLM, AutoTokenizer, HiggsConfig, OPTForCausalLM from transformers.te...

[View in documentation](test_higgs.py_docs.md)

### `HiggsConfig`

Occurrences: 7

Context: ... AutoConfig, AutoModelForCausalLM, AutoTokenizer, HiggsConfig, OPTForCausalLM from transformers.testing_utils i...

[View in documentation](test_higgs.py_docs.md)

### `HiggsConfigTest`

Occurrences: 1

Context: ...ort init_empty_weights   @require_torch_gpu class HiggsConfigTest(unittest.TestCase):     def test_to_dict(self):  ...

[View in documentation](test_higgs.py_docs.md)

### `HiggsLinear`

Occurrences: 3

Context: ...""          from transformers.integrations import HiggsLinear, replace_with_higgs_linear          model_id = "f...

[View in documentation](test_higgs.py_docs.md)

### `HiggsTest`

Occurrences: 1

Context: ...d @require_accelerate # @require_read_token class HiggsTest(unittest.TestCase):     model_name = "unsloth/Lla...

[View in documentation](test_higgs.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_higgs.py_docs.md)

### `TemporaryDirectory`

Occurrences: 2

Context: ...aved and loaded         """         with tempfile.TemporaryDirectory() as tmpdirname:             self.quantized_model...

[View in documentation](test_higgs.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...@require_torch_gpu class HiggsConfigTest(unittest.TestCase):     def test_to_dict(self):         """        ...

[View in documentation](test_higgs.py_docs.md)

### `accelerate`

Occurrences: 1

Context: ...ort torch  if is_accelerate_available():     from accelerate import init_empty_weights   @require_torch_gpu cl...

[View in documentation](test_higgs.py_docs.md)

### `backend_empty_cache`

Occurrences: 2

Context: ...alLM from transformers.testing_utils import (     backend_empty_cache,     require_accelerate,     require_flute_hadama...

[View in documentation](test_higgs.py_docs.md)

### `config_to_dict`

Occurrences: 3

Context: ...      quantization_config = HiggsConfig()         config_to_dict = quantization_config.to_dict()          for key ...

[View in documentation](test_higgs.py_docs.md)

### `device_map`

Occurrences: 7

Context: ...: A quick brown fox jumps over the lazy dog"      device_map = "cuda"      # called only once for all test in ...

[View in documentation](test_higgs.py_docs.md)

### `embed_tokens`

Occurrences: 1

Context: ...  """         dict = {"modules_to_not_convert": ["embed_tokens", "lm_head"], "quant_method": "higgs"}         qu...

[View in documentation](test_higgs.py_docs.md)

### `from_dict`

Occurrences: 1

Context: ...higgs"}         quantization_config = HiggsConfig.from_dict(dict)          self.assertEqual(dict["modules_to_...

[View in documentation](test_higgs.py_docs.md)

### `from_pretrained`

Occurrences: 6

Context: ...ggsConfig()         cls.tokenizer = AutoTokenizer.from_pretrained(cls.model_name)         cls.quantized_model = Aut...

[View in documentation](test_higgs.py_docs.md)

### `hf_device_map`

Occurrences: 2

Context: ...    )         self.assertTrue(set(quantized_model.hf_device_map.values()) == {0, 1})          output = quantized_...

[View in documentation](test_higgs.py_docs.md)

### `init_empty_weights`

Occurrences: 3

Context: ...ccelerate_available():     from accelerate import init_empty_weights   @require_torch_gpu class HiggsConfigTest(unitte...

[View in documentation](test_higgs.py_docs.md)

### `input_ids`

Occurrences: 10

Context: ...zed model is working properly         """         input_ids = self.tokenizer(self.input_text, return_tensors=...

[View in documentation](test_higgs.py_docs.md)

### `input_text`

Occurrences: 6

Context: ...se):     model_name = "unsloth/Llama-3.2-1B"      input_text = "Font test: A quick brown fox jumps over the"  ...

[View in documentation](test_higgs.py_docs.md)

### `is_accelerate_available`

Occurrences: 2

Context: ...   torch_device, ) from transformers.utils import is_accelerate_available, is_torch_available   if is_torch_available():   ...

[View in documentation](test_higgs.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...ransformers.utils import is_accelerate_available, is_torch_available   if is_torch_available():     import torch  if i...

[View in documentation](test_higgs.py_docs.md)

### `lm_head`

Occurrences: 1

Context: ...ct = {"modules_to_not_convert": ["embed_tokens", "lm_head"], "quant_method": "higgs"}         quantization_...

[View in documentation](test_higgs.py_docs.md)

### `max_new_tokens`

Occurrences: 11

Context: ..."Font test: A quick brown fox jumps over the"     max_new_tokens = 2      EXPECTED_OUTPUT = "Font test: A quick br...

[View in documentation](test_higgs.py_docs.md)

### `model_id`

Occurrences: 2

Context: ...t HiggsLinear, replace_with_higgs_linear          model_id = "facebook/opt-350m"         config = AutoConfig...

[View in documentation](test_higgs.py_docs.md)

### `model_name`

Occurrences: 4

Context: ...ead_token class HiggsTest(unittest.TestCase):     model_name = "unsloth/Llama-3.2-1B"      input_text = "Font ...

[View in documentation](test_higgs.py_docs.md)

### `modules_to_not_convert`

Occurrences: 4

Context: ...the same as the dict         """         dict = {"modules_to_not_convert": ["embed_tokens", "lm_head"], "quant_method": "h...

[View in documentation](test_higgs.py_docs.md)

### `nb_higgs_linear`

Occurrences: 6

Context: ... quantization_config=quantization_config)         nb_higgs_linear = 0         for module in model.modules():       ...

[View in documentation](test_higgs.py_docs.md)

### `nb_linears`

Occurrences: 4

Context: ...          model = OPTForCausalLM(config)          nb_linears = 0         for module in model.modules():       ...

[View in documentation](test_higgs.py_docs.md)

### `quant_method`

Occurrences: 3

Context: ...es_to_not_convert": ["embed_tokens", "lm_head"], "quant_method": "higgs"}         quantization_config = HiggsCon...

[View in documentation](test_higgs.py_docs.md)

### `quantization_config`

Occurrences: 18

Context: ...the same as the config object         """         quantization_config = HiggsConfig()         config_to_dict = quantiza...

[View in documentation](test_higgs.py_docs.md)

### `quantized_model`

Occurrences: 9

Context: ...nizer.from_pretrained(cls.model_name)         cls.quantized_model = AutoModelForCausalLM.from_pretrained(          ...

[View in documentation](test_higgs.py_docs.md)

### `replace_with_higgs_linear`

Occurrences: 3

Context: ...rom transformers.integrations import HiggsLinear, replace_with_higgs_linear          model_id = "facebook/opt-350m"         c...

[View in documentation](test_higgs.py_docs.md)

### `require_accelerate`

Occurrences: 2

Context: ...sting_utils import (     backend_empty_cache,     require_accelerate,     require_flute_hadamard,     require_torch_gp...

[View in documentation](test_higgs.py_docs.md)

### `require_flute_hadamard`

Occurrences: 2

Context: ... backend_empty_cache,     require_accelerate,     require_flute_hadamard,     require_torch_gpu,     require_torch_multi_g...

[View in documentation](test_higgs.py_docs.md)

### `require_read_token`

Occurrences: 1

Context: ...pu @require_flute_hadamard @require_accelerate # @require_read_token class HiggsTest(unittest.TestCase):     model_nam...

[View in documentation](test_higgs.py_docs.md)

### `require_torch_gpu`

Occurrences: 3

Context: ...quire_accelerate,     require_flute_hadamard,     require_torch_gpu,     require_torch_multi_gpu,     slow,     torch...

[View in documentation](test_higgs.py_docs.md)

### `require_torch_multi_gpu`

Occurrences: 3

Context: ...equire_flute_hadamard,     require_torch_gpu,     require_torch_multi_gpu,     slow,     torch_device, ) from transformers....

[View in documentation](test_higgs.py_docs.md)

### `return_tensors`

Occurrences: 5

Context: ...      input_ids = self.tokenizer(self.input_text, return_tensors="pt").to(torch_device)          output = self.qua...

[View in documentation](test_higgs.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...) as tmpdirname:             self.quantized_model.save_pretrained(tmpdirname)              model = AutoModelForCaus...

[View in documentation](test_higgs.py_docs.md)

### `setUpClass`

Occurrences: 1

Context: ...r all test in this class     @classmethod     def setUpClass(cls):         """         Setup quantized model  ...

[View in documentation](test_higgs.py_docs.md)

### `skip_special_tokens`

Occurrences: 5

Context: ...self.assertEqual(self.tokenizer.decode(output[0], skip_special_tokens=True), self.EXPECTED_OUTPUT)      def test_save_p...

[View in documentation](test_higgs.py_docs.md)

### `tearDown`

Occurrences: 1

Context: ...ion_config=quantization_config         )      def tearDown(self):         gc.collect()         backend_empty...

[View in documentation](test_higgs.py_docs.md)

### `tempfile`

Occurrences: 3

Context: ... limitations under the License.  import gc import tempfile import unittest  from transformers import AutoCon...

[View in documentation](test_higgs.py_docs.md)

### `test_dequantize`

Occurrences: 1

Context: ...Enable when switched to a smaller model")     def test_dequantize(self):         """         Test the ability to de...

[View in documentation](test_higgs.py_docs.md)

### `test_from_dict`

Occurrences: 1

Context: ...ation_config, key), config_to_dict[key])      def test_from_dict(self):         """         Simple test that check...

[View in documentation](test_higgs.py_docs.md)

### `test_quantized_model`

Occurrences: 1

Context: ...tEqual(nb_linears - 24, nb_higgs_linear)      def test_quantized_model(self):         """         Simple test that check...

[View in documentation](test_higgs.py_docs.md)

### `test_quantized_model_conversion`

Occurrences: 1

Context: ...cache(torch_device)         gc.collect()      def test_quantized_model_conversion(self):         """         Simple test that check...

[View in documentation](test_higgs.py_docs.md)

### `test_quantized_model_multi_gpu`

Occurrences: 1

Context: ...TED_OUTPUT)      @require_torch_multi_gpu     def test_quantized_model_multi_gpu(self):         """         Simple test that check...

[View in documentation](test_higgs.py_docs.md)

### `test_save_pretrained`

Occurrences: 1

Context: ...cial_tokens=True), self.EXPECTED_OUTPUT)      def test_save_pretrained(self):         """         Simple test that check...

[View in documentation](test_higgs.py_docs.md)

### `test_save_pretrained_multi_gpu`

Occurrences: 1

Context: ...TED_OUTPUT)      @require_torch_multi_gpu     def test_save_pretrained_multi_gpu(self):         """         Simple test that check...

[View in documentation](test_higgs.py_docs.md)

### `test_to_dict`

Occurrences: 1

Context: ...class HiggsConfigTest(unittest.TestCase):     def test_to_dict(self):         """         Simple test that check...

[View in documentation](test_higgs.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...er, HiggsConfig, OPTForCausalLM from transformers.testing_utils import (     backend_empty_cache,     require_acc...

[View in documentation](test_higgs.py_docs.md)

### `to_dict`

Occurrences: 1

Context: ...ig()         config_to_dict = quantization_config.to_dict()          for key in config_to_dict:            ...

[View in documentation](test_higgs.py_docs.md)

### `torch`

Occurrences: 2

Context: ...h_available   if is_torch_available():     import torch  if is_accelerate_available():     from accelerat...

[View in documentation](test_higgs.py_docs.md)

### `torch_device`

Occurrences: 7

Context: ...h_gpu,     require_torch_multi_gpu,     slow,     torch_device, ) from transformers.utils import is_accelerate_a...

[View in documentation](test_higgs.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...  import gc import tempfile import unittest  from transformers import AutoConfig, AutoModelForCausalLM, AutoToke...

[View in documentation](test_higgs.py_docs.md)

### `transformers.integrations`

Occurrences: 1

Context: ...been converted properly         """          from transformers.integrations import HiggsLinear, replace_with_higgs_linear    ...

[View in documentation](test_higgs.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ..., AutoTokenizer, HiggsConfig, OPTForCausalLM from transformers.testing_utils import (     backend_empty_cache,     require_acc...

[View in documentation](test_higgs.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...rch_multi_gpu,     slow,     torch_device, ) from transformers.utils import is_accelerate_available, is_torch_availabl...

[View in documentation](test_higgs.py_docs.md)

### `unittest`

Occurrences: 4

Context: ...er the License.  import gc import tempfile import unittest  from transformers import AutoConfig, AutoModelFo...

[View in documentation](test_higgs.py_docs.md)

