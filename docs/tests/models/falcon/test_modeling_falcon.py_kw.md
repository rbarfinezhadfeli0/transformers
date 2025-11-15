# Keywords: test_modeling_falcon.py

**File**: `tests/models/falcon/test_modeling_falcon.py`
**Keywords extracted**: 77

---

## Keyword Index

### `AutoTokenizer`

Occurrences: 6

Context: ...ansformers import (     AutoModelForCausalLM,     AutoTokenizer,     BitsAndBytesConfig,     FalconConfig,     is...

[View in documentation](test_modeling_falcon.py_docs.md)

### `BitsAndBytesConfig`

Occurrences: 3

Context: ...     AutoModelForCausalLM,     AutoTokenizer,     BitsAndBytesConfig,     FalconConfig,     is_torch_available, ) from...

[View in documentation](test_modeling_falcon.py_docs.md)

### `CausalLMModelTest`

Occurrences: 2

Context: ... torch_device, )  from ...causal_lm_tester import CausalLMModelTest, CausalLMModelTester   if is_torch_available():  ...

[View in documentation](test_modeling_falcon.py_docs.md)

### `FalconConfig`

Occurrences: 2

Context: ...M,     AutoTokenizer,     BitsAndBytesConfig,     FalconConfig,     is_torch_available, ) from transformers.test...

[View in documentation](test_modeling_falcon.py_docs.md)

### `FalconLanguageGenerationTest`

Occurrences: 1

Context: ...    ):         return True   @require_torch class FalconLanguageGenerationTest(unittest.TestCase):     @slow     def test_lm_gen...

[View in documentation](test_modeling_falcon.py_docs.md)

### `FalconModel`

Occurrences: 2

Context: ...rmers import (         FalconForCausalLM,         FalconModel,     )   class FalconModelTester(CausalLMModelTes...

[View in documentation](test_modeling_falcon.py_docs.md)

### `FalconModelTest`

Occurrences: 1

Context: ...= new_decoder_architecture   @require_torch class FalconModelTest(CausalLMModelTest, unittest.TestCase):     model_...

[View in documentation](test_modeling_falcon.py_docs.md)

### `FalconModelTester`

Occurrences: 2

Context: ...onForCausalLM,         FalconModel,     )   class FalconModelTester(CausalLMModelTester):     if is_torch_available()...

