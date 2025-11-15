# Keywords: test_quanto.py

**File**: `tests/quantization/quanto_integration/test_quanto.py`
**Keywords extracted**: 103

---

## Keyword Index

### `AutoConfig`

Occurrences: 2

Context: ...empfile import unittest  from transformers import AutoConfig, AutoModelForCausalLM, AutoTokenizer, QuantoConfi...

[View in documentation](test_quanto.py_docs.md)

### `AutoTokenizer`

Occurrences: 4

Context: ...sformers import AutoConfig, AutoModelForCausalLM, AutoTokenizer, QuantoConfig from transformers.testing_utils imp...

[View in documentation](test_quanto.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_quanto.py_docs.md)

### `LayerNorm`

Occurrences: 1

Context: ...+= 1             elif isinstance(module, torch.nn.LayerNorm):                 self.nb_layernorm += 1      def...

[View in documentation](test_quanto.py_docs.md)

### `LlamaForCausalLM`

Occurrences: 2

Context: ...):     import torch      from transformers import LlamaForCausalLM  if is_accelerate_available():     from accelerat...

[View in documentation](test_quanto.py_docs.md)

### `QBitsTensor`

Occurrences: 5

Context: ..._layers(self):         from optimum.quanto import QBitsTensor, QModuleMixin, QTensor          """         Suite...

[View in documentation](test_quanto.py_docs.md)

### `QLayerNorm`

Occurrences: 3

Context: ...uanto_available():     from optimum.quanto import QLayerNorm, QLinear      from transformers.integrations.quan...

[View in documentation](test_quanto.py_docs.md)

### `QuantizationMethod`

Occurrences: 2

Context: ...tIn(                 "The model is quantized with QuantizationMethod.QUANTO and is not serializable", str(e.exception)...

[View in documentation](test_quanto.py_docs.md)

### `QuantoConfig`

Occurrences: 9

Context: ... AutoConfig, AutoModelForCausalLM, AutoTokenizer, QuantoConfig from transformers.testing_utils import (     requ...

[View in documentation](test_quanto.py_docs.md)

### `QuantoConfigTest`

Occurrences: 1

Context: ....quanto import replace_with_quanto_layers   class QuantoConfigTest(unittest.TestCase):     def test_attributes(self)...

[View in documentation](test_quanto.py_docs.md)

### `QuantoKVCacheQuantizationTest`

Occurrences: 1

Context: ...e_optimum_quanto @require_torch_accelerator class QuantoKVCacheQuantizationTest(unittest.TestCase):     @slow     @require_read_t...

[View in documentation](test_quanto.py_docs.md)

### `QuantoQuantizationActivationTest`

Occurrences: 1

Context: ...ights = "int4"   @require_torch_accelerator class QuantoQuantizationActivationTest(unittest.TestCase):     def test_quantize_activat...

[View in documentation](test_quanto.py_docs.md)

### `QuantoQuantizationOffloadTest`

Occurrences: 2

Context: ...uantized_model_from_saved, device="cuda")   class QuantoQuantizationOffloadTest(QuantoQuantizationTest):     device_map = {      ...

[View in documentation](test_quanto.py_docs.md)

### `QuantoQuantizationQBitsTensorOffloadTest`

Occurrences: 1

Context: ...nal photographer, I"     weights = "int4"   class QuantoQuantizationQBitsTensorOffloadTest(QuantoQuantizationOffloadTest):     EXPECTED_OUTP...

[View in documentation](test_quanto.py_docs.md)

### `QuantoQuantizationQBitsTensorSerializationTest`

Occurrences: 1

Context: ...ecause serialization is not supported yet") class QuantoQuantizationQBitsTensorSerializationTest(QuantoQuantizationSerializationTest):     EXPECTE...

[View in documentation](test_quanto.py_docs.md)

### `QuantoQuantizationQBitsTensorTest`

Occurrences: 1

Context: ...n cuda     """      device_map = "cuda:0"   class QuantoQuantizationQBitsTensorTest(QuantoQuantizationTest):     EXPECTED_OUTPUTS = "...

