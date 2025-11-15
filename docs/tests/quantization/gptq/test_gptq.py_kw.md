# Keywords: test_gptq.py

**File**: `tests/quantization/gptq/test_gptq.py`
**Keywords extracted**: 108

---

## Keyword Index

### `AutoConfig`

Occurrences: 2

Context: ...unittest  import pytest  from transformers import AutoConfig, AutoModelForCausalLM, AutoTokenizer, GPTQConfig ...

[View in documentation](test_gptq.py_docs.md)

### `AutoTokenizer`

Occurrences: 4

Context: ...sformers import AutoConfig, AutoModelForCausalLM, AutoTokenizer, GPTQConfig from transformers.testing_utils impor...

[View in documentation](test_gptq.py_docs.md)

### `GPTQConfigTest`

Occurrences: 1

Context: ...if is_torch_available():     import torch   class GPTQConfigTest(unittest.TestCase):     def test_bits(self):     ...

[View in documentation](test_gptq.py_docs.md)

### `GPTQQuantizer`

Occurrences: 2

Context: ...um_config(self):         from optimum.gptq import GPTQQuantizer          config = GPTQConfig(bits=2)         opti...

[View in documentation](test_gptq.py_docs.md)

### `GPTQTest`

Occurrences: 3

Context: ...its)   @slow @require_optimum @require_gptq class GPTQTest(unittest.TestCase):     model_name = "bigscience/...

[View in documentation](test_gptq.py_docs.md)

### `GPTQTestActOrderExllama`

Occurrences: 1

Context: ...gptq @require_torch_gpu @require_accelerate class GPTQTestActOrderExllama(unittest.TestCase):     """     Test GPTQ model w...

[View in documentation](test_gptq.py_docs.md)

### `GPTQTestCUDA`

Occurrences: 3

Context: ...ized_model_from_saved)   @require_torch_gpu class GPTQTestCUDA(GPTQTest):     device_map = {"": 0}      def test...

[View in documentation](test_gptq.py_docs.md)

### `GPTQTestDeviceMap`

Occurrences: 1

Context: ...require_accelerate @require_torch_multi_gpu class GPTQTestDeviceMap(GPTQTestCUDA):     device_map = "auto"   @require...

[View in documentation](test_gptq.py_docs.md)

### `GPTQTestDeviceMapCPUOffload`

Occurrences: 1

Context: ...require_accelerate @require_torch_multi_gpu class GPTQTestDeviceMapCPUOffload(GPTQTest):     device_map = {         "transforme...

[View in documentation](test_gptq.py_docs.md)

### `GPTQTestDeviceMapExllama`

Occurrences: 1

Context: ...require_accelerate @require_torch_multi_gpu class GPTQTestDeviceMapExllama(GPTQTestCUDA):     device_map = "auto"     use_ex...

[View in documentation](test_gptq.py_docs.md)

### `GPTQTestExllamaV2`

Occurrences: 1

Context: ...gptq @require_torch_gpu @require_accelerate class GPTQTestExllamaV2(unittest.TestCase):     """     Test GPTQ model w...

[View in documentation](test_gptq.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2023 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_gptq.py_docs.md)

### `ModelCloud`

Occurrences: 2

Context: ...ackend doesn't support packing https://github.com/ModelCloud/GPTQModel/issues/1354                     # TODO:...

[View in documentation](test_gptq.py_docs.md)

### `QuantLinear`

Occurrences: 3

Context: ... = "gptq"                 meta = None             QuantLinear = hf_select_quant_linear(                 bits=se...

[View in documentation](test_gptq.py_docs.md)

### `RuntimeError`

Occurrences: 1

Context: ...].shape[1] > 4028)         with self.assertRaises(RuntimeError) as cm:             self.quantized_model.generate...

[View in documentation](test_gptq.py_docs.md)

### `TemporaryDirectory`

Occurrences: 3

