# Keywords: test_awq.py

**File**: `tests/quantization/autoawq/test_awq.py`
**Keywords extracted**: 141

---

## Keyword Index

### `AutoConfig`

Occurrences: 2

Context: ...unittest  import pytest  from transformers import AutoConfig, AutoModelForCausalLM, AutoTokenizer, AwqConfig, ...

[View in documentation](test_awq.py_docs.md)

### `AutoTokenizer`

Occurrences: 7

Context: ...sformers import AutoConfig, AutoModelForCausalLM, AutoTokenizer, AwqConfig, OPTForCausalLM from transformers.test...

[View in documentation](test_awq.py_docs.md)

### `AwqConfig`

Occurrences: 21

Context: ... AutoConfig, AutoModelForCausalLM, AutoTokenizer, AwqConfig, OPTForCausalLM from transformers.testing_utils i...

[View in documentation](test_awq.py_docs.md)

### `AwqConfigTest`

Occurrences: 1

Context: ..._empty_weights   @require_torch_accelerator class AwqConfigTest(unittest.TestCase):     def test_wrong_backend(se...

[View in documentation](test_awq.py_docs.md)

### `AwqFusedTest`

Occurrences: 1

Context: ...rator @require_auto_awq @require_accelerate class AwqFusedTest(unittest.TestCase):     model_name = "TheBloke/Mi...

[View in documentation](test_awq.py_docs.md)

### `AwqIPEXTest`

Occurrences: 1

Context: ...lerate @require_intel_extension_for_pytorch class AwqIPEXTest(unittest.TestCase):     def test_quantized_model_...

[View in documentation](test_awq.py_docs.md)

### `AwqScaleTest`

Occurrences: 1

Context: ...rator @require_auto_awq @require_accelerate class AwqScaleTest(unittest.TestCase):     model_name = "TechxGenus/...

[View in documentation](test_awq.py_docs.md)

### `AwqTest`

Occurrences: 1

Context: ...rator @require_auto_awq @require_accelerate class AwqTest(unittest.TestCase):     model_name = "TheBloke/Mi...

[View in documentation](test_awq.py_docs.md)

### `FlashAttention`

Occurrences: 3

Context: ...)[1] < 8,         "Skipping because RuntimeError: FlashAttention only supports Ampere GPUs or newer, so not suppor...

[View in documentation](test_awq.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2023 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_awq.py_docs.md)

### `LongTensor`

Occurrences: 2

Context: ...iple GPUs         """         dummy_input = torch.LongTensor([[0, 1, 0]]).to(torch_device)          quantized_...

[View in documentation](test_awq.py_docs.md)

### `OpenOrca`

Occurrences: 1

Context: ....TestCase):     model_name = "TheBloke/Mistral-7B-OpenOrca-AWQ"     model_revision = "7048b2af77d0dd1c81b000...

[View in documentation](test_awq.py_docs.md)

### `QuantAttentionFused`

Occurrences: 1

Context: ...ed_modules = False         fused_modules_name = ["QuantAttentionFused", "QuantFusedMLP", "FasterTransformerRMSNorm"]   ...

[View in documentation](test_awq.py_docs.md)

### `RuntimeError`

Occurrences: 3

Context: ...ce_properties()[1] < 8,         "Skipping because RuntimeError: FlashAttention only supports Ampere GPUs or newe...

[View in documentation](test_awq.py_docs.md)

### `ScaledActivation`

Occurrences: 2

Context: ..._model(self):         from awq.modules.act import ScaledActivation          """         Simple test that checks if t...

[View in documentation](test_awq.py_docs.md)

### `TechxGenus`

Occurrences: 2

Context: ...wqScaleTest(unittest.TestCase):     model_name = "TechxGenus/starcoder2-3b-AWQ"      def test_load_quantized_m...

[View in documentation](test_awq.py_docs.md)

### `TemporaryDirectory`

Occurrences: 2

Context: ...aved and loaded         """         with tempfile.TemporaryDirectory() as tmpdirname:             self.quantized_model...

[View in documentation](test_awq.py_docs.md)

### `TestCase`

Occurrences: 5

Context: ...re_torch_accelerator class AwqConfigTest(unittest.TestCase):     def test_wrong_backend(self):         """  ...

