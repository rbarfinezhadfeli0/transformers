# Keywords: test_modeling_ernie4_5_moe.py

**File**: `tests/models/ernie4_5_moe/test_modeling_ernie4_5_moe.py`
**Keywords extracted**: 87

---

## Keyword Index

### `ArthurZucker`

Occurrences: 1

Context: ...e-2)      # Ignore copy     @unittest.skip("TODO @ArthurZucker investigate later on")     def test_load_balancin...

[View in documentation](test_modeling_ernie4_5_moe.py_docs.md)

### `AutoTokenizer`

Occurrences: 2

Context: ...ort torch      from transformers import (         AutoTokenizer,         Ernie4_5_MoeForCausalLM,         Ernie4_...

[View in documentation](test_modeling_ernie4_5_moe.py_docs.md)

### `BitsAndBytesConfig`

Occurrences: 2

Context: ...unittest  import pytest  from transformers import BitsAndBytesConfig, is_torch_available from transformers.testing_uti...

[View in documentation](test_modeling_ernie4_5_moe.py_docs.md)

### `CausalLMModelTest`

Occurrences: 2

Context: ..._MoeModel,     )  from ...causal_lm_tester import CausalLMModelTest, CausalLMModelTester   class Ernie4_5_MoeModelTes...

[View in documentation](test_modeling_ernie4_5_moe.py_docs.md)

### `Ernie4_5_MoeIntegrationTest`

Occurrences: 1

Context: ...uire_torch_large_accelerator @require_torch class Ernie4_5_MoeIntegrationTest(unittest.TestCase):     @classmethod     def setU...

[View in documentation](test_modeling_ernie4_5_moe.py_docs.md)

### `Ernie4_5_MoeModelTest`

Occurrences: 1

Context: ..._class = Ernie4_5_MoeModel   @require_torch class Ernie4_5_MoeModelTest(CausalLMModelTest, unittest.TestCase):     test_a...

[View in documentation](test_modeling_ernie4_5_moe.py_docs.md)

### `Ernie4_5_MoeModelTester`

Occurrences: 2

Context: ...rt CausalLMModelTest, CausalLMModelTester   class Ernie4_5_MoeModelTester(CausalLMModelTester):     if is_torch_available()...