Context: ...d weights works         """         with tempfile.TemporaryDirectory() as tmpdirname:             self.quantized_model...

[View in documentation](test_gptq.py_docs.md)

### `TestCase`

Occurrences: 4

Context: ...     import torch   class GPTQConfigTest(unittest.TestCase):     def test_bits(self):         with self.asse...

[View in documentation](test_gptq.py_docs.md)

### `TinyLlama`

Occurrences: 2

Context: ...rder + 128g     model_name = "hf-internal-testing/TinyLlama-1.1B-Chat-v0.3-GPTQ"     input_text = "Hello, how...

[View in documentation](test_gptq.py_docs.md)

### `ValueError`

Occurrences: 4

Context: ...f test_bits(self):         with self.assertRaises(ValueError):             GPTQConfig(bits="")             GPT...

[View in documentation](test_gptq.py_docs.md)

### `act_order`

Occurrences: 2

Context: ...I'm doing good, thanks for asking.")     # 4bit + act_order + 128g     model_name = "hf-internal-testing/Tiny...

[View in documentation](test_gptq.py_docs.md)

### `auto_gpt`

Occurrences: 1

Context: ...ueError):             GPTQConfig(bits=2, dataset="auto_gpt")         GPTQConfig(bits=2, dataset="c4")      d...

[View in documentation](test_gptq.py_docs.md)

### `auto_gptq`

Occurrences: 1

Context: ...  elif is_auto_gptq_available():             from auto_gptq.utils.import_utils import dynamically_import_Quan...

[View in documentation](test_gptq.py_docs.md)

### `auto_gptq.utils.import_utils`

Occurrences: 1

Context: ...  elif is_auto_gptq_available():             from auto_gptq.utils.import_utils import dynamically_import_QuantLinear as hf_selec...

[View in documentation](test_gptq.py_docs.md)

### `check_inference_correctness`

Occurrences: 10

Context: ....dense_4h_to_h.__class__ == QuantLinear)      def check_inference_correctness(self, model):         r"""         Test the gener...

[View in documentation](test_gptq.py_docs.md)

### `check_quantized_layers_type`

Occurrences: 4

