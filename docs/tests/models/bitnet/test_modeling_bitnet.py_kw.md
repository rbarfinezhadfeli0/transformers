# Keywords: test_modeling_bitnet.py

**File**: `tests/models/bitnet/test_modeling_bitnet.py`
**Keywords extracted**: 89

---

## Keyword Index

### `AutoTokenizer`

Occurrences: 2

Context: ...port gc import unittest  from transformers import AutoTokenizer, BitNetConfig, is_torch_available from transforme...

[View in documentation](test_modeling_bitnet.py_docs.md)

### `BitNet`

Occurrences: 2

Context: ...# Copyright 2025 The BitNet team and The HuggingFace Inc. team. All rights re...

[View in documentation](test_modeling_bitnet.py_docs.md)

### `BitNetConfig`

Occurrences: 3

Context: ...unittest  from transformers import AutoTokenizer, BitNetConfig, is_torch_available from transformers.testing_uti...

[View in documentation](test_modeling_bitnet.py_docs.md)

### `BitNetIntegrationTest`

Occurrences: 1

Context: ..._model(*config_and_inputs)   @require_torch class BitNetIntegrationTest(unittest.TestCase):     @slow     def test_model_...

[View in documentation](test_modeling_bitnet.py_docs.md)

### `BitNetModel`

Occurrences: 4

Context: ...rmers import (         BitNetForCausalLM,         BitNetModel,     )   class BitNetModelTester:     def __init_...

[View in documentation](test_modeling_bitnet.py_docs.md)

### `BitNetModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class BitNetModelTest(ModelTesterMixin, GenerationTesterMixin, Pipeline...

[View in documentation](test_modeling_bitnet.py_docs.md)

### `BitNetModelTester`

Occurrences: 2

Context: ...etForCausalLM,         BitNetModel,     )   class BitNetModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_bitnet.py_docs.md)

### `ConfigTester`

Occurrences: 2

Context: ...terMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_bitnet.py_docs.md)

### `GenerationTesterMixin`

Occurrences: 2

Context: ...h_device, )  from ...generation.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTe...

[View in documentation](test_modeling_bitnet.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2025 The BitNet team and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_bitnet.py_docs.md)

### `ModelTesterMixin`

Occurrences: 2

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, ids_tensor from ...test_pipeline_mixin import Pi...

