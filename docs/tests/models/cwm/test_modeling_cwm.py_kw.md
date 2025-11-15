# Keywords: test_modeling_cwm.py

**File**: `tests/models/cwm/test_modeling_cwm.py`
**Keywords extracted**: 75

---

## Keyword Index

### `AutoTokenizer`

Occurrences: 6

Context: ...tegration(self):         from transformers import AutoTokenizer          tokenizer = AutoTokenizer.from_pretraine...

[View in documentation](test_modeling_cwm.py_docs.md)

### `CausalLMModelTest`

Occurrences: 2

Context: ... torch_device, )  from ...causal_lm_tester import CausalLMModelTest, CausalLMModelTester   if is_torch_available():  ...

[View in documentation](test_modeling_cwm.py_docs.md)

### `CwmConfig`

Occurrences: 2

Context: ...    from transformers.models.cwm import (         CwmConfig,         CwmForCausalLM,         CwmModel,     ) ...

[View in documentation](test_modeling_cwm.py_docs.md)

### `CwmIntegrationTest`

Occurrences: 1

Context: ...lse None   @require_torch_accelerator @slow class CwmIntegrationTest(unittest.TestCase):     def setUp(self):         ...

[View in documentation](test_modeling_cwm.py_docs.md)

### `CwmModel`

Occurrences: 4

Context: ...       CwmConfig,         CwmForCausalLM,         CwmModel,     )   class CwmModelTester(CausalLMModelTester...

[View in documentation](test_modeling_cwm.py_docs.md)

### `CwmModelTest`

Occurrences: 1

Context: ...  }          return config   @require_torch class CwmModelTest(CausalLMModelTest, unittest.TestCase):     all_mo...

[View in documentation](test_modeling_cwm.py_docs.md)

### `CwmModelTester`

Occurrences: 2

Context: ...  CwmForCausalLM,         CwmModel,     )   class CwmModelTester(CausalLMModelTester):     if is_torch_available()...

