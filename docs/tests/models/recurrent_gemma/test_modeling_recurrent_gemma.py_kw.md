# Keywords: test_modeling_recurrent_gemma.py

**File**: `tests/models/recurrent_gemma/test_modeling_recurrent_gemma.py`
**Keywords extracted**: 71

---

## Keyword Index

### `AutoModelForCausalLM`

Occurrences: 7

Context: ...ed import parameterized  from transformers import AutoModelForCausalLM, AutoTokenizer, BitsAndBytesConfig, is_torch_avai...

[View in documentation](test_modeling_recurrent_gemma.py_docs.md)

### `AutoTokenizer`

Occurrences: 6

Context: ...d  from transformers import AutoModelForCausalLM, AutoTokenizer, BitsAndBytesConfig, is_torch_available, set_seed...

[View in documentation](test_modeling_recurrent_gemma.py_docs.md)

### `BitsAndBytesConfig`

Occurrences: 2

Context: ...rmers import AutoModelForCausalLM, AutoTokenizer, BitsAndBytesConfig, is_torch_available, set_seed from transformers.t...

[View in documentation](test_modeling_recurrent_gemma.py_docs.md)

### `CausalLMModelTest`

Occurrences: 2

Context: ...urrentGemmaModel  from ...causal_lm_tester import CausalLMModelTest, CausalLMModelTester   class RecurrentGemmaModelT...

