# Keywords: test_spqr.py

**File**: `tests/quantization/spqr_integration/test_spqr.py`
**Keywords extracted**: 87

---

## Keyword Index

### `AutoConfig`

Occurrences: 3

Context: ...unittest  import pytest  from transformers import AutoConfig, AutoModelForCausalLM, AutoTokenizer, SpQRConfig,...

[View in documentation](test_spqr.py_docs.md)

### `AutoTokenizer`

Occurrences: 2

Context: ...sformers import AutoConfig, AutoModelForCausalLM, AutoTokenizer, SpQRConfig, StaticCache from transformers.testin...

[View in documentation](test_spqr.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_spqr.py_docs.md)

### `QuantizedLinear`

Occurrences: 2

Context: ...operly         """         from spqr_quant import QuantizedLinear          from transformers.integrations import re...

[View in documentation](test_spqr.py_docs.md)

### `SpQRConfigTest`

Occurrences: 1

Context: ...ort init_empty_weights   @require_torch_gpu class SpQRConfigTest(unittest.TestCase):     def test_to_dict(self):  ...

[View in documentation](test_spqr.py_docs.md)

### `SpQRTest`

Occurrences: 1

Context: ...torch_gpu @require_spqr @require_accelerate class SpQRTest(unittest.TestCase):     model_name = "elvircrn/Ll...

[View in documentation](test_spqr.py_docs.md)

### `StaticCache`

Occurrences: 2

Context: ... AutoModelForCausalLM, AutoTokenizer, SpQRConfig, StaticCache from transformers.testing_utils import (     back...

[View in documentation](test_spqr.py_docs.md)

### `TemporaryDirectory`

Occurrences: 1

Context: ...aved and loaded         """         with tempfile.TemporaryDirectory() as tmpdirname:             self.quantized_model...

[View in documentation](test_spqr.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ... @require_torch_gpu class SpQRConfigTest(unittest.TestCase):     def test_to_dict(self):         """        ...

[View in documentation](test_spqr.py_docs.md)

### `United`

Occurrences: 1

Context: ... also known as Jesse) I'm a 25 year old male from United States. I'm looking for"     )     EXPECTED_OUTPU...

[View in documentation](test_spqr.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...ig = SpQRConfig()          with self.assertRaises(ValueError):             _ = AutoModelForCausalLM.from_pretr...

[View in documentation](test_spqr.py_docs.md)

### `accelerate`

Occurrences: 1

Context: ...ort torch  if is_accelerate_available():     from accelerate import init_empty_weights   @require_torch_gpu cl...

[View in documentation](test_spqr.py_docs.md)

### `backend_empty_cache`

Occurrences: 2

Context: ...ache from transformers.testing_utils import (     backend_empty_cache,     require_accelerate,     require_spqr,     re...

[View in documentation](test_spqr.py_docs.md)

### `cache_position`

Occurrences: 11

Context: ...ef decode_one_tokens(model, cur_token, input_pos, cache_position, past_key_values):             logits = model(   ...

[View in documentation](test_spqr.py_docs.md)

### `config_to_dict`

Occurrences: 3

Context: ...       quantization_config = SpQRConfig()         config_to_dict = quantization_config.to_dict()          for key ...

[View in documentation](test_spqr.py_docs.md)

### `cur_token`

Occurrences: 2

Context: ...ens greedily         def decode_one_tokens(model, cur_token, input_pos, cache_position, past_key_values):    ...

[View in documentation](test_spqr.py_docs.md)

### `decode_one_tokens`

Occurrences: 4

Context: ..."""          # Sample tokens greedily         def decode_one_tokens(model, cur_token, input_pos, cache_position, past...

[View in documentation](test_spqr.py_docs.md)

### `dense_weights`

Occurrences: 1

Context: ...      "shapes": {"model.layers.0.self_attn.q_proj.dense_weights.shape": 16},         }         quantization_confi...

[View in documentation](test_spqr.py_docs.md)

### `device_map`

Occurrences: 3

Context: ...etrained(             cls.model_name,             device_map=torch_device,         )      def tearDown(self): ...

[View in documentation](test_spqr.py_docs.md)

### `enable_flash`

Occurrences: 1