[View in documentation](test_quanto.py_docs.md)

### `QuantoQuantizationSerializationCudaTest`

Occurrences: 1

Context: ...ecause serialization is not supported yet") class QuantoQuantizationSerializationCudaTest(QuantoQuantizationTest):     """     Perform the ...

[View in documentation](test_quanto.py_docs.md)

### `QuantoQuantizationSerializationTest`

Occurrences: 2

Context: ...ecause serialization is not supported yet") class QuantoQuantizationSerializationTest(QuantoQuantizationTest):     """     Perform the ...

[View in documentation](test_quanto.py_docs.md)

### `QuantoQuantizationTest`

Occurrences: 7

Context: ...@require_optimum_quanto @require_accelerate class QuantoQuantizationTest(unittest.TestCase):     """     Test 8-bit weight...

[View in documentation](test_quanto.py_docs.md)

### `QuantoTestIntegration`

Occurrences: 1

Context: ...@require_optimum_quanto @require_accelerate class QuantoTestIntegration(unittest.TestCase):     model_id = "facebook/opt-...

[View in documentation](test_quanto.py_docs.md)

### `TemporaryDirectory`

Occurrences: 4

Context: ...antized weights         """         with tempfile.TemporaryDirectory() as tmpdirname:             with self.assertRais...

[View in documentation](test_quanto.py_docs.md)

### `TestCase`

Occurrences: 5

Context: ...h_quanto_layers   class QuantoConfigTest(unittest.TestCase):     def test_attributes(self):         pass   @...

[View in documentation](test_quanto.py_docs.md)

### `ValueError`

Occurrences: 3

Context: ...as tmpdirname:             with self.assertRaises(ValueError) as e:                 self.quantized_model.save_...

[View in documentation](test_quanto.py_docs.md)

### `accelerate`

Occurrences: 1

Context: ...rCausalLM  if is_accelerate_available():     from accelerate import init_empty_weights  if is_optimum_quanto_a...

[View in documentation](test_quanto.py_docs.md)

### `batch_decode`

Occurrences: 1

Context: ...lementation="quantized")         text = tokenizer.batch_decode(generated_ids, skip_special_tokens=True)         ...

[View in documentation](test_quanto.py_docs.md)

### `because`

Occurrences: 3

Context: ...or))   @unittest.skip(reason="Skipping test class because serialization is not supported yet") class Quanto...

[View in documentation](test_quanto.py_docs.md)

### `cache_implementation`

Occurrences: 1

Context: ...ate(**inputs, max_new_tokens=40, do_sample=False, cache_implementation="quantized")         text = tokenizer.batch_decod...

[View in documentation](test_quanto.py_docs.md)

### `check_inference_correctness`

Occurrences: 7