[View in documentation](test_awq.py_docs.md)

### `TheBloke`

Occurrences: 5

Context: ...ass AwqTest(unittest.TestCase):     model_name = "TheBloke/Mistral-7B-v0.1-AWQ"     dummy_transformers_model...

[View in documentation](test_awq.py_docs.md)

### `TinyLlama`

Occurrences: 2

Context: ...orCausalLM.from_pretrained(             "TheBloke/TinyLlama-1.1B-Chat-v0.3-AWQ",             quantization_con...

[View in documentation](test_awq.py_docs.md)

### `ValueError`

Occurrences: 5

Context: ...AwqConfig(bits=4)          with self.assertRaises(ValueError):             AwqConfig(bits=4, backend="")      ...

[View in documentation](test_awq.py_docs.md)

### `WQLinear_GEMM`

Occurrences: 3

Context: ...       """         from awq.modules.linear import WQLinear_GEMM, WQLinear_GEMV          from transformers.integra...

[View in documentation](test_awq.py_docs.md)

### `_check_fused_modules`

Occurrences: 6

Context: ...cache(torch_device)         gc.collect()      def _check_fused_modules(self, model):         has_fused_modules = False  ...

[View in documentation](test_awq.py_docs.md)

### `accelerate`

Occurrences: 1

Context: ...ort torch  if is_accelerate_available():     from accelerate import init_empty_weights   @require_torch_accele...

[View in documentation](test_awq.py_docs.md)

### `awq.modules.act`

Occurrences: 1

Context: ...def test_load_quantized_model(self):         from awq.modules.act import ScaledActivation          """         Simp...

[View in documentation](test_awq.py_docs.md)

### `awq.modules.linear`

Occurrences: 1

Context: ... been converted properly         """         from awq.modules.linear import WQLinear_GEMM, WQLinear_GEMV          from...

[View in documentation](test_awq.py_docs.md)

### `backend_empty_cache`

Occurrences: 3

Context: ...alLM from transformers.testing_utils import (     backend_empty_cache,     get_device_properties,     require_accelerat...

[View in documentation](test_awq.py_docs.md)

### `block_sparse_moe`

Occurrences: 1

Context: ... self.assertTrue(isinstance(model.model.layers[0].block_sparse_moe.gate, torch.nn.Linear))      @unittest.skipIf(   ...

[View in documentation](test_awq.py_docs.md)

### `config_to_dict`

Occurrences: 3

Context: ...  quantization_config = AwqConfig(bits=4)         config_to_dict = quantization_config.to_dict()          for key ...

[View in documentation](test_awq.py_docs.md)

### `custom_mapping_model_id`

Occurrences: 3

Context: ...= "7048b2af77d0dd1c81b000b19d73f9cc8950b510"      custom_mapping_model_id = "TheBloke/Mistral-7B-v0.1-AWQ"     custom_model...

[View in documentation](test_awq.py_docs.md)

### `custom_model_revision`

Occurrences: 3

Context: ...ing_model_id = "TheBloke/Mistral-7B-v0.1-AWQ"     custom_model_revision = "f186bcfa9edbe2a4334262ec1e67f23e53ed1ae7"     ...

[View in documentation](test_awq.py_docs.md)

### `device_map`

Occurrences: 11

Context: ...versity of York. I am a very creative",     ]     device_map = torch_device      # called only once for all te...

[View in documentation](test_awq.py_docs.md)

### `device_type`

Occurrences: 3

Context: ... function         support_llm_awq = False         device_type, major, _ = get_device_properties()         if de...

[View in documentation](test_awq.py_docs.md)

### `do_fuse`

Occurrences: 6

Context: ..._config = AwqConfig(bits=4, fuse_max_seq_len=128, do_fuse=True)          model = AutoModelForCausalLM.from_...

[View in documentation](test_awq.py_docs.md)

### `do_sample`

Occurrences: 1

Context: ...ken_id         output = model.generate(input_ids, do_sample=False, max_length=20, pad_token_id=pad_token_id) ...

[View in documentation](test_awq.py_docs.md)

### `down_proj`

Occurrences: 1

Context: ...                 "mlp": ["gate_proj", "up_proj", "down_proj"],                 "layernorm": ["input_layernorm...

[View in documentation](test_awq.py_docs.md)

### `dummy_input`

Occurrences: 2

Context: ...g properly with multiple GPUs         """         dummy_input = torch.LongTensor([[0, 1, 0]]).to(torch_device) ...

[View in documentation](test_awq.py_docs.md)

### `dummy_transformers_model_name`

Occurrences: 1

Context: ...  model_name = "TheBloke/Mistral-7B-v0.1-AWQ"     dummy_transformers_model_name = "bigscience/bloom-560m"     model_with_no_k_pro...

[View in documentation](test_awq.py_docs.md)

### `eos_token`

Occurrences: 1

Context: ...del_name)         tokenizer.pad_token = tokenizer.eos_token          inputs = tokenizer([self.prompt, self.pr...

[View in documentation](test_awq.py_docs.md)

### `eos_token_id`

Occurrences: 2

Context: ...sion)          tokenizer.pad_token_id = tokenizer.eos_token_id         inputs = tokenizer([self.prompt, self.pro...

[View in documentation](test_awq.py_docs.md)

### `expected_output`

Occurrences: 2

Context: ...de(output[0], skip_special_tokens=True))          expected_output = (             "How to make a cake with a round ...

[View in documentation](test_awq.py_docs.md)

### `flash_attn_test`

Occurrences: 4

Context: ...lash_attn     @require_torch_gpu     @pytest.mark.flash_attn_test     def test_generation_fused(self):         """ ...

[View in documentation](test_awq.py_docs.md)

### `from_dict`

Occurrences: 1

Context: ...autoawq"}         quantization_config = AwqConfig.from_dict(dict)          self.assertEqual(dict["bits"], qua...

[View in documentation](test_awq.py_docs.md)

### `from_pretrained`

Occurrences: 23

Context: ...        """         cls.tokenizer = AutoTokenizer.from_pretrained(cls.model_name)         cls.quantized_model = Aut...

[View in documentation](test_awq.py_docs.md)

### `fuse_max_seq_len`

Occurrences: 7

Context: ..."         quantization_config = AwqConfig(bits=4, fuse_max_seq_len=128, do_fuse=True)          model = AutoModelForC...

[View in documentation](test_awq.py_docs.md)

### `fused_modules_name`

Occurrences: 2

Context: ...model):         has_fused_modules = False         fused_modules_name = ["QuantAttentionFused", "QuantFusedMLP", "Faste...

[View in documentation](test_awq.py_docs.md)

### `gate_proj`

Occurrences: 1

Context: ...j", "v_proj", "o_proj"],                 "mlp": ["gate_proj", "up_proj", "down_proj"],                 "layer...

[View in documentation](test_awq.py_docs.md)

### `generate_kwargs`

Occurrences: 1

Context: ...ANT:"          outputs = pipe(url, prompt=prompt, generate_kwargs={"max_new_tokens": 100})         EXPECTED_OUTPUT ...

[View in documentation](test_awq.py_docs.md)

### `generated_text`

Occurrences: 1

Context: ...g the toy."          self.assertEqual(outputs[0]["generated_text"], EXPECTED_OUTPUT)      @pytest.mark.flash_attn_...

[View in documentation](test_awq.py_docs.md)

### `get_device_properties`

Occurrences: 8

Context: ...sting_utils import (     backend_empty_cache,     get_device_properties,     require_accelerate,     require_auto_awq,   ...

[View in documentation](test_awq.py_docs.md)

### `has_fused_modules`

Occurrences: 3

Context: ...   def _check_fused_modules(self, model):         has_fused_modules = False         fused_modules_name = ["QuantAtten...

[View in documentation](test_awq.py_docs.md)

### `hf_device_map`

Occurrences: 1

Context: ...          self.assertTrue(len(set(quantized_model.hf_device_map.values())) >= 2)          output = quantized_mode...

[View in documentation](test_awq.py_docs.md)

### `hidden_size`

Occurrences: 1

Context: ...             "use_alibi": False,                 "hidden_size": 4096,                 "num_attention_heads": 32...

[View in documentation](test_awq.py_docs.md)

### `init_empty_weights`

Occurrences: 3

Context: ...ccelerate_available():     from accelerate import init_empty_weights   @require_torch_accelerator class AwqConfigTest(...

[View in documentation](test_awq.py_docs.md)

### `input_ids`

Occurrences: 14

Context: ...zed model is working properly         """         input_ids = self.tokenizer(self.input_text, return_tensors=...

[View in documentation](test_awq.py_docs.md)

### `input_layernorm`

Occurrences: 1

Context: ...oj", "down_proj"],                 "layernorm": ["input_layernorm", "post_attention_layernorm", "norm"],           ...

[View in documentation](test_awq.py_docs.md)

### `input_text`

Occurrences: 7

Context: ..."hf-internal-testing/opt-125m-awq-no-k-proj"      input_text = "Hello my name is"      EXPECTED_OUTPUT = set()...

[View in documentation](test_awq.py_docs.md)

### `is_accelerate_available`

Occurrences: 2

Context: ...   torch_device, ) from transformers.utils import is_accelerate_available, is_torch_available   if is_torch_available():   ...

[View in documentation](test_awq.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...ransformers.utils import is_accelerate_available, is_torch_available   if is_torch_available():     import torch  if i...

[View in documentation](test_awq.py_docs.md)

### `k_proj`

Occurrences: 2

Context: ...quantized_model.model.decoder.layers[0].self_attn.k_proj, torch.nn.Linear))         self.assertFalse(isins...

[View in documentation](test_awq.py_docs.md)

### `lm_head`

Occurrences: 1

Context: ...fig=quantization_config, modules_to_not_convert=["lm_head"]         )         nb_awq_linear = 0         for...

[View in documentation](test_awq.py_docs.md)

### `max_length`

Occurrences: 1

Context: ...tput = model.generate(input_ids, do_sample=False, max_length=20, pad_token_id=pad_token_id)         print(toke...

[View in documentation](test_awq.py_docs.md)

### `max_new_tokens`

Occurrences: 12

Context: ...tput = self.quantized_model.generate(**input_ids, max_new_tokens=40)         self.assertIn(self.tokenizer.decode(o...

[View in documentation](test_awq.py_docs.md)

### `mixtral_model_name`

Occurrences: 3

Context: ...= "f186bcfa9edbe2a4334262ec1e67f23e53ed1ae7"      mixtral_model_name = "casperhansen/mixtral-instruct-awq"     mixtral...

[View in documentation](test_awq.py_docs.md)

### `mixtral_model_revision`

Occurrences: 2

Context: ...el_name = "casperhansen/mixtral-instruct-awq"     mixtral_model_revision = "87dd4ec502dde74fb3a624835c776b000d190c3b"     ...

[View in documentation](test_awq.py_docs.md)

### `model_id`

Occurrences: 6

Context: ...tions.awq import replace_with_awq_linear          model_id = "facebook/opt-350m"         config = AutoConfig...

[View in documentation](test_awq.py_docs.md)

### `model_kwargs`

Occurrences: 1

Context: ...dal_model_name,             device=0,             model_kwargs={                 "quantization_config": quantiza...

[View in documentation](test_awq.py_docs.md)

### `model_name`

Occurrences: 14

Context: ..._accelerate class AwqTest(unittest.TestCase):     model_name = "TheBloke/Mistral-7B-v0.1-AWQ"     dummy_transf...

[View in documentation](test_awq.py_docs.md)

### `model_revision`

Occurrences: 6

Context: ...del_name = "TheBloke/Mistral-7B-OpenOrca-AWQ"     model_revision = "7048b2af77d0dd1c81b000b19d73f9cc8950b510"     ...

[View in documentation](test_awq.py_docs.md)

### `model_with_no_k_proj_quantized`

Occurrences: 2

Context: ...sformers_model_name = "bigscience/bloom-560m"     model_with_no_k_proj_quantized = "hf-internal-testing/opt-125m-awq-no-k-proj"   ...

[View in documentation](test_awq.py_docs.md)

### `modules_not_to_convert`

Occurrences: 1

Context: ...l(nb_linears, nb_awq_linear)          # Try with `modules_not_to_convert`         with init_empty_weights():             m...

[View in documentation](test_awq.py_docs.md)

### `modules_to_fuse`

Occurrences: 1

Context: ...=4,             fuse_max_seq_len=512,             modules_to_fuse={                 "attention": ["q_proj", "k_proj...

[View in documentation](test_awq.py_docs.md)

### `modules_to_not_convert`

Occurrences: 2

Context: ...  model, quantization_config=quantization_config, modules_to_not_convert=["lm_head"]         )         nb_awq_linear = 0  ...

[View in documentation](test_awq.py_docs.md)

### `multi_modal_model_code_revision`

Occurrences: 2

Context: ...l_model_name = "ybelkada/llava-1.5-7b-hf-awq"     multi_modal_model_code_revision = "ad108a50f5b9e681bdd7378409f57b7fa59a7442"     ...

[View in documentation](test_awq.py_docs.md)

### `multi_modal_model_name`

Occurrences: 2

Context: ...= "87dd4ec502dde74fb3a624835c776b000d190c3b"      multi_modal_model_name = "ybelkada/llava-1.5-7b-hf-awq"     multi_modal_...

[View in documentation](test_awq.py_docs.md)

### `named_modules`

Occurrences: 1

Context: ...nsformerRMSNorm"]          for _, module in model.named_modules():             if module.__class__.__name__ in fu...

[View in documentation](test_awq.py_docs.md)

### `nb_awq_linear`

Occurrences: 6

Context: ... quantization_config=quantization_config)         nb_awq_linear = 0         for module in model.modules():       ...

[View in documentation](test_awq.py_docs.md)

### `nb_linears`

Occurrences: 4

Context: ...          model = OPTForCausalLM(config)          nb_linears = 0         for module in model.modules():       ...

[View in documentation](test_awq.py_docs.md)

### `num_attention_heads`

Occurrences: 1

Context: ...            "hidden_size": 4096,                 "num_attention_heads": 32,                 "num_key_value_heads": 8,  ...

[View in documentation](test_awq.py_docs.md)

### `num_key_value_heads`

Occurrences: 1

Context: ...      "num_attention_heads": 32,                 "num_key_value_heads": 8,             },         )          model = Au...

[View in documentation](test_awq.py_docs.md)

### `o_proj`

Occurrences: 1

Context: ...     "attention": ["q_proj", "k_proj", "v_proj", "o_proj"],                 "mlp": ["gate_proj", "up_proj"...

[View in documentation](test_awq.py_docs.md)

### `pad_token`

Occurrences: 1

Context: ...rained(self.mixtral_model_name)         tokenizer.pad_token = tokenizer.eos_token          inputs = tokenizer...

[View in documentation](test_awq.py_docs.md)

### `pad_token_id`

Occurrences: 4

Context: ... revision=self.model_revision)          tokenizer.pad_token_id = tokenizer.eos_token_id         inputs = tokeniz...

[View in documentation](test_awq.py_docs.md)

### `pipeline`

Occurrences: 2

Context: ...ava_fused(self):         from transformers import pipeline          quantization_config = AwqConfig(do_fuse=...

[View in documentation](test_awq.py_docs.md)

### `post_attention_layernorm`

Occurrences: 1

Context: ...                "layernorm": ["input_layernorm", "post_attention_layernorm", "norm"],                 "use_alibi": False,   ...

[View in documentation](test_awq.py_docs.md)

### `pytest`

Occurrences: 5

Context: ...import gc import tempfile import unittest  import pytest  from transformers import AutoConfig, AutoModelFo...

[View in documentation](test_awq.py_docs.md)

### `q_proj`

Occurrences: 1

Context: ... modules_to_fuse={                 "attention": ["q_proj", "k_proj", "v_proj", "o_proj"],                 ...

[View in documentation](test_awq.py_docs.md)

### `quantization_config`

Occurrences: 42

Context: ...the same as the config object         """         quantization_config = AwqConfig(bits=4)         config_to_dict = quan...

[View in documentation](test_awq.py_docs.md)

### `quantized_model`

Occurrences: 18

Context: ...nizer.from_pretrained(cls.model_name)         cls.quantized_model = AutoModelForCausalLM.from_pretrained(cls.model_...

[View in documentation](test_awq.py_docs.md)

### `replace_with_awq_linear`

Occurrences: 3

Context: ...        from transformers.integrations.awq import replace_with_awq_linear          model_id = "facebook/opt-350m"         c...

[View in documentation](test_awq.py_docs.md)

### `require_accelerate`

Occurrences: 5

Context: ...ckend_empty_cache,     get_device_properties,     require_accelerate,     require_auto_awq,     require_flash_attn,   ...

[View in documentation](test_awq.py_docs.md)

### `require_auto_awq`

Occurrences: 5

Context: ...et_device_properties,     require_accelerate,     require_auto_awq,     require_flash_attn,     require_intel_extens...

[View in documentation](test_awq.py_docs.md)

### `require_flash_attn`

Occurrences: 5

Context: ...    require_accelerate,     require_auto_awq,     require_flash_attn,     require_intel_extension_for_pytorch,     req...

[View in documentation](test_awq.py_docs.md)

### `require_intel_extension_for_pytorch`

Occurrences: 2

Context: ...    require_auto_awq,     require_flash_attn,     require_intel_extension_for_pytorch,     require_torch_accelerator,     require_torch...

[View in documentation](test_awq.py_docs.md)

### `require_torch_accelerator`

Occurrences: 5

Context: ...ttn,     require_intel_extension_for_pytorch,     require_torch_accelerator,     require_torch_gpu,     require_torch_multi_a...

[View in documentation](test_awq.py_docs.md)

### `require_torch_gpu`

Occurrences: 4

Context: ...n_for_pytorch,     require_torch_accelerator,     require_torch_gpu,     require_torch_multi_accelerator,     require...

[View in documentation](test_awq.py_docs.md)

### `require_torch_multi_accelerator`

Occurrences: 2

Context: ...ire_torch_accelerator,     require_torch_gpu,     require_torch_multi_accelerator,     require_torch_multi_gpu,     slow,     torch...

[View in documentation](test_awq.py_docs.md)

### `require_torch_multi_gpu`

Occurrences: 3

Context: ...rch_gpu,     require_torch_multi_accelerator,     require_torch_multi_gpu,     slow,     torch_device, ) from transformers....

[View in documentation](test_awq.py_docs.md)

### `return_tensors`

Occurrences: 11

Context: ...      input_ids = self.tokenizer(self.input_text, return_tensors="pt").to(torch_device)          output = self.qua...

[View in documentation](test_awq.py_docs.md)

### `save_pretrained`

Occurrences: 3

Context: ...) as tmpdirname:             self.quantized_model.save_pretrained(tmpdirname)             model = AutoModelForCausa...

[View in documentation](test_awq.py_docs.md)

### `self_attn`

Occurrences: 2

Context: ...sinstance(quantized_model.model.decoder.layers[0].self_attn.k_proj, torch.nn.Linear))         self.assertFals...

[View in documentation](test_awq.py_docs.md)

### `setUpClass`

Occurrences: 1

Context: ...r all test in this class     @classmethod     def setUpClass(cls):         """         Setup quantized model  ...

[View in documentation](test_awq.py_docs.md)

### `skip_special_tokens`

Occurrences: 12

Context: ...   self.assertIn(self.tokenizer.decode(output[0], skip_special_tokens=True), self.EXPECTED_OUTPUT)      def test_raise_...

[View in documentation](test_awq.py_docs.md)

### `support_llm_awq`

Occurrences: 4

Context: ...uda and xpu devices can run this function         support_llm_awq = False         device_type, major, _ = get_devic...

[View in documentation](test_awq.py_docs.md)

### `tearDown`

Occurrences: 2

Context: ...s.model_name, device_map=cls.device_map)      def tearDown(self):         gc.collect()         backend_empty...

[View in documentation](test_awq.py_docs.md)

### `tempfile`

Occurrences: 3

Context: ... limitations under the License.  import gc import tempfile import unittest  import pytest  from transformers...

[View in documentation](test_awq.py_docs.md)

### `test_from_dict`

Occurrences: 1

Context: ...ation_config, key), config_to_dict[key])      def test_from_dict(self):         """         Simple test that check...

[View in documentation](test_awq.py_docs.md)

### `test_fused_modules_to_not_convert`

Occurrences: 1

Context: ...       model.save_pretrained(tmpdirname)      def test_fused_modules_to_not_convert(self):         """         Test if fused + module...

[View in documentation](test_awq.py_docs.md)

### `test_generation_custom_model`

Occurrences: 1

Context: ...rted on GPU with capability < 8.0",     )     def test_generation_custom_model(self):         """         Test generation qualit...

[View in documentation](test_awq.py_docs.md)

### `test_generation_fused`

Occurrences: 1

Context: ...orch_gpu     @pytest.mark.flash_attn_test     def test_generation_fused(self):         """         Test generation qualit...

[View in documentation](test_awq.py_docs.md)

### `test_generation_fused_batched`

Occurrences: 1

Context: ...rted on GPU with capability < 8.0",     )     def test_generation_fused_batched(self):         """         Test generation qualit...

[View in documentation](test_awq.py_docs.md)

### `test_generation_llava_fused`

Occurrences: 1

Context: ..._tokens=True), self.EXPECTED_GENERATION)      def test_generation_llava_fused(self):         from transformers import pipeline ...

[View in documentation](test_awq.py_docs.md)

### `test_generation_mixtral_fused`

Occurrences: 1

Context: ...on="Not enough GPU memory on CI runners")     def test_generation_mixtral_fused(self):         """         Text generation test f...

[View in documentation](test_awq.py_docs.md)

### `test_load_quantized_model`

Occurrences: 1

Context: ...el_name = "TechxGenus/starcoder2-3b-AWQ"      def test_load_quantized_model(self):         from awq.modules.act import Scaled...

[View in documentation](test_awq.py_docs.md)

### `test_quantized_model`

Occurrences: 1

Context: ...sertEqual(nb_linears - 1, nb_awq_linear)      def test_quantized_model(self):         """         Simple test that check...

[View in documentation](test_awq.py_docs.md)

### `test_quantized_model_bf16`

Occurrences: 1

Context: ...quantization_config=quantization_config)      def test_quantized_model_bf16(self):         """         Simple test that check...

[View in documentation](test_awq.py_docs.md)

### `test_quantized_model_conversion`

Occurrences: 1

Context: ...cache(torch_device)         gc.collect()      def test_quantized_model_conversion(self):         """         Simple test that check...

