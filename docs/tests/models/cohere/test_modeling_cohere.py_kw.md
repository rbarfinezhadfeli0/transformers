# Keywords: test_modeling_cohere.py

**File**: `tests/models/cohere/test_modeling_cohere.py`
**Keywords extracted**: 100

---

## Keyword Index

### `AutoTokenizer`

Occurrences: 3

Context: ...):     import torch      from transformers import AutoTokenizer, CohereForCausalLM, CohereModel   # Copied from t...

[View in documentation](test_modeling_cohere.py_docs.md)

### `CohereConfig`

Occurrences: 3

Context: ...el."""  import unittest  from transformers import CohereConfig, is_torch_available from transformers.testing_uti...

[View in documentation](test_modeling_cohere.py_docs.md)

### `CohereIntegrationTest`

Occurrences: 1

Context: ...(*config_and_inputs)   @require_torch @slow class CohereIntegrationTest(unittest.TestCase):     @require_torch_multi_acce...

[View in documentation](test_modeling_cohere.py_docs.md)

### `CohereModel`

Occurrences: 4

Context: ...sformers import AutoTokenizer, CohereForCausalLM, CohereModel   # Copied from transformers.tests.models.llama.L...

[View in documentation](test_modeling_cohere.py_docs.md)

### `CohereModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class CohereModelTest(ModelTesterMixin, GenerationTesterMixin, Pipeline...

[View in documentation](test_modeling_cohere.py_docs.md)

### `CohereModelTester`

Occurrences: 2

Context: ...s.llama.LlamaModelTester with Llama->Cohere class CohereModelTester:     config_class = CohereConfig     if is_torch_...

[View in documentation](test_modeling_cohere.py_docs.md)

### `ConfigTester`

Occurrences: 2

Context: ...terMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_cohere.py_docs.md)

### `GenerationTesterMixin`

Occurrences: 2

Context: ...h_device, )  from ...generation.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTe...

[View in documentation](test_modeling_cohere.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2022 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_cohere.py_docs.md)

### `LlamaModelTester`

Occurrences: 1

Context: ...l   # Copied from transformers.tests.models.llama.LlamaModelTester with Llama->Cohere class CohereModelTester:     c...

[View in documentation](test_modeling_cohere.py_docs.md)

### `ModelTesterMixin`

Occurrences: 2

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, ids_tensor from ...test_pipeline_mixin import Pi...

[View in documentation](test_modeling_cohere.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ...in, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_available():     import torch      ...

[View in documentation](test_modeling_cohere.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch Cohere model."""  import unittest  from transform...

