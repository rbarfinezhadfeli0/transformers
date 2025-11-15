# Keywords: test_aqlm.py

**File**: `tests/quantization/aqlm_integration/test_aqlm.py`
**Keywords extracted**: 93

---

## Keyword Index

### `AQLM`

Occurrences: 4

Context: ...tCase):     model_name = "BlackSamorez/Llama-2-7b-AQLM-2Bit-1x16-hf"      input_text = "Hello my name is...

[View in documentation](test_aqlm.py_docs.md)

### `AqlmConfig`

Occurrences: 5

Context: ...ackaging import version  from transformers import AqlmConfig, AutoConfig, AutoModelForCausalLM, AutoTokenizer,...

[View in documentation](test_aqlm.py_docs.md)

### `AqlmConfigTest`

Occurrences: 1

Context: ..._empty_weights   @require_torch_accelerator class AqlmConfigTest(unittest.TestCase):     def test_to_dict(self):  ...

[View in documentation](test_aqlm.py_docs.md)

### `AqlmTest`

Occurrences: 1

Context: ...celerator @require_aqlm @require_accelerate class AqlmTest(unittest.TestCase):     model_name = "BlackSamore...

[View in documentation](test_aqlm.py_docs.md)

### `AutoConfig`

Occurrences: 2

Context: ...ort version  from transformers import AqlmConfig, AutoConfig, AutoModelForCausalLM, AutoTokenizer, OPTForCausa...

[View in documentation](test_aqlm.py_docs.md)

### `AutoTokenizer`

Occurrences: 2

Context: ...ort AqlmConfig, AutoConfig, AutoModelForCausalLM, AutoTokenizer, OPTForCausalLM, StaticCache from transformers.te...

[View in documentation](test_aqlm.py_docs.md)

### `BlackSamorez`

Occurrences: 1

Context: ...ss AqlmTest(unittest.TestCase):     model_name = "BlackSamorez/Llama-2-7b-AQLM-2Bit-1x16-hf"      input_text = "...

[View in documentation](test_aqlm.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_aqlm.py_docs.md)

### `QuantizedLinear`

Occurrences: 3

Context: ...ted properly         """         from aqlm import QuantizedLinear          from transformers.integrations import re...

[View in documentation](test_aqlm.py_docs.md)

### `StaticCache`

Occurrences: 2

Context: ...oModelForCausalLM, AutoTokenizer, OPTForCausalLM, StaticCache from transformers.testing_utils import (     back...

[View in documentation](test_aqlm.py_docs.md)

### `TemporaryDirectory`

Occurrences: 1

Context: ...aved and loaded         """         with tempfile.TemporaryDirectory() as tmpdirname:             self.quantized_model...