Context: ...ial_tokens=True), self.EXPECTED_OUTPUTS)      def check_quantized_layers_type(self, model, value):         self.assertTrue(mode...

[View in documentation](test_gptq.py_docs.md)

### `checkpoint_format`

Occurrences: 5

Context: ...f.config, "quantization_config"):                 checkpoint_format = self.config.quantization_config.get("checkpoint...

[View in documentation](test_gptq.py_docs.md)

### `damp_percent`

Occurrences: 4

Context: ...aises(ValueError):             GPTQConfig(bits=2, damp_percent=10)             GPTQConfig(bits=2, damp_percent=-...

[View in documentation](test_gptq.py_docs.md)

### `desc_act`

Occurrences: 9

Context: ... bits = 4     sym = True     group_size = 128     desc_act = False     use_exllama = False      dataset = [ ...

[View in documentation](test_gptq.py_docs.md)

### `device_map`

Occurrences: 28

Context: ...iendly apis, based on GPTQ algorithm."     ]      device_map = "cpu" if is_gptqmodel_available() else None    ...

[View in documentation](test_gptq.py_docs.md)

### `disable_exllama`

Occurrences: 1

Context: ...,                 bits=self.bits,                 disable_exllama=not self.use_exllama,                 disable_exl...

[View in documentation](test_gptq.py_docs.md)

### `dynamically_import_QuantLinear`

Occurrences: 1

Context: ...         from auto_gptq.utils.import_utils import dynamically_import_QuantLinear as hf_select_quant_linear              QuantLinea...

[View in documentation](test_gptq.py_docs.md)

### `encoded_input`

Occurrences: 6

Context: ...ck that inference pass works on the model         encoded_input = self.tokenizer(self.input_text, return_tensors=...

[View in documentation](test_gptq.py_docs.md)

### `exllama_config`

Occurrences: 1

Context: ...     cls.quantization_config = GPTQConfig(bits=4, exllama_config={"version": 2})         cls.quantized_model = Aut...

[View in documentation](test_gptq.py_docs.md)

### `from_dict`

Occurrences: 2

Context: ...its": 2}         quantization_config = GPTQConfig.from_dict(dict)         self.assertEqual(dict["bits"], quan...

[View in documentation](test_gptq.py_docs.md)

### `from_dict_optimum`

Occurrences: 1

Context: ...its, config.bits)         new_config = GPTQConfig.from_dict_optimum(optimum_config.to_dict())         self.assertEqua...

[View in documentation](test_gptq.py_docs.md)

### `from_pretrained`

Occurrences: 13

Context: ..."""         cls.model_fp16 = AutoModelForCausalLM.from_pretrained(             cls.model_name, dtype=torch.float16,...

[View in documentation](test_gptq.py_docs.md)

### `get_memory_footprint`

Occurrences: 2

Context: ...p         )         cls.mem_fp16 = cls.model_fp16.get_memory_footprint()          cls.tokenizer = AutoTokenizer.from_pre...

[View in documentation](test_gptq.py_docs.md)

### `gptqmodel.utils.importer`

Occurrences: 1

Context: ...    if is_gptqmodel_available():             from gptqmodel.utils.importer import hf_select_quant_linear              if has...

[View in documentation](test_gptq.py_docs.md)

### `group_size`

Occurrences: 7

Context: ...CE = 1.664253062      bits = 4     sym = True     group_size = 128     desc_act = False     use_exllama = Fals...

[View in documentation](test_gptq.py_docs.md)

### `hf_select_quant_linear`

Occurrences: 4

Context: ...             from gptqmodel.utils.importer import hf_select_quant_linear              if hasattr(self.config, "quantizatio...

[View in documentation](test_gptq.py_docs.md)

### `import_utils`

Occurrences: 1

Context: ...ptq_available():             from auto_gptq.utils.import_utils import dynamically_import_QuantLinear as hf_selec...

[View in documentation](test_gptq.py_docs.md)

### `input_ids`

Occurrences: 8

Context: ...results         output_sequences = model.generate(input_ids=encoded_input["input_ids"].to(model.device), max_...

[View in documentation](test_gptq.py_docs.md)

### `input_text`

Occurrences: 6

Context: ...e):     model_name = "bigscience/bloom-560m"      input_text = "Hello my name is"      EXPECTED_OUTPUTS = set(...

[View in documentation](test_gptq.py_docs.md)

### `is_auto_gptq_available`

Occurrences: 5

Context: ...i_gpu,     slow, ) from transformers.utils import is_auto_gptq_available, is_gptqmodel_available, is_ipex_available   if i...

[View in documentation](test_gptq.py_docs.md)

### `is_gptqmodel_available`

Occurrences: 6

Context: ...transformers.utils import is_auto_gptq_available, is_gptqmodel_available, is_ipex_available   if is_torch_available():    ...

[View in documentation](test_gptq.py_docs.md)

### `is_ipex_available`

Occurrences: 2

Context: ...t is_auto_gptq_available, is_gptqmodel_available, is_ipex_available   if is_torch_available():     import torch   cla...

[View in documentation](test_gptq.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...nfig from transformers.testing_utils import (     is_torch_available,     require_accelerate,     require_gptq,     re...

[View in documentation](test_gptq.py_docs.md)

### `k_proj`

Occurrences: 3

Context: ...ue(self.quantized_model.model.layers[0].self_attn.k_proj.QUANT_TYPE == "exllama")      def test_generate_q...

[View in documentation](test_gptq.py_docs.md)

### `lm_head`

Occurrences: 1

Context: ...ansformer.word_embeddings_layernorm": 0,         "lm_head": 0,         "transformer.h.0": 0,         "trans...

[View in documentation](test_gptq.py_docs.md)

### `ln_f`

Occurrences: 1

Context: ...      "transformer.h.23": 1,         "transformer.ln_f": 0,     } ...

[View in documentation](test_gptq.py_docs.md)

### `main_classes`

Occurrences: 2

Context: ...ere:     https://huggingface.co/docs/transformers/main_classes/quantization#transformers.GPTQConfig     """     ...

[View in documentation](test_gptq.py_docs.md)

### `max_input_length`

Occurrences: 2

Context: ...     cls.quantization_config = GPTQConfig(bits=4, max_input_length=4028)         cls.quantized_model = AutoModelForC...

[View in documentation](test_gptq.py_docs.md)

### `max_new_tokens`

Occurrences: 5

Context: ..._ids=encoded_input["input_ids"].to(model.device), max_new_tokens=10)          # Get the generation         self.as...

[View in documentation](test_gptq.py_docs.md)

### `mem_quantized`

Occurrences: 2

Context: ...print of the converted model         """          mem_quantized = self.quantized_model.get_memory_footprint()    ...

[View in documentation](test_gptq.py_docs.md)

### `min_new_tokens`

Occurrences: 2

Context: ...self.quantized_model.generate(**inp, num_beams=1, min_new_tokens=3, max_new_tokens=3)             self.assertTrue(...

[View in documentation](test_gptq.py_docs.md)

### `model_name`

Occurrences: 11

Context: ...quire_gptq class GPTQTest(unittest.TestCase):     model_name = "bigscience/bloom-560m"      input_text = "Hell...

[View in documentation](test_gptq.py_docs.md)

### `new_config`

Occurrences: 2

Context: ...rtEqual(optimum_config.bits, config.bits)         new_config = GPTQConfig.from_dict_optimum(optimum_config.to_...

[View in documentation](test_gptq.py_docs.md)

### `num_beams`

Occurrences: 2

Context: ...             self.quantized_model.generate(**inp, num_beams=1, min_new_tokens=3, max_new_tokens=3)           ...

[View in documentation](test_gptq.py_docs.md)

### `optimum.gptq`

Occurrences: 1

Context: ...m     def test_optimum_config(self):         from optimum.gptq import GPTQQuantizer          config = GPTQConfig...

[View in documentation](test_gptq.py_docs.md)

### `optimum_config`

Occurrences: 4

Context: ...izer          config = GPTQConfig(bits=2)         optimum_config = GPTQQuantizer.from_dict(config.to_dict_optimum(...

[View in documentation](test_gptq.py_docs.md)

### `output_sequences`

Occurrences: 6

Context: ...     # Check the exactness of the results         output_sequences = model.generate(input_ids=encoded_input["input_i...

[View in documentation](test_gptq.py_docs.md)

### `pytest`

Occurrences: 2

Context: ...License.  import tempfile import unittest  import pytest  from transformers import AutoConfig, AutoModelFo...

[View in documentation](test_gptq.py_docs.md)

### `quant_type`

Occurrences: 4

Context: ...and not is_gptqmodel_available():                 quant_type = "cuda-old" if not self.use_exllama else "exllam...

[View in documentation](test_gptq.py_docs.md)

### `quantization_config`

Occurrences: 20

Context: ...ercent=0.01)      def test_to_dict(self):         quantization_config = GPTQConfig(bits=2)         quantization_config....

[View in documentation](test_gptq.py_docs.md)

### `quantized_model`

Occurrences: 24

Context: ...e_exllama=cls.use_exllama,         )          cls.quantized_model = AutoModelForCausalLM.from_pretrained(          ...

[View in documentation](test_gptq.py_docs.md)

### `quantized_model_from_saved`

Occurrences: 13

Context: ...     if not self.use_exllama:                     quantized_model_from_saved = AutoModelForCausalLM.from_pretrained(          ...

[View in documentation](test_gptq.py_docs.md)

### `require_accelerate`

Occurrences: 7

Context: ...esting_utils import (     is_torch_available,     require_accelerate,     require_gptq,     require_optimum,     requi...

[View in documentation](test_gptq.py_docs.md)

### `require_gptq`

Occurrences: 4

Context: ...  is_torch_available,     require_accelerate,     require_gptq,     require_optimum,     require_torch_gpu,     ...

[View in documentation](test_gptq.py_docs.md)

### `require_optimum`

Occurrences: 5

Context: ...le,     require_accelerate,     require_gptq,     require_optimum,     require_torch_gpu,     require_torch_multi_g...

[View in documentation](test_gptq.py_docs.md)

### `require_torch_gpu`

Occurrences: 4

Context: ...erate,     require_gptq,     require_optimum,     require_torch_gpu,     require_torch_multi_gpu,     slow, ) from tr...

[View in documentation](test_gptq.py_docs.md)

### `require_torch_multi_gpu`

Occurrences: 4

Context: ...,     require_optimum,     require_torch_gpu,     require_torch_multi_gpu,     slow, ) from transformers.utils import is_au...

[View in documentation](test_gptq.py_docs.md)

### `return_tensors`

Occurrences: 5

Context: ...  encoded_input = self.tokenizer(self.input_text, return_tensors="pt")          # Check the exactness of the resul...

[View in documentation](test_gptq.py_docs.md)

### `save_pretrained`

Occurrences: 3

Context: ...) as tmpdirname:             self.quantized_model.save_pretrained(tmpdirname)             if is_auto_gptq_available...

[View in documentation](test_gptq.py_docs.md)

### `self_attn`

Occurrences: 3

Context: ...f.assertTrue(self.quantized_model.model.layers[0].self_attn.k_proj.QUANT_TYPE == "exllama")      def test_gen...

[View in documentation](test_gptq.py_docs.md)

### `setUpClass`

Occurrences: 3

Context: ...r all test in this class     @classmethod     def setUpClass(cls):         """         Setup quantized model  ...

[View in documentation](test_gptq.py_docs.md)

### `skip_special_tokens`

Occurrences: 3

Context: ...sertIn(self.tokenizer.decode(output_sequences[0], skip_special_tokens=True), self.EXPECTED_OUTPUTS)      def check_quan...

[View in documentation](test_gptq.py_docs.md)

### `temp_state`

Occurrences: 1

Context: ...3, max_new_tokens=3)             self.assertTrue("temp_state buffer is too small" in str(cm.exception))       ...

[View in documentation](test_gptq.py_docs.md)

### `tempfile`

Occurrences: 4

Context: ...ions and # limitations under the License.  import tempfile import unittest  import pytest  from transformers...

[View in documentation](test_gptq.py_docs.md)

### `test_bits`

Occurrences: 1

Context: ... class GPTQConfigTest(unittest.TestCase):     def test_bits(self):         with self.assertRaises(ValueError)...

[View in documentation](test_gptq.py_docs.md)

### `test_change_loading_attributes`

Occurrences: 1

Context: ...CUDA(GPTQTest):     device_map = {"": 0}      def test_change_loading_attributes(self):         """         Test the serialization...

[View in documentation](test_gptq.py_docs.md)

### `test_damp_percent`

Occurrences: 1

Context: ...        GPTQConfig(bits=2, dataset="c4")      def test_damp_percent(self):         with self.assertRaises(ValueError)...

[View in documentation](test_gptq.py_docs.md)

### `test_dataset`

Occurrences: 1

Context: ...onfig(bits=2)         GPTQConfig(bits=4)      def test_dataset(self):         with self.assertRaises(ValueError)...

[View in documentation](test_gptq.py_docs.md)

### `test_device_and_dtype_assignment`

Occurrences: 1

Context: ....EXPECTED_RELATIVE_DIFFERENCE, places=4)      def test_device_and_dtype_assignment(self):         r"""         Test whether trying t...

[View in documentation](test_gptq.py_docs.md)

### `test_from_dict`

Occurrences: 1

Context: ...2)         quantization_config.to_dict()      def test_from_dict(self):         dict = {"bits": 2}         quantiz...

