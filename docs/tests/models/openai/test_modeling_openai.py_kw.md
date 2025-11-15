# Keywords: test_modeling_openai.py

**File**: `tests/models/openai/test_modeling_openai.py`
**Keywords extracted**: 98

---

## Keyword Index

### `ConfigTester`

Occurrences: 2

Context: ...terMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_openai.py_docs.md)

### `DoubleHeads`

Occurrences: 1

Context: ...rue          return False      # special case for DoubleHeads model     def _prepare_for_class(self, inputs_dic...

[View in documentation](test_modeling_openai.py_docs.md)

### `GenerationTesterMixin`

Occurrences: 2

Context: ...orch_device  from ...generation.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTe...

[View in documentation](test_modeling_openai.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2020 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_modeling_openai.py_docs.md)

### `ModelTesterMixin`

Occurrences: 2

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, ids_tensor from ...test_pipeline_mixin import Pi...

[View in documentation](test_modeling_openai.py_docs.md)

### `OPENAIGPTModelLanguageGenerationTest`

Occurrences: 1

Context: ...elf.assertIsNotNone(model)   @require_torch class OPENAIGPTModelLanguageGenerationTest(unittest.TestCase):     @slow     def test_lm_gen...

[View in documentation](test_modeling_openai.py_docs.md)

### `OpenAIGPTModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class OpenAIGPTModelTest(ModelTesterMixin, GenerationTesterMixin, Pipeline...

[View in documentation](test_modeling_openai.py_docs.md)

### `OpenAIGPTModelTester`

Occurrences: 2

Context: ...MHeadModel,         OpenAIGPTModel,     )   class OpenAIGPTModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_openai.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ...in, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_available():     import torch      ...

[View in documentation](test_modeling_openai.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...erationTesterMixin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (         (OpenAIGPTMod...

[View in documentation](test_modeling_openai.py_docs.md)

### `ZeroShotClassificationPipelineTests`

Occurrences: 1

Context: ...me,     ):         if pipeline_test_case_name == "ZeroShotClassificationPipelineTests":             # Get `tokenizer does not have a pa...

[View in documentation](test_modeling_openai.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...odel,     )   class OpenAIGPTModelTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_openai.py_docs.md)

### `_prepare_for_class`

Occurrences: 2

Context: ...     # special case for DoubleHeads model     def _prepare_for_class(self, inputs_dict, model_class, return_labels=Fal...

[View in documentation](test_modeling_openai.py_docs.md)

### `all_model_classes`

Occurrences: 1

Context: ...xin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (         (OpenAIGPTModel, OpenAIGPTLMHeadModel...

[View in documentation](test_modeling_openai.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 5

Context: ...="gelu",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,         max_position_embeddings=512,        ...

[View in documentation](test_modeling_openai.py_docs.md)

### `batch_size`

Occurrences: 16

Context: ...f __init__(         self,         parent,         batch_size=13,         seq_length=7,         is_training=Tru...

[View in documentation](test_modeling_openai.py_docs.md)

### `choice_labels`

Occurrences: 4

Context: ...labels = None         token_labels = None         choice_labels = None         if self.use_labels:             se...

[View in documentation](test_modeling_openai.py_docs.md)

### `config_and_inputs`

Occurrences: 10

Context: ...epare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_config_and_inputs()         (     ...

[View in documentation](test_modeling_openai.py_docs.md)

### `config_class`

Occurrences: 2

Context: ...   self,         pipeline_test_case_name,         config_class,         model_architecture,         tokenizer_na...

[View in documentation](test_modeling_openai.py_docs.md)

### `config_tester`

Occurrences: 2

Context: ..._tester = OpenAIGPTModelTester(self)         self.config_tester = ConfigTester(self, config_class=OpenAIGPTConfig...

[View in documentation](test_modeling_openai.py_docs.md)

### `create_and_check_double_lm_head_model`

Occurrences: 2

Context: ...size, self.seq_length, self.vocab_size))      def create_and_check_double_lm_head_model(self, config, input_ids, token_type_ids, *args): ...

[View in documentation](test_modeling_openai.py_docs.md)

### `create_and_check_lm_head_model`

Occurrences: 2

Context: ...ize, self.seq_length, self.hidden_size))      def create_and_check_lm_head_model(self, config, input_ids, token_type_ids, *args): ...

[View in documentation](test_modeling_openai.py_docs.md)

### `create_and_check_openai_gpt_for_sequence_classification`

Occurrences: 2

Context: ...size, self.seq_length, self.vocab_size))      def create_and_check_openai_gpt_for_sequence_classification(self, config, input_ids, token_type_ids, *args): ...

[View in documentation](test_modeling_openai.py_docs.md)

### `create_and_check_openai_gpt_model`

Occurrences: 2

Context: ...ls,             choice_labels,         )      def create_and_check_openai_gpt_model(self, config, input_ids, token_type_ids, *args): ...

