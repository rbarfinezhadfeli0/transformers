# Keywords: test_compressed_models.py

**File**: `tests/quantization/compressed_tensors_integration/test_compressed_models.py`
**Keywords extracted**: 59

---

## Keyword Index

### `AutoModelForCausalLM`

Occurrences: 10

Context: ...nittest import warnings  from transformers import AutoModelForCausalLM, AutoTokenizer from transformers.testing_utils im...

[View in documentation](test_compressed_models.py_docs.md)

### `AutoTokenizer`

Occurrences: 4

Context: ...s  from transformers import AutoModelForCausalLM, AutoTokenizer from transformers.testing_utils import backend_em...

[View in documentation](test_compressed_models.py_docs.md)

### `CompressedLinear`

Occurrences: 5

Context: ...ompressed_tensors.linear.compressed_linear import CompressedLinear         from compressed_tensors.quantization.util...

[View in documentation](test_compressed_models.py_docs.md)

### `CompressedTensorsConfig`

Occurrences: 10

Context: ...rom transformers.utils.quantization_config import CompressedTensorsConfig   if is_torch_available():     import torch   @re...

[View in documentation](test_compressed_models.py_docs.md)

### `RunCompressedTest`

Occurrences: 1

Context: ... @require_compressed_tensors @require_torch class RunCompressedTest(unittest.TestCase):     tinyllama_w4a16 = "nm-tes...

[View in documentation](test_compressed_models.py_docs.md)

### `StackCompressedModelTest`

Occurrences: 1

Context: ... @require_compressed_tensors @require_torch class StackCompressedModelTest(unittest.TestCase):     # Define stubs as class a...

[View in documentation](test_compressed_models.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...ire_torch class StackCompressedModelTest(unittest.TestCase):     # Define stubs as class attributes     comp...

[View in documentation](test_compressed_models.py_docs.md)

### `_has_nested_attr`

Occurrences: 2

Context: ...y differ due to packing.         """          def _has_nested_attr(obj, attr_path):             attrs = attr_path.sp...

[View in documentation](test_compressed_models.py_docs.md)

### `attr_path`

Occurrences: 2

Context: ...g.         """          def _has_nested_attr(obj, attr_path):             attrs = attr_path.split(".")       ...

[View in documentation](test_compressed_models.py_docs.md)

### `attributes`

Occurrences: 1

Context: ...t(unittest.TestCase):     # Define stubs as class attributes     compressed_uncompressed_model_stubs = [      ...

[View in documentation](test_compressed_models.py_docs.md)

### `backend_empty_cache`

Occurrences: 3

Context: ...oTokenizer from transformers.testing_utils import backend_empty_cache, require_compressed_tensors, require_torch, torch...

[View in documentation](test_compressed_models.py_docs.md)

### `catch_warnings`

Occurrences: 1

Context: ...l_stub=model_stub):                 with warnings.catch_warnings(record=True) as caught_warnings:                 ...

[View in documentation](test_compressed_models.py_docs.md)

### `caught_warnings`

Occurrences: 2

Context: ...     with warnings.catch_warnings(record=True) as caught_warnings:                     warnings.simplefilter("alway...

[View in documentation](test_compressed_models.py_docs.md)

### `comp_decomp_obj`

Occurrences: 4

Context: ...d_leaf_modules(uncompressed):                     comp_decomp_obj = _has_nested_attr(compressed_decompressed, name)...

[View in documentation](test_compressed_models.py_docs.md)

### `compressed_decompressed`

Occurrences: 2

Context: ...pressed=False),                 )                 compressed_decompressed = AutoModelForCausalLM.from_pretrained(          ...

[View in documentation](test_compressed_models.py_docs.md)

### `compressed_linear`

Occurrences: 2

Context: ...rue(self):         from compressed_tensors.linear.compressed_linear import CompressedLinear         from compressed_t...

[View in documentation](test_compressed_models.py_docs.md)

### `compressed_linear_counts`

Occurrences: 6

Context: ...(                 stub,             )             compressed_linear_counts = 0              for _, submodule in iter_named_l...

[View in documentation](test_compressed_models.py_docs.md)

### `compressed_model`

Occurrences: 4

Context: ...utils import iter_named_leaf_modules          for compressed_model, uncompressed_model in self.compressed_uncompress...

[View in documentation](test_compressed_models.py_docs.md)

### `compressed_tensors`

Occurrences: 5

Context: ...r(obj, attr)             return obj          from compressed_tensors.quantization.utils import iter_named_leaf_modules...

[View in documentation](test_compressed_models.py_docs.md)

### `compressed_tensors.linear.compressed_linear`

Occurrences: 2

Context: ..._default_run_compressed__True(self):         from compressed_tensors.linear.compressed_linear import CompressedLinear         from compressed_t...

[View in documentation](test_compressed_models.py_docs.md)

### `compressed_tensors.quantization.utils`

Occurrences: 3

Context: ...r(obj, attr)             return obj          from compressed_tensors.quantization.utils import iter_named_leaf_modules          for compr...

[View in documentation](test_compressed_models.py_docs.md)

### `compressed_uncompressed_model_stubs`

Occurrences: 3

Context: ...Case):     # Define stubs as class attributes     compressed_uncompressed_model_stubs = [         (             "nm-testing/llama2.c-st...

