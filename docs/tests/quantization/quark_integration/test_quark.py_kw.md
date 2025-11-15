# Keywords: test_quark.py

**File**: `tests/quantization/quark_integration/test_quark.py`
**Keywords extracted**: 59

---

## Keyword Index

### `AutoConfig`

Occurrences: 2

Context: ...icense. import unittest  from transformers import AutoConfig, AutoModelForCausalLM, AutoTokenizer, GenerationC...

[View in documentation](test_quark.py_docs.md)

### `AutoTokenizer`

Occurrences: 2

Context: ...sformers import AutoConfig, AutoModelForCausalLM, AutoTokenizer, GenerationConfig, QuarkConfig from transformers....

[View in documentation](test_quark.py_docs.md)

### `GenerationConfig`

Occurrences: 2

Context: ... AutoConfig, AutoModelForCausalLM, AutoTokenizer, GenerationConfig, QuarkConfig from transformers.testing_utils impo...

[View in documentation](test_quark.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...pyright 2025 Advanced Micro Devices, Inc. and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_quark.py_docs.md)

### `QParamsLinear`

Occurrences: 2

Context: ...uark.torch.export.nn.modules.qparamslinear import QParamsLinear   @require_quark class QuarkConfigTest(unittest.T...

[View in documentation](test_quark.py_docs.md)

### `QuarkConfig`

Occurrences: 2

Context: ...odelForCausalLM, AutoTokenizer, GenerationConfig, QuarkConfig from transformers.testing_utils import (     clea...

[View in documentation](test_quark.py_docs.md)

### `QuarkConfigTest`

Occurrences: 1

Context: ...inear import QParamsLinear   @require_quark class QuarkConfigTest(unittest.TestCase):     def test_common_args(self...

[View in documentation](test_quark.py_docs.md)

### `QuarkTest`

Occurrences: 2

Context: ...)   @slow @require_quark @require_torch_gpu class QuarkTest(unittest.TestCase):     reference_model_name = "u...

[View in documentation](test_quark.py_docs.md)

### `QuarkTestDeviceMap`

Occurrences: 1

Context: ...ate @require_torch_multi_gpu @require_quark class QuarkTestDeviceMap(QuarkTest):     device_map = "auto" ...

[View in documentation](test_quark.py_docs.md)

### `TearDown`

Occurrences: 1

Context: ...  )      def tearDown(self):         r"""         TearDown function needs to be called at the end of each te...

[View in documentation](test_quark.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...r   @require_quark class QuarkConfigTest(unittest.TestCase):     def test_common_args(self):         config ...

[View in documentation](test_quark.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...tized_model.to(0)          with self.assertRaises(ValueError):             # Tries with a `dtype``            ...

[View in documentation](test_quark.py_docs.md)

### `check_inference_correctness`

Occurrences: 3

Context: ...layers[0].mlp.gate_proj, QParamsLinear))      def check_inference_correctness(self, model):         r"""         Test the gener...

[View in documentation](test_quark.py_docs.md)

### `device_map`

Occurrences: 8

Context: ...ut")      EXPECTED_RELATIVE_DIFFERENCE = 1.66     device_map = None      @classmethod     def setUpClass(cls):...

[View in documentation](test_quark.py_docs.md)

### `do_sample`

Occurrences: 1

Context: ..._cache=True,             num_beams=1,             do_sample=False,         )          # Check the exactness o...

[View in documentation](test_quark.py_docs.md)

### `encoded_input`

Occurrences: 2

