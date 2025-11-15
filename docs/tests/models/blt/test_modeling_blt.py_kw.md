# Keywords: test_modeling_blt.py

**File**: `tests/models/blt/test_modeling_blt.py`
**Keywords extracted**: 100

---

## Keyword Index

### `AutoTokenizer`

Occurrences: 5

Context: ...ed import parameterized  from transformers import AutoTokenizer, is_torch_available from transformers.testing_uti...

[View in documentation](test_modeling_blt.py_docs.md)

### `BltConfig`

Occurrences: 2

Context: ...):     import torch      from transformers import BltConfig, BltForCausalLM, BltModel   class BltModelTester(...

[View in documentation](test_modeling_blt.py_docs.md)

### `BltIntegrationTest`

Occurrences: 1

Context: ...tols         )   @require_torch_accelerator class BltIntegrationTest(unittest.TestCase):     def setup(self):         ...

[View in documentation](test_modeling_blt.py_docs.md)

### `BltModel`

Occurrences: 2

Context: ...om transformers import BltConfig, BltForCausalLM, BltModel   class BltModelTester(CausalLMModelTester):     ...

[View in documentation](test_modeling_blt.py_docs.md)

### `BltModelTest`

Occurrences: 1

Context: ...ize          return config   @require_torch class BltModelTest(CausalLMModelTest, unittest.TestCase):     model_...

[View in documentation](test_modeling_blt.py_docs.md)

### `BltModelTester`

Occurrences: 2

Context: ...mport BltConfig, BltForCausalLM, BltModel   class BltModelTester(CausalLMModelTester):     if is_torch_available()...

[View in documentation](test_modeling_blt.py_docs.md)

### `CausalLMModelTest`

Occurrences: 2

Context: ... torch_device, )  from ...causal_lm_tester import CausalLMModelTest, CausalLMModelTester from ...test_modeling_common...

