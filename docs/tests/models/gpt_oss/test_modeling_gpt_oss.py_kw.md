# Keywords: test_modeling_gpt_oss.py

**File**: `tests/models/gpt_oss/test_modeling_gpt_oss.py`
**Keywords extracted**: 109

---

## Keyword Index

### `AssertionError`

Occurrences: 1

Context: ...                  )                         raise AssertionError(                             f"Output mismatch at...

[View in documentation](test_modeling_gpt_oss.py_docs.md)

### `AutoModelForCausalLM`

Occurrences: 7

Context: ...ort parameterized  from transformers import (     AutoModelForCausalLM,     AutoTokenizer,     is_torch_available, ) fro...

[View in documentation](test_modeling_gpt_oss.py_docs.md)

### `AutoTokenizer`

Occurrences: 7

Context: ...ansformers import (     AutoModelForCausalLM,     AutoTokenizer,     is_torch_available, ) from transformers.test...

[View in documentation](test_modeling_gpt_oss.py_docs.md)

### `CausalLMModelTest`

Occurrences: 2

Context: ... torch_device, )  from ...causal_lm_tester import CausalLMModelTest, CausalLMModelTester   if is_torch_available():  ...

[View in documentation](test_modeling_gpt_oss.py_docs.md)

### `GptOss`

Occurrences: 6

Context: ...der the License. """Testing suite for the PyTorch GptOss model."""  import difflib import inspect import j...

[View in documentation](test_modeling_gpt_oss.py_docs.md)

### `GptOssIntegrationTest`

Occurrences: 1

Context: ... found")   @slow @require_torch_accelerator class GptOssIntegrationTest(unittest.TestCase):     input_text = [         "R...

[View in documentation](test_modeling_gpt_oss.py_docs.md)

### `GptOssModel`

Occurrences: 2

Context: ...ort torch      from transformers import (         GptOssModel,     )      NUM_GPUS = torch.cuda.device_count() ...

[View in documentation](test_modeling_gpt_oss.py_docs.md)

### `GptOssModelTest`

Occurrences: 1

Context: ..._model_class = GptOssModel   @require_torch class GptOssModelTest(CausalLMModelTest, unittest.TestCase):     _is_st...

[View in documentation](test_modeling_gpt_oss.py_docs.md)

### `GptOssModelTester`

Occurrences: 2

Context: ...     NUM_GPUS = torch.cuda.device_count()   class GptOssModelTester(CausalLMModelTester):     if is_torch_available()...

[View in documentation](test_modeling_gpt_oss.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_gpt_oss.py_docs.md)

### `NamedTemporaryFile`

Occurrences: 1

Context: ...       # Write to temp file         with tempfile.NamedTemporaryFile("w", suffix="_worker.py", delete=False) as tmp:  ...

[View in documentation](test_modeling_gpt_oss.py_docs.md)

### `Path`

Occurrences: 2

Context: ...port tempfile import unittest from pathlib import Path  from parameterized import parameterized  from tr...

[View in documentation](test_modeling_gpt_oss.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch GptOss model."""  import difflib import inspect i...

[View in documentation](test_modeling_gpt_oss.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...class GptOssModelTest(CausalLMModelTest, unittest.TestCase):     _is_stateful = True     model_split_percent...

[View in documentation](test_modeling_gpt_oss.py_docs.md)

### `actual_stripped`

Occurrences: 8

Context: ...ut_texts, expected_outputs)):                     actual_stripped = actual.strip()                     expected_str...

[View in documentation](test_modeling_gpt_oss.py_docs.md)

### `actual_truncated`

Occurrences: 6

Context: ...ped), len(expected_stripped))                     actual_truncated = actual_stripped[:min_length]                   ...

[View in documentation](test_modeling_gpt_oss.py_docs.md)

### `as_tensor`

Occurrences: 2

Context: ...r i in range(12):                 tensors = torch.as_tensor(tokens, dtype=torch.int32, device=model.device).u...

[View in documentation](test_modeling_gpt_oss.py_docs.md)

### `assert_close`

Occurrences: 2

Context: ..."                 )                 torch.testing.assert_close(                     selected_logprobs.cpu().to(o...

[View in documentation](test_modeling_gpt_oss.py_docs.md)

### `attn_impl`

Occurrences: 18

Context: ...istributed_worker(quantized, model_size, kernels, attn_impl, mode):     """This is the function that will be ...

[View in documentation](test_modeling_gpt_oss.py_docs.md)

### `attn_implementation`

Occurrences: 6

Context: ... @staticmethod     def load_and_forward(model_id, attn_implementation, input_text, **pretrained_kwargs):         model ...

[View in documentation](test_modeling_gpt_oss.py_docs.md)

### `base_model_class`

Occurrences: 1

Context: ...odelTester):     if is_torch_available():         base_model_class = GptOssModel   @require_torch class GptOssModelT...

