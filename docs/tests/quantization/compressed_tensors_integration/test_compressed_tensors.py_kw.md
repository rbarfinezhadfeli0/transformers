# Keywords: test_compressed_tensors.py

**File**: `tests/quantization/compressed_tensors_integration/test_compressed_tensors.py`
**Keywords extracted**: 52

---

## Keyword Index

### `AutoModelForCausalLM`

Occurrences: 2

Context: ...port gc import unittest  from transformers import AutoModelForCausalLM, AutoTokenizer, CompressedTensorsConfig from tran...

[View in documentation](test_compressed_tensors.py_docs.md)

### `AutoTokenizer`

Occurrences: 2

Context: ...t  from transformers import AutoModelForCausalLM, AutoTokenizer, CompressedTensorsConfig from transformers.testin...

[View in documentation](test_compressed_tensors.py_docs.md)

### `CompressedTensorsConfig`

Occurrences: 5

Context: ...rmers import AutoModelForCausalLM, AutoTokenizer, CompressedTensorsConfig from transformers.testing_utils import backend_em...

[View in documentation](test_compressed_tensors.py_docs.md)

### `CompressedTensorsTest`

Occurrences: 1

Context: ... @require_compressed_tensors @require_torch class CompressedTensorsTest(unittest.TestCase):     tinyllama_w8a16 = "nm-tes...

[View in documentation](test_compressed_tensors.py_docs.md)

### `QuantizationConfig`

Occurrences: 2

Context: ...fig_dict)          from compressed_tensors import QuantizationConfig, SparsityCompressionConfig          self.assertIs...

[View in documentation](test_compressed_tensors.py_docs.md)

### `SparsityCompressionConfig`

Occurrences: 2

Context: ...rom compressed_tensors import QuantizationConfig, SparsityCompressionConfig          self.assertIsInstance(config_from_dict.q...

[View in documentation](test_compressed_tensors.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...equire_torch class CompressedTensorsTest(unittest.TestCase):     tinyllama_w8a16 = "nm-testing/tinyllama-w8a...

[View in documentation](test_compressed_tensors.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...config_args(self):         with self.assertRaises(ValueError):             # passing quant scheme directly is ...

[View in documentation](test_compressed_tensors.py_docs.md)

### `_test_quantized_model`

Occurrences: 5

Context: ...capital of which country?\n\n**C) 1"         self._test_quantized_model(self.tinyllama_w8a8, expected_out)      def test_...

[View in documentation](test_compressed_tensors.py_docs.md)

### `backend_empty_cache`

Occurrences: 2

Context: ...sorsConfig from transformers.testing_utils import backend_empty_cache, require_compressed_tensors, require_torch, torch...

[View in documentation](test_compressed_tensors.py_docs.md)

### `batch_decode`

Occurrences: 1

Context: ...=50, do_sample=False)         outputs = tokenizer.batch_decode(generated_ids)          self.assertIsNotNone(outp...

[View in documentation](test_compressed_tensors.py_docs.md)

### `begin_of_text`

Occurrences: 1

Context: ...est_llama_8b_fp8(self):         expected_out = "<|begin_of_text|>Paris is the capital of which country? France\nW...

[View in documentation](test_compressed_tensors.py_docs.md)

### `compressed_tensors`

Occurrences: 1

Context: ...ensorsConfig.from_dict(config_dict)          from compressed_tensors import QuantizationConfig, SparsityCompressionCon...

[View in documentation](test_compressed_tensors.py_docs.md)

### `config_dict`

Occurrences: 2

Context: ..."]}, sparsity_config={"format": "dense"})         config_dict = config.to_dict()         config_from_dict = Com...

[View in documentation](test_compressed_tensors.py_docs.md)

### `config_from_dict`

Occurrences: 3

Context: ...})         config_dict = config.to_dict()         config_from_dict = CompressedTensorsConfig.from_dict(config_dict) ...

[View in documentation](test_compressed_tensors.py_docs.md)

### `config_groups`

Occurrences: 3

