# Keywords: test_auto_round.py

**File**: `tests/quantization/autoround/test_auto_round.py`
**Keywords extracted**: 59

---

## Keyword Index

### `AutoModelForCausalLM`

Occurrences: 12

Context: ...empfile import unittest  from transformers import AutoModelForCausalLM, AutoRoundConfig, AutoTokenizer from transformers...

[View in documentation](test_auto_round.py_docs.md)

### `AutoRound`

Occurrences: 2

Context: ...sym = 4, 128, True         from auto_round import AutoRound          autoround = AutoRound(model, tokenizer, ...

[View in documentation](test_auto_round.py_docs.md)

### `AutoRoundConfig`

Occurrences: 7

Context: ...t  from transformers import AutoModelForCausalLM, AutoRoundConfig, AutoTokenizer from transformers.testing_utils im...

[View in documentation](test_auto_round.py_docs.md)

### `AutoRoundTest`

Occurrences: 1

Context: ...tor @require_auto_round @require_accelerate class AutoRoundTest(unittest.TestCase):     model_name = "OPEA/Qwen2....

[View in documentation](test_auto_round.py_docs.md)

### `AutoTokenizer`

Occurrences: 5

Context: ...ers import AutoModelForCausalLM, AutoRoundConfig, AutoTokenizer from transformers.testing_utils import (     back...

[View in documentation](test_auto_round.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2025 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_auto_round.py_docs.md)

### `TemporaryDirectory`

Occurrences: 2

Context: ...ed the weight shape changed         with tempfile.TemporaryDirectory() as tmpdirname:             quantization_config ...

[View in documentation](test_auto_round.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ... @require_accelerate class AutoRoundTest(unittest.TestCase):     model_name = "OPEA/Qwen2.5-1.5B-Instruct-in...

[View in documentation](test_auto_round.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...oundConfig(bits=4)         with self.assertRaises(ValueError):             _ = AutoModelForCausalLM.from_pretr...

[View in documentation](test_auto_round.py_docs.md)

### `auto_round`

Occurrences: 1

Context: ...bits, group_size, sym = 4, 128, True         from auto_round import AutoRound          autoround = AutoRound(m...

[View in documentation](test_auto_round.py_docs.md)

### `backend_empty_cache`

Occurrences: 2

Context: ...izer from transformers.testing_utils import (     backend_empty_cache,     backend_synchronize,     require_accelerate,...

[View in documentation](test_auto_round.py_docs.md)

### `backend_synchronize`

Occurrences: 2

Context: ...sting_utils import (     backend_empty_cache,     backend_synchronize,     require_accelerate,     require_auto_round, ...

[View in documentation](test_auto_round.py_docs.md)

### `device_map`

Occurrences: 12

Context: ... climbed mountains and explored caves"     )      device_map = torch_device      # called only once for all te...

[View in documentation](test_auto_round.py_docs.md)

### `do_sample`

Occurrences: 5

Context: ...ed_model.generate(**input_ids, max_new_tokens=40, do_sample=False)         self.assertIn(self.tokenizer.decod...

[View in documentation](test_auto_round.py_docs.md)

### `from_pretrained`

Occurrences: 15

Context: ...rch_device)         cls.tokenizer = AutoTokenizer.from_pretrained(cls.model_name)         cls.quantized_model = Aut...

[View in documentation](test_auto_round.py_docs.md)

### `group_size`

Occurrences: 4

Context: ...ecoder.layers.6.self_attn.out_proj": {"bits": 2, "group_size": 32},         }          bits, group_size, sym =...

[View in documentation](test_auto_round.py_docs.md)

### `input_ids`

Occurrences: 10

Context: ...zed model is working properly         """         input_ids = self.tokenizer(self.input_text, return_tensors=...

[View in documentation](test_auto_round.py_docs.md)

### `input_text`

Occurrences: 6

Context: ...e = "OPEA/Qwen2.5-1.5B-Instruct-int4-sym-inc"     input_text = "There is a girl who likes adventure,"     EXPE...

[View in documentation](test_auto_round.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...   torch_device, ) from transformers.utils import is_torch_available   if is_torch_available():     import torch   @sl...

[View in documentation](test_auto_round.py_docs.md)

### `k_proj`

Occurrences: 1

Context: ...= {             "model.decoder.layers.0.self_attn.k_proj": {"bits": 8},             "model.decoder.layers....

[View in documentation](test_auto_round.py_docs.md)

### `layer_config`

Occurrences: 3

Context: ...AutoTokenizer.from_pretrained(model_name)         layer_config = {             "model.decoder.layers.0.self_attn...

[View in documentation](test_auto_round.py_docs.md)

### `max_new_tokens`

Occurrences: 8

Context: ...tput = self.quantized_model.generate(**input_ids, max_new_tokens=40, do_sample=False)         self.assertIn(self.t...

[View in documentation](test_auto_round.py_docs.md)

### `model_id`

Occurrences: 2

Context: ...   def test_raise_if_non_quantized(self):         model_id = "facebook/opt-125m"         quantization_config...

[View in documentation](test_auto_round.py_docs.md)

### `model_name`

Occurrences: 16

Context: ...erate class AutoRoundTest(unittest.TestCase):     model_name = "OPEA/Qwen2.5-1.5B-Instruct-int4-sym-inc"     i...

[View in documentation](test_auto_round.py_docs.md)

### `out_proj`

Occurrences: 1

Context: ...8},             "model.decoder.layers.6.self_attn.out_proj": {"bits": 2, "group_size": 32},         }       ...

[View in documentation](test_auto_round.py_docs.md)

### `output_dir`

Occurrences: 1

Context: ...pdirname:             autoround.quantize_and_save(output_dir=tmpdirname)             model = AutoModelForCausa...

[View in documentation](test_auto_round.py_docs.md)

### `output_tokens`

Occurrences: 2

Context: ..., max_new_tokens=40, do_sample=False)             output_tokens = self.tokenizer.decode(output[0], skip_special_t...

[View in documentation](test_auto_round.py_docs.md)

### `quantization_config`

Occurrences: 18

Context: ...):         model_id = "facebook/opt-125m"         quantization_config = AutoRoundConfig(bits=4)         with self.asser...

[View in documentation](test_auto_round.py_docs.md)

### `quantize_and_save`

Occurrences: 1

Context: ...yDirectory() as tmpdirname:             autoround.quantize_and_save(output_dir=tmpdirname)             model = AutoMo...

[View in documentation](test_auto_round.py_docs.md)

### `quantized_model`

Occurrences: 10

Context: ...nizer.from_pretrained(cls.model_name)         cls.quantized_model = AutoModelForCausalLM.from_pretrained(          ...

[View in documentation](test_auto_round.py_docs.md)

### `require_accelerate`

Occurrences: 2

Context: ...backend_empty_cache,     backend_synchronize,     require_accelerate,     require_auto_round,     require_intel_extens...

[View in documentation](test_auto_round.py_docs.md)

### `require_auto_round`

Occurrences: 2

Context: ... backend_synchronize,     require_accelerate,     require_auto_round,     require_intel_extension_for_pytorch,     req...

[View in documentation](test_auto_round.py_docs.md)

### `require_intel_extension_for_pytorch`

Occurrences: 3

Context: ...  require_accelerate,     require_auto_round,     require_intel_extension_for_pytorch,     require_torch_accelerator,     require_torch...

[View in documentation](test_auto_round.py_docs.md)

### `require_torch_accelerator`

Occurrences: 2

Context: ...und,     require_intel_extension_for_pytorch,     require_torch_accelerator,     require_torch_gpu,     require_torch_multi_a...

[View in documentation](test_auto_round.py_docs.md)

### `require_torch_gpu`

Occurrences: 2

Context: ...n_for_pytorch,     require_torch_accelerator,     require_torch_gpu,     require_torch_multi_accelerator,     slow,  ...

[View in documentation](test_auto_round.py_docs.md)

### `require_torch_multi_accelerator`

Occurrences: 2

Context: ...ire_torch_accelerator,     require_torch_gpu,     require_torch_multi_accelerator,     slow,     torch_device, ) from transformers....

[View in documentation](test_auto_round.py_docs.md)

### `return_tensors`

Occurrences: 8

Context: ...      input_ids = self.tokenizer(self.input_text, return_tensors="pt").to(torch_device)         output = self.quan...

[View in documentation](test_auto_round.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ...onfig,             )              quantized_model.save_pretrained(tmpdirname)             model = AutoModelForCausa...

[View in documentation](test_auto_round.py_docs.md)

### `self_attn`

Occurrences: 2

Context: ...er_config = {             "model.decoder.layers.0.self_attn.k_proj": {"bits": 8},             "model.decoder....

[View in documentation](test_auto_round.py_docs.md)

### `setUpClass`

Occurrences: 1

Context: ...r all test in this class     @classmethod     def setUpClass(cls):         """         Setup quantized model  ...

[View in documentation](test_auto_round.py_docs.md)

### `skip_special_tokens`

Occurrences: 5

Context: ...   self.assertIn(self.tokenizer.decode(output[0], skip_special_tokens=True), self.EXPECTED_OUTPUTS)      def test_raise...

[View in documentation](test_auto_round.py_docs.md)

### `tearDown`

Occurrences: 1

Context: ...evice_map, dtype=torch.float16         )      def tearDown(self):         gc.collect()         backend_empty...

[View in documentation](test_auto_round.py_docs.md)

### `tempfile`

Occurrences: 3

Context: ...# limitations under the License. import gc import tempfile import unittest  from transformers import AutoMod...

[View in documentation](test_auto_round.py_docs.md)

### `test_convert_from_awq_cpu`

Occurrences: 1

Context: ...     @require_intel_extension_for_pytorch     def test_convert_from_awq_cpu(self):         """         Simple test that check...

[View in documentation](test_auto_round.py_docs.md)

### `test_convert_from_gptq`

Occurrences: 1

Context: ...ial_tokens=True), self.EXPECTED_OUTPUTS)      def test_convert_from_gptq(self):         """         Simple test that check...

[View in documentation](test_auto_round.py_docs.md)

### `test_mixed_bits`

Occurrences: 1

Context: ...new_tokens=5)[0])      @require_torch_gpu     def test_mixed_bits(self):         """         Simple test that check...

[View in documentation](test_auto_round.py_docs.md)

### `test_quantized_model`

Occurrences: 1

Context: ...cache(torch_device)         gc.collect()      def test_quantized_model(self):         """         Simple test that check...

[View in documentation](test_auto_round.py_docs.md)

### `test_quantized_model_bf16`

Occurrences: 1

Context: ...quantization_config=quantization_config)      def test_quantized_model_bf16(self):         """         Simple test that check...

[View in documentation](test_auto_round.py_docs.md)

### `test_quantized_model_multi_accelerator`

Occurrences: 1

Context: ...TS)      @require_torch_multi_accelerator     def test_quantized_model_multi_accelerator(self):         """         Simple test that check...

[View in documentation](test_auto_round.py_docs.md)

### `test_quantized_model_on_cpu`

Occurrences: 1

Context: ...     @require_intel_extension_for_pytorch     def test_quantized_model_on_cpu(self):         """         Simple test that check...

[View in documentation](test_auto_round.py_docs.md)

### `test_raise_if_non_quantized`

Occurrences: 1

Context: ...ial_tokens=True), self.EXPECTED_OUTPUTS)      def test_raise_if_non_quantized(self):         model_id = "facebook/opt-125m"    ...

[View in documentation](test_auto_round.py_docs.md)

### `test_save_pretrained`

Occurrences: 1

Context: ...ial_tokens=True), self.EXPECTED_OUTPUTS)      def test_save_pretrained(self):         """         Simple test that check...

[View in documentation](test_auto_round.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ... AutoRoundConfig, AutoTokenizer from transformers.testing_utils import (     backend_empty_cache,     backend_syn...

[View in documentation](test_auto_round.py_docs.md)

### `torch`

Occurrences: 5

Context: ...h_available   if is_torch_available():     import torch   @slow @require_torch_accelerator @require_auto_...

[View in documentation](test_auto_round.py_docs.md)

### `torch_device`

Occurrences: 11

Context: ...   require_torch_multi_accelerator,     slow,     torch_device, ) from transformers.utils import is_torch_availa...

[View in documentation](test_auto_round.py_docs.md)

### `transformers`

Occurrences: 3

Context: .... import gc import tempfile import unittest  from transformers import AutoModelForCausalLM, AutoRoundConfig, Aut...

[View in documentation](test_auto_round.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...lForCausalLM, AutoRoundConfig, AutoTokenizer from transformers.testing_utils import (     backend_empty_cache,     backend_syn...

[View in documentation](test_auto_round.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...i_accelerator,     slow,     torch_device, ) from transformers.utils import is_torch_available   if is_torch_available...

[View in documentation](test_auto_round.py_docs.md)

### `unittest`

Occurrences: 2

Context: ...der the License. import gc import tempfile import unittest  from transformers import AutoModelForCausalLM, A...

[View in documentation](test_auto_round.py_docs.md)

