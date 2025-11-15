# Keywords: test_modeling_exaone4.py

**File**: `tests/models/exaone4/test_modeling_exaone4.py`
**Keywords extracted**: 67

---

## Keyword Index

### `AutoTokenizer`

Occurrences: 5

Context: ...ng import version  from transformers import (     AutoTokenizer,     GenerationConfig,     is_torch_available, ) ...

[View in documentation](test_modeling_exaone4.py_docs.md)

### `CausalLMModelTest`

Occurrences: 2

Context: ... torch_device, )  from ...causal_lm_tester import CausalLMModelTest, CausalLMModelTester   if is_torch_available():  ...

[View in documentation](test_modeling_exaone4.py_docs.md)

### `Exaone4IntegrationTest`

Occurrences: 1

Context: ...plit_percents = [0.5, 0.6]   @require_torch class Exaone4IntegrationTest(unittest.TestCase):     TEST_MODEL_ID = "LGAI-EXA...

[View in documentation](test_modeling_exaone4.py_docs.md)

### `Exaone4ModelTest`

Occurrences: 1

Context: ...model_class = Exaone4Model   @require_torch class Exaone4ModelTest(CausalLMModelTest, unittest.TestCase):     model_...

[View in documentation](test_modeling_exaone4.py_docs.md)

### `Exaone4ModelTester`

Occurrences: 2

Context: ...4ForCausalLM,         Exaone4Model,     )   class Exaone4ModelTester(CausalLMModelTester):     if is_torch_available()...

[View in documentation](test_modeling_exaone4.py_docs.md)

### `GenerationConfig`

Occurrences: 2

Context: ...from transformers import (     AutoTokenizer,     GenerationConfig,     is_torch_available, ) from transformers.test...

[View in documentation](test_modeling_exaone4.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...utf-8 # Copyright 2025 The LG AI Research and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_exaone4.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch EXAONE 4.0 model."""  import unittest  import pyt...

[View in documentation](test_modeling_exaone4.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...lass Exaone4ModelTest(CausalLMModelTest, unittest.TestCase):     model_tester_class = Exaone4ModelTester    ...

[View in documentation](test_modeling_exaone4.py_docs.md)

### `TorchExportableModuleWithStaticCache`

Occurrences: 2

Context: ...mers.integrations.executorch import (             TorchExportableModuleWithStaticCache,             convert_and_export_with_cache,      ...

[View in documentation](test_modeling_exaone4.py_docs.md)

### `assert_close`

Occurrences: 2

Context: ...5.0000, 25.3750]         )          torch.testing.assert_close(out.mean(-1), EXPECTED_MEAN, atol=1e-2, rtol=1e-2...

[View in documentation](test_modeling_exaone4.py_docs.md)

### `attn_implementation`

Occurrences: 7

Context: ...ODEL_ID, device_map="auto", dtype=torch.bfloat16, attn_implementation="eager"         )         input_ids = tokenizer.e...

[View in documentation](test_modeling_exaone4.py_docs.md)

### `base_model_class`

Occurrences: 1

Context: ...odelTester):     if is_torch_available():         base_model_class = Exaone4Model   @require_torch class Exaone4Mode...

[View in documentation](test_modeling_exaone4.py_docs.md)

### `batch_decode`

Occurrences: 1

Context: ...s         )         ep_generated_text = tokenizer.batch_decode(ep_generated_ids, skip_special_tokens=True)      ...

[View in documentation](test_modeling_exaone4.py_docs.md)

### `batch_size`

Occurrences: 3

Context: ...tic"         attn_implementation = "sdpa"         batch_size = 1         model = Exaone4ForCausalLM.from_pretr...

[View in documentation](test_modeling_exaone4.py_docs.md)

### `cache_config`

Occurrences: 1

Context: ...max_length=max_generation_length,                 cache_config={                     "batch_size": batch_size,  ...

[View in documentation](test_modeling_exaone4.py_docs.md)

### `cache_implementation`

Occurrences: 4

Context: ...o): automatic compilation, i.e. compilation when `cache_implementation="static"` is used, leaves         # some memory a...

