# Keywords: test_bitnet.py

**File**: `tests/quantization/bitnet_integration/test_bitnet.py`
**Keywords extracted**: 88

---

## Keyword Index

### `AutoConfig`

Occurrences: 2

Context: ...c import unittest  from transformers import (     AutoConfig,     AutoModelForCausalLM,     AutoTokenizer,    ...

[View in documentation](test_bitnet.py_docs.md)

### `AutoTokenizer`

Occurrences: 2

Context: ...t (     AutoConfig,     AutoModelForCausalLM,     AutoTokenizer,     BitNetQuantConfig,     OPTForCausalLM, ) fro...

[View in documentation](test_bitnet.py_docs.md)

### `BitLinear`

Occurrences: 5

Context: ...f):         from transformers.integrations import BitLinear, replace_with_bitnet_linear          model_id = "...

[View in documentation](test_bitnet.py_docs.md)

### `BitNet`

Occurrences: 1

Context: ...ar_shape(self):         """         test that the BitNet layer weight shapes are correct, and the weight_s...

[View in documentation](test_bitnet.py_docs.md)

### `BitNetQuantConfig`

Occurrences: 2

Context: ...     AutoModelForCausalLM,     AutoTokenizer,     BitNetQuantConfig,     OPTForCausalLM, ) from transformers.testing_...

[View in documentation](test_bitnet.py_docs.md)

### `BitNetQuantConfigTest`

Occurrences: 1

Context: ..._empty_weights   @require_torch_accelerator class BitNetQuantConfigTest(unittest.TestCase):     def test_to_dict(self):  ...

[View in documentation](test_bitnet.py_docs.md)

### `BitNetSerializationTest`

Occurrences: 1

Context: ...quire_torch_accelerator @require_accelerate class BitNetSerializationTest(unittest.TestCase):     def test_model_serializat...

[View in documentation](test_bitnet.py_docs.md)

### `BitNetTest`

Occurrences: 1

Context: ...quire_torch_accelerator @require_accelerate class BitNetTest(unittest.TestCase):     model_name = "HF1BitLLM/L...

[View in documentation](test_bitnet.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_bitnet.py_docs.md)

### `SimpleLinearModule`

Occurrences: 2

Context: ...s = 1024         in_features = 512          class SimpleLinearModule(torch.nn.Module):             """             Sim...

[View in documentation](test_bitnet.py_docs.md)

### `TestCase`

Occurrences: 3