Context: ...tized_model.hf_device_map) > 1         )      def check_inference_correctness(self, model, device):         r"""         Test t...

[View in documentation](test_quanto.py_docs.md)

### `check_same_model`

Occurrences: 3

Context: ...antized_model_from_saved, device="cuda")      def check_same_model(self, model1, model2):         d0 = dict(model1.n...

[View in documentation](test_quanto.py_docs.md)

### `cpu_weights`

Occurrences: 4

Context: ...timum.quanto import QBitsTensor, QTensor          cpu_weights = self.quantized_model.transformer.h[22].self_att...

[View in documentation](test_quanto.py_docs.md)

### `device_map`

Occurrences: 20

Context: ...      weights = "int8"     activations = None     device_map = "cpu"      input_text = "Hello my name is"     ...

[View in documentation](test_quanto.py_docs.md)

### `disk_weights`

Occurrences: 6

Context: ...ights_map[             "weight"         ]         disk_weights = self.quantized_model.transformer.h[23].self_att...

[View in documentation](test_quanto.py_docs.md)

### `do_sample`

Occurrences: 1

Context: ...ids = model.generate(**inputs, max_new_tokens=40, do_sample=False, cache_implementation="quantized")         ...

[View in documentation](test_quanto.py_docs.md)

### `encoded_input`

Occurrences: 2

Context: ...erate_hooks:             model.to(device)         encoded_input = self.tokenizer(self.input_text, return_tensors=...

[View in documentation](test_quanto.py_docs.md)

### `freeze`

Occurrences: 4

Context: ..._quanto(self):         from optimum.quanto import freeze, qint4, qint8, quantize          w_mapping = {"in...

[View in documentation](test_quanto.py_docs.md)

### `from_config`

Occurrences: 1

Context: ...():             self.model = AutoModelForCausalLM.from_config(config)         self.nb_linear = 0         self.n...

[View in documentation](test_quanto.py_docs.md)

### `from_pretrained`

Occurrences: 14

Context: ...     def setUp(self):         config = AutoConfig.from_pretrained(self.model_id)         with init_empty_weights():...

[View in documentation](test_quanto.py_docs.md)

### `generated_ids`

Occurrences: 2

Context: ...ors="pt", padding=True).to(torch_device)          generated_ids = model.generate(**inputs, max_new_tokens=40, do_...

[View in documentation](test_quanto.py_docs.md)

### `have_accelerate_hooks`

Occurrences: 3

Context: ...er.from_pretrained(self.model_name)          self.have_accelerate_hooks = (             getattr(self.quantized_model, "hf...

[View in documentation](test_quanto.py_docs.md)

### `hf_device_map`

Occurrences: 4

Context: ...ks = (             getattr(self.quantized_model, "hf_device_map", False) and len(self.quantized_model.hf_device_m...

[View in documentation](test_quanto.py_docs.md)

### `init_empty_weights`

Occurrences: 2

Context: ...ccelerate_available():     from accelerate import init_empty_weights  if is_optimum_quanto_available():     from optim...

[View in documentation](test_quanto.py_docs.md)

### `input_ids`

Occurrences: 2

Context: ...s="pt")         output_sequences = model.generate(input_ids=encoded_input["input_ids"].to(device), max_new_to...

[View in documentation](test_quanto.py_docs.md)

### `input_text`

Occurrences: 2

Context: ...   activations = None     device_map = "cpu"      input_text = "Hello my name is"     EXPECTED_OUTPUTS = "Hell...

[View in documentation](test_quanto.py_docs.md)

### `is_accelerate_available`

Occurrences: 2

Context: ...   torch_device, ) from transformers.utils import is_accelerate_available, is_optimum_quanto_available, is_torch_available ...

[View in documentation](test_quanto.py_docs.md)

### `is_optimum_quanto_available`

Occurrences: 2

Context: ...ransformers.utils import is_accelerate_available, is_optimum_quanto_available, is_torch_available   if is_torch_available():   ...

[View in documentation](test_quanto.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...ccelerate_available, is_optimum_quanto_available, is_torch_available   if is_torch_available():     import torch      ...

[View in documentation](test_quanto.py_docs.md)

### `lm_head`

Occurrences: 8

Context: ...fig=quantization_config, modules_to_not_convert=["lm_head"]         )          nb_qlinear = 0         nb_ql...

[View in documentation](test_quanto.py_docs.md)

### `ln_f`

Occurrences: 1

Context: ...rd_embeddings_layernorm": 0,         "transformer.ln_f": 0,         "transformer.h.0": 0,         "trans...

[View in documentation](test_quanto.py_docs.md)

### `max_new_tokens`

Occurrences: 2

Context: ...(input_ids=encoded_input["input_ids"].to(device), max_new_tokens=10)         self.assertIn(self.tokenizer.decode(o...

[View in documentation](test_quanto.py_docs.md)

### `model_id`

Occurrences: 2

Context: ...ass QuantoTestIntegration(unittest.TestCase):     model_id = "facebook/opt-350m"      def setUp(self):      ...

[View in documentation](test_quanto.py_docs.md)

### `model_name`

Occurrences: 7

Context: ...Test 8-bit weights only quantization     """      model_name = "bigscience/bloom-560m"      weights = "int8"  ...