[View in documentation](test_modeling_recurrent_gemma.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_recurrent_gemma.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch RecurrentGemma model."""  import unittest  import...

[View in documentation](test_modeling_recurrent_gemma.py_docs.md)

### `RecurrentGemma`

Occurrences: 12

Context: ...der the License. """Testing suite for the PyTorch RecurrentGemma model."""  import unittest  import pytest from pa...

[View in documentation](test_modeling_recurrent_gemma.py_docs.md)

### `RecurrentGemmaIntegrationTest`

Occurrences: 1

Context: ...    pass   @require_torch_accelerator @slow class RecurrentGemmaIntegrationTest(unittest.TestCase):     input_text = ["Hello I am...

[View in documentation](test_modeling_recurrent_gemma.py_docs.md)

### `RecurrentGemmaModel`

Occurrences: 2

Context: ...):     import torch      from transformers import RecurrentGemmaModel  from ...causal_lm_tester import CausalLMModelTes...

[View in documentation](test_modeling_recurrent_gemma.py_docs.md)

### `RecurrentGemmaModelTest`

Occurrences: 1

Context: ...lass = RecurrentGemmaModel   @require_torch class RecurrentGemmaModelTest(CausalLMModelTest, unittest.TestCase):     has_at...

[View in documentation](test_modeling_recurrent_gemma.py_docs.md)

### `RecurrentGemmaModelTester`

Occurrences: 2

Context: ...rt CausalLMModelTest, CausalLMModelTester   class RecurrentGemmaModelTester(CausalLMModelTester):     if is_torch_available()...

[View in documentation](test_modeling_recurrent_gemma.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...currentGemmaModelTest(CausalLMModelTest, unittest.TestCase):     has_attentions = False     model_tester_cla...

[View in documentation](test_modeling_recurrent_gemma.py_docs.md)

### `attention_window_size`

Occurrences: 1

Context: ...ch.float16).to(torch_device)         model.config.attention_window_size = 256  # Make the attention window size shorter t...

[View in documentation](test_modeling_recurrent_gemma.py_docs.md)

### `base_model_class`

Occurrences: 1

Context: ...odelTester):     if is_torch_available():         base_model_class = RecurrentGemmaModel   @require_torch class Recu...

[View in documentation](test_modeling_recurrent_gemma.py_docs.md)

### `batch_decode`

Occurrences: 7

Context: ... do_sample=False)         output_text = tokenizer.batch_decode(output, skip_special_tokens=True)          self.a...

[View in documentation](test_modeling_recurrent_gemma.py_docs.md)

### `causal_lm_tester`

Occurrences: 1

Context: ... transformers import RecurrentGemmaModel  from ...causal_lm_tester import CausalLMModelTest, CausalLMModelTester   c...

[View in documentation](test_modeling_recurrent_gemma.py_docs.md)

### `device_map`

Occurrences: 1

Context: ...       "gg-hf/recurrent-gemma-2b-hf",             device_map={"": torch_device},             quantization_conf...

[View in documentation](test_modeling_recurrent_gemma.py_docs.md)

### `do_sample`

Occurrences: 7

Context: ...put = model.generate(**inputs, max_new_tokens=64, do_sample=False)         output_text = tokenizer.batch_deco...

[View in documentation](test_modeling_recurrent_gemma.py_docs.md)

### `from_pretrained`

Occurrences: 11

Context: ... # fmt: skip         model = AutoModelForCausalLM.from_pretrained(             self.model_id,         ).to(torch_de...

[View in documentation](test_modeling_recurrent_gemma.py_docs.md)

### `get_expectation`

Occurrences: 2

Context: ... }         )         EXPECTED_TEXT = expectations.get_expectation()         model = AutoModelForCausalLM.from_pretr...

[View in documentation](test_modeling_recurrent_gemma.py_docs.md)

### `has_attentions`

Occurrences: 1

Context: ...elTest(CausalLMModelTest, unittest.TestCase):     has_attentions = False     model_tester_class = RecurrentGemmaMo...

[View in documentation](test_modeling_recurrent_gemma.py_docs.md)

### `input_ids`

Occurrences: 2

Context: ...ut_text = tokenizer.batch_decode(output[:, inputs.input_ids.shape[1] :], skip_special_tokens=True)         pr...

[View in documentation](test_modeling_recurrent_gemma.py_docs.md)

### `input_long_text`

Occurrences: 3

Context: ...input_text = ["Hello I am doing", "Hi today"]     input_long_text = ['<bos><s>Marseille, France (CNN)The French pro...

[View in documentation](test_modeling_recurrent_gemma.py_docs.md)

### `input_text`

Occurrences: 4

Context: ...rrentGemmaIntegrationTest(unittest.TestCase):     input_text = ["Hello I am doing", "Hi today"]     input_long...

[View in documentation](test_modeling_recurrent_gemma.py_docs.md)

### `is_torch_available`

Occurrences: 3

Context: ...elForCausalLM, AutoTokenizer, BitsAndBytesConfig, is_torch_available, set_seed from transformers.testing_utils import ...

[View in documentation](test_modeling_recurrent_gemma.py_docs.md)

### `max_new_tokens`

Occurrences: 7

Context: ...evice)          output = model.generate(**inputs, max_new_tokens=64, do_sample=False)         output_text = tokeni...

[View in documentation](test_modeling_recurrent_gemma.py_docs.md)

### `model_id`

Occurrences: 11

Context: ...re of any such video. Lt. Col.']  # fmt: skip     model_id = "google/recurrentgemma-2b"      @require_read_t...

[View in documentation](test_modeling_recurrent_gemma.py_docs.md)

### `model_tester_class`

Occurrences: 1

Context: ...nittest.TestCase):     has_attentions = False     model_tester_class = RecurrentGemmaModelTester      @unittest.skip(r...

[View in documentation](test_modeling_recurrent_gemma.py_docs.md)

### `output_text`

Occurrences: 15

Context: ...puts, max_new_tokens=64, do_sample=False)         output_text = tokenizer.batch_decode(output, skip_special_tok...

[View in documentation](test_modeling_recurrent_gemma.py_docs.md)

### `padding_side`

Occurrences: 5

Context: ....from_pretrained(self.model_id)         tokenizer.padding_side = "right"          inputs = tokenizer(self.input_...

[View in documentation](test_modeling_recurrent_gemma.py_docs.md)

### `parameterized`

Occurrences: 4

Context: ...ma model."""  import unittest  import pytest from parameterized import parameterized  from transformers import Au...

[View in documentation](test_modeling_recurrent_gemma.py_docs.md)

### `past_key_values`

Occurrences: 2

Context: ...mark.generate     @unittest.skip(reason="Rely on `past_key_values` to crop the assistant pkv. Not supported")     d...

[View in documentation](test_modeling_recurrent_gemma.py_docs.md)

### `pytest`

Occurrences: 9

Context: ...RecurrentGemma model."""  import unittest  import pytest from parameterized import parameterized  from tra...

[View in documentation](test_modeling_recurrent_gemma.py_docs.md)

### `quantization_config`

Occurrences: 1

Context: ...       device_map={"": torch_device},             quantization_config=BitsAndBytesConfig(load_in_8bit=True),           ...

[View in documentation](test_modeling_recurrent_gemma.py_docs.md)

### `require_bitsandbytes`

Occurrences: 2

Context: ...mers.testing_utils import (     Expectations,     require_bitsandbytes,     require_read_token,     require_torch,     r...

[View in documentation](test_modeling_recurrent_gemma.py_docs.md)

### `require_read_token`

Occurrences: 6

Context: ...(     Expectations,     require_bitsandbytes,     require_read_token,     require_torch,     require_torch_accelerator...

[View in documentation](test_modeling_recurrent_gemma.py_docs.md)

### `require_torch`

Occurrences: 2

Context: ...require_bitsandbytes,     require_read_token,     require_torch,     require_torch_accelerator,     slow,     tor...

[View in documentation](test_modeling_recurrent_gemma.py_docs.md)

### `require_torch_accelerator`

Occurrences: 2

Context: ...s,     require_read_token,     require_torch,     require_torch_accelerator,     slow,     torch_device, )   if is_torch_avai...

[View in documentation](test_modeling_recurrent_gemma.py_docs.md)

### `return_tensors`

Occurrences: 6

Context: ...ght"          inputs = tokenizer(self.input_text, return_tensors="pt", padding=True).to(torch_device)          out...

[View in documentation](test_modeling_recurrent_gemma.py_docs.md)

### `scaling_type`

Occurrences: 1

Context: ...    def test_model_rope_scaling_from_config(self, scaling_type):         pass   @require_torch_accelerator @slow...

[View in documentation](test_modeling_recurrent_gemma.py_docs.md)

### `set_seed`

Occurrences: 2

Context: ...okenizer, BitsAndBytesConfig, is_torch_available, set_seed from transformers.testing_utils import (     Expe...

[View in documentation](test_modeling_recurrent_gemma.py_docs.md)

### `skip_special_tokens`

Occurrences: 7

Context: ...     output_text = tokenizer.batch_decode(output, skip_special_tokens=True)          self.assertEqual(output_text, EXPE...

[View in documentation](test_modeling_recurrent_gemma.py_docs.md)

### `test_2b_generate`

Occurrences: 1

Context: ...currentgemma-2b"      @require_read_token     def test_2b_generate(self):         EXPECTED_TEXTS = ['Hello I am doin...

[View in documentation](test_modeling_recurrent_gemma.py_docs.md)

### `test_2b_sample`

Occurrences: 1

Context: ... EXPECTED_TEXTS)      @require_read_token     def test_2b_sample(self):         set_seed(0)         expectations =...

[View in documentation](test_modeling_recurrent_gemma.py_docs.md)

### `test_assisted_decoding_matches_greedy_search`

Occurrences: 1

Context: ...o crop the assistant pkv. Not supported")     def test_assisted_decoding_matches_greedy_search(self):         pass      @unittest.skip(reason="R...

[View in documentation](test_modeling_recurrent_gemma.py_docs.md)

### `test_assisted_decoding_sample`

Occurrences: 1

Context: ...del. Not supported with recurrent gemma")     def test_assisted_decoding_sample(self):         pass      @unittest.skip(reason="R...

[View in documentation](test_modeling_recurrent_gemma.py_docs.md)

### `test_beam_sample_generate_dict_output`

Occurrences: 1

Context: ...eration tests")     @pytest.mark.generate     def test_beam_sample_generate_dict_output(self):         pass      @unittest.skip(reason="R...

[View in documentation](test_modeling_recurrent_gemma.py_docs.md)

### `test_beam_search_generate_dict_output`

Occurrences: 1

Context: ...eration tests")     @pytest.mark.generate     def test_beam_search_generate_dict_output(self):         pass      @unittest.skip(reason="R...

[View in documentation](test_modeling_recurrent_gemma.py_docs.md)

### `test_beam_search_generate_dict_outputs_use_cache`

Occurrences: 1

Context: ...eration tests")     @pytest.mark.generate     def test_beam_search_generate_dict_outputs_use_cache(self):         pass      @unittest.skip(reason="R...

[View in documentation](test_modeling_recurrent_gemma.py_docs.md)

### `test_eager_matches_sdpa_generate`

Occurrences: 1

Context: ...ason="RecurrentGemma only supports sdpa")     def test_eager_matches_sdpa_generate(self):         pass      @unittest.skip(reason="S...

[View in documentation](test_modeling_recurrent_gemma.py_docs.md)

### `test_generate_without_input_ids`

Occurrences: 1

Context: ...eration tests")     @pytest.mark.generate     def test_generate_without_input_ids(self):         pass      @unittest.skip(reason="R...

[View in documentation](test_modeling_recurrent_gemma.py_docs.md)

### `test_greedy_generate_dict_outputs`

Occurrences: 1

Context: ...eration tests")     @pytest.mark.generate     def test_greedy_generate_dict_outputs(self):         pass      @unittest.skip(reason="R...

[View in documentation](test_modeling_recurrent_gemma.py_docs.md)

### `test_greedy_generate_dict_outputs_use_cache`

Occurrences: 1

Context: ...eration tests")     @pytest.mark.generate     def test_greedy_generate_dict_outputs_use_cache(self):         pass      @unittest.skip(reason="R...

[View in documentation](test_modeling_recurrent_gemma.py_docs.md)

### `test_left_padding_compatibility`

Occurrences: 1

Context: ...you pad left or right. This is expected")     def test_left_padding_compatibility(self):         pass      @pytest.mark.generate   ...

[View in documentation](test_modeling_recurrent_gemma.py_docs.md)

### `test_long_context`

Occurrences: 1

Context: ..., EXPECTED_TEXT)      @require_read_token     def test_long_context(self):         EXPECTED_GENERATION = [' Jean-Paul...

[View in documentation](test_modeling_recurrent_gemma.py_docs.md)

### `test_longer_than_window`

Occurrences: 1

Context: ...CTED_GENERATION)      @require_read_token     def test_longer_than_window(self):         EXPECTED_GENERATION = [" Robin's c...

[View in documentation](test_modeling_recurrent_gemma.py_docs.md)

### `test_model_2b_8bit`

Occurrences: 1

Context: ...uire_bitsandbytes     @require_read_token     def test_model_2b_8bit(self):         # fmt: off         EXPECTED_TEXTS ...

[View in documentation](test_modeling_recurrent_gemma.py_docs.md)

### `test_model_outputs_equivalence`

Occurrences: 1

Context: ...ual and fails a lot of generation tests")     def test_model_outputs_equivalence(self):         pass      @unittest.skip("Recurren...

[View in documentation](test_modeling_recurrent_gemma.py_docs.md)

### `test_model_parallel_beam_search`

Occurrences: 1

Context: ...eason="Past key values are not returned")     def test_model_parallel_beam_search(self):         pass      @parameterized.expand([(...

[View in documentation](test_modeling_recurrent_gemma.py_docs.md)

### `test_model_parallelism`

Occurrences: 1

Context: ...eason="Past key values are not returned")     def test_model_parallelism(self):         pass      @unittest.skip(reason="P...

[View in documentation](test_modeling_recurrent_gemma.py_docs.md)

### `test_model_rope_scaling_frequencies`

Occurrences: 1

Context: ...a doesn't have RoPE scaling implemented")     def test_model_rope_scaling_frequencies(self):         pass      @parameterized.expand([(...

[View in documentation](test_modeling_recurrent_gemma.py_docs.md)

### `test_model_rope_scaling_from_config`

Occurrences: 1

Context: ...a doesn't have RoPE scaling implemented")     def test_model_rope_scaling_from_config(self, scaling_type):         pass   @require_torc...

[View in documentation](test_modeling_recurrent_gemma.py_docs.md)

### `test_prompt_lookup_decoding_matches_greedy_search`

Occurrences: 1

Context: ...eason="Past key values are not returned")     def test_prompt_lookup_decoding_matches_greedy_search(self):         pass      @unittest.skip(reason="P...

[View in documentation](test_modeling_recurrent_gemma.py_docs.md)

### `test_training_gradient_checkpointing_use_reentrant_false`

Occurrences: 1

Context: ...QRBound is known to have issues with gc")     def test_training_gradient_checkpointing_use_reentrant_false(self):         pass      @unittest.skip(reason="P...

[View in documentation](test_modeling_recurrent_gemma.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...g, is_torch_available, set_seed from transformers.testing_utils import (     Expectations,     require_bitsandbyt...

[View in documentation](test_modeling_recurrent_gemma.py_docs.md)

### `torch`

Occurrences: 5

Context: ...h_device, )   if is_torch_available():     import torch      from transformers import RecurrentGemmaModel...

[View in documentation](test_modeling_recurrent_gemma.py_docs.md)

### `torch_device`

Occurrences: 13

Context: ...rch,     require_torch_accelerator,     slow,     torch_device, )   if is_torch_available():     import torch   ...

[View in documentation](test_modeling_recurrent_gemma.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...est from parameterized import parameterized  from transformers import AutoModelForCausalLM, AutoTokenizer, BitsA...

[View in documentation](test_modeling_recurrent_gemma.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...AndBytesConfig, is_torch_available, set_seed from transformers.testing_utils import (     Expectations,     require_bitsandbyt...

[View in documentation](test_modeling_recurrent_gemma.py_docs.md)

### `unittest`

Occurrences: 20

Context: ... for the PyTorch RecurrentGemma model."""  import unittest  import pytest from parameterized import paramete...

[View in documentation](test_modeling_recurrent_gemma.py_docs.md)