Context: ...              with torch.backends.cuda.sdp_kernel(enable_flash=False, enable_mem_efficient=False, enable_math=Tr...

[View in documentation](test_spqr.py_docs.md)

### `enable_math`

Occurrences: 1

Context: ...l(enable_flash=False, enable_mem_efficient=False, enable_math=True):                     next_token = decode_on...

[View in documentation](test_spqr.py_docs.md)

### `enable_mem_efficient`

Occurrences: 1

Context: ...orch.backends.cuda.sdp_kernel(enable_flash=False, enable_mem_efficient=False, enable_math=True):                     nex...

[View in documentation](test_spqr.py_docs.md)

### `from_dict`

Occurrences: 2

Context: ...       }         quantization_config = SpQRConfig.from_dict(dict)          self.assertEqual(dict["beta1"], qu...

[View in documentation](test_spqr.py_docs.md)

### `from_pretrained`

Occurrences: 8

Context: ...        """         cls.tokenizer = AutoTokenizer.from_pretrained(cls.model_name)         cls.quantized_model = Aut...

[View in documentation](test_spqr.py_docs.md)

### `generated_ids`

Occurrences: 5

Context: ...h.arange(seq_length, device=torch_device)         generated_ids = torch.zeros(1, seq_length + self.max_new_tokens...

[View in documentation](test_spqr.py_docs.md)

### `hf_device_map`

Occurrences: 1

Context: ...to")          self.assertTrue(set(quantized_model.hf_device_map.values()) == {0, 1})          output = quantized_...

[View in documentation](test_spqr.py_docs.md)

### `index_copy_`

Occurrences: 1

Context: ...              )                     generated_ids.index_copy_(1, cache_position, next_token)                 ca...

[View in documentation](test_spqr.py_docs.md)

### `init_empty_weights`

Occurrences: 2

Context: ...ccelerate_available():     from accelerate import init_empty_weights   @require_torch_gpu class SpQRConfigTest(unittes...

[View in documentation](test_spqr.py_docs.md)

### `input_ids`

Occurrences: 11

Context: ...zed model is working properly         """         input_ids = self.tokenizer(self.input_text, return_tensors=...

[View in documentation](test_spqr.py_docs.md)

### `input_pos`

Occurrences: 2

Context: ...y         def decode_one_tokens(model, cur_token, input_pos, cache_position, past_key_values):             lo...

[View in documentation](test_spqr.py_docs.md)

### `input_text`

Occurrences: 5

Context: ...rn/Llama-2-7b-SPQR-3Bit-16x16-red_pajama-hf"      input_text = "Hello my name is"     max_new_tokens = 32     ...

[View in documentation](test_spqr.py_docs.md)

### `is_accelerate_available`

Occurrences: 2

Context: ...   torch_device, ) from transformers.utils import is_accelerate_available, is_torch_available   if is_torch_available():   ...

[View in documentation](test_spqr.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...ransformers.utils import is_accelerate_available, is_torch_available   if is_torch_available():     import torch  if i...

[View in documentation](test_spqr.py_docs.md)

### `lm_head`

Occurrences: 1

Context: ...bits": 3,             "modules_to_not_convert": ["lm_head.weight"],             "shapes": {"model.layers.0....

[View in documentation](test_spqr.py_docs.md)

### `max_cache_len`

Occurrences: 1

Context: ...(             config=self.quantized_model.config, max_cache_len=seq_length + self.max_new_tokens + 1         )   ...

[View in documentation](test_spqr.py_docs.md)

### `max_new_tokens`

Occurrences: 10

Context: ...jama-hf"      input_text = "Hello my name is"     max_new_tokens = 32      EXPECTED_OUTPUT = (         "Hello my n...

[View in documentation](test_spqr.py_docs.md)

### `model_id`

Occurrences: 5

Context: ...grations import replace_with_spqr_linear          model_id = "meta-llama/Llama-2-7b-hf"         config = Aut...

[View in documentation](test_spqr.py_docs.md)

### `model_name`

Occurrences: 5

Context: ...accelerate class SpQRTest(unittest.TestCase):     model_name = "elvircrn/Llama-2-7b-SPQR-3Bit-16x16-red_pajama...

[View in documentation](test_spqr.py_docs.md)

### `modules_to_not_convert`

Occurrences: 5

Context: ... "beta2": 16,             "bits": 3,             "modules_to_not_convert": ["lm_head.weight"],             "shapes": {"mod...

[View in documentation](test_spqr.py_docs.md)

### `nb_linears`

Occurrences: 3

Context: ...el_name_or_path=model_id, config=config)          nb_linears = 0         for module in model.modules():       ...

[View in documentation](test_spqr.py_docs.md)

### `nb_spqr_linear`

Occurrences: 3

Context: ...config.modules_to_not_convert,         )          nb_spqr_linear = 0         for module in model.modules():       ...

[View in documentation](test_spqr.py_docs.md)

### `new_token`

Occurrences: 2

Context: ...     use_cache=True,             )[0]             new_token = torch.argmax(logits[:, [-1]], dim=-1).to(torch....

[View in documentation](test_spqr.py_docs.md)

### `next_token`

Occurrences: 5

Context: ...             use_cache=True,         )[0]         next_token = torch.argmax(logits[:, [-1]], dim=-1).to(torch....

[View in documentation](test_spqr.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...:, [seq_length]] = next_token          with torch.no_grad():             # Compile the CUDA graph          ...

[View in documentation](test_spqr.py_docs.md)

### `past_key_values`

Occurrences: 7

Context: ...kens(model, cur_token, input_pos, cache_position, past_key_values):             logits = model(                 cur...

[View in documentation](test_spqr.py_docs.md)

### `position_ids`

Occurrences: 1

Context: ...model(                 cur_token,                 position_ids=input_pos,                 cache_position=cache_p...

[View in documentation](test_spqr.py_docs.md)

### `pretrained_model_name_or_path`

Occurrences: 1

Context: ...     model = AutoModelForCausalLM.from_pretrained(pretrained_model_name_or_path=model_id, config=config)          nb_linears = 0 ...

[View in documentation](test_spqr.py_docs.md)

### `pytest`

Occurrences: 2

Context: ...import gc import tempfile import unittest  import pytest  from transformers import AutoConfig, AutoModelFo...

[View in documentation](test_spqr.py_docs.md)

### `q_proj`

Occurrences: 1

Context: ...             "shapes": {"model.layers.0.self_attn.q_proj.dense_weights.shape": 16},         }         quan...

[View in documentation](test_spqr.py_docs.md)

### `quantization_config`

Occurrences: 19

Context: ...the same as the config object         """         quantization_config = SpQRConfig()         config_to_dict = quantizat...

[View in documentation](test_spqr.py_docs.md)

### `quantized_model`

Occurrences: 9

Context: ...nizer.from_pretrained(cls.model_name)         cls.quantized_model = AutoModelForCausalLM.from_pretrained(          ...

[View in documentation](test_spqr.py_docs.md)

### `red_pajama`

Occurrences: 1

Context: ...model_name = "elvircrn/Llama-2-7b-SPQR-3Bit-16x16-red_pajama-hf"      input_text = "Hello my name is"     max_...

[View in documentation](test_spqr.py_docs.md)

### `replace_with_spqr_linear`

Occurrences: 2

Context: ...ar          from transformers.integrations import replace_with_spqr_linear          model_id = "meta-llama/Llama-2-7b-hf"   ...

[View in documentation](test_spqr.py_docs.md)

### `require_accelerate`

Occurrences: 2

Context: ...sting_utils import (     backend_empty_cache,     require_accelerate,     require_spqr,     require_torch_gpu,     req...

[View in documentation](test_spqr.py_docs.md)

### `require_spqr`

Occurrences: 2

Context: ... backend_empty_cache,     require_accelerate,     require_spqr,     require_torch_gpu,     require_torch_multi_g...

[View in documentation](test_spqr.py_docs.md)

### `require_torch_gpu`

Occurrences: 3

Context: ...he,     require_accelerate,     require_spqr,     require_torch_gpu,     require_torch_multi_gpu,     slow,     torch...

[View in documentation](test_spqr.py_docs.md)

### `require_torch_multi_gpu`

Occurrences: 2

Context: ...ate,     require_spqr,     require_torch_gpu,     require_torch_multi_gpu,     slow,     torch_device, ) from transformers....

[View in documentation](test_spqr.py_docs.md)

### `return_dict`

Occurrences: 3

Context: ...fig = AutoConfig.from_pretrained(self.model_name, return_dict=False).quantization_config         quantization_c...

[View in documentation](test_spqr.py_docs.md)

### `return_tensors`

Occurrences: 4

Context: ...      input_ids = self.tokenizer(self.input_text, return_tensors="pt").to(torch_device)          output = self.qua...

[View in documentation](test_spqr.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ...) as tmpdirname:             self.quantized_model.save_pretrained(tmpdirname)             model = AutoModelForCausa...

[View in documentation](test_spqr.py_docs.md)

### `sdp_kernel`

Occurrences: 1

Context: ...tokens):                 with torch.backends.cuda.sdp_kernel(enable_flash=False, enable_mem_efficient=False, e...

[View in documentation](test_spqr.py_docs.md)

### `self_attn`

Occurrences: 1

Context: ....weight"],             "shapes": {"model.layers.0.self_attn.q_proj.dense_weights.shape": 16},         }      ...

[View in documentation](test_spqr.py_docs.md)

### `seq_length`

Occurrences: 6

Context: ...nsors="pt").to(torch_device)["input_ids"]         seq_length = input_ids.shape[1]          # Setup static KV c...

[View in documentation](test_spqr.py_docs.md)

### `setUpClass`

Occurrences: 1

Context: ...r all test in this class     @classmethod     def setUpClass(cls):         """         Setup quantized model  ...

[View in documentation](test_spqr.py_docs.md)

### `skip_special_tokens`

Occurrences: 4

Context: ...self.assertEqual(self.tokenizer.decode(output[0], skip_special_tokens=True), self.EXPECTED_OUTPUT)      def test_raise_...

[View in documentation](test_spqr.py_docs.md)

### `spqr_quant`

Occurrences: 1

Context: ... been converted properly         """         from spqr_quant import QuantizedLinear          from transformers...

[View in documentation](test_spqr.py_docs.md)

### `tearDown`

Occurrences: 1

Context: ...      device_map=torch_device,         )      def tearDown(self):         gc.collect()         backend_empty...

[View in documentation](test_spqr.py_docs.md)

### `tempfile`

Occurrences: 2

Context: ... limitations under the License.  import gc import tempfile import unittest  import pytest  from transformers...

[View in documentation](test_spqr.py_docs.md)

### `test_from_dict`

Occurrences: 1

Context: ...ation_config, key), config_to_dict[key])      def test_from_dict(self):         """         Simple test that check...

[View in documentation](test_spqr.py_docs.md)

### `test_quantized_model`

Occurrences: 1

Context: ...ertEqual(nb_linears - 1, nb_spqr_linear)      def test_quantized_model(self):         """         Simple test that check...

[View in documentation](test_spqr.py_docs.md)

### `test_quantized_model_compile`

Occurrences: 1

Context: ...PUT)      @pytest.mark.torch_compile_test     def test_quantized_model_compile(self):         """         Simple test that check...

[View in documentation](test_spqr.py_docs.md)

### `test_quantized_model_conversion`

Occurrences: 1

Context: ...cache(torch_device)         gc.collect()      def test_quantized_model_conversion(self):         """         Simple test that check...

[View in documentation](test_spqr.py_docs.md)

### `test_quantized_model_multi_gpu`

Occurrences: 1

Context: ...TED_OUTPUT)      @require_torch_multi_gpu     def test_quantized_model_multi_gpu(self):         """         Simple test that check...

[View in documentation](test_spqr.py_docs.md)

### `test_raise_if_non_quantized`

Occurrences: 1

Context: ...cial_tokens=True), self.EXPECTED_OUTPUT)      def test_raise_if_non_quantized(self):         model_id = "meta-llama/Llama-2-7b-...