[View in documentation](test_quanto.py_docs.md)

### `modules_to_not_convert`

Occurrences: 3

Context: ...model has been converted properly when specifying modules_to_not_convert argument         """          # Try with weight +...

[View in documentation](test_quanto.py_docs.md)

### `named_parameters`

Occurrences: 2

Context: ...l(self, model1, model2):         d0 = dict(model1.named_parameters())         d1 = dict(model2.named_parameters())  ...

[View in documentation](test_quanto.py_docs.md)

### `nb_layernorm`

Occurrences: 3

Context: ...g(config)         self.nb_linear = 0         self.nb_layernorm = 0         for module in self.model.modules():  ...

[View in documentation](test_quanto.py_docs.md)

### `nb_linear`

Occurrences: 5

Context: ...ModelForCausalLM.from_config(config)         self.nb_linear = 0         self.nb_layernorm = 0         for mod...

[View in documentation](test_quanto.py_docs.md)

### `nb_qlayernorm`

Occurrences: 5

Context: ...ntization_config)          nb_qlinear = 0         nb_qlayernorm = 0         for module in self.model.modules():  ...

[View in documentation](test_quanto.py_docs.md)

### `nb_qlinear`

Occurrences: 9

Context: ...quantization_config=quantization_config)          nb_qlinear = 0         for module in self.model.modules():  ...

[View in documentation](test_quanto.py_docs.md)

### `optimum.quanto`

Occurrences: 5

Context: ...ights  if is_optimum_quanto_available():     from optimum.quanto import QLayerNorm, QLinear      from transformers...

[View in documentation](test_quanto.py_docs.md)

### `output_sequences`

Occurrences: 2

Context: ...zer(self.input_text, return_tensors="pt")         output_sequences = model.generate(input_ids=encoded_input["input_i...

[View in documentation](test_quanto.py_docs.md)

### `pad_token`

Occurrences: 1

Context: ...ned(             "unsloth/Llama-3.2-1B-Instruct", pad_token="</s>", padding_side="left"         )         mod...

[View in documentation](test_quanto.py_docs.md)

### `padding_side`

Occurrences: 1

Context: ...unsloth/Llama-3.2-1B-Instruct", pad_token="</s>", padding_side="left"         )         model = LlamaForCausalLM...

[View in documentation](test_quanto.py_docs.md)

### `quantization_config`

Occurrences: 19

Context: ...      # Try with weight only quantization         quantization_config = QuantoConfig(weights="int8", activations=None) ...

[View in documentation](test_quanto.py_docs.md)

### `quantized_model`

Occurrences: 23

Context: ...vations=self.activations,         )          self.quantized_model = AutoModelForCausalLM.from_pretrained(          ...

[View in documentation](test_quanto.py_docs.md)

### `quantized_model_from_saved`

Occurrences: 7

Context: ...lace by the following when it works             # quantized_model_from_saved = AutoModelForCausalLM.from_pretrained(          ...

[View in documentation](test_quanto.py_docs.md)

### `query_key_value`

Occurrences: 7

Context: ...f.quantized_model.transformer.h[0].self_attention.query_key_value, QModuleMixin))         self.assertTrue(         ...

[View in documentation](test_quanto.py_docs.md)

### `replace_with_quanto_layers`

Occurrences: 4

Context: ...     from transformers.integrations.quanto import replace_with_quanto_layers   class QuantoConfigTest(unittest.TestCase):     ...

[View in documentation](test_quanto.py_docs.md)

### `require_accelerate`

Occurrences: 3

Context: ...nfig from transformers.testing_utils import (     require_accelerate,     require_optimum_quanto,     require_read_tok...

[View in documentation](test_quanto.py_docs.md)

### `require_optimum_quanto`

Occurrences: 4

Context: ...esting_utils import (     require_accelerate,     require_optimum_quanto,     require_read_token,     require_torch_accele...

[View in documentation](test_quanto.py_docs.md)

### `require_read_token`

Occurrences: 2

Context: ...quire_accelerate,     require_optimum_quanto,     require_read_token,     require_torch_accelerator,     slow,     tor...

[View in documentation](test_quanto.py_docs.md)

### `require_torch_accelerator`

Occurrences: 4

Context: ...quire_optimum_quanto,     require_read_token,     require_torch_accelerator,     slow,     torch_device, ) from transformers....

[View in documentation](test_quanto.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ...  encoded_input = self.tokenizer(self.input_text, return_tensors="pt")         output_sequences = model.generate(i...

[View in documentation](test_quanto.py_docs.md)

### `safe_serialization`

Occurrences: 3

Context: ... self.quantized_model.save_pretrained(tmpdirname, safe_serialization=False)             self.assertIn(                ...

[View in documentation](test_quanto.py_docs.md)

### `save_pretrained`

Occurrences: 4

Context: ...Error) as e:                 self.quantized_model.save_pretrained(tmpdirname, safe_serialization=False)            ...

[View in documentation](test_quanto.py_docs.md)

### `self_attention`

Occurrences: 7

Context: ...(isinstance(self.quantized_model.transformer.h[0].self_attention.query_key_value, QModuleMixin))         self.asse...

[View in documentation](test_quanto.py_docs.md)

### `setUp`

Occurrences: 3

Context: ...ase):     model_id = "facebook/opt-350m"      def setUp(self):         config = AutoConfig.from_pretraine...

[View in documentation](test_quanto.py_docs.md)

### `skip_special_tokens`

Occurrences: 2

Context: ...sertIn(self.tokenizer.decode(output_sequences[0], skip_special_tokens=True), self.EXPECTED_OUTPUTS)      def test_gener...

[View in documentation](test_quanto.py_docs.md)

### `tempfile`

Occurrences: 5

Context: ...ions and # limitations under the License.  import tempfile import unittest  from transformers import AutoCon...

[View in documentation](test_quanto.py_docs.md)

### `test_attributes`

Occurrences: 1

Context: ...lass QuantoConfigTest(unittest.TestCase):     def test_attributes(self):         pass   @require_optimum_quanto @re...

[View in documentation](test_quanto.py_docs.md)

### `test_check_offload_quantized`

Occurrences: 1

Context: ...ad_from_quanto_saved(self):         pass      def test_check_offload_quantized(self):         """         We check that we have ...