Context: ..._accelerator class BitNetQuantConfigTest(unittest.TestCase):     def test_to_dict(self):         """        ...

[View in documentation](test_bitnet.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...o test BitLinear             """              def __init__(                 self,                 in_feature...

[View in documentation](test_bitnet.py_docs.md)

### `accelerate`

Occurrences: 1

Context: ...ort torch  if is_accelerate_available():     from accelerate import init_empty_weights   @require_torch_accele...

[View in documentation](test_bitnet.py_docs.md)

### `activation_quant`

Occurrences: 1

Context: ...ut tensor         quantized_tensor, scale = layer.activation_quant(input_tensor)          # Verify the output quanti...

[View in documentation](test_bitnet.py_docs.md)

### `backend_empty_cache`

Occurrences: 3

Context: ...M, ) from transformers.testing_utils import (     backend_empty_cache,     require_accelerate,     require_torch_accele...

[View in documentation](test_bitnet.py_docs.md)

### `config_to_dict`

Occurrences: 3

Context: ...quantization_config = BitNetQuantConfig()         config_to_dict = quantization_config.to_dict()          for key ...

[View in documentation](test_bitnet.py_docs.md)

### `device_map`

Occurrences: 3

Context: ...oModelForCausalLM.from_pretrained(cls.model_name, device_map=torch_device)      def tearDown(self):         gc...

[View in documentation](test_bitnet.py_docs.md)

### `do_sample`

Occurrences: 1

Context: ...ed_model.generate(**input_ids, max_new_tokens=11, do_sample=False)         self.assertEqual(self.tokenizer.de...

[View in documentation](test_bitnet.py_docs.md)

### `down_proj`

Occurrences: 1

Context: ...p_down = self.quantized_model.model.layers[0].mlp.down_proj.weight          self.assertEqual(self_attn_q.dtyp...

[View in documentation](test_bitnet.py_docs.md)

### `expected_output`

Occurrences: 2

Context: ...t_text = "What are we having for dinner?"         expected_output = "What are we having for dinner? What are we goi...

[View in documentation](test_bitnet.py_docs.md)

### `forward`

Occurrences: 3

Context: ...eatures=out_features, bias=bias)              def forward(self, x):                 return self.linear(x)  ...

[View in documentation](test_bitnet.py_docs.md)

### `from_pretrained`

Occurrences: 5

Context: ...        """         cls.tokenizer = AutoTokenizer.from_pretrained(cls.model_name)         cls.quantized_model = Aut...

[View in documentation](test_bitnet.py_docs.md)

### `gate_proj`

Occurrences: 1

Context: ...p_gate = self.quantized_model.model.layers[0].mlp.gate_proj.weight         mlp_up = self.quantized_model.mode...

[View in documentation](test_bitnet.py_docs.md)

### `in_features`

Occurrences: 7

Context: ...tions import BitLinear          layer = BitLinear(in_features=4, out_features=2, bias=False, dtype=torch.float3...

[View in documentation](test_bitnet.py_docs.md)

### `init_empty_weights`

Occurrences: 2

Context: ...ccelerate_available():     from accelerate import init_empty_weights   @require_torch_accelerator class BitNetQuantCon...

[View in documentation](test_bitnet.py_docs.md)

### `input_ids`

Occurrences: 2

Context: ...are we going to do for fun this weekend?"         input_ids = self.tokenizer(input_text, return_tensors="pt")...

[View in documentation](test_bitnet.py_docs.md)

### `input_tensor`

Occurrences: 7

Context: ....float32)         layer.to(torch_device)          input_tensor = torch.tensor([1.0, -1.0, -1.0, 1.0], dtype=torc...

[View in documentation](test_bitnet.py_docs.md)

### `input_text`

Occurrences: 2

Context: ...zed model is working properly         """         input_text = "What are we having for dinner?"         expect...

[View in documentation](test_bitnet.py_docs.md)

### `is_accelerate_available`

Occurrences: 2

Context: ...   torch_device, ) from transformers.utils import is_accelerate_available, is_torch_available   if is_torch_available():   ...

[View in documentation](test_bitnet.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...ransformers.utils import is_accelerate_available, is_torch_available   if is_torch_available():     import torch  if i...

[View in documentation](test_bitnet.py_docs.md)

### `k_proj`

Occurrences: 1

Context: ... = self.quantized_model.model.layers[0].self_attn.k_proj.weight         self_attn_v = self.quantized_model...

[View in documentation](test_bitnet.py_docs.md)

### `logits_loaded`

Occurrences: 2

Context: ...evice)          with torch.no_grad():             logits_loaded = model_loaded.forward(input_tensor).logits      ...

[View in documentation](test_bitnet.py_docs.md)

### `logits_ref`

Occurrences: 2

Context: ...evice)          with torch.no_grad():             logits_ref = quantized_model.forward(input_tensor).logits   ...

[View in documentation](test_bitnet.py_docs.md)

### `max_new_tokens`

Occurrences: 1