[View in documentation](test_modeling_openai.py_docs.md)

### `do_sample`

Occurrences: 1

Context: ...e          output_ids = model.generate(input_ids, do_sample=False)         self.assertListEqual(output_ids[0]...

[View in documentation](test_modeling_openai.py_docs.md)

### `expected_output_ids`

Occurrences: 2

Context: ... device=torch_device)  # the president is         expected_output_ids = [             481,             4735,           ...

[View in documentation](test_modeling_openai.py_docs.md)

### `feature_extractor_name`

Occurrences: 1

Context: ...nizer_name,         image_processor_name,         feature_extractor_name,         processor_name,     ):         if pipeli...

[View in documentation](test_modeling_openai.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...munity/openai-gpt"         model = OpenAIGPTModel.from_pretrained(model_name)         self.assertIsNotNone(model)  ...

[View in documentation](test_modeling_openai.py_docs.md)

### `hidden_act`

Occurrences: 5

Context: ...on_heads=4,         intermediate_size=37,         hidden_act="gelu",         hidden_dropout_prob=0.1,         ...

[View in documentation](test_modeling_openai.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 5

Context: ...diate_size=37,         hidden_act="gelu",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,   ...

[View in documentation](test_modeling_openai.py_docs.md)

### `hidden_size`

Occurrences: 5

Context: ...  use_labels=True,         vocab_size=99,         hidden_size=32,         num_hidden_layers=2,         num_atte...

[View in documentation](test_modeling_openai.py_docs.md)

### `ids_tensor`

Occurrences: 7

Context: ... ...test_modeling_common import ModelTesterMixin, ids_tensor from ...test_pipeline_mixin import PipelineTester...

[View in documentation](test_modeling_openai.py_docs.md)

### `image_processor_name`

Occurrences: 1

Context: ...del_architecture,         tokenizer_name,         image_processor_name,         feature_extractor_name,         processo...

[View in documentation](test_modeling_openai.py_docs.md)

### `initializer_range`

Occurrences: 5

Context: ...e=16,         type_sequence_label_size=2,         initializer_range=0.02,         num_labels=3,         num_choices=4...

[View in documentation](test_modeling_openai.py_docs.md)

### `input_ids`

Occurrences: 20

Context: ...     def prepare_config_and_inputs(self):         input_ids = ids_tensor([self.batch_size, self.seq_length], ...

[View in documentation](test_modeling_openai.py_docs.md)

### `inputs_dict`

Occurrences: 13

Context: ...ice_labels,         ) = config_and_inputs         inputs_dict = {             "input_ids": input_ids,          ...

[View in documentation](test_modeling_openai.py_docs.md)

### `intermediate_size`

Occurrences: 5

Context: ..._layers=2,         num_attention_heads=4,         intermediate_size=37,         hidden_act="gelu",         hidden_dro...

[View in documentation](test_modeling_openai.py_docs.md)

### `is_pipeline_test_to_skip`

Occurrences: 1

Context: ...}     )      # TODO: Fix the failed tests     def is_pipeline_test_to_skip(         self,         pipeline_test_case_name,  ...

[View in documentation](test_modeling_openai.py_docs.md)

### `is_torch_available`

Occurrences: 4

Context: ...ense.   import unittest  from transformers import is_torch_available from transformers.testing_utils import require_to...

[View in documentation](test_modeling_openai.py_docs.md)

### `is_training`

Occurrences: 3

Context: ...     batch_size=13,         seq_length=7,         is_training=True,         use_token_type_ids=True,         us...

[View in documentation](test_modeling_openai.py_docs.md)

### `last_hidden_state`

Occurrences: 1

Context: ...nput_ids)          self.parent.assertEqual(result.last_hidden_state.shape, (self.batch_size, self.seq_length, self.hi...

[View in documentation](test_modeling_openai.py_docs.md)

### `max_position_embeddings`

Occurrences: 4

Context: ...        attention_probs_dropout_prob=0.1,         max_position_embeddings=512,         type_vocab_size=16,         type_seq...

[View in documentation](test_modeling_openai.py_docs.md)

### `mc_labels`

Occurrences: 1

Context: ...e,                 )                 inputs_dict["mc_labels"] = torch.zeros(                     self.model_t...

[View in documentation](test_modeling_openai.py_docs.md)

### `mc_token_ids`

Occurrences: 1

Context: ...nputs_dict["labels"]                 inputs_dict["mc_token_ids"] = torch.zeros(                     (self.model_...

[View in documentation](test_modeling_openai.py_docs.md)

### `model_architecture`

Occurrences: 1

Context: ...ine_test_case_name,         config_class,         model_architecture,         tokenizer_name,         image_processor_...

[View in documentation](test_modeling_openai.py_docs.md)

### `model_class`

Occurrences: 3

Context: ...del     def _prepare_for_class(self, inputs_dict, model_class, return_labels=False):         inputs_dict = supe...

[View in documentation](test_modeling_openai.py_docs.md)

### `model_name`

Occurrences: 2

Context: ...    def test_model_from_pretrained(self):         model_name = "openai-community/openai-gpt"         model = O...

[View in documentation](test_modeling_openai.py_docs.md)

### `model_tester`

Occurrences: 15

Context: ...labels"] = torch.zeros(                     (self.model_tester.batch_size, self.model_tester.num_choices, self.m...

[View in documentation](test_modeling_openai.py_docs.md)

### `n_embd`

Occurrences: 2

Context: ...          vocab_size=self.vocab_size,             n_embd=self.hidden_size,             n_layer=self.num_hi...

[View in documentation](test_modeling_openai.py_docs.md)

### `n_head`

Occurrences: 1

Context: ...      n_layer=self.num_hidden_layers,             n_head=self.num_attention_heads,             # intermedi...

[View in documentation](test_modeling_openai.py_docs.md)

### `n_layer`

Occurrences: 1

Context: ...             n_embd=self.hidden_size,             n_layer=self.num_hidden_layers,             n_head=self.n...

[View in documentation](test_modeling_openai.py_docs.md)

### `n_positions`

Occurrences: 1

Context: ...ob=self.attention_probs_dropout_prob,             n_positions=self.max_position_embeddings,             # type_...

[View in documentation](test_modeling_openai.py_docs.md)

### `num_attention_heads`

Occurrences: 4

Context: ...den_size=32,         num_hidden_layers=2,         num_attention_heads=4,         intermediate_size=37,         hidden_a...

[View in documentation](test_modeling_openai.py_docs.md)

### `num_choices`

Occurrences: 6

Context: ...ializer_range=0.02,         num_labels=3,         num_choices=4,         scope=None,     ):         self.parent...

[View in documentation](test_modeling_openai.py_docs.md)

### `num_hidden_layers`

Occurrences: 4

Context: ...   vocab_size=99,         hidden_size=32,         num_hidden_layers=2,         num_attention_heads=4,         interme...

[View in documentation](test_modeling_openai.py_docs.md)

### `num_labels`

Occurrences: 7

Context: ...l_size=2,         initializer_range=0.02,         num_labels=3,         num_choices=4,         scope=None,    ...

[View in documentation](test_modeling_openai.py_docs.md)

### `output_ids`

Occurrences: 2

Context: ... man. " \n " i\'m sure he is, " said the          output_ids = model.generate(input_ids, do_sample=False)     ...

[View in documentation](test_modeling_openai.py_docs.md)

### `pad_token_id`

Occurrences: 3

Context: ...m_choices         self.scope = scope         self.pad_token_id = self.vocab_size - 1      def prepare_config_and...

[View in documentation](test_modeling_openai.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...if is_torch_available()         else ()     )     pipeline_model_mapping = (         {             "feature-extraction": O...

[View in documentation](test_modeling_openai.py_docs.md)

### `pipeline_test_case_name`

Occurrences: 2

Context: ...f is_pipeline_test_to_skip(         self,         pipeline_test_case_name,         config_class,         model_architecture...

[View in documentation](test_modeling_openai.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 6

Context: ... self.pad_token_id = self.vocab_size - 1      def prepare_config_and_inputs(self):         input_ids = ids_tensor([self.batch...

[View in documentation](test_modeling_openai.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 1

Context: ...ape, (self.batch_size, self.num_labels))      def prepare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_c...

[View in documentation](test_modeling_openai.py_docs.md)

### `processor_name`

Occurrences: 1

Context: ...sor_name,         feature_extractor_name,         processor_name,     ):         if pipeline_test_case_name == "Ze...

[View in documentation](test_modeling_openai.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ..._available from transformers.testing_utils import require_torch, slow, torch_device  from ...generation.test_util...

[View in documentation](test_modeling_openai.py_docs.md)

### `return_labels`

Occurrences: 4

Context: ...prepare_for_class(self, inputs_dict, model_class, return_labels=False):         inputs_dict = super()._prepare_fo...

[View in documentation](test_modeling_openai.py_docs.md)

### `run_common_tests`

Occurrences: 1

Context: ...def test_config(self):         self.config_tester.run_common_tests()      def test_openai_gpt_model(self):         c...

[View in documentation](test_modeling_openai.py_docs.md)

### `seq_length`

Occurrences: 10

Context: ...f,         parent,         batch_size=13,         seq_length=7,         is_training=True,         use_token_ty...

[View in documentation](test_modeling_openai.py_docs.md)

### `sequence_labels`

Occurrences: 6

Context: ... self.seq_length], self.type_vocab_size)          sequence_labels = None         token_labels = None         choice...

[View in documentation](test_modeling_openai.py_docs.md)

### `setUp`

Occurrences: 1

Context: ...            )         return inputs_dict      def setUp(self):         self.model_tester = OpenAIGPTModel...

[View in documentation](test_modeling_openai.py_docs.md)

### `test_config`

Occurrences: 1

Context: ...config_class=OpenAIGPTConfig, n_embd=37)      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_openai.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...n.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_openai.py_docs.md)

### `test_lm_generate_openai_gpt`

Occurrences: 1

Context: ...erationTest(unittest.TestCase):     @slow     def test_lm_generate_openai_gpt(self):         model = OpenAIGPTLMHeadModel.from_...

[View in documentation](test_modeling_openai.py_docs.md)

### `test_model_from_pretrained`

Occurrences: 1

Context: ...sification(*config_and_inputs)      @slow     def test_model_from_pretrained(self):         model_name = "openai-community/ope...

[View in documentation](test_modeling_openai.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, ids_tensor from ...test_...

[View in documentation](test_modeling_openai.py_docs.md)

### `test_openai_gpt_classification_model`

Occurrences: 1

Context: ...double_lm_head_model(*config_and_inputs)      def test_openai_gpt_classification_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_openai.py_docs.md)

### `test_openai_gpt_double_lm_head_model`

Occurrences: 1

Context: ..._check_lm_head_model(*config_and_inputs)      def test_openai_gpt_double_lm_head_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_openai.py_docs.md)

### `test_openai_gpt_lm_head_model`

Occurrences: 1

Context: ...eck_openai_gpt_model(*config_and_inputs)      def test_openai_gpt_lm_head_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_openai.py_docs.md)

### `test_openai_gpt_model`

Occurrences: 1

Context: ...   self.config_tester.run_common_tests()      def test_openai_gpt_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_openai.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ...ommon import ModelTesterMixin, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_availabl...

[View in documentation](test_modeling_openai.py_docs.md)

### `test_utils`

Occurrences: 1

Context: ...ire_torch, slow, torch_device  from ...generation.test_utils import GenerationTesterMixin from ...test_configu...

[View in documentation](test_modeling_openai.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...rmers import is_torch_available from transformers.testing_utils import require_torch, slow, torch_device  from .....

[View in documentation](test_modeling_openai.py_docs.md)

### `token_labels`

Occurrences: 4

Context: ...cab_size)          sequence_labels = None         token_labels = None         choice_labels = None         if se...

[View in documentation](test_modeling_openai.py_docs.md)

### `token_type_ids`

Occurrences: 21

Context: ...size, self.seq_length], self.vocab_size)          token_type_ids = None         if self.use_token_type_ids:       ...

