# Keywords: test_modeling_ctrl.py

**File**: `tests/models/ctrl/test_modeling_ctrl.py`
**Keywords extracted**: 101

---

## Keyword Index

### `CTRLConfig`

Occurrences: 4

Context: ...ense.   import unittest  from transformers import CTRLConfig, is_torch_available from transformers.testing_uti...

[View in documentation](test_modeling_ctrl.py_docs.md)

### `CTRLModelLanguageGenerationTest`

Occurrences: 1

Context: ...elf.assertIsNotNone(model)   @require_torch class CTRLModelLanguageGenerationTest(unittest.TestCase):     def tearDown(self):      ...

[View in documentation](test_modeling_ctrl.py_docs.md)

### `CTRLModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class CTRLModelTest(ModelTesterMixin, GenerationTesterMixin, Pipeline...

[View in documentation](test_modeling_ctrl.py_docs.md)

### `CTRLModelTester`

Occurrences: 2

Context: ...CTRLLMHeadModel,         CTRLModel,     )   class CTRLModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_ctrl.py_docs.md)

### `ConfigTester`

Occurrences: 2

Context: ...terMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_ctrl.py_docs.md)

### `GenerationTesterMixin`

Occurrences: 2

Context: ...orch_device  from ...generation.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTe...

[View in documentation](test_modeling_ctrl.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2018 Salesforce and HuggingFace Inc. team. # Licensed under the Apache License, V...

[View in documentation](test_modeling_ctrl.py_docs.md)

### `ModelTesterMixin`

Occurrences: 2

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, ids_tensor, random_attention_mask from ...test_p...

[View in documentation](test_modeling_ctrl.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ...attention_mask from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_available():     import torch      ...

[View in documentation](test_modeling_ctrl.py_docs.md)

### `PyTorch`

Occurrences: 2

Context: ...ean-up as much as possible GPU memory occupied by PyTorch         cleanup(torch_device)      def test_confi...

[View in documentation](test_modeling_ctrl.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...erationTesterMixin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (CTRLModel, CTRLLMHeadM...

[View in documentation](test_modeling_ctrl.py_docs.md)

### `ZeroShotClassificationPipelineTests`

Occurrences: 1

Context: ...me,     ):         if pipeline_test_case_name == "ZeroShotClassificationPipelineTests":             # Get `tokenizer does not have a pa...

[View in documentation](test_modeling_ctrl.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...CTRLModel,     )   class CTRLModelTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_ctrl.py_docs.md)

### `all_model_classes`

Occurrences: 1

Context: ...xin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (CTRLModel, CTRLLMHeadModel, CTRLForSequenceCla...

[View in documentation](test_modeling_ctrl.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 5

Context: ...="gelu",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,         max_position_embeddings=512,        ...

[View in documentation](test_modeling_ctrl.py_docs.md)

### `batch_size`

Occurrences: 12

Context: ...f __init__(         self,         parent,         batch_size=14,         seq_length=7,         is_training=Tru...

[View in documentation](test_modeling_ctrl.py_docs.md)

### `choice_labels`

Occurrences: 4

Context: ...labels = None         token_labels = None         choice_labels = None         if self.use_labels:             se...

[View in documentation](test_modeling_ctrl.py_docs.md)

### `cleanup`

Occurrences: 3

Context: ..._available from transformers.testing_utils import cleanup, require_torch, slow, torch_device  from ...gener...

[View in documentation](test_modeling_ctrl.py_docs.md)

### `config_and_inputs`

Occurrences: 6

Context: ...epare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_config_and_inputs()          (    ...

[View in documentation](test_modeling_ctrl.py_docs.md)

### `config_class`

Occurrences: 2

Context: ...   self,         pipeline_test_case_name,         config_class,         model_architecture,         tokenizer_na...

[View in documentation](test_modeling_ctrl.py_docs.md)

### `config_tester`

Occurrences: 2

Context: ...model_tester = CTRLModelTester(self)         self.config_tester = ConfigTester(self, config_class=CTRLConfig, n_e...

[View in documentation](test_modeling_ctrl.py_docs.md)

### `create_and_check_ctrl_model`

Occurrences: 2

Context: ...ad_token_id=self.pad_token_id,         )      def create_and_check_ctrl_model(self, config, input_ids, input_mask, token_type_i...

[View in documentation](test_modeling_ctrl.py_docs.md)

### `create_and_check_lm_head_model`

Occurrences: 2

Context: ...result.past_key_values), config.n_layer)      def create_and_check_lm_head_model(self, config, input_ids, input_mask, token_type_i...

[View in documentation](test_modeling_ctrl.py_docs.md)

### `do_sample`

Occurrences: 1

Context: ...a          output_ids = model.generate(input_ids, do_sample=False)         self.assertListEqual(output_ids[0]...

[View in documentation](test_modeling_ctrl.py_docs.md)

### `expected_output_ids`

Occurrences: 2

Context: ...evice         )  # Legal the president is         expected_output_ids = [             11859,             0,            ...

[View in documentation](test_modeling_ctrl.py_docs.md)

### `feature_extractor_name`

Occurrences: 1

Context: ...nizer_name,         image_processor_name,         feature_extractor_name,         processor_name,     ):         if pipeli...

[View in documentation](test_modeling_ctrl.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...ame = "Salesforce/ctrl"         model = CTRLModel.from_pretrained(model_name)         self.assertIsNotNone(model)  ...

[View in documentation](test_modeling_ctrl.py_docs.md)

### `gc_collect`

Occurrences: 1

Context: ...occupied by PyTorch         cleanup(torch_device, gc_collect=True)      @slow     def test_lm_generate_ctrl(se...

[View in documentation](test_modeling_ctrl.py_docs.md)

### `get_config`

Occurrences: 2

Context: ...h_size], self.num_choices)          config = self.get_config()          return (             config,          ...

[View in documentation](test_modeling_ctrl.py_docs.md)

### `hidden_act`

Occurrences: 5

Context: ...on_heads=4,         intermediate_size=37,         hidden_act="gelu",         hidden_dropout_prob=0.1,         ...

[View in documentation](test_modeling_ctrl.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 5

Context: ...diate_size=37,         hidden_act="gelu",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,   ...

[View in documentation](test_modeling_ctrl.py_docs.md)

### `hidden_size`

Occurrences: 5

Context: ...mc_token_ids=True,         vocab_size=99,         hidden_size=32,         num_hidden_layers=2,         num_atte...

[View in documentation](test_modeling_ctrl.py_docs.md)

### `ids_tensor`

Occurrences: 7

Context: ... ...test_modeling_common import ModelTesterMixin, ids_tensor, random_attention_mask from ...test_pipeline_mixi...

[View in documentation](test_modeling_ctrl.py_docs.md)

### `image_processor_name`

Occurrences: 1

Context: ...del_architecture,         tokenizer_name,         image_processor_name,         feature_extractor_name,         processo...

[View in documentation](test_modeling_ctrl.py_docs.md)

### `initializer_range`

Occurrences: 5

Context: ...e=16,         type_sequence_label_size=2,         initializer_range=0.02,         num_labels=3,         num_choices=4...

[View in documentation](test_modeling_ctrl.py_docs.md)

### `input_ids`

Occurrences: 14

Context: ...     def prepare_config_and_inputs(self):         input_ids = ids_tensor([self.batch_size, self.seq_length], ...

[View in documentation](test_modeling_ctrl.py_docs.md)

### `input_mask`

Occurrences: 6

Context: ...size, self.seq_length], self.vocab_size)          input_mask = None         if self.use_input_mask:           ...

[View in documentation](test_modeling_ctrl.py_docs.md)

### `inputs_dict`

Occurrences: 2

Context: ...ce_labels,         ) = config_and_inputs          inputs_dict = {"input_ids": input_ids, "token_type_ids": toke...

[View in documentation](test_modeling_ctrl.py_docs.md)

### `intermediate_size`

Occurrences: 4

Context: ..._layers=2,         num_attention_heads=4,         intermediate_size=37,         hidden_act="gelu",         hidden_dro...

[View in documentation](test_modeling_ctrl.py_docs.md)

### `is_pipeline_test_to_skip`

Occurrences: 1

Context: ...= False      # TODO: Fix the failed tests     def is_pipeline_test_to_skip(         self,         pipeline_test_case_name,  ...

[View in documentation](test_modeling_ctrl.py_docs.md)

### `is_torch_available`

Occurrences: 4

Context: ...rt unittest  from transformers import CTRLConfig, is_torch_available from transformers.testing_utils import cleanup, r...

[View in documentation](test_modeling_ctrl.py_docs.md)

### `is_training`

Occurrences: 3

Context: ...     batch_size=14,         seq_length=7,         is_training=True,         use_token_type_ids=True,         us...

[View in documentation](test_modeling_ctrl.py_docs.md)

### `last_hidden_state`

Occurrences: 1

Context: ...input_ids)         self.parent.assertEqual(result.last_hidden_state.shape, (self.batch_size, self.seq_length, self.hi...

[View in documentation](test_modeling_ctrl.py_docs.md)

### `max_position_embeddings`

Occurrences: 4

Context: ...        attention_probs_dropout_prob=0.1,         max_position_embeddings=512,         type_vocab_size=16,         type_seq...

[View in documentation](test_modeling_ctrl.py_docs.md)

### `mc_token_ids`

Occurrences: 4

Context: ... self.seq_length], self.type_vocab_size)          mc_token_ids = None         if self.use_mc_token_ids:         ...

[View in documentation](test_modeling_ctrl.py_docs.md)

### `model_architecture`

Occurrences: 1

Context: ...ine_test_case_name,         config_class,         model_architecture,         tokenizer_name,         image_processor_...

[View in documentation](test_modeling_ctrl.py_docs.md)

### `model_name`

Occurrences: 2

Context: ...    def test_model_from_pretrained(self):         model_name = "Salesforce/ctrl"         model = CTRLModel.fro...

[View in documentation](test_modeling_ctrl.py_docs.md)

### `model_tester`

Occurrences: 5

Context: ...  return False      def setUp(self):         self.model_tester = CTRLModelTester(self)         self.config_teste...

[View in documentation](test_modeling_ctrl.py_docs.md)

### `n_embd`

Occurrences: 2

Context: ...          vocab_size=self.vocab_size,             n_embd=self.hidden_size,             n_layer=self.num_hi...

[View in documentation](test_modeling_ctrl.py_docs.md)

### `n_head`

Occurrences: 1

Context: ...      n_layer=self.num_hidden_layers,             n_head=self.num_attention_heads,             dff=self.in...

[View in documentation](test_modeling_ctrl.py_docs.md)

### `n_layer`

Occurrences: 2

Context: ...             n_embd=self.hidden_size,             n_layer=self.num_hidden_layers,             n_head=self.n...

[View in documentation](test_modeling_ctrl.py_docs.md)

### `n_positions`

Occurrences: 1

Context: ...ob=self.attention_probs_dropout_prob,             n_positions=self.max_position_embeddings,             # type_...

[View in documentation](test_modeling_ctrl.py_docs.md)

### `num_attention_heads`

Occurrences: 4

Context: ...den_size=32,         num_hidden_layers=2,         num_attention_heads=4,         intermediate_size=37,         hidden_a...

[View in documentation](test_modeling_ctrl.py_docs.md)

### `num_choices`

Occurrences: 5

Context: ...ializer_range=0.02,         num_labels=3,         num_choices=4,         scope=None,     ):         self.parent...

[View in documentation](test_modeling_ctrl.py_docs.md)

### `num_hidden_layers`

Occurrences: 4

Context: ...   vocab_size=99,         hidden_size=32,         num_hidden_layers=2,         num_attention_heads=4,         interme...

[View in documentation](test_modeling_ctrl.py_docs.md)

### `num_labels`

Occurrences: 4

Context: ...l_size=2,         initializer_range=0.02,         num_labels=3,         num_choices=4,         scope=None,    ...

[View in documentation](test_modeling_ctrl.py_docs.md)

### `output_ids`

Occurrences: 2

Context: ...on't want to lose my job. \n \n I have a          output_ids = model.generate(input_ids, do_sample=False)     ...

[View in documentation](test_modeling_ctrl.py_docs.md)

### `pad_token_id`

Occurrences: 3

Context: ...m_choices         self.scope = scope         self.pad_token_id = self.vocab_size - 1      def prepare_config_and...

[View in documentation](test_modeling_ctrl.py_docs.md)

### `past_key_values`

Occurrences: 1

Context: ...size))         self.parent.assertEqual(len(result.past_key_values), config.n_layer)      def create_and_check_lm_he...

[View in documentation](test_modeling_ctrl.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...assification) if is_torch_available() else ()     pipeline_model_mapping = (         {             "feature-extraction": C...

[View in documentation](test_modeling_ctrl.py_docs.md)

### `pipeline_test_case_name`

Occurrences: 2

Context: ...f is_pipeline_test_to_skip(         self,         pipeline_test_case_name,         config_class,         model_architecture...

[View in documentation](test_modeling_ctrl.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 4

Context: ... self.pad_token_id = self.vocab_size - 1      def prepare_config_and_inputs(self):         input_ids = ids_tensor([self.batch...

[View in documentation](test_modeling_ctrl.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 1

Context: ...size, self.seq_length, self.vocab_size))      def prepare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_c...

[View in documentation](test_modeling_ctrl.py_docs.md)

### `processor_name`

Occurrences: 1

Context: ...sor_name,         feature_extractor_name,         processor_name,     ):         if pipeline_test_case_name == "Ze...

[View in documentation](test_modeling_ctrl.py_docs.md)

### `random_attention_mask`

Occurrences: 2

Context: ...eling_common import ModelTesterMixin, ids_tensor, random_attention_mask from ...test_pipeline_mixin import PipelineTester...

[View in documentation](test_modeling_ctrl.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ...e from transformers.testing_utils import cleanup, require_torch, slow, torch_device  from ...generation.test_util...

[View in documentation](test_modeling_ctrl.py_docs.md)

### `run_common_tests`

Occurrences: 1

Context: ...def test_config(self):         self.config_tester.run_common_tests()      def test_ctrl_model(self):         config_...

[View in documentation](test_modeling_ctrl.py_docs.md)

### `seq_length`

Occurrences: 10

Context: ...f,         parent,         batch_size=14,         seq_length=7,         is_training=True,         use_token_ty...

[View in documentation](test_modeling_ctrl.py_docs.md)

### `sequence_labels`

Occurrences: 4

Context: ...ize, self.num_choices], self.seq_length)          sequence_labels = None         token_labels = None         choice...

[View in documentation](test_modeling_ctrl.py_docs.md)

### `setUp`

Occurrences: 1

Context: ...       return True          return False      def setUp(self):         self.model_tester = CTRLModelTeste...

[View in documentation](test_modeling_ctrl.py_docs.md)

### `tearDown`

Occurrences: 4

Context: ...elf, config_class=CTRLConfig, n_embd=37)      def tearDown(self):         super().tearDown()         # clean...

[View in documentation](test_modeling_ctrl.py_docs.md)

### `test_config`

Occurrences: 1

Context: ...by PyTorch         cleanup(torch_device)      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_ctrl.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...n.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_ctrl.py_docs.md)

### `test_ctrl_lm_head_model`

Occurrences: 1

Context: ...and_check_ctrl_model(*config_and_inputs)      def test_ctrl_lm_head_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_ctrl.py_docs.md)

### `test_ctrl_model`

Occurrences: 1

Context: ...   self.config_tester.run_common_tests()      def test_ctrl_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_ctrl.py_docs.md)

### `test_lm_generate_ctrl`

Occurrences: 1

Context: ...torch_device, gc_collect=True)      @slow     def test_lm_generate_ctrl(self):         model = CTRLLMHeadModel.from_pretr...