[View in documentation](test_modeling_exaone4.py_docs.md)

### `causal_lm_tester`

Occurrences: 1

Context: ...celerator,     slow,     torch_device, )  from ...causal_lm_tester import CausalLMModelTest, CausalLMModelTester   i...

[View in documentation](test_modeling_exaone4.py_docs.md)

### `convert_and_export_with_cache`

Occurrences: 2

Context: ...TorchExportableModuleWithStaticCache,             convert_and_export_with_cache,         )          tokenizer = AutoTokenizer.fro...

[View in documentation](test_modeling_exaone4.py_docs.md)

### `device_map`

Occurrences: 6

Context: ...ined(             self.TEST_MODEL_ID,             device_map="auto",             dtype=torch.bfloat16,        ...

[View in documentation](test_modeling_exaone4.py_docs.md)

### `embed_tokens`

Occurrences: 5

Context: ...ut_ids = torch.tensor([input_ids]).to(model.model.embed_tokens.weight.device)         with torch.no_grad():     ...

[View in documentation](test_modeling_exaone4.py_docs.md)

### `ep_generated_ids`

Occurrences: 2

Context: ...am = convert_and_export_with_cache(model)         ep_generated_ids = TorchExportableModuleWithStaticCache.generate( ...

[View in documentation](test_modeling_exaone4.py_docs.md)

### `ep_generated_text`

Occurrences: 2

Context: ..., max_new_tokens=max_new_tokens         )         ep_generated_text = tokenizer.batch_decode(ep_generated_ids, skip_s...

[View in documentation](test_modeling_exaone4.py_docs.md)

### `exported_program`

Occurrences: 3

Context: ...hape[-1]          # Static Cache + export         exported_program = convert_and_export_with_cache(model)         ep...

[View in documentation](test_modeling_exaone4.py_docs.md)

### `flash_attn_test`

Occurrences: 1

Context: ...ssertEqual(EXPECTED_TEXT, text)      @pytest.mark.flash_attn_test     @slow     @require_torch_accelerator     @req...

[View in documentation](test_modeling_exaone4.py_docs.md)

### `from_pretrained`

Occurrences: 10

Context: ...7, 94640, 373]         model = Exaone4ForCausalLM.from_pretrained(             self.TEST_MODEL_ID,             devi...

[View in documentation](test_modeling_exaone4.py_docs.md)

### `gc_collect`

Occurrences: 2

Context: ...   def setUp(self):         cleanup(torch_device, gc_collect=True)      def tearDown(self):         # TODO (jo...

[View in documentation](test_modeling_exaone4.py_docs.md)

### `generated_ids`

Occurrences: 8

Context: ...ice)          # greedy generation outputs         generated_ids = model.generate(input_ids, max_new_tokens=20, te...

[View in documentation](test_modeling_exaone4.py_docs.md)

### `generation_config`

Occurrences: 1

Context: ...n_implementation=attn_implementation,             generation_config=GenerationConfig(                 use_cache=True,...

[View in documentation](test_modeling_exaone4.py_docs.md)

### `input_ids`

Occurrences: 16

Context: ...   @slow     def test_model_logits(self):         input_ids = [405, 7584, 79579, 76636, 2907, 94640, 373]    ...

[View in documentation](test_modeling_exaone4.py_docs.md)

### `is_torch_available`

Occurrences: 3

Context: ...rt (     AutoTokenizer,     GenerationConfig,     is_torch_available, ) from transformers.testing_utils import (     c...

[View in documentation](test_modeling_exaone4.py_docs.md)

### `max_cache_len`

Occurrences: 1

Context: ...   "batch_size": batch_size,                     "max_cache_len": max_generation_length,                 },      ...

[View in documentation](test_modeling_exaone4.py_docs.md)

### `max_generation_length`

Occurrences: 4

Context: ...he Deep Learning is \n['Deep Learning',"]         max_generation_length = tokenizer(EXPECTED_TEXT_COMPLETION, return_tens...

[View in documentation](test_modeling_exaone4.py_docs.md)

### `max_length`

Occurrences: 1

Context: ...lementation=cache_implementation,                 max_length=max_generation_length,                 cache_conf...

[View in documentation](test_modeling_exaone4.py_docs.md)

### `max_new_tokens`

Occurrences: 7

Context: ...        generated_ids = model.generate(input_ids, max_new_tokens=20, temperature=0)         text = tokenizer.decod...

[View in documentation](test_modeling_exaone4.py_docs.md)

### `model_split_percents`

Occurrences: 1

Context: ...:     model_tester_class = Exaone4ModelTester     model_split_percents = [0.5, 0.6]   @require_torch class Exaone4Integr...

[View in documentation](test_modeling_exaone4.py_docs.md)

### `model_tester_class`

Occurrences: 1

Context: ...elTest(CausalLMModelTest, unittest.TestCase):     model_tester_class = Exaone4ModelTester     model_split_percents = [...

[View in documentation](test_modeling_exaone4.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...el.embed_tokens.weight.device)         with torch.no_grad():             out = model(input_ids).logits.floa...

[View in documentation](test_modeling_exaone4.py_docs.md)

### `packaging`

Occurrences: 1

Context: ....0 model."""  import unittest  import pytest from packaging import version  from transformers import (     Au...

[View in documentation](test_modeling_exaone4.py_docs.md)

### `padding_side`

Occurrences: 1

Context: ...AutoTokenizer.from_pretrained(self.TEST_MODEL_ID, padding_side="right")         EXPECTED_TEXT_COMPLETION = ["The...

[View in documentation](test_modeling_exaone4.py_docs.md)

### `prompt_token_ids`

Occurrences: 4

Context: ...sors="pt", padding=True).to(model.device)         prompt_token_ids = prompt_tokens["input_ids"]         max_new_toke...

[View in documentation](test_modeling_exaone4.py_docs.md)

### `prompt_tokens`

Occurrences: 2

Context: ...       prompt = ["The Deep Learning is "]         prompt_tokens = tokenizer(prompt, return_tensors="pt", padding=...

[View in documentation](test_modeling_exaone4.py_docs.md)

### `pytest`

Occurrences: 3

Context: ...rch EXAONE 4.0 model."""  import unittest  import pytest from packaging import version  from transformers ...

[View in documentation](test_modeling_exaone4.py_docs.md)

### `require_flash_attn`

Occurrences: 2

Context: ...nsformers.testing_utils import (     cleanup,     require_flash_attn,     require_torch,     require_torch_accelerator...

[View in documentation](test_modeling_exaone4.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ...import (     cleanup,     require_flash_attn,     require_torch,     require_torch_accelerator,     slow,     tor...

[View in documentation](test_modeling_exaone4.py_docs.md)

### `require_torch_accelerator`

Occurrences: 3

Context: ...p,     require_flash_attn,     require_torch,     require_torch_accelerator,     slow,     torch_device, )  from ...causal_lm...

[View in documentation](test_modeling_exaone4.py_docs.md)

### `return_tensors`

Occurrences: 5

Context: ...   )         input_ids = tokenizer.encode(prompt, return_tensors="pt").to(model.model.embed_tokens.weight.device) ...

[View in documentation](test_modeling_exaone4.py_docs.md)

### `setUp`

Occurrences: 1

Context: ..._MODEL_ID = "LGAI-EXAONE/EXAONE-4.0-32B"      def setUp(self):         cleanup(torch_device, gc_collect=T...

[View in documentation](test_modeling_exaone4.py_docs.md)

### `skip_special_tokens`

Occurrences: 4

Context: ...        text = tokenizer.decode(generated_ids[0], skip_special_tokens=True)         self.assertEqual(EXPECTED_TEXT, tex...

[View in documentation](test_modeling_exaone4.py_docs.md)

### `tearDown`

Occurrences: 1

Context: ...  cleanup(torch_device, gc_collect=True)      def tearDown(self):         # TODO (joao): automatic compilati...

[View in documentation](test_modeling_exaone4.py_docs.md)

### `test_export_static_cache`

Occurrences: 1

Context: ... @pytest.mark.torch_export_test     @slow     def test_export_static_cache(self):         if version.parse(torch.__version__...

[View in documentation](test_modeling_exaone4.py_docs.md)

### `test_model_generation_beyond_sliding_window`

Occurrences: 1

Context: ...     @slow     @require_torch_accelerator     def test_model_generation_beyond_sliding_window(self):         EXPECTED_TEXT_COMPLETION = " This ...

[View in documentation](test_modeling_exaone4.py_docs.md)

### `test_model_generation_eager`

Occurrences: 1

Context: ...D_SLICE, atol=1e-4, rtol=1e-4)      @slow     def test_model_generation_eager(self):         EXPECTED_TEXT = "Tell me about the...

[View in documentation](test_modeling_exaone4.py_docs.md)

### `test_model_generation_long_flash`

Occurrences: 1

Context: ...torch_accelerator     @require_flash_attn     def test_model_generation_long_flash(self):         EXPECTED_OUTPUT_TOKEN_IDS = [433, ...

[View in documentation](test_modeling_exaone4.py_docs.md)

### `test_model_generation_sdpa`

Occurrences: 1

Context: ...sertEqual(EXPECTED_TEXT, text)      @slow     def test_model_generation_sdpa(self):         EXPECTED_TEXT = "Tell me about the...

[View in documentation](test_modeling_exaone4.py_docs.md)

### `test_model_logits`

Occurrences: 1

Context: ...torch_device, gc_collect=True)      @slow     def test_model_logits(self):         input_ids = [405, 7584, 79579, 766...

[View in documentation](test_modeling_exaone4.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...nfig,     is_torch_available, ) from transformers.testing_utils import (     cleanup,     require_flash_attn,    ...

[View in documentation](test_modeling_exaone4.py_docs.md)

### `torch`

Occurrences: 16

Context: ...ModelTester   if is_torch_available():     import torch      from transformers import (         Exaone4Fo...

[View in documentation](test_modeling_exaone4.py_docs.md)

### `torch_device`

Occurrences: 3

Context: ...rch,     require_torch_accelerator,     slow,     torch_device, )  from ...causal_lm_tester import CausalLMModel...

[View in documentation](test_modeling_exaone4.py_docs.md)

### `torch_export_test`

Occurrences: 1

Context: ...EXPECTED_TEXT_COMPLETION, text)      @pytest.mark.torch_export_test     @slow     def test_export_static_cache(self):...

[View in documentation](test_modeling_exaone4.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...import pytest from packaging import version  from transformers import (     AutoTokenizer,     GenerationConfig,...

[View in documentation](test_modeling_exaone4.py_docs.md)

### `transformers.integrations.executorch`

Occurrences: 1

Context: ...est requires torch >= 2.4 to run.")          from transformers.integrations.executorch import (             TorchExportableModuleWithSta...

[View in documentation](test_modeling_exaone4.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ... GenerationConfig,     is_torch_available, ) from transformers.testing_utils import (     cleanup,     require_flash_attn,    ...

[View in documentation](test_modeling_exaone4.py_docs.md)

### `unittest`

Occurrences: 3

Context: ...uite for the PyTorch EXAONE 4.0 model."""  import unittest  import pytest from packaging import version  fro...

[View in documentation](test_modeling_exaone4.py_docs.md)

### `use_cache`

Occurrences: 1

Context: ...neration_config=GenerationConfig(                 use_cache=True,                 cache_implementation=cache_...

[View in documentation](test_modeling_exaone4.py_docs.md)

### `version`

Occurrences: 3

Context: ...ort unittest  import pytest from packaging import version  from transformers import (     AutoTokenizer,   ...

[View in documentation](test_modeling_exaone4.py_docs.md)