Context: ...s not allowed             CompressedTensorsConfig(config_groups={"weights": {"num_bits": 8}})         CompressedT...

[View in documentation](test_compressed_tensors.py_docs.md)

### `device_map`

Occurrences: 1

Context: ... AutoModelForCausalLM.from_pretrained(model_name, device_map="auto")         tokenizer = AutoTokenizer.from_pr...

[View in documentation](test_compressed_tensors.py_docs.md)

### `do_sample`

Occurrences: 1

Context: ...quantized_model.generate(**inputs, max_length=50, do_sample=False)         outputs = tokenizer.batch_decode(g...

[View in documentation](test_compressed_tensors.py_docs.md)

### `expected_out`

Occurrences: 8

Context: ...nfig)      def test_tinyllama_w8a8(self):         expected_out = "<s> Paris is the capital of which country?\n\n...

[View in documentation](test_compressed_tensors.py_docs.md)

### `expected_output`

Occurrences: 2

Context: ... def _test_quantized_model(self, model_name: str, expected_output: str):         """Carry out generation"""        ...

[View in documentation](test_compressed_tensors.py_docs.md)

### `from_dict`

Occurrences: 1

Context: ...       config_from_dict = CompressedTensorsConfig.from_dict(config_dict)          from compressed_tensors imp...