[View in documentation](test_modeling_gpt_oss.py_docs.md)

### `batch_decode`

Occurrences: 2

Context: ...20, do_sample=False)     output_texts = tokenizer.batch_decode(output, skip_special_tokens=False)      # Only ra...

[View in documentation](test_modeling_gpt_oss.py_docs.md)

### `causal_lm_tester`

Occurrences: 1

Context: ...celerator,     slow,     torch_device, )  from ...causal_lm_tester import CausalLMModelTest, CausalLMModelTester   i...

[View in documentation](test_modeling_gpt_oss.py_docs.md)

### `decoded_string`

Occurrences: 4

Context: ..., atol=1e-1, rtol=1e-1                 )          decoded_string = tokenizer.decode(tokens)         self.assertTru...

[View in documentation](test_modeling_gpt_oss.py_docs.md)

### `decoded_token`

Occurrences: 4

Context: ...        num_generated_tokens += 1                 decoded_token = tokenizer.decode([predicted_token])            ...

[View in documentation](test_modeling_gpt_oss.py_docs.md)

### `device_count`

Occurrences: 1

Context: ...    GptOssModel,     )      NUM_GPUS = torch.cuda.device_count()   class GptOssModelTester(CausalLMModelTester):...

[View in documentation](test_modeling_gpt_oss.py_docs.md)

### `device_map`

Occurrences: 4

Context: ...id,             dtype=torch.bfloat16,             device_map="auto",             attn_implementation=attn_impl...

[View in documentation](test_modeling_gpt_oss.py_docs.md)

### `difflib`

Occurrences: 3

Context: ...ng suite for the PyTorch GptOss model."""  import difflib import inspect import json import os import subpr...

[View in documentation](test_modeling_gpt_oss.py_docs.md)

### `distributed_worker`

Occurrences: 3

Context: ...stributed torchrun # ------------------------ def distributed_worker(quantized, model_size, kernels, attn_impl, mode):...

[View in documentation](test_modeling_gpt_oss.py_docs.md)

### `do_sample`

Occurrences: 2

Context: ...put = model.generate(**inputs, max_new_tokens=20, do_sample=False)     output_texts = tokenizer.batch_decode(...

[View in documentation](test_modeling_gpt_oss.py_docs.md)

### `eos_token`

Occurrences: 1

Context: ...None:             tokenizer.pad_token = tokenizer.eos_token          inputs = tokenizer(self.input_text, retu...

[View in documentation](test_modeling_gpt_oss.py_docs.md)

### `expected_outputs`

Occurrences: 6

Context: ...      if key in expected_results:                 expected_outputs = expected_results[key]                  # Compar...

[View in documentation](test_modeling_gpt_oss.py_docs.md)

### `expected_results`

Occurrences: 6

Context: ...ith open(RESULTS_PATH, "r") as f:                 expected_results = json.load(f)              # Check if we have ex...

[View in documentation](test_modeling_gpt_oss.py_docs.md)

### `expected_stripped`

Occurrences: 8

Context: ...ual_stripped = actual.strip()                     expected_stripped = expected.strip()                      # Make le...

[View in documentation](test_modeling_gpt_oss.py_docs.md)

### `expected_truncated`

Occurrences: 6

Context: ... actual_stripped[:min_length]                     expected_truncated = expected_stripped[:min_length]                 ...

[View in documentation](test_modeling_gpt_oss.py_docs.md)

### `from_pretrained`

Occurrences: 10

Context: ...ss-{model_size}"     model = AutoModelForCausalLM.from_pretrained(         model_id,         dtype="auto",         ...

[View in documentation](test_modeling_gpt_oss.py_docs.md)

### `gc_collect`

Occurrences: 2

Context: ...   def setUp(self):         cleanup(torch_device, gc_collect=True)      def tearDown(self):         cleanup(to...

[View in documentation](test_modeling_gpt_oss.py_docs.md)

### `generate_config_key`

Occurrences: 4

Context: ...ormers.testing_utils import torch_device      def generate_config_key(quantized, model, kernels, attn_impl, mode):     ...

[View in documentation](test_modeling_gpt_oss.py_docs.md)

### `gpt_oss`

Occurrences: 1

Context: ...= Path(__file__).parent.parent.parent / "fixtures/gpt_oss/integration_tests.json"   # ---------------------...

[View in documentation](test_modeling_gpt_oss.py_docs.md)

### `input_ids`

Occurrences: 3

Context: ...el_obj.device)         inputs["labels"] = inputs["input_ids"].clone()          outputs = model_obj(**inputs) ...

[View in documentation](test_modeling_gpt_oss.py_docs.md)

### `input_text`

Occurrences: 11

Context: ....lower()}|attn_impl={attn_impl}|mode={mode}"      input_text = [         "Roses are red, violets",         "Ho...

[View in documentation](test_modeling_gpt_oss.py_docs.md)

### `inspect`

Occurrences: 4

Context: ...e PyTorch GptOss model."""  import difflib import inspect import json import os import subprocess import te...