[View in documentation](test_modeling_falcon.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2023 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_falcon.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch Falcon model."""  import unittest  from transform...

[View in documentation](test_modeling_falcon.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...class FalconModelTest(CausalLMModelTest, unittest.TestCase):     model_tester_class = FalconModelTester     ...

[View in documentation](test_modeling_falcon.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...:         base_model_class = FalconModel      def __init__(self, parent, new_decoder_architecture=True):    ...

[View in documentation](test_modeling_falcon.py_docs.md)

### `assert_close`

Occurrences: 1

Context: ...dpa = falcon(input_ids)[0]          torch.testing.assert_close(falcon_output_eager, falcon_output_sdpa, rtol=1e-...

[View in documentation](test_modeling_falcon.py_docs.md)

### `base_model_class`

Occurrences: 1

Context: ...odelTester):     if is_torch_available():         base_model_class = FalconModel      def __init__(self, parent, new...

[View in documentation](test_modeling_falcon.py_docs.md)

### `batch_decode`

Occurrences: 4

Context: ...max_new_tokens=19)         output_str = tokenizer.batch_decode(output_ids)[0]          self.assertEqual(output_s...

[View in documentation](test_modeling_falcon.py_docs.md)

### `causal_lm_tester`

Occurrences: 1

Context: ...ire_torch,     slow,     torch_device, )  from ...causal_lm_tester import CausalLMModelTest, CausalLMModelTester   i...

[View in documentation](test_modeling_falcon.py_docs.md)

### `config_class`

Occurrences: 1

Context: ...   self,         pipeline_test_case_name,         config_class,         model_architecture,         tokenizer_na...

[View in documentation](test_modeling_falcon.py_docs.md)

### `device_map`

Occurrences: 2

Context: ...ned(             "tiiuae/falcon-11B",             device_map={"": torch_device},             quantization_conf...

[View in documentation](test_modeling_falcon.py_docs.md)

### `do_sample`

Occurrences: 6

Context: ... )          output_ids = model.generate(**inputs, do_sample=False, max_new_tokens=19)         output_str = to...

[View in documentation](test_modeling_falcon.py_docs.md)

### `dummy_text`

Occurrences: 2

Context: ...added_gen_out, skip_special_tokens=True)          dummy_text = "This is a longer text " * 2  # forces left-pad...

[View in documentation](test_modeling_falcon.py_docs.md)

### `eos_token`

Occurrences: 1

Context: ...e="left")         tokenizer.pad_token = tokenizer.eos_token         model = AutoModelForCausalLM.from_pretrai...

[View in documentation](test_modeling_falcon.py_docs.md)

### `expected_output`

Occurrences: 3

Context: ...added_gen_out, skip_special_tokens=True)          expected_output = "A sequence: 1, 2, 3, 4, 5, 6, 7, 8, "         ...

[View in documentation](test_modeling_falcon.py_docs.md)

### `falcon_output_eager`

Occurrences: 2

Context: ...entions=True dispatches to eager path             falcon_output_eager = falcon(input_ids, output_attentions=True)[0]   ...

[View in documentation](test_modeling_falcon.py_docs.md)

### `falcon_output_sdpa`

Occurrences: 2

Context: ...input_ids, output_attentions=True)[0]             falcon_output_sdpa = falcon(input_ids)[0]          torch.testing.ass...

[View in documentation](test_modeling_falcon.py_docs.md)

### `feature_extractor_name`

Occurrences: 1

Context: ...nizer_name,         image_processor_name,         feature_extractor_name,         processor_name,     ):         return Tr...

[View in documentation](test_modeling_falcon.py_docs.md)

### `from_pretrained`

Occurrences: 10

Context: ...e_falcon(self):         tokenizer = AutoTokenizer.from_pretrained("Rocketknight1/falcon-rw-1b")         model = Fal...

[View in documentation](test_modeling_falcon.py_docs.md)

### `hidden_size`

Occurrences: 1

Context: ...nConfig(             vocab_size=1000,             hidden_size=64,             num_hidden_layers=2,             ...

[View in documentation](test_modeling_falcon.py_docs.md)

### `image_processor_name`

Occurrences: 1

Context: ...del_architecture,         tokenizer_name,         image_processor_name,         feature_extractor_name,         processo...

[View in documentation](test_modeling_falcon.py_docs.md)

### `input_ids`

Occurrences: 5

Context: ..., 7, 8, "         self.assertLess(unpadded_inputs.input_ids.shape[-1], padded_inputs.input_ids.shape[-1])  # ...

[View in documentation](test_modeling_falcon.py_docs.md)

### `is_pipeline_test_to_skip`

Occurrences: 1

Context: ...-79c2-410d-8f51-e3495156cf9c/jobs/1012146     def is_pipeline_test_to_skip(         self,         pipeline_test_case_name,  ...

[View in documentation](test_modeling_falcon.py_docs.md)

### `is_torch_available`

Occurrences: 3

Context: ...er,     BitsAndBytesConfig,     FalconConfig,     is_torch_available, ) from transformers.testing_utils import (     r...

[View in documentation](test_modeling_falcon.py_docs.md)

### `max_new_tokens`

Occurrences: 9

Context: ...t_ids = model.generate(**inputs, do_sample=False, max_new_tokens=19)         output_str = tokenizer.batch_decode(o...

[View in documentation](test_modeling_falcon.py_docs.md)

### `model_architecture`

Occurrences: 1

Context: ...ine_test_case_name,         config_class,         model_architecture,         tokenizer_name,         image_processor_...

[View in documentation](test_modeling_falcon.py_docs.md)

### `model_tester_class`

Occurrences: 1

Context: ...elTest(CausalLMModelTest, unittest.TestCase):     model_tester_class = FalconModelTester      # TODO (ydshieh): Check ...

[View in documentation](test_modeling_falcon.py_docs.md)

### `new_decoder_architecture`

Occurrences: 4

Context: ...ass = FalconModel      def __init__(self, parent, new_decoder_architecture=True):         super().__init__(parent)         s...

[View in documentation](test_modeling_falcon.py_docs.md)

### `no_grad`

Occurrences: 2

Context: ... much smaller and fewer layers         with torch.no_grad():             for repo in [                 "Roc...

[View in documentation](test_modeling_falcon.py_docs.md)

### `num_attention_heads`

Occurrences: 1

Context: ...=64,             num_hidden_layers=2,             num_attention_heads=4,             new_decoder_architecture=True,    ...

[View in documentation](test_modeling_falcon.py_docs.md)

### `num_beams`

Occurrences: 1

Context: ...ew_tokens=4)             model.generate(**inputs, num_beams=2, max_new_tokens=4)      @slow     def test_lm_g...

[View in documentation](test_modeling_falcon.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...ize=1000,             hidden_size=64,             num_hidden_layers=2,             num_attention_heads=4,            ...

[View in documentation](test_modeling_falcon.py_docs.md)

### `output_attentions`

Occurrences: 2

Context: ...al()          with torch.no_grad():             # output_attentions=True dispatches to eager path             falcon_...

[View in documentation](test_modeling_falcon.py_docs.md)

### `output_ids`

Occurrences: 4

Context: ...y every year for my birthday."         )          output_ids = model.generate(**inputs, do_sample=False, max_n...

[View in documentation](test_modeling_falcon.py_docs.md)

### `output_str`

Occurrences: 4

Context: ...puts, do_sample=False, max_new_tokens=19)         output_str = tokenizer.batch_decode(output_ids)[0]          ...

[View in documentation](test_modeling_falcon.py_docs.md)

### `outputs_cache`

Occurrences: 2

Context: ...x_new_tokens=20, use_cache=False)                 outputs_cache = model.generate(**inputs, do_sample=False, max_n...

[View in documentation](test_modeling_falcon.py_docs.md)

### `outputs_no_cache`

Occurrences: 2

Context: ...e the same with and without cache                 outputs_no_cache = model.generate(**inputs, do_sample=False, max_n...

[View in documentation](test_modeling_falcon.py_docs.md)

### `pad_token`

Occurrences: 1

Context: ...alcon-7b", padding_side="left")         tokenizer.pad_token = tokenizer.eos_token         model = AutoModelFo...

[View in documentation](test_modeling_falcon.py_docs.md)

### `padded_gen_out`

Occurrences: 2

Context: ...t", padding=True).to(f"{torch_device}:0")         padded_gen_out = model.generate(**padded_inputs, max_new_tokens=...

[View in documentation](test_modeling_falcon.py_docs.md)

### `padded_gen_text`

Occurrences: 2

Context: ...erate(**padded_inputs, max_new_tokens=20)         padded_gen_text = tokenizer.batch_decode(padded_gen_out, skip_spe...

[View in documentation](test_modeling_falcon.py_docs.md)

### `padded_inputs`

Occurrences: 3

Context: ...* 2  # forces left-padding on `test_text`         padded_inputs = tokenizer([test_text, dummy_text], return_tenso...

[View in documentation](test_modeling_falcon.py_docs.md)

### `padding_side`

Occurrences: 2

Context: ...utoTokenizer.from_pretrained("tiiuae/falcon-11B", padding_side="left")         model = FalconForCausalLM.from_pr...

[View in documentation](test_modeling_falcon.py_docs.md)

### `pipeline_test_case_name`

Occurrences: 1

Context: ...f is_pipeline_test_to_skip(         self,         pipeline_test_case_name,         config_class,         model_architecture...

[View in documentation](test_modeling_falcon.py_docs.md)

### `processor_name`

Occurrences: 1

Context: ...sor_name,         feature_extractor_name,         processor_name,     ):         return True   @require_torch clas...

[View in documentation](test_modeling_falcon.py_docs.md)

### `quantization_config`

Occurrences: 2

Context: ...       device_map={"": torch_device},             quantization_config=BitsAndBytesConfig(load_in_8bit=True),         ) ...

[View in documentation](test_modeling_falcon.py_docs.md)

### `require_bitsandbytes`

Occurrences: 3

Context: ...e, ) from transformers.testing_utils import (     require_bitsandbytes,     require_torch,     slow,     torch_device, )...

[View in documentation](test_modeling_falcon.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ...ting_utils import (     require_bitsandbytes,     require_torch,     slow,     torch_device, )  from ...causal_lm...

[View in documentation](test_modeling_falcon.py_docs.md)

### `return_tensors`

Occurrences: 6

Context: ...        inputs = tokenizer("My favorite food is", return_tensors="pt").to(torch_device)          EXPECTED_OUTPUT =...

[View in documentation](test_modeling_falcon.py_docs.md)

### `return_token_type_ids`

Occurrences: 1

Context: ...diverged in a yellow wood,", return_tensors="pt", return_token_type_ids=False         ).to(torch_device)          EXPECTE...

[View in documentation](test_modeling_falcon.py_docs.md)

### `skip_special_tokens`

Occurrences: 2

Context: ...n_text = tokenizer.batch_decode(unpadded_gen_out, skip_special_tokens=True)          dummy_text = "This is a longer tex...

[View in documentation](test_modeling_falcon.py_docs.md)

### `test_batched_generation`

Occurrences: 1

Context: ...= 0)      @require_bitsandbytes     @slow     def test_batched_generation(self):         tokenizer = AutoTokenizer.from_pre...

[View in documentation](test_modeling_falcon.py_docs.md)

### `test_falcon_alibi_sdpa_matches_eager`

Occurrences: 1

Context: ..._gen_text[0], expected_output)      @slow     def test_falcon_alibi_sdpa_matches_eager(self):         input_ids = torch.randint(0, 1000,...

[View in documentation](test_modeling_falcon.py_docs.md)

### `test_lm_generate_falcon`

Occurrences: 1

Context: ...erationTest(unittest.TestCase):     @slow     def test_lm_generate_falcon(self):         tokenizer = AutoTokenizer.from_pre...

[View in documentation](test_modeling_falcon.py_docs.md)

### `test_lm_generate_falcon_11b`

Occurrences: 1

Context: ...PUT)      @slow     @require_bitsandbytes     def test_lm_generate_falcon_11b(self):         tokenizer = AutoTokenizer.from_pre...

[View in documentation](test_modeling_falcon.py_docs.md)

### `test_lm_generation_big_models`

Occurrences: 1

Context: ...l(output_str, EXPECTED_OUTPUT)      @slow     def test_lm_generation_big_models(self):         # The big models are way too big f...

[View in documentation](test_modeling_falcon.py_docs.md)

### `test_lm_generation_use_cache`

Occurrences: 1

Context: ...num_beams=2, max_new_tokens=4)      @slow     def test_lm_generation_use_cache(self):         # The big models are way too big f...

[View in documentation](test_modeling_falcon.py_docs.md)

### `test_text`

Occurrences: 4

Context: ...ytesConfig(load_in_4bit=True),         )          test_text = "A sequence: 1, 2"  # should generate the rest ...

[View in documentation](test_modeling_falcon.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...nfig,     is_torch_available, ) from transformers.testing_utils import (     require_bitsandbytes,     require_to...

[View in documentation](test_modeling_falcon.py_docs.md)

### `tokenizer_name`

Occurrences: 1

Context: ...config_class,         model_architecture,         tokenizer_name,         image_processor_name,         feature_ex...

[View in documentation](test_modeling_falcon.py_docs.md)

### `torch`

Occurrences: 5

Context: ...ModelTester   if is_torch_available():     import torch      from transformers import (         FalconFor...

[View in documentation](test_modeling_falcon.py_docs.md)

### `torch_device`

Occurrences: 12

Context: ...re_bitsandbytes,     require_torch,     slow,     torch_device, )  from ...causal_lm_tester import CausalLMModel...

[View in documentation](test_modeling_falcon.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...e PyTorch Falcon model."""  import unittest  from transformers import (     AutoModelForCausalLM,     AutoTokeni...

[View in documentation](test_modeling_falcon.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...     FalconConfig,     is_torch_available, ) from transformers.testing_utils import (     require_bitsandbytes,     require_to...

[View in documentation](test_modeling_falcon.py_docs.md)

### `unittest`

Occurrences: 3

Context: ...ng suite for the PyTorch Falcon model."""  import unittest  from transformers import (     AutoModelForCausa...

[View in documentation](test_modeling_falcon.py_docs.md)

### `unpadded_gen_out`

Occurrences: 2

Context: ...urn_tensors="pt").to(f"{torch_device}:0")         unpadded_gen_out = model.generate(**unpadded_inputs, max_new_token...

[View in documentation](test_modeling_falcon.py_docs.md)

### `unpadded_gen_text`

Occurrences: 2

Context: ...ate(**unpadded_inputs, max_new_tokens=20)         unpadded_gen_text = tokenizer.batch_decode(unpadded_gen_out, skip_s...

[View in documentation](test_modeling_falcon.py_docs.md)

### `unpadded_inputs`

Occurrences: 3

Context: ...should generate the rest of the sequence          unpadded_inputs = tokenizer([test_text], return_tensors="pt").to(...

[View in documentation](test_modeling_falcon.py_docs.md)

### `use_cache`

Occurrences: 2

Context: ...ate(**inputs, do_sample=False, max_new_tokens=20, use_cache=False)                 outputs_cache = model.gene...

[View in documentation](test_modeling_falcon.py_docs.md)

### `vocab_size`

Occurrences: 1

Context: ... 20))          config = FalconConfig(             vocab_size=1000,             hidden_size=64,             num...

[View in documentation](test_modeling_falcon.py_docs.md)