[View in documentation](test_awq.py_docs.md)

### `test_quantized_model_exllama`

Occurrences: 1

Context: ...CTED_OUTPUT_BF16)      @require_torch_gpu     def test_quantized_model_exllama(self):         """         Simple test that check...

[View in documentation](test_awq.py_docs.md)

### `test_quantized_model_ipex`

Occurrences: 1

Context: ...rch class AwqIPEXTest(unittest.TestCase):     def test_quantized_model_ipex(self):         """         Simple test that check...

[View in documentation](test_awq.py_docs.md)

### `test_quantized_model_multi_accelerator`

Occurrences: 1

Context: ...UT)      @require_torch_multi_accelerator     def test_quantized_model_multi_accelerator(self):         """         Simple test that check...

[View in documentation](test_awq.py_docs.md)

### `test_quantized_model_no_device_map`

Occurrences: 1

Context: ...ens=True), self.EXPECTED_OUTPUT_EXLLAMA)      def test_quantized_model_no_device_map(self):         """         Simple test that check...

[View in documentation](test_awq.py_docs.md)

### `test_quantized_model_no_k_proj_quantized`

Occurrences: 1

Context: ...cial_tokens=True), self.EXPECTED_OUTPUT)      def test_quantized_model_no_k_proj_quantized(self):         """         Simple test that check...

[View in documentation](test_awq.py_docs.md)

### `test_raise_if_non_quantized`

Occurrences: 1

Context: ...cial_tokens=True), self.EXPECTED_OUTPUT)      def test_raise_if_non_quantized(self):         model_id = "facebook/opt-125m"    ...

[View in documentation](test_awq.py_docs.md)

### `test_raise_save_pretrained`

Occurrences: 1

Context: ...odules fusing not performed correctly!")      def test_raise_save_pretrained(self):         """         Test that `save_pretra...

[View in documentation](test_awq.py_docs.md)

### `test_save_pretrained`

Occurrences: 1

Context: ...cial_tokens=True), self.EXPECTED_OUTPUT)      def test_save_pretrained(self):         """         Simple test that check...

[View in documentation](test_awq.py_docs.md)

### `test_to_dict`

Occurrences: 1

Context: ...    AwqConfig(bits=4, backend="llm-awq")      def test_to_dict(self):         """         Simple test that check...

[View in documentation](test_awq.py_docs.md)

### `test_wrong_backend`

Occurrences: 1

Context: ...r class AwqConfigTest(unittest.TestCase):     def test_wrong_backend(self):         """         Simple test that check...

[View in documentation](test_awq.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...izer, AwqConfig, OPTForCausalLM from transformers.testing_utils import (     backend_empty_cache,     get_device_...

[View in documentation](test_awq.py_docs.md)

### `to_dict`

Occurrences: 1

Context: ...s=4)         config_to_dict = quantization_config.to_dict()          for key in config_to_dict:            ...

[View in documentation](test_awq.py_docs.md)

### `to_not_convert`

Occurrences: 1

Context: ...elf):         """         Test if fused + modules to_not_convert work as expected         """         model_id = "...

[View in documentation](test_awq.py_docs.md)

### `torch`

Occurrences: 9

Context: ...h_available   if is_torch_available():     import torch  if is_accelerate_available():     from accelerat...

[View in documentation](test_awq.py_docs.md)

### `torch_device`

Occurrences: 25

Context: ...rator,     require_torch_multi_gpu,     slow,     torch_device, ) from transformers.utils import is_accelerate_a...

[View in documentation](test_awq.py_docs.md)

### `transformers`

Occurrences: 5

Context: ...ort tempfile import unittest  import pytest  from transformers import AutoConfig, AutoModelForCausalLM, AutoToke...

[View in documentation](test_awq.py_docs.md)

### `transformers.integrations.awq`

Occurrences: 1

Context: ...import WQLinear_GEMM, WQLinear_GEMV          from transformers.integrations.awq import replace_with_awq_linear          model_id ...

[View in documentation](test_awq.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...LM, AutoTokenizer, AwqConfig, OPTForCausalLM from transformers.testing_utils import (     backend_empty_cache,     get_device_...

[View in documentation](test_awq.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...rch_multi_gpu,     slow,     torch_device, ) from transformers.utils import is_accelerate_available, is_torch_availabl...

[View in documentation](test_awq.py_docs.md)

### `unittest`

Occurrences: 10

Context: ...er the License.  import gc import tempfile import unittest  import pytest  from transformers import AutoConf...

[View in documentation](test_awq.py_docs.md)

### `up_proj`

Occurrences: 1

Context: ... "o_proj"],                 "mlp": ["gate_proj", "up_proj", "down_proj"],                 "layernorm": ["in...

[View in documentation](test_awq.py_docs.md)

### `use_alibi`

Occurrences: 1

Context: ...t_attention_layernorm", "norm"],                 "use_alibi": False,                 "hidden_size": 4096,    ...

[View in documentation](test_awq.py_docs.md)

### `v_proj`

Occurrences: 2

Context: ...quantized_model.model.decoder.layers[0].self_attn.v_proj, torch.nn.Linear))          EXPECTED_OUTPUT = tor...

[View in documentation](test_awq.py_docs.md)

### `zero_point`

Occurrences: 3

Context: ... the dict         """         dict = {"bits": 2, "zero_point": False, "backend": "autoawq"}         quantizati...

[View in documentation](test_awq.py_docs.md)