[View in documentation](test_modeling_cohere.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...erationTesterMixin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (CohereModel, CohereFor...

[View in documentation](test_modeling_cohere.py_docs.md)

### `__init__`

Occurrences: 1

Context: ... for_causal_lm_class = CohereForCausalLM      def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_cohere.py_docs.md)

### `all_model_classes`

Occurrences: 1

Context: ...xin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (CohereModel, CohereForCausalLM) if is_torch_av...

[View in documentation](test_modeling_cohere.py_docs.md)

### `assert_close`

Occurrences: 1

Context: ...     logits = output.logits         torch.testing.assert_close(EXPECTED_LOGITS, logits[:, -3:, :3], rtol=1e-3, a...

[View in documentation](test_modeling_cohere.py_docs.md)

### `attention_mask`

Occurrences: 2

Context: ...   model.eval()         result = model(input_ids, attention_mask=input_mask)         result = model(input_ids)    ...

[View in documentation](test_modeling_cohere.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 5

Context: ...="gelu",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,         max_position_embeddings=512,        ...

[View in documentation](test_modeling_cohere.py_docs.md)

### `batch_decode`

Occurrences: 1

Context: ..._sample=False)         self.assertEqual(tokenizer.batch_decode(output, skip_special_tokens=True), EXPECTED_TEXT)...

[View in documentation](test_modeling_cohere.py_docs.md)

### `batch_size`

Occurrences: 9

Context: ...f __init__(         self,         parent,         batch_size=13,         seq_length=7,         is_training=Tru...

[View in documentation](test_modeling_cohere.py_docs.md)

### `causal_mask`

Occurrences: 1

Context: ...his is because we are hitting edge cases with the causal_mask buffer     model_split_percents = [0.5, 0.7, 0.8]...

[View in documentation](test_modeling_cohere.py_docs.md)

### `choice_labels`

Occurrences: 5

Context: ...labels = None         token_labels = None         choice_labels = None         if self.use_labels:             se...

[View in documentation](test_modeling_cohere.py_docs.md)

### `config_and_inputs`

Occurrences: 4

Context: ...epare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_config_and_inputs()         (     ...

[View in documentation](test_modeling_cohere.py_docs.md)

### `config_class`

Occurrences: 3

Context: ...r with Llama->Cohere class CohereModelTester:     config_class = CohereConfig     if is_torch_available():      ...

[View in documentation](test_modeling_cohere.py_docs.md)

### `config_tester`

Occurrences: 2

Context: ...del_tester = CohereModelTester(self)         self.config_tester = ConfigTester(self, config_class=CohereConfig, h...

[View in documentation](test_modeling_cohere.py_docs.md)

### `create_and_check_model`

Occurrences: 2

Context: ...ad_token_id=self.pad_token_id,         )      def create_and_check_model(         self, config, input_ids, token_type_ids,...

[View in documentation](test_modeling_cohere.py_docs.md)

### `device_map`

Occurrences: 1

Context: ...del = CohereForCausalLM.from_pretrained(model_id, device_map="auto")         tokenizer = AutoTokenizer.from_pr...

[View in documentation](test_modeling_cohere.py_docs.md)

### `do_sample`

Occurrences: 1

Context: ...put = model.generate(**inputs, max_new_tokens=40, do_sample=False)         self.assertEqual(tokenizer.batch_d...

[View in documentation](test_modeling_cohere.py_docs.md)

### `eos_token`

Occurrences: 2

Context: ...odel_id)          tokenizer.pad_token = tokenizer.eos_token          text = ["Hello today I am going to show ...

[View in documentation](test_modeling_cohere.py_docs.md)

### `for_causal_lm_class`

Occurrences: 1

Context: ...able():         model_class = CohereModel         for_causal_lm_class = CohereForCausalLM      def __init__(         se...

[View in documentation](test_modeling_cohere.py_docs.md)

### `from_pretrained`

Occurrences: 4

Context: ...nd",         ]          model = CohereForCausalLM.from_pretrained(model_id, device_map="auto")         tokenizer = ...

[View in documentation](test_modeling_cohere.py_docs.md)

### `get_config`

Occurrences: 2

Context: ...h_size], self.num_choices)          config = self.get_config()          return config, input_ids, token_type_i...

[View in documentation](test_modeling_cohere.py_docs.md)

### `hidden_act`

Occurrences: 5

Context: ...on_heads=4,         intermediate_size=37,         hidden_act="gelu",         hidden_dropout_prob=0.1,         ...

[View in documentation](test_modeling_cohere.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 5

Context: ...diate_size=37,         hidden_act="gelu",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,   ...

[View in documentation](test_modeling_cohere.py_docs.md)

### `hidden_size`

Occurrences: 7

Context: ...  use_labels=True,         vocab_size=99,         hidden_size=32,         num_hidden_layers=2,         num_atte...

[View in documentation](test_modeling_cohere.py_docs.md)

### `ids_tensor`

Occurrences: 6

Context: ... ...test_modeling_common import ModelTesterMixin, ids_tensor from ...test_pipeline_mixin import PipelineTester...

[View in documentation](test_modeling_cohere.py_docs.md)

### `initializer_range`

Occurrences: 5

Context: ...e=16,         type_sequence_label_size=2,         initializer_range=0.02,         num_labels=3,         num_choices=4...

[View in documentation](test_modeling_cohere.py_docs.md)

### `input_ids`

Occurrences: 9

Context: ...     def prepare_config_and_inputs(self):         input_ids = ids_tensor([self.batch_size, self.seq_length], ...

[View in documentation](test_modeling_cohere.py_docs.md)

### `input_mask`

Occurrences: 7

Context: ...size, self.seq_length], self.vocab_size)          input_mask = None         if self.use_input_mask:           ...

[View in documentation](test_modeling_cohere.py_docs.md)

### `inputs_dict`

Occurrences: 2

Context: ...ice_labels,         ) = config_and_inputs         inputs_dict = {"input_ids": input_ids, "attention_mask": inpu...

[View in documentation](test_modeling_cohere.py_docs.md)

### `intermediate_size`

Occurrences: 5

Context: ..._layers=2,         num_attention_heads=4,         intermediate_size=37,         hidden_act="gelu",         hidden_dro...

[View in documentation](test_modeling_cohere.py_docs.md)

### `is_decoder`

Occurrences: 1

Context: ...type_vocab_size=self.type_vocab_size,             is_decoder=False,             initializer_range=self.initial...

[View in documentation](test_modeling_cohere.py_docs.md)

### `is_torch_available`

Occurrences: 5

Context: ... unittest  from transformers import CohereConfig, is_torch_available from transformers.testing_utils import (     requ...

[View in documentation](test_modeling_cohere.py_docs.md)

### `is_training`

Occurrences: 3

Context: ...     batch_size=13,         seq_length=7,         is_training=True,         use_input_mask=True,         use_to...

[View in documentation](test_modeling_cohere.py_docs.md)

### `last_hidden_state`

Occurrences: 1

Context: ...input_ids)         self.parent.assertEqual(result.last_hidden_state.shape, (self.batch_size, self.seq_length, self.hi...

[View in documentation](test_modeling_cohere.py_docs.md)

### `max_new_tokens`

Occurrences: 1

Context: ...evice)          output = model.generate(**inputs, max_new_tokens=40, do_sample=False)         self.assertEqual(tok...

[View in documentation](test_modeling_cohere.py_docs.md)

### `max_position_embeddings`

Occurrences: 5

Context: ...        attention_probs_dropout_prob=0.1,         max_position_embeddings=512,         type_vocab_size=16,         type_seq...

[View in documentation](test_modeling_cohere.py_docs.md)

### `model_class`

Occurrences: 2

Context: ...CohereConfig     if is_torch_available():         model_class = CohereModel         for_causal_lm_class = Coher...

[View in documentation](test_modeling_cohere.py_docs.md)

### `model_id`

Occurrences: 6

Context: ...andbytes     def test_batched_4bit(self):         model_id = "CohereForAI/c4ai-command-r-v01-4bit"          ...

[View in documentation](test_modeling_cohere.py_docs.md)

### `model_split_percents`

Occurrences: 1

Context: ...itting edge cases with the causal_mask buffer     model_split_percents = [0.5, 0.7, 0.8]      def setUp(self):         s...

[View in documentation](test_modeling_cohere.py_docs.md)

### `model_tester`

Occurrences: 3

Context: ...0.5, 0.7, 0.8]      def setUp(self):         self.model_tester = CohereModelTester(self)         self.config_tes...

[View in documentation](test_modeling_cohere.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...adding=True).to(torch_device)          with torch.no_grad():             output = model(**inputs)          ...

[View in documentation](test_modeling_cohere.py_docs.md)

### `num_attention_heads`

Occurrences: 5

Context: ...den_size=32,         num_hidden_layers=2,         num_attention_heads=4,         intermediate_size=37,         hidden_a...

[View in documentation](test_modeling_cohere.py_docs.md)

### `num_choices`

Occurrences: 4

Context: ...ializer_range=0.02,         num_labels=3,         num_choices=4,         pad_token_id=0,         scope=None,   ...

[View in documentation](test_modeling_cohere.py_docs.md)

### `num_hidden_layers`

Occurrences: 5

Context: ...   vocab_size=99,         hidden_size=32,         num_hidden_layers=2,         num_attention_heads=4,         interme...

[View in documentation](test_modeling_cohere.py_docs.md)

### `num_labels`

Occurrences: 4

Context: ...l_size=2,         initializer_range=0.02,         num_labels=3,         num_choices=4,         pad_token_id=0,...

[View in documentation](test_modeling_cohere.py_docs.md)

### `ones_like`

Occurrences: 1

Context: ...t_mask:             input_mask = torch.tril(torch.ones_like(input_ids).to(torch_device))          token_type_...

[View in documentation](test_modeling_cohere.py_docs.md)

### `pad_token`

Occurrences: 2

Context: ...izer.from_pretrained(model_id)          tokenizer.pad_token = tokenizer.eos_token          text = ["Hello tod...

[View in documentation](test_modeling_cohere.py_docs.md)

### `pad_token_id`

Occurrences: 5

Context: ...     num_labels=3,         num_choices=4,         pad_token_id=0,         scope=None,     ):         self.parent...

[View in documentation](test_modeling_cohere.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...eForCausalLM) if is_torch_available() else ()     pipeline_model_mapping = (         {             "feature-extraction": C...

[View in documentation](test_modeling_cohere.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 3

Context: ... pad_token_id         self.scope = scope      def prepare_config_and_inputs(self):         input_ids = ids_tensor([self.batch...

[View in documentation](test_modeling_cohere.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 1

Context: ...ize, self.seq_length, self.hidden_size))      def prepare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_c...

[View in documentation](test_modeling_cohere.py_docs.md)

### `require_bitsandbytes`

Occurrences: 2

Context: ...able from transformers.testing_utils import (     require_bitsandbytes,     require_torch,     require_torch_multi_accel...

[View in documentation](test_modeling_cohere.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ...ting_utils import (     require_bitsandbytes,     require_torch,     require_torch_multi_accelerator,     slow,  ...

[View in documentation](test_modeling_cohere.py_docs.md)

### `require_torch_multi_accelerator`

Occurrences: 2

Context: ...     require_bitsandbytes,     require_torch,     require_torch_multi_accelerator,     slow,     torch_device, )  from ...generatio...

[View in documentation](test_modeling_cohere.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ...e, here we are"]         inputs = tokenizer(text, return_tensors="pt", padding=True).to(torch_device)          out...

[View in documentation](test_modeling_cohere.py_docs.md)

### `run_common_tests`

Occurrences: 1

Context: ...def test_config(self):         self.config_tester.run_common_tests()      def test_model(self):         config_and_i...

[View in documentation](test_modeling_cohere.py_docs.md)

### `seq_length`

Occurrences: 7

Context: ...f,         parent,         batch_size=13,         seq_length=7,         is_training=True,         use_input_ma...

[View in documentation](test_modeling_cohere.py_docs.md)

### `sequence_labels`

Occurrences: 5

Context: ... self.seq_length], self.type_vocab_size)          sequence_labels = None         token_labels = None         choice...

[View in documentation](test_modeling_cohere.py_docs.md)

### `setUp`

Occurrences: 1

Context: ...  model_split_percents = [0.5, 0.7, 0.8]      def setUp(self):         self.model_tester = CohereModelTes...

[View in documentation](test_modeling_cohere.py_docs.md)

### `skip_special_tokens`

Occurrences: 1

Context: ...  self.assertEqual(tokenizer.batch_decode(output, skip_special_tokens=True), EXPECTED_TEXT)      def test_batched_small...

[View in documentation](test_modeling_cohere.py_docs.md)

### `test_batched_4bit`

Occurrences: 1

Context: ...lti_accelerator     @require_bitsandbytes     def test_batched_4bit(self):         model_id = "CohereForAI/c4ai-comma...

[View in documentation](test_modeling_cohere.py_docs.md)

### `test_batched_small_model_logits`

Occurrences: 1

Context: ...kip_special_tokens=True), EXPECTED_TEXT)      def test_batched_small_model_logits(self):         # Since the model is very large, w...

[View in documentation](test_modeling_cohere.py_docs.md)

### `test_config`

Occurrences: 1

Context: ...nfig_class=CohereConfig, hidden_size=37)      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_cohere.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...n.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_cohere.py_docs.md)

### `test_cpu_offload`

Occurrences: 1

Context: ... )      # Need to use `0.8` instead of `0.9` for `test_cpu_offload`     # This is because we are hitting edge cases ...

[View in documentation](test_modeling_cohere.py_docs.md)

### `test_model`

Occurrences: 1

Context: ...   self.config_tester.run_common_tests()      def test_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_cohere.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, ids_tensor from ...test_...

[View in documentation](test_modeling_cohere.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ...ommon import ModelTesterMixin, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_availabl...

[View in documentation](test_modeling_cohere.py_docs.md)

### `test_utils`

Occurrences: 1

Context: ...    slow,     torch_device, )  from ...generation.test_utils import GenerationTesterMixin from ...test_configu...

[View in documentation](test_modeling_cohere.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...ohereConfig, is_torch_available from transformers.testing_utils import (     require_bitsandbytes,     require_to...

[View in documentation](test_modeling_cohere.py_docs.md)

### `token_labels`

Occurrences: 5

Context: ...cab_size)          sequence_labels = None         token_labels = None         choice_labels = None         if se...

[View in documentation](test_modeling_cohere.py_docs.md)

### `token_type_ids`

Occurrences: 5

Context: ...h.ones_like(input_ids).to(torch_device))          token_type_ids = None         if self.use_token_type_ids:       ...

[View in documentation](test_modeling_cohere.py_docs.md)

### `torch`

Occurrences: 8

Context: ...TesterMixin   if is_torch_available():     import torch      from transformers import AutoTokenizer, Cohe...

[View in documentation](test_modeling_cohere.py_docs.md)

### `torch_device`

Occurrences: 7

Context: ...   require_torch_multi_accelerator,     slow,     torch_device, )  from ...generation.test_utils import Generati...

[View in documentation](test_modeling_cohere.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...e PyTorch Cohere model."""  import unittest  from transformers import CohereConfig, is_torch_available from tran...

[View in documentation](test_modeling_cohere.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...mers import CohereConfig, is_torch_available from transformers.testing_utils import (     require_bitsandbytes,     require_to...

[View in documentation](test_modeling_cohere.py_docs.md)

### `transformers.tests.models.llama.LlamaModelTester`

Occurrences: 1

Context: ...r, CohereForCausalLM, CohereModel   # Copied from transformers.tests.models.llama.LlamaModelTester with Llama->Cohere class CohereModelTester:     c...

[View in documentation](test_modeling_cohere.py_docs.md)

### `type_sequence_label_size`

Occurrences: 4

Context: ...beddings=512,         type_vocab_size=16,         type_sequence_label_size=2,         initializer_range=0.02,         num_la...

[View in documentation](test_modeling_cohere.py_docs.md)

### `type_vocab_size`

Occurrences: 6

Context: ...0.1,         max_position_embeddings=512,         type_vocab_size=16,         type_sequence_label_size=2,         i...

[View in documentation](test_modeling_cohere.py_docs.md)

### `unittest`

Occurrences: 3

Context: ...ng suite for the PyTorch Cohere model."""  import unittest  from transformers import CohereConfig, is_torch_...

[View in documentation](test_modeling_cohere.py_docs.md)

### `use_input_mask`

Occurrences: 4

Context: ...  seq_length=7,         is_training=True,         use_input_mask=True,         use_token_type_ids=False,         u...

[View in documentation](test_modeling_cohere.py_docs.md)

### `use_labels`

Occurrences: 4

Context: ...k=True,         use_token_type_ids=False,         use_labels=True,         vocab_size=99,         hidden_size=...

[View in documentation](test_modeling_cohere.py_docs.md)

### `use_token_type_ids`

Occurrences: 4

Context: ...aining=True,         use_input_mask=True,         use_token_type_ids=False,         use_labels=True,         vocab_siz...

[View in documentation](test_modeling_cohere.py_docs.md)

### `vocab_size`

Occurrences: 6

Context: ..._type_ids=False,         use_labels=True,         vocab_size=99,         hidden_size=32,         num_hidden_la...

[View in documentation](test_modeling_cohere.py_docs.md)