[View in documentation](test_compressed_models.py_docs.md)

### `device_map`

Occurrences: 5

Context: ...          uncompressed_model,                     device_map="auto",                     dtype="auto",        ...

[View in documentation](test_compressed_models.py_docs.md)

### `from_pretrained`

Occurrences: 11

Context: ...              uncompressed = AutoModelForCausalLM.from_pretrained(                     uncompressed_model,         ...

[View in documentation](test_compressed_models.py_docs.md)

### `input_ids`

Occurrences: 8

Context: ...retrained(self.sparse_uncompressed_model)         input_ids = tokenizer(self.prompt, return_tensors="pt").inp...

[View in documentation](test_compressed_models.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...orch, torch_device from transformers.utils import is_torch_available from transformers.utils.quantization_config impor...

[View in documentation](test_compressed_models.py_docs.md)

### `iter_named_leaf_modules`

Occurrences: 6

Context: ...from compressed_tensors.quantization.utils import iter_named_leaf_modules          for compressed_model, uncompressed_model...

[View in documentation](test_compressed_models.py_docs.md)

### `lm_head`

Occurrences: 1

Context: ...    # some linear models are not compressed - ex. lm_head             assert compressed_linear_counts > 0  ...

[View in documentation](test_compressed_models.py_docs.md)

### `max_new_tokens`

Occurrences: 4

Context: ...essed.generate(input_ids.to(uncompressed.device), max_new_tokens=100)          decompressed = AutoModelForCausalLM...

[View in documentation](test_compressed_models.py_docs.md)

### `model_stub`

Occurrences: 6

Context: ...ssing or unexpected keys.         """         for model_stub in self.model_stubs:             with self.subTes...

[View in documentation](test_compressed_models.py_docs.md)

### `model_stubs`

Occurrences: 2

Context: ...or tests that require a single list of stubs.     model_stubs = [stub for pair in compressed_uncompressed_model...

[View in documentation](test_compressed_models.py_docs.md)

### `output_decompressed`

Occurrences: 2

Context: ...rsConfig(run_compressed=False),         )         output_decompressed = decompressed.generate(input_ids.to(decompressed...

[View in documentation](test_compressed_models.py_docs.md)

### `output_rc_false`

Occurrences: 2

Context: ...ig=quantization_config,             )             output_rc_false = model_run_compressed__False.generate(input_ids,...

[View in documentation](test_compressed_models.py_docs.md)

### `output_rc_true`

Occurrences: 2

Context: ...(                 stub,             )             output_rc_true = model_run_compressed__True.generate(input_ids, ...

[View in documentation](test_compressed_models.py_docs.md)

### `output_uncompressed`

Occurrences: 2

Context: ...sConfig(run_compressed=False),         )          output_uncompressed = uncompressed.generate(input_ids.to(uncompressed...

[View in documentation](test_compressed_models.py_docs.md)

### `quantization_config`

Occurrences: 14

Context: ...import is_torch_available from transformers.utils.quantization_config import CompressedTensorsConfig   if is_torch_avai...

[View in documentation](test_compressed_models.py_docs.md)

### `require_compressed_tensors`

Occurrences: 3

Context: ...formers.testing_utils import backend_empty_cache, require_compressed_tensors, require_torch, torch_device from transformers.ut...

[View in documentation](test_compressed_models.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ... backend_empty_cache, require_compressed_tensors, require_torch, torch_device from transformers.utils import is_t...

[View in documentation](test_compressed_models.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ...model)         input_ids = tokenizer(self.prompt, return_tensors="pt").input_ids          uncompressed = AutoModel...

[View in documentation](test_compressed_models.py_docs.md)

### `run_compressed`

Occurrences: 8

Context: ...      quantization_config=CompressedTensorsConfig(run_compressed=False),                 )                 compres...

[View in documentation](test_compressed_models.py_docs.md)

### `sparse_compressed_model`

Occurrences: 2

Context: ...puts matching test, use the sparse-only pair.     sparse_compressed_model = "nm-testing/llama2.c-stories42M-gsm8k-sparse-on...

[View in documentation](test_compressed_models.py_docs.md)

### `sparse_uncompressed_model`

Occurrences: 3

Context: ...a2.c-stories42M-gsm8k-sparse-only-compressed"     sparse_uncompressed_model = "nm-testing/llama2.c-stories42M-gsm8k-sparse-on...

[View in documentation](test_compressed_models.py_docs.md)

### `tearDown`

Occurrences: 2

Context: ..."Paris is the capital of which country?"      def tearDown(self):         gc.collect()         backend_empty...

[View in documentation](test_compressed_models.py_docs.md)

### `test_compressed_uncompressed_model_shapes`

Occurrences: 1

Context: ...cache(torch_device)         gc.collect()      def test_compressed_uncompressed_model_shapes(self):         """         Verify that the weight...

[View in documentation](test_compressed_models.py_docs.md)

### `test_default_run_compressed__False`

Occurrences: 1

Context: ...     assert compressed_linear_counts > 0      def test_default_run_compressed__False(self):         from compressed_tensors.linear.com...

[View in documentation](test_compressed_models.py_docs.md)

### `test_default_run_compressed__True`

Occurrences: 1

Context: ...cache(torch_device)         gc.collect()      def test_default_run_compressed__True(self):         from compressed_tensors.linear.com...

[View in documentation](test_compressed_models.py_docs.md)

### `test_no_warnings_for_all_models`

Occurrences: 1

Context: ...sed and uncompressed models.",         )      def test_no_warnings_for_all_models(self):         """         Confirm that loading a...

[View in documentation](test_compressed_models.py_docs.md)

### `test_outputs_match`

Occurrences: 1

Context: ...d model.",                             )      def test_outputs_match(self):         """         Ensure that the genera...

[View in documentation](test_compressed_models.py_docs.md)

### `test_run_compressed_outputs_match`

Occurrences: 1

Context: ...    assert compressed_linear_counts == 0      def test_run_compressed_outputs_match(self):         """Check that run_compressed=True/...

[View in documentation](test_compressed_models.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...ModelForCausalLM, AutoTokenizer from transformers.testing_utils import backend_empty_cache, require_compressed_te...

[View in documentation](test_compressed_models.py_docs.md)

### `torch`

Occurrences: 3

Context: ...nsorsConfig   if is_torch_available():     import torch   @require_compressed_tensors @require_torch clas...

[View in documentation](test_compressed_models.py_docs.md)

### `torch_device`

Occurrences: 5

Context: ...cache, require_compressed_tensors, require_torch, torch_device from transformers.utils import is_torch_available...

[View in documentation](test_compressed_models.py_docs.md)

### `transformers`

Occurrences: 7

Context: ...import gc import unittest import warnings  from transformers import AutoModelForCausalLM, AutoTokenizer from t...

[View in documentation](test_compressed_models.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...s import AutoModelForCausalLM, AutoTokenizer from transformers.testing_utils import backend_empty_cache, require_compressed_te...

[View in documentation](test_compressed_models.py_docs.md)

### `transformers.utils`

Occurrences: 4

Context: ...pressed_tensors, require_torch, torch_device from transformers.utils import is_torch_available from transformers.utils...

[View in documentation](test_compressed_models.py_docs.md)

### `transformers.utils.quantization_config`

Occurrences: 3

Context: ...transformers.utils import is_torch_available from transformers.utils.quantization_config import CompressedTensorsConfig   if is_torch_avai...

[View in documentation](test_compressed_models.py_docs.md)

### `uncompressed_model`

Occurrences: 5

Context: ...named_leaf_modules          for compressed_model, uncompressed_model in self.compressed_uncompressed_model_stubs:     ...

[View in documentation](test_compressed_models.py_docs.md)

### `unittest`

Occurrences: 3

Context: ...import gc import unittest import warnings  from transformers import AutoMod...

[View in documentation](test_compressed_models.py_docs.md)

### `warnings`

Occurrences: 6

Context: ...import gc import unittest import warnings  from transformers import AutoModelForCausalLM, A...

[View in documentation](test_compressed_models.py_docs.md)