[View in documentation](test_modeling_openai.py_docs.md)

### `tokenizer_name`

Occurrences: 1

Context: ...config_class,         model_architecture,         tokenizer_name,         image_processor_name,         feature_ex...

[View in documentation](test_modeling_openai.py_docs.md)

### `torch`

Occurrences: 9

Context: ...TesterMixin   if is_torch_available():     import torch      from transformers import (         OpenAIGPT...

[View in documentation](test_modeling_openai.py_docs.md)

### `torch_device`

Occurrences: 10

Context: ...formers.testing_utils import require_torch, slow, torch_device  from ...generation.test_utils import GenerationT...

[View in documentation](test_modeling_openai.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...ations under the License.   import unittest  from transformers import is_torch_available from transformers.testi...

[View in documentation](test_modeling_openai.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ... from transformers import is_torch_available from transformers.testing_utils import require_torch, slow, torch_device  from .....

[View in documentation](test_modeling_openai.py_docs.md)

### `type_sequence_label_size`

Occurrences: 5

Context: ...beddings=512,         type_vocab_size=16,         type_sequence_label_size=2,         initializer_range=0.02,         num_la...

[View in documentation](test_modeling_openai.py_docs.md)

### `type_vocab_size`

Occurrences: 6

Context: ...0.1,         max_position_embeddings=512,         type_vocab_size=16,         type_sequence_label_size=2,         i...

[View in documentation](test_modeling_openai.py_docs.md)

### `unittest`

Occurrences: 3

Context: ...ons and # limitations under the License.   import unittest  from transformers import is_torch_available from...

[View in documentation](test_modeling_openai.py_docs.md)

### `use_labels`

Occurrences: 4

Context: ...ng=True,         use_token_type_ids=True,         use_labels=True,         vocab_size=99,         hidden_size=...

[View in documentation](test_modeling_openai.py_docs.md)

### `use_token_type_ids`

Occurrences: 4

Context: ...  seq_length=7,         is_training=True,         use_token_type_ids=True,         use_labels=True,         vocab_size...

[View in documentation](test_modeling_openai.py_docs.md)

### `vocab_size`

Occurrences: 9

Context: ...n_type_ids=True,         use_labels=True,         vocab_size=99,         hidden_size=32,         num_hidden_la...

[View in documentation](test_modeling_openai.py_docs.md)