Context: ...tput = self.quantized_model.generate(**input_ids, max_new_tokens=11, do_sample=False)         self.assertEqual(sel...

[View in documentation](test_bitnet.py_docs.md)

### `mlp_down`

Occurrences: 2

Context: ..._model.model.layers[0].mlp.up_proj.weight         mlp_down = self.quantized_model.model.layers[0].mlp.down_p...

[View in documentation](test_bitnet.py_docs.md)

### `mlp_gate`

Occurrences: 2

Context: ...l.model.layers[0].self_attn.o_proj.weight         mlp_gate = self.quantized_model.model.layers[0].mlp.gate_p...

[View in documentation](test_bitnet.py_docs.md)

### `mlp_up`

Occurrences: 2

Context: ...odel.model.layers[0].mlp.gate_proj.weight         mlp_up = self.quantized_model.model.layers[0].mlp.up_pro...

[View in documentation](test_bitnet.py_docs.md)

### `model_id`

Occurrences: 2

Context: ...rt BitLinear, replace_with_bitnet_linear          model_id = "facebook/opt-350m"         config = AutoConfig...

[View in documentation](test_bitnet.py_docs.md)

### `model_loaded`

Occurrences: 2

Context: ...     # Load and check if the logits match         model_loaded = AutoModelForCausalLM.from_pretrained("quant_mod...

[View in documentation](test_bitnet.py_docs.md)

### `model_name`

Occurrences: 5

Context: ...celerate class BitNetTest(unittest.TestCase):     model_name = "HF1BitLLM/Llama3-8B-1.58-100B-tokens"      # c...

[View in documentation](test_bitnet.py_docs.md)

### `nb_bitnet_linear`

Occurrences: 3

Context: ...model = replace_with_bitnet_linear(model)         nb_bitnet_linear = 0         for module in model.modules():       ...

[View in documentation](test_bitnet.py_docs.md)

### `nb_linears`

Occurrences: 3

Context: ...          model = OPTForCausalLM(config)          nb_linears = 0         for module in model.modules():       ...

[View in documentation](test_bitnet.py_docs.md)

### `no_grad`

Occurrences: 2

Context: ...h.int32, device=torch_device)          with torch.no_grad():             logits_ref = quantized_model.forwa...

[View in documentation](test_bitnet.py_docs.md)

### `o_proj`

Occurrences: 1

Context: ... = self.quantized_model.model.layers[0].self_attn.o_proj.weight         mlp_gate = self.quantized_model.mo...

[View in documentation](test_bitnet.py_docs.md)

### `out_features`

Occurrences: 7

Context: ...tLinear          layer = BitLinear(in_features=4, out_features=2, bias=False, dtype=torch.float32)         layer...

[View in documentation](test_bitnet.py_docs.md)

### `pack_weights`

Occurrences: 2