[View in documentation](test_gptq.py_docs.md)

### `test_generate_quality`

Occurrences: 3

Context: ...].mlp.dense_4h_to_h.QUANT_TYPE == value)      def test_generate_quality(self):         """         Simple test to check t...

[View in documentation](test_gptq.py_docs.md)

### `test_max_input_length`

Occurrences: 1

Context: ...erence_correctness(self.quantized_model)      def test_max_input_length(self):         """         Test if the max_input_...

[View in documentation](test_gptq.py_docs.md)

### `test_memory_footprint`

Occurrences: 1

Context: ...onfig=cls.quantization_config,         )      def test_memory_footprint(self):         r"""         A simple test to chec...

[View in documentation](test_gptq.py_docs.md)

### `test_optimum_config`

Occurrences: 1

Context: ...zation_config.bits)      @require_optimum     def test_optimum_config(self):         from optimum.gptq import GPTQQuant...

[View in documentation](test_gptq.py_docs.md)

### `test_original_dtype`

Occurrences: 1

Context: ...  self.quantized_model.to(torch.float16)      def test_original_dtype(self):         r"""         A simple test to chec...

[View in documentation](test_gptq.py_docs.md)

### `test_quantized_layers_class`

Occurrences: 1

Context: ...pre_quantization_dtype == torch.float16)      def test_quantized_layers_class(self):         """         Simple test to check i...

[View in documentation](test_gptq.py_docs.md)

### `test_quantized_layers_type`

Occurrences: 2

Context: ...ial_tokens=True), self.EXPECTED_OUTPUTS)      def test_quantized_layers_type(self):         self.assertTrue(self.quantized_mod...

[View in documentation](test_gptq.py_docs.md)

### `test_serialization`

Occurrences: 1

Context: ...erence_correctness(self.quantized_model)      def test_serialization(self):         """         Test the serialization...