Context: ...ck that inference pass works on the model         encoded_input = self.tokenizer(self.input_text, return_tensors=...

[View in documentation](test_quark.py_docs.md)

### `from_pretrained`

Occurrences: 4

Context: ...st_common_args(self):         config = AutoConfig.from_pretrained("amd/Llama-3.1-8B-Instruct-w-int8-a-int8-sym-test...

[View in documentation](test_quark.py_docs.md)

### `gate_proj`

Occurrences: 1

Context: ...instance(self.quantized_model.model.layers[0].mlp.gate_proj, QParamsLinear))      def check_inference_correct...

[View in documentation](test_quark.py_docs.md)

### `gc_collect`

Occurrences: 1

Context: ...4530/27         """         cleanup(torch_device, gc_collect=True)      def test_memory_footprint(self):      ...

[View in documentation](test_quark.py_docs.md)

### `gen_config`

Occurrences: 2

Context: ...er(self.input_text, return_tensors="pt")          gen_config = GenerationConfig(             max_new_tokens=15...

[View in documentation](test_quark.py_docs.md)

### `generation_config`

Occurrences: 1

Context: ...erate(input_ids=encoded_input["input_ids"].to(0), generation_config=gen_config)          # Get the generation        ...

[View in documentation](test_quark.py_docs.md)

### `get_memory_footprint`

Occurrences: 2

Context: ...p         )         cls.mem_fp16 = cls.model_fp16.get_memory_footprint()          cls.tokenizer = AutoTokenizer.from_pre...

[View in documentation](test_quark.py_docs.md)

### `import_utils`

Occurrences: 1

Context: ...slow,     torch_device, ) from transformers.utils.import_utils import is_quark_available   if is_torch_available...

[View in documentation](test_quark.py_docs.md)

### `input_ids`

Occurrences: 2

Context: ...results         output_sequences = model.generate(input_ids=encoded_input["input_ids"].to(0), generation_conf...

[View in documentation](test_quark.py_docs.md)

### `input_text`

Occurrences: 2

Context: ...lama-3.1-8B-Instruct-w-int8-a-int8-sym-test"      input_text = "Today I am in Paris and"      EXPECTED_OUTPUTS...

[View in documentation](test_quark.py_docs.md)

### `is_quark_available`

Occurrences: 2

Context: ...ce, ) from transformers.utils.import_utils import is_quark_available   if is_torch_available():     import torch  if i...

[View in documentation](test_quark.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...nsformers.testing_utils import (     cleanup,     is_torch_available,     require_accelerate,     require_quark,     r...

[View in documentation](test_quark.py_docs.md)

### `max_new_tokens`

Occurrences: 1

Context: ...       gen_config = GenerationConfig(             max_new_tokens=15,             min_new_tokens=15,             us...

[View in documentation](test_quark.py_docs.md)

### `mem_quantized`

Occurrences: 2

Context: ...ue)      def test_memory_footprint(self):         mem_quantized = self.quantized_model.get_memory_footprint()    ...

[View in documentation](test_quark.py_docs.md)

### `min_new_tokens`

Occurrences: 1

Context: ...onfig(             max_new_tokens=15,             min_new_tokens=15,             use_cache=True,             num_b...

[View in documentation](test_quark.py_docs.md)

### `num_beams`

Occurrences: 1

Context: ...okens=15,             use_cache=True,             num_beams=1,             do_sample=False,         )        ...

[View in documentation](test_quark.py_docs.md)

### `output_sequences`

Occurrences: 2

Context: ...     # Check the exactness of the results         output_sequences = model.generate(input_ids=encoded_input["input_i...

[View in documentation](test_quark.py_docs.md)

### `quantization_config`

Occurrences: 1

Context: ...t8-a-int8-sym-test")         QuarkConfig(**config.quantization_config)   @slow @require_quark @require_torch_gpu class ...

[View in documentation](test_quark.py_docs.md)

### `quantized_model`

Occurrences: 9

Context: ...reference_model_name, use_fast=True)          cls.quantized_model = AutoModelForCausalLM.from_pretrained(          ...

[View in documentation](test_quark.py_docs.md)

### `quantized_model_name`

Occurrences: 2

Context: ...l_name = "unsloth/Meta-Llama-3.1-8B-Instruct"     quantized_model_name = "amd/Llama-3.1-8B-Instruct-w-int8-a-int8-sym-te...

[View in documentation](test_quark.py_docs.md)

### `quark.torch.export.nn.modules.qparamslinear`

Occurrences: 1

Context: ...  import torch  if is_quark_available():     from quark.torch.export.nn.modules.qparamslinear import QParamsLinear   @require_quark class Quark...

[View in documentation](test_quark.py_docs.md)

### `reference_model_name`

Occurrences: 3

Context: ...torch_gpu class QuarkTest(unittest.TestCase):     reference_model_name = "unsloth/Meta-Llama-3.1-8B-Instruct"     quanti...

[View in documentation](test_quark.py_docs.md)

### `require_accelerate`

Occurrences: 2

Context: ...import (     cleanup,     is_torch_available,     require_accelerate,     require_quark,     require_torch_gpu,     re...

[View in documentation](test_quark.py_docs.md)

### `require_quark`

Occurrences: 4

Context: ...  is_torch_available,     require_accelerate,     require_quark,     require_torch_gpu,     require_torch_multi_g...

[View in documentation](test_quark.py_docs.md)

### `require_torch_gpu`

Occurrences: 2

Context: ...e,     require_accelerate,     require_quark,     require_torch_gpu,     require_torch_multi_gpu,     slow,     torch...

[View in documentation](test_quark.py_docs.md)

### `require_torch_multi_gpu`

Occurrences: 2

Context: ...te,     require_quark,     require_torch_gpu,     require_torch_multi_gpu,     slow,     torch_device, ) from transformers....

[View in documentation](test_quark.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...  encoded_input = self.tokenizer(self.input_text, return_tensors="pt")          gen_config = GenerationConfig(    ...

[View in documentation](test_quark.py_docs.md)

### `setUpClass`

Occurrences: 1

Context: ...6     device_map = None      @classmethod     def setUpClass(cls):         """         Setup reference & quant...

[View in documentation](test_quark.py_docs.md)

### `skip_special_tokens`

Occurrences: 1

Context: ...sertIn(self.tokenizer.decode(output_sequences[0], skip_special_tokens=True), self.EXPECTED_OUTPUTS)      def test_gener...

[View in documentation](test_quark.py_docs.md)

### `tearDown`

Occurrences: 1

Context: ...    device_map=cls.device_map,         )      def tearDown(self):         r"""         TearDown function nee...

[View in documentation](test_quark.py_docs.md)

### `test_common_args`

Occurrences: 1

Context: ...class QuarkConfigTest(unittest.TestCase):     def test_common_args(self):         config = AutoConfig.from_pretraine...

[View in documentation](test_quark.py_docs.md)

### `test_device_and_dtype_assignment`

Occurrences: 1

Context: ...zed > self.EXPECTED_RELATIVE_DIFFERENCE)      def test_device_and_dtype_assignment(self):         r"""         Test whether trying t...