Context: ...""          from transformers.integrations import pack_weights, unpack_weights          u = torch.randint(0, 255...

[View in documentation](test_bitnet.py_docs.md)

### `q_proj`

Occurrences: 1

Context: ... = self.quantized_model.model.layers[0].self_attn.q_proj.weight         self_attn_k = self.quantized_model...

[View in documentation](test_bitnet.py_docs.md)

### `quant_model`

Occurrences: 2

Context: ....logits          # Save         saved_model_id = "quant_model"         quantized_model.save_pretrained(saved_mo...

[View in documentation](test_bitnet.py_docs.md)

### `quantization_config`

Occurrences: 3

Context: ...the same as the config object         """         quantization_config = BitNetQuantConfig()         config_to_dict = qu...

[View in documentation](test_bitnet.py_docs.md)

### `quantized_model`

Occurrences: 13

Context: ...nizer.from_pretrained(cls.model_name)         cls.quantized_model = AutoModelForCausalLM.from_pretrained(cls.model_...

[View in documentation](test_bitnet.py_docs.md)

### `quantized_tensor`

Occurrences: 2

Context: ...ice)          # Quantize the input tensor         quantized_tensor, scale = layer.activation_quant(input_tensor)    ...

[View in documentation](test_bitnet.py_docs.md)

### `repacked_u`

Occurrences: 2

Context: ...= unpack_weights(u, dtype=torch.bfloat16)         repacked_u = pack_weights(unpacked_u)         for i in range...

[View in documentation](test_bitnet.py_docs.md)

### `replace_with_bitnet_linear`

Occurrences: 4

Context: ... from transformers.integrations import BitLinear, replace_with_bitnet_linear          model_id = "facebook/opt-350m"         c...

[View in documentation](test_bitnet.py_docs.md)

### `require_accelerate`

Occurrences: 3

Context: ...sting_utils import (     backend_empty_cache,     require_accelerate,     require_torch_accelerator,     slow,     tor...

[View in documentation](test_bitnet.py_docs.md)

### `require_torch_accelerator`

Occurrences: 4

Context: ... backend_empty_cache,     require_accelerate,     require_torch_accelerator,     slow,     torch_device, ) from transformers....

[View in documentation](test_bitnet.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...?"         input_ids = self.tokenizer(input_text, return_tensors="pt").to(torch_device)          output = self.qua...

[View in documentation](test_bitnet.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ..._model_id = "quant_model"         quantized_model.save_pretrained(saved_model_id)          # Remove old model      ...

[View in documentation](test_bitnet.py_docs.md)

### `saved_model_id`

Occurrences: 2

Context: ...ward(input_tensor).logits          # Save         saved_model_id = "quant_model"         quantized_model.save_pret...

[View in documentation](test_bitnet.py_docs.md)

### `self_attn`

Occurrences: 4

Context: ...elf_attn_q = self.quantized_model.model.layers[0].self_attn.q_proj.weight         self_attn_k = self.quantize...

[View in documentation](test_bitnet.py_docs.md)

### `self_attn_k`

Occurrences: 2

Context: ...l.model.layers[0].self_attn.q_proj.weight         self_attn_k = self.quantized_model.model.layers[0].self_attn....

[View in documentation](test_bitnet.py_docs.md)

### `self_attn_o`

Occurrences: 2

Context: ...l.model.layers[0].self_attn.v_proj.weight         self_attn_o = self.quantized_model.model.layers[0].self_attn....

[View in documentation](test_bitnet.py_docs.md)

### `self_attn_q`

Occurrences: 2

Context: ... weights dtype after loading         """          self_attn_q = self.quantized_model.model.layers[0].self_attn....

[View in documentation](test_bitnet.py_docs.md)

### `self_attn_v`

Occurrences: 2

Context: ...l.model.layers[0].self_attn.k_proj.weight         self_attn_v = self.quantized_model.model.layers[0].self_attn....

[View in documentation](test_bitnet.py_docs.md)

### `setUpClass`

Occurrences: 1

Context: ...r all test in this class     @classmethod     def setUpClass(cls):         """         Load the model         ...

[View in documentation](test_bitnet.py_docs.md)

### `skip_special_tokens`

Occurrences: 1

Context: ...self.assertEqual(self.tokenizer.decode(output[0], skip_special_tokens=True), expected_output)      def test_packing_unp...

[View in documentation](test_bitnet.py_docs.md)

### `tearDown`

Occurrences: 1

Context: ...cls.model_name, device_map=torch_device)      def tearDown(self):         gc.collect()         backend_empty...

[View in documentation](test_bitnet.py_docs.md)

### `test_activation_quant`

Occurrences: 1

Context: ...f.assertEqual(repacked_u[i][j], u[i][j])      def test_activation_quant(self):         """         test the activation fu...

[View in documentation](test_bitnet.py_docs.md)

### `test_model_serialization`

Occurrences: 1

Context: ...tNetSerializationTest(unittest.TestCase):     def test_model_serialization(self):         model_name = "HF1BitLLM/Llama3-8B-...

[View in documentation](test_bitnet.py_docs.md)

### `test_packing_unpacking`

Occurrences: 1

Context: ...p_special_tokens=True), expected_output)      def test_packing_unpacking(self):         """         Simple test the packin...

[View in documentation](test_bitnet.py_docs.md)

### `test_quantized_model`

Occurrences: 1

Context: ...tEqual(nb_linears - 1, nb_bitnet_linear)      def test_quantized_model(self):         """         Simple test that check...