[View in documentation](test_aqlm.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...e_torch_accelerator class AqlmConfigTest(unittest.TestCase):     def test_to_dict(self):         """        ...

[View in documentation](test_aqlm.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...qlmConfig(bits=4)          with self.assertRaises(ValueError):             _ = AutoModelForCausalLM.from_pretr...

[View in documentation](test_aqlm.py_docs.md)

### `accelerate`

Occurrences: 1

Context: ...ort torch  if is_accelerate_available():     from accelerate import init_empty_weights   @require_torch_accele...

[View in documentation](test_aqlm.py_docs.md)

### `aqlm`

Occurrences: 6

Context: ... been converted properly         """         from aqlm import QuantizedLinear          from transformers...

[View in documentation](test_aqlm.py_docs.md)

### `backend_empty_cache`

Occurrences: 2

Context: ...ache from transformers.testing_utils import (     backend_empty_cache,     require_accelerate,     require_aqlm,     re...

[View in documentation](test_aqlm.py_docs.md)

### `batch_size`

Occurrences: 1

Context: ...  config=self.quantized_model.config,             batch_size=input_ids.shape[0],             max_cache_len=seq...

[View in documentation](test_aqlm.py_docs.md)

### `cache_position`

Occurrences: 11

Context: ...ef decode_one_tokens(model, cur_token, input_pos, cache_position, past_key_values):             logits = model(   ...

[View in documentation](test_aqlm.py_docs.md)

### `config_to_dict`

Occurrences: 3

Context: ...       quantization_config = AqlmConfig()         config_to_dict = quantization_config.to_dict()          for key ...

[View in documentation](test_aqlm.py_docs.md)

### `cur_token`

Occurrences: 2

Context: ...ens greedily         def decode_one_tokens(model, cur_token, input_pos, cache_position, past_key_values):    ...

[View in documentation](test_aqlm.py_docs.md)

### `decode_one_tokens`

Occurrences: 4

Context: ..."""          # Sample tokens greedily         def decode_one_tokens(model, cur_token, input_pos, cache_position, past...

[View in documentation](test_aqlm.py_docs.md)

### `device_map`

Occurrences: 3

Context: ...etrained(             cls.model_name,             device_map=torch_device,         )      def tearDown(self): ...

[View in documentation](test_aqlm.py_docs.md)

### `enable_flash`

Occurrences: 1

Context: ...              with torch.backends.cuda.sdp_kernel(enable_flash=False, enable_mem_efficient=False, enable_math=Tr...

[View in documentation](test_aqlm.py_docs.md)

### `enable_math`

Occurrences: 1

Context: ...l(enable_flash=False, enable_mem_efficient=False, enable_math=True):                     next_token = decode_on...

[View in documentation](test_aqlm.py_docs.md)

### `enable_mem_efficient`

Occurrences: 1

Context: ...orch.backends.cuda.sdp_kernel(enable_flash=False, enable_mem_efficient=False, enable_math=True):                     nex...

[View in documentation](test_aqlm.py_docs.md)

### `from_dict`

Occurrences: 1

Context: ...       }         quantization_config = AqlmConfig.from_dict(dict)          self.assertEqual(dict["in_group_si...

[View in documentation](test_aqlm.py_docs.md)

### `from_pretrained`

Occurrences: 6

Context: ...        """         cls.tokenizer = AutoTokenizer.from_pretrained(cls.model_name)         cls.quantized_model = Aut...

[View in documentation](test_aqlm.py_docs.md)

### `generated_ids`

Occurrences: 5

Context: ...h.arange(seq_length, device=torch_device)         generated_ids = torch.zeros(1, seq_length + self.max_new_tokens...

[View in documentation](test_aqlm.py_docs.md)

### `hf_device_map`

Occurrences: 1

Context: ...to")          self.assertTrue(set(quantized_model.hf_device_map.values()) == {0, 1})          output = quantized_...

[View in documentation](test_aqlm.py_docs.md)

### `importlib`

Occurrences: 2

Context: ... limitations under the License.  import gc import importlib import tempfile import unittest from unittest imp...

[View in documentation](test_aqlm.py_docs.md)

### `in_group_size`

Occurrences: 3

Context: ...he dict         """         dict = {             "in_group_size": 32,             "num_codebooks": 8,            ...

[View in documentation](test_aqlm.py_docs.md)

### `index_copy_`

Occurrences: 1

Context: ...              )                     generated_ids.index_copy_(1, cache_position, next_token)                 ca...

[View in documentation](test_aqlm.py_docs.md)

### `init_empty_weights`

Occurrences: 3

Context: ...ccelerate_available():     from accelerate import init_empty_weights   @require_torch_accelerator class AqlmConfigTest...

[View in documentation](test_aqlm.py_docs.md)

### `input_ids`

Occurrences: 12

Context: ...zed model is working properly         """         input_ids = self.tokenizer(self.input_text, return_tensors=...

[View in documentation](test_aqlm.py_docs.md)

### `input_pos`

Occurrences: 2

Context: ...y         def decode_one_tokens(model, cur_token, input_pos, cache_position, past_key_values):             lo...

[View in documentation](test_aqlm.py_docs.md)

### `input_text`

Occurrences: 5

Context: ... "BlackSamorez/Llama-2-7b-AQLM-2Bit-1x16-hf"      input_text = "Hello my name is"     max_new_tokens = 32     ...

[View in documentation](test_aqlm.py_docs.md)

### `is_accelerate_available`

Occurrences: 2

Context: ...   torch_device, ) from transformers.utils import is_accelerate_available, is_aqlm_available, is_torch_available   if is_to...

[View in documentation](test_aqlm.py_docs.md)

### `is_aqlm_available`

Occurrences: 2

Context: ...ransformers.utils import is_accelerate_available, is_aqlm_available, is_torch_available   if is_torch_available():   ...

[View in documentation](test_aqlm.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...mport is_accelerate_available, is_aqlm_available, is_torch_available   if is_torch_available():     import torch  if i...

[View in documentation](test_aqlm.py_docs.md)

### `linear_weights_not_to_quantize`

Occurrences: 5

Context: ...            "nbits_per_codebook": 8,             "linear_weights_not_to_quantize": ["lm_head.weight"],         }         quantizat...

[View in documentation](test_aqlm.py_docs.md)

### `lm_head`

Occurrences: 2

Context: ...,             "linear_weights_not_to_quantize": ["lm_head.weight"],         }         quantization_config =...

[View in documentation](test_aqlm.py_docs.md)

### `max_cache_len`

Occurrences: 1

Context: ...       batch_size=input_ids.shape[0],             max_cache_len=seq_length + self.max_new_tokens + 1,         )  ...

[View in documentation](test_aqlm.py_docs.md)

### `max_new_tokens`

Occurrences: 10

Context: ...1x16-hf"      input_text = "Hello my name is"     max_new_tokens = 32      EXPECTED_OUTPUT = "Hello my name is Kat...

[View in documentation](test_aqlm.py_docs.md)

### `model_id`

Occurrences: 4

Context: ...grations import replace_with_aqlm_linear          model_id = "facebook/opt-350m"         config = AutoConfig...

[View in documentation](test_aqlm.py_docs.md)

### `model_name`

Occurrences: 4

Context: ...accelerate class AqlmTest(unittest.TestCase):     model_name = "BlackSamorez/Llama-2-7b-AQLM-2Bit-1x16-hf"    ...

[View in documentation](test_aqlm.py_docs.md)

### `nb_aqlm_linear`

Occurrences: 6

Context: ... quantization_config=quantization_config)         nb_aqlm_linear = 0         for module in model.modules():       ...

[View in documentation](test_aqlm.py_docs.md)

### `nb_linears`

Occurrences: 4

Context: ...          model = OPTForCausalLM(config)          nb_linears = 0         for module in model.modules():       ...

[View in documentation](test_aqlm.py_docs.md)

### `nbits_per_codebook`

Occurrences: 3

Context: ... 32,             "num_codebooks": 8,             "nbits_per_codebook": 8,             "linear_weights_not_to_quantize"...

[View in documentation](test_aqlm.py_docs.md)

### `new_token`

Occurrences: 2

Context: ...     use_cache=True,             )[0]             new_token = torch.argmax(logits[:, [-1]], dim=-1).to(torch....

[View in documentation](test_aqlm.py_docs.md)

### `next_token`

Occurrences: 5

Context: ...             use_cache=True,         )[0]         next_token = torch.argmax(logits[:, [-1]], dim=-1).to(torch....

[View in documentation](test_aqlm.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...:, [seq_length]] = next_token          with torch.no_grad():             # Compile the CUDA graph          ...

[View in documentation](test_aqlm.py_docs.md)

### `num_codebooks`

Occurrences: 3

Context: ...= {             "in_group_size": 32,             "num_codebooks": 8,             "nbits_per_codebook": 8,        ...

[View in documentation](test_aqlm.py_docs.md)

### `packaging`

Occurrences: 1

Context: ...est from unittest import skip  import pytest from packaging import version  from transformers import AqlmConf...

[View in documentation](test_aqlm.py_docs.md)

### `past_key_values`

Occurrences: 7

Context: ...kens(model, cur_token, input_pos, cache_position, past_key_values):             logits = model(                 cur...

[View in documentation](test_aqlm.py_docs.md)

### `position_ids`

Occurrences: 1

Context: ...model(                 cur_token,                 position_ids=input_pos,                 cache_position=cache_p...

[View in documentation](test_aqlm.py_docs.md)

### `pytest`

Occurrences: 2

Context: ...import unittest from unittest import skip  import pytest from packaging import version  from transformers ...

[View in documentation](test_aqlm.py_docs.md)

### `quantization_config`

Occurrences: 16

Context: ...the same as the config object         """         quantization_config = AqlmConfig()         config_to_dict = quantizat...

[View in documentation](test_aqlm.py_docs.md)

### `quantized_model`

Occurrences: 9

Context: ...nizer.from_pretrained(cls.model_name)         cls.quantized_model = AutoModelForCausalLM.from_pretrained(          ...

[View in documentation](test_aqlm.py_docs.md)

### `replace_with_aqlm_linear`

Occurrences: 3

Context: ...ar          from transformers.integrations import replace_with_aqlm_linear          model_id = "facebook/opt-350m"         c...

[View in documentation](test_aqlm.py_docs.md)

### `require_accelerate`

Occurrences: 2

Context: ...sting_utils import (     backend_empty_cache,     require_accelerate,     require_aqlm,     require_torch_accelerator,...

[View in documentation](test_aqlm.py_docs.md)

### `require_aqlm`

Occurrences: 2

Context: ... backend_empty_cache,     require_accelerate,     require_aqlm,     require_torch_accelerator,     require_torch...

[View in documentation](test_aqlm.py_docs.md)

### `require_torch_accelerator`

Occurrences: 3

Context: ...he,     require_accelerate,     require_aqlm,     require_torch_accelerator,     require_torch_multi_accelerator,     slow,  ...

[View in documentation](test_aqlm.py_docs.md)

### `require_torch_multi_accelerator`

Occurrences: 2

Context: ... require_aqlm,     require_torch_accelerator,     require_torch_multi_accelerator,     slow,     torch_device, ) from transformers....

[View in documentation](test_aqlm.py_docs.md)

### `return_dict`

Occurrences: 2

Context: ... past_key_values=past_key_values,                 return_dict=False,                 use_cache=True,           ...

[View in documentation](test_aqlm.py_docs.md)

### `return_tensors`

Occurrences: 4

Context: ...      input_ids = self.tokenizer(self.input_text, return_tensors="pt").to(torch_device)          output = self.qua...

[View in documentation](test_aqlm.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ...) as tmpdirname:             self.quantized_model.save_pretrained(tmpdirname)             model = AutoModelForCausa...

[View in documentation](test_aqlm.py_docs.md)

### `sdp_kernel`

Occurrences: 1

Context: ...tokens):                 with torch.backends.cuda.sdp_kernel(enable_flash=False, enable_mem_efficient=False, e...

[View in documentation](test_aqlm.py_docs.md)

### `seq_length`

Occurrences: 6

Context: ...nsors="pt").to(torch_device)["input_ids"]         seq_length = input_ids.shape[1]          # Setup static KV c...

[View in documentation](test_aqlm.py_docs.md)

### `setUpClass`

Occurrences: 1

Context: ...r all test in this class     @classmethod     def setUpClass(cls):         """         Setup quantized model  ...

[View in documentation](test_aqlm.py_docs.md)

### `skip`

Occurrences: 4

Context: ...ort tempfile import unittest from unittest import skip  import pytest from packaging import version  fro...

[View in documentation](test_aqlm.py_docs.md)

### `skip_special_tokens`

Occurrences: 4

Context: ...self.assertEqual(self.tokenizer.decode(output[0], skip_special_tokens=True), self.EXPECTED_OUTPUT)      def test_raise_...

[View in documentation](test_aqlm.py_docs.md)

### `tearDown`

Occurrences: 1

Context: ...      device_map=torch_device,         )      def tearDown(self):         gc.collect()         backend_empty...

[View in documentation](test_aqlm.py_docs.md)

### `tempfile`

Occurrences: 2

Context: ...r the License.  import gc import importlib import tempfile import unittest from unittest import skip  import...

[View in documentation](test_aqlm.py_docs.md)

### `test_from_dict`

Occurrences: 1

Context: ...ation_config, key), config_to_dict[key])      def test_from_dict(self):         """         Simple test that check...

[View in documentation](test_aqlm.py_docs.md)

### `test_quantized_model`

Occurrences: 1

Context: ...Waiting for the fix from AQLM side"     )     def test_quantized_model(self):         """         Simple test that check...

[View in documentation](test_aqlm.py_docs.md)

### `test_quantized_model_compile`

Occurrences: 1

Context: ...    )     @pytest.mark.torch_compile_test     def test_quantized_model_compile(self):         """         Simple test that check...

[View in documentation](test_aqlm.py_docs.md)

### `test_quantized_model_conversion`

Occurrences: 1

Context: ...cache(torch_device)         gc.collect()      def test_quantized_model_conversion(self):         """         Simple test that check...