[View in documentation](test_modeling_ctrl.py_docs.md)

### `test_model_from_pretrained`

Occurrences: 1

Context: ...head_model(*config_and_inputs)      @slow     def test_model_from_pretrained(self):         model_name = "Salesforce/ctrl"    ...

[View in documentation](test_modeling_ctrl.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, ids_tensor, random_atten...

[View in documentation](test_modeling_ctrl.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ...rMixin, ids_tensor, random_attention_mask from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_availabl...

[View in documentation](test_modeling_ctrl.py_docs.md)

### `test_resize_embeddings`

Occurrences: 1

Context: ...if is_torch_available()         else {}     )     test_resize_embeddings = False      # TODO: Fix the failed tests     def...

[View in documentation](test_modeling_ctrl.py_docs.md)

### `test_utils`

Occurrences: 1

Context: ...ire_torch, slow, torch_device  from ...generation.test_utils import GenerationTesterMixin from ...test_configu...

[View in documentation](test_modeling_ctrl.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ... CTRLConfig, is_torch_available from transformers.testing_utils import cleanup, require_torch, slow, torch_device...

[View in documentation](test_modeling_ctrl.py_docs.md)

### `token_labels`

Occurrences: 4

Context: ...q_length)          sequence_labels = None         token_labels = None         choice_labels = None         if se...

[View in documentation](test_modeling_ctrl.py_docs.md)

### `token_type_ids`

Occurrences: 14

Context: ...mask([self.batch_size, self.seq_length])          token_type_ids = None         if self.use_token_type_ids:       ...

[View in documentation](test_modeling_ctrl.py_docs.md)

### `tokenizer_name`

Occurrences: 1

Context: ...config_class,         model_architecture,         tokenizer_name,         image_processor_name,         feature_ex...

[View in documentation](test_modeling_ctrl.py_docs.md)

### `torch`

Occurrences: 3

Context: ...TesterMixin   if is_torch_available():     import torch      from transformers import (         CTRLForSe...

[View in documentation](test_modeling_ctrl.py_docs.md)

### `torch_device`

Occurrences: 7

Context: ...esting_utils import cleanup, require_torch, slow, torch_device  from ...generation.test_utils import GenerationT...

[View in documentation](test_modeling_ctrl.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...ations under the License.   import unittest  from transformers import CTRLConfig, is_torch_available from transf...

[View in documentation](test_modeling_ctrl.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...ormers import CTRLConfig, is_torch_available from transformers.testing_utils import cleanup, require_torch, slow, torch_device...

[View in documentation](test_modeling_ctrl.py_docs.md)

### `type_sequence_label_size`

Occurrences: 4

Context: ...beddings=512,         type_vocab_size=16,         type_sequence_label_size=2,         initializer_range=0.02,         num_la...

[View in documentation](test_modeling_ctrl.py_docs.md)

### `type_vocab_size`

Occurrences: 6

Context: ...0.1,         max_position_embeddings=512,         type_vocab_size=16,         type_sequence_label_size=2,         i...

[View in documentation](test_modeling_ctrl.py_docs.md)

### `unittest`

Occurrences: 3

Context: ...ons and # limitations under the License.   import unittest  from transformers import CTRLConfig, is_torch_av...

[View in documentation](test_modeling_ctrl.py_docs.md)

### `use_input_mask`

Occurrences: 4

Context: ...ng=True,         use_token_type_ids=True,         use_input_mask=True,         use_labels=True,         use_mc_tok...

[View in documentation](test_modeling_ctrl.py_docs.md)

### `use_labels`

Occurrences: 4

Context: ...pe_ids=True,         use_input_mask=True,         use_labels=True,         use_mc_token_ids=True,         voca...

[View in documentation](test_modeling_ctrl.py_docs.md)

### `use_mc_token_ids`

Occurrences: 4

Context: ...input_mask=True,         use_labels=True,         use_mc_token_ids=True,         vocab_size=99,         hidden_size=...

[View in documentation](test_modeling_ctrl.py_docs.md)

### `use_token_type_ids`

Occurrences: 4

Context: ...  seq_length=7,         is_training=True,         use_token_type_ids=True,         use_input_mask=True,         use_la...

[View in documentation](test_modeling_ctrl.py_docs.md)

### `vocab_size`

Occurrences: 8

Context: ...bels=True,         use_mc_token_ids=True,         vocab_size=99,         hidden_size=32,         num_hidden_la...

[View in documentation](test_modeling_ctrl.py_docs.md)