[View in documentation](test_modeling_cwm.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2025 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_cwm.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...ch class CwmModelTest(CausalLMModelTest, unittest.TestCase):     all_model_classes = (         (            ...

[View in documentation](test_modeling_cwm.py_docs.md)

### `add_generation_prompt`

Occurrences: 1

Context: ...messages,             tokenize=False,             add_generation_prompt=True,             enable_thinking=True,          ...

[View in documentation](test_modeling_cwm.py_docs.md)

### `all_model_classes`

Occurrences: 1

Context: ...elTest(CausalLMModelTest, unittest.TestCase):     all_model_classes = (         (             CwmModel,             C...

[View in documentation](test_modeling_cwm.py_docs.md)

### `apply_chat_template`

Occurrences: 1

Context: ...o numbers."},         ]          text = tokenizer.apply_chat_template(             messages,             tokenize=False...

[View in documentation](test_modeling_cwm.py_docs.md)

### `attention_type`

Occurrences: 1

Context: ...layer_types[i]             self.assertEqual(layer.attention_type, expected_type)             if expected_type == "...

[View in documentation](test_modeling_cwm.py_docs.md)

### `base_model_class`

Occurrences: 1

Context: ...lable():         config_class = CwmConfig         base_model_class = CwmModel         causal_lm_class = CwmForCausal...

[View in documentation](test_modeling_cwm.py_docs.md)

### `causal_lm_class`

Occurrences: 1

Context: ...onfig         base_model_class = CwmModel         causal_lm_class = CwmForCausalLM      def get_config(self):      ...

[View in documentation](test_modeling_cwm.py_docs.md)

### `causal_lm_tester`

Occurrences: 1

Context: ...celerator,     slow,     torch_device, )  from ...causal_lm_tester import CausalLMModelTest, CausalLMModelTester   i...

[View in documentation](test_modeling_cwm.py_docs.md)

### `config_class`

Occurrences: 1

Context: ...odelTester):     if is_torch_available():         config_class = CwmConfig         base_model_class = CwmModel  ...

[View in documentation](test_modeling_cwm.py_docs.md)

### `device_map`

Occurrences: 3

Context: ... = CwmForCausalLM.from_pretrained("facebook/cwm", device_map="auto", dtype=torch.bfloat16)          self.asser...

[View in documentation](test_modeling_cwm.py_docs.md)

### `do_sample`

Occurrences: 1

Context: ...               max_new_tokens=20,                 do_sample=False,                 temperature=1.0,          ...

[View in documentation](test_modeling_cwm.py_docs.md)

### `enable_thinking`

Occurrences: 1

Context: ...          add_generation_prompt=True,             enable_thinking=True,             preserve_previous_think=True,  ...

[View in documentation](test_modeling_cwm.py_docs.md)

### `eos_token_id`

Occurrences: 1

Context: ...top_p=1.0,                 pad_token_id=tokenizer.eos_token_id,             )          output_ids = generated_id...

[View in documentation](test_modeling_cwm.py_docs.md)

### `expected_logits`

Occurrences: 4

Context: ...rad():             out = model(**inputs)          expected_logits = torch.tensor(             [                 0.5...

[View in documentation](test_modeling_cwm.py_docs.md)

### `expected_text`

Occurrences: 2

Context: ...       89746,             1268,         ]         expected_text = "Okay, I need to write a Python function that a...

[View in documentation](test_modeling_cwm.py_docs.md)

### `expected_token_ids`

Occurrences: 2

Context: ...20, "Should generate exactly 20 tokens")          expected_token_ids = [             33413,             11,           ...

[View in documentation](test_modeling_cwm.py_docs.md)

### `expected_type`

Occurrences: 3

Context: ...yer in enumerate(model.model.layers):             expected_type = model.config.layer_types[i]             self.as...

[View in documentation](test_modeling_cwm.py_docs.md)

### `from_pretrained`

Occurrences: 6

Context: ... AutoTokenizer          tokenizer = AutoTokenizer.from_pretrained("facebook/cwm")         model = CwmForCausalLM.fr...

[View in documentation](test_modeling_cwm.py_docs.md)

### `full_attention`

Occurrences: 1

Context: ...(model.config.layer_types)         self.assertIn("full_attention", model.config.layer_types)         self.assertIn...

[View in documentation](test_modeling_cwm.py_docs.md)

### `gc_collect`

Occurrences: 2

Context: ...   def setUp(self):         cleanup(torch_device, gc_collect=True)      def tearDown(self):         cleanup(to...

[View in documentation](test_modeling_cwm.py_docs.md)

### `generated_ids`

Occurrences: 2

Context: ...evice)          with torch.no_grad():             generated_ids = model.generate(                 **model_inputs,...

[View in documentation](test_modeling_cwm.py_docs.md)

### `generated_text`

Occurrences: 2

Context: ...en(model_inputs.input_ids[0]) :].tolist()         generated_text = tokenizer.decode(output_ids, skip_special_token...

[View in documentation](test_modeling_cwm.py_docs.md)

### `get_config`

Occurrences: 2

Context: ...        causal_lm_class = CwmForCausalLM      def get_config(self):         config = super().get_config()     ...

[View in documentation](test_modeling_cwm.py_docs.md)

### `high_freq_factor`

Occurrences: 1

Context: ...ters = {             "factor": 16.0,             "high_freq_factor": 4.0,             "low_freq_factor": 1.0,       ...

[View in documentation](test_modeling_cwm.py_docs.md)

### `input_ids`

Occurrences: 3

Context: ...     self.assertEqual(out.logits.shape[1], inputs.input_ids.shape[1])         self.assertEqual(out.logits.sha...

[View in documentation](test_modeling_cwm.py_docs.md)

### `is_torch_available`

Occurrences: 6

Context: ...cense.  import unittest  from transformers import is_torch_available from transformers.testing_utils import (     clea...

[View in documentation](test_modeling_cwm.py_docs.md)

### `layer_types`

Occurrences: 5

Context: ...window)         self.assertIsNotNone(model.config.layer_types)         self.assertIn("full_attention", model.co...

[View in documentation](test_modeling_cwm.py_docs.md)

### `long_text`

Occurrences: 2

Context: ...ding_window = model.config.sliding_window         long_text = "for i in range(1000):\n    print(f'iteration {...

[View in documentation](test_modeling_cwm.py_docs.md)

### `low_freq_factor`

Occurrences: 1

Context: ...            "high_freq_factor": 4.0,             "low_freq_factor": 1.0,             "original_max_position_embeddi...

[View in documentation](test_modeling_cwm.py_docs.md)

### `max_new_tokens`

Occurrences: 1

Context: ...(                 **model_inputs,                 max_new_tokens=20,                 do_sample=False,             ...

[View in documentation](test_modeling_cwm.py_docs.md)

### `model_inputs`

Occurrences: 3

Context: ...  preserve_previous_think=True,         )         model_inputs = tokenizer([text], return_tensors="pt").to(model...

[View in documentation](test_modeling_cwm.py_docs.md)

### `model_split_percents`

Occurrences: 1

Context: ...   )     model_tester_class = CwmModelTester      model_split_percents = [0.5, 0.7, 0.8]      _torch_compile_train_cls =...

[View in documentation](test_modeling_cwm.py_docs.md)

### `model_tester_class`

Occurrences: 1

Context: ...if is_torch_available()         else {}     )     model_tester_class = CwmModelTester      model_split_percents = [0.5...

[View in documentation](test_modeling_cwm.py_docs.md)

### `no_grad`

Occurrences: 3

Context: ...ensors="pt").to(model.device)          with torch.no_grad():             out = model(**inputs)          exp...

[View in documentation](test_modeling_cwm.py_docs.md)

### `original_max_position_embeddings`

Occurrences: 1

Context: ...             "low_freq_factor": 1.0,             "original_max_position_embeddings": 8192,             "rope_type": "llama3",       ...

[View in documentation](test_modeling_cwm.py_docs.md)

### `output_ids`

Occurrences: 4

Context: ...id=tokenizer.eos_token_id,             )          output_ids = generated_ids[0][len(model_inputs.input_ids[0])...

[View in documentation](test_modeling_cwm.py_docs.md)

### `pad_token_id`

Occurrences: 1

Context: ...e=1.0,                 top_p=1.0,                 pad_token_id=tokenizer.eos_token_id,             )          ou...

[View in documentation](test_modeling_cwm.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...if is_torch_available()         else ()     )     pipeline_model_mapping = (         {             "feature-extraction": C...

[View in documentation](test_modeling_cwm.py_docs.md)

### `preserve_previous_think`

Occurrences: 1

Context: ...ue,             enable_thinking=True,             preserve_previous_think=True,         )         model_inputs = tokenizer(...

[View in documentation](test_modeling_cwm.py_docs.md)

### `quicksort`

Occurrences: 1

Context: ...del.config.sliding_window)          prompt = "def quicksort(arr):"         inputs = tokenizer(prompt, return_...

[View in documentation](test_modeling_cwm.py_docs.md)

### `require_torch`

Occurrences: 2

Context: ...nsformers.testing_utils import (     cleanup,     require_torch,     require_torch_accelerator,     slow,     tor...

[View in documentation](test_modeling_cwm.py_docs.md)

### `require_torch_accelerator`

Occurrences: 2

Context: ...tils import (     cleanup,     require_torch,     require_torch_accelerator,     slow,     torch_device, )  from ...causal_lm...

[View in documentation](test_modeling_cwm.py_docs.md)

### `return_tensors`

Occurrences: 3

Context: ...icksort(arr):"         inputs = tokenizer(prompt, return_tensors="pt").to(model.device)          with torch.no_gra...

[View in documentation](test_modeling_cwm.py_docs.md)

### `rope_parameters`

Occurrences: 1

Context: ...      config.sliding_window = 8192         config.rope_parameters = {             "factor": 16.0,             "high...

[View in documentation](test_modeling_cwm.py_docs.md)

### `rope_theta`

Occurrences: 1

Context: ...,             "rope_type": "llama3",             "rope_theta": 1000000.0,         }          return config   @...

[View in documentation](test_modeling_cwm.py_docs.md)

### `rope_type`

Occurrences: 1

Context: ...inal_max_position_embeddings": 8192,             "rope_type": "llama3",             "rope_theta": 1000000.0, ...

[View in documentation](test_modeling_cwm.py_docs.md)

### `self_attn`

Occurrences: 2

Context: ...ttention":                 self.assertEqual(layer.self_attn.sliding_window, model.config.sliding_window)     ...

[View in documentation](test_modeling_cwm.py_docs.md)

### `seq_len`

Occurrences: 4

Context: ...xt, return_tensors="pt").to(model.device)         seq_len = inputs.input_ids.shape[1]          # create a s...

[View in documentation](test_modeling_cwm.py_docs.md)

### `setUp`

Occurrences: 1

Context: ...ss CwmIntegrationTest(unittest.TestCase):     def setUp(self):         cleanup(torch_device, gc_collect=T...

[View in documentation](test_modeling_cwm.py_docs.md)

### `skip_special_tokens`

Occurrences: 1

Context: ...    generated_text = tokenizer.decode(output_ids, skip_special_tokens=False)          self.assertEqual(len(output_ids),...

[View in documentation](test_modeling_cwm.py_docs.md)

### `sliding_attention`

Occurrences: 3

Context: ... model.config.layer_types)         self.assertIn("sliding_attention", model.config.layer_types)          for i, layer...

[View in documentation](test_modeling_cwm.py_docs.md)

### `sliding_window`

Occurrences: 10

Context: ...    config = super().get_config()          config.sliding_window = 8192         config.rope_parameters = {        ...

[View in documentation](test_modeling_cwm.py_docs.md)

### `system_prompt`

Occurrences: 2

Context: ...device_map="auto", dtype=torch.bfloat16)          system_prompt = "You are a helpful AI assistant. You always rea...

[View in documentation](test_modeling_cwm.py_docs.md)

### `tearDown`

Occurrences: 1

Context: ...  cleanup(torch_device, gc_collect=True)      def tearDown(self):         cleanup(torch_device, gc_collect=T...

[View in documentation](test_modeling_cwm.py_docs.md)

### `test_cwm_generation_20_tokens`

Occurrences: 1

Context: ...liding_window, sliding_window)      @slow     def test_cwm_generation_20_tokens(self):         from transformers import AutoToken...

[View in documentation](test_modeling_cwm.py_docs.md)

### `test_cwm_integration`

Occurrences: 1

Context: ...torch_device, gc_collect=True)      @slow     def test_cwm_integration(self):         from transformers import AutoToken...

[View in documentation](test_modeling_cwm.py_docs.md)

### `test_cwm_sliding_window_long_sequence`

Occurrences: 1

Context: ...torch.isinf(out.logits).any())      @slow     def test_cwm_sliding_window_long_sequence(self):         from transformers import AutoToken...

[View in documentation](test_modeling_cwm.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...rmers import is_torch_available from transformers.testing_utils import (     cleanup,     require_torch,     requ...

[View in documentation](test_modeling_cwm.py_docs.md)

### `top_p`

Occurrences: 1

Context: ...                 temperature=1.0,                 top_p=1.0,                 pad_token_id=tokenizer.eos_t...

[View in documentation](test_modeling_cwm.py_docs.md)

### `torch`

Occurrences: 17

Context: ...ModelTester   if is_torch_available():     import torch      from transformers.models.cwm import (       ...

[View in documentation](test_modeling_cwm.py_docs.md)

### `torch_device`

Occurrences: 3

Context: ...rch,     require_torch_accelerator,     slow,     torch_device, )  from ...causal_lm_tester import CausalLMModel...

[View in documentation](test_modeling_cwm.py_docs.md)

### `transformers`

Occurrences: 6

Context: ...tations under the License.  import unittest  from transformers import is_torch_available from transformers.testi...

[View in documentation](test_modeling_cwm.py_docs.md)

### `transformers.models.cwm`

Occurrences: 1

Context: ... is_torch_available():     import torch      from transformers.models.cwm import (         CwmConfig,         CwmForCausalL...

[View in documentation](test_modeling_cwm.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ... from transformers import is_torch_available from transformers.testing_utils import (     cleanup,     require_torch,     requ...

[View in documentation](test_modeling_cwm.py_docs.md)

### `unittest`

Occurrences: 3

Context: ...ions and # limitations under the License.  import unittest  from transformers import is_torch_available from...

[View in documentation](test_modeling_cwm.py_docs.md)

### `vocab_size`

Occurrences: 2

Context: ...elf.assertEqual(out.logits.shape[2], model.config.vocab_size)         self.assertFalse(torch.isnan(out.logits)...

[View in documentation](test_modeling_cwm.py_docs.md)