[View in documentation](test_quanto.py_docs.md)

### `test_compare_with_quanto`

Occurrences: 2

Context: ...ch.equal(d0[k], d1[k].to(d0[k].device)))      def test_compare_with_quanto(self):         from optimum.quanto import freeze,...

[View in documentation](test_quanto.py_docs.md)

### `test_conversion_with_modules_to_not_convert`

Occurrences: 1

Context: ...tEqual(self.nb_layernorm, nb_qlayernorm)      def test_conversion_with_modules_to_not_convert(self):         """         Simple test that check...

[View in documentation](test_quanto.py_docs.md)

### `test_generate_quality_accelerator`

Occurrences: 1

Context: ...correctness(self.quantized_model, "cpu")      def test_generate_quality_accelerator(self):         """         Simple test to check t...

[View in documentation](test_quanto.py_docs.md)

### `test_generate_quality_cpu`

Occurrences: 2

Context: ...ial_tokens=True), self.EXPECTED_OUTPUTS)      def test_generate_quality_cpu(self):         """         Simple test to check t...

[View in documentation](test_quanto.py_docs.md)

### `test_load_from_quanto_saved`

Occurrences: 2

Context: ... device=torch_device)      @unittest.skip     def test_load_from_quanto_saved(self):         from optimum.quanto import freeze,...

[View in documentation](test_quanto.py_docs.md)

### `test_quantize_activation`

Occurrences: 1

Context: ...izationActivationTest(unittest.TestCase):     def test_quantize_activation(self):         quantization_config = QuantoConfig...

[View in documentation](test_quanto.py_docs.md)

### `test_quantized_cache`

Occurrences: 1

Context: ...tCase):     @slow     @require_read_token     def test_quantized_cache(self):         EXPECTED_TEXT_COMPLETION = [      ...

[View in documentation](test_quanto.py_docs.md)

### `test_quantized_model_layers`

Occurrences: 1

Context: ...ness(self.quantized_model, torch_device)      def test_quantized_model_layers(self):         from optimum.quanto import QBitsTe...

[View in documentation](test_quanto.py_docs.md)

### `test_serialization_bin`

Occurrences: 2

Context: ...data.device.type, torch_device         )      def test_serialization_bin(self):         """         Test the serialization...