[View in documentation](test_modeling_blt.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2025 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_blt.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch Blt model."""  import unittest  import pytest fro...

[View in documentation](test_modeling_blt.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...ch class BltModelTest(CausalLMModelTest, unittest.TestCase):     model_tester_class = BltModelTester      # ...

[View in documentation](test_modeling_blt.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...e():         base_model_class = BltModel      def __init__(         self,         parent,         ignore_ind...

[View in documentation](test_modeling_blt.py_docs.md)

### `assert_close`

Occurrences: 2

Context: ...ids]).to(torch_device))[0]          torch.testing.assert_close(EXPECTED_OUTPUT, output[0, :2, :30], rtol=1e-4, a...

[View in documentation](test_modeling_blt.py_docs.md)

### `attn_implementation`

Occurrences: 6

Context: ...pretrained("itazap/blt-1b-hf", device_map="auto", attn_implementation="sdpa")          tokenizer = AutoTokenizer.from_p...

[View in documentation](test_modeling_blt.py_docs.md)

### `base_model_class`

Occurrences: 1

Context: ...odelTester):     if is_torch_available():         base_model_class = BltModel      def __init__(         self,      ...

[View in documentation](test_modeling_blt.py_docs.md)

### `batch_size`

Occurrences: 1

Context: ...      self.is_training = is_training         self.batch_size = 3          # Common parameters for all configs ...

[View in documentation](test_modeling_blt.py_docs.md)

### `cache_implementation`

Occurrences: 2

Context: ...o): automatic compilation, i.e. compilation when `cache_implementation="static"` is used, leaves         # some memory a...

[View in documentation](test_modeling_blt.py_docs.md)

### `causal_lm_tester`

Occurrences: 1

Context: ...orch_bf16,     slow,     torch_device, )  from ...causal_lm_tester import CausalLMModelTest, CausalLMModelTester fro...

[View in documentation](test_modeling_blt.py_docs.md)

### `causal_mask`

Occurrences: 1

Context: ...his is because we are hitting edge cases with the causal_mask buffer     model_split_percents = [0.5, 0.7, 0.8]...

[View in documentation](test_modeling_blt.py_docs.md)

### `cross_attn_k`

Occurrences: 1

Context: ...1,             max_patch_length=None,             cross_attn_k=2,             encoder_hash_byte_group_size=self....

[View in documentation](test_modeling_blt.py_docs.md)

### `decoder_config`

Occurrences: 5

Context: ... "dropout": self.dropout,         }          self.decoder_config = {             "vocab_size": self.vocab_size,   ...

[View in documentation](test_modeling_blt.py_docs.md)

### `device_map`

Occurrences: 6

Context: ...ltForCausalLM.from_pretrained("itazap/blt-1b-hf", device_map="auto", attn_implementation="sdpa")          toke...

[View in documentation](test_modeling_blt.py_docs.md)

### `do_sample`

Occurrences: 4

Context: ... **inputs, max_new_tokens=NUM_TOKENS_TO_GENERATE, do_sample=False, use_cache=False         )          output_...

[View in documentation](test_modeling_blt.py_docs.md)

### `enable_kernels`

Occurrences: 2

Context: ...ttention_mask,         output_attentions,         enable_kernels,     ):         "We need to relax a bit the `atol...

[View in documentation](test_modeling_blt.py_docs.md)

### `encoder_config`

Occurrences: 5

Context: ... "dropout": self.dropout,         }          self.encoder_config = {             "hidden_size": self.hidden_size, ...

[View in documentation](test_modeling_blt.py_docs.md)

### `encoder_hash_byte_group_nb_functions`

Occurrences: 3

Context: ...f.encoder_hash_byte_group_vocab = 64         self.encoder_hash_byte_group_nb_functions = 1         # Common parameters for all configs  ...

[View in documentation](test_modeling_blt.py_docs.md)

### `encoder_hash_byte_group_size`

Occurrences: 3

Context: ...ps = 1e-5         self.dropout = 0.0         self.encoder_hash_byte_group_size = [2, 3]         self.encoder_hash_byte_group_voc...

[View in documentation](test_modeling_blt.py_docs.md)

### `encoder_hash_byte_group_vocab`

Occurrences: 3

Context: ...ncoder_hash_byte_group_size = [2, 3]         self.encoder_hash_byte_group_vocab = 64         self.encoder_hash_byte_group_nb_func...

[View in documentation](test_modeling_blt.py_docs.md)

### `from_pretrained`

Occurrences: 10

Context: ...pt = "my name is"          model = BltForCausalLM.from_pretrained("itazap/blt-1b-hf", device_map="auto", attn_imple...

[View in documentation](test_modeling_blt.py_docs.md)

### `gc_collect`

Occurrences: 2

Context: ...   def setup(self):         cleanup(torch_device, gc_collect=True)      def tearDown(self):         # TODO (jo...

[View in documentation](test_modeling_blt.py_docs.md)

### `generated_ids`

Occurrences: 8

Context: ...t, return_tensors="pt").to(model.device)          generated_ids = model.generate(             **inputs, max_new_t...

[View in documentation](test_modeling_blt.py_docs.md)

### `generation_config`

Occurrences: 1

Context: ...rch_dtype=torch.bfloat16         )          model.generation_config.cache_implementation = "static"          tokenize...

[View in documentation](test_modeling_blt.py_docs.md)

### `get_config`

Occurrences: 1

Context: ...self.encoder_config["num_hidden_layers"]      def get_config(self):         config = BltConfig(             vo...

[View in documentation](test_modeling_blt.py_docs.md)

### `global_config`

Occurrences: 3

Context: ... "dropout": self.dropout,         }          self.global_config = {             "hidden_size": self.hidden_size *...

[View in documentation](test_modeling_blt.py_docs.md)

### `hidden_act`

Occurrences: 9

Context: ...         self.intermediate_size = 32         self.hidden_act = "silu"         self.max_position_embeddings = 3...

[View in documentation](test_modeling_blt.py_docs.md)

### `hidden_size`

Occurrences: 12

Context: ... # Common parameters for all configs         self.hidden_size = 16         self.num_hidden_layers = 1         s...

[View in documentation](test_modeling_blt.py_docs.md)

### `hidden_size_global`

Occurrences: 1

Context: ...    "hidden_size": self.hidden_size,             "hidden_size_global": self.hidden_size * 2,  # Must match global tran...

[View in documentation](test_modeling_blt.py_docs.md)

### `ignore_index`

Occurrences: 3

Context: ...f __init__(         self,         parent,         ignore_index=-100,         seq_length=7,         is_training=T...

[View in documentation](test_modeling_blt.py_docs.md)

### `input_ids`

Occurrences: 4

Context: ...            ]         ).to(torch_device)          input_ids = [1, 42, 21, 12, 43, 23, 1, 4]          model = ...

[View in documentation](test_modeling_blt.py_docs.md)

### `inputs_embeds`

Occurrences: 2

Context: ... for its hash-based embedding computation, making inputs_embeds generation incompatible with identical outputs"  ...

[View in documentation](test_modeling_blt.py_docs.md)

### `intermediate_size`

Occurrences: 9

Context: ...        self.num_key_value_heads = 2         self.intermediate_size = 32         self.hidden_act = "silu"         sel...

[View in documentation](test_modeling_blt.py_docs.md)

### `is_torch_available`

Occurrences: 4

Context: ...eterized  from transformers import AutoTokenizer, is_torch_available from transformers.testing_utils import (     clea...

[View in documentation](test_modeling_blt.py_docs.md)

### `is_training`

Occurrences: 3

Context: ... ignore_index=-100,         seq_length=7,         is_training=True,     ):         super().__init__(parent)    ...

[View in documentation](test_modeling_blt.py_docs.md)

### `max_new_tokens`

Occurrences: 4

Context: ...rated_ids = model.generate(             **inputs, max_new_tokens=NUM_TOKENS_TO_GENERATE, do_sample=False, use_cach...

[View in documentation](test_modeling_blt.py_docs.md)

### `max_patch_length`

Occurrences: 1

Context: ...7,             patching_batch_size=1,             max_patch_length=None,             cross_attn_k=2,             enc...

[View in documentation](test_modeling_blt.py_docs.md)

### `max_position_embeddings`

Occurrences: 11

Context: ... 32         self.hidden_act = "silu"         self.max_position_embeddings = 32         self.vocab_size = 32         self.ro...

[View in documentation](test_modeling_blt.py_docs.md)

### `model_split_percents`

Occurrences: 1

Context: ...itting edge cases with the causal_mask buffer     model_split_percents = [0.5, 0.7, 0.8]      # used in `test_torch_comp...

[View in documentation](test_modeling_blt.py_docs.md)

### `model_tester_class`

Occurrences: 1

Context: ...elTest(CausalLMModelTest, unittest.TestCase):     model_tester_class = BltModelTester      # Need to use `0.8` instead...

[View in documentation](test_modeling_blt.py_docs.md)

### `no_grad`

Occurrences: 2

Context: ...on="sdpa", device_map="auto")          with torch.no_grad():             output = model(torch.tensor([input...

[View in documentation](test_modeling_blt.py_docs.md)

### `num_attention_heads`

Occurrences: 11

Context: ...6         self.num_hidden_layers = 1         self.num_attention_heads = 2         self.num_key_value_heads = 2         ...

[View in documentation](test_modeling_blt.py_docs.md)

### `num_beams`

Occurrences: 1

Context: ...    def test_generate_from_inputs_embeds(self, _, num_beams):         pass      @pytest.mark.generate     @un...

[View in documentation](test_modeling_blt.py_docs.md)

### `num_hidden_layers`

Occurrences: 13

Context: ...onfigs         self.hidden_size = 16         self.num_hidden_layers = 1         self.num_attention_heads = 2         ...

[View in documentation](test_modeling_blt.py_docs.md)

### `num_key_value_heads`

Occurrences: 9

Context: ...        self.num_attention_heads = 2         self.num_key_value_heads = 2         self.intermediate_size = 32         s...

[View in documentation](test_modeling_blt.py_docs.md)

### `output_attentions`

Occurrences: 2

Context: ...padding_side,         use_attention_mask,         output_attentions,         enable_kernels,     ):         "We need ...

[View in documentation](test_modeling_blt.py_docs.md)

### `output_text`

Occurrences: 8

Context: ..._sample=False, use_cache=False         )          output_text = tokenizer.decode(generated_ids[0], skip_special...

[View in documentation](test_modeling_blt.py_docs.md)

### `padding_side`

Occurrences: 2

Context: ... self,         name,         torch_dtype,         padding_side,         use_attention_mask,         output_atten...

[View in documentation](test_modeling_blt.py_docs.md)

### `parameterized`

Occurrences: 4

Context: ...lt model."""  import unittest  import pytest from parameterized import parameterized  from transformers import Au...

[View in documentation](test_modeling_blt.py_docs.md)

### `patch_in_forward`

Occurrences: 1

Context: ...eddings=self.max_position_embeddings,             patch_in_forward=False,  # Disable patching for tests             ...

[View in documentation](test_modeling_blt.py_docs.md)

### `patch_size`

Occurrences: 1

Context: ...=False,  # Disable patching for tests             patch_size=4,             patching_mode="entropy",          ...

[View in documentation](test_modeling_blt.py_docs.md)

### `patcher_config`

Occurrences: 3

Context: ... # Common parameters for all configs         self.patcher_config = {             "hidden_size": self.hidden_size, ...

[View in documentation](test_modeling_blt.py_docs.md)

### `patching_batch_size`

Occurrences: 1

Context: ...patching_threshold=1.335442066192627,             patching_batch_size=1,             max_patch_length=None,            ...

[View in documentation](test_modeling_blt.py_docs.md)

### `patching_mode`

Occurrences: 1

Context: ...g for tests             patch_size=4,             patching_mode="entropy",             patching_threshold=1.33544...

[View in documentation](test_modeling_blt.py_docs.md)

### `patching_threshold`

Occurrences: 1

Context: ...             patching_mode="entropy",             patching_threshold=1.335442066192627,             patching_batch_siz...

[View in documentation](test_modeling_blt.py_docs.md)

### `pytest`

Occurrences: 3

Context: ...he PyTorch Blt model."""  import unittest  import pytest from parameterized import parameterized  from tra...

[View in documentation](test_modeling_blt.py_docs.md)

### `require_read_token`

Occurrences: 7

Context: ...nsformers.testing_utils import (     cleanup,     require_read_token,     require_torch,     require_torch_accelerator...

[View in documentation](test_modeling_blt.py_docs.md)

### `require_torch`

Occurrences: 2

Context: ...import (     cleanup,     require_read_token,     require_torch,     require_torch_accelerator,     require_torch...

[View in documentation](test_modeling_blt.py_docs.md)

### `require_torch_accelerator`

Occurrences: 2

Context: ...p,     require_read_token,     require_torch,     require_torch_accelerator,     require_torch_bf16,     slow,     torch_devi...

[View in documentation](test_modeling_blt.py_docs.md)

### `return_tensors`

Occurrences: 4

Context: ...p/blt-1b-hf")          inputs = tokenizer(prompt, return_tensors="pt").to(model.device)          generated_ids = m...

[View in documentation](test_modeling_blt.py_docs.md)

### `rms_norm_eps`

Occurrences: 9

Context: ...arameters = {"rope_type": "default"}         self.rms_norm_eps = 1e-5         self.dropout = 0.0         self.en...

[View in documentation](test_modeling_blt.py_docs.md)

### `rope_parameters`

Occurrences: 11

Context: ...2         self.rope_theta = 500000.0         self.rope_parameters = {"rope_type": "default"}         self.rms_norm_...

[View in documentation](test_modeling_blt.py_docs.md)

### `rope_theta`

Occurrences: 9

Context: ...gs = 32         self.vocab_size = 32         self.rope_theta = 500000.0         self.rope_parameters = {"rope_...

[View in documentation](test_modeling_blt.py_docs.md)

### `rope_type`

Occurrences: 1

Context: ...theta = 500000.0         self.rope_parameters = {"rope_type": "default"}         self.rms_norm_eps = 1e-5    ...

[View in documentation](test_modeling_blt.py_docs.md)

### `seq_length`

Occurrences: 3

Context: ...       parent,         ignore_index=-100,         seq_length=7,         is_training=True,     ):         super...

[View in documentation](test_modeling_blt.py_docs.md)

### `setup`

Occurrences: 1

Context: ...ss BltIntegrationTest(unittest.TestCase):     def setup(self):         cleanup(torch_device, gc_collect=T...

[View in documentation](test_modeling_blt.py_docs.md)

### `skip_special_tokens`

Occurrences: 4

Context: ... output_text = tokenizer.decode(generated_ids[0], skip_special_tokens=True)         self.assertEqual(output_text, EXPEC...

[View in documentation](test_modeling_blt.py_docs.md)

### `tearDown`

Occurrences: 1

Context: ...  cleanup(torch_device, gc_collect=True)      def tearDown(self):         # TODO (joao): automatic compilati...

[View in documentation](test_modeling_blt.py_docs.md)

### `test_cpu_offload`

Occurrences: 1

Context: ...er      # Need to use `0.8` instead of `0.9` for `test_cpu_offload`     # This is because we are hitting edge cases ...

[View in documentation](test_modeling_blt.py_docs.md)

### `test_eager_matches_sdpa_inference`

Occurrences: 1

Context: ..._MATCHES_SDPA_INFERENCE_PARAMETERIZATION)     def test_eager_matches_sdpa_inference(         self,         name,         torch_dtype,...

[View in documentation](test_modeling_blt.py_docs.md)

### `test_generate_from_inputs_embeds`

Occurrences: 1

Context: ...ncompatible with identical outputs"     )     def test_generate_from_inputs_embeds(self, _, num_beams):         pass      @pytest.ma...

[View in documentation](test_modeling_blt.py_docs.md)

### `test_inputs_embeds_matches_input_ids`

Occurrences: 1

Context: ...ncompatible with identical outputs"     )     def test_inputs_embeds_matches_input_ids(self):         pass      @parameterized.expand(TE...

[View in documentation](test_modeling_blt.py_docs.md)

### `test_model`

Occurrences: 1

Context: ...=True)      @slow     @require_read_token     def test_model(self):         NUM_TOKENS_TO_GENERATE = 200      ...

[View in documentation](test_modeling_blt.py_docs.md)

### `test_model_bf16`

Occurrences: 1

Context: ...equire_read_token     @require_torch_bf16     def test_model_bf16(self):         """Test Blt model with bfloat16 pr...

[View in documentation](test_modeling_blt.py_docs.md)

### `test_model_bf16_static_cache`

Occurrences: 1

Context: ...equire_read_token     @require_torch_bf16     def test_model_bf16_static_cache(self):         """Test Blt model with bfloat16 pr...

[View in documentation](test_modeling_blt.py_docs.md)

### `test_model_eager`

Occurrences: 1

Context: ...=1e-3)      @slow     @require_read_token     def test_model_eager(self):         """Test Blt model with bfloat16 pr...

[View in documentation](test_modeling_blt.py_docs.md)

### `test_model_logits`

Occurrences: 1

Context: ..._TEXT)      @slow     @require_read_token     def test_model_logits(self):         EXPECTED_OUTPUT = torch.tensor(   ...

[View in documentation](test_modeling_blt.py_docs.md)

### `test_model_logits_bf16`

Occurrences: 1

Context: ...equire_read_token     @require_torch_bf16     def test_model_logits_bf16(self):         """Test Blt model logits with bflo...

[View in documentation](test_modeling_blt.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ...rt CausalLMModelTest, CausalLMModelTester from ...test_modeling_common import (     TEST_EAGER_MATCHES_SDPA_INFERENCE_PA...

[View in documentation](test_modeling_blt.py_docs.md)

### `test_torch_compile_for_training`

Occurrences: 1

Context: ..._split_percents = [0.5, 0.7, 0.8]      # used in `test_torch_compile_for_training`     _torch_compile_train_cls = BltForCausalLM if...

[View in documentation](test_modeling_blt.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...toTokenizer, is_torch_available from transformers.testing_utils import (     cleanup,     require_read_token,    ...

[View in documentation](test_modeling_blt.py_docs.md)

### `tie_word_embeddings`

Occurrences: 1

Context: ...rope_parameters=self.rope_parameters,             tie_word_embeddings=False,         )          config.num_attention_he...

[View in documentation](test_modeling_blt.py_docs.md)

### `torch`

Occurrences: 24

Context: ...nference, )   if is_torch_available():     import torch      from transformers import BltConfig, BltForCa...

[View in documentation](test_modeling_blt.py_docs.md)

### `torch_device`

Occurrences: 7

Context: ...ccelerator,     require_torch_bf16,     slow,     torch_device, )  from ...causal_lm_tester import CausalLMModel...

[View in documentation](test_modeling_blt.py_docs.md)

### `torch_dtype`

Occurrences: 5

Context: ...pa_inference(         self,         name,         torch_dtype,         padding_side,         use_attention_mask...

[View in documentation](test_modeling_blt.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...est from parameterized import parameterized  from transformers import AutoTokenizer, is_torch_available from tra...

[View in documentation](test_modeling_blt.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...ers import AutoTokenizer, is_torch_available from transformers.testing_utils import (     cleanup,     require_read_token,    ...

[View in documentation](test_modeling_blt.py_docs.md)

### `unittest`

Occurrences: 5

Context: ...sting suite for the PyTorch Blt model."""  import unittest  import pytest from parameterized import paramete...

[View in documentation](test_modeling_blt.py_docs.md)

### `use_attention_mask`

Occurrences: 2

Context: ...       torch_dtype,         padding_side,         use_attention_mask,         output_attentions,         enable_kernel...

[View in documentation](test_modeling_blt.py_docs.md)

### `use_cache`

Occurrences: 4

Context: ...w_tokens=NUM_TOKENS_TO_GENERATE, do_sample=False, use_cache=False         )          output_text = tokenizer....

[View in documentation](test_modeling_blt.py_docs.md)

### `vocab_size`

Occurrences: 5

Context: ...   self.max_position_embeddings = 32         self.vocab_size = 32         self.rope_theta = 500000.0         s...

[View in documentation](test_modeling_blt.py_docs.md)