[View in documentation](test_bitnet.py_docs.md)

### `test_replace_with_bitlinear`

Occurrences: 1

Context: ...cache(torch_device)         gc.collect()      def test_replace_with_bitlinear(self):         from transformers.integrations imp...

[View in documentation](test_bitnet.py_docs.md)

### `test_replace_with_bitlinear_shape`

Occurrences: 1

Context: ...assertEqual(mlp_down.dtype, torch.uint8)      def test_replace_with_bitlinear_shape(self):         """         test that the BitNet l...

[View in documentation](test_bitnet.py_docs.md)

### `test_to_dict`

Occurrences: 1

Context: ...BitNetQuantConfigTest(unittest.TestCase):     def test_to_dict(self):         """         Simple test that check...

[View in documentation](test_bitnet.py_docs.md)

### `test_weights_dtype`

Occurrences: 1

Context: ...sor         self.assertEqual(scale, 127)      def test_weights_dtype(self):         """         test the weights dtype...

[View in documentation](test_bitnet.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...ntConfig,     OPTForCausalLM, ) from transformers.testing_utils import (     backend_empty_cache,     require_acc...

[View in documentation](test_bitnet.py_docs.md)

### `to_dict`

Occurrences: 1

Context: ...ig()         config_to_dict = quantization_config.to_dict()          for key in config_to_dict:            ...

[View in documentation](test_bitnet.py_docs.md)

### `torch`

Occurrences: 21

Context: ...h_available   if is_torch_available():     import torch  if is_accelerate_available():     from accelerat...

[View in documentation](test_bitnet.py_docs.md)

### `torch_device`

Occurrences: 10

Context: ...ate,     require_torch_accelerator,     slow,     torch_device, ) from transformers.utils import is_accelerate_a...

[View in documentation](test_bitnet.py_docs.md)

### `transformers`

Occurrences: 7

Context: ...der the License.  import gc import unittest  from transformers import (     AutoConfig,     AutoModelForCausalLM...

[View in documentation](test_bitnet.py_docs.md)

### `transformers.integrations`

Occurrences: 4

Context: ...f test_replace_with_bitlinear(self):         from transformers.integrations import BitLinear, replace_with_bitnet_linear     ...

[View in documentation](test_bitnet.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...    BitNetQuantConfig,     OPTForCausalLM, ) from transformers.testing_utils import (     backend_empty_cache,     require_acc...

[View in documentation](test_bitnet.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...h_accelerator,     slow,     torch_device, ) from transformers.utils import is_accelerate_available, is_torch_availabl...

[View in documentation](test_bitnet.py_docs.md)

### `unittest`

Occurrences: 4

Context: ... limitations under the License.  import gc import unittest  from transformers import (     AutoConfig,     A...

[View in documentation](test_bitnet.py_docs.md)

### `unpack_weights`

Occurrences: 2

Context: ...om transformers.integrations import pack_weights, unpack_weights          u = torch.randint(0, 255, (256, 256), dt...

[View in documentation](test_bitnet.py_docs.md)

### `unpacked_u`

Occurrences: 2

Context: ...nt(0, 255, (256, 256), dtype=torch.uint8)         unpacked_u = unpack_weights(u, dtype=torch.bfloat16)        ...

[View in documentation](test_bitnet.py_docs.md)

### `up_proj`

Occurrences: 1

Context: ...mlp_up = self.quantized_model.model.layers[0].mlp.up_proj.weight         mlp_down = self.quantized_model.mo...

[View in documentation](test_bitnet.py_docs.md)

### `v_proj`

Occurrences: 1

Context: ... = self.quantized_model.model.layers[0].self_attn.v_proj.weight         self_attn_o = self.quantized_model...

[View in documentation](test_bitnet.py_docs.md)

### `weight_scale`

Occurrences: 2

Context: ...e BitNet layer weight shapes are correct, and the weight_scale is correctly initialized to 1         """        ...

[View in documentation](test_bitnet.py_docs.md)