[View in documentation](test_gptq.py_docs.md)

### `test_serialization_big_model_inference`

Occurrences: 1

Context: ...odel_from_saved)      @require_accelerate     def test_serialization_big_model_inference(self):         """         Test the serialization...

[View in documentation](test_gptq.py_docs.md)

### `test_to_dict`

Occurrences: 1

Context: ...   GPTQConfig(bits=2, damp_percent=0.01)      def test_to_dict(self):         quantization_config = GPTQConfig(b...

[View in documentation](test_gptq.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...alLM, AutoTokenizer, GPTQConfig from transformers.testing_utils import (     is_torch_available,     require_acce...

[View in documentation](test_gptq.py_docs.md)

### `to_dict`

Occurrences: 2

Context: ... = GPTQConfig(bits=2)         quantization_config.to_dict()      def test_from_dict(self):         dict = {...

[View in documentation](test_gptq.py_docs.md)

### `to_dict_optimum`

Occurrences: 1

Context: ...  optimum_config = GPTQQuantizer.from_dict(config.to_dict_optimum())         self.assertEqual(optimum_config.bits, ...

[View in documentation](test_gptq.py_docs.md)

### `torch`

Occurrences: 11

Context: ...x_available   if is_torch_available():     import torch   class GPTQConfigTest(unittest.TestCase):     de...

[View in documentation](test_gptq.py_docs.md)

### `transformers`

Occurrences: 7

Context: ...ort tempfile import unittest  import pytest  from transformers import AutoConfig, AutoModelForCausalLM, AutoToke...

[View in documentation](test_gptq.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...oModelForCausalLM, AutoTokenizer, GPTQConfig from transformers.testing_utils import (     is_torch_available,     require_acce...

[View in documentation](test_gptq.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...pu,     require_torch_multi_gpu,     slow, ) from transformers.utils import is_auto_gptq_available, is_gptqmodel_avail...

[View in documentation](test_gptq.py_docs.md)

### `type`

Occurrences: 2

Context: ...n done correctly by checking on         the class type of the linear layers of the converted models     ...

[View in documentation](test_gptq.py_docs.md)

### `unittest`

Occurrences: 5

Context: ...ations under the License.  import tempfile import unittest  import pytest  from transformers import AutoConf...

[View in documentation](test_gptq.py_docs.md)

### `use_exllama`

Occurrences: 10

Context: ...rue     group_size = 128     desc_act = False     use_exllama = False      dataset = [         "auto-gptq is an...

[View in documentation](test_gptq.py_docs.md)

### `use_fast`

Occurrences: 3

Context: ...r = AutoTokenizer.from_pretrained(cls.model_name, use_fast=True)         cls.config = AutoConfig.from_pretra...

[View in documentation](test_gptq.py_docs.md)

### `use_triton`

Occurrences: 1

Context: ...tLinear = hf_select_quant_linear(                 use_triton=False,                 desc_act=self.desc_act,   ...

[View in documentation](test_gptq.py_docs.md)

### `word_embeddings`

Occurrences: 1

Context: ...PTQTest):     device_map = {         "transformer.word_embeddings": 0,         "transformer.word_embeddings_layerno...

[View in documentation](test_gptq.py_docs.md)

### `word_embeddings_layernorm`

Occurrences: 1

Context: ...sformer.word_embeddings": 0,         "transformer.word_embeddings_layernorm": 0,         "lm_head": 0,         "transformer.h...

[View in documentation](test_gptq.py_docs.md)