[View in documentation](test_modeling_gpt_oss.py_docs.md)

### `inspect.getsource`

Occurrences: 2

Context: ...hrun using a temporary worker file generated from inspect.getsource()."""         import textwrap          # Extract ...

[View in documentation](test_modeling_gpt_oss.py_docs.md)

### `integration_tests`

Occurrences: 1

Context: ..._file__).parent.parent.parent / "fixtures/gpt_oss/integration_tests.json"   # ------------------------ # Worker funct...

[View in documentation](test_modeling_gpt_oss.py_docs.md)

### `is_torch_available`

Occurrences: 3

Context: ...     AutoModelForCausalLM,     AutoTokenizer,     is_torch_available, ) from transformers.testing_utils import (     c...

[View in documentation](test_modeling_gpt_oss.py_docs.md)

### `json`

Occurrences: 5

Context: ...s model."""  import difflib import inspect import json import os import subprocess import tempfile impor...

[View in documentation](test_modeling_gpt_oss.py_docs.md)

### `load_and_forward`

Occurrences: 2

Context: ...-----------------------     @staticmethod     def load_and_forward(model_id, attn_implementation, input_text, **pret...

[View in documentation](test_modeling_gpt_oss.py_docs.md)

### `log_softmax`

Occurrences: 2

Context: ..., dim=-1).item()                 logprobs = torch.log_softmax(logits[-1, :], dim=-1)                 selected_l...

[View in documentation](test_modeling_gpt_oss.py_docs.md)

### `logprob_differences`

Occurrences: 4

Context: ...kenizer.decode([predicted_token])                 logprob_differences = selected_logprobs - original_logprobs[i]       ...

[View in documentation](test_modeling_gpt_oss.py_docs.md)

### `max_new_tokens`

Occurrences: 2

Context: ...rch_device)     output = model.generate(**inputs, max_new_tokens=20, do_sample=False)     output_texts = tokenizer...

[View in documentation](test_modeling_gpt_oss.py_docs.md)

### `min_length`

Occurrences: 8

