# Keywords: test_hqq.py

**File**: `tests/quantization/hqq/test_hqq.py`
**Keywords extracted**: 82

---

## Keyword Index

### `AutoModelForCausalLM`

Occurrences: 4

Context: ...test  import accelerate  from transformers import AutoModelForCausalLM, AutoTokenizer, HqqConfig from transformers.testi...

[View in documentation](test_hqq.py_docs.md)

### `AutoTokenizer`

Occurrences: 2

Context: ...e  from transformers import AutoModelForCausalLM, AutoTokenizer, HqqConfig from transformers.testing_utils import...

[View in documentation](test_hqq.py_docs.md)

### `HQQBackend`

Occurrences: 2

Context: ...qq_available():     from hqq.core.quantize import HQQBackend, HQQLinear   class HQQLLMRunner:     def __init__...

[View in documentation](test_hqq.py_docs.md)

### `HQQLLMRunner`

Occurrences: 9

Context: ...ore.quantize import HQQBackend, HQQLinear   class HQQLLMRunner:     def __init__(self, model_id, quant_config, c...

[View in documentation](test_hqq.py_docs.md)

### `HQQSerializationTest`

Occurrences: 1

Context: ...ccelerator @require_accelerate @require_hqq class HQQSerializationTest(unittest.TestCase):     def tearDown(self):      ...

[View in documentation](test_hqq.py_docs.md)

### `HQQTest`

Occurrences: 1

Context: ...ccelerator @require_accelerate @require_hqq class HQQTest(unittest.TestCase):     def tearDown(self):      ...

[View in documentation](test_hqq.py_docs.md)

### `HQQTestBias`

Occurrences: 1

Context: ...ccelerator @require_accelerate @require_hqq class HQQTestBias(unittest.TestCase):     def tearDown(self):      ...

[View in documentation](test_hqq.py_docs.md)

### `HQQTestMultiGPU`

Occurrences: 1

Context: ...ccelerator @require_accelerate @require_hqq class HQQTestMultiGPU(unittest.TestCase):     def tearDown(self):      ...

[View in documentation](test_hqq.py_docs.md)

### `HqqConfig`

Occurrences: 10

Context: ...rmers import AutoModelForCausalLM, AutoTokenizer, HqqConfig from transformers.testing_utils import (     back...

[View in documentation](test_hqq.py_docs.md)

### `HqqConfigTest`

Occurrences: 1

Context: ..."   @require_torch_accelerator @require_hqq class HqqConfigTest(unittest.TestCase):     def test_to_dict(self):  ...

[View in documentation](test_hqq.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_hqq.py_docs.md)

### `TemporaryDirectory`

Occurrences: 1

Context: ...rward(input_tensor).logits          with tempfile.TemporaryDirectory() as tmpdirname:             hqq_runner.model.sav...

[View in documentation](test_hqq.py_docs.md)

### `TestCase`

Occurrences: 5

Context: ...lerator @require_hqq class HqqConfigTest(unittest.TestCase):     def test_to_dict(self):         """        ...

[View in documentation](test_hqq.py_docs.md)

### `TinyLlama`

Occurrences: 2

Context: ...ape[1], context_size)     cleanup()   MODEL_ID = "TinyLlama/TinyLlama-1.1B-Chat-v1.0"   @require_torch_accele...

[View in documentation](test_hqq.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...QBackend, HQQLinear   class HQQLLMRunner:     def __init__(self, model_id, quant_config, compute_dtype, devi...

[View in documentation](test_hqq.py_docs.md)

### `accelerate`

Occurrences: 3

Context: ...r the License.  import gc import unittest  import accelerate  from transformers import AutoModelForCausalLM, A...

[View in documentation](test_hqq.py_docs.md)

### `backend_empty_cache`

Occurrences: 4

Context: ...nfig from transformers.testing_utils import (     backend_empty_cache,     require_accelerate,     require_deterministi...

[View in documentation](test_hqq.py_docs.md)

### `batch_size`

Occurrences: 5

Context: ...ct()   def check_hqqlayer(test_module, hqq_layer, batch_size=1, context_size=1024):     # Test HQQ layer     W...

[View in documentation](test_hqq.py_docs.md)

### `cache_dir`

Occurrences: 5

Context: ...f, model_id, quant_config, compute_dtype, device, cache_dir=None):         self.model = AutoModelForCausalLM....

[View in documentation](test_hqq.py_docs.md)

### `check_forward`

Occurrences: 7

Context: ...el W_dequant, inputs, outputs     cleanup()   def check_forward(test_module, model, batch_size=1, context_size=10...

[View in documentation](test_hqq.py_docs.md)

### `check_hqqlayer`

Occurrences: 7

Context: ..._empty_cache(torch_device)     gc.collect()   def check_hqqlayer(test_module, hqq_layer, batch_size=1, context_siz...

[View in documentation](test_hqq.py_docs.md)

### `cleanup`

Occurrences: 7

Context: ...  HQQLinear.set_backend(HQQBackend.PYTORCH)   def cleanup():     backend_empty_cache(torch_device)     gc.c...

[View in documentation](test_hqq.py_docs.md)

### `compute_dtype`

Occurrences: 12

Context: ...r:     def __init__(self, model_id, quant_config, compute_dtype, device, cache_dir=None):         self.model = Au...

[View in documentation](test_hqq.py_docs.md)

### `context_size`

Occurrences: 5

Context: ...ck_hqqlayer(test_module, hqq_layer, batch_size=1, context_size=1024):     # Test HQQ layer     W_dequant = hqq_l...

[View in documentation](test_hqq.py_docs.md)

### `device_map`

Occurrences: 3

Context: ..._id,             dtype=compute_dtype,             device_map=device,             quantization_config=quant_con...

[View in documentation](test_hqq.py_docs.md)

### `down_proj`

Occurrences: 2

Context: ...         },             skip_modules=["lm_head", "down_proj"],         )          hqq_runner = HQQLLMRunner( ...

[View in documentation](test_hqq.py_docs.md)

### `dynamic_config`

Occurrences: 1

Context: ...4}          quant_config = HqqConfig(             dynamic_config={                 "self_attn.q_proj": q4_config, ...

[View in documentation](test_hqq.py_docs.md)

### `from_pretrained`

Occurrences: 4

Context: ...=None):         self.model = AutoModelForCausalLM.from_pretrained(             model_id,             dtype=compute_...

[View in documentation](test_hqq.py_docs.md)

### `gate_proj`

Occurrences: 2

Context: ...elf_attn.o_proj": q4_config,                 "mlp.gate_proj": q3_config,                 "mlp.up_proj": q3_co...

[View in documentation](test_hqq.py_docs.md)

### `group_size`

Occurrences: 9

Context: ...    """         quant_config = HqqConfig(nbits=8, group_size=64)          hqq_runner = HQQLLMRunner(          ...

[View in documentation](test_hqq.py_docs.md)

### `hqq.core.quantize`

Occurrences: 1

Context: ...    import torch  if is_hqq_available():     from hqq.core.quantize import HQQBackend, HQQLinear   class HQQLLMRunner...

[View in documentation](test_hqq.py_docs.md)

### `hqq_layer`

Occurrences: 7

Context: ...   gc.collect()   def check_hqqlayer(test_module, hqq_layer, batch_size=1, context_size=1024):     # Test HQQ...

[View in documentation](test_hqq.py_docs.md)

### `hqq_orig_config`

Occurrences: 2

Context: ...        quantization_config = HqqConfig()         hqq_orig_config = quantization_config.to_dict()          self.ass...

[View in documentation](test_hqq.py_docs.md)

### `hqq_runner`

Occurrences: 31

Context: ...nfig = HqqConfig(nbits=8, group_size=64)          hqq_runner = HQQLLMRunner(             model_id=MODEL_ID, qu...

[View in documentation](test_hqq.py_docs.md)

### `input_tensor`

Occurrences: 8

Context: ...h.float16, device=torch_device         )          input_tensor = torch.zeros((1, 8), dtype=torch.int32, device=t...

[View in documentation](test_hqq.py_docs.md)

### `is_hqq_available`

Occurrences: 2

Context: ...   torch_device, ) from transformers.utils import is_hqq_available, is_torch_available   if is_torch_available():   ...

[View in documentation](test_hqq.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ... from transformers.utils import is_hqq_available, is_torch_available   if is_torch_available():     import torch  if i...

[View in documentation](test_hqq.py_docs.md)

### `k_proj`

Occurrences: 1

Context: ...tn.q_proj": q4_config,                 "self_attn.k_proj": q4_config,                 "self_attn.v_proj": ...

[View in documentation](test_hqq.py_docs.md)

### `lm_head`

Occurrences: 1

Context: ...config,             },             skip_modules=["lm_head", "down_proj"],         )          hqq_runner = H...

[View in documentation](test_hqq.py_docs.md)

### `logits_loaded`

Occurrences: 4

Context: ...            with torch.no_grad():                 logits_loaded = model_loaded.forward(input_tensor).logits      ...

[View in documentation](test_hqq.py_docs.md)

### `logits_ref`

Occurrences: 4

Context: ... logits         with torch.no_grad():             logits_ref = hqq_runner.model.forward(input_tensor).logits  ...

[View in documentation](test_hqq.py_docs.md)

### `model_id`

Occurrences: 11

Context: ...near   class HQQLLMRunner:     def __init__(self, model_id, quant_config, compute_dtype, device, cache_dir=N...

[View in documentation](test_hqq.py_docs.md)

### `model_loaded`

Occurrences: 4

Context: ...   backend_empty_cache(torch_device)              model_loaded = AutoModelForCausalLM.from_pretrained(          ...

[View in documentation](test_hqq.py_docs.md)

### `no_grad`

Occurrences: 7

Context: ...pe,         )         / 10.0     )     with torch.no_grad():         outputs = hqq_layer(inputs)     test_m...

[View in documentation](test_hqq.py_docs.md)

### `o_proj`

Occurrences: 1

Context: ...tn.v_proj": q4_config,                 "self_attn.o_proj": q4_config,                 "mlp.gate_proj": q3_...

[View in documentation](test_hqq.py_docs.md)

### `q_proj`

Occurrences: 1

Context: ...      dynamic_config={                 "self_attn.q_proj": q4_config,                 "self_attn.k_proj": ...

[View in documentation](test_hqq.py_docs.md)

### `quant_config`

Occurrences: 30

Context: ...ss HQQLLMRunner:     def __init__(self, model_id, quant_config, compute_dtype, device, cache_dir=None):         ...

[View in documentation](test_hqq.py_docs.md)

### `quant_model`

Occurrences: 2

Context: ....logits          # Save         saved_model_id = "quant_model"         hqq_runner.model.save_pretrained(saved_m...

[View in documentation](test_hqq.py_docs.md)

### `quantization_config`

Occurrences: 4

Context: ...dtype,             device_map=device,             quantization_config=quant_config,             cache_dir=cache_dir,   ...

[View in documentation](test_hqq.py_docs.md)

### `remove_hook_from_module`

Occurrences: 1

Context: ...he model to a new device         accelerate.hooks.remove_hook_from_module(hqq_runner.model, recurse=True)          hqq_runn...

[View in documentation](test_hqq.py_docs.md)

### `require_accelerate`

Occurrences: 5

Context: ...sting_utils import (     backend_empty_cache,     require_accelerate,     require_deterministic_for_xpu,     require_h...

[View in documentation](test_hqq.py_docs.md)

### `require_deterministic_for_xpu`

Occurrences: 2

Context: ... backend_empty_cache,     require_accelerate,     require_deterministic_for_xpu,     require_hqq,     require_torch_accelerator, ...

[View in documentation](test_hqq.py_docs.md)

### `require_hqq`

Occurrences: 6

Context: ...ccelerate,     require_deterministic_for_xpu,     require_hqq,     require_torch_accelerator,     require_torch...

[View in documentation](test_hqq.py_docs.md)

### `require_torch_accelerator`

Occurrences: 6

Context: ...quire_deterministic_for_xpu,     require_hqq,     require_torch_accelerator,     require_torch_multi_accelerator,     slow,  ...

[View in documentation](test_hqq.py_docs.md)

### `require_torch_multi_accelerator`

Occurrences: 2

Context: ...  require_hqq,     require_torch_accelerator,     require_torch_multi_accelerator,     slow,     torch_device, ) from transformers....

[View in documentation](test_hqq.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...ory() as tmpdirname:             hqq_runner.model.save_pretrained(tmpdirname)              del hqq_runner.model    ...

[View in documentation](test_hqq.py_docs.md)

### `saved_model_id`

Occurrences: 2

Context: ...ward(input_tensor).logits          # Save         saved_model_id = "quant_model"         hqq_runner.model.save_pre...

[View in documentation](test_hqq.py_docs.md)

### `self_attn`

Occurrences: 12

Context: ...k_hqqlayer(self, hqq_runner.model.model.layers[0].self_attn.v_proj)         check_forward(self, hqq_runner.mo...

[View in documentation](test_hqq.py_docs.md)

### `set_backend`

Occurrences: 1

Context: ...self.device = self.model.device         HQQLinear.set_backend(HQQBackend.PYTORCH)   def cleanup():     backend_...

[View in documentation](test_hqq.py_docs.md)

### `skip_modules`

Occurrences: 1

Context: ...p.up_proj": q3_config,             },             skip_modules=["lm_head", "down_proj"],         )          hqq_...

[View in documentation](test_hqq.py_docs.md)

### `tearDown`

Occurrences: 4

Context: ...ire_hqq class HQQTest(unittest.TestCase):     def tearDown(self):         cleanup()      def test_fp16_quant...

[View in documentation](test_hqq.py_docs.md)

### `tempfile`

Occurrences: 2

Context: ...ntized model with bias         """         import tempfile          quant_config = HqqConfig(nbits=8, group_...

[View in documentation](test_hqq.py_docs.md)

### `test_fp16_quantized_model`

Occurrences: 2

Context: ...   def tearDown(self):         cleanup()      def test_fp16_quantized_model(self):         """         Simple LLM model testi...

[View in documentation](test_hqq.py_docs.md)

### `test_fp16_quantized_model_multipgpu`

Occurrences: 1

Context: ...   def tearDown(self):         cleanup()      def test_fp16_quantized_model_multipgpu(self):         """         Simple LLM model testi...

[View in documentation](test_hqq.py_docs.md)

### `test_model_serialization`

Occurrences: 1

Context: ...   def tearDown(self):         cleanup()      def test_model_serialization(self):         """         Simple HQQ LLM save/lo...

[View in documentation](test_hqq.py_docs.md)

### `test_model_serialization_dynamic_quant_with_skip`

Occurrences: 1

Context: ...ed - logits_ref).abs().mean().item(), 0)      def test_model_serialization_dynamic_quant_with_skip(self):         """         Simple HQQ LLM save/lo...

[View in documentation](test_hqq.py_docs.md)

### `test_module`

Occurrences: 6

Context: ...rch_device)     gc.collect()   def check_hqqlayer(test_module, hqq_layer, batch_size=1, context_size=1024):    ...

[View in documentation](test_hqq.py_docs.md)

### `test_quantized_model_fake_weight_dtype`

Occurrences: 1

Context: ...   check_forward(self, hqq_runner.model)      def test_quantized_model_fake_weight_dtype(self):         quant_config = HqqConfig(nbits=8, ...

[View in documentation](test_hqq.py_docs.md)

### `test_quantized_model_to_new_device_and_new_dtype`

Occurrences: 1

Context: ...   check_forward(self, hqq_runner.model)      def test_quantized_model_to_new_device_and_new_dtype(self):         """         Simple LLM model testi...

[View in documentation](test_hqq.py_docs.md)

### `test_save_and_load_quantized_model`

Occurrences: 1

Context: ...odel)      @require_deterministic_for_xpu     def test_save_and_load_quantized_model(self):         """         Test saving and loadin...

[View in documentation](test_hqq.py_docs.md)

### `test_to_dict`

Occurrences: 1

Context: ...q class HqqConfigTest(unittest.TestCase):     def test_to_dict(self):         """         Makes sure the config ...

[View in documentation](test_hqq.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...salLM, AutoTokenizer, HqqConfig from transformers.testing_utils import (     backend_empty_cache,     require_acc...

[View in documentation](test_hqq.py_docs.md)

### `to_dict`

Occurrences: 1

Context: ...g()         hqq_orig_config = quantization_config.to_dict()          self.assertEqual(quantization_config.q...

[View in documentation](test_hqq.py_docs.md)

### `torch`

Occurrences: 30

Context: ...h_available   if is_torch_available():     import torch  if is_hqq_available():     from hqq.core.quantiz...

[View in documentation](test_hqq.py_docs.md)

### `torch_device`

Occurrences: 17

Context: ...   require_torch_multi_accelerator,     slow,     torch_device, ) from transformers.utils import is_hqq_availabl...

[View in documentation](test_hqq.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...mport gc import unittest  import accelerate  from transformers import AutoModelForCausalLM, AutoTokenizer, HqqCo...

[View in documentation](test_hqq.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...toModelForCausalLM, AutoTokenizer, HqqConfig from transformers.testing_utils import (     backend_empty_cache,     require_acc...

[View in documentation](test_hqq.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...i_accelerator,     slow,     torch_device, ) from transformers.utils import is_hqq_available, is_torch_available   if ...

[View in documentation](test_hqq.py_docs.md)

### `unittest`

Occurrences: 6

Context: ... limitations under the License.  import gc import unittest  import accelerate  from transformers import Auto...

[View in documentation](test_hqq.py_docs.md)

### `up_proj`

Occurrences: 1

Context: ... "mlp.gate_proj": q3_config,                 "mlp.up_proj": q3_config,             },             skip_modu...

[View in documentation](test_hqq.py_docs.md)

### `v_proj`

Occurrences: 9

Context: ...(self, hqq_runner.model.model.layers[0].self_attn.v_proj)         check_forward(self, hqq_runner.model)   ...

[View in documentation](test_hqq.py_docs.md)

### `weight_quant_params`

Occurrences: 2

Context: ...el.model.layers[1].self_attn.v_proj.quant_config["weight_quant_params"]["nbits"], 4)         self.assertEqual(model.mod...

[View in documentation](test_hqq.py_docs.md)