[View in documentation](test_quark.py_docs.md)

### `test_generate_quality`

Occurrences: 1

Context: ...ial_tokens=True), self.EXPECTED_OUTPUTS)      def test_generate_quality(self):         """         Simple test to check t...

[View in documentation](test_quark.py_docs.md)

### `test_memory_footprint`

Occurrences: 1

Context: ...  cleanup(torch_device, gc_collect=True)      def test_memory_footprint(self):         mem_quantized = self.quantized_mod...

[View in documentation](test_quark.py_docs.md)

### `test_original_dtype`

Occurrences: 1

Context: ...  self.quantized_model.to(torch.float16)      def test_original_dtype(self):         r"""         A simple test to chec...

[View in documentation](test_quark.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ..., GenerationConfig, QuarkConfig from transformers.testing_utils import (     cleanup,     is_torch_available,    ...

[View in documentation](test_quark.py_docs.md)

### `torch`

Occurrences: 6

Context: ...k_available   if is_torch_available():     import torch  if is_quark_available():     from quark.torch.ex...

[View in documentation](test_quark.py_docs.md)

### `torch_device`

Occurrences: 2

Context: ...h_gpu,     require_torch_multi_gpu,     slow,     torch_device, ) from transformers.utils.import_utils import is...

[View in documentation](test_quark.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...itations under the License. import unittest  from transformers import AutoConfig, AutoModelForCausalLM, AutoToke...

[View in documentation](test_quark.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...AutoTokenizer, GenerationConfig, QuarkConfig from transformers.testing_utils import (     cleanup,     is_torch_available,    ...

[View in documentation](test_quark.py_docs.md)

### `transformers.utils.import_utils`

Occurrences: 1

Context: ...rch_multi_gpu,     slow,     torch_device, ) from transformers.utils.import_utils import is_quark_available   if is_torch_available...

[View in documentation](test_quark.py_docs.md)

### `unittest`

Occurrences: 3

Context: ...sions and # limitations under the License. import unittest  from transformers import AutoConfig, AutoModelFo...

[View in documentation](test_quark.py_docs.md)

### `use_cache`

Occurrences: 1

Context: ...ns=15,             min_new_tokens=15,             use_cache=True,             num_beams=1,             do_sam...

[View in documentation](test_quark.py_docs.md)

### `use_fast`

Occurrences: 1

Context: ...kenizer.from_pretrained(cls.reference_model_name, use_fast=True)          cls.quantized_model = AutoModelFor...

[View in documentation](test_quark.py_docs.md)