Context: ...ent to generation differences                     min_length = min(len(actual_stripped), len(expected_stripped...

[View in documentation](test_modeling_gpt_oss.py_docs.md)

### `model_id`

Occurrences: 17

Context: ...() == "true"      # Distributed model loading     model_id = f"openai/gpt-oss-{model_size}"     model = Auto...

[View in documentation](test_modeling_gpt_oss.py_docs.md)

### `model_obj`

Occurrences: 5

Context: ...    model_id = f"openai/gpt-oss-{model}"          model_obj = AutoModelForCausalLM.from_pretrained(          ...

[View in documentation](test_modeling_gpt_oss.py_docs.md)

### `model_size`

Occurrences: 3

Context: ...--------------- def distributed_worker(quantized, model_size, kernels, attn_impl, mode):     """This is the fu...

[View in documentation](test_modeling_gpt_oss.py_docs.md)

### `model_split_percents`

Occurrences: 1

Context: ..., unittest.TestCase):     _is_stateful = True     model_split_percents = [0.5, 0.6]     model_tester_class = GptOssModel...

[View in documentation](test_modeling_gpt_oss.py_docs.md)

### `model_tester_class`

Occurrences: 1

Context: ... = True     model_split_percents = [0.5, 0.6]     model_tester_class = GptOssModelTester      @unittest.skip("GptOss's...

[View in documentation](test_modeling_gpt_oss.py_docs.md)

### `named_parameters`

Occurrences: 1

Context: ...a grad field         for name, param in model_obj.named_parameters():             if param.requires_grad:           ...

[View in documentation](test_modeling_gpt_oss.py_docs.md)

### `no_grad`

Occurrences: 2

Context: ...      num_generated_tokens = 0         with torch.no_grad():             for i in range(12):               ...

[View in documentation](test_modeling_gpt_oss.py_docs.md)

### `nproc_per_node`

Occurrences: 1

Context: ...  cmd = [             "torchrun",             f"--nproc_per_node={NUM_GPUS}",             tmp_path,         ]     ...

[View in documentation](test_modeling_gpt_oss.py_docs.md)

### `num_generated_tokens`

Occurrences: 4

Context: ...ens = tokenizer(input_text)["input_ids"]          num_generated_tokens = 0         with torch.no_grad():             for...

[View in documentation](test_modeling_gpt_oss.py_docs.md)

### `original_logprobs`

Occurrences: 8

Context: ...re blue, I love you, and I love you too."         original_logprobs = torch.tensor(             [                 -0....

[View in documentation](test_modeling_gpt_oss.py_docs.md)

### `original_output`

Occurrences: 4

Context: ...   input_text = "Roses are red, violets"          original_output = "Roses are red, violets are blue, I love you, a...

[View in documentation](test_modeling_gpt_oss.py_docs.md)

### `output_text`

Occurrences: 2

Context: ...puts, max_new_tokens=20, do_sample=False)         output_text = tokenizer.batch_decode(output, skip_special_tok...

[View in documentation](test_modeling_gpt_oss.py_docs.md)

### `output_texts`

Occurrences: 8

Context: ...**inputs, max_new_tokens=20, do_sample=False)     output_texts = tokenizer.batch_decode(output, skip_special_tok...

[View in documentation](test_modeling_gpt_oss.py_docs.md)

### `pad_token`

Occurrences: 2

Context: ...del_id, padding_side="left")         if tokenizer.pad_token is None:             tokenizer.pad_token = tokeni...

[View in documentation](test_modeling_gpt_oss.py_docs.md)

### `padding_side`

Occurrences: 3

Context: ...kenizer = AutoTokenizer.from_pretrained(model_id, padding_side="left")      # Inference     inputs = tokenizer(i...

[View in documentation](test_modeling_gpt_oss.py_docs.md)

### `parameterized`

Occurrences: 5

Context: ...le import unittest from pathlib import Path  from parameterized import parameterized  from transformers import ( ...

[View in documentation](test_modeling_gpt_oss.py_docs.md)

### `pathlib`

Occurrences: 1

Context: ...t subprocess import tempfile import unittest from pathlib import Path  from parameterized import parameteri...

[View in documentation](test_modeling_gpt_oss.py_docs.md)

### `predicted_token`

Occurrences: 8

Context: ...ogits = model(tensors).logits[0]                  predicted_token = torch.argmax(logits[-1, :], dim=-1).item()     ...

[View in documentation](test_modeling_gpt_oss.py_docs.md)

### `pretrained_kwargs`

Occurrences: 2

Context: ...ward(model_id, attn_implementation, input_text, **pretrained_kwargs):         model = AutoModelForCausalLM.from_pretr...

[View in documentation](test_modeling_gpt_oss.py_docs.md)

### `require_read_token`

Occurrences: 4

Context: ...nsformers.testing_utils import (     cleanup,     require_read_token,     require_torch,     require_torch_accelerator...

[View in documentation](test_modeling_gpt_oss.py_docs.md)

### `require_torch`

Occurrences: 2

Context: ...import (     cleanup,     require_read_token,     require_torch,     require_torch_accelerator,     slow,     tor...

[View in documentation](test_modeling_gpt_oss.py_docs.md)

### `require_torch_accelerator`

Occurrences: 2

Context: ...p,     require_read_token,     require_torch,     require_torch_accelerator,     slow,     torch_device, )  from ...causal_lm...

[View in documentation](test_modeling_gpt_oss.py_docs.md)

### `requires_grad`

Occurrences: 1

Context: ...odel_obj.named_parameters():             if param.requires_grad:                 self.assertIsNotNone(param.grad,...

[View in documentation](test_modeling_gpt_oss.py_docs.md)

### `restructured`

Occurrences: 4

Context: ...tn_impl, mode):         """Generate a key for the restructured integration test results."""         return f"qua...

[View in documentation](test_modeling_gpt_oss.py_docs.md)

### `return_tensors`

Occurrences: 3

Context: ...   # Inference     inputs = tokenizer(input_text, return_tensors="pt", padding=True).to(torch_device)     output =...

[View in documentation](test_modeling_gpt_oss.py_docs.md)

### `run_distributed_test`

Occurrences: 2

Context: ...-----------------------     @staticmethod     def run_distributed_test(quantized, model, kernels, attn_impl, mode):     ...

[View in documentation](test_modeling_gpt_oss.py_docs.md)

### `script_code`

Occurrences: 4

Context: ... Create a temp file that calls the worker         script_code = f""" import sys import json  RESULTS_PATH = "{R...

[View in documentation](test_modeling_gpt_oss.py_docs.md)

### `selected_logprobs`

Occurrences: 8

Context: ...og_softmax(logits[-1, :], dim=-1)                 selected_logprobs = logprobs[predicted_token]                  toke...

[View in documentation](test_modeling_gpt_oss.py_docs.md)

### `setUp`

Occurrences: 1

Context: ...er()}|attn_impl={attn_impl}|mode={mode}"      def setUp(self):         cleanup(torch_device, gc_collect=T...

[View in documentation](test_modeling_gpt_oss.py_docs.md)

### `set_attn_implementation`

Occurrences: 1

Context: ...kernels=kernels,     ).to(torch_device)     model.set_attn_implementation(attn_impl)     tokenizer = AutoTokenizer.from_pre...

[View in documentation](test_modeling_gpt_oss.py_docs.md)

### `skip_special_tokens`

Occurrences: 2

Context: ...    output_texts = tokenizer.batch_decode(output, skip_special_tokens=False)      # Only rank 0 writes results and vali...

[View in documentation](test_modeling_gpt_oss.py_docs.md)

### `subprocess`

Occurrences: 2

Context: ...fflib import inspect import json import os import subprocess import tempfile import unittest from pathlib impo...

[View in documentation](test_modeling_gpt_oss.py_docs.md)

### `tearDown`

Occurrences: 1

Context: ...  cleanup(torch_device, gc_collect=True)      def tearDown(self):         cleanup(torch_device, gc_collect=T...

[View in documentation](test_modeling_gpt_oss.py_docs.md)

### `tempfile`

Occurrences: 2

Context: ...ct import json import os import subprocess import tempfile import unittest from pathlib import Path  from pa...

[View in documentation](test_modeling_gpt_oss.py_docs.md)

### `test_eager_matches_sdpa_generate`

Occurrences: 1

Context: ...tn outputs are expected to be different")     def test_eager_matches_sdpa_generate(self):         pass      @unittest.skip("GptOss e...

[View in documentation](test_modeling_gpt_oss.py_docs.md)

### `test_eager_padding_matches_padding_free_with_position_ids`

Occurrences: 1

Context: ...d router does not ignore padding tokens")     def test_eager_padding_matches_padding_free_with_position_ids(self):         pass      @unittest.skip("GptOss d...

[View in documentation](test_modeling_gpt_oss.py_docs.md)

### `test_flash_attn_2_equivalence`

Occurrences: 1

Context: ...on outputs are expected to be different")     def test_flash_attn_2_equivalence(self):         pass      @unittest.skip("Most pro...

[View in documentation](test_modeling_gpt_oss.py_docs.md)

### `test_flex_attention_with_grads`

Occurrences: 1

Context: ...GptOss does not support flex officially")     def test_flex_attention_with_grads(self):         pass      @unittest.skipIf(torch_d...

[View in documentation](test_modeling_gpt_oss.py_docs.md)

### `test_generate_compile_model_forward_fullgraph`

Occurrences: 2

Context: ...GptOss does not support flex officially")     def test_generate_compile_model_forward_fullgraph(self):         return super().test_generate_compi...

[View in documentation](test_modeling_gpt_oss.py_docs.md)

### `test_model_matches_original_120b`

Occurrences: 1

Context: ...ginal_output.startswith(decoded_string))      def test_model_matches_original_120b(self):         input_text = "Roses are red, viole...

[View in documentation](test_modeling_gpt_oss.py_docs.md)

### `test_model_matches_original_20b`

Occurrences: 1

Context: ...{name}' is all zeros."                 )      def test_model_matches_original_20b(self):         input_text = "Roses are red, viole...

[View in documentation](test_modeling_gpt_oss.py_docs.md)

### `test_model_outputs`

Occurrences: 1

Context: ...xpand(PARAMETERS)     @require_read_token     def test_model_outputs(self, quantized, model, kernels, attn_impl, mode)...

[View in documentation](test_modeling_gpt_oss.py_docs.md)

### `test_model_outputs_distributed`

Occurrences: 1

Context: ...xpand(PARAMETERS)     @require_read_token     def test_model_outputs_distributed(self, quantized, model, kernels, attn_impl, mode)...

[View in documentation](test_modeling_gpt_oss.py_docs.md)

### `test_sdpa_can_dispatch_non_composite_models`

Occurrences: 1

Context: ...'s forcefully disables sdpa due to Sink")     def test_sdpa_can_dispatch_non_composite_models(self):         pass      @unittest.skip("GptOss's...

[View in documentation](test_modeling_gpt_oss.py_docs.md)

### `test_training_step`

Occurrences: 1

Context: ...xpand(PARAMETERS)     @require_read_token     def test_training_step(self, quantized, model, kernels, attn_impl, mode)...

[View in documentation](test_modeling_gpt_oss.py_docs.md)

### `testing_utils`

Occurrences: 2

Context: ...izer,     is_torch_available, ) from transformers.testing_utils import (     cleanup,     require_read_token,    ...

[View in documentation](test_modeling_gpt_oss.py_docs.md)

### `textwrap`

Occurrences: 2

Context: ...rated from inspect.getsource()."""         import textwrap          # Extract worker function source dynamic...

[View in documentation](test_modeling_gpt_oss.py_docs.md)

### `tmp_path`

Occurrences: 3

Context: ...p:             tmp.write(script_code)             tmp_path = tmp.name          # Launch torchrun         cmd...

[View in documentation](test_modeling_gpt_oss.py_docs.md)

### `torch`

Occurrences: 22

Context: ...ModelTester   if is_torch_available():     import torch      from transformers import (         GptOssMod...

[View in documentation](test_modeling_gpt_oss.py_docs.md)

### `torch_device`

Occurrences: 7

Context: ...rch,     require_torch_accelerator,     slow,     torch_device, )  from ...causal_lm_tester import CausalLMModel...

[View in documentation](test_modeling_gpt_oss.py_docs.md)

### `tp_plan`

Occurrences: 1

Context: ...(         model_id,         dtype="auto",         tp_plan="auto",  # distributed inference         use_kern...

[View in documentation](test_modeling_gpt_oss.py_docs.md)

### `transformers`

Occurrences: 5

Context: ...th  from parameterized import parameterized  from transformers import (     AutoModelForCausalLM,     AutoTokeni...

[View in documentation](test_modeling_gpt_oss.py_docs.md)

### `transformers.testing_utils`

Occurrences: 2

Context: ...    AutoTokenizer,     is_torch_available, ) from transformers.testing_utils import (     cleanup,     require_read_token,    ...

[View in documentation](test_modeling_gpt_oss.py_docs.md)

### `unified_diff`

Occurrences: 2

Context: ... = "\n".join(                             difflib.unified_diff(                                 expected_truncat...

[View in documentation](test_modeling_gpt_oss.py_docs.md)

### `unittest`

Occurrences: 9

Context: ...mport os import subprocess import tempfile import unittest from pathlib import Path  from parameterized impo...

[View in documentation](test_modeling_gpt_oss.py_docs.md)

### `use_kernels`

Occurrences: 3

Context: ... tp_plan="auto",  # distributed inference         use_kernels=kernels,     ).to(torch_device)     model.set_att...

[View in documentation](test_modeling_gpt_oss.py_docs.md)

### `worker_src`

Occurrences: 2

Context: ...xtract worker function source dynamically         worker_src = inspect.getsource(distributed_worker)          ...

[View in documentation](test_modeling_gpt_oss.py_docs.md)