[View in documentation](test_spqr.py_docs.md)

### `test_save_pretrained`

Occurrences: 1

Context: ...=quantization_config)      @unittest.skip     def test_save_pretrained(self):         """         Simple test that check...

[View in documentation](test_spqr.py_docs.md)

### `test_to_dict`

Occurrences: 1

Context: ... class SpQRConfigTest(unittest.TestCase):     def test_to_dict(self):         """         Simple test that check...

[View in documentation](test_spqr.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...enizer, SpQRConfig, StaticCache from transformers.testing_utils import (     backend_empty_cache,     require_acc...

[View in documentation](test_spqr.py_docs.md)

### `to_dict`

Occurrences: 1

Context: ...ig()         config_to_dict = quantization_config.to_dict()          for key in config_to_dict:            ...

[View in documentation](test_spqr.py_docs.md)

### `torch`

Occurrences: 14

Context: ...h_available   if is_torch_available():     import torch  if is_accelerate_available():     from accelerat...

[View in documentation](test_spqr.py_docs.md)

### `torch_compile_test`

Occurrences: 1

Context: ...ns=True), self.EXPECTED_OUTPUT)      @pytest.mark.torch_compile_test     def test_quantized_model_compile(self):      ...

[View in documentation](test_spqr.py_docs.md)