[View in documentation](test_aqlm.py_docs.md)

### `test_quantized_model_multi_gpu`

Occurrences: 1

Context: ...   )     @require_torch_multi_accelerator     def test_quantized_model_multi_gpu(self):         """         Simple test that check...

[View in documentation](test_aqlm.py_docs.md)

### `test_raise_if_non_quantized`

Occurrences: 1

Context: ...cial_tokens=True), self.EXPECTED_OUTPUT)      def test_raise_if_non_quantized(self):         model_id = "facebook/opt-125m"    ...

[View in documentation](test_aqlm.py_docs.md)

### `test_save_pretrained`

Occurrences: 1

Context: ...Waiting for the fix from AQLM side"     )     def test_save_pretrained(self):         """         Simple test that check...

[View in documentation](test_aqlm.py_docs.md)

### `test_to_dict`

Occurrences: 1

Context: ... class AqlmConfigTest(unittest.TestCase):     def test_to_dict(self):         """         Simple test that check...

[View in documentation](test_aqlm.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...er, OPTForCausalLM, StaticCache from transformers.testing_utils import (     backend_empty_cache,     require_acc...

[View in documentation](test_aqlm.py_docs.md)

### `to_dict`

Occurrences: 1

Context: ...ig()         config_to_dict = quantization_config.to_dict()          for key in config_to_dict:            ...

[View in documentation](test_aqlm.py_docs.md)

### `torch`

Occurrences: 20

Context: ...h_available   if is_torch_available():     import torch  if is_accelerate_available():     from accelerat...

[View in documentation](test_aqlm.py_docs.md)

### `torch_compile_test`

Occurrences: 1

Context: ...t requires `aqlm>=1.0.3`",     )     @pytest.mark.torch_compile_test     def test_quantized_model_compile(self):      ...

[View in documentation](test_aqlm.py_docs.md)

### `torch_device`

Occurrences: 12

Context: ...   require_torch_multi_accelerator,     slow,     torch_device, ) from transformers.utils import is_accelerate_a...

[View in documentation](test_aqlm.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...import pytest from packaging import version  from transformers import AqlmConfig, AutoConfig, AutoModelForCausal...

[View in documentation](test_aqlm.py_docs.md)

### `transformers.integrations`

Occurrences: 1

Context: ...   from aqlm import QuantizedLinear          from transformers.integrations import replace_with_aqlm_linear          model_id...

[View in documentation](test_aqlm.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ..., AutoTokenizer, OPTForCausalLM, StaticCache from transformers.testing_utils import (     backend_empty_cache,     require_acc...

[View in documentation](test_aqlm.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...i_accelerator,     slow,     torch_device, ) from transformers.utils import is_accelerate_available, is_aqlm_available...

[View in documentation](test_aqlm.py_docs.md)

### `unittest`

Occurrences: 5

Context: ...import gc import importlib import tempfile import unittest from unittest import skip  import pytest from pac...

[View in documentation](test_aqlm.py_docs.md)

### `use_cache`

Occurrences: 2

Context: ...               return_dict=False,                 use_cache=True,             )[0]             new_token = to...

[View in documentation](test_aqlm.py_docs.md)

### `version`

Occurrences: 4

Context: ... import skip  import pytest from packaging import version  from transformers import AqlmConfig, AutoConfig,...

[View in documentation](test_aqlm.py_docs.md)