[View in documentation](test_quanto.py_docs.md)

### `test_serialization_safetensors`

Occurrences: 2

Context: ...antized_model_from_saved, device="cuda")      def test_serialization_safetensors(self):         """         Test the serialization...

[View in documentation](test_quanto.py_docs.md)

### `test_weight_and_activation_quantization_conversion`

Occurrences: 1

Context: ....assertEqual(self.nb_linear, nb_qlinear)      def test_weight_and_activation_quantization_conversion(self):         """         Simple test that check...

[View in documentation](test_quanto.py_docs.md)

### `test_weight_only_quantization_conversion`

Occurrences: 1

Context: ...:                 self.nb_layernorm += 1      def test_weight_only_quantization_conversion(self):         """         Simple test that check...

[View in documentation](test_quanto.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...LM, AutoTokenizer, QuantoConfig from transformers.testing_utils import (     require_accelerate,     require_opti...

[View in documentation](test_quanto.py_docs.md)

### `torch`

Occurrences: 18

Context: ...h_available   if is_torch_available():     import torch      from transformers import LlamaForCausalLM  i...

[View in documentation](test_quanto.py_docs.md)

### `torch_device`

Occurrences: 5

Context: ...ken,     require_torch_accelerator,     slow,     torch_device, ) from transformers.utils import is_accelerate_a...

[View in documentation](test_quanto.py_docs.md)

### `transformers`

Occurrences: 9

Context: ...e License.  import tempfile import unittest  from transformers import AutoConfig, AutoModelForCausalLM, AutoToke...

[View in documentation](test_quanto.py_docs.md)

### `transformers.integrations.quanto`

Occurrences: 1

Context: ...timum.quanto import QLayerNorm, QLinear      from transformers.integrations.quanto import replace_with_quanto_layers   class QuantoC...

[View in documentation](test_quanto.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...odelForCausalLM, AutoTokenizer, QuantoConfig from transformers.testing_utils import (     require_accelerate,     require_opti...

[View in documentation](test_quanto.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...h_accelerator,     slow,     torch_device, ) from transformers.utils import is_accelerate_available, is_optimum_quanto...

[View in documentation](test_quanto.py_docs.md)

### `unittest`

Occurrences: 15

Context: ...ations under the License.  import tempfile import unittest  from transformers import AutoConfig, AutoModelFo...

[View in documentation](test_quanto.py_docs.md)

### `w_mapping`

Occurrences: 4

Context: ...to import freeze, qint4, qint8, quantize          w_mapping = {"int8": qint8, "int4": qint4}         model = ...

[View in documentation](test_quanto.py_docs.md)

### `weights_map`

Occurrences: 2

Context: ...mer.h[22].self_attention.query_key_value._hf_hook.weights_map[             "weight"         ]         disk_weig...

[View in documentation](test_quanto.py_docs.md)

### `word_embeddings`

Occurrences: 1

Context: ...ionTest):     device_map = {         "transformer.word_embeddings": 0,         "transformer.word_embeddings_layerno...

[View in documentation](test_quanto.py_docs.md)

### `word_embeddings_layernorm`

Occurrences: 1

Context: ...sformer.word_embeddings": 0,         "transformer.word_embeddings_layernorm": 0,         "transformer.ln_f": 0,         "tran...

[View in documentation](test_quanto.py_docs.md)