### `torch_device`

Occurrences: 12

Context: ...h_gpu,     require_torch_multi_gpu,     slow,     torch_device, ) from transformers.utils import is_accelerate_a...

[View in documentation](test_spqr.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...ort tempfile import unittest  import pytest  from transformers import AutoConfig, AutoModelForCausalLM, AutoToke...

[View in documentation](test_spqr.py_docs.md)

### `transformers.integrations`

Occurrences: 1

Context: ...m spqr_quant import QuantizedLinear          from transformers.integrations import replace_with_spqr_linear          model_id...

[View in documentation](test_spqr.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...alLM, AutoTokenizer, SpQRConfig, StaticCache from transformers.testing_utils import (     backend_empty_cache,     require_acc...

[View in documentation](test_spqr.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...rch_multi_gpu,     slow,     torch_device, ) from transformers.utils import is_accelerate_available, is_torch_availabl...

[View in documentation](test_spqr.py_docs.md)

### `unittest`

Occurrences: 4

Context: ...er the License.  import gc import tempfile import unittest  import pytest  from transformers import AutoConf...

[View in documentation](test_spqr.py_docs.md)

### `use_cache`

Occurrences: 2

Context: ...               return_dict=False,                 use_cache=True,             )[0]             new_token = to...

[View in documentation](test_spqr.py_docs.md)