[View in documentation](test_compressed_tensors.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...""         quantized_model = AutoModelForCausalLM.from_pretrained(model_name, device_map="auto")         tokenizer ...

[View in documentation](test_compressed_tensors.py_docs.md)

### `generated_ids`

Occurrences: 2

Context: ...f.prompt, return_tensors="pt").to(device)         generated_ids = quantized_model.generate(**inputs, max_length=5...

[View in documentation](test_compressed_tensors.py_docs.md)

### `hf_compat`

Occurrences: 1

Context: ...8b_fp8 = "nm-testing/Meta-Llama-3-8B-Instruct-fp8-hf_compat"      prompt = "Paris is the capital of which cou...

[View in documentation](test_compressed_tensors.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...orch, torch_device from transformers.utils import is_torch_available   if is_torch_available():     import torch   @re...

[View in documentation](test_compressed_tensors.py_docs.md)

### `lm_head`

Occurrences: 1

Context: ..._groups={"FP8": ["Linear"]},             ignore=["lm_head"],             quantization_status="frozen",     ...

[View in documentation](test_compressed_tensors.py_docs.md)

### `max_length`

Occurrences: 1

Context: ...enerated_ids = quantized_model.generate(**inputs, max_length=50, do_sample=False)         outputs = tokenizer....

[View in documentation](test_compressed_tensors.py_docs.md)

### `model_name`

Occurrences: 3

Context: ...xpected_out)      def _test_quantized_model(self, model_name: str, expected_output: str):         """Carry out...

[View in documentation](test_compressed_tensors.py_docs.md)

### `num_bits`

Occurrences: 1

Context: ...mpressedTensorsConfig(config_groups={"weights": {"num_bits": 8}})         CompressedTensorsConfig(          ...

[View in documentation](test_compressed_tensors.py_docs.md)

### `quantization_config`

Occurrences: 3

Context: ...g          self.assertIsInstance(config_from_dict.quantization_config, QuantizationConfig)         self.assertIsInstanc...

[View in documentation](test_compressed_tensors.py_docs.md)

### `quantization_status`

Occurrences: 1

Context: ...r"]},             ignore=["lm_head"],             quantization_status="frozen",             sparsity_config={"format": ...

[View in documentation](test_compressed_tensors.py_docs.md)

### `quantized_model`

Occurrences: 5

Context: ... str):         """Carry out generation"""         quantized_model = AutoModelForCausalLM.from_pretrained(model_name...

[View in documentation](test_compressed_tensors.py_docs.md)

### `require_compressed_tensors`

Occurrences: 2

Context: ...formers.testing_utils import backend_empty_cache, require_compressed_tensors, require_torch, torch_device from transformers.ut...

[View in documentation](test_compressed_tensors.py_docs.md)

### `require_torch`

Occurrences: 2

Context: ... backend_empty_cache, require_compressed_tensors, require_torch, torch_device from transformers.utils import is_t...

[View in documentation](test_compressed_tensors.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...        )         inputs = tokenizer(self.prompt, return_tensors="pt").to(device)         generated_ids = quantize...

[View in documentation](test_compressed_tensors.py_docs.md)

### `sparsity_config`

Occurrences: 3

Context: ...        quantization_status="frozen",             sparsity_config={"format": "dense"},         )      def test_conf...

[View in documentation](test_compressed_tensors.py_docs.md)

### `state_dict`

Occurrences: 1

Context: ...               for key, tensor in quantized_model.state_dict().items()                 if "scale" in key and n...

[View in documentation](test_compressed_tensors.py_docs.md)

### `tearDown`

Occurrences: 1

Context: ..."Paris is the capital of which country?"      def tearDown(self):         gc.collect()         backend_empty...

[View in documentation](test_compressed_tensors.py_docs.md)

### `test_config_args`

Occurrences: 1

Context: ...cache(torch_device)         gc.collect()      def test_config_args(self):         with self.assertRaises(ValueError)...

[View in documentation](test_compressed_tensors.py_docs.md)

### `test_config_to_from_dict`

Occurrences: 1

Context: ...ty_config={"format": "dense"},         )      def test_config_to_from_dict(self):         config = CompressedTensorsConfig(c...

[View in documentation](test_compressed_tensors.py_docs.md)

### `test_llama_8b_fp8`

Occurrences: 1

Context: ...odel(self.tinyllama_w8a16, expected_out)      def test_llama_8b_fp8(self):         expected_out = "<|begin_of_text|>P...

[View in documentation](test_compressed_tensors.py_docs.md)

### `test_tinyllama_w4a16`

Occurrences: 1

Context: ...model(self.tinyllama_w8a8, expected_out)      def test_tinyllama_w4a16(self):         expected_out = "<s> Paris is the c...

[View in documentation](test_compressed_tensors.py_docs.md)

### `test_tinyllama_w8a16`

Occurrences: 1

Context: ...odel(self.tinyllama_w4a16, expected_out)      def test_tinyllama_w8a16(self):         expected_out = "<s> Paris is the c...

[View in documentation](test_compressed_tensors.py_docs.md)

### `test_tinyllama_w8a8`

Occurrences: 1

Context: ...rsity_config, SparsityCompressionConfig)      def test_tinyllama_w8a8(self):         expected_out = "<s> Paris is the c...

[View in documentation](test_compressed_tensors.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...enizer, CompressedTensorsConfig from transformers.testing_utils import backend_empty_cache, require_compressed_te...

[View in documentation](test_compressed_tensors.py_docs.md)

### `to_dict`

Occurrences: 1

Context: ...{"format": "dense"})         config_dict = config.to_dict()         config_from_dict = CompressedTensorsCon...

[View in documentation](test_compressed_tensors.py_docs.md)

### `torch`

Occurrences: 2

Context: ...h_available   if is_torch_available():     import torch   @require_compressed_tensors @require_torch clas...

[View in documentation](test_compressed_tensors.py_docs.md)

### `torch_device`

Occurrences: 2

Context: ...cache, require_compressed_tensors, require_torch, torch_device from transformers.utils import is_torch_available...

[View in documentation](test_compressed_tensors.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...import gc import unittest  from transformers import AutoModelForCausalLM, AutoTokenizer, Compr...

[View in documentation](test_compressed_tensors.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...alLM, AutoTokenizer, CompressedTensorsConfig from transformers.testing_utils import backend_empty_cache, require_compressed_te...

[View in documentation](test_compressed_tensors.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...pressed_tensors, require_torch, torch_device from transformers.utils import is_torch_available   if is_torch_available...

[View in documentation](test_compressed_tensors.py_docs.md)

### `unittest`

Occurrences: 2

Context: ...import gc import unittest  from transformers import AutoModelForCausalLM, A...

[View in documentation](test_compressed_tensors.py_docs.md)