[View in documentation](test_modeling_bitnet.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ...in, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_available():     import torch      ...

[View in documentation](test_modeling_bitnet.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch BitNet model."""  import gc import unittest  from...

[View in documentation](test_modeling_bitnet.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...erationTesterMixin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (         (            ...

[View in documentation](test_modeling_bitnet.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...etModel,     )   class BitNetModelTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_bitnet.py_docs.md)

### `add_generation_prompt`

Occurrences: 1

Context: ...er", "content": "What is your favourite food?"}], add_generation_prompt=True, tokenize=False         )         model = Bi...

[View in documentation](test_modeling_bitnet.py_docs.md)

### `all_model_classes`

Occurrences: 1

Context: ...xin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (         (             BitNetModel,           ...

[View in documentation](test_modeling_bitnet.py_docs.md)

### `apply_chat_template`

Occurrences: 1

Context: ...t/bitnet-b1.58-2B-4T")         prompt = tokenizer.apply_chat_template(             [{"role": "user", "content": "What i...

[View in documentation](test_modeling_bitnet.py_docs.md)

### `assert_close`

Occurrences: 2

Context: ...  ]             ]         )         torch.testing.assert_close(out.mean(-1), EXPECTED_MEAN, rtol=1e-2, atol=1e-2...

[View in documentation](test_modeling_bitnet.py_docs.md)

### `attention_mask`

Occurrences: 2

Context: ...   model.eval()         result = model(input_ids, attention_mask=input_mask)         result = model(input_ids)    ...

[View in documentation](test_modeling_bitnet.py_docs.md)

### `backend_empty_cache`

Occurrences: 3

Context: ...able from transformers.testing_utils import (     backend_empty_cache,     require_torch,     slow,     torch_device, )...

[View in documentation](test_modeling_bitnet.py_docs.md)

### `batch_size`

Occurrences: 5

Context: ...f __init__(         self,         parent,         batch_size=13,         seq_length=7,         is_training=Tru...

[View in documentation](test_modeling_bitnet.py_docs.md)

### `bos_token_id`

Occurrences: 5

Context: ...lizer_range=0.02,         pad_token_id=0,         bos_token_id=1,         scope=None,     ):         self.parent...

[View in documentation](test_modeling_bitnet.py_docs.md)

### `config_and_inputs`

Occurrences: 4

Context: ...epare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_config_and_inputs()         (     ...

[View in documentation](test_modeling_bitnet.py_docs.md)

### `config_class`

Occurrences: 2

Context: ...   self,         pipeline_test_case_name,         config_class,         model_architecture,         tokenizer_na...

[View in documentation](test_modeling_bitnet.py_docs.md)

### `config_tester`

Occurrences: 2

Context: ...del_tester = BitNetModelTester(self)         self.config_tester = ConfigTester(self, config_class=BitNetConfig, h...

[View in documentation](test_modeling_bitnet.py_docs.md)

### `create_and_check_model`

Occurrences: 2

Context: ...os_token_id=self.bos_token_id,         )      def create_and_check_model(self, config, input_ids, input_mask):         mod...

[View in documentation](test_modeling_bitnet.py_docs.md)

### `device_map`

Occurrences: 1

Context: ...ined(             "microsoft/bitnet-b1.58-2B-4T", device_map="auto", dtype=torch.bfloat16         )         in...

[View in documentation](test_modeling_bitnet.py_docs.md)

### `do_sample`

Occurrences: 1

Context: ...ds = model.generate(input_ids, max_new_tokens=20, do_sample=False)         text = tokenizer.decode(generated_...

[View in documentation](test_modeling_bitnet.py_docs.md)

### `embed_tokens`

Occurrences: 2

Context: ...ut_ids = torch.tensor([input_ids]).to(model.model.embed_tokens.weight.device)         with torch.no_grad():     ...

[View in documentation](test_modeling_bitnet.py_docs.md)

### `feature_extractor_name`

Occurrences: 1

Context: ...nizer_name,         image_processor_name,         feature_extractor_name,         processor_name,     ):         return Tr...

[View in documentation](test_modeling_bitnet.py_docs.md)

### `from_pretrained`

Occurrences: 3

Context: ...72803, 25, 220]         model = BitNetForCausalLM.from_pretrained("microsoft/bitnet-b1.58-2B-4T")         input_ids...

[View in documentation](test_modeling_bitnet.py_docs.md)

### `generated_ids`

Occurrences: 2

Context: ...ice)          # greedy generation outputs         generated_ids = model.generate(input_ids, max_new_tokens=20, do...

[View in documentation](test_modeling_bitnet.py_docs.md)

### `get_config`

Occurrences: 2

Context: ...put_ids).to(torch_device))          config = self.get_config()          return config, input_ids, input_mask  ...

[View in documentation](test_modeling_bitnet.py_docs.md)

### `hidden_act`

Occurrences: 5

Context: ...ue_heads=2,         intermediate_size=37,         hidden_act="gelu",         max_position_embeddings=512,     ...

[View in documentation](test_modeling_bitnet.py_docs.md)

### `hidden_size`

Occurrences: 7

Context: ...e_input_mask=True,         vocab_size=99,         hidden_size=64,         num_hidden_layers=2,         num_atte...

[View in documentation](test_modeling_bitnet.py_docs.md)

### `ids_tensor`

Occurrences: 2

Context: ... ...test_modeling_common import ModelTesterMixin, ids_tensor from ...test_pipeline_mixin import PipelineTester...

[View in documentation](test_modeling_bitnet.py_docs.md)

### `image_processor_name`

Occurrences: 1

Context: ...del_architecture,         tokenizer_name,         image_processor_name,         feature_extractor_name,         processo...

[View in documentation](test_modeling_bitnet.py_docs.md)

### `initializer_range`

Occurrences: 5

Context: ...lu",         max_position_embeddings=512,         initializer_range=0.02,         pad_token_id=0,         bos_token_i...

[View in documentation](test_modeling_bitnet.py_docs.md)

### `input_ids`

Occurrences: 15

Context: ...     def prepare_config_and_inputs(self):         input_ids = ids_tensor([self.batch_size, self.seq_length], ...

[View in documentation](test_modeling_bitnet.py_docs.md)

### `input_mask`

Occurrences: 7

Context: ...size, self.seq_length], self.vocab_size)          input_mask = None         if self.use_input_mask:           ...

[View in documentation](test_modeling_bitnet.py_docs.md)

### `inputs_dict`

Occurrences: 2

Context: ...input_mask,         ) = config_and_inputs         inputs_dict = {"input_ids": input_ids, "attention_mask": inpu...

[View in documentation](test_modeling_bitnet.py_docs.md)

### `intermediate_size`

Occurrences: 5

Context: ...n_heads=4,         num_key_value_heads=2,         intermediate_size=37,         hidden_act="gelu",         max_positi...

[View in documentation](test_modeling_bitnet.py_docs.md)

### `is_pipeline_test_to_skip`

Occurrences: 1

Context: ...-79c2-410d-8f51-e3495156cf9c/jobs/1012146     def is_pipeline_test_to_skip(         self,         pipeline_test_case_name,  ...

[View in documentation](test_modeling_bitnet.py_docs.md)

### `is_torch_available`

Occurrences: 4

Context: ... transformers import AutoTokenizer, BitNetConfig, is_torch_available from transformers.testing_utils import (     back...

[View in documentation](test_modeling_bitnet.py_docs.md)

### `is_training`

Occurrences: 3

Context: ...     batch_size=13,         seq_length=7,         is_training=True,         use_input_mask=True,         vocab_...

[View in documentation](test_modeling_bitnet.py_docs.md)

### `last_hidden_state`

Occurrences: 1

Context: ...input_ids)         self.parent.assertEqual(result.last_hidden_state.shape, (self.batch_size, self.seq_length, self.hi...

[View in documentation](test_modeling_bitnet.py_docs.md)

### `max_new_tokens`

Occurrences: 1

Context: ...        generated_ids = model.generate(input_ids, max_new_tokens=20, do_sample=False)         text = tokenizer.dec...

[View in documentation](test_modeling_bitnet.py_docs.md)

### `max_position_embeddings`

Occurrences: 5

Context: ...diate_size=37,         hidden_act="gelu",         max_position_embeddings=512,         initializer_range=0.02,         pad_...

[View in documentation](test_modeling_bitnet.py_docs.md)

### `model_architecture`

Occurrences: 1

Context: ...ine_test_case_name,         config_class,         model_architecture,         tokenizer_name,         image_processor_...

[View in documentation](test_modeling_bitnet.py_docs.md)

### `model_tester`

Occurrences: 3

Context: ...   return True      def setUp(self):         self.model_tester = BitNetModelTester(self)         self.config_tes...

[View in documentation](test_modeling_bitnet.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...el.embed_tokens.weight.device)         with torch.no_grad():             out = model(input_ids).logits.floa...

[View in documentation](test_modeling_bitnet.py_docs.md)

### `num_attention_heads`

Occurrences: 5

Context: ...den_size=64,         num_hidden_layers=2,         num_attention_heads=4,         num_key_value_heads=2,         interme...

[View in documentation](test_modeling_bitnet.py_docs.md)

### `num_hidden_layers`

Occurrences: 5

Context: ...   vocab_size=99,         hidden_size=64,         num_hidden_layers=2,         num_attention_heads=4,         num_key...

[View in documentation](test_modeling_bitnet.py_docs.md)

### `num_key_value_heads`

Occurrences: 5

Context: ..._layers=2,         num_attention_heads=4,         num_key_value_heads=2,         intermediate_size=37,         hidden_a...

[View in documentation](test_modeling_bitnet.py_docs.md)

### `ones_like`

Occurrences: 1

Context: ...t_mask:             input_mask = torch.tril(torch.ones_like(input_ids).to(torch_device))          config = se...

[View in documentation](test_modeling_bitnet.py_docs.md)

### `pad_token_id`

Occurrences: 5

Context: ...ings=512,         initializer_range=0.02,         pad_token_id=0,         bos_token_id=1,         scope=None,   ...

[View in documentation](test_modeling_bitnet.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...if is_torch_available()         else ()     )     pipeline_model_mapping = (         {             "feature-extraction": B...

[View in documentation](test_modeling_bitnet.py_docs.md)

### `pipeline_test_case_name`

Occurrences: 1

Context: ...f is_pipeline_test_to_skip(         self,         pipeline_test_case_name,         config_class,         model_architecture...

[View in documentation](test_modeling_bitnet.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 3

Context: ... bos_token_id         self.scope = scope      def prepare_config_and_inputs(self):         input_ids = ids_tensor([self.batch...

[View in documentation](test_modeling_bitnet.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 1

Context: ...ize, self.seq_length, self.hidden_size))      def prepare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_c...

[View in documentation](test_modeling_bitnet.py_docs.md)

### `processor_name`

Occurrences: 1

Context: ...sor_name,         feature_extractor_name,         processor_name,     ):         return True      def setUp(self):...

[View in documentation](test_modeling_bitnet.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ...sting_utils import (     backend_empty_cache,     require_torch,     slow,     torch_device, )  from ...generatio...

[View in documentation](test_modeling_bitnet.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...   )         input_ids = tokenizer.encode(prompt, return_tensors="pt").to(model.model.embed_tokens.weight.device) ...

[View in documentation](test_modeling_bitnet.py_docs.md)

### `run_common_tests`

Occurrences: 1

Context: ...def test_config(self):         self.config_tester.run_common_tests()      def test_model(self):         config_and_i...

[View in documentation](test_modeling_bitnet.py_docs.md)

### `seq_length`

Occurrences: 5

Context: ...f,         parent,         batch_size=13,         seq_length=7,         is_training=True,         use_input_ma...

[View in documentation](test_modeling_bitnet.py_docs.md)

### `setUp`

Occurrences: 1

Context: ...ocessor_name,     ):         return True      def setUp(self):         self.model_tester = BitNetModelTes...

[View in documentation](test_modeling_bitnet.py_docs.md)

### `skip_special_tokens`

Occurrences: 1

Context: ...        text = tokenizer.decode(generated_ids[0], skip_special_tokens=True)         self.assertEqual(EXPECTED_TEXT_COMP...

[View in documentation](test_modeling_bitnet.py_docs.md)

### `test_config`

Occurrences: 1

Context: ...nfig_class=BitNetConfig, hidden_size=37)      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_bitnet.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...n.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_bitnet.py_docs.md)

### `test_model`

Occurrences: 1

Context: ...   self.config_tester.run_common_tests()      def test_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_bitnet.py_docs.md)

### `test_model_generation`

Occurrences: 1

Context: ...h_device)         gc.collect()      @slow     def test_model_generation(self):         EXPECTED_TEXT_COMPLETION = """User...

[View in documentation](test_modeling_bitnet.py_docs.md)

### `test_model_logits`

Occurrences: 1

Context: ...grationTest(unittest.TestCase):     @slow     def test_model_logits(self):         input_ids = [128000, 128000, 1502,...

[View in documentation](test_modeling_bitnet.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, ids_tensor from ...test_...

[View in documentation](test_modeling_bitnet.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ...ommon import ModelTesterMixin, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_availabl...

[View in documentation](test_modeling_bitnet.py_docs.md)

### `test_utils`

Occurrences: 1

Context: ...    slow,     torch_device, )  from ...generation.test_utils import GenerationTesterMixin from ...test_configu...

[View in documentation](test_modeling_bitnet.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...itNetConfig, is_torch_available from transformers.testing_utils import (     backend_empty_cache,     require_tor...

[View in documentation](test_modeling_bitnet.py_docs.md)

### `tokenizer_name`

Occurrences: 1

Context: ...config_class,         model_architecture,         tokenizer_name,         image_processor_name,         feature_ex...

[View in documentation](test_modeling_bitnet.py_docs.md)

### `torch`

Occurrences: 10

Context: ...TesterMixin   if is_torch_available():     import torch      from transformers import (         BitNetFor...

[View in documentation](test_modeling_bitnet.py_docs.md)

### `torch_device`

Occurrences: 5

Context: ...end_empty_cache,     require_torch,     slow,     torch_device, )  from ...generation.test_utils import Generati...

[View in documentation](test_modeling_bitnet.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...BitNet model."""  import gc import unittest  from transformers import AutoTokenizer, BitNetConfig, is_torch_avai...

[View in documentation](test_modeling_bitnet.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...oTokenizer, BitNetConfig, is_torch_available from transformers.testing_utils import (     backend_empty_cache,     require_tor...

[View in documentation](test_modeling_bitnet.py_docs.md)

### `unittest`

Occurrences: 3

Context: ...or the PyTorch BitNet model."""  import gc import unittest  from transformers import AutoTokenizer, BitNetCo...

[View in documentation](test_modeling_bitnet.py_docs.md)

### `use_input_mask`

Occurrences: 4

Context: ...  seq_length=7,         is_training=True,         use_input_mask=True,         vocab_size=99,         hidden_size=...

[View in documentation](test_modeling_bitnet.py_docs.md)

### `vocab_size`

Occurrences: 6

Context: ...aining=True,         use_input_mask=True,         vocab_size=99,         hidden_size=64,         num_hidden_la...

[View in documentation](test_modeling_bitnet.py_docs.md)