[View in documentation](test_modeling_ernie4_5_moe.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2025 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_ernie4_5_moe.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch Ernie4.5 MoE model."""  import tempfile import un...

[View in documentation](test_modeling_ernie4_5_moe.py_docs.md)

### `TemporaryDirectory`

Occurrences: 1

Context: ... = model_class(config)              with tempfile.TemporaryDirectory() as tmpdirname:                 model.save_pretr...

[View in documentation](test_modeling_ernie4_5_moe.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...Ernie4_5_MoeModelTest(CausalLMModelTest, unittest.TestCase):     test_all_params_have_gradient = False     m...

[View in documentation](test_modeling_ernie4_5_moe.py_docs.md)

### `add_generation_prompt`

Occurrences: 1

Context: ...zer.apply_chat_template(messages, tokenize=False, add_generation_prompt=True)         model_inputs = tokenizer([text], ad...

[View in documentation](test_modeling_ernie4_5_moe.py_docs.md)

### `add_special_tokens`

Occurrences: 1

Context: ...pt=True)         model_inputs = tokenizer([text], add_special_tokens=False, return_tensors="pt").to(model.device)     ...

[View in documentation](test_modeling_ernie4_5_moe.py_docs.md)

### `all_model_classes`

Occurrences: 1

Context: ...quivalence(self):         for model_class in self.all_model_classes:             if not model_class._supports_flash_a...

[View in documentation](test_modeling_ernie4_5_moe.py_docs.md)

### `apply_chat_template`

Occurrences: 1

Context: ...er", "content": prompt}]         text = tokenizer.apply_chat_template(messages, tokenize=False, add_generation_prompt=T...

[View in documentation](test_modeling_ernie4_5_moe.py_docs.md)

### `assert`

Occurrences: 1

Context: ...nce, not sure where it stems from                 assert torch.allclose(logits_fa, logits, atol=1e-2, rtol...

[View in documentation](test_modeling_ernie4_5_moe.py_docs.md)

### `assert_close`

Occurrences: 2

Context: ..., (91, config.num_experts))         torch.testing.assert_close(result.aux_loss.cpu(), torch.tensor(2, dtype=torc...

[View in documentation](test_modeling_ernie4_5_moe.py_docs.md)

### `assert_not_close`

Occurrences: 1

Context: ...k=None)          # This is to mimic torch.testing.assert_not_close         self.assertNotAlmostEqual(include_padding...

[View in documentation](test_modeling_ernie4_5_moe.py_docs.md)

### `attention_mask`

Occurrences: 8

Context: ...      input_ids = input_dict["input_ids"]         attention_mask = input_ids.ne(1).to(torch_device)         model ...

[View in documentation](test_modeling_ernie4_5_moe.py_docs.md)

### `attention_mask_with_padding`

Occurrences: 1

Context: ...None) == loss(input_ids + padding, attention_mask=attention_mask_with_padding)         pad_length = 1000         # Add padding ...

[View in documentation](test_modeling_ernie4_5_moe.py_docs.md)

### `attn_implementation`

Occurrences: 2

Context: ...                tmpdirname, dtype=torch.bfloat16, attn_implementation="flash_attention_2"                 )            ...

[View in documentation](test_modeling_ernie4_5_moe.py_docs.md)

### `aux_loss`

Occurrences: 5

Context: ...perts))         torch.testing.assert_close(result.aux_loss.cpu(), torch.tensor(2, dtype=torch.float32), rtol...

[View in documentation](test_modeling_ernie4_5_moe.py_docs.md)

### `base_model_class`

Occurrences: 1

Context: ...odelTester):     if is_torch_available():         base_model_class = Ernie4_5_MoeModel   @require_torch class Ernie4...

[View in documentation](test_modeling_ernie4_5_moe.py_docs.md)

### `causal_lm_tester`

Occurrences: 1

Context: ...usalLM,         Ernie4_5_MoeModel,     )  from ...causal_lm_tester import CausalLMModelTest, CausalLMModelTester   c...

[View in documentation](test_modeling_ernie4_5_moe.py_docs.md)

### `device_map`

Occurrences: 1

Context: ...    "baidu/ERNIE-4.5-21B-A3B-PT",                 device_map="auto",                 quantization_config=BitsA...

[View in documentation](test_modeling_ernie4_5_moe.py_docs.md)

### `do_sample`

Occurrences: 1

Context: ...t_ids,             max_new_tokens=32,             do_sample=False,         )         text = tokenizer.decode(...

[View in documentation](test_modeling_ernie4_5_moe.py_docs.md)

### `dummy_input`

Occurrences: 5

Context: ...          model.to(torch_device)                  dummy_input = inputs_dict[model_class.main_input_name]       ...

[View in documentation](test_modeling_ernie4_5_moe.py_docs.md)

### `expert_interval`

Occurrences: 1

Context: ...= 3         config.num_experts = 8         config.expert_interval = 2         config.output_router_logits = True   ...

[View in documentation](test_modeling_ernie4_5_moe.py_docs.md)

### `flash_attn_test`

Occurrences: 1

Context: ...lash_attn     @require_torch_gpu     @pytest.mark.flash_attn_test     @is_flaky()     @slow     def test_flash_attn...

[View in documentation](test_modeling_ernie4_5_moe.py_docs.md)

### `from_pretrained`

Occurrences: 4

Context: ...mpdirname)                 model_fa = model_class.from_pretrained(                     tmpdirname, dtype=torch.bflo...

[View in documentation](test_modeling_ernie4_5_moe.py_docs.md)

### `gc_collect`

Occurrences: 2

Context: ...      del cls.model         cleanup(torch_device, gc_collect=True)      def tearDown(self):         cleanup(to...

[View in documentation](test_modeling_ernie4_5_moe.py_docs.md)

### `generated_ids`

Occurrences: 2

Context: ...e, return_tensors="pt").to(model.device)          generated_ids = model.generate(             model_inputs.input_...

[View in documentation](test_modeling_ernie4_5_moe.py_docs.md)

### `get_model`

Occurrences: 2

Context: ...evice, gc_collect=True)      @classmethod     def get_model(cls):         if cls.model is None:             c...

[View in documentation](test_modeling_ernie4_5_moe.py_docs.md)

### `hidden_states`

Occurrences: 2

Context: ...en_states=True)                  logits = outputs.hidden_states[-1]                 logits_fa = outputs_fa.hidden...

[View in documentation](test_modeling_ernie4_5_moe.py_docs.md)

### `include_padding_result`

Occurrences: 2

Context: ...=None --> we don't exclude padding tokens         include_padding_result = model(padded_input_ids, attention_mask=None)   ...

[View in documentation](test_modeling_ernie4_5_moe.py_docs.md)

### `input_dict`

Occurrences: 2

Context: ... do a backward on it.         """         config, input_dict = self.model_tester.prepare_config_and_inputs_for...

[View in documentation](test_modeling_ernie4_5_moe.py_docs.md)

### `input_ids`

Occurrences: 10

Context: ...       config.output_router_logits = True         input_ids = input_dict["input_ids"]         attention_mask ...

[View in documentation](test_modeling_ernie4_5_moe.py_docs.md)

### `inputs_dict`

Occurrences: 2

Context: ... support Flash Attention 2")              config, inputs_dict = self.model_tester.prepare_config_and_inputs_for...

[View in documentation](test_modeling_ernie4_5_moe.py_docs.md)

### `is_flaky`

Occurrences: 2

Context: ...nsformers.testing_utils import (     cleanup,     is_flaky,     require_bitsandbytes,     require_flash_attn...

[View in documentation](test_modeling_ernie4_5_moe.py_docs.md)

### `is_torch_available`

Occurrences: 3

Context: ...est  from transformers import BitsAndBytesConfig, is_torch_available from transformers.testing_utils import (     clea...

[View in documentation](test_modeling_ernie4_5_moe.py_docs.md)

### `logits_fa`

Occurrences: 2

Context: ...ogits = outputs.hidden_states[-1]                 logits_fa = outputs_fa.hidden_states[-1]                  #...

[View in documentation](test_modeling_ernie4_5_moe.py_docs.md)

### `main_input_name`

Occurrences: 1

Context: ...            dummy_input = inputs_dict[model_class.main_input_name]                 dummy_input = dummy_input.to(tor...

[View in documentation](test_modeling_ernie4_5_moe.py_docs.md)

### `max_new_tokens`

Occurrences: 1

Context: ...(             model_inputs.input_ids,             max_new_tokens=32,             do_sample=False,         )       ...

[View in documentation](test_modeling_ernie4_5_moe.py_docs.md)

### `model_class`

Occurrences: 6

Context: ... test_flash_attn_2_equivalence(self):         for model_class in self.all_model_classes:             if not mod...

[View in documentation](test_modeling_ernie4_5_moe.py_docs.md)

### `model_fa`

Occurrences: 3

Context: ...model.save_pretrained(tmpdirname)                 model_fa = model_class.from_pretrained(                   ...

[View in documentation](test_modeling_ernie4_5_moe.py_docs.md)

### `model_inputs`

Occurrences: 2

Context: ...kenize=False, add_generation_prompt=True)         model_inputs = tokenizer([text], add_special_tokens=False, ret...

[View in documentation](test_modeling_ernie4_5_moe.py_docs.md)

### `model_tester`

Occurrences: 2

Context: ...ntion 2")              config, inputs_dict = self.model_tester.prepare_config_and_inputs_for_common()           ...

[View in documentation](test_modeling_ernie4_5_moe.py_docs.md)

### `model_tester_class`

Occurrences: 1

Context: ...e):     test_all_params_have_gradient = False     model_tester_class = Ernie4_5_MoeModelTester      @require_flash_att...

[View in documentation](test_modeling_ernie4_5_moe.py_docs.md)

### `num_experts`

Occurrences: 2

Context: ...on()         config.num_labels = 3         config.num_experts = 8         config.expert_interval = 2         co...

[View in documentation](test_modeling_ernie4_5_moe.py_docs.md)

### `num_labels`

Occurrences: 1

Context: ...are_config_and_inputs_for_common()         config.num_labels = 3         config.num_experts = 8         config...

[View in documentation](test_modeling_ernie4_5_moe.py_docs.md)

### `output_hidden_states`

Occurrences: 2

Context: ...ice)                 outputs = model(dummy_input, output_hidden_states=True)                 outputs_fa = model_fa(dummy...

[View in documentation](test_modeling_ernie4_5_moe.py_docs.md)

### `output_router_logits`

Occurrences: 1

Context: ...        config.expert_interval = 2         config.output_router_logits = True         input_ids = input_dict["input_ids"...

[View in documentation](test_modeling_ernie4_5_moe.py_docs.md)

### `outputs_fa`

Occurrences: 2

Context: ...input, output_hidden_states=True)                 outputs_fa = model_fa(dummy_input, output_hidden_states=True...

[View in documentation](test_modeling_ernie4_5_moe.py_docs.md)

### `pad_length`

Occurrences: 2

Context: ...tention_mask=attention_mask_with_padding)         pad_length = 1000         # Add padding tokens (assume that ...

[View in documentation](test_modeling_ernie4_5_moe.py_docs.md)

### `pad_token_id`

Occurrences: 1

Context: ... = 1000         # Add padding tokens (assume that pad_token_id=1) to input_ids         padding_block = torch.one...

[View in documentation](test_modeling_ernie4_5_moe.py_docs.md)

### `padded_attention_mask`

Occurrences: 2

Context: ...# this is to simulate padding to the left         padded_attention_mask = padded_input_ids.ne(1).to(torch_device)        ...

[View in documentation](test_modeling_ernie4_5_moe.py_docs.md)

### `padded_input_ids`

Occurrences: 4

Context: ...ngth, dtype=torch.int32).to(torch_device)         padded_input_ids = torch.cat((padding_block, input_ids), dim=1)  #...

[View in documentation](test_modeling_ernie4_5_moe.py_docs.md)

### `padded_result`

Occurrences: 2

Context: ... padded_input_ids.ne(1).to(torch_device)          padded_result = model(padded_input_ids, attention_mask=padded_a...

[View in documentation](test_modeling_ernie4_5_moe.py_docs.md)

### `padding_block`

Occurrences: 2

Context: ...(assume that pad_token_id=1) to input_ids         padding_block = torch.ones(input_ids.shape[0], pad_length, dtyp...

[View in documentation](test_modeling_ernie4_5_moe.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 2

Context: ...          config, inputs_dict = self.model_tester.prepare_config_and_inputs_for_common()             model = model_class(config)        ...

[View in documentation](test_modeling_ernie4_5_moe.py_docs.md)

### `pytest`

Occurrences: 2

Context: ...odel."""  import tempfile import unittest  import pytest  from transformers import BitsAndBytesConfig, is_...

[View in documentation](test_modeling_ernie4_5_moe.py_docs.md)

### `quantization_config`

Occurrences: 1

Context: ...               device_map="auto",                 quantization_config=BitsAndBytesConfig(load_in_4bit=True),           ...

[View in documentation](test_modeling_ernie4_5_moe.py_docs.md)

### `require_bitsandbytes`

Occurrences: 2

Context: ...ing_utils import (     cleanup,     is_flaky,     require_bitsandbytes,     require_flash_attn,     require_torch,     r...

[View in documentation](test_modeling_ernie4_5_moe.py_docs.md)

### `require_flash_attn`

Occurrences: 2

Context: ...anup,     is_flaky,     require_bitsandbytes,     require_flash_attn,     require_torch,     require_torch_gpu,     re...

[View in documentation](test_modeling_ernie4_5_moe.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ...require_bitsandbytes,     require_flash_attn,     require_torch,     require_torch_gpu,     require_torch_large_a...

[View in documentation](test_modeling_ernie4_5_moe.py_docs.md)

### `require_torch_gpu`

Occurrences: 2

Context: ...s,     require_flash_attn,     require_torch,     require_torch_gpu,     require_torch_large_accelerator,     require...

[View in documentation](test_modeling_ernie4_5_moe.py_docs.md)

### `require_torch_large_accelerator`

Occurrences: 2

Context: ...tn,     require_torch,     require_torch_gpu,     require_torch_large_accelerator,     require_torch_multi_accelerator,     slow,  ...

[View in documentation](test_modeling_ernie4_5_moe.py_docs.md)

### `require_torch_multi_accelerator`

Occurrences: 2

Context: ...rch_gpu,     require_torch_large_accelerator,     require_torch_multi_accelerator,     slow,     torch_device, )   if is_torch_avai...

[View in documentation](test_modeling_ernie4_5_moe.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...uts = tokenizer([text], add_special_tokens=False, return_tensors="pt").to(model.device)          generated_ids = m...

[View in documentation](test_modeling_ernie4_5_moe.py_docs.md)

### `router_logits`

Occurrences: 1

Context: ...k=attention_mask)         self.assertEqual(result.router_logits[0].shape, (91, config.num_experts))         torch...

[View in documentation](test_modeling_ernie4_5_moe.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ...yDirectory() as tmpdirname:                 model.save_pretrained(tmpdirname)                 model_fa = model_clas...

[View in documentation](test_modeling_ernie4_5_moe.py_docs.md)

### `setUpClass`

Occurrences: 1

Context: ...Test(unittest.TestCase):     @classmethod     def setUpClass(cls):         cls.model = None      @classmethod ...

[View in documentation](test_modeling_ernie4_5_moe.py_docs.md)

### `skip_special_tokens`

Occurrences: 1

Context: ...        text = tokenizer.decode(generated_ids[0], skip_special_tokens=True).strip("\n")         self.assertEqual(EXPECT...

[View in documentation](test_modeling_ernie4_5_moe.py_docs.md)

### `tearDown`

Occurrences: 1

Context: ...  cleanup(torch_device, gc_collect=True)      def tearDown(self):         cleanup(torch_device, gc_collect=T...

[View in documentation](test_modeling_ernie4_5_moe.py_docs.md)

### `tearDownClass`

Occurrences: 1

Context: ...       cls.model = None      @classmethod     def tearDownClass(cls):         del cls.model         cleanup(torch...

[View in documentation](test_modeling_ernie4_5_moe.py_docs.md)

### `tempfile`

Occurrences: 2

Context: ...te for the PyTorch Ernie4.5 MoE model."""  import tempfile import unittest  import pytest  from transformers...

[View in documentation](test_modeling_ernie4_5_moe.py_docs.md)

### `test_all_params_have_gradient`

Occurrences: 1

Context: ...elTest(CausalLMModelTest, unittest.TestCase):     test_all_params_have_gradient = False     model_tester_class = Ernie4_5_MoeMode...

[View in documentation](test_modeling_ernie4_5_moe.py_docs.md)

### `test_flash_attn_2_equivalence`

Occurrences: 1

Context: ...flash_attn_test     @is_flaky()     @slow     def test_flash_attn_2_equivalence(self):         for model_class in self.all_model_...

[View in documentation](test_modeling_ernie4_5_moe.py_docs.md)

### `test_load_balancing_loss`

Occurrences: 1

Context: ...TODO @ArthurZucker investigate later on")     def test_load_balancing_loss(self):         r"""         Let's make sure we ca...

[View in documentation](test_modeling_ernie4_5_moe.py_docs.md)

### `test_model_21b_a3b_generation`

Occurrences: 1

Context: ...odel      @require_bitsandbytes     @slow     def test_model_21b_a3b_generation(self):         EXPECTED_TEXT_COMPLETION = "User: ...

[View in documentation](test_modeling_ernie4_5_moe.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...BytesConfig, is_torch_available from transformers.testing_utils import (     cleanup,     is_flaky,     require_b...

[View in documentation](test_modeling_ernie4_5_moe.py_docs.md)

### `torch`

Occurrences: 12

Context: ...h_device, )   if is_torch_available():     import torch      from transformers import (         AutoToken...

[View in documentation](test_modeling_ernie4_5_moe.py_docs.md)

### `torch_device`

Occurrences: 10

Context: ...   require_torch_multi_accelerator,     slow,     torch_device, )   if is_torch_available():     import torch   ...

[View in documentation](test_modeling_ernie4_5_moe.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...ort tempfile import unittest  import pytest  from transformers import BitsAndBytesConfig, is_torch_available fro...

[View in documentation](test_modeling_ernie4_5_moe.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...mport BitsAndBytesConfig, is_torch_available from transformers.testing_utils import (     cleanup,     is_flaky,     require_b...

[View in documentation](test_modeling_ernie4_5_moe.py_docs.md)

### `unittest`

Occurrences: 4

Context: ...ch Ernie4.5 MoE model."""  import tempfile import unittest  import pytest  from transformers import BitsAndB...

[View in documentation](test_modeling_ernie4_5_moe.py_docs.md)

